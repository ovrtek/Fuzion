#!/usr/bin/env python3
"""H11 diagnostics: do Goo Engine's light-group handler and Armory's depsgraph
handler re-enter each other? (docs/phase3/H11_DIAGNOSTIC_PLAN.md, steps S1
and S2.) Investigation only: it changes no project, SDK or installation.

Two modes:

  driver   python3 h11_handler_loop.py --python <bpy python> | --blender <exe>
                  --sdk <Armory SDK copy> --out <new folder> [--cases ...]
           Runs each case in its own process, one at a time, with a time
           limit and a memory cap (address space on Linux and macOS, no core
           dumps; committed memory through a Job Object on Windows, which
           also suppresses the crash dialog), and with Blender's TEMP inside
           the case's folder. Collects the worker's JSON, its stderr, peak
           memory and any crash log, and writes summary.json and summary.md
           into --out. It fingerprints --sdk before the run and after every
           case. It stops after the first case that crashes, times out,
           nears the memory cap, cannot run or changes the SDK (exit 2; 1 if
           the SDK changed).

  worker   (started by the driver) builds a disposable scene in memory,
           installs the handlers a case names, makes one change, and records
           what happened.

Handlers a case can name, in registration order (a case is a comma list):
  goo               Goo Engine's own sync_dg_handler, as its startup script
                    registered it (Goo Engine only).
  standin           a stand-in for Goo's handler on stock Blender, written
                    from Goo's observed behaviour, not from its code: on a
                    Material or Light update it rewrites a property of every
                    material and light, first clearing it and then setting
                    the intended value, which tags each one for update just as
                    Goo's light-group bits do (Material.diffuse_color has the
                    same update callback as Goo's bits, rna_Material_draw_update).
  standin_onchange  the same, but it writes only when a value differs.
  armory            Armory's real on_depsgraph_update_post from --sdk.
  armory_guard      Armory's real handler behind a re-entry guard
                    (diagnostic comparison only, not a fix).
  armory_dg         a diagnostic variant of Armory's handler that reads the
                    depsgraph Blender passes instead of calling
                    bpy.context.evaluated_depsgraph_get(). Its body follows
                    arm/handlers.py (Armory, zlib licence) and exists only in
                    this investigation tool.

Each installed handler is wrapped (one extra Python frame) to count calls,
nesting depth and the exceptions that pass through it; --raw installs them
unwrapped, to see Blender's own output without the wrapper's frame.

Triggers (one per worker): material, light, mesh, mesh_material, evaluate,
groups (adds a named light group to a material by assignment; this tags
nothing, so no handler runs: kept to reproduce S2), and for S2b, light-group
edits that do start an update:
  groups_op      Goo's "New Light Group" operator on H11_Obj_A's material
                 (bpy.ops.light_groups.new; on stock Blender the stand-in's
                 operator, which takes the same steps: add, name, set the
                 active index, whose callback resyncs, then resync)
  groups_light   the same operator on the light H11_LightObj_Key
  groups_rename  renames H11_Mat_A's first group through the name field the
                 UI shows (viz_name), which renames it everywhere and resyncs
                 nothing ("groups" scene only). From Python this tags
                 nothing; a rename typed in the UI may also tag the edited
                 owner (S3).

S2b additions (D29_DESIGN.md section 5):
  --sync         one full owner sync before the change, with no handler of
                 ours installed (Goo: its sync_light_groups(); stand-in: its
                 own), so stored values start from what a sync gives (S2
                 lacked it: gap 2)
  --owners N     N materials, meshes and objects instead of 3 (scaling)
  headroom       Python's remaining recursion depth at the change and, for
                 wrapped handlers, at nesting levels 1 to 3: relates where
                 the deepest failure lands to the limit (gap 5, in part)
  case sets      s2b (34 cases), s2b-sweep (3, for --recursion-limits),
                 s2b-scale (9); --standin-for-goo runs them on stock Blender
                 with the stand-in in place of Goo's handler (Linux check of
                 the tool only)

After the trigger the worker records:
  - the deepest nesting and calls per handler, and exceptions per handler;
  - the time the change took;
  - P6: whether every material's and light's stored values are what a full
    sync gives (stand-in: its intended values; Goo: its light-group bits,
    compared with a clean sync run afterwards at top level), and with Goo
    also after one 8 x 8 render, whose render_init handler re-syncs;
  - P7: Armory's arm_cached flags on the changed datablocks;
  - Q4: whether a deliberate error raised afterwards by a handler, and a
    plain write to sys.stderr, still reach stderr.
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import time

# Blender starts Python isolated, so PYTHONDONTWRITEBYTECODE is ignored inside
# it: without this, importing Armory would write __pycache__ into the SDK.
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
GSTATE = {'depth': 0, 'max_depth': 0}
OBSERVED = []
BEGIN, END = 'H11-TRIGGER-BEGIN', 'H11-TRIGGER-END'
LATER_HANDLER_MARKER = 'H11-LATER-HANDLER-ERROR-MARKER'
LATER_WRITE_MARKER = 'H11-LATER-STDERR-WRITE-MARKER'

S1_CASES = [
    # (name, handlers, trigger)
    ('A_standin_armory', 'standin,armory', 'material'),
    ('A_standin_armory_light', 'standin,armory', 'light'),
    ('A_standin_armory_evaluate', 'standin,armory', 'evaluate'),
    ('A_standin_armory_mesh', 'standin,armory', 'mesh'),
    ('A_standin_armory_mesh_material', 'standin,armory', 'mesh_material'),
    ('A_standin_armory_raw', 'standin,armory', 'material', True),
    ('B_standin_alone', 'standin', 'material'),
    ('C_armory_alone', 'armory', 'material'),
    ('C_armory_alone_mesh_material', 'armory', 'mesh_material'),
    ('D_armory_then_standin', 'armory,standin', 'material'),
    ('E_standin_onchange_armory', 'standin_onchange,armory', 'material'),
    ('F_standin_armory_dg', 'standin,armory_dg', 'material'),
    ('F_standin_armory_dg_mesh_material', 'standin,armory_dg', 'mesh_material'),
    ('G_standin_armory_guard', 'standin,armory_guard', 'material'),
    ('G_standin_armory_guard_mesh_material', 'standin,armory_guard', 'mesh_material'),
    ('O_armory_alone_observe', 'armory,observe', 'mesh_material'),
    ('O_standin_armory_observe', 'standin,armory,observe', 'mesh_material'),
    ('O_standin_armory_guard_observe', 'standin,armory_guard,observe', 'mesh_material'),
    ('O_standin_armory_dg_observe', 'standin,armory_dg,observe', 'mesh_material'),
]

S2_CASES = [
    ('G0_armory_alone', 'armory', 'material', False, 'nogroups'),
    ('G0_armory_alone_groups', 'armory', 'groups', False, 'groups'),
    ('G1_goo_alone', 'goo', 'material', False, 'nogroups'),
    ('G1_goo_alone_groups', 'goo', 'groups', False, 'groups'),
    ('G2_goo_armory', 'goo,armory', 'material', False, 'nogroups'),
    ('G2_goo_armory_light', 'goo,armory', 'light', False, 'nogroups'),
    ('G2_goo_armory_groups', 'goo,armory', 'groups', False, 'groups'),
    ('G2_goo_armory_evaluate', 'goo,armory', 'evaluate', False, 'groups'),
    ('G2_goo_armory_mesh', 'goo,armory', 'mesh', False, 'nogroups'),
    ('G2_goo_armory_mesh_material', 'goo,armory', 'mesh_material', False, 'nogroups'),
    ('G2_goo_armory_raw', 'goo,armory', 'material', True, 'nogroups'),
    ('G3_armory_then_goo', 'armory,goo', 'material', False, 'nogroups'),
    ('G4_goo_armory_dg', 'goo,armory_dg', 'groups', False, 'groups'),
    ('G5_goo_armory_guard', 'goo,armory_guard', 'groups', False, 'groups'),
    ('G6_armory_alone_observe', 'armory,observe', 'mesh_material', False, 'nogroups'),
    ('G6_goo_armory_observe', 'goo,armory,observe', 'mesh_material', False, 'nogroups'),
]


def _c(name, handlers, trigger, scene='nogroups', raw=False, sync=True, owners=3):
    return {'name': name, 'handlers': handlers, 'trigger': trigger, 'scene': scene, 'raw': raw,
            'sync': sync, 'owners': owners}


# S2b (D29_DESIGN.md section 5): every case starts from a synced scene. Names
# keep S2's G numbers; a trailing _g means the scene with named groups.
_S2B_CHANGES = [('material', 'nogroups'), ('light', 'nogroups'), ('evaluate', 'nogroups'), ('mesh', 'nogroups'),
                ('mesh_material', 'nogroups'), ('groups_op', 'nogroups'), ('material', 'groups'),
                ('groups_op', 'groups'), ('groups_light', 'groups'), ('groups_rename', 'groups')]


def _name(prefix, trigger, scene):
    return f"{prefix}_{trigger}{'_g' if scene == 'groups' else ''}"


S2B_CASES = (
    [_c(_name('G0_armory_alone', t, sc), 'armory', t, sc) for t, sc in (('material', 'nogroups'),
                                                                        ('groups_op', 'groups'))]
    + [_c(_name('G1_goo_alone', t, sc), 'goo', t, sc) for t, sc in (
        ('material', 'nogroups'), ('light', 'nogroups'), ('groups_op', 'nogroups'), ('groups_op', 'groups'),
        ('groups_light', 'groups'), ('groups_rename', 'groups'))]
    + [_c(_name('G2_goo_armory', t, sc), 'goo,armory', t, sc) for t, sc in _S2B_CHANGES]
    + [_c(_name('G3_armory_then_goo', t, sc), 'armory,goo', t, sc) for t, sc in (('material', 'nogroups'),
                                                                                 ('groups_op', 'groups'))]
    + [_c(_name('G4_goo_armory_dg', t, sc), 'goo,armory_dg', t, sc) for t, sc in _S2B_CHANGES]
    + [_c(_name('G5_goo_armory_guard', t, sc), 'goo,armory_guard', t, sc) for t, sc in (
        ('material', 'nogroups'), ('mesh_material', 'nogroups'), ('groups_op', 'groups'))]
    + [_c('G6_goo_armory_dg_observe_mesh_material', 'goo,armory_dg,observe', 'mesh_material')]
)

# Unwrapped, for --recursion-limits: the groups half S2's sweep never ran,
# and the passed-depsgraph variant (D29 b1) on a material and a group edit.
S2B_SWEEP_CASES = [
    _c('G2_goo_armory_groups_op_g_raw', 'goo,armory', 'groups_op', 'groups', raw=True),
    _c('G4_goo_armory_dg_material_raw', 'goo,armory_dg', 'material', raw=True),
    _c('G4_goo_armory_dg_groups_op_g_raw', 'goo,armory_dg', 'groups_op', 'groups', raw=True),
]

S2B_SCALE_CASES = [_c(f'{p}_material_n{n}', h, 'material', owners=n)
                   for p, h in (('G1_goo_alone', 'goo'), ('G2_goo_armory', 'goo,armory'),
                                ('G4_goo_armory_dg', 'goo,armory_dg'))
                   for n in (5, 50, 500)]

CASE_SETS = {'s1': S1_CASES, 's2': S2_CASES, 's2b': S2B_CASES, 's2b-sweep': S2B_SWEEP_CASES,
             's2b-scale': S2B_SCALE_CASES}


def case_dict(c):
    """A case as a dict (S1 and S2 cases are tuples)."""
    if isinstance(c, dict):
        return dict(c)
    return {'name': c[0], 'handlers': c[1], 'trigger': c[2], 'raw': c[3] if len(c) > 3 else False,
            'scene': c[4] if len(c) > 4 else 'nogroups', 'sync': False, 'owners': 3}


# ==========================================================================
# Worker (runs inside Blender or the bpy module)
# ==========================================================================
def worker(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--worker', action='store_true')
    ap.add_argument('--handlers', required=True)
    ap.add_argument('--trigger', required=True)
    ap.add_argument('--scene', default='nogroups')
    ap.add_argument('--raw', action='store_true')
    ap.add_argument('--recursion-limit', type=int, default=0)
    ap.add_argument('--sync', action='store_true')
    ap.add_argument('--owners', type=int, default=3)
    ap.add_argument('--sdk', required=True)
    ap.add_argument('--addons', required=True)
    ap.add_argument('--json', required=True)
    a = ap.parse_args(argv)
    out = {'handlers': a.handlers, 'trigger': a.trigger, 'scene': a.scene, 'raw': a.raw, 'notes': [],
           'initial_sync': a.sync, 'owners': a.owners}
    if a.recursion_limit:
        sys.setrecursionlimit(a.recursion_limit)  # moves where the deepest failure lands (P6 sweep)
    try:
        run_worker(a, out)
    except BaseException as e:  # record, then still write the JSON
        import traceback
        out['worker_error'] = ''.join(traceback.format_exception(type(e), e, e.__traceback__))
    with open(a.json, 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)


def run_worker(a, out):
    import bpy
    names = [n for n in a.handlers.split(',') if n]
    post = bpy.app.handlers.depsgraph_update_post
    is_goo = hasattr(bpy.types, 'ShaderNodeShaderInfo')
    goo_handler = next((h for h in post if getattr(h, '__name__', '') == 'sync_dg_handler'), None)
    out['env'] = {'blender': bpy.app.version_string, 'goo_engine': is_goo,
                  'build': {k: (v.decode('utf-8', 'replace') if isinstance(v, bytes) else v) for k, v in (
                      ('hash', bpy.app.build_hash), ('branch', bpy.app.build_branch),
                      ('date', bpy.app.build_date), ('platform', bpy.app.build_platform))},
                  'goo_handler_found': goo_handler is not None, 'python': sys.version.split()[0],
                  'recursion_limit': sys.getrecursionlimit(), 'platform': platform.platform(),
                  'handlers_at_start': [handler_name(h) for h in post]}
    if 'goo' in names and goo_handler is None:
        raise RuntimeError('case names Goo Engine\'s handler, but this Blender has none')
    if any(n.startswith('standin') for n in names) and is_goo:
        out['notes'].append('stand-in run on Goo Engine')

    # The disposable scene, built before any handler of ours is installed.
    for h in list(post):
        post.remove(h)
    if not is_goo and (a.scene == 'groups' or a.trigger.startswith('groups')):
        register_standin_groups()
    scene_objects = build_scene(a.scene, is_goo, a.owners)
    out['scene_objects'] = {k: (v if len(v) <= 8 else v[:3] + [f'... {len(v)} in all']) for k, v in scene_objects.items()}

    armory_handler = None
    if any(n.startswith('armory') for n in names):
        armory_handler = register_armory(a.sdk, a.addons, out)
    for h in list(post):  # Armory's registration appends its handler; installed below as the case says
        post.remove(h)

    intended = standin_intended()
    STANDIN['intended'] = intended
    goo_mod = sys.modules.get('goo_engine_light_groups') if is_goo else None
    if any(n.startswith('standin') for n in names) or (a.sync and not is_goo):
        standin_sync(intended, False)  # start from the values a full sync gives
    if a.sync and is_goo:
        if goo_mod is None:
            raise RuntimeError('--sync on Goo Engine needs its module goo_engine_light_groups')
        goo_mod.sync_light_groups()  # with no depsgraph handler installed (gap 2)
    settle(bpy)
    set_arm_cached(True)  # Armory clears arm_cached on the datablocks an update names
    settle(bpy)
    out['arm_cached_before'] = arm_cached_state()

    stats, gstate = {}, GSTATE
    installed = []
    for n in names:
        fn, nargs = make_handler(n, goo_handler, armory_handler, intended)
        if not a.raw:
            fn = wrap(n, fn, nargs, stats, gstate)
        post.append(fn)
        installed.append(n)
    out['installed'] = installed

    if is_goo and goo_mod is None:
        out['notes'].append("module goo_engine_light_groups not found; stored bits not checked")
    sys.stderr.write(f'{BEGIN} {a.trigger}\n')
    sys.stderr.flush()
    t = time.perf_counter()
    trigger(bpy, a.trigger, is_goo)
    out['elapsed_s'] = round(time.perf_counter() - t, 4)
    sys.stderr.write(f'{END} {a.trigger}\n')
    sys.stderr.flush()
    out['stats'] = stats
    out['max_nesting'] = gstate['max_depth']
    out['headroom_at_trigger'] = gstate.get('headroom_at_trigger')
    out['observed_updates'] = OBSERVED  # [nesting depth, update names] (first levels and the last)

    # Everything below runs with our handlers removed.
    for h in list(post):
        post.remove(h)
    out['arm_cached_after'] = arm_cached_state()
    if is_goo and goo_mod is not None and ('goo' in names or a.sync):
        out['stored'] = goo_stored_check(bpy, goo_mod)
    elif any(n.startswith('standin') for n in names) or a.sync:
        out['stored'] = standin_stored_check(intended)
    else:
        out['stored'] = None  # nothing installed that writes them

    # Q4: does a later error still reach stderr?
    def later(scene, depsgraph):
        raise ValueError(LATER_HANDLER_MARKER)
    post.append(later)
    bpy.data.materials['H11_Mat_A'].roughness = 0.11
    bpy.context.view_layer.update()
    post.remove(later)
    sys.stderr.write(LATER_WRITE_MARKER + '\n')
    sys.stderr.flush()


def handler_name(h):
    return f"{getattr(h, '__module__', '?')}.{getattr(h, '__name__', '?')}"


def owner_tag(k):
    return 'ABC'[k] if k < 3 else f'{k:03d}'


def build_scene(kind, is_goo, owners=3):
    import bpy
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras):
        for idb in list(coll):
            coll.remove(idb)
    scene = bpy.context.scene
    made = {'materials': [], 'lights': [], 'meshes': []}
    for k in range(owners):
        tag = owner_tag(k)
        me = bpy.data.meshes.new(f'H11_Mesh_{tag}')
        me.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [], [(0, 1, 2, 3)])
        mat = bpy.data.materials.new(f'H11_Mat_{tag}')
        mat.use_nodes = True
        me.materials.append(mat)
        ob = bpy.data.objects.new(f'H11_Obj_{tag}', me)
        ob.location.x = 2 * k
        scene.collection.objects.link(ob)
        made['materials'].append(mat.name)
        made['meshes'].append(me.name)
    for tag, ltype in (('Key', 'SUN'), ('Rim', 'POINT')):
        ld = bpy.data.lights.new(f'H11_Light_{tag}', ltype)
        ob = bpy.data.objects.new(f'H11_LightObj_{tag}', ld)
        scene.collection.objects.link(ob)
        made['lights'].append(ld.name)
    if kind == 'groups':
        if not is_goo and not hasattr(bpy.types.Material, 'light_groups'):
            raise RuntimeError('scene "groups" needs Goo Engine\'s light-group properties or the stand-in\'s')
        for ld in bpy.data.lights:
            g = ld.light_groups.groups.add()
            g.name = 'Fuzion ' + ld.name.rsplit('_', 1)[1]
        for mat in bpy.data.materials:
            g = mat.light_groups.groups.add()
            g.name = 'Fuzion Key'
    return made


def register_armory(sdk, addons, out):
    """The same steps as the test harness's register_armory(), on --sdk."""
    import addon_utils
    import bpy
    os.makedirs(addons, exist_ok=True)
    shutil.copy(os.path.join(sdk, 'armory.py'), os.path.join(addons, 'armory.py'))
    if addons not in sys.path:
        sys.path.insert(0, addons)
    os.environ['ARMSDK'] = sdk
    before = list(bpy.app.handlers.depsgraph_update_post)
    if addon_utils.enable('armory', default_set=True, persistent=True, handle_error=None) is None:
        raise RuntimeError('addon_utils.enable("armory") returned None')
    # Armory's start-up chmods the SDK's binaries on Linux and macOS (H6); this
    # tool never changes the SDK, so that step is disabled before the SDK path
    # is set (setting it restarts Armory).
    sys.modules['armory'].apply_unix_permissions = lambda sdk_path: None
    bpy.context.preferences.addons['armory'].preferences.sdk_path = sdk
    sys.modules['armory'].restart_armory(bpy.context)
    import arm.handlers
    if 'Arm' not in bpy.data.worlds:
        import arm.props
        arm.props.create_wrd()
    out['armory_handler'] = handler_name(arm.handlers.on_depsgraph_update_post)
    # Armory appends its handler (arm/handlers.py register()), so in a normal
    # session it runs after every handler registered at start-up, Goo's
    # included: the order of the G2 cases.
    out['env']['handlers_appended_by_armory'] = [handler_name(h) for h in bpy.app.handlers.depsgraph_update_post
                                                 if h not in before]
    return arm.handlers.on_depsgraph_update_post


def settle(bpy):
    """Evaluate with no depsgraph_update_post handler of ours installed."""
    post = bpy.app.handlers.depsgraph_update_post
    saved = list(post)
    for h in saved:
        post.remove(h)
    bpy.context.view_layer.update()
    bpy.context.evaluated_depsgraph_get()
    for h in saved:
        post.append(h)


def set_arm_cached(value):
    import bpy
    for coll in (bpy.data.materials, bpy.data.meshes):
        for idb in coll:
            if hasattr(idb, 'arm_cached'):
                idb.arm_cached = value


def arm_cached_state():
    import bpy
    return {idb.name: bool(idb.arm_cached) for coll in (bpy.data.materials, bpy.data.meshes)
            for idb in coll if hasattr(idb, 'arm_cached')}


# ---- the stand-in -----------------------------------------------------------
def standin_intended():
    import bpy
    vals = {}
    for k, mat in enumerate(sorted(bpy.data.materials, key=lambda m: m.name)):
        vals[('material', mat.name)] = (0.2 + 0.1 * (k % 8), 0.3, 0.4, 1.0)  # stays below 1 (colours clamp)
    for k, ld in enumerate(sorted(bpy.data.lights, key=lambda m: m.name)):
        vals[('light', ld.name)] = (1.0, 0.9 - 0.1 * k, 0.8)
    return vals


def standin_sync(intended, only_on_change):
    """Handler -> sync -> per-owner -> per-value: the same call depth as
    Goo's sync_dg_handler -> sync_light_groups -> map_bits -> set_bit, so
    that a recursion-limit failure can land in the middle of the writes."""
    import bpy
    for mat in bpy.data.materials:
        standin_write_owner(mat, 'diffuse_color', intended.get(('material', mat.name)), only_on_change)
    for ld in bpy.data.lights:
        standin_write_owner(ld, 'color', intended.get(('light', ld.name)), only_on_change)


def standin_write_owner(idb, prop, want, only_on_change):
    if want is None:
        return
    if only_on_change and tuple(round(v, 6) for v in getattr(idb, prop)) == tuple(round(v, 6) for v in want):
        return
    setattr(idb, prop, (0.0,) * len(want))  # cleared first by plain assignment, as Goo's map_bits does,
    standin_set(idb, prop, want)            # then set through the conversion


def standin_set(idb, prop, value):
    # Each component goes through a ctypes conversion, as Goo's set_bit
    # passes its words through c_int32: a call that checks Python's
    # recursion limit inside the write path, where Goo's tracebacks end.
    from ctypes import c_float
    setattr(idb, prop, [c_float(x).value for x in value])


# The stand-in's light groups (stock Blender only). Written from how Goo's
# groups behave as seen from Python, not from its code: named groups on
# materials and lights; an active-index property whose update callback
# resyncs; a displayed name whose setter renames the group on every owner and
# resyncs nothing; and an operator that adds a uniquely named group, makes it
# active and resyncs. Group names do not change the stand-in's values: its
# sync writes the same intended values whatever the groups, which is enough
# to see whether an edit starts an update.
STANDIN = {'intended': {}}


def register_standin_groups():
    import bpy
    if hasattr(bpy.types.Material, 'light_groups'):
        return

    def get_viz(self):
        return self.name

    def set_viz(self, value):
        old = self.name
        for coll in (bpy.data.materials, bpy.data.lights):
            for idb in coll:
                for g in idb.light_groups.groups:
                    if g.name == old:
                        g.name = value

    def on_index(self, context):
        standin_sync(STANDIN['intended'], False)

    group = type('H11StandinLightGroup', (bpy.types.PropertyGroup,), {'__annotations__': {
        'name': bpy.props.StringProperty(),
        'viz_name': bpy.props.StringProperty(get=get_viz, set=set_viz)}})
    groups = type('H11StandinLightGroups', (bpy.types.PropertyGroup,), {'__annotations__': {
        'groups': bpy.props.CollectionProperty(type=group),
        'group_index': bpy.props.IntProperty(update=on_index)}})

    def execute(self, context):
        ob = context.object
        lgs = ob.data.light_groups if ob.type == 'LIGHT' else ob.active_material.light_groups
        taken = {g.name for coll in (bpy.data.materials, bpy.data.lights) for idb in coll
                 for g in idb.light_groups.groups}
        name, i = 'LightGroup', 0
        while name in taken:
            i += 1
            name = f'LightGroup.{i:03}'
        new = lgs.groups.add()
        new.name = name
        lgs.group_index = lgs.groups.find(name)
        standin_sync(STANDIN['intended'], False)
        return {'FINISHED'}
    op = type('H11_OT_standin_new_group', (bpy.types.Operator,), {
        'bl_idname': 'h11_standin.new_group', 'bl_label': 'New light group (H11 stand-in)',
        'bl_options': {'UNDO'}, 'execute': execute})
    for cls in (group, groups, op):
        bpy.utils.register_class(cls)
    bpy.types.Material.light_groups = bpy.props.PointerProperty(type=groups)
    bpy.types.Light.light_groups = bpy.props.PointerProperty(type=groups)


def headroom():
    """How many more nested Python calls fit under the recursion limit here
    (one frame each). Used only at the change and at nesting levels 1 to 3,
    far from the limit."""
    n = [0]

    def down():
        n[0] += 1
        down()
    try:
        down()
    except RecursionError:
        pass
    return n[0]


def standin_stored_check(intended):
    import bpy
    wrong = []
    for (kind, name), want in intended.items():
        idb = (bpy.data.materials if kind == 'material' else bpy.data.lights).get(name)
        have = tuple(idb.diffuse_color if kind == 'material' else idb.color)
        if any(abs(x - y) > 1e-6 for x, y in zip(have, want)):
            wrong.append({'kind': kind, 'name': name, 'stored': [round(v, 6) for v in have],
                          'intended': list(want)})
    return {'checked': len(intended), 'wrong': wrong, 'method': 'stand-in intended values'}


# ---- Goo Engine's stored light-group bits ----------------------------------
def goo_owners(bpy):
    for mat in bpy.data.materials:
        yield 'material', mat.name, mat
        if mat.node_tree:
            for node in mat.node_tree.nodes:
                if node.bl_idname == 'ShaderNodeShaderInfo' and getattr(node, 'use_own_light_groups', False):
                    yield 'node', f'{mat.name}/{node.name}', node
    for ld in bpy.data.lights:
        yield 'light', ld.name, ld


def goo_snapshot(bpy):
    snap = {}
    for kind, name, owner in goo_owners(bpy):
        bits = list(owner.light_group_bits)
        shadow = list(owner.light_group_shadow_bits) if hasattr(owner, 'light_group_shadow_bits') else None
        snap[f'{kind}:{name}'] = [bits, shadow]
    return snap


def goo_stored_check(bpy, goo_mod):
    """Stored bits now, against what Goo's own sync writes when run once at top
    level, with no handler installed (the numbering is fixed within one
    process, so the two are comparable). In between, one small render: Goo
    re-syncs in its render_init handler, so this shows whether a render
    repairs bits an episode left wrong (P6)."""
    before = goo_snapshot(bpy)
    render = goo_render(bpy)
    after_render = goo_snapshot(bpy)
    goo_mod.sync_light_groups()
    clean = goo_snapshot(bpy)
    wrong = [{'owner': k, 'stored': before.get(k), 'clean_sync': clean[k]} for k in clean if before.get(k) != clean[k]]
    wrong_render = [{'owner': k, 'stored': after_render.get(k), 'clean_sync': clean[k]} for k in clean
                    if after_render.get(k) != clean[k]]
    return {'checked': len(clean), 'wrong': wrong, 'render': render,
            'wrong_after_render': wrong_render if render.get('ok') else None,
            'method': "Goo's sync_light_groups() at top level"}


def goo_render(bpy):
    """An 8 x 8, 1-sample CPU Cycles render of the disposable scene, written
    nowhere. It runs Goo's render_init handler, which Blender calls for every
    engine (RE_RenderFrame, render/intern/pipeline.cc). Cycles on the CPU
    needs no GPU context, and Armory's world-probe export already runs it."""
    sc = bpy.context.scene
    if sc.camera is None:
        cam = bpy.data.objects.new('H11_Camera', bpy.data.cameras.new('H11_Camera'))
        cam.location = (2.0, -6.0, 4.0)
        sc.collection.objects.link(cam)
        sc.camera = cam
    r = sc.render
    r.resolution_x = r.resolution_y = 8
    r.resolution_percentage = 100
    r.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 1
    t = time.perf_counter()
    try:
        bpy.ops.render.render(write_still=False)
    except Exception as e:  # recorded, not fatal
        return {'ok': False, 'engine': r.engine, 'error': f'{type(e).__name__}: {e}'}
    return {'ok': True, 'engine': r.engine, 'seconds': round(time.perf_counter() - t, 2)}


# ---- handlers ----------------------------------------------------------------
def make_handler(name, goo_handler, armory_handler, intended):
    import bpy
    if name == 'goo':
        return goo_handler, 2
    if name in ('standin', 'standin_onchange'):
        only = name == 'standin_onchange'

        def standin(scene, depsgraph):
            if depsgraph.mode == 'RENDER':
                return
            for u in depsgraph.updates:
                if isinstance(u.id, (bpy.types.Material, bpy.types.Light)):
                    standin_sync(intended, only)
                    return
        return standin, 2
    if name == 'observe':
        def observe(scene, depsgraph):
            # Runs after the handlers before it at the same level: records the
            # updates still visible on this depsgraph at that point.
            d = GSTATE['depth']
            names = sorted(u.id.name for u in depsgraph.updates if u.id is not None)
            obs = OBSERVED
            if len(obs) < 3 or d <= 3:
                obs.append([d, names])
            else:
                obs[-1:] = [[d, names]]
        return observe, 2
    if name == 'armory':
        return armory_handler, 1
    if name == 'armory_guard':
        active = [False]

        def armory_guard(scene):
            if active[0]:
                return
            active[0] = True
            try:
                armory_handler(scene)
            finally:
                active[0] = False
        return armory_guard, 1
    if name == 'armory_dg':
        import arm.handlers as ah

        def armory_dg(scene, depsgraph):
            # As arm/handlers.py on_depsgraph_update_post, but reading the
            # depsgraph Blender passes (diagnostic variant, not a fix).
            if ah.state.proc_build is not None:
                return
            for update in depsgraph.updates:
                uid = update.id
                if hasattr(uid, 'arm_cached'):
                    for typ, coll in ((bpy.types.Mesh, bpy.data.meshes), (bpy.types.Curve, bpy.data.curves),
                                      (bpy.types.MetaBall, bpy.data.metaballs),
                                      (bpy.types.Armature, bpy.data.armatures),
                                      (bpy.types.NodeTree, bpy.data.node_groups),
                                      (bpy.types.Material, bpy.data.materials)):
                        if isinstance(uid, typ) and uid.name in coll:
                            coll[uid.name].arm_cached = False
                            break
            wrd = bpy.data.worlds['Arm']
            if ah.state.proc_play is not None and ah.state.target == 'krom' and wrd.arm_live_patch:
                ops = bpy.context.window_manager.operators
                if len(ops) > 0 and ops[-1] is not None:
                    ah.live_patch.on_operator(ops[-1].bl_idname)
            last_operator = getattr(bpy.context, 'active_operator', None)
            if last_operator is not None:
                ah.on_operator_post(last_operator.bl_idname)
        return armory_dg, 2
    raise ValueError(f'unknown handler {name!r}')


def wrap(label, fn, nargs, stats, gstate):
    """Count calls, nesting and exceptions. One extra Python frame per call;
    the bookkeeping makes no function calls, so it keeps working near the
    recursion limit."""
    st = stats.setdefault(label, {'calls': 0, 'max_depth': 0, 'exceptions': {}, 'first_exception_depth': 0,
                                  'headroom_by_level': {}})
    hr = st['headroom_by_level']
    if nargs == 1:
        def w(a):
            gstate['depth'] += 1
            d = gstate['depth']
            if d <= 3 and d not in hr:
                hr[d] = headroom()
            st['calls'] += 1
            if d > st['max_depth']:
                st['max_depth'] = d
            if d > gstate['max_depth']:
                gstate['max_depth'] = d
            try:
                return fn(a)
            except BaseException as e:
                n = e.__class__.__name__
                ex = st['exceptions']
                ex[n] = ex[n] + 1 if n in ex else 1
                if not st['first_exception_depth']:
                    st['first_exception_depth'] = d
                raise
            finally:
                gstate['depth'] -= 1
    else:
        def w(a, b):
            gstate['depth'] += 1
            d = gstate['depth']
            if d <= 3 and d not in hr:
                hr[d] = headroom()
            st['calls'] += 1
            if d > st['max_depth']:
                st['max_depth'] = d
            if d > gstate['max_depth']:
                gstate['max_depth'] = d
            try:
                return fn(a, b)
            except BaseException as e:
                n = e.__class__.__name__
                ex = st['exceptions']
                ex[n] = ex[n] + 1 if n in ex else 1
                if not st['first_exception_depth']:
                    st['first_exception_depth'] = d
                raise
            finally:
                gstate['depth'] -= 1
    w.__name__ = 'h11_counting_' + label
    return w


def trigger(bpy, kind, is_goo):
    mat = bpy.data.materials['H11_Mat_A']
    GSTATE['headroom_at_trigger'] = headroom()
    if kind in ('groups_op', 'groups_light'):
        ob = bpy.data.objects['H11_Obj_A' if kind == 'groups_op' else 'H11_LightObj_Key']
        op = bpy.ops.light_groups.new if is_goo else bpy.ops.h11_standin.new_group
        with bpy.context.temp_override(object=ob):
            ret = op()  # bpy.ops updates the view layer before and after
        if 'FINISHED' not in ret:
            raise RuntimeError(f'the light-group operator returned {ret}')
        bpy.context.view_layer.update()
        return
    if kind == 'groups_rename':
        g = mat.light_groups.groups
        if not len(g):
            raise RuntimeError('trigger "groups_rename" needs the "groups" scene')
        g[0].viz_name = g[0].name + ' Renamed'
        bpy.context.view_layer.update()
        return
    if kind == 'material':
        mat.roughness = 0.37
        bpy.context.view_layer.update()
    elif kind == 'light':
        bpy.data.lights['H11_Light_Key'].energy = 3.5
        bpy.context.view_layer.update()
    elif kind == 'mesh':
        bpy.data.meshes['H11_Mesh_A'].vertices[0].co.z = 0.25
        bpy.data.meshes['H11_Mesh_A'].update()
        bpy.context.view_layer.update()
    elif kind == 'mesh_material':
        bpy.data.meshes['H11_Mesh_A'].vertices[0].co.z = 0.25
        bpy.data.meshes['H11_Mesh_A'].update()
        mat.roughness = 0.37
        bpy.context.view_layer.update()
    elif kind == 'evaluate':  # as Armory's exporter does at top level (exporter.py:131)
        mat.roughness = 0.37
        bpy.context.evaluated_depsgraph_get()
    elif kind == 'groups':  # as the test harness does: add groups, then update (tags nothing)
        if not hasattr(mat, 'light_groups'):
            raise RuntimeError('trigger "groups" needs Goo Engine or the stand-in\'s groups')
        g = mat.light_groups.groups.add()
        g.name = 'Fuzion Rim'
        bpy.context.view_layer.update()
    else:
        raise ValueError(f'unknown trigger {kind!r}')


# ==========================================================================
# Driver
# ==========================================================================
def fingerprint(root):
    """Paths, sizes, modification times and permission bits of every file
    and folder (a digest of them, plus totals)."""
    import hashlib
    h = hashlib.sha256()
    n = size = 0
    for d, dirs, files in os.walk(root):
        dirs.sort()
        for f in sorted(files) + ['']:
            p = os.path.join(d, f) if f else d
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if f:
                n += 1
                size += st.st_size
            h.update(f'{os.path.relpath(p, root)}|{st.st_size}|{st.st_mtime_ns}|{st.st_mode}\n'.encode())
    return {'files': n, 'bytes': size, 'digest': h.hexdigest()}


def parse_stderr(text):
    lines = text.splitlines()
    i0 = next((i for i, l in enumerate(lines) if l.startswith(BEGIN)), None)
    i1 = next((i for i, l in enumerate(lines) if l.startswith(END)), None)
    markers = i0 is not None and i1 is not None
    if not markers:
        i0, i1 = -1, len(lines)
    seg = lines[i0 + 1:i1]
    headers = [i for i, l in enumerate(seg) if l.startswith('Error in bpy.app.handlers')]
    by_index = {}
    for i in headers:
        idx = seg[i].split('[', 1)[1].split(']', 1)[0]
        by_index[idx] = by_index.get(idx, 0) + 1
    no_detail = sum(1 for i in headers
                    if i + 1 >= len(seg) or not (seg[i + 1].startswith('Traceback') or seg[i + 1].startswith('object')))
    after = '\n'.join(lines[i1 + 1:])
    return {
        'handler_errors': len(headers), 'by_handler_index': by_index, 'headers_without_detail': no_detail,
        'tracebacks': sum(l.startswith('Traceback') for l in seg),
        'recursion_errors': sum(('RecursionError' in l) for l in seg if l.startswith(('RecursionError', 'object type name'))),
        'memory_errors': sum(('MemoryError' in l) for l in seg if l.startswith(('MemoryError', 'object type name'))),
        'lost_sys_stderr': sum(l.strip() == 'lost sys.stderr' for l in seg),
        'later_handler_error_printed': LATER_HANDLER_MARKER in after,
        'later_handler_traceback_printed': ('Traceback' in after and LATER_HANDLER_MARKER in after),
        'later_stderr_write_printed': LATER_WRITE_MARKER in after,
        'markers_found': markers,
    }


def run_case(args, case, workdir, limit=0):
    c = case_dict(case)
    name, handlers, trig, raw, scene = c['name'], c['handlers'], c['trigger'], c['raw'], c['scene']
    if getattr(args, 'standin_for_goo', False):
        handlers = ','.join('standin' if h == 'goo' else h for h in handlers.split(','))
    if limit:
        name = f'{name}@{limit}'
    cdir = os.path.join(workdir, name)
    os.makedirs(cdir)
    js = os.path.join(cdir, 'result.json')
    wargs = ['--worker', '--handlers', handlers, '--trigger', trig, '--scene', scene,
             '--sdk', args.sdk, '--addons', os.path.join(cdir, 'addons'), '--json', js] + (['--raw'] if raw else []) + \
        (['--recursion-limit', str(limit)] if limit else []) + (['--sync'] if c['sync'] else []) + \
        (['--owners', str(c['owners'])] if c['owners'] != 3 else [])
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
    # Blender's temporary files, and its crash log if it crashes
    # (blender.crash.txt), go into the case's folder, not the user's TEMP.
    tmp = os.path.join(cdir, 'tmp')
    os.makedirs(tmp)
    for var in ('TEMP', 'TMP', 'TMPDIR'):
        env[var] = tmp
    t = time.time()
    with open(os.path.join(cdir, 'stdout.txt'), 'w', encoding='utf-8') as fo, \
            open(os.path.join(cdir, 'stderr.txt'), 'w', encoding='utf-8') as fe:
        rc, mem = run_limited(cmd, fo, fe, env, args.timeout, int(args.mem_gb * 1024 ** 3))
    crash = [f for f in os.listdir(tmp) if f.endswith('.crash.txt')]
    for f in crash:
        shutil.copy(os.path.join(tmp, f), os.path.join(cdir, 'crash_' + f))
    res = {'case': name, 'handlers': handlers, 'trigger': trig, 'raw': raw, 'scene': scene,
           'sync': c['sync'], 'owners': c['owners'], 'returncode': rc, 'wall_s': round(time.time() - t, 1), 'memory': mem, 'crash_logs': crash}
    if os.path.isfile(js):
        with open(js, encoding='utf-8') as f:
            res['worker'] = json.load(f)
    with open(os.path.join(cdir, 'stderr.txt'), encoding='utf-8', errors='replace') as f:
        res['stderr'] = parse_stderr(f.read())
    return res


# ---- process limits -----------------------------------------------------------
# Windows has no RLIMIT_AS: each case's process goes into a Job Object that
# caps its committed memory, kills it when the job is closed (time limit) and
# suppresses the crash dialog, which would otherwise wait until the time limit.
JOB_OBJECT_LIMIT_PROCESS_MEMORY = 0x00000100
JOB_OBJECT_LIMIT_DIE_ON_UNHANDLED_EXCEPTION = 0x00000400
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000
JOB_OBJECT_EXTENDED_LIMIT_INFORMATION_CLASS = 9


def job_structs():
    """JOBOBJECT_EXTENDED_LIMIT_INFORMATION with Windows' fixed-size types
    (DWORD 4 bytes, LARGE_INTEGER and ULONGLONG 8, SIZE_T and ULONG_PTR
    pointer-sized), so its layout can be checked on any platform."""
    import ctypes

    class BASIC(ctypes.Structure):
        _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64),
                    ('LimitFlags', ctypes.c_uint32), ('MinimumWorkingSetSize', ctypes.c_size_t),
                    ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', ctypes.c_uint32),
                    ('Affinity', ctypes.c_size_t), ('PriorityClass', ctypes.c_uint32),
                    ('SchedulingClass', ctypes.c_uint32)]

    class IO(ctypes.Structure):
        _fields_ = [(n, ctypes.c_uint64) for n in ('ReadOperationCount', 'WriteOperationCount',
                                                   'OtherOperationCount', 'ReadTransferCount',
                                                   'WriteTransferCount', 'OtherTransferCount')]

    class EXTENDED(ctypes.Structure):
        _fields_ = [('BasicLimitInformation', BASIC), ('IoInfo', IO),
                    ('ProcessMemoryLimit', ctypes.c_size_t), ('JobMemoryLimit', ctypes.c_size_t),
                    ('PeakProcessMemoryUsed', ctypes.c_size_t), ('PeakJobMemoryUsed', ctypes.c_size_t)]
    return EXTENDED


class WindowsJob:
    def __init__(self, limit_bytes):
        import ctypes
        from ctypes import wintypes
        self.ct = ctypes
        k = self.k32 = ctypes.WinDLL('kernel32', use_last_error=True)
        k.CreateJobObjectW.restype = wintypes.HANDLE
        k.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
        k.SetInformationJobObject.restype = wintypes.BOOL
        k.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
        k.QueryInformationJobObject.restype = wintypes.BOOL
        k.QueryInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD,
                                                ctypes.POINTER(wintypes.DWORD)]
        k.AssignProcessToJobObject.restype = wintypes.BOOL
        k.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
        k.CloseHandle.restype = wintypes.BOOL
        k.CloseHandle.argtypes = [wintypes.HANDLE]
        self.EXT = job_structs()
        self.handle = k.CreateJobObjectW(None, None)
        if not self.handle:
            raise OSError(ctypes.get_last_error(), 'CreateJobObjectW failed')
        info = self.EXT()
        info.BasicLimitInformation.LimitFlags = (JOB_OBJECT_LIMIT_PROCESS_MEMORY | JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
                                                 | JOB_OBJECT_LIMIT_DIE_ON_UNHANDLED_EXCEPTION)
        info.ProcessMemoryLimit = limit_bytes
        if not k.SetInformationJobObject(self.handle, JOB_OBJECT_EXTENDED_LIMIT_INFORMATION_CLASS,
                                         ctypes.byref(info), ctypes.sizeof(info)):
            err = ctypes.get_last_error()
            self.close()
            raise OSError(err, 'SetInformationJobObject failed')

    def assign(self, process_handle):
        if not self.k32.AssignProcessToJobObject(self.handle, process_handle):
            raise OSError(self.ct.get_last_error(), 'AssignProcessToJobObject failed')

    def peak_bytes(self):
        info = self.EXT()
        if not self.k32.QueryInformationJobObject(self.handle, JOB_OBJECT_EXTENDED_LIMIT_INFORMATION_CLASS,
                                                  self.ct.byref(info), self.ct.sizeof(info), None):
            return None
        return int(info.PeakProcessMemoryUsed)

    def close(self):
        if self.handle:
            self.k32.CloseHandle(self.handle)  # kills anything still in the job
            self.handle = None


def run_limited(cmd, fo, fe, env, timeout, limit_bytes):
    """Run one case. Returns (exit code or 'timeout', memory record). The
    memory cap is the process's address space on Linux and macOS and its
    committed memory on Windows. limit_bytes 0 means no cap (not used by the
    documented procedure)."""
    mem = {'limit_bytes': limit_bytes or None, 'peak_bytes': None, 'kind': None, 'near_limit': False}
    deadline = time.time() + timeout
    if os.name == 'nt':
        job = WindowsJob(limit_bytes) if limit_bytes else None
        p = subprocess.Popen(cmd, stdout=fo, stderr=fe, env=env)
        try:
            if job:
                job.assign(int(p._handle))
            try:
                rc = p.wait(timeout=max(0.0, deadline - time.time()))
            except subprocess.TimeoutExpired:
                rc = 'timeout'
            if job:
                mem['peak_bytes'], mem['kind'] = job.peak_bytes(), 'peak committed memory (Job Object)'
        finally:
            if job:
                job.close()
            if p.poll() is None:
                p.kill()
                p.wait()
    else:
        def limits():
            import resource
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            if limit_bytes:
                resource.setrlimit(resource.RLIMIT_AS, (limit_bytes, limit_bytes))
        p = subprocess.Popen(cmd, stdout=fo, stderr=fe, env=env, preexec_fn=limits)
        rc = None
        while rc is None:
            pid, status, usage = os.wait4(p.pid, os.WNOHANG)
            if pid:
                rc = os.waitstatus_to_exitcode(status)
                p.returncode = rc  # reaped here, so Popen must not wait again
                scale = 1 if sys.platform == 'darwin' else 1024  # ru_maxrss: bytes on macOS, KiB on Linux
                mem['peak_bytes'], mem['kind'] = usage.ru_maxrss * scale, 'peak resident memory (rusage)'
            elif time.time() > deadline:
                p.kill()
                os.wait4(p.pid, 0)
                p.returncode = -9
                rc = 'timeout'
            else:
                time.sleep(0.05)
    if mem['peak_bytes'] and limit_bytes:
        mem['near_limit'] = mem['peak_bytes'] >= 0.9 * limit_bytes
    return rc, mem


def stop_reason(r, sdk_ok):
    """Why the run must stop after this case, or None. Anything here means
    the case did not give usable evidence, or the run endangered something."""
    if not sdk_ok:
        return 'the SDK changed'
    if r['returncode'] == 'timeout':
        return 'time limit reached'
    if r['returncode'] != 0:
        return f"Blender exited with code {r['returncode']}" + (' and left a crash log' if r['crash_logs'] else '')
    if r['memory'].get('near_limit'):
        return 'memory use reached 90 % of the cap'
    if 'worker' not in r:
        return 'the case wrote no result'
    if r['worker'].get('worker_error'):
        return 'the case could not run: ' + r['worker']['worker_error'].strip().splitlines()[-1]
    return None


GROUP_TRIGGERS = ('groups', 'groups_op', 'groups_light', 'groups_rename')


def summarise_s2b(results):
    """The S2b table: as summarise(), plus the scene, the cache flags reset
    over all materials and meshes, and the recursion headroom at the change."""
    rows = ['| Case | Handlers | Trigger | Scene | Owners | Max nesting | Calls per handler | '
            'Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | '
            'Stored values wrong | Edited data flagged | Flags reset (materials, meshes) | '
            'Headroom at change | Later error printed | Time (s) | Peak memory (MB) | Exit |',
            '|' + '---|' * 18]
    for r in results:
        w = r.get('worker', {})
        st = w.get('stats', {})
        calls = ', '.join(f"{k} {v['calls']}" for k, v in st.items()) or ('raw' if r['raw'] else '-')
        exc = ', '.join(f"{k}: " + ' '.join(f'{n} {c}' for n, c in v['exceptions'].items())
                        for k, v in st.items() if v['exceptions']) or 'none'
        s = r['stderr']
        stored = w.get('stored')
        wrong = f"{len(stored.get('wrong', []))}/{stored.get('checked', '?')}" if stored else 'n/a'
        if stored and 'render' in stored:
            wr = stored.get('wrong_after_render')
            wrong += f" (after render: {len(wr)})" if wr is not None else " (render failed)"
        before, after = w.get('arm_cached_before', {}), w.get('arm_cached_after', {})
        mats = [k for k in after if k.startswith('H11_Mat_')]
        meshes = [k for k in after if k.startswith('H11_Mesh_')]
        edited = {'material': ['H11_Mat_A'], 'evaluate': ['H11_Mat_A'], 'mesh': ['H11_Mesh_A'],
                  'mesh_material': ['H11_Mat_A', 'H11_Mesh_A'], 'groups_op': ['H11_Mat_A'],
                  'groups_rename': ['H11_Mat_A']}.get(r['trigger'], [])
        flagged = ', '.join(f"{k.split('_')[1]} {'yes' if not after.get(k, True) else 'NO'}"
                            for k in edited if before.get(k)) or '-'
        reset = (f"{sum(1 for k in mats if before.get(k) and not after[k])}/{len(mats)}, "
                 f"{sum(1 for k in meshes if before.get(k) and not after[k])}/{len(meshes)}") if after else '-'
        later = ('yes' if s['later_handler_error_printed'] else 'NO') + ' / ' + \
                ('yes' if s['later_stderr_write_printed'] else 'NO')
        err = w.get('worker_error')
        peak = r.get('memory', {}).get('peak_bytes')
        peak = f'{peak / 1024 ** 2:.0f}' if peak else '-'
        rows.append(f"| {r['case']} | {r['handlers']} | {r['trigger']} | {r.get('scene', '-')} | "
                    f"{r.get('owners', 3)} | {w.get('max_nesting', '-')} | {calls} | {exc} | "
                    f"{s['handler_errors']} ({s['headers_without_detail']}) | {s['lost_sys_stderr']} | {wrong} | "
                    f"{flagged} | {reset} | {w.get('headroom_at_trigger', '-')} | {later} | "
                    f"{w.get('elapsed_s', '-')} | {peak} | "
                    f"{r['returncode']}{' worker error' if err else ''}{' crash log' if r.get('crash_logs') else ''} |")
    return '\n'.join(rows)


def summarise(results):
    rows = ['| Case | Handlers | Trigger | Max nesting | Calls per handler | Exceptions seen by wrappers | '
            'Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | arm_cached reset | '
            'Later error printed | Time (s) | Peak memory (MB) | Exit |',
            '|' + '---|' * 14]
    for r in results:
        w = r.get('worker', {})
        st = w.get('stats', {})
        calls = ', '.join(f"{k} {v['calls']}" for k, v in st.items()) or ('raw' if r['raw'] else '-')
        exc = ', '.join(f"{k}: " + ' '.join(f'{n} {c}' for n, c in v['exceptions'].items())
                        for k, v in st.items() if v['exceptions']) or 'none'
        s = r['stderr']
        stored = w.get('stored')
        wrong = f"{len(stored.get('wrong', []))}/{stored.get('checked', '?')}" if stored else 'n/a'
        if stored and 'render' in stored:
            wr = stored.get('wrong_after_render')
            wrong += f" (after render: {len(wr)})" if wr is not None else " (render failed)"
        before, after = w.get('arm_cached_before', {}), w.get('arm_cached_after', {})
        edited = {'material': ('H11_Mat_A',), 'mesh': ('H11_Mesh_A',), 'evaluate': ('H11_Mat_A',),
                  'mesh_material': ('H11_Mat_A', 'H11_Mesh_A'), 'groups': ('H11_Mat_A',)}.get(r['trigger'], ())
        changed = [k for k in edited if k in after]
        reset = ', '.join(f"{k.split('_')[1]} {'yes' if not after[k] else 'NO'}" for k in changed
                          if before.get(k)) or '-'
        later = ('yes' if s['later_handler_error_printed'] else 'NO') + ' / ' + \
                ('yes' if s['later_stderr_write_printed'] else 'NO')
        err = w.get('worker_error')
        peak = r.get('memory', {}).get('peak_bytes')
        peak = f'{peak / 1024 ** 2:.0f}' if peak else '-'
        rows.append(f"| {r['case']} | {r['handlers']} | {r['trigger']} | {w.get('max_nesting', '-')} | {calls} | "
                    f"{exc} | {s['handler_errors']} ({s['headers_without_detail']}) | {s['lost_sys_stderr']} | "
                    f"{wrong} | {reset} | {later} | {w.get('elapsed_s', '-')} | {peak} | "
                    f"{r['returncode']}{' worker error' if err else ''}{' crash log' if r.get('crash_logs') else ''} |")
    return '\n'.join(rows)


def driver(argv):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--python', help='a Python with the bpy module (stock Blender, step S1)')
    g.add_argument('--blender', help='a Blender executable, e.g. Goo Engine 4.4.3 (step S2)')
    ap.add_argument('--sdk', required=True, help='Armory SDK copy (read only; fingerprinted before and after)')
    ap.add_argument('--out', required=True, help='a new, empty folder for the results')
    ap.add_argument('--set', choices=tuple(CASE_SETS), default=None,
                    help='case set (default: s1 with --python, s2 with --blender)')
    ap.add_argument('--standin-for-goo', action='store_true', help="run the cases that name Goo's handler with "
                    "the stand-in instead (stock Blender: checks the tool, says nothing about Goo)")
    ap.add_argument('--cases', nargs='*', help='only these case names')
    ap.add_argument('--timeout', type=float, default=300, help='seconds per case')
    ap.add_argument('--recursion-limits', default='', help='run each selected case at these Python recursion '
                    'limits, e.g. 990:1010 (moves where the deepest failure lands)')
    ap.add_argument('--mem-gb', type=float, default=8, help='memory cap per case: address space on Linux and '
                    'macOS, committed memory on Windows (a Job Object); 0 for none')
    ap.add_argument('--keep-going', action='store_true', help='do not stop after a case that crashed, timed out, '
                    'neared the memory cap or could not run (the run always stops if the SDK changed)')
    args = ap.parse_args(argv)
    args.sdk = os.path.abspath(args.sdk)
    out = os.path.abspath(args.out)
    if os.path.exists(out) and os.listdir(out):
        raise SystemExit(f'--out must be new or empty: {out}')
    if os.path.commonpath([out, args.sdk]) == args.sdk:
        raise SystemExit('--out must not be inside --sdk')
    os.makedirs(out, exist_ok=True)
    args.set = args.set or ('s2' if args.blender else 's1')
    cases = CASE_SETS[args.set]
    if args.cases:
        cases = [c for c in cases if case_dict(c)['name'] in args.cases]
    limits = [0]
    if args.recursion_limits:
        lo, hi = (int(x) for x in args.recursion_limits.split(':'))
        limits = list(range(lo, hi + 1))
    fp0 = fingerprint(args.sdk)
    results, stopped = [], None
    for c, lim in ((c, lim) for c in cases for lim in limits):
        cname = case_dict(c)['name']
        print(f'[h11] {cname}{"@" + str(lim) if lim else ""} ...', flush=True)
        try:
            r = run_case(args, c, out, lim)
        except OSError as e:  # e.g. the memory cap could not be applied
            stopped = f'{cname}: the case could not be started: {e}'
            break
        sdk_ok = fingerprint(args.sdk) == fp0
        peak = r['memory'].get('peak_bytes')
        print(f"[h11]   exit {r['returncode']}, {r['wall_s']} s, nesting {r.get('worker', {}).get('max_nesting')}, "
              f"stderr handler errors {r['stderr']['handler_errors']}, "
              f"peak memory {f'{peak / 1024 ** 2:.0f} MB' if peak else 'not measured'}", flush=True)
        results.append(r)
        why = stop_reason(r, sdk_ok)
        if why and (not args.keep_going or not sdk_ok):
            stopped = f"{r['case']}: {why}"
            break
    fp1 = fingerprint(args.sdk)
    summary = {'sdk': args.sdk, 'sdk_fingerprint_before': fp0, 'sdk_fingerprint_after': fp1,
               'sdk_unchanged': fp0 == fp1, 'interpreter': args.python or args.blender,
               'host': platform.platform(), 'driver_python': sys.version.split()[0],
               'arguments': {k: v for k, v in vars(args).items()}, 'tool': tool_provenance(),
               'stopped_early': stopped, 'results': results}
    with open(os.path.join(out, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=1, sort_keys=True)
    table = summarise_s2b(results) if args.set.startswith('s2b') else summarise(results)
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


def tool_provenance():
    """What produced the results: this file's SHA-256 and, if git is there,
    the checkout's commit and whether the investigation tools differ from it."""
    import hashlib
    with open(os.path.abspath(__file__), 'rb') as f:
        info = {'file': os.path.basename(__file__), 'sha256': hashlib.sha256(f.read()).hexdigest()}
    try:
        info['commit'] = subprocess.run(['git', '-C', HERE, 'rev-parse', 'HEAD'], capture_output=True,
                                        text=True, timeout=30).stdout.strip() or None
        info['tools_modified'] = bool(subprocess.run(['git', '-C', HERE, 'status', '--porcelain', '--', '.'],
                                                     capture_output=True, text=True, timeout=30).stdout.strip())
    except (OSError, subprocess.SubprocessError):
        info['commit'] = None
    return info


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if '--worker' in argv:
        worker(argv)
    else:
        sys.exit(driver(argv))
