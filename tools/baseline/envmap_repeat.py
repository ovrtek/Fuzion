"""Fuzion Engine - does Armory's radiance-map step give the same bytes twice?

The regression suite found that the stock and Fuzion exports of one scene can
differ in `env_World_radiance_0.jpg` by a level or two in a few hundred pixels,
while cmft's input map and the irradiance are byte-identical
(docs/phase3/M1_RETEST_ANALYSIS.md section 9). This tool repeats, outside
Blender and on the same machine, exactly the part of Armory's export that
makes those files, several times, and reports whether the results vary and
where the variation starts.

Each run does what `armory/blender/arm/write_probes.py` (`write_probes`) does
on Windows after the world render, in a fresh folder of its own:

1. copy cmft's input map (`<world>_radiance.jpg`, taken from an export);
2. run cmft's radiance filter with Armory's arguments; `--useOpenCL true` is
   Armory's default (preference `cmft_use_opencl`), and the tool also runs it
   with `false`. `--silent` is left out so cmft logs, per task, whether the
   OpenCL device or a CPU thread filtered it;
3. rename the mips as Armory does and keep the `.hdr` files (Armory deletes
   them);
4. convert mips 0 to n-1 to JPEG with kraffiti and make the last two mips with
   kraffiti `scale=0.5`, as Armory does.

It then reports:

- for each mode (OpenCL on, OpenCL off), how many different results each mip
  had over the runs, as `.hdr` (cmft's output) and as `.jpg` (kraffiti's);
- for each run, how many mip-0 faces the OpenCL device and the CPU threads
  filtered (from cmft's log);
- whether kraffiti's JPEG coding is deterministic: the first run's mip-0
  `.hdr` converted again `--recode` times;
- where two runs' `.hdr` files differ: how many pixels, the largest relative
  difference, and the region of the 512 x 256 map;
- which runs reproduce the radiance JPEGs of the suite's stock and Fuzion
  exports byte for byte.

Usage (Windows PowerShell; see docs/phase3/WINDOWS_M1_ENVMAP.md):

    py tools\\baseline\\envmap_repeat.py --sdk C:\\Fuzion\\FuzionSDK-m1b `
        --results C:\\Fuzion\\TestResults-m1b\\goo-4.4.3-Goo-Engine --phase gameplay_forward `
        --out C:\\Fuzion\\envmap-repeat

It runs the SDK's own cmft and kraffiti and writes only under --out; it never
writes into the SDK or the export folders. `--cmft` and `--kraffiti` replace
the SDK's programs (a `.py` file is run with this Python), which the unit
tests use.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'parity'))
sys.path.insert(0, HERE)

ENVMAPS = os.path.join('project', 'build_fuzion_baseline', 'compiled', 'Assets', 'envmaps')
TASK_LINE = re.compile(r'Radiance ->\s+(?P<dev><GPU>|\[CPU\d+\])\s*\|\s*(?P<size>\d+)\s*\|')
DEVICE_LINE = re.compile(r'Radiance -> Utilizing (?P<threads>\d+) CPU processing threads?(?: and (?P<device>.+?))?\.\s*$')


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def tool_command(path):
    """A program, or a Python stand-in for one."""
    return [sys.executable, path] if path.lower().endswith('.py') else [path]


def sdk_programs(sdk):
    """cmft and kraffiti as write_probes.py picks them (it reads kraffiti from
    the SDK's Kha folder)."""
    system = platform.system()
    if system == 'Windows':
        return (os.path.join(sdk, 'lib', 'armory_tools', 'cmft', 'cmft.exe'),
                os.path.join(sdk, 'Kha', 'Kinc', 'Tools', 'windows_x64', 'kraffiti.exe'))
    if system == 'Darwin':
        return (os.path.join(sdk, 'lib', 'armory_tools', 'cmft', 'cmft-osx'),
                os.path.join(sdk, 'Kha', 'Kinc', 'Tools', 'macos', 'kraffiti'))
    return (os.path.join(sdk, 'lib', 'armory_tools', 'cmft', 'cmft-linux64'),
            os.path.join(sdk, 'Kha', 'Kinc', 'Tools', 'linux_x64', 'kraffiti'))


def physical_cores():
    """The thread count Armory passes to cmft (arm.utils.cpu_count(physical_only=True)):
    wmic's NumberOfCores on Windows, unique core ids on Linux, hw.physicalcpu on
    macOS; Armory falls back to the logical count when that fails."""
    try:
        system = platform.system()
        if system == 'Windows':
            root = os.environ.get('SYSTEMROOT', 'C:\\WINDOWS')
            out = subprocess.check_output([root + '\\System32\\wbem\\wmic.exe', 'cpu', 'get', 'NumberOfCores'])
            n = int(out.decode('utf-8').splitlines()[2])
            if n > 0:
                return n, 'wmic NumberOfCores'
        elif system == 'Linux':
            out = subprocess.check_output("grep -P '^core id' /proc/cpuinfo | sort -u | wc -l", shell=True)
            n = int(out.decode('utf-8').splitlines()[0])
            if n > 0:
                return n, 'unique core ids'
        else:
            return int(subprocess.check_output(['sysctl', '-n', 'hw.physicalcpu'])), 'hw.physicalcpu'
    except (OSError, subprocess.CalledProcessError, ValueError, IndexError) as e:
        return os.cpu_count(), f'logical CPU count (Armory\'s fallback; physical count failed: {e})'
    return os.cpu_count(), 'logical CPU count (Armory\'s fallback)'


def jpeg_width(path):
    import jpeg_baseline
    with open(path, 'rb') as f:
        segs, _ = jpeg_baseline.segments(f.read())
    for marker, payload in segs:
        if marker in (0xc0, 0xc1, 0xc2):
            return (payload[3] << 8) | payload[4]
    raise ValueError(f'{path}: no frame header')


def mip_plan(width):
    """write_probes.py: face size width/8 (passed as a float string), cmft makes
    latlong mips from 4 x face size down to 4 pixels wide, Armory keeps
    mip_count of them (9 for 2048, 8 for 1024, else 7) and adds two halvings."""
    face = width / 8
    mip_count = 9 if width == 2048 else 8 if width == 1024 else 7
    sizes = []
    w = int(face * 4)
    while w >= 4:
        sizes.append((w, w // 2))
        w //= 2
    return str(face), mip_count, sizes


def cmft_args(cmft, scaled, out_base, face, threads, opencl, gamma):
    # write_probes.py, Windows branch, in order; '--silent' left out (see module doc)
    return tool_command(cmft) + [
        '--input', scaled, '--filter', 'radiance',
        '--dstFaceSize', face, '--srcFaceSize', face, '--excludeBase', 'false',
        '--glossScale', '8', '--glossBias', '3', '--lightingModel', 'blinnbrdf', '--edgeFixup', 'none',
        '--numCpuProcessingThreads', str(threads), '--useOpenCL', 'true' if opencl else 'false',
        '--clVendor', 'anyGpuVendor', '--deviceType', 'gpu', '--deviceIndex', '0',
        '--generateMipChain', 'true',
        '--inputGammaNumerator', gamma, '--inputGammaDenominator', '1.0',
        '--outputGammaNumerator', '1.0', '--outputGammaDenominator', '1.0',
        '--outputNum', '1', '--output0', out_base, '--output0params', 'hdr,rgbe,latlong']


def parse_cmft_log(text, face_size):
    """{'device': OpenCL device name or None, 'threads', 'mip0': {'gpu', 'cpu'}, 'tasks': n}"""
    out = {'device': None, 'threads': None, 'mip0': {'gpu': 0, 'cpu': 0}, 'tasks': 0}
    for line in text.splitlines():
        m = DEVICE_LINE.search(line)
        if m:
            out['threads'], out['device'] = int(m.group('threads')), m.group('device')
            continue
        m = TASK_LINE.search(line)
        if m:
            out['tasks'] += 1
            if int(m.group('size')) == face_size:
                out['mip0']['gpu' if m.group('dev') == '<GPU>' else 'cpu'] += 1
    return out


def read_hdr(path):
    """Radiance RGBE (.hdr) to a float32 array (h, w, 3); flat and run-length
    scanlines."""
    import numpy as np
    with open(path, 'rb') as f:
        data = f.read()
    pos = 0
    while True:
        end = data.index(b'\n', pos)
        line = data[pos:end].strip()
        pos = end + 1
        if line.startswith((b'-Y', b'+Y')):
            parts = line.split()
            h, w = int(parts[1]), int(parts[3])
            break
    rgbe = np.zeros((h, w, 4), np.uint8)
    for y in range(h):
        if 8 <= w < 32768 and data[pos] == 2 and data[pos + 1] == 2 and ((data[pos + 2] << 8) | data[pos + 3]) == w:
            pos += 4
            for c in range(4):
                x = 0
                while x < w:
                    n = data[pos]
                    pos += 1
                    if n > 128:
                        n -= 128
                        rgbe[y, x:x + n, c] = data[pos]
                        pos += 1
                    else:
                        rgbe[y, x:x + n, c] = np.frombuffer(data, np.uint8, n, pos)
                        pos += n
                    x += n
        else:
            rgbe[y] = np.frombuffer(data, np.uint8, w * 4, pos).reshape(w, 4)
            pos += w * 4
    e = rgbe[..., 3].astype(np.int32)
    scale = np.where(e > 0, np.ldexp(1.0, e - 136), 0.0)
    return (rgbe[..., :3].astype(np.float64) * scale[..., None]).astype(np.float32)


def hdr_difference(a, b):
    import numpy as np
    x, y = read_hdr(a), read_hdr(b)
    if x.shape != y.shape:
        return {'shape': [list(x.shape), list(y.shape)]}
    d = np.abs(x - y)
    rel = d / np.maximum(np.maximum(np.abs(x), np.abs(y)), 1e-12)
    ys, xs = np.nonzero(d.max(axis=-1) > 0)
    return {'pixels': int(x.shape[0] * x.shape[1]), 'pixels_differing': int(len(ys)),
            'max_relative': float(rel.max()),
            'bbox': [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(ys) else None}


TIMEOUT = 300   # seconds per program run; Armory warns that cmft can hang with OpenCL (armory issue 2760)


def run(cmd, log, cwd):
    """(exit code or 'timed out', seconds)"""
    t = time.time()
    with open(log, 'a', encoding='utf-8', errors='replace') as f:
        f.write('$ ' + ' '.join(cmd) + '\n')
        f.flush()
        try:
            code = subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=cwd, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            code = 'timed out'
            f.write(f'\n[envmap_repeat] stopped after {TIMEOUT} s\n')
    return code, time.time() - t


def one_run(args, out_dir, opencl, threads, plan):
    face, mip_count, sizes = plan
    os.makedirs(out_dir)
    scaled = os.path.join(out_dir, 'env_World_radiance.jpg')
    shutil.copyfile(args.input, scaled)
    base = os.path.join(out_dir, 'env_World_radiance')
    log = os.path.join(out_dir, 'tools.log')
    code, seconds = run(cmft_args(args.cmft, scaled, base, face, threads, opencl, args.input_gamma), log, out_dir)
    with open(log, encoding='utf-8', errors='replace') as f:
        info = parse_cmft_log(f.read(), int(float(face)))
    rec = {'opencl': opencl, 'cmft_exit': code, 'cmft_seconds': round(seconds, 2), 'cmft': info,
           'hdr': {}, 'jpg': {}, 'errors': []}
    if code == 'timed out':
        rec['errors'].append(f'cmft did not finish in {TIMEOUT} s')
        return rec
    for mip, (w, h) in enumerate(sizes):           # write_probes.py: "Remove size extensions in file name"
        src = f'{base}_{mip}_{w}x{h}.hdr'
        if not os.path.isfile(src):
            rec['errors'].append(f'cmft wrote no {os.path.basename(src)}')
            return rec
        os.replace(src, f'{base}_{mip}.hdr')
    for mip in range(mip_count):
        hdr = f'{base}_{mip}.hdr'
        rec['hdr'][mip] = sha(hdr)
        run(tool_command(args.kraffiti) + ['from=' + hdr, 'to=' + f'{base}_{mip}.jpg', 'format=jpg'], log, out_dir)
    for i in range(2):                              # write_probes.py: "Scale from (4x2 to 1x1>"
        last = f'{base}_{mip_count - 1 + i}.jpg'
        run(tool_command(args.kraffiti) + ['from=' + last, 'to=' + f'{base}_{mip_count + i}.jpg', 'scale=0.5',
                                           'format=jpg'], log, out_dir)
    for mip in range(mip_count + 2):
        jpg = f'{base}_{mip}.jpg'
        if os.path.isfile(jpg):
            rec['jpg'][mip] = sha(jpg)
        else:
            rec['errors'].append(f'kraffiti wrote no {os.path.basename(jpg)}')
    return rec


def distinct(runs, kind, mip):
    return len({r[kind].get(mip) for r in runs if r[kind].get(mip)})


def summarise(args, runs_by_mode, recode, exports, plan, threads):
    face, mip_count, _ = plan
    summary = {'input': args.input, 'input_sha256': sha(args.input), 'runs_per_mode': args.runs,
               'threads': threads, 'modes': {}, 'kraffiti_recode': recode, 'exports': {}}
    for mode, runs in runs_by_mode.items():
        mips = sorted({m for r in runs for m in r['jpg']})
        m = {'distinct_hdr': {k: distinct(runs, 'hdr', k) for k in range(mip_count)},
             'distinct_jpg': {k: distinct(runs, 'jpg', k) for k in mips},
             'mip0_split': [r['cmft']['mip0'] for r in runs],
             'opencl_device': sorted({r['cmft']['device'] or '' for r in runs}),
             'errors': sorted({e for r in runs for e in r['errors']}),
             'cmft_exit_codes': sorted({str(r['cmft_exit']) for r in runs})}
        # kraffiti is a function of its .hdr: runs with the same .hdr must have the same .jpg
        m['jpg_follows_hdr'] = all(
            (a['hdr'].get(k) == b['hdr'].get(k)) <= (a['jpg'].get(k) == b['jpg'].get(k))
            for a in runs for b in runs for k in range(mip_count))
        firsts = {}
        diffs = []
        for i, r in enumerate(runs):
            h = r['hdr'].get(0)
            if h and h not in firsts:
                firsts[h] = i
        keys = list(firsts.values())
        for j in keys[1:]:
            d = hdr_difference(os.path.join(runs[keys[0]]['dir'], 'env_World_radiance_0.hdr'),
                               os.path.join(runs[j]['dir'], 'env_World_radiance_0.hdr'))
            diffs.append(dict(d, runs=[keys[0] + 1, j + 1]))
        m['mip0_hdr_differences'] = diffs
        summary['modes'][mode] = m
    for name, folder in exports.items():
        found = {}
        for mip in range(mip_count + 2):
            path = os.path.join(folder, f'env_World_radiance_{mip}.jpg')
            if not os.path.isfile(path):
                continue
            h = sha(path)
            found[mip] = [f'{mode} run {i + 1}' for mode, runs in runs_by_mode.items()
                          for i, r in enumerate(runs) if r['jpg'].get(mip) == h]
        inp = os.path.join(folder, 'env_World_radiance.jpg')
        summary['exports'][name] = {'folder': folder, 'input_matches': os.path.isfile(inp) and sha(inp) == summary['input_sha256'],
                                    'mips_reproduced_by': found}
    return summary


def verdict(s):
    lines = []
    on, off = s['modes'].get('opencl'), s['modes'].get('cpu')
    rec = s['kraffiti_recode']
    if rec:
        lines.append('kraffiti JPEG coding: ' + ('deterministic (the same .hdr gave the same .jpg '
                                                f"{rec['times']} times)" if rec['distinct'] == 1 else
                                                f"NOT deterministic ({rec['distinct']} different .jpg from one .hdr)"))
    for name, m in (('OpenCL on (Armory default)', on), ('OpenCL off', off)):
        if not m:
            continue
        if m['errors']:
            lines.append(f"{name}: errors: {m['errors']}")
            continue
        varying = [k for k, n in m['distinct_hdr'].items() if n > 1]
        if varying:
            lines.append(f"{name}: cmft output (.hdr) varies between runs in mips {varying}; "
                         f"mip-0 task split per run {[(x['gpu'], x['cpu']) for x in m['mip0_split']]} (GPU, CPU)")
        else:
            lines.append(f"{name}: cmft output (.hdr) identical in all {s['runs_per_mode']} runs")
        jv = [k for k, n in m['distinct_jpg'].items() if n > 1]
        lines.append(f"{name}: radiance JPEGs " + (f'vary in mips {jv}' if jv else 'identical in every run')
                     + ('' if m['jpg_follows_hdr'] else '; a JPEG differed although its .hdr did not'))
        if name.startswith('OpenCL on') and not (m['opencl_device'] and any(m['opencl_device'])):
            lines.append('OpenCL on: cmft reported no OpenCL device, so it ran on the CPU only')
    for name, e in s['exports'].items():
        rep = e['mips_reproduced_by']
        missing = [k for k, v in rep.items() if not v]
        lines.append(f"export {name}: input map {'matches' if e['input_matches'] else 'DIFFERS from'} the input used; "
                     + ('every radiance JPEG reproduced by a run' if not missing else
                        f'mips {missing} not reproduced by any run'))
    return lines


def write_markdown(path, s, lines):
    out = ['# Radiance-map repeat test', '',
           f"Input: `{s['input']}` (sha256 {s['input_sha256'][:16]}...), {s['runs_per_mode']} runs per mode, "
           f"{s['threads'][0]} CPU threads ({s['threads'][1]}).", '', '## Verdict', '']
    out += [f'- {x}' for x in lines]
    for mode, m in s['modes'].items():
        out += ['', f'## {mode}', '', f"OpenCL device: {', '.join(d or '(none)' for d in m['opencl_device'])}; "
                f"cmft exit codes {m['cmft_exit_codes']}", '',
                '| mip | different .hdr | different .jpg |', '|---|---|---|']
        for k in sorted(m['distinct_jpg']):
            out.append(f"| {k} | {m['distinct_hdr'].get(k, '(kraffiti scale)')} | {m['distinct_jpg'][k]} |")
        out += ['', 'Mip-0 faces filtered per run (GPU, CPU): '
                + ', '.join(f"({x['gpu']}, {x['cpu']})" for x in m['mip0_split'])]
        for d in m['mip0_hdr_differences']:
            out.append(f"- mip-0 .hdr of runs {d['runs'][0]} and {d['runs'][1]}: {d.get('pixels_differing')} of "
                       f"{d.get('pixels')} pixels differ, largest relative difference {d.get('max_relative', 0):.3g}, "
                       f"region {d.get('bbox')}")
    out += ['', '## Exports', '']
    for name, e in s['exports'].items():
        out.append(f"- {name} (`{e['folder']}`):")
        for k, v in e['mips_reproduced_by'].items():
            out.append(f"  - mip {k}: {', '.join(v) if v else 'not reproduced by any run'}")
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sdk', required=True, help='the SDK copy whose cmft and kraffiti the suite used')
    ap.add_argument('--results', help='the suite\'s results folder (the one with RESULTS.md)')
    ap.add_argument('--phase', default='gameplay_forward')
    ap.add_argument('--input', help='cmft input map; default: the Fuzion export of --phase')
    ap.add_argument('--export', action='append', default=[], metavar='NAME=FOLDER',
                    help='an envmaps folder whose radiance JPEGs to look for; default: stock and Fuzion of --phase')
    ap.add_argument('--out', required=True, help='a new folder for the runs')
    ap.add_argument('--runs', type=int, default=6)
    ap.add_argument('--modes', default='opencl,cpu', help='opencl, cpu or both (comma-separated)')
    ap.add_argument('--recode', type=int, default=5, help='times to convert one .hdr again with kraffiti')
    ap.add_argument('--threads', type=int, help='cmft CPU threads; default: as Armory computes it')
    ap.add_argument('--input-gamma', default='1.0', help="write_probes' inputGammaNumerator (1.0 for world probes)")
    ap.add_argument('--cmft', help='replace the SDK\'s cmft (a .py file runs with this Python)')
    ap.add_argument('--kraffiti', help='replace the SDK\'s kraffiti')
    ap.add_argument('--timeout', type=int, default=TIMEOUT, help='seconds before a cmft or kraffiti run is stopped')
    args = ap.parse_args(argv)
    globals()['TIMEOUT'] = args.timeout

    cmft, kraffiti = sdk_programs(args.sdk)
    args.cmft, args.kraffiti = args.cmft or cmft, args.kraffiti or kraffiti
    exports = {}
    if args.results:
        for side in ('stock', 'fuzion'):
            folder = os.path.join(args.results, side, args.phase, ENVMAPS)
            if os.path.isdir(folder):
                exports[side] = folder
    for item in args.export:
        name, _, folder = item.partition('=')
        exports[name] = folder
    if not args.input and 'fuzion' in exports:
        args.input = os.path.join(exports['fuzion'], 'env_World_radiance.jpg')
    for what, path in (('cmft', args.cmft), ('kraffiti', args.kraffiti), ('input map', args.input)):
        if not path or not os.path.isfile(path):
            ap.error(f'{what} not found: {path}')
    if os.path.exists(args.out) and os.listdir(args.out):
        ap.error(f'--out must be a new or empty folder: {args.out}')
    os.makedirs(args.out, exist_ok=True)

    threads = (args.threads, 'given') if args.threads else physical_cores()
    plan = mip_plan(jpeg_width(args.input))
    modes = [m.strip() for m in args.modes.split(',') if m.strip()]
    runs_by_mode = {}
    for mode in modes:
        runs = []
        for i in range(args.runs):
            d = os.path.join(args.out, f'{mode}-{i + 1}')
            r = one_run(args, d, mode == 'opencl', threads[0], plan)
            r['dir'] = d
            runs.append(r)
            print(f"{mode} run {i + 1}: cmft {r['cmft_seconds']} s, mip-0 faces GPU {r['cmft']['mip0']['gpu']} "
                  f"CPU {r['cmft']['mip0']['cpu']}, mip-0 .hdr {r['hdr'].get(0, '-')[:12]}, "
                  f".jpg {r['jpg'].get(0, '-')[:12]}{' ERRORS ' + str(r['errors']) if r['errors'] else ''}", flush=True)
        runs_by_mode[mode] = runs

    recode = None
    first = next((r for runs in runs_by_mode.values() for r in runs if r['hdr'].get(0)), None)
    if first and args.recode > 0:
        hashes = set()
        d = os.path.join(args.out, 'recode')
        os.makedirs(d)
        for i in range(args.recode):
            target = os.path.join(d, f'mip0-{i + 1}.jpg')
            run(tool_command(args.kraffiti) + ['from=' + os.path.join(first['dir'], 'env_World_radiance_0.hdr'),
                                               'to=' + target, 'format=jpg'], os.path.join(d, 'tools.log'), d)
            hashes.add(sha(target) if os.path.isfile(target) else None)
        recode = {'times': args.recode, 'distinct': len(hashes - {None}), 'failed': None in hashes,
                  'same_as_run': first['jpg'].get(0) in hashes}

    s = summarise(args, runs_by_mode, recode, exports, plan, threads)
    s['runs'] = {mode: runs for mode, runs in runs_by_mode.items()}
    lines = verdict(s)
    s['verdict'] = lines
    with open(os.path.join(args.out, 'envmap_repeat.json'), 'w', encoding='utf-8') as f:
        json.dump(s, f, indent=1)
    write_markdown(os.path.join(args.out, 'ENVMAP_REPEAT.md'), s, lines)
    print('\n'.join(['', 'Verdict:'] + ['  ' + x for x in lines]))
    print(f"\nWritten: {os.path.join(args.out, 'ENVMAP_REPEAT.md')} and envmap_repeat.json")
    return 0


if __name__ == '__main__':
    sys.exit(main())
