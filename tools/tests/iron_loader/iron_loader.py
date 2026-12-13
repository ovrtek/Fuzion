#!/usr/bin/env python3
"""Fuzion Engine - run an SDK's Iron scene-data loaders under Node.js (C10).

Builds IronLoaderTest.hx against the SDK's own Kha (Krom backend) and Iron
sources with the defines khamake passes for Krom, runs it under Node.js with
krom_stub.js serving Krom.loadBlob from disk, and checks what Iron produced:

* irradiance cases go through iron.data.Probe.setIrradiance (the C10 crash
  site): JSON and ArmPack files with the 27 spherical-harmonics coefficients,
  plus invalid files (too few values, a non-number, no coefficients);
* scene cases go through iron.data.Data.getSceneRaw for exported .json/.arm
  scene, mesh, action and shader-data files: every field SceneFormat.hx
  declares as a kha.arrays typed array must arrive as one, holding the values
  the file holds, and every object transform must load (Mat4.fromFloat32Array).

    python tools/tests/iron_loader/iron_loader.py --sdk <SDK> --work <dir> [--scene-dir <dir> ...]

Kha: --kha, else <SDK>/Kha.
Haxe: --haxe, else <Kha>/Tools/<platform>/haxe(.exe), else PATH.
Node: --node, else <SDK>/nodejs/node(.exe | -linux64 | -osx), else PATH.
Prints one JSON document; run_tests.py turns it into c10.* results.

Written for Fuzion; MIT, see docs/PROVENANCE.md.
"""
import argparse
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import struct
import subprocess
import sys

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'baseline'))
import armpack_read  # noqa: E402

KIND = {'Float32Array': 0, 'Uint32Array': 1, 'Int16Array': 2, 'Array<Float32Array>': 3}
KIND_NAME = {v: k for k, v in KIND.items()}

# The coefficients of the user's Windows export (Goo Engine 4.4.3, gameplay
# scene world, env_World_irradiance.json): a real cmft result, 3 bands x RGB.
SH_FIXTURE = [
    0.4448635037224474, 0.4448635037224474, 0.4448635037224474,
    3.06127912066e-07, 3.06127912066e-07, 3.06127912066e-07,
    -6.023908753371e-06, -6.023908753371e-06, -6.023908753371e-06,
    -1.6875716223695e-06, -1.6875716223695e-06, -1.6875716223695e-06,
    -4.417494407e-08, -4.417494407e-08, -4.417494407e-08,
    1.221551843455e-07, 1.221551843455e-07, 1.221551843455e-07,
    -1.289967694083e-06, -1.289967694083e-06, -1.289967694083e-06,
    -2.1261345333305e-06, -2.1261345333305e-06, -2.1261345333305e-06,
    1.148995468174e-06, 1.148995468174e-06, 1.148995468174e-06,
]

# Defines khamake's KromExporter passes (graphics API: any; it does not affect
# the data loaders). kha_output is unused: the output path names the
# resources folder.
PAINTER_SHADERS = [f'painter_{k}_{s}' for k in ('image', 'colored', 'text', 'video') for s in ('frag', 'vert')]

KROM_DEFINES = ['sys_krom', 'sys_g1', 'sys_g2', 'sys_g3', 'sys_g4', 'sys_a1', 'sys_a2',
                'kha_js', 'kha_krom', 'kha_krom_js', 'kha_direct3d11', 'kha_g1', 'kha_g2',
                'kha_g3', 'kha_g4', 'kha_a1', 'kha_a2',
                # Armory's khafile always sets the voxel define; without it Iron
                # would reference the generated Main class.
                'rp_voxels=Off']


def f32(x):
    return struct.unpack('<f', struct.pack('<f', x))[0]


# --------------------------------------------------------------------------
# SceneFormat.hx -> which fields Iron types as kha.arrays typed arrays.
# --------------------------------------------------------------------------
def parse_scene_format(path):
    """{typedef: {field: type}} for the JS branch of SceneFormat.hx."""
    with open(path, encoding='utf-8') as f:
        src = f.read()
    types = {}
    for m in re.finditer(r'#if js\s*\ntypedef (\w+) = \{\s*\n#else.*?#end\s*\n(.*?)\n\}', src, re.S):
        fields = {}
        for fm in re.finditer(r'^\s*(?:@:optional\s+)?public var (\w+)\s*:\s*([^;]+);', m.group(2), re.M):
            fields[fm.group(1)] = re.sub(r'\s+', '', fm.group(2))
        types[m.group(1)] = fields
    return types


def typed_field_rules(types):
    """Rules {"field": kind} or {"parent/field": kind}: what Iron expects where.

    A field name gets a plain rule when every array-typed declaration of that
    name has the same typed-array kind; otherwise (e.g. "values") one rule per
    parent field that holds the declaring typedef.
    """
    def base(t):
        t = re.sub(r'^Null<(.*)>$', r'\1', t)
        return t
    parents = {name: [] for name in types}
    for tname, fields in types.items():
        for fname, ftype in fields.items():
            inner = re.sub(r'^Array<(.*)>$', r'\1', base(ftype))
            if inner in parents:
                parents[inner].append(fname)
    parents['TSceneFormat'].append('')
    occurrences = {}
    for tname, fields in types.items():
        for fname, ftype in fields.items():
            t = base(ftype)
            if t in KIND:
                occurrences.setdefault(fname, []).append((tname, KIND[t]))
            elif t.startswith('Array<') or t in ('Dynamic', 'Any'):
                occurrences.setdefault(fname, []).append((tname, None))
    rules, unreachable = {}, []
    for fname, occ in sorted(occurrences.items()):
        typed = [(t, k) for t, k in occ if k is not None]
        if not typed:
            continue
        if len({k for _, k in occ}) == 1:
            rules[fname] = typed[0][1]
            continue
        for tname, k in typed:
            if not parents[tname]:
                unreachable.append(f'{tname}.{fname}')
            for p in parents[tname]:
                rules[f'{p}/{fname}'] = k
    return rules, unreachable


def parse_patch_rules(data_hx_text):
    """The field table of Data.jsonTypedArrayKind (sdk/patches/0004), or None if absent.

    Returns (kind(parent, field) -> int, set of field names it converts).
    """
    m = re.search(r'static function jsonTypedArrayKind\(parentKey: String, key: String\): Int \{(.*?)\n\t\}',
                  data_hx_text, re.S)
    if not m:
        return None
    plain, by_parent = {}, {}
    for cm in re.finditer(r'case (.+?):\s*(.+?);', m.group(1), re.S):
        labels = re.findall(r'"(\w+)"', cm.group(1))
        expr = cm.group(2).strip()
        if re.fullmatch(r'-?\d+', expr):
            for label in labels:
                plain[label] = int(expr)
        else:  # parentKey == "a" ? x : (parentKey == "b" ? y : z)
            conds = {p: int(k) for p, k in re.findall(r'parentKey == "(\w+)" \? (\d+)', expr)}
            default = int(re.findall(r'(\d+)\)*\s*$', expr)[0])
            for label in labels:
                by_parent[label] = (conds, default)

    def kind(parent, field):
        if field in by_parent:
            conds, default = by_parent[field]
            return conds.get(parent, default)
        return plain.get(field, -1)
    return kind, set(plain) | set(by_parent)


def compare_patch_rules(kind, names, rules):
    """Differences between the patch's table and the rules derived from SceneFormat.hx."""
    problems = []
    for key, want in sorted(rules.items()):
        parent, _, field = key.rpartition('/')
        got = kind(parent if parent else '<any>', field)
        if got != want:
            problems.append(f'{key}: patch converts to {KIND_NAME.get(got, "nothing")}, SceneFormat declares {KIND_NAME[want]}')
    declared = {k.rpartition('/')[2] for k in rules}
    for extra in sorted(names - declared):
        problems.append(f'{extra}: converted by the patch but not a typed array in SceneFormat.hx')
    return problems


# --------------------------------------------------------------------------
# Expected values: walk the source file the way IronLoaderTest.walk does.
# --------------------------------------------------------------------------
def kind_of(rules, parent, field):
    k = rules.get(f'{parent}/{field}')
    return k if k is not None else rules.get(field)


def expected_fields(data, rules):
    out = {}

    def as_number(kind, v):
        if kind == 0:
            return f32(float(v))
        if kind == 1:
            return int(v) & 0xffffffff
        return ((int(v) + 0x8000) & 0xffff) - 0x8000

    def add(v, kind, path):
        if isinstance(v, list):
            vals = [as_number(kind, x) for x in v]
            out[path] = {'kind': kind, 'length': len(vals), 'sum': math.fsum(vals),
                         'armpack_kind': getattr(v, 'kind', None)}
        else:
            out[path] = {'kind': kind, 'length': None, 'sum': None, 'armpack_kind': None}

    def walk(node, key, path):
        if isinstance(node, list):
            for i, e in enumerate(node):
                if isinstance(e, (dict, list)):
                    walk(e, key, f'{path}[{i}]')
            return
        if isinstance(node, armpack_read.TypedArray):
            return
        for f, v in node.items():
            if not isinstance(v, (dict, list)):
                continue
            kind = kind_of(rules, key, f)
            if kind is None:
                walk(v, f, f'{path}.{f}')
            elif kind == 3:
                for i, e in enumerate(v if isinstance(v, list) else []):
                    add(e, 0, f'{path}.{f}[{i}]')
            else:
                add(v, kind, f'{path}.{f}')
    walk(data, '', '')
    return out


def load_source(path):
    if path.endswith('.json'):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return armpack_read.read_file(path)


# --------------------------------------------------------------------------
# Tools.
# --------------------------------------------------------------------------
def platform_dir():
    s = platform.system()
    if s == 'Windows':
        return 'windows_x64'
    if s == 'Darwin':
        return 'macos'
    return 'linux_arm64' if platform.machine() in ('aarch64', 'arm64') else 'linux_x64'


def find_haxe(kha, given):
    if given:
        return given
    exe = 'haxe.exe' if os.name == 'nt' else 'haxe'
    p = os.path.join(kha, 'Tools', platform_dir(), exe)
    return p if os.path.isfile(p) else shutil.which('haxe')


def find_node(sdk, given):
    if given:
        return given
    names = {'Windows': 'node.exe', 'Darwin': 'node-osx'}.get(platform.system(), 'node-linux64')
    p = os.path.join(sdk, 'nodejs', names)
    return p if os.path.isfile(p) else shutil.which('node')


def build(sdk, kha, haxe, work):
    """Compile IronLoaderTest.hx against <kha> and <sdk>'s Iron. Returns (js path, log)."""
    out_dir = os.path.join(work, 'krom')
    res_dir = os.path.join(work, 'krom-resources')  # Kha's AssetsBuilder reads files.json here
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(res_dir, exist_ok=True)
    # Kha's ShadersBuilder macro gives kha.Shaders one field per shader listed
    # in files.json, and kha.graphics4.Graphics2 (typed because Iron imports
    # it) names the painter shaders. The test never starts kha.System, so
    # Shaders.init() never reads these placeholder files.
    files = []
    for name in PAINTER_SHADERS:
        fname = name + '.glsl'
        with open(os.path.join(res_dir, fname), 'w', encoding='utf-8') as f:
            f.write('// placeholder for the Iron loader test\n')
        files.append({'name': name, 'files': [fname], 'file_sizes': [1], 'type': 'shader', 'inputs': [], 'outputs': [],
                      'uniforms': [], 'types': []})
    with open(os.path.join(res_dir, 'files.json'), 'w', encoding='utf-8') as f:
        json.dump({'files': files}, f)
    js = os.path.join(out_dir, 'iron_loader_test.js')
    if os.path.exists(js):
        os.remove(js)
    cmd = [haxe, '-cp', HERE,
           '-cp', os.path.join(kha, 'Sources'),
           '-cp', os.path.join(kha, 'Backends', 'Krom'),
           '-cp', os.path.join(sdk, 'armory', 'Sources'),
           '-main', 'IronLoaderTest', '-js', js, '-dce', 'full', '-D', 'js-es=6']
    for d in KROM_DEFINES:
        cmd += ['-D', d]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    log = ' '.join(cmd) + '\n' + p.stdout + p.stderr
    return (js if p.returncode == 0 and os.path.isfile(js) else None), log


def run(node, js, spec_path):
    p = subprocess.run([node, os.path.join(HERE, 'krom_stub.js'), js, spec_path],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600)
    for line in p.stdout.splitlines():
        if line.startswith('IRON_LOADER_RESULTS '):
            return json.loads(line[len('IRON_LOADER_RESULTS '):]), p.stdout + p.stderr
    return None, p.stdout + p.stderr


# --------------------------------------------------------------------------
# Cases.
# --------------------------------------------------------------------------
def load_sdk_armpack(sdk):
    """The SDK's own Python packer (armory/blender/arm/lib/armpack.py); needs numpy."""
    path = os.path.join(sdk, 'armory', 'blender', 'arm', 'lib', 'armpack.py')
    spec = importlib.util.spec_from_file_location('fuzion_sdk_armpack', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write_json_like_armory(path, obj):
    # arm.utils.write_arm with "Binary Scene Data" off.
    with open(path, 'w', encoding='utf-8') as f:
        f.write(json.dumps(obj, sort_keys=True, indent=4))


def irradiance_cases(sdk, fixtures):
    """(case, expectation) pairs. expectation: ('values', [27 floats]) or ('error', regex)."""
    os.makedirs(fixtures, exist_ok=True)
    cases = []

    def json_case(name, obj, expect):
        p = os.path.join(fixtures, name + '_irradiance.json')
        write_json_like_armory(p, obj)
        cases.append(({'name': name, 'kind': 'irradiance', 'ref': p.replace('\\', '/')}, expect))

    json_case('sh27_json', {'irradiance': SH_FIXTURE}, ('values', SH_FIXTURE))
    json_case('sh28_json_padded', {'irradiance': SH_FIXTURE + [0.0]}, ('values', SH_FIXTURE))
    json_case('sh26_json_truncated', {'irradiance': SH_FIXTURE[:26]}, ('error', r'26 values, expected 27'))
    json_case('sh_json_non_number', {'irradiance': SH_FIXTURE[:5] + ['x'] + SH_FIXTURE[6:]},
              ('error', r'non-numeric'))
    json_case('sh_json_missing', {'name': 'no coefficients'}, ('error', r'0 values, expected 27'))
    try:
        armpack = load_sdk_armpack(sdk)
    except ImportError as e:  # numpy missing
        cases.append(({'name': 'sh27_armpack', 'kind': 'skip', 'ref': ''}, ('skip', f'SDK armpack.py needs numpy: {e}')))
        return cases

    def arm_case(name, obj, expect):
        base = os.path.join(fixtures, name + '_irradiance')
        with open(base + '.arm', 'wb') as f:
            f.write(armpack.packb(obj))
        # TProbeData.irradiance names the file without ".arm" in binary mode.
        cases.append(({'name': name, 'kind': 'irradiance', 'ref': base.replace('\\', '/')}, expect))

    arm_case('sh27_armpack', {'irradiance': SH_FIXTURE}, ('values', SH_FIXTURE))
    arm_case('sh26_armpack_truncated', {'irradiance': SH_FIXTURE[:26]}, ('error', r'26 values, expected 27'))
    return cases


def scene_files(dirs):
    files = []
    for d in dirs:
        for root, _, names in os.walk(d):
            for n in sorted(names):
                if n.endswith(('.json', '.arm')) and n != 'files.json':
                    files.append(os.path.join(root, n))
    return sorted(set(files))


def evaluate_irradiance(result, expect):
    kind, want = expect
    if kind == 'values':
        if result.get('error') or not result.get('completed'):
            return False, result.get('error') or 'Probe never called back'
        vals = result.get('values') or []
        if len(vals) != 28:
            return False, f'irradiance buffer has {len(vals)} floats, expected 28'
        bad = [i for i in range(27) if vals[i] != f32(want[i])]
        if bad:
            return False, f'coefficient {bad[0]} is {vals[bad[0]]}, expected {f32(want[bad[0]])}'
        if vals[27] != 0.0:
            return False, f'padding float 27 is {vals[27]}, expected 0'
        return True, '27 coefficients equal the file (float32), padding 0'
    if result.get('completed'):
        return False, 'loaded without an error'
    err = result.get('error') or ''
    if re.search(want, err):
        return True, err
    return False, f'error {err!r} does not match /{want}/'


def evaluate_scene(result, path, rules):
    if result.get('error'):
        return False, result['error'], {}
    if not result.get('completed'):
        return False, 'Data.getSceneRaw never called back', {}
    expected = expected_fields(load_source(path), rules)
    got = {f['path']: f for f in result.get('fields', [])}
    problems = []
    stats = {'typed_fields': len(expected), 'objects': result.get('objects', 0)}
    for p, e in sorted(expected.items()):
        g = got.get(p)
        if g is None:
            problems.append(f'{p}: not seen by the loader')
            continue
        if g.get('error'):
            problems.append(f'{p}: {g["error"]}')
            continue
        if not g.get('typed'):
            if (g.get('plain_length') or 0) == 0:
                continue  # an empty plain array: Iron reads no element (ArmPack decodes [] like this)
            problems.append(f'{p}: plain Array({g.get("plain_length")}) where Iron expects {KIND_NAME[e["kind"]]}')
            continue
        if e['length'] is not None and g.get('length') != e['length']:
            problems.append(f'{p}: length {g.get("length")}, file has {e["length"]}')
            continue
        if e['sum'] is not None and not math.isclose(g.get('sum', 0.0), e['sum'], rel_tol=1e-9, abs_tol=1e-9):
            problems.append(f'{p}: values differ from the file (sum {g.get("sum")} vs {e["sum"]})')
    for t in result.get('transform_errors', []):
        problems.append(f'transform: {t}')
    ok = not problems
    detail = (f'{stats["typed_fields"]} typed fields, {stats["objects"]} object transforms read'
              if ok else '; '.join(problems[:4]) + (f' (+{len(problems) - 4} more)' if len(problems) > 4 else ''))
    return ok, detail, stats


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sdk', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--scene-dir', action='append', default=[],
                    help='folder of exported .json/.arm scene data (repeatable)')
    ap.add_argument('--kha', help='Kha checkout (default <SDK>/Kha, the one Armory compiles with)')
    ap.add_argument('--haxe')
    ap.add_argument('--node')
    ap.add_argument('--out', help='also write the JSON report here')
    args = ap.parse_args(argv)
    sdk = os.path.abspath(args.sdk)
    work = os.path.abspath(args.work)
    os.makedirs(work, exist_ok=True)
    report = {'sdk': sdk, 'cases': [], 'tools': {}}

    def finish(status, detail=''):
        report['status'] = status
        report['detail'] = detail
        text = json.dumps(report, indent=1)
        if args.out:
            with open(args.out, 'w', encoding='utf-8') as f:
                f.write(text)
        print(text)
        return 0 if status == 'ran' else 2

    kha = os.path.abspath(args.kha) if args.kha else os.path.join(sdk, 'Kha')
    haxe, node = find_haxe(kha, args.haxe), find_node(sdk, args.node)
    report['tools'] = {'haxe': haxe, 'node': node, 'kha': kha}
    if not os.path.isfile(os.path.join(kha, 'Backends', 'Krom', 'kha', 'arrays', 'ByteArray.hx')):
        return finish('skipped', f'no Kha Krom backend at {kha}')
    if not haxe or not node:
        return finish('skipped', f'needs Haxe and Node.js (haxe: {haxe}, node: {node})')
    sf = os.path.join(sdk, 'armory', 'Sources', 'iron', 'data', 'SceneFormat.hx')
    rules, unreachable = typed_field_rules(parse_scene_format(sf))
    report['typed_field_rules'] = rules
    report['unreachable_typed_fields'] = unreachable
    with open(os.path.join(sdk, 'armory', 'Sources', 'iron', 'data', 'Data.hx'), encoding='utf-8') as f:
        patch = parse_patch_rules(f.read())
    report['has_c10_fix'] = patch is not None
    if patch is not None:
        report['patch_rule_problems'] = compare_patch_rules(patch[0], patch[1], rules)
    js, log = build(sdk, kha, haxe, work)
    with open(os.path.join(work, 'build.log'), 'w', encoding='utf-8') as f:
        f.write(log)
    if js is None:
        return finish('build_failed', log[-3000:])

    pairs = irradiance_cases(sdk, os.path.join(work, 'fixtures'))
    scenes = scene_files(args.scene_dir)
    for i, p in enumerate(scenes):
        pairs.append(({'name': f'scene:{os.path.basename(p)}#{i}', 'kind': 'scene',
                       'ref': p.replace('\\', '/')}, ('scene', p)))
    runnable = [c for c, e in pairs if c['kind'] != 'skip']
    spec_path = os.path.join(work, 'cases.json')
    with open(spec_path, 'w', encoding='utf-8') as f:
        json.dump({'cases': runnable, 'typed_fields': rules}, f, indent=1)
    results, run_log = run(node, js, spec_path)
    with open(os.path.join(work, 'run.log'), 'w', encoding='utf-8') as f:
        f.write(run_log)
    if results is None:
        return finish('run_failed', run_log[-3000:])
    by_name = {r['name']: r for r in results}
    for case, expect in pairs:
        entry = {'name': case['name'], 'kind': case['kind'], 'ref': case['ref']}
        if case['kind'] == 'skip':
            entry.update(ok=None, detail=expect[1])
        elif case['kind'] == 'irradiance':
            r = by_name[case['name']]
            entry['ok'], entry['detail'] = evaluate_irradiance(r, expect)
            entry['error'] = r.get('error')
        else:
            r = by_name[case['name']]
            entry['ok'], entry['detail'], entry['stats'] = evaluate_scene(r, expect[1], rules)
            entry['error'] = r.get('error')
        report['cases'].append(entry)
    return finish('ran')


if __name__ == '__main__':
    sys.exit(main())
