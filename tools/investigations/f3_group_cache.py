"""F3 diagnostic (follow-up of H11 E5, no fix): does Armory's build cache
keep a Shader Info material's shader after a change that moves Fuzion's
canonical light-group bits, so the material's baked group constants no
longer match the lights' exported group values?

Background (docs/phase3/H11_RESULTS.md section 9):
  * Fuzion writes each grouped Shader Info node's light and shadow sets into
    the fragment shader as ivec4 constants (nodes/shader_info.py), from the
    canonical mapping of the export (groups.py: names of the exported lights'
    groups, sorted). Lights carry their sets as scene data (fz_groups_*),
    which every export rewrites.
  * Armory rewrites a material's shader only when the shader file is missing
    or the material's arm_cached flag is clear (material/make_shader.py
    write_shader). The flag is cleared by the material's signature changing
    (node types, links and unlinked socket values; patches 0013 and 0015 add
    their suffixes), by Armory's depsgraph handler seeing the material
    updated, or by Clean. The canonical mapping is in none of them.

Each step exports the same project into the same build folder, with the
cache on, world probes off (they do not touch material shaders), and the
grouped Shader Info materials' flags set at the exporter's entry to what an
interactive session would leave (as the D18 Toon cache check does):

  fresh          first export: shaders written, constants match the mapping
  again_cached   nothing changed, flags set: shaders kept (the cache is used)
  shift_cached   a new group name that sorts first added to one exported
                 light (every named bit moves up one), flags set (no material
                 was edited; also what H11's G2 loop leaves on real Goo):
                 are the shaders kept with the old constants?
  shift_cleared  the same project, flags clear (what Armory's handler leaves
                 when it sees the materials updated, for example after Goo's
                 resync rewrote their bits, or after Clean): shaders rewritten?
  unshift_cached the name removed again (mapping back to fresh's), flags set

For each step and grouped material: whether the shader file was written,
whether its fz_shader_info_g constants equal the ones the export's own
mapping gives, the material signature, and the exported light sets.

The harness's helpers (Shader Info and light-group stand-ins, the infogroups
scene, Armory registration) are loaded from tools/baseline/fuzion_baseline.py
without running its main(); the harness file is read, not changed.

Usage (Blender 4.4/4.5 `bpy` module, or a Blender binary with --python):
    python f3_group_cache.py --sdk <Fuzion SDK copy> --out <empty dir>
Writes <out>/f3_group_cache.json and prints a summary. Exit code 0 when the
run completed (whatever it found), 1 when it could not run.
"""
import argparse
import json
import os
import re
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.normpath(os.path.join(HERE, '..', 'baseline', 'fuzion_baseline.py'))
PHASE = 'lit_s2r_infogroups_forward'
NEW_NAME = '!F3 first'  # '!' (U+0021) sorts before every name the scene uses
CALL = re.compile(r'fz_shader_info_g\(([^;]*)\);')
IVEC = re.compile(r'ivec4\((-?\d+), (-?\d+), (-?\d+), (-?\d+)\)')


def load_harness(sdk, out):
    """The harness module's namespace, without its module-level main() call
    and the hard exit after it (its last top-level `main()` line onwards)."""
    lines = open(HARNESS, encoding='utf-8').read().split('\n')
    at = [i for i, ln in enumerate(lines) if ln == 'main()']
    if len(at) != 1 or any(ln and not ln.startswith(('#', 'sys.', 'os._exit')) for ln in lines[at[0] + 1:]):
        raise RuntimeError(f'{HARNESS}: no single top-level main() followed only by the exit; not loading it')
    body = '\n'.join(lines[:at[0]])
    sys.argv = [HARNESS, '--', '--sdk', sdk, '--out', out, '--phase', PHASE, '--skip-world-probes']
    ns = {'__name__': 'fuzion_baseline_f3', '__file__': HARNESS}
    exec(compile(body + '\n', HARNESS, 'exec'), ns)  # noqa: S102 - the repository's own harness
    return ns


def shader_constants(path):
    """[(light set halves, shadow set halves)] of every fz_shader_info_g call."""
    if not os.path.isfile(path):
        return None
    out = []
    for m in CALL.finditer(open(path, encoding='utf-8').read()):
        v = [tuple(int(x) for x in t) for t in IVEC.findall(m.group(1))]
        if len(v) == 4:
            out.append([list(v[0] + v[1]), list(v[2] + v[3])])
    return out


def expected_constants(material, groups, info_types):
    """The same, from this moment's canonical mapping (one per grouped node)."""
    mapping = groups.mapping_for(groups.exported_lights())
    light_sets = {o.name: mapping.light_set(o.data) for o in groups.exported_lights()}
    out = []
    for node in material.node_tree.nodes:
        if node.bl_idname not in info_types:
            continue
        ls, ss = mapping.owner_sets(groups.node_owner(node, material))
        unlit, unshadowed = groups.excluded_lights(light_sets, ls, ss)
        if unlit or unshadowed:
            out.append([groups.halves(ls), groups.halves(ss)])
    return sorted(out)


def exported_light_sets(build_dir):
    """{light data name: [fz_groups_0..3]} from the exported scene data (JSON)."""
    res = {}
    assets = os.path.join(build_dir, 'compiled', 'Assets')
    for fn in sorted(os.listdir(assets)) if os.path.isdir(assets) else []:
        if not fn.endswith('.json'):
            continue
        try:
            data = json.load(open(os.path.join(assets, fn), encoding='utf-8'))
        except (ValueError, UnicodeDecodeError):
            continue
        for ld in (data.get('light_datas') or []) if isinstance(data, dict) else []:
            res[ld.get('name')] = [ld.get(f'fz_groups_{i}') for i in range(4)]
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sdk', required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
    sdk, out = os.path.abspath(args.sdk), os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)
    rec = {'harness': HARNESS, 'sdk': sdk, 'phase': PHASE, 'new_name': NEW_NAME, 'steps': [], 'error': None}
    try:
        h = load_harness(sdk, out)
        import bpy
        h['register_armory']()
        h['hook_armory']()
        h['build_s2r_scene']('infogroups', 'forward')
        info_id, kind = h['shader_info_node_type']()
        rec['shader_info_node'] = [info_id, kind]
        rec['blender'] = bpy.app.version_string
        blend = os.path.join(out, PHASE, 'project', 'f3.blend')
        os.makedirs(os.path.dirname(blend), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=blend)
        import arm.exporter as ex
        import arm.utils
        import fuzion_armory.groups as groups
        arm.utils.check_default_props()
        wrd = bpy.data.worlds['Arm']
        wrd.arm_cache_build = True
        info_types = {info_id, 'ShaderNodeShaderInfo'}
        mats = sorted(m.name for m in bpy.data.materials
                      if m.node_tree and any(n.bl_idname in info_types for n in m.node_tree.nodes))
        rec['info_materials'] = mats
        lights = groups.exported_lights()
        target = sorted(lights, key=lambda o: o.name)[0]
        rec['shifted_light'] = target.name
        flag = {'set': None}
        held = {}
        original = ex.ArmoryExporter.__dict__['export_scene']

        def export_scene(cls, *a, **k):
            held['flags_at_entry'] = {m: bool(bpy.data.materials[m].arm_cached) for m in mats}
            if flag['set'] is not None:
                for m in mats:
                    bpy.data.materials[m].arm_cached = flag['set']
            return original.__func__(cls, *a, **k)

        def shift(on):
            g = target.data.light_groups.groups
            i = g.find(NEW_NAME)
            if on and i < 0:
                g.add().name = NEW_NAME
            elif not on and i >= 0:
                g.remove(i)

        ex.ArmoryExporter.export_scene = classmethod(export_scene)
        sentinel = 1_000_000_000 * 10 ** 9
        try:
            for name, shifted, set_flags in (('fresh', False, None), ('again_cached', False, True),
                                             ('shift_cached', True, True), ('shift_cleared', True, False),
                                             ('unshift_cached', False, True)):
                shift(shifted)
                flag['set'] = set_flags
                build = arm.utils.get_fp_build()
                paths = {m: os.path.join(build, 'compiled', 'Shaders', f'{m}_mesh.frag.glsl') for m in mats}
                existed = {m: os.path.isfile(p) for m, p in paths.items()}
                for m, p in paths.items():
                    if existed[m]:
                        os.utime(p, ns=(sentinel, sentinel))
                held.clear()
                mapping_names = groups.mapping_for(groups.exported_lights()).__dict__.get('names')
                build = h['armory_export']()
                per = {}
                for m in mats:
                    got = shader_constants(paths[m])
                    want = expected_constants(bpy.data.materials[m], groups, info_types)
                    per[m] = {'written': (not existed[m]) or os.stat(paths[m]).st_mtime_ns != sentinel,
                              'grouped_calls': None if got is None else len(got),
                              'constants_match_mapping': None if got is None else sorted(got) == want,
                              'shader_constants': got, 'mapping_constants': want,
                              'signature_tail': bpy.data.materials[m].signature[-48:]}
                rec['steps'].append({'step': name, 'shifted': shifted, 'flags_set_at_entry': set_flags,
                                     'flags_at_entry_before_override': held.get('flags_at_entry'),
                                     'mapping_names': list(mapping_names) if mapping_names else None,
                                     'materials': per, 'light_sets': exported_light_sets(build)})
        finally:
            ex.ArmoryExporter.export_scene = original
    except Exception:  # noqa: BLE001 - report, do not hide
        rec['error'] = traceback.format_exc()
    path = os.path.join(out, 'f3_group_cache.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(rec, f, indent=1, default=str)
    print(f'[f3] report: {path}')
    if rec['error']:
        print(rec['error'])
        return 1
    print(f"[f3] {rec.get('blender')}  Shader Info node: {rec.get('shader_info_node')}  "
          f"grouped materials: {len(rec.get('info_materials') or [])}  shifted light: {rec.get('shifted_light')}")
    print(f"{'step':16} {'written':>9} {'stale':>7} {'match':>7}  signature unchanged")
    sig0 = None
    for s in rec['steps']:
        per = s['materials'].values()
        grouped = [p for p in per if p['grouped_calls']]
        sigs = tuple(p['signature_tail'] for p in s['materials'].values())
        sig0 = sig0 or sigs
        print(f"{s['step']:16} {sum(p['written'] for p in grouped):>4}/{len(grouped):<4} "
              f"{sum(p['constants_match_mapping'] is False for p in grouped):>7} "
              f"{sum(p['constants_match_mapping'] is True for p in grouped):>7}  {sigs == sig0}")
    return 0


if __name__ == '__main__':
    code = main()
    sys.stdout.flush()
    os._exit(code)  # bpy module: skip interpreter teardown of Blender state
