"""Fuzion Engine - which GPU a running Krom uses (Windows).

Krom has no API that names the graphics adapter, and Kinc creates its
Direct3D 11 device on the default adapter (D3D11CreateDevice with no adapter).
On a laptop with two GPUs the default depends on the NVIDIA/AMD driver
profile (Krom.exe exports NvOptimusEnablement and
AmdPowerXpressRequestHighPerformance, which ask for the discrete GPU) and on
Windows' per-app graphics preference. So the GPU is identified from outside,
while Krom runs, from several signals that are all recorded:

1. Windows' "GPU Process Memory" counters: how much memory Krom holds on each
   adapter (dedicated and shared). The adapter with Krom's Direct3D device
   holds its render targets, textures and meshes; on a hybrid laptop the
   other adapter only holds the few frame-sized buffers used to show frames.
   This decides the rendering adapter when one adapter holds clearly more
   (MEMORY_RATIO, MIN_RENDER_MB).
2. Windows' "GPU Engine" counters: how busy each engine of each adapter is
   for Krom. On a hybrid laptop the integrated GPU drives the built-in display
   and copies every frame the discrete GPU renders, so its 3D engine is busy
   for Krom too, and when the game is limited by the CPU it can be the busier
   one. Engine load alone therefore does not identify the rendering adapter;
   it is the fallback when the memory counters are missing, and is labelled so.
3. DXGI (CreateDXGIFactory1, EnumAdapters1, GetDesc1, EnumOutputs) maps each
   adapter LUID to its name and vendor and says which adapters drive a display.
4. nvidia-smi, when installed, lists the processes on each NVIDIA GPU. It is
   run first, while Krom certainly still runs.
5. Krom's CPU time over the sample (GetProcessTimes), to tell a CPU-limited
   frame rate from a GPU-limited one.

Counter instance names carry the process id and the adapter LUID:
pid_<pid>_luid_0x<high>_0x<low>_phys_0[_eng_<n>_engtype_<type>].

Every step is best effort: a failure is recorded in "errors" and never stops
a test run. Counter names are English; on a localised Windows typeperf may
not find them, which is reported as such. A sample that ends after Krom has
exited is marked (alive_throughout False) and identifies nothing.

Provenance: original Fuzion code (docs/PROVENANCE.md).
"""
import csv
import io
import os
import re
import subprocess
import time

ENGINE_INSTANCE = re.compile(r'GPU Engine\(pid_(\d+)_luid_(0x[0-9A-Fa-f]+)_(0x[0-9A-Fa-f]+)_phys_(\d+)_eng_(\d+)_engtype_([^)]*)\)',
                             re.I)
MEMORY_INSTANCE = re.compile(r'GPU Process Memory\(pid_(\d+)_luid_(0x[0-9A-Fa-f]+)_(0x[0-9A-Fa-f]+)_phys_(\d+)\)'
                             r'\\(Dedicated Usage|Shared Usage)', re.I)
COUNTERS = (r'\GPU Engine(*)\Utilization Percentage', r'\GPU Process Memory(*)\Dedicated Usage',
            r'\GPU Process Memory(*)\Shared Usage')
VENDORS = {0x10DE: 'NVIDIA', 0x8086: 'Intel', 0x1002: 'AMD', 0x1414: 'Microsoft (software)'}
# The rendering adapter holds at least this much of Krom's GPU memory, and at
# least MEMORY_RATIO times as much as any other adapter.
MIN_RENDER_MB = 16.0
MEMORY_RATIO = 2.0


def luid_key(high, low):
    """Counter-style LUID text: luid_0x<high 8 hex>_0x<low 8 hex>, upper case."""
    return f'luid_0x{high & 0xFFFFFFFF:08X}_0x{low & 0xFFFFFFFF:08X}'


def _columns(text):
    """(counter paths, {column: [float samples]}) from typeperf CSV output
    (a header row of counter paths, then one row per sample)."""
    rows = [r for r in csv.reader(io.StringIO(text)) if r]
    header = next((r for r in rows if r and r[0].startswith('(PDH-CSV')), None)
    if header is None:
        return [], {}
    start = rows.index(header)
    samples = [r for r in rows[start + 1:] if len(r) == len(header)]
    values = {}
    for col in range(1, len(header)):
        vs = []
        for r in samples:
            try:
                vs.append(float(r[col]))
            except ValueError:
                pass  # blank: the first sample of a rate counter, or an instance that went away
        values[col] = vs
    return header, values


def _mean(vs):
    return sum(vs) / len(vs) if vs else 0.0


def parse_typeperf(text, pid):
    """{luid: {'3D': [mean per 3D engine], 'other': {engtype: [mean per engine]}}} for one process."""
    header, values = _columns(text)
    out = {}
    for col, path in enumerate(header[1:], 1):
        m = ENGINE_INSTANCE.search(path)
        if not m or int(m.group(1)) != pid:
            continue
        luid = luid_key(int(m.group(2), 16), int(m.group(3), 16))
        entry = out.setdefault(luid, {'3D': [], 'other': {}})
        kind = m.group(6)
        if kind.upper() == '3D':
            entry['3D'].append(_mean(values[col]))
        else:
            entry['other'].setdefault(kind, []).append(_mean(values[col]))
    return out


def parse_memory(text, pid):
    """{luid: {'dedicated_mb': mean, 'shared_mb': mean}} of one process's GPU memory, per adapter."""
    header, values = _columns(text)
    out = {}
    for col, path in enumerate(header[1:], 1):
        m = MEMORY_INSTANCE.search(path)
        if not m or int(m.group(1)) != pid or not values[col]:
            continue
        luid = luid_key(int(m.group(2), 16), int(m.group(3), 16))
        key = 'dedicated_mb' if m.group(5).lower().startswith('dedicated') else 'shared_mb'
        entry = out.setdefault(luid, {'dedicated_mb': 0.0, 'shared_mb': 0.0})
        entry[key] += _mean(values[col]) / (1024 * 1024)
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
    """[{luid, description, vendor, vendor_id, device_id, dedicated_video_mb, software, outputs}] (Windows only).
    outputs is the number of displays the adapter drives (IDXGIAdapter::EnumOutputs)."""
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
                    outputs = 0
                    enum_outputs = method(adapter, 7, ctypes.c_uint, ctypes.POINTER(ctypes.c_void_p))  # EnumOutputs
                    while outputs < 16:
                        output = ctypes.c_void_p()
                        if enum_outputs(adapter, outputs, ctypes.byref(output)) != 0:
                            break
                        method(output, 2)(output)  # Release
                        outputs += 1
                    out.append({'index': i, 'luid': luid_key(desc.AdapterLuid.HighPart, desc.AdapterLuid.LowPart),
                                'description': desc.Description, 'vendor_id': f'0x{desc.VendorId:04X}',
                                'vendor': VENDORS.get(desc.VendorId, 'unknown'), 'device_id': f'0x{desc.DeviceId:04X}',
                                'dedicated_video_mb': desc.DedicatedVideoMemory // (1024 * 1024),
                                'software': bool(desc.Flags & 2), 'outputs': outputs})
            finally:
                method(adapter, 2)(adapter)  # Release
            i += 1
    finally:
        method(factory, 2)(factory)
    return out


def process_cpu_seconds(pid):
    """User + kernel CPU time of a process, in seconds (Windows), or None."""
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL('kernel32', use_last_error=True)
    k32.OpenProcess.restype = wintypes.HANDLE
    h = k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return None
    try:
        times = [wintypes.FILETIME() for _ in range(4)]
        if not k32.GetProcessTimes(wintypes.HANDLE(h), *[ctypes.byref(t) for t in times]):
            return None
        kernel, user = times[2], times[3]
        return ((kernel.dwHighDateTime << 32 | kernel.dwLowDateTime)
                + (user.dwHighDateTime << 32 | user.dwLowDateTime)) / 1e7
    finally:
        k32.CloseHandle(wintypes.HANDLE(h))


def classify(info, engines, memory):
    """Adds per_adapter, render_* and display_* fields to info from the parsed counters."""
    adapters = {a['luid'].upper(): a for a in info.get('adapters') or []}
    rows = {}
    for luid in sorted(set(engines) | set(memory)):
        a = adapters.get(luid.upper(), {})
        e = engines.get(luid, {'3D': [], 'other': {}})
        m = memory.get(luid, {})
        rows[luid] = {'luid': luid, 'adapter': a.get('description') or luid, 'vendor': a.get('vendor'),
                      'outputs': a.get('outputs'),
                      # Like Task Manager: the busiest engine of each kind.
                      '3d_pct': round(max(e['3D'], default=0.0), 2),
                      'other_pct': {t: round(max(v, default=0.0), 2) for t, v in sorted(e['other'].items())},
                      'dedicated_mb': round(m.get('dedicated_mb', 0.0), 1),
                      'shared_mb': round(m.get('shared_mb', 0.0), 1)}
    info['per_adapter'] = list(rows.values())
    render, basis = None, None
    held = sorted(((r['dedicated_mb'] + r['shared_mb'], luid) for luid, r in rows.items()), reverse=True)
    if held and held[0][0] >= MIN_RENDER_MB and (len(held) == 1 or held[0][0] >= MEMORY_RATIO * held[1][0]):
        render, basis = held[0][1], 'memory'
    elif engines:
        render, _ = busiest_3d(engines)
        basis = '3D engine load only'
        info['errors'].append('memory counters did not single out one adapter; engine load alone does not identify '
                              'the rendering GPU on a laptop with two GPUs')
    if render is None:
        return info
    r = rows[render]
    info.update({'render_luid': render, 'render_adapter': r['adapter'], 'render_vendor': r['vendor'],
                 'render_basis': basis, 'render_memory_mb': round(r['dedicated_mb'] + r['shared_mb'], 1),
                 'render_3d_utilisation': r['3d_pct']})
    displays = [a for a in info.get('adapters') or [] if a.get('outputs')]
    if r['outputs'] == 0 and displays and all(a['luid'].upper() != render.upper() for a in displays):
        d = displays[0]
        row = rows.get(next((k for k in rows if k.upper() == d['luid'].upper()), ''), {})
        info.update({'hybrid': True, 'display_adapter': d['description'],
                     'display_3d_utilisation': row.get('3d_pct'),
                     'display_memory_mb': round(row.get('dedicated_mb', 0.0) + row.get('shared_mb', 0.0), 1)})
    return info


def sample(pid, samples=3, interval=1, alive=None):
    """Which adapter process pid renders on, measured now (Windows). Always returns a dict.
    alive() says whether the process still runs; a sample that ends after the process
    has exited is marked alive_throughout False."""
    info = {'pid': pid, 'errors': [], 'samples': samples, 'interval_s': interval}
    if os.name != 'nt':
        info['errors'].append('GPU identification is implemented for Windows only')
        return info
    alive = alive or (lambda: True)
    try:
        info['adapters'] = dxgi_adapters()
    except Exception as e:  # noqa: BLE001
        info['errors'].append(f'DXGI adapter list: {e!r}')
        info['adapters'] = []
    cpu0, t0 = process_cpu_seconds(pid), time.time()
    try:  # first, while the process certainly runs
        r = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=30)
        names, listed = parse_nvidia_smi(r.stdout, pid)
        info['nvidia_smi'] = {'gpus': names, 'lists_process': listed, 'process_alive': alive()}
    except FileNotFoundError:
        info['nvidia_smi'] = None
    except Exception as e:  # noqa: BLE001
        info['errors'].append(f'nvidia-smi: {e!r}')
    engines, memory = {}, {}
    try:
        r = subprocess.run(['typeperf', *COUNTERS, '-si', str(interval), '-sc', str(samples)],
                           capture_output=True, text=True, timeout=60 + samples * interval)
        engines, memory = parse_typeperf(r.stdout, pid), parse_memory(r.stdout, pid)
        info['engines'] = {k: {'3D_mean_utilisation': [round(x, 2) for x in v['3D']],
                               'other': {t: [round(x, 2) for x in xs] for t, xs in v['other'].items()}}
                           for k, v in engines.items()}
        info['memory'] = {k: {kk: round(vv, 1) for kk, vv in v.items()} for k, v in memory.items()}
        if not engines:
            info['errors'].append('typeperf listed no GPU engine of this process' +
                                  ('' if 'GPU Engine' in r.stdout else ' (no "GPU Engine" counters: localised '
                                   'Windows or counters unavailable)'))
        if not memory:
            info['errors'].append('typeperf listed no GPU memory of this process')
    except Exception as e:  # noqa: BLE001
        info['errors'].append(f'typeperf: {e!r}')
    cpu1, t1 = process_cpu_seconds(pid), time.time()
    info['alive_throughout'] = bool(alive())
    if cpu0 is not None and cpu1 is not None and t1 > t0:
        info['cpu_percent_of_one_core'] = round(100.0 * (cpu1 - cpu0) / (t1 - t0), 1)
    if not info['alive_throughout']:
        info['errors'].append('the process ended before the sample finished: nothing identified')
        return info
    return classify(info, engines, memory)


def adapter_key(info):
    """The rendering adapter's name, or why there is none: for grouping runs."""
    if not info:
        return 'not sampled'
    if info.get('alive_throughout') is False:
        return 'not sampled (Krom ended first)'
    if info.get('render_adapter'):
        return info['render_adapter'] + ('' if info.get('render_basis') == 'memory' else ' (by engine load only)')
    return 'not identified'


def summary(info):
    """One line for reports."""
    if not info:
        return 'GPU not identified (no sample)'
    if info.get('alive_throughout') is False:
        return 'GPU not sampled: Krom ended before the sample finished'
    if info.get('render_adapter'):
        if info.get('render_basis') == 'memory':
            text = (f"{info['render_adapter']} (holds {info.get('render_memory_mb')} MB of Krom's GPU memory; "
                    f"3D engine {info.get('render_3d_utilisation')}% busy)")
        else:
            text = (f"{info['render_adapter']} (by 3D engine load only, {info.get('render_3d_utilisation')}%: "
                    f"not conclusive)")
    elif info.get('render_luid'):
        text = f"adapter {info['render_luid']} (name not found in the DXGI list)"
    else:
        text = 'GPU not identified'
    if info.get('hybrid'):
        text += (f"; frames shown through {info['display_adapter']}, which drives the display "
                 f"(its 3D engine {info.get('display_3d_utilisation')}% busy for Krom, "
                 f"{info.get('display_memory_mb')} MB)")
    smi = info.get('nvidia_smi')
    if smi:
        text += f"; nvidia-smi {'lists' if smi.get('lists_process') else 'does not list'} Krom"
    if info.get('cpu_percent_of_one_core') is not None:
        text += f"; Krom CPU {info['cpu_percent_of_one_core']}% of one core"
    if info.get('errors'):
        text += f"; notes: {'; '.join(info['errors'])[:300]}"
    return text
