"""Fuzion Engine - which GPU a running Krom uses (Windows).

Krom has no API that names the graphics adapter, and Kinc creates its
Direct3D 11 device on the default adapter (D3D11CreateDevice with no adapter).
On a laptop with two GPUs the default depends on the NVIDIA/AMD driver
profile (Krom.exe exports NvOptimusEnablement and
AmdPowerXpressRequestHighPerformance, which ask for the discrete GPU) and on
Windows' per-app graphics preference. So the GPU is identified from outside,
while Krom runs:

1. Windows' "GPU Engine" performance counters (typeperf) list, per process,
   the engines it uses and how busy they are; each instance name carries the
   adapter's LUID: pid_<pid>_luid_0x<high>_0x<low>_phys_0_eng_<n>_engtype_<type>.
   The adapter whose 3D engine Krom keeps busy is the one rendering.
2. DXGI (CreateDXGIFactory1, EnumAdapters1, GetDesc1) maps each LUID to the
   adapter's name, vendor and memory.
3. nvidia-smi, when installed, lists the processes on each NVIDIA GPU: a
   second, independent signal.

Every step is best effort: a failure is recorded in "errors" and never stops
a test run. Counter names are English; on a localised Windows typeperf may
not find them, which is reported as such.

Provenance: original Fuzion code (docs/PROVENANCE.md).
"""
import csv
import io
import os
import re
import subprocess

ENGINE_INSTANCE = re.compile(r'GPU Engine\(pid_(\d+)_luid_(0x[0-9A-Fa-f]+)_(0x[0-9A-Fa-f]+)_phys_(\d+)_eng_(\d+)_engtype_([^)]*)\)',
                             re.I)
VENDORS = {0x10DE: 'NVIDIA', 0x8086: 'Intel', 0x1002: 'AMD', 0x1414: 'Microsoft (software)'}


def luid_key(high, low):
    """Counter-style LUID text: luid_0x<high 8 hex>_0x<low 8 hex>, upper case."""
    return f'luid_0x{high & 0xFFFFFFFF:08X}_0x{low & 0xFFFFFFFF:08X}'


def parse_typeperf(text, pid):
    """{luid: {'3D': [samples...], 'other': {engtype: [samples]}}} for one process
    from typeperf CSV output (header row of counter paths, then one row per sample)."""
    rows = [r for r in csv.reader(io.StringIO(text)) if r]
    header = next((r for r in rows if r and r[0].startswith('(PDH-CSV')), None)
    if header is None:
        return {}
    start = rows.index(header)
    samples = [r for r in rows[start + 1:] if len(r) == len(header)]
    out = {}
    for col, path in enumerate(header[1:], 1):
        m = ENGINE_INSTANCE.search(path)
        if not m or int(m.group(1)) != pid:
            continue
        luid = luid_key(int(m.group(2), 16), int(m.group(3), 16))
        values = []
        for r in samples:
            try:
                values.append(float(r[col]))
            except ValueError:
                pass
        entry = out.setdefault(luid, {'3D': [], 'other': {}})
        kind = m.group(6)
        if kind.upper() == '3D':
            entry['3D'].append(sum(values) / len(values) if values else 0.0)
        else:
            entry['other'].setdefault(kind, []).append(sum(values) / len(values) if values else 0.0)
    return out


def busiest_3d(engines):
    """The LUID whose 3D engines were busiest (summed mean utilisation), with that sum."""
    best, best_val = None, -1.0
    for luid, e in engines.items():
        val = sum(e['3D'])
        if val > best_val:
            best, best_val = luid, val
    return best, best_val


def parse_nvidia_smi(text, pid):
    """(gpu names, whether pid appears in nvidia-smi's process table)."""
    names = re.findall(r'^\|\s+\d+\s+(.+?)\s{2,}(?:WDDM|TCC|Off|On)\b', text, re.M)
    proc_section = text.split('Processes:', 1)[1] if 'Processes:' in text else ''
    listed = re.search(rf'(?<![0-9]){pid}(?![0-9])', proc_section) is not None
    return [n.strip() for n in names], listed


def dxgi_adapters():
    """[{luid, description, vendor, vendor_id, device_id, dedicated_video_mb, software}] (Windows only)."""
    import ctypes
    from ctypes import wintypes

    class LUID(ctypes.Structure):
        _fields_ = [('LowPart', wintypes.DWORD), ('HighPart', wintypes.LONG)]

    class DESC1(ctypes.Structure):
        _fields_ = [('Description', ctypes.c_wchar * 128), ('VendorId', ctypes.c_uint), ('DeviceId', ctypes.c_uint),
                    ('SubSysId', ctypes.c_uint), ('Revision', ctypes.c_uint),
                    ('DedicatedVideoMemory', ctypes.c_size_t), ('DedicatedSystemMemory', ctypes.c_size_t),
                    ('SharedSystemMemory', ctypes.c_size_t), ('AdapterLuid', LUID), ('Flags', ctypes.c_uint)]

    class GUID(ctypes.Structure):
        _fields_ = [('Data1', ctypes.c_ulong), ('Data2', ctypes.c_ushort), ('Data3', ctypes.c_ushort),
                    ('Data4', ctypes.c_ubyte * 8)]

    def method(obj, index, *argtypes):
        vtbl = ctypes.cast(obj, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p)))[0]
        return ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *argtypes)(vtbl[index])

    iid_factory1 = GUID(0x770AAE78, 0xF26F, 0x4DBA, (ctypes.c_ubyte * 8)(0xA8, 0x29, 0x25, 0x3C, 0x83, 0xD1, 0xB3, 0x87))
    factory = ctypes.c_void_p()
    hr = ctypes.WinDLL('dxgi').CreateDXGIFactory1(ctypes.byref(iid_factory1), ctypes.byref(factory))
    if hr != 0 or not factory:
        raise OSError(f'CreateDXGIFactory1 failed: 0x{hr & 0xFFFFFFFF:08X}')
    out = []
    try:
        enum1 = method(factory, 12, ctypes.c_uint, ctypes.POINTER(ctypes.c_void_p))  # IDXGIFactory1::EnumAdapters1
        i = 0
        while i < 16:
            adapter = ctypes.c_void_p()
            if enum1(factory, i, ctypes.byref(adapter)) != 0:
                break  # DXGI_ERROR_NOT_FOUND: no more adapters
            try:
                desc = DESC1()
                if method(adapter, 10, ctypes.POINTER(DESC1))(adapter, ctypes.byref(desc)) == 0:  # GetDesc1
                    out.append({'index': i, 'luid': luid_key(desc.AdapterLuid.HighPart, desc.AdapterLuid.LowPart),
                                'description': desc.Description, 'vendor_id': f'0x{desc.VendorId:04X}',
                                'vendor': VENDORS.get(desc.VendorId, 'unknown'), 'device_id': f'0x{desc.DeviceId:04X}',
                                'dedicated_video_mb': desc.DedicatedVideoMemory // (1024 * 1024),
                                'software': bool(desc.Flags & 2)})
            finally:
                method(adapter, 2)(adapter)  # Release
            i += 1
    finally:
        method(factory, 2)(factory)
    return out


def sample(pid, samples=3, interval=1):
    """Which adapter process pid renders on, measured now (Windows). Always returns a dict."""
    info = {'pid': pid, 'errors': []}
    if os.name != 'nt':
        info['errors'].append('GPU identification is implemented for Windows only')
        return info
    try:
        info['adapters'] = dxgi_adapters()
    except Exception as e:  # noqa: BLE001
        info['errors'].append(f'DXGI adapter list: {e!r}')
        info['adapters'] = []
    try:
        r = subprocess.run(['typeperf', r'\GPU Engine(*)\Utilization Percentage', '-si', str(interval),
                            '-sc', str(samples)], capture_output=True, text=True, timeout=60 + samples * interval)
        engines = parse_typeperf(r.stdout, pid)
        info['engines'] = {k: {'3D_mean_utilisation': [round(x, 2) for x in v['3D']],
                               'other': {t: [round(x, 2) for x in xs] for t, xs in v['other'].items()}}
                           for k, v in engines.items()}
        if not engines:
            info['errors'].append('typeperf listed no GPU engine of this process' +
                                  ('' if 'GPU Engine' in r.stdout else ' (no "GPU Engine" counters: localised '
                                   'Windows or counters unavailable)'))
        else:
            luid, val = busiest_3d(engines)
            info['render_luid'] = luid
            info['render_3d_utilisation'] = round(val, 2)
            match = next((a for a in info['adapters'] if a['luid'].upper() == (luid or '').upper()), None)
            info['render_adapter'] = match['description'] if match else None
            info['render_vendor'] = match['vendor'] if match else None
    except Exception as e:  # noqa: BLE001
        info['errors'].append(f'typeperf: {e!r}')
    try:
        r = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=30)
        names, listed = parse_nvidia_smi(r.stdout, pid)
        info['nvidia_smi'] = {'gpus': names, 'lists_process': listed}
    except FileNotFoundError:
        info['nvidia_smi'] = None
    except Exception as e:  # noqa: BLE001
        info['errors'].append(f'nvidia-smi: {e!r}')
    return info


def summary(info):
    """One line for reports."""
    if not info:
        return 'GPU not identified (no sample)'
    if info.get('render_adapter'):
        text = f"{info['render_adapter']} ({info.get('render_vendor')}; 3D engine {info.get('render_3d_utilisation')}% busy)"
    elif info.get('render_luid'):
        text = f"adapter {info['render_luid']} (name not found in the DXGI list)"
    else:
        text = 'GPU not identified'
    smi = info.get('nvidia_smi')
    if smi:
        text += f"; nvidia-smi {'lists' if smi.get('lists_process') else 'does not list'} Krom on {', '.join(smi.get('gpus') or ['?'])}"
    if info.get('errors'):
        text += f"; notes: {'; '.join(info['errors'])[:300]}"
    return text
