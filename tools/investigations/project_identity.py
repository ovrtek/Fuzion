"""Exports a copy of a real Armory project (AV TEST) with the stock SDK and
with a Fuzion SDK, and compares the two exports file by file.

Fuzion's rule for projects without Goo-node materials, AV TEST included, is
that they export byte for byte as stock Armory (D9, D13, D15, D16-D20).
The test suite checks it on its own synthetic scenes; this tool checks it on
the real project, without changing it:

  - the whole project folder is copied (its build_* folders and .git left
    out: Armory writes the former, reads neither) into --out, which must not
    be inside the project folder; each export opens its own copy;
  - linked libraries and images whose relative paths point outside the
    project folder are pointed at the originals, in memory only (read, never
    saved), the same way on both sides;
  - a fingerprint of every file of the project folder (path, size,
    modification time) is taken before and after; the run fails if anything
    changed;
  - Python writes no bytecode into the SDK copies;
  - Blender runs with an isolated profile inside --out.

Driver (any Python 3):

  py tools\\investigations\\project_identity.py --blender <goo-engine blender.exe>
      --blend <project.blend> --stock-sdk <stock copy> --fuzion-sdk <Fuzion SDK> --out <folder>

`--fuzion-setting NAME` (repeatable) switches a Fuzion project setting on
for the Fuzion export only, in the copy's memory (for example
fz_ortho_world_fill, C20): a project without Goo-node materials must still
export as stock does. Only registered settings named fz_* are accepted.

writes <out>/PROJECT_IDENTITY.md and <out>/project_identity.json. Exit code 0:
identical (apart from the env-map differences run_tests also accepts:
Blender's JPEG comment metadata and cmft's run-to-run jitter in radiance
maps); 1: the exports differ, or a side failed; 2: usage error.

The Blender side (`--export`, one SDK) is what the driver runs in Blender.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True  # read the SDK copies without adding __pycache__ to them

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SKIP_TOP = ('.git',)


def inside(path, folder):
    path, folder = os.path.normcase(os.path.abspath(path)), os.path.normcase(os.path.abspath(folder))
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def fingerprint(root):
    """relative path -> [size, mtime_ns] of every file under root."""
    out = {}
    for d, dirs, files in os.walk(root):
        for f in files:
            p = os.path.join(d, f)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            out[os.path.relpath(p, root).replace(os.sep, '/')] = [st.st_size, st.st_mtime_ns]
    return out


def copy_project(src, dest):
    def ignore(folder, names):
        if os.path.normcase(os.path.abspath(folder)) != os.path.normcase(os.path.abspath(src)):
            return []
        return [n for n in names if n in SKIP_TOP or n.startswith('build_')]
    if os.path.exists(dest):
        shutil.rmtree(dest)
    shutil.copytree(src, dest, ignore=ignore)


# --------------------------------------------------------------------------
# Blender side
# --------------------------------------------------------------------------
def point_outside_paths_at_originals(bpy, src_dir):
    """Libraries and images with a relative path that leaves the project
    folder do not exist next to the copy: point them at the originals (in
    memory; nothing is saved)."""
    rows = []
    for coll, kind in ((bpy.data.libraries, 'library'), (bpy.data.images, 'image')):
        for idb in coll:
            path = getattr(idb, 'filepath', '') or ''
            if not path.startswith('//') or getattr(idb, 'library', None) is not None:
                continue
            original = os.path.normpath(os.path.join(src_dir, path[2:].replace('\\', os.sep).replace('/', os.sep)))
            if inside(original, src_dir):
                continue  # copied with the folder
            rows.append({'kind': kind, 'name': idb.name, 'path': path, 'original': original,
                         'found': os.path.exists(original)})
            if os.path.exists(original):
                idb.filepath = original
                if kind == 'library':
                    idb.reload()
    return rows


def blender_export(a):
    import bpy
    import addon_utils
    sdk = os.path.abspath(a.sdk)
    out = os.path.abspath(a.out)
    blend = os.path.abspath(a.blend)
    src_dir = os.path.dirname(blend)
    report = {'sdk': sdk, 'blend': blend, 'blender': bpy.app.version_string,
              'goo_engine': hasattr(bpy.types, 'ShaderNodeShaderInfo'), 'warnings': [], 'steps': []}
    project = os.path.join(out, 'project')
    copy_project(src_dir, project)
    copy = os.path.join(project, os.path.basename(blend))

    # Armory from this SDK, as the test harness registers it
    addons = os.path.join(out, 'addons')
    os.makedirs(addons, exist_ok=True)
    shutil.copy(os.path.join(sdk, 'armory.py'), os.path.join(addons, 'armory.py'))
    sys.path.insert(0, addons)
    os.environ['ARMSDK'] = sdk
    if addon_utils.enable('armory', default_set=True, persistent=True, handle_error=None) is None:
        raise SystemExit('could not enable the Armory add-on from ' + sdk)
    bpy.context.preferences.addons['armory'].preferences.sdk_path = sdk
    sys.modules['armory'].apply_unix_permissions = lambda _sdk: None  # never change the SDK copy
    sys.modules['armory'].restart_armory(bpy.context)

    bpy.ops.wm.open_mainfile(filepath=copy, load_ui=False, use_scripts=False)
    report['outside_paths'] = point_outside_paths_at_originals(bpy, src_dir)

    import arm.assets as assets
    import arm.log
    import arm.make as make
    import arm.make_state as state
    import arm.utils
    orig_warn = arm.log.warn

    def warn(text):
        report['warnings'].append(str(text))
        return orig_warn(text)
    arm.log.warn = warn
    report['toon'] = toon_record(bpy)
    state.target, state.is_play, state.is_publish, state.is_export = 'krom', False, False, False
    if 'Arm' not in bpy.data.worlds:  # a project never opened with Armory
        import arm.props
        arm.props.create_wrd()
    arm.utils.check_default_props()  # as Armory's Play, Build and Publish buttons do
    scene = arm.utils.get_active_scene()
    if scene.camera is None:  # as arm.make.build does
        scene.camera = next((o for o in scene.objects if o.type == 'CAMERA'), None)
    wrd = bpy.data.worlds['Arm']
    report['settings'] = {}
    for name in a.fuzion_setting or []:
        if not name.startswith('fz_') or not hasattr(bpy.types.World, name):
            raise SystemExit(f'--fuzion-setting {name}: not a registered Fuzion project setting of {sdk}')
        setattr(wrd, name, True)  # in memory only: the copy is never saved
        report['settings'][name] = bool(getattr(wrd, name))
    report['cameras'] = sorted({f"{o.name}: {o.data.type}" for s in bpy.data.scenes
                                if getattr(s, 'arm_export', True) for o in s.objects if o.type == 'CAMERA'})
    report['background'] = getattr(wrd.arm_rplist[wrd.arm_rplist_index], 'rp_background', None) \
        if len(wrd.arm_rplist) else None
    fp = arm.utils.get_fp()
    os.chdir(fp)
    os.makedirs(os.path.join('Sources', arm.utils.safestr(wrd.arm_project_package)), exist_ok=True)
    previous = assets.invalidate_enabled
    assets.invalidate_enabled = False  # as Armory's Play, Build and Publish do (Fuzion H1)
    try:
        make.export_data(fp, arm.utils.get_sdk_path())
    finally:
        assets.invalidate_enabled = previous
    build_dir = arm.utils.get_fp_build()
    report['build_dir'] = os.path.abspath(build_dir)
    report['output_hashes'] = hash_outputs(os.path.abspath(build_dir))
    with open(os.path.join(out, 'export.json'), 'w', encoding='utf-8') as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
    print(f'[project-identity] exported {len(report["output_hashes"])} files with {sdk}')


def toon_record(bpy):
    """Goo-node and Toon BSDF materials, and what the SDK's node_meta and the
    Fuzion extension (if this SDK has them) decide about each Toon BSDF."""
    import importlib.util
    import arm.material.node_meta as nm
    rec = {'materials_with_toon': [], 'toon_nodes_to_extension': {}, 'project_has_goo_nodes': None,
           'goo_node_materials': []}
    has_ext = importlib.util.find_spec('fuzion_armory') is not None
    litnodes = None
    if has_ext:
        from fuzion_armory import litnodes
        rec['project_has_goo_nodes'] = litnodes.project_has_goo_nodes()
    for m in bpy.data.materials:
        if not (m.users and m.use_nodes and m.node_tree):
            continue
        if litnodes is not None and litnodes.is_goo_node(m):
            rec['goo_node_materials'].append(m.name)
        for n in m.node_tree.nodes:
            if n.type == 'BSDF_TOON':
                if m.name not in rec['materials_with_toon']:
                    rec['materials_with_toon'].append(m.name)
                rec['toon_nodes_to_extension'][f'{m.name}/{n.name}'] = (
                    bool(nm.is_extension_node(n)) if hasattr(nm, 'is_extension_node') else None)
    return rec


def hash_outputs(build_dir):
    """sha256 of every generated file (compiled/ and the project's Sources/),
    keyed as the test harness keys them (relative to the project folder)."""
    import hashlib
    hashes = {}
    project = os.path.dirname(build_dir)
    for root in (os.path.join(build_dir, 'compiled'), os.path.join(project, 'Sources')):
        for d, _, fs in os.walk(root):
            for f in fs:
                p = os.path.join(d, f)
                with open(p, 'rb') as fh:
                    hashes[os.path.relpath(p, project).replace(os.sep, '/')] = hashlib.sha256(fh.read()).hexdigest()
    return dict(sorted(hashes.items()))


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------
def run_side(a, side, sdk):
    sys.path.insert(0, os.path.join(REPO, 'tools', 'tests'))
    import run_tests
    out = os.path.join(os.path.abspath(a.out), side)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    env = run_tests.isolated_env(os.path.join(os.path.abspath(a.out), '_isolated_profile', side))
    script_args = ['--export', '--blend', os.path.abspath(a.blend), '--sdk', os.path.abspath(sdk), '--out', out]
    for name in (a.fuzion_setting or []) if side == 'fuzion' else []:
        script_args += ['--fuzion-setting', name]
    cmd = run_tests.blender_cmd(a, os.path.abspath(__file__), script_args)
    log = os.path.join(os.path.abspath(a.out), side + '.log')
    with open(log, 'w', encoding='utf-8') as fh:
        r = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT, env=env, timeout=a.timeout)
    path = os.path.join(out, 'export.json')
    if r.returncode != 0 or not os.path.isfile(path):
        return {'failed': f'Blender exited with {r.returncode}; see {log}'}
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def compare(stock, fuzion, generator):
    sys.path.insert(0, os.path.join(REPO, 'tools', 'tests'))
    import run_tests
    hs, hf = stock['output_hashes'], fuzion['output_hashes']
    diff = sorted(k for k in set(hs) | set(hf) if hs.get(k) != hf.get(k))
    metadata_only, cmft, rejected = run_tests.explain_envmaps(stock, fuzion, diff, generator)
    unexpected = [k for k in diff if k not in metadata_only and k not in cmft]
    # C9 (patch 0006): the compositor shader may carry the inactive
    # _CToneStandard block; stock projects cannot select the Standard
    # tonemap, so the define itself is never allowed here; D13's light
    # limits only in a project with Goo-node materials (run_tests.c9_only)
    goo = bool((fuzion.get('toon') or {}).get('project_has_goo_nodes'))
    c9 = {}
    for k in [k for k in unexpected if k in hs and k in hf]:
        what = run_tests.c9_only(os.path.dirname(stock['build_dir']), os.path.dirname(fuzion['build_dir']), k,
                                 define_allowed=False, max_lights_allowed=goo)
        if what:
            c9[k] = what
    unexpected = [k for k in unexpected if k not in c9]
    return {'files': len(hf), 'differences': diff, 'unexplained': unexpected, 'c9_only': c9,
            'envmap_metadata_only': metadata_only, 'envmap_cmft_jitter': cmft, 'envmap_not_explained': rejected,
            'only_in_stock': sorted(set(hs) - set(hf)), 'only_in_fuzion': sorted(set(hf) - set(hs))}


def report_md(res):
    lines = ['# Project export identity (stock Armory vs Fuzion)', '',
             f"Project: `{res['blend']}` (exported from copies; the project folder is "
             f"{'unchanged' if res['project_unchanged'] else 'CHANGED, see project_identity.json'})",
             f"Blender: {res.get('blender')}", f"Stock SDK: `{res['stock_sdk']}`", f"Fuzion SDK: `{res['fuzion_sdk']}`"]
    settings = (res.get('fuzion') or {}).get('settings') or {}
    lines.append('Fuzion settings switched on for the Fuzion export: '
                 + (', '.join(f'`{k}` ({v})' for k, v in sorted(settings.items())) or 'none'))
    lines.append(f"Cameras: {', '.join((res.get('fuzion') or {}).get('cameras') or []) or 'none'}; "
                 f"Armory background: {(res.get('fuzion') or {}).get('background')}")
    lines.append('')
    for side in ('stock', 'fuzion'):
        r = res[side]
        if r.get('failed'):
            lines.append(f'- **{side} export failed:** {r["failed"]}')
    cmp_ = res.get('comparison')
    if cmp_:
        verdict = ('DIFFERENT' if cmp_['unexplained'] else 'IDENTICAL' if not cmp_['differences']
                   else 'IDENTICAL apart from the explained differences below')
        lines += [f"## Verdict: {verdict}", '',
                  f"{cmp_['files']} files compared; {len(cmp_['differences'])} differ, "
                  f"{len(cmp_['unexplained'])} not explained."]
        if cmp_['envmap_metadata_only']:
            lines.append(f"- Env maps that differ only in Blender's JPEG comment metadata: "
                         f"{', '.join(sorted(cmp_['envmap_metadata_only']))}")
        for k, what in sorted((cmp_.get('c9_only') or {}).items()):
            lines.append(f'- `{k}`: {what} (C9, patch 0006)')
        if cmp_['envmap_cmft_jitter']:
            lines.append(f"- Radiance maps within cmft's run-to-run jitter: {', '.join(sorted(cmp_['envmap_cmft_jitter']))}")
        for k in cmp_['unexplained'][:50]:
            lines.append(f'- differs: `{k}`')
        lines.append('')
    fz = (res['fuzion'] or {}).get('toon') or {}
    if fz.get('project_has_goo_nodes'):
        lines += ['**This project has Goo-node materials.** Fuzion is meant to change such projects '
                  '(D9, D11, D13, D15-D20), so differences here are expected and are not defects by '
                  'themselves; the byte-identity rule covers projects without Goo-node materials.', '']
    lines += ['## Goo-node and Toon BSDF materials (Fuzion SDK)', '',
              f"- Goo-node materials: {', '.join(fz.get('goo_node_materials') or []) or 'none'}",
              f"- Project has Goo-node materials (Fuzion's rule for D13, D15, D16-D20): {fz.get('project_has_goo_nodes')}",
              f"- Toon BSDF materials: {', '.join(fz.get('materials_with_toon') or []) or 'none'}"]
    handled = {k: v for k, v in (fz.get('toon_nodes_to_extension') or {}).items() if v}
    lines.append(f"- Toon BSDFs Fuzion shades (D18): {', '.join(sorted(handled)) or 'none'}")
    ws, wf = set((res['stock'] or {}).get('warnings') or []), set((res['fuzion'] or {}).get('warnings') or [])
    lines += ['', '## Export warnings', '',
              f'- Same warnings on both SDKs: {ws == wf} ({len(wf)} on Fuzion)']
    for w in sorted(ws - wf)[:20]:
        lines.append(f'- stock only: {w}')
    for w in sorted(wf - ws)[:20]:
        lines.append(f'- Fuzion only: {w}')
    outside = (res['fuzion'] or {}).get('outside_paths') or []
    if outside:
        lines += ['', '## Files outside the project folder (read from the originals)', '']
        lines += [f"- {o['kind']} `{o['path']}` -> `{o['original']}` (found: {o['found']})" for o in outside]
    return '\n'.join(lines) + '\n'


def driver(a):
    blend = os.path.abspath(a.blend)
    src_dir = os.path.dirname(blend)
    if inside(a.out, src_dir):
        raise SystemExit(f'--out {os.path.abspath(a.out)} is inside the project folder {src_dir}; choose another')
    for sdk in (a.stock_sdk, a.fuzion_sdk):
        if inside(sdk, src_dir) or inside(src_dir, sdk):
            raise SystemExit('the SDK copies and the project folder must not contain each other')
    os.makedirs(a.out, exist_ok=True)
    sys.path.insert(0, os.path.join(REPO, 'tools', 'tests'))
    __import__('run_tests')  # puts tools/parity and tools/baseline on the path
    import envmap_compare
    before = fingerprint(src_dir)
    res = {'blend': blend, 'stock_sdk': os.path.abspath(a.stock_sdk), 'fuzion_sdk': os.path.abspath(a.fuzion_sdk)}
    res['stock'] = run_side(a, 'stock', a.stock_sdk)
    res['fuzion'] = run_side(a, 'fuzion', a.fuzion_sdk)
    after = fingerprint(src_dir)
    res['project_unchanged'] = before == after
    res['project_changes'] = sorted(set(before) ^ set(after) | {k for k in before if k in after and before[k] != after[k]})[:50]
    res['blender'] = (res['fuzion'] or {}).get('blender') or (res['stock'] or {}).get('blender')
    if not res['stock'].get('failed') and not res['fuzion'].get('failed'):
        res['comparison'] = compare(res['stock'], res['fuzion'],
                                    envmap_compare.generator_identical(a.stock_sdk, a.fuzion_sdk))
    with open(os.path.join(a.out, 'project_identity.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    text = report_md(res)
    with open(os.path.join(a.out, 'PROJECT_IDENTITY.md'), 'w', encoding='utf-8') as fh:
        fh.write(text)
    print(text)
    ok = (res['project_unchanged'] and res.get('comparison') is not None
          and not res['comparison']['unexplained'])
    return 0 if ok else 1


def main(argv=None):
    if argv is None:
        argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--blend', required=True, help="the project's .blend (never opened or changed; copies are)")
    ap.add_argument('--out', required=True, help='a folder outside the project folder')
    ap.add_argument('--export', action='store_true', help='(Blender side) export a copy with --sdk')
    ap.add_argument('--sdk', help='(Blender side) the SDK copy to export with')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--blender', help='Blender / Goo Engine executable')
    g.add_argument('--python', help='Python interpreter with the bpy module')
    ap.add_argument('--stock-sdk', help='stock ArmorySDK copy (make_fuzion_sdk.py --stock)')
    ap.add_argument('--fuzion-sdk', help='Fuzion SDK copy (make_fuzion_sdk.py)')
    ap.add_argument('--timeout', type=float, default=3600.0, help='seconds per export')
    ap.add_argument('--fuzion-setting', action='append', metavar='NAME',
                    help='switch this Fuzion project setting on for the Fuzion export only (repeatable)')
    a = ap.parse_args(argv)
    if a.export:
        if not a.sdk:
            ap.error('--export needs --sdk')
        return blender_export(a)
    if not (a.blender or a.python) or not a.stock_sdk or not a.fuzion_sdk:
        ap.error('need --blender (or --python), --stock-sdk and --fuzion-sdk')
    return driver(a)


if __name__ == '__main__':
    code = main()
    if isinstance(code, int):
        sys.exit(code)
