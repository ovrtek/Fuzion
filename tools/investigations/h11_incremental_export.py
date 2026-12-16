#!/usr/bin/env python3
"""H11 S2b step 4 (docs/phase3/D29_DESIGN.md section 5): after an edit in
a session where Goo Engine's light-group handler and Armory's depsgraph
handler are both installed, does Armory's next incremental export give what
a clean export of the edited scene gives? Investigation only: it changes no
project, SDK or installation, and it is not a fix.

Two modes, as h11_handler_loop.py:

  driver   python3 h11_incremental_export.py --python <bpy python> | --blender <exe>
                  --sdk <Armory SDK copy> --out <new folder>
                  [--set inc|inc-f3|inc-sweep] [--recursion-limits lo:hi]
           Runs each case in its own process with the same safeguards as
           h11_handler_loop.py (isolated Blender profile and TEMP inside the
           case folder, time limit, memory cap, SDK fingerprint after every
           case, stop rules), and writes summary.json and summary.md.
           Once a case is recorded it deletes the case's project folder
           (the saved scene and its build: up to about 200 MB) unless
           --keep-build is given; the stale files are kept in <case>/kept.
           inc-sweep runs natural_math_op, natural_mesh_material and
           f3_natural_f3_op; with --recursion-limits it shows whether the
           parity of the loop's depth decides what an export writes.

  worker   (started by the driver) in one Blender process:
             1. registers Armory as the test harness does, so its handler is
                appended after Goo's, as in a normal session;
             2. builds a disposable scene (plain, or the gate 2b light-group
                scene for F3), saves it into the case folder, turns the
                build cache on and the world probes off;
             3. one Goo sync and an update, as a file load does;
             4. export 1 into the case's build folder;
             5. the edit, then an update, as the editor's event loop does;
             6. export 2 into the same folder (the incremental build);
             7. Armory's Clean, then export 3 (a fresh export of the
                edited scene);
           and records which files export 2 rewrote, which differ between
           export 2 and export 3 (stale output, kept with a decoded diff),
           the cache flags at each step, the handler errors printed in each
           step, and whether each mesh object's size in the exported scene
           file matches the object's geometry at the time of that export.
           The *_clean2 cases run Armory's Clean before export 2 as well.

Handler modes (what Armory's handler is):
  natural       Armory's real handler, after Goo's (the stock arrangement)
  armory_dg     a diagnostic variant reading the depsgraph Blender passes
                (D29 option b1; h11_handler_loop.py's armory_dg, not a fix)
  armory_alone  Goo's handler removed (what plain Blender users have)

Edits, scene "plain" (both SDKs): none (control), math_op (a Math node's
operation: a node setting the material signature does not see), mesh (a
vertex), mesh_material (both), light (a light's energy).
Edits, scene "infogroups" (Fuzion SDK only; F3): none, f3_op (Goo's New Light
Group operator on a light: its group, "LightGroup", sorts before the scene's
g000-g080, so every named bit moves), f3_rename (the light group that sorts
last renamed to sort first, through the name field the UI shows), f3_py (a
group that sorts first added by assignment, as f3_group_cache.py does).

On stock Blender, --standin-for-goo installs an export-neutral stand-in for
Goo's handler (it rewrites, to their own values, properties Armory does not
export: Material.diffuse_color and Light.volume_factor) and stands in for
Goo's operator and rename; that checks the tool, not Goo.
"""
import argparse
import hashlib
import json
import os
import platform
import shutil
import sys
import time
import traceback

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import h11_handler_loop as h11  # noqa: E402  (same folder: limits, fingerprints, handler variants)

PLAIN_EDITS = ('none', 'math_op', 'mesh', 'mesh_material', 'light')
F3_EDITS = ('none', 'f3_op', 'f3_rename', 'f3_py')
MODES = ('natural', 'armory_dg', 'armory_alone')
SETS = {
    'inc': [{'name': f'{m}_{e}', 'mode': m, 'edit': e, 'scene': 'plain'} for m in MODES for e in PLAIN_EDITS] +
    # Armory's Clean between the edit and export 2: is the stale object size
    # (see dims_check) a cache effect or one of export order?
    [{'name': f'{m}_mesh_clean2', 'mode': m, 'edit': 'mesh', 'scene': 'plain', 'clean2': True}
     for m in ('natural', 'armory_alone')],
    'inc-f3': [{'name': f'f3_{m}_{e}', 'mode': m, 'edit': e, 'scene': 'infogroups'} for m in MODES for e in F3_EDITS],
}
# With --recursion-limits: does the parity of the loop's depth (H11 S1/S2)
# decide whether flags survive into an export? Fuzion SDK (the F3 case).
SETS['inc-sweep'] = [c for c in SETS['inc'] if c['name'] in ('natural_math_op', 'natural_mesh_material')] + \
    [c for c in SETS['inc-f3'] if c['name'] == 'f3_natural_f3_op']
STEPS = ('setup', 'export1', 'edit', 'export2', 'clean_export3')
MARK = 'H11-INC-STEP'
SENTINEL_NS = 1_000_000_000 * 10 ** 9


# ==========================================================================
# Worker
# ==========================================================================
def worker(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--worker', action='store_true')
    ap.add_argument('--mode', required=True, choices=MODES)
    ap.add_argument('--edit', required=True)
    ap.add_argument('--scene', required=True, choices=('plain', 'infogroups'))
    ap.add_argument('--standin-for-goo', action='store_true')
    ap.add_argument('--clean-before-export2', action='store_true')
    ap.add_argument('--sdk', required=True)
    ap.add_argument('--case-dir', required=True)
    ap.add_argument('--json', required=True)
    ap.add_argument('--recursion-limit', type=int, default=0)
    a = ap.parse_args(argv)
    out = {'mode': a.mode, 'edit': a.edit, 'scene': a.scene, 'notes': [], 'steps': {}}
    if a.recursion_limit:
        sys.setrecursionlimit(a.recursion_limit)  # moves where the deepest failure lands, at export time too
    try:
        run_worker(a, out)
    except BaseException as e:  # record, then still write the JSON
        out['worker_error'] = ''.join(traceback.format_exception(type(e), e, e.__traceback__))
    with open(a.json, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True, default=str)
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)


def mark(step, what):
    sys.stderr.write(f'{MARK} {what} {step}\n')
    sys.stderr.flush()


def run_worker(a, out):
    import f3_group_cache as f3
    h = f3.load_harness(a.sdk, a.case_dir)
    import bpy
    is_goo = hasattr(bpy.types, 'ShaderNodeShaderInfo')
    goo_mod = sys.modules.get('goo_engine_light_groups') if is_goo else None
    out['env'] = {'blender': bpy.app.version_string, 'goo_engine': is_goo, 'python': sys.version.split()[0],
                  'recursion_limit': sys.getrecursionlimit(), 'platform': platform.platform(),
                  'build_hash': bpy.app.build_hash.decode('utf-8', 'replace')
                  if isinstance(bpy.app.build_hash, bytes) else bpy.app.build_hash}
    if is_goo and a.standin_for_goo:
        raise RuntimeError('--standin-for-goo is for stock Blender')
    if not is_goo and not a.standin_for_goo:
        raise RuntimeError("stock Blender has no Goo handler: pass --standin-for-goo (a check of the tool only)")
    if is_goo and goo_mod is None:
        raise RuntimeError('Goo Engine without its module goo_engine_light_groups')
    if a.scene == 'infogroups' and a.edit not in F3_EDITS or a.scene == 'plain' and a.edit not in PLAIN_EDITS:
        raise ValueError(f'edit {a.edit!r} does not belong to scene {a.scene!r}')

    mark('setup', 'BEGIN')
    # Armory registered as h11_handler_loop.py does it: its start-up chmod of
    # the SDK's binaries (Linux and macOS, H6) is disabled before the SDK path
    # is set, so the SDK is never changed. (The harness's own registration
    # sets the path first; harmless on Windows, where Armory skips the chmod.)
    h11.register_armory(a.sdk, os.path.join(a.case_dir, 'addons'), out)
    h['hook_armory']()
    import arm.handlers
    import arm.make
    import arm.utils
    if a.scene == 'infogroups':
        h['build_s2r_scene']('infogroups', 'forward')
        info_id, kind = h['shader_info_node_type']()
        out['shader_info_node'] = [info_id, kind]
    else:
        build_plain(bpy)
        info_id = None
    blend = os.path.join(a.case_dir, 'project', 'h11inc.blend')
    os.makedirs(os.path.dirname(blend), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=blend)
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_cache_build = True
    rpdat = arm.utils.get_rp()
    rpdat.arm_irradiance = False  # world probes do not touch material or mesh caches; no binaries needed
    rpdat.arm_radiance = False

    post = bpy.app.handlers.depsgraph_update_post
    out['handlers_after_registration'] = [h11.handler_name(x) for x in post]
    armory_handler = arm.handlers.on_depsgraph_update_post
    goo_handler = next((x for x in post if getattr(x, '__name__', '') == 'sync_dg_handler'), None)
    snapshot = {('m', m.name): tuple(m.diffuse_color) for m in bpy.data.materials}
    snapshot.update({('l', ld.name): ld.volume_factor for ld in bpy.data.lights})
    sync = (lambda: goo_mod.sync_light_groups()) if is_goo else (lambda: neutral_sync(bpy, snapshot))
    if not is_goo:
        standin = make_neutral_standin(bpy, snapshot)
        post.insert(post[:].index(armory_handler), standin)  # where Goo's sits: before Armory's
        goo_handler = standin
    if a.mode == 'armory_dg':
        variant, _ = h11.make_handler('armory_dg', None, armory_handler, {})
        post[post[:].index(armory_handler)] = variant
    elif a.mode == 'armory_alone':
        post.remove(goo_handler)
    out['handlers'] = [h11.handler_name(x) for x in post]

    # As a file load: Goo's load_post handler syncs, then the first update.
    sync()
    bpy.context.view_layer.update()
    mark('setup', 'END')

    import arm.exporter as ex
    original = ex.ArmoryExporter.__dict__['export_scene']
    seen = {}

    def export_scene(cls, *args, **kw):  # records the flags the exporter starts from; changes nothing
        seen.setdefault('flags_at_entry', flags(bpy))
        return original.__func__(cls, *args, **kw)
    ex.ArmoryExporter.export_scene = classmethod(export_scene)

    def export(step):
        seen.clear()
        before = flags(bpy)
        mark(step, 'BEGIN')
        t = time.perf_counter()
        hr = h11.headroom()
        build = h['armory_export']()
        rec = {'seconds': round(time.perf_counter() - t, 3), 'flags_before': before, 'headroom_at_call': hr,
               'flags_at_entry': seen.get('flags_at_entry'), 'flags_after': flags(bpy),
               'dimensions': dims_check(bpy, build)}
        mark(step, 'END')
        return build, rec

    try:
        build, out['steps']['export1'] = export('export1')
        snap1 = tree_hashes(build)
        set_sentinel(build)

        mark('edit', 'BEGIN')
        before = flags(bpy)
        out['edit_detail'] = apply_edit(bpy, a.edit, is_goo, sync)
        bpy.context.view_layer.update()
        out['steps']['edit'] = {'flags_before': before, 'flags_after': flags(bpy)}
        mark('edit', 'END')

        if a.clean_before_export2:
            arm.make.clean()
        build, out['steps']['export2'] = export('export2')
        snap2 = tree_hashes(build)
        out['steps']['export2']['rewritten'] = rewritten(build)
        if info_id:
            out['steps']['export2']['info_constants'] = info_constant_check(bpy, f3, build, info_id)

        kept2 = os.path.join(a.case_dir, 'kept', 'export2')
        shutil.copytree(os.path.join(build, 'compiled'), os.path.join(kept2, 'compiled'))
        mark('clean_export3', 'BEGIN')
        arm.make.clean()
        mark('clean_export3', 'END')
        build, out['steps']['export3'] = export('clean_export3')
        snap3 = tree_hashes(build)
        if info_id:
            out['steps']['export3']['info_constants'] = info_constant_check(bpy, f3, build, info_id)
    finally:
        ex.ArmoryExporter.export_scene = original

    files = sorted(set(snap1) | set(snap2) | set(snap3))
    out['files'] = len(files)
    out['changed_by_edit'] = [f for f in files if snap1.get(f) != snap3.get(f)]
    out['stale'] = [f for f in files if snap2.get(f) != snap3.get(f)]
    out['incremental_equals_fresh'] = not out['stale']
    # Keep only the stale files of export 2, next to export 3's versions.
    kept3 = os.path.join(a.case_dir, 'kept', 'export3')
    for rel, p in list(compiled_files(kept2)):
        if rel not in out['stale']:
            os.remove(p)
    for rel in out['stale']:
        src = os.path.join(build, rel)
        if os.path.isfile(src):
            os.makedirs(os.path.dirname(os.path.join(kept3, rel)), exist_ok=True)
            shutil.copy2(src, os.path.join(kept3, rel))
    out['stale_detail'] = {rel: file_diff(os.path.join(kept2, rel), os.path.join(kept3, rel)) for rel in out['stale']}


def build_plain(bpy):
    """Three quads with a material each (Principled BSDF whose Roughness
    comes from Value -> Math, so the Math operation is a node setting), two
    lights and a camera."""
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras):
        for idb in list(coll):
            coll.remove(idb)
    scene = bpy.context.scene
    for k, tag in enumerate('ABC'):
        me = bpy.data.meshes.new(f'H11_Mesh_{tag}')
        me.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [], [(0, 1, 2, 3)])
        mat = bpy.data.materials.new(f'H11_Mat_{tag}')
        mat.use_nodes = True
        nt = mat.node_tree
        bsdf = next(n for n in nt.nodes if n.bl_idname == 'ShaderNodeBsdfPrincipled')
        val = nt.nodes.new('ShaderNodeValue')
        val.outputs[0].default_value = 0.25 + 0.1 * k
        math = nt.nodes.new('ShaderNodeMath')
        math.name = 'H11_Math'
        math.operation = 'ADD'
        math.inputs[1].default_value = 0.2
        nt.links.new(val.outputs[0], math.inputs[0])
        nt.links.new(math.outputs[0], bsdf.inputs['Roughness'])
        me.materials.append(mat)
        ob = bpy.data.objects.new(f'H11_Obj_{tag}', me)
        ob.location.x = 2 * k
        scene.collection.objects.link(ob)
    for tag, ltype in (('Key', 'SUN'), ('Rim', 'POINT')):
        ld = bpy.data.lights.new(f'H11_Light_{tag}', ltype)
        ob = bpy.data.objects.new(f'H11_LightObj_{tag}', ld)
        ob.location = (1.0, -2.0, 3.0)
        scene.collection.objects.link(ob)
    cam = bpy.data.objects.new('H11_Camera', bpy.data.cameras.new('H11_Camera'))
    cam.location = (2.0, -6.0, 4.0)
    scene.collection.objects.link(cam)
    scene.camera = cam


def neutral_sync(bpy, snapshot):
    """The stand-in's sync: every material's and light's unexported property
    cleared, then set back (each write tags the owner, as Goo's bits do)."""
    for m in bpy.data.materials:
        want = snapshot.get(('m', m.name))
        if want is not None:
            m.diffuse_color = (0.0, 0.0, 0.0, 0.0)
            m.diffuse_color = want
    for ld in bpy.data.lights:
        want = snapshot.get(('l', ld.name))
        if want is not None:
            ld.volume_factor = 0.0
            ld.volume_factor = want


def make_neutral_standin(bpy, snapshot):
    def h11_neutral_standin(scene, depsgraph):
        if depsgraph.mode == 'RENDER':
            return
        for u in depsgraph.updates:
            if isinstance(u.id, (bpy.types.Material, bpy.types.Light)):
                neutral_sync(bpy, snapshot)
                return
    return h11_neutral_standin


def apply_edit(bpy, edit, is_goo, sync):
    if edit == 'none':
        return {}
    if edit in ('math_op', 'mesh_material'):
        bpy.data.materials['H11_Mat_A'].node_tree.nodes['H11_Math'].operation = 'MULTIPLY'
    if edit in ('mesh', 'mesh_material'):
        me = bpy.data.meshes['H11_Mesh_A']
        me.vertices[0].co.z = 0.25
        me.update()
    if edit == 'light':
        bpy.data.lights['H11_Light_Key'].energy = 3.5
    if edit in ('math_op', 'mesh', 'mesh_material', 'light'):
        return {}
    import fuzion_armory.groups as groups
    lights = sorted(groups.exported_lights(), key=lambda o: o.name)
    if edit == 'f3_op':
        target = lights[0]
        if is_goo:
            with bpy.context.temp_override(object=target):
                ret = bpy.ops.light_groups.new()
            if 'FINISHED' not in ret:
                raise RuntimeError(f'light_groups.new returned {ret}')
        else:  # the operator's steps on the stand-in: add, name, resync
            target.data.light_groups.groups.add().name = 'LightGroup'
            sync()
        return {'light': target.name, 'groups': [str(g.name) for g in target.data.light_groups.groups]}
    if edit == 'f3_rename':
        names = sorted({str(g.name) for o in lights for g in o.data.light_groups.groups})
        old, new = names[-1], '!F3 renamed'
        holder = next(o for o in lights if old in [str(g.name) for g in o.data.light_groups.groups])
        grp = holder.data.light_groups.groups[[str(g.name) for g in holder.data.light_groups.groups].index(old)]
        if is_goo:
            grp.viz_name = new  # Goo renames it on every owner and resyncs nothing
        else:
            for owner in owners_with_groups(bpy):
                for g in owner.light_groups.groups:
                    if str(g.name) == old:
                        g.name = new
        return {'renamed': [old, new], 'light': holder.name}
    if edit == 'f3_py':
        target = lights[0]
        target.data.light_groups.groups.add().name = f3_name()
        return {'light': target.name}
    raise ValueError(f'unknown edit {edit!r}')


def f3_name():
    import f3_group_cache as f3
    return f3.NEW_NAME


def owners_with_groups(bpy):
    for m in bpy.data.materials:
        if hasattr(m, 'light_groups'):
            yield m
        for n in (m.node_tree.nodes if m.node_tree else ()):
            if hasattr(n, 'light_groups'):
                yield n
    for ld in bpy.data.lights:
        if hasattr(ld, 'light_groups'):
            yield ld


def flags(bpy):
    return {f'{kind}:{idb.name}': bool(idb.arm_cached) for kind, coll in (('mat', bpy.data.materials),
                                                                        ('mesh', bpy.data.meshes))
            for idb in coll if hasattr(idb, 'arm_cached')}


def compiled_files(build):
    root = os.path.join(build, 'compiled')
    for d, dirs, files in os.walk(root):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(d, f)
            yield os.path.relpath(p, build).replace(os.sep, '/'), p


def tree_hashes(build):
    out = {}
    for rel, p in compiled_files(build):
        with open(p, 'rb') as f:
            out[rel] = hashlib.sha256(f.read()).hexdigest()
    return out


def set_sentinel(build):
    for _rel, p in compiled_files(build):
        os.utime(p, ns=(SENTINEL_NS, SENTINEL_NS))


def rewritten(build):
    return [rel for rel, p in compiled_files(build) if os.stat(p).st_mtime_ns != SENTINEL_NS]


def load_data(path):
    if path.endswith('.arm'):
        sys.path.insert(0, os.path.normpath(os.path.join(HERE, '..', 'baseline')))
        import armpack_read
        return armpack_read.read_file(path)
    if path.endswith('.json'):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return None


def data_diff(a, b, path='', out=None, limit=12):
    """Key paths where two decoded scene files differ (first few)."""
    out = [] if out is None else out
    if len(out) >= limit:
        return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                out.append([f'{path}/{k}', 'missing' if k not in a else a[k] if not isinstance(a[k], (dict, list)) else '...',
                            'missing' if k not in b else b[k] if not isinstance(b[k], (dict, list)) else '...'])
            else:
                data_diff(a[k], b[k], f'{path}/{k}', out, limit)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append([path, f'{len(a)} items', f'{len(b)} items'])
        named = all(isinstance(x, dict) and 'name' in x for x in a + b)
        if named:
            ia, ib = {x['name']: x for x in a}, {x['name']: x for x in b}
            for k in sorted(set(ia) | set(ib), key=str):
                if k in ia and k in ib:
                    data_diff(ia[k], ib[k], f'{path}[{k}]', out, limit)
                else:
                    out.append([f'{path}[{k}]', 'present' if k in ia else 'missing', 'present' if k in ib else 'missing'])
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    if isinstance(x, (dict, list)):
                        data_diff(x, y, f'{path}[{i}]', out, limit)
                    else:
                        out.append([f'{path}[{i}]', x, y])
                    if len(out) >= limit:
                        break
    elif a != b:
        out.append([path, a, b])
    return out


def file_diff(p2, p3):
    """What differs between export 2's and export 3's version of a file."""
    if not (os.path.isfile(p2) and os.path.isfile(p3)):
        return {'export2': os.path.isfile(p2), 'export3': os.path.isfile(p3)}
    try:
        d2, d3 = load_data(p2), load_data(p3)
    except Exception as e:  # noqa: BLE001 - recorded
        return {'error': f'{type(e).__name__}: {e}'}
    if d2 is not None:
        return {'paths': data_diff(d2, d3)}
    with open(p2, encoding='utf-8', errors='replace') as f2, open(p3, encoding='utf-8', errors='replace') as f3:
        l2, l3 = f2.read().splitlines(), f3.read().splitlines()
    first = next(([i + 1, x, y] for i, (x, y) in enumerate(zip(l2, l3)) if x != y), None)
    return {'lines': [len(l2), len(l3)], 'differing_lines': sum(1 for x, y in zip(l2, l3) if x != y),
            'first': first}


def geometry_dims(bobject):
    """An object's size as Armory's calc_aabb computes it, from the object's
    current bounding box (read only: arm_aabb is not written)."""
    from mathutils import Vector
    bb = [Vector(b) for b in bobject.bound_box]
    c = 0.125 * sum(bb, Vector())
    return [abs((bb[6][i] - bb[0][i]) / 2 + abs(c[i])) * 2 for i in range(3)]


def dims_check(bpy, build):
    """Mesh objects whose 'dimensions' in the exported scene file differ from
    their geometry when the export ran (Iron uses them for culling bounds and
    physics shapes)."""
    import arm.utils
    name = arm.utils.safestr(bpy.context.scene.name)
    path = next((p for p in (os.path.join(build, 'compiled', 'Assets', name + ext) for ext in ('.arm', '.json'))
                 if os.path.isfile(p)), None)
    if path is None:
        return {'error': 'scene file not found'}
    objs, todo = {}, list(load_data(path).get('objects', []))
    while todo:
        o = todo.pop()
        todo.extend(o.get('children') or [])
        bo = bpy.data.objects.get(o.get('name'))
        if bo is not None and bo.type == 'MESH' and 'dimensions' in o:
            geo = geometry_dims(bo)
            objs[o['name']] = {'exported': [round(float(x), 6) for x in o['dimensions']],
                               'geometry': [round(x, 6) for x in geo],
                               'match': all(abs(float(x) - y) <= 1e-5 for x, y in zip(o['dimensions'], geo))}
    return {'objects': objs, 'mismatched': sorted(k for k, v in objs.items() if not v['match'])}


def info_constant_check(bpy, f3, build, info_id):
    """F3: grouped Shader Info materials whose shader constants differ from
    the mapping of this moment (f3_group_cache.py's check)."""
    types = {info_id, 'ShaderNodeShaderInfo'}
    import fuzion_armory.groups as groups
    stale, grouped = [], 0
    for m in sorted(bpy.data.materials, key=lambda x: x.name):
        if not (m.node_tree and any(n.bl_idname in types for n in m.node_tree.nodes)):
            continue
        got = f3.shader_constants(os.path.join(build, 'compiled', 'Shaders', f'{m.name}_mesh.frag.glsl'))
        if not got:
            continue
        grouped += 1
        if sorted(got) != f3.expected_constants(m, groups, types):
            stale.append(m.name)
    return {'grouped_materials': grouped, 'stale_constants': stale}


# ==========================================================================
# Driver
# ==========================================================================
def parse_steps(text):
    """Handler errors printed between the step markers."""
    res = {s: {'handler_errors': 0, 'headers_without_detail': 0, 'lost_sys_stderr': 0} for s in STEPS}
    cur = None
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith(MARK):
            _, what, step = ln.split(' ', 2)
            cur = step if what == 'BEGIN' else None
            continue
        if cur is None:
            continue
        if ln.startswith('Error in bpy.app.handlers'):
            res[cur]['handler_errors'] += 1
            nxt = lines[i + 1] if i + 1 < len(lines) else ''
            if not (nxt.startswith('Traceback') or nxt.startswith('object')):
                res[cur]['headers_without_detail'] += 1
        elif ln.strip() == 'lost sys.stderr':
            res[cur]['lost_sys_stderr'] += 1
    return res


def run_case(args, c, workdir, limit=0):
    c = dict(c, name=f"{c['name']}@{limit}" if limit else c['name'], recursion_limit=limit or None)
    cdir = os.path.join(workdir, c['name'])
    os.makedirs(cdir)
    js = os.path.join(cdir, 'result.json')
    wargs = ['--worker', '--mode', c['mode'], '--edit', c['edit'], '--scene', c['scene'], '--sdk', args.sdk,
             '--case-dir', cdir, '--json', js] + (['--standin-for-goo'] if args.standin_for_goo else []) + \
        (['--clean-before-export2'] if c.get('clean2') else []) + \
        (['--recursion-limit', str(limit)] if limit else [])
    if args.blender:
        cmd = [args.blender, '-b', '--factory-startup', '--python', os.path.abspath(__file__), '--'] + wargs
    else:
        cmd = [args.python, os.path.abspath(__file__)] + wargs
    env = dict(os.environ)
    profile = os.path.join(cdir, 'profile')
    for var, sub in (('BLENDER_USER_CONFIG', 'config'), ('BLENDER_USER_SCRIPTS', 'scripts'),
                     ('BLENDER_USER_DATAFILES', 'datafiles'), ('BLENDER_USER_EXTENSIONS', 'extensions')):
        env[var] = os.path.join(profile, sub)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    tmp = os.path.join(cdir, 'tmp')
    os.makedirs(tmp)
    for var in ('TEMP', 'TMP', 'TMPDIR'):
        env[var] = tmp
    t = time.time()
    with open(os.path.join(cdir, 'stdout.txt'), 'w', encoding='utf-8') as fo, \
            open(os.path.join(cdir, 'stderr.txt'), 'w', encoding='utf-8') as fe:
        rc, mem = h11.run_limited(cmd, fo, fe, env, args.timeout, int(args.mem_gb * 1024 ** 3))
    crash = [f for f in os.listdir(tmp) if f.endswith('.crash.txt')]
    for f in crash:  # as h11_handler_loop.py: next to the case's own files
        shutil.copy(os.path.join(tmp, f), os.path.join(cdir, 'crash_' + f))
    res = dict(c, returncode=rc, wall_s=round(time.time() - t, 1), memory=mem, crash_logs=crash)
    if os.path.isfile(js):
        with open(js, encoding='utf-8') as f:
            res['worker'] = json.load(f)
    with open(os.path.join(cdir, 'stderr.txt'), encoding='utf-8', errors='replace') as f:
        res['stderr_steps'] = parse_steps(f.read())
    return res


def edited_keys(c):
    return {'math_op': ['mat:H11_Mat_A'], 'mesh': ['mesh:H11_Mesh_A'],
            'mesh_material': ['mat:H11_Mat_A', 'mesh:H11_Mesh_A']}.get(c['edit'], [])


def summarise(results):
    rows = ['| Case | Mode | Edit | Handler errors: setup / export 1 / edit / export 2 / clean+export 3 | '
            'Edited data flagged after the edit | Flags still set when export 2 starts (materials, meshes) | '
            'Files export 2 rewrote | Files the edit changes | '
            'Stale after export 2 | F3 stale constants (export 2 / export 3) | Incremental equals fresh | '
            'Object sizes that differ from the geometry (export 1 / 2 / 3) | Exit |',
            '|' + '---|' * 13]
    for r in results:
        w = r.get('worker', {})
        st = r['stderr_steps']
        errs = ' / '.join(f"{st[s]['handler_errors']}" for s in STEPS)
        after = (w.get('steps', {}).get('edit') or {}).get('flags_after') or {}
        flagged = ', '.join(f"{k.split(':')[1].split('_')[1]} {'yes' if not after.get(k, True) else 'NO'}"
                            for k in edited_keys(r)) or '-'
        e2 = w.get('steps', {}).get('export2') or {}
        e3 = w.get('steps', {}).get('export3') or {}
        fe = e2.get('flags_at_entry') or {}
        kept = (f"{sum(1 for k, v in fe.items() if v and k.startswith('mat:'))}/"
                f"{sum(1 for k in fe if k.startswith('mat:'))}, "
                f"{sum(1 for k, v in fe.items() if v and k.startswith('mesh:'))}/"
                f"{sum(1 for k in fe if k.startswith('mesh:'))}") if fe else '-'
        stale = w.get('stale')
        stale_txt = '-' if stale is None else (f"{len(stale)}: " + ', '.join(os.path.basename(x) for x in stale[:4])
                                               + (' ...' if len(stale) > 4 else '') if stale else '0')
        i2, i3 = e2.get('info_constants'), e3.get('info_constants')
        f3txt = (f"{len(i2['stale_constants'])}/{i2['grouped_materials']} / "
                 f"{len(i3['stale_constants'])}/{i3['grouped_materials']}") if i2 and i3 else '-'
        eq = w.get('incremental_equals_fresh')
        err = w.get('worker_error')
        dm = ' / '.join(str(len(((w.get('steps', {}).get(s) or {}).get('dimensions') or {}).get('mismatched', '?')))
                        if (w.get('steps', {}).get(s) or {}).get('dimensions') else '-'
                        for s in ('export1', 'export2', 'export3'))
        rows.append(f"| {r['name']} | {r['mode']} | {r['edit']} | {errs} | {flagged} | {kept} | "
                    f"{len(e2.get('rewritten') or [])} | {len(w.get('changed_by_edit') or [])} | {stale_txt} | "
                    f"{f3txt} | {'-' if eq is None else ('yes' if eq else 'NO')} | {dm} | "
                    f"{r['returncode']}{' worker error' if err else ''}{' crash log' if r.get('crash_logs') else ''} |")
    detail = []
    for r in results:
        for rel, d in sorted(((r.get('worker') or {}).get('stale_detail') or {}).items()):
            what = ('; '.join(f'{p}: {x} -> {y}' for p, x, y in d['paths'][:6]) if 'paths' in d
                    else json.dumps(d, sort_keys=True))
            detail.append(f"- {r['name']}: `{rel}` (export 2 -> export 3): {what}")
    if detail:
        rows += ['', 'Stale files (decoded; both versions kept under each case\'s kept/ folder):', ''] + detail
    return '\n'.join(rows)


def stop_reason(r, sdk_ok):
    why = h11.stop_reason(r, sdk_ok)
    return why


def driver(argv):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--python', help='a Python with the bpy module (stock Blender; needs --standin-for-goo)')
    g.add_argument('--blender', help='a Blender executable, e.g. Goo Engine 4.4.3')
    ap.add_argument('--sdk', required=True, help='Armory SDK copy (read only; fingerprinted before and after)')
    ap.add_argument('--out', required=True, help='a new, empty folder for the results')
    ap.add_argument('--set', choices=tuple(SETS), default='inc')
    ap.add_argument('--cases', nargs='*', help='only these case names')
    ap.add_argument('--timeout', type=float, default=600, help='seconds per case')
    ap.add_argument('--mem-gb', type=float, default=8, help='memory cap per case (as h11_handler_loop.py)')
    ap.add_argument('--keep-going', action='store_true')
    ap.add_argument('--standin-for-goo', action='store_true')
    ap.add_argument('--recursion-limits', default='', help='run each selected case at these Python recursion '
                    'limits, e.g. 990:1009')
    ap.add_argument('--keep-build', action='store_true', help="keep each case's project folder (the saved scene "
                    'and its build output: up to about 200 MB a case); by default it is removed once the case is '
                    "recorded. The stale files and their diff are kept either way (each case's kept/ folder)")
    args = ap.parse_args(argv)
    args.sdk = os.path.abspath(args.sdk)
    out = os.path.abspath(args.out)
    if os.path.exists(out) and os.listdir(out):
        raise SystemExit(f'--out must be new or empty: {out}')
    if os.path.commonpath([out, args.sdk]) == args.sdk:
        raise SystemExit('--out must not be inside --sdk')
    os.makedirs(out, exist_ok=True)
    cases = [c for c in SETS[args.set] if not args.cases or c['name'] in args.cases]
    limits = [0]
    if args.recursion_limits:
        lo, hi = (int(x) for x in args.recursion_limits.split(':'))
        limits = list(range(lo, hi + 1))
    fp0 = h11.fingerprint(args.sdk)
    results, stopped = [], None
    for c, lim in ((c, lim) for c in cases for lim in limits):
        label = f"{c['name']}{'@' + str(lim) if lim else ''}"
        print(f"[h11-inc] {label} ...", flush=True)
        try:
            r = run_case(args, c, out, lim)
        except OSError as e:
            stopped = f"{label}: the case could not be started: {e}"
            break
        sdk_ok = h11.fingerprint(args.sdk) == fp0
        proj = os.path.join(out, r['name'], 'project')
        if not args.keep_build and os.path.isdir(proj):
            shutil.rmtree(proj)  # only the case's own folder, made by this run
            r['project_folder_removed'] = True
        w = r.get('worker', {})
        print(f"[h11-inc]   exit {r['returncode']}, {r['wall_s']} s, stale {len(w.get('stale') or [])}, "
              f"incremental equals fresh: {w.get('incremental_equals_fresh')}", flush=True)
        results.append(r)
        why = stop_reason(r, sdk_ok)
        if why and (not args.keep_going or not sdk_ok):
            stopped = f"{label}: {why}"
            break
    fp1 = h11.fingerprint(args.sdk)
    with open(os.path.abspath(__file__), 'rb') as f:
        me = {'file': os.path.basename(__file__), 'sha256': hashlib.sha256(f.read()).hexdigest()}
    summary = {'sdk': args.sdk, 'sdk_fingerprint_before': fp0, 'sdk_fingerprint_after': fp1,
               'sdk_unchanged': fp0 == fp1, 'interpreter': args.python or args.blender, 'host': platform.platform(),
               'driver_python': sys.version.split()[0], 'arguments': vars(args),
               'tool': me, 'helper_tool': h11.tool_provenance(), 'stopped_early': stopped, 'results': results}
    with open(os.path.join(out, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=1, sort_keys=True, default=str)
    table = summarise(results)
    tail = 'SDK unchanged: ' + ('yes' if fp0 == fp1 else 'NO')
    if args.standin_for_goo:
        tail += "\nStand-in in place of Goo's handler (--standin-for-goo): a check of the tool, not of Goo"
    if stopped:
        tail += '\nSTOPPED after ' + stopped
    with open(os.path.join(out, 'summary.md'), 'w', encoding='utf-8') as f:
        f.write(table + '\n\n' + tail + '\n')
    print(table)
    print(tail)
    if fp0 != fp1:
        return 1
    return 2 if stopped else 0


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if '--worker' in argv:
        worker(argv)
    else:
        sys.exit(driver(argv))
