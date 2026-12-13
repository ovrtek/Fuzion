"""Fuzion Engine - Phase 1 headless baseline harness.

Loads the Armory SDK add-on into a running Blender (a Goo Engine binary, a stock
Blender binary, or the `bpy` Python module), builds a deterministic test scene,
and runs Armory's *export* stage (scene data, render path, logic-node Haxe
generation, material -> GLSL generation). It does NOT run khamake/Haxe/krafix,
so it validates the Blender-side integration only, not the compiled runtime.

Usage (via run_baseline.sh, which isolates Blender's config/scripts dirs):
    blender -b --factory-startup --python fuzion_baseline.py -- \
        --sdk /path/to/ArmorySDK-copy --out /path/to/results --phase gameplay_forward
    python3.11 fuzion_baseline.py --sdk ... --out ... --phase materials   # bpy module

Phases:
    gameplay_forward   AV TEST style gameplay scene, Forward render path
    gameplay_deferred  same scene, Deferred render path
    materials          one plane per shader node type (all ShaderNode* types this
                       Blender build registers, incl. Goo Engine nodes if present)

Safety: point --sdk at a *copy* of the SDK. Armory's own start-up code chmods the
SDK's bundled binaries and rewrites the installed armory.py; this harness installs
armory.py into <out>/scripts/addons, never into the user's Blender config.
"""

import argparse
import json
import os
import re
import shutil
import sys
import time
import traceback
import wave

ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]

ap = argparse.ArgumentParser()
ap.add_argument('--sdk', required=True, help='Armory SDK root (contains armory.py, armory/, Kha/)')
ap.add_argument('--out', required=True, help='Results directory (created)')
ap.add_argument('--phase', required=True, choices=['gameplay_forward', 'gameplay_deferred', 'materials'])
ap.add_argument('--skip-world-probes', action='store_true',
                help='Disable irradiance/radiance probe baking (it runs the SDK binaries kraffiti/cmft). '
                     'Use only where those binaries cannot run; leave off for a full local baseline.')
ARGS = ap.parse_args(ARGV)

SDK = os.path.abspath(ARGS.sdk)
OUT = os.path.abspath(os.path.join(ARGS.out, ARGS.phase))
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

import bpy  # noqa: E402  (imported after argument parsing on purpose)
import addon_utils  # noqa: E402

HARNESS_NOTES = []
try:
    import aud  # noqa: F401  (present in Blender/Goo binaries)
except ImportError:
    # The PyPI `bpy` module does not ship audaspace's `aud`; Armory's lightmapper
    # imports it at load time (only for completion sounds). Stub it in module mode.
    import types
    sys.modules['aud'] = types.ModuleType('aud')
    HARNESS_NOTES.append('aud module missing (bpy-module build); stubbed for import only')

REPORT = {
    'phase': ARGS.phase,
    'blender': {
        'version_string': bpy.app.version_string,
        'version': list(bpy.app.version),
        'build_hash': bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes) else str(bpy.app.build_hash),
        'build_date': bpy.app.build_date.decode() if isinstance(bpy.app.build_date, bytes) else str(bpy.app.build_date),
        'background': bpy.app.background,
        'is_goo_engine': hasattr(bpy.types, 'ShaderNodeShaderInfo'),
    },
    'sdk': SDK,
    'steps': [],
    'warnings': [],
    'errors': [],
}
T0 = time.time()


def step(name, ok, detail=None):
    REPORT['steps'].append({'step': name, 'ok': bool(ok), 'detail': detail, 't': round(time.time() - T0, 2)})
    print(f'[fuzion-baseline] {"OK  " if ok else "FAIL"} {name}' + (f' :: {detail}' if detail and not ok else ''))


def write_report():
    REPORT['elapsed_s'] = round(time.time() - T0, 2)
    with open(os.path.join(OUT, 'report.json'), 'w', encoding='utf-8') as f:
        json.dump(REPORT, f, indent=2, default=str)


# --------------------------------------------------------------------------
# 1. Static check: every icon literal used by the Armory add-on must exist.
# --------------------------------------------------------------------------
def check_icons():
    valid = set(bpy.types.UILayout.bl_rna.functions['prop'].parameters['icon'].enum_items.keys())
    pat = re.compile(r"""icon\s*=\s*['"]([A-Z0-9_]+)['"]""")
    missing = []
    roots = [os.path.join(SDK, 'armory.py'), os.path.join(SDK, 'armory', 'blender')]
    for root in roots:
        files = [root] if os.path.isfile(root) else [
            os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f.endswith('.py')]
        for fp in files:
            with open(fp, encoding='utf-8', errors='replace') as f:
                for ln, line in enumerate(f, 1):
                    for icon in pat.findall(line):
                        if icon not in valid:
                            missing.append({'file': os.path.relpath(fp, SDK), 'line': ln, 'icon': icon,
                                            'code': line.strip()[:160]})
    REPORT['missing_icons'] = missing
    step('static icon check', True, f'{len(missing)} icon literal(s) not defined in this Blender build')


# --------------------------------------------------------------------------
# 2. Register the Armory add-on from an isolated copy of armory.py.
# --------------------------------------------------------------------------
def register_armory():
    addons_dir = os.path.join(ARGS.out, ARGS.phase, 'scripts', 'addons')
    os.makedirs(addons_dir, exist_ok=True)
    shutil.copy(os.path.join(SDK, 'armory.py'), os.path.join(addons_dir, 'armory.py'))
    if addons_dir not in sys.path:
        sys.path.insert(0, addons_dir)
    os.environ['ARMSDK'] = SDK  # Armory checks this before its preferences
    mod = addon_utils.enable('armory', default_set=True, persistent=True, handle_error=None)
    if mod is None:
        raise RuntimeError('addon_utils.enable("armory") returned None')
    prefs = bpy.context.preferences.addons['armory'].preferences
    prefs.sdk_path = SDK
    # Armory's start-up chmods the SDK's bundled binaries to 0o777 on Linux/macOS
    # (and raises if any is missing). The harness must not modify the SDK, and the
    # export stage does not run those binaries, so disable it for this process.
    sys.modules['armory'].apply_unix_permissions = lambda sdk: None
    HARNESS_NOTES.append('armory.apply_unix_permissions disabled by harness (no SDK permission changes)')
    REPORT['notes'] = HARNESS_NOTES
    # Armory defers start-up to a timer that never fires in background mode;
    # call the same routine directly.
    sys.modules['armory'].restart_armory(bpy.context)
    import arm  # noqa: F401  (now importable from <SDK>/armory/blender)
    if 'Arm' not in bpy.data.worlds:
        import arm.props
        arm.props.create_wrd()
    step('register Armory add-on', 'Arm' in bpy.data.worlds)


# --------------------------------------------------------------------------
# 3. Capture Armory log output, attributed to the material being parsed.
# --------------------------------------------------------------------------
CURRENT_MATERIAL = [None]
MATERIAL_EXCEPTIONS = {}


def hook_armory():
    import arm.log
    import arm.material.make as make_material

    orig_warn, orig_error = arm.log.warn, arm.log.error

    def warn(text):
        REPORT['warnings'].append({'material': CURRENT_MATERIAL[0], 'text': str(text)})
        return orig_warn(text)

    def error(text):
        REPORT['errors'].append({'material': CURRENT_MATERIAL[0], 'text': str(text)})
        return orig_error(text)

    arm.log.warn, arm.log.error = warn, error
    # Modules that did `from arm.log import ...` are not used for warnings in
    # the material pipeline (they call log.warn via the module), so this is enough.

    orig_parse = make_material.parse

    def parse(material, *a, **kw):
        CURRENT_MATERIAL[0] = material.name
        try:
            return orig_parse(material, *a, **kw)
        except Exception:
            MATERIAL_EXCEPTIONS[material.name] = traceback.format_exc()
            raise
        finally:
            CURRENT_MATERIAL[0] = None

    make_material.parse = parse
    import arm.exporter
    arm.exporter.make_material.parse = parse


# --------------------------------------------------------------------------
# 4. Scene builders.
# --------------------------------------------------------------------------
def link(obj, scene):
    scene.collection.objects.link(obj)
    return obj


def mesh_object(name, scene, verts, faces):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    me.uv_layers.new(name='UVMap')
    return link(bpy.data.objects.new(name, me), scene)


def cube(name, scene, size=1.0, loc=(0, 0, 0)):
    s = size / 2
    v = [(-s, -s, -s), (s, -s, -s), (s, s, -s), (-s, s, -s), (-s, -s, s), (s, -s, s), (s, s, s), (-s, s, s)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = mesh_object(name, scene, v, f)
    o.location = loc
    return o


def plane(name, scene, size=1.0, loc=(0, 0, 0)):
    s = size / 2
    o = mesh_object(name, scene, [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)])
    o.location = loc
    return o


def principled_material(name, color=(0.8, 0.2, 0.2, 1.0)):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = color
    return m


def add_camera_and_lights(scene):
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0, -12, 6)
    cam.rotation_euler = (1.1, 0, 0)
    scene.camera = cam
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.7, 0.2, 0.4)
    point = link(bpy.data.objects.new('Point', bpy.data.lights.new('Point', 'POINT')), scene)
    point.location = (3, -2, 3)
    point.data.energy = 500
    spot = link(bpy.data.objects.new('Spot', bpy.data.lights.new('Spot', 'SPOT')), scene)
    spot.location = (-3, -2, 4)
    spot.data.energy = 800
    return cam


def build_rig(scene):
    """Two-bone armature, skinned mesh, and two actions (tests 4.4 slotted actions)."""
    arm_data = bpy.data.armatures.new('AV_Rig')
    rig = link(bpy.data.objects.new('AV_Rig', arm_data), scene)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    b0 = arm_data.edit_bones.new('Root')
    b0.head, b0.tail = (0, 0, 0), (0, 0, 1)
    b1 = arm_data.edit_bones.new('Arm')
    b1.head, b1.tail = (0, 0, 1), (0, 0, 2)
    b1.parent = b0
    bpy.ops.object.mode_set(mode='OBJECT')

    # Skinned mesh: a 2-segment column, weighted to both bones.
    verts, faces = [], []
    for z in (0.0, 1.0, 2.0):
        verts += [(-0.2, -0.2, z), (0.2, -0.2, z), (0.2, 0.2, z), (-0.2, 0.2, z)]
    for ring in (0, 1):
        a = ring * 4
        for i in range(4):
            j = (i + 1) % 4
            faces.append((a + i, a + j, a + 4 + j, a + 4 + i))
    body = mesh_object('AV_Frame', scene, verts, faces)
    body.data.materials.append(principled_material('AV_Frame_Mat', (0.1, 0.6, 0.9, 1)))
    vg_root = body.vertex_groups.new(name='Root')
    vg_arm = body.vertex_groups.new(name='Arm')
    vg_root.add(list(range(0, 8)), 1.0, 'REPLACE')
    vg_arm.add(list(range(4, 12)), 1.0, 'REPLACE')
    mod = body.modifiers.new('Armature', 'ARMATURE')
    mod.object = rig
    body.parent = rig

    def key_arm(obj, act_name, angle):
        if obj.pose is None:
            bpy.context.view_layer.update()  # pose is built on depsgraph evaluation
        obj.animation_data_create()
        obj.animation_data.action = None
        pb = obj.pose.bones['Arm']
        pb.rotation_mode = 'XYZ'
        for frame, a in ((1, 0.0), (10, angle), (20, 0.0)):
            pb.rotation_euler = (a, 0, 0)
            pb.keyframe_insert('rotation_euler', frame=frame)
        act = obj.animation_data.action
        act.name = act_name
        act.use_fake_user = True
        return act

    idle = key_arm(rig, 'AV_Idle', 0.3)
    attack = key_arm(rig, 'AV_Attack', 1.2)

    # A "shared library" action authored on a different rig (same bone names),
    # as OVRTEK would do when several Antivirus frames share animations. In
    # Blender 4.4 its slot identifier ("OBDonor_Rig") does not match AV_Rig.
    donor = link(bpy.data.objects.new('Donor_Rig', arm_data.copy()), scene)
    shared = key_arm(donor, 'AV_Shared_Dodge', -0.9)
    donor.animation_data.action = None
    bpy.data.objects.remove(donor)

    # Armory exports the active action plus every NLA strip action.
    rig.animation_data.action = idle
    track = rig.animation_data.nla_tracks.new()
    track.name = 'AV_Moves'
    strips = {}
    for i, act in enumerate((attack, shared)):
        strip = track.strips.new(act.name, 100 + i * 40, act)
        strips[act.name] = {
            'action_slot': getattr(getattr(strip, 'action_slot', None), 'identifier', None),
        }
    actions = [idle, attack, shared]
    REPORT['rig'] = {
        'actions': [a.name for a in actions],
        'action_has_slots_api': hasattr(idle, 'slots'),
        'slots': {a.name: [s.identifier for s in getattr(a, 'slots', [])] for a in actions},
        'legacy_fcurves': {a.name: len(a.fcurves) for a in actions},
        'nla_strips': strips,
    }
    return rig, body


def build_logic_tree():
    tree = bpy.data.node_groups.new('AV_Gameplay', 'ArmLogicTreeType')
    n = tree.nodes
    on_init = n.new('LNOnInitNode')
    printer = n.new('LNPrintNode')
    tree.links.new(on_init.outputs[0], printer.inputs[0])
    printer.inputs[1].default_value = 'AV TEST baseline: logic nodes running'
    key = n.new('LNMergedKeyboardNode')
    spawn = n.new('LNSpawnObjectNode')
    tree.links.new(key.outputs[0], spawn.inputs[0])
    mouse = n.new('LNMergedMouseNode')
    printer2 = n.new('LNPrintNode')
    tree.links.new(mouse.outputs[0], printer2.inputs[0])
    pad = n.new('LNMergedGamepadNode')
    impulse = n.new('LNApplyImpulseNode')
    tree.links.new(pad.outputs[0], impulse.inputs[0])
    play = n.new('LNPlayActionFromNode')
    tree.links.new(on_init.outputs[0], play.inputs[0])
    set_scene = n.new('LNSetSceneNode')
    key2 = n.new('LNMergedKeyboardNode')
    tree.links.new(key2.outputs[0], set_scene.inputs[0])
    tree.use_fake_user = True
    return tree


def write_silent_wav(path):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(22050)
        w.writeframes(b'\x00\x00' * 2205)


def clear_startup_objects():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)


def build_gameplay_scene(renderer):
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'AVTest'
    add_camera_and_lights(scene)
    ground = plane('Ground', scene, 40)
    ground.data.materials.append(principled_material('Ground_Mat', (0.3, 0.3, 0.3, 1)))
    rig, body = build_rig(scene)
    crate = cube('Crate', scene, 1.0, (2, 0, 3))
    crate.data.materials.append(principled_material('Crate_Mat', (0.7, 0.5, 0.2, 1)))
    bullet = cube('Bullet', scene, 0.2, (0, 0, -10))
    bullet.data.materials.append(principled_material('Bullet_Mat', (1, 1, 0, 1)))

    # Object-level animation.
    crate.animation_data_create()
    for frame, z in ((1, 3.0), (30, 4.0)):
        crate.location.z = z
        crate.keyframe_insert('location', frame=frame, index=2)

    # Rigid-body physics (Bullet in Armory).
    for obj, kind in ((ground, 'PASSIVE'), (crate, 'ACTIVE')):
        with bpy.context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
            bpy.ops.rigidbody.object_add(type=kind)

    # Audio.
    wav = os.path.join(OUT, 'silence.wav')
    write_silent_wav(wav)
    spk = link(bpy.data.objects.new('Speaker', bpy.data.speakers.new('Speaker')), scene)
    spk.data.sound = bpy.data.sounds.load(wav)

    # Traits: logic nodes + a bundled Haxe trait.
    tree = build_logic_tree()
    t = rig.arm_traitlist.add()
    t.type_prop = 'Logic Nodes'
    t.node_tree_prop = tree
    t2 = crate.arm_traitlist.add()
    t2.type_prop = 'Bundled Script'
    t2.class_name_prop = 'SimpleRotateObject'

    # Second scene for transition tests.
    level2 = bpy.data.scenes.new('Level2')
    cube('Level2_Cube', level2, 1.0)

    import arm.utils
    arm.utils.check_default_props()  # Armory's UI normally does this before building
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = False  # JSON .arm output for inspection
    wrd.arm_physics = 'Enabled'
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = renderer
    apply_probe_option(rpdat)
    REPORT['scene'] = {'renderer': renderer, 'objects': [o.name for o in scene.objects]}


def build_material_scene():
    """One plane per shader node type, wired so the node feeds the surface."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'MatCoverage'
    add_camera_and_lights(scene)
    skip_prefixes = ('ShaderNodeOutput', 'ShaderNodeCustomGroup', 'ShaderNodeGroup', 'ShaderNodeTree')
    node_types = sorted(
        name for name in dir(bpy.types)
        if name.startswith('ShaderNode') and not name.startswith(skip_prefixes)
        and isinstance(getattr(bpy.types, name), type) and issubclass(getattr(bpy.types, name), bpy.types.ShaderNode))
    REPORT['node_types'] = {}
    goo_nodes = {'ShaderNodeShaderInfo', 'ShaderNodeLightInfo', 'ShaderNodeScreenspaceInfo', 'ShaderNodeSetDepth',
                 'ShaderNodeCurvature', 'ShaderNodeTexHexagon', 'ShaderNodeTwirl', 'ShaderNodeWaterRipples',
                 'ShaderNodeSdfPrimitive', 'ShaderNodeSdfOp', 'ShaderNodeSdfVectorOp', 'ShaderNodeSdfNoise',
                 'ShaderNodeOKLabColorRamp'}
    for i, idname in enumerate(node_types):
        mat = bpy.data.materials.new(f'cov_{idname}')
        mat.use_nodes = True
        nt = mat.node_tree
        out = nt.nodes.get('Material Output')
        bsdf = nt.nodes.get('Principled BSDF')
        try:
            node = nt.nodes.new(idname)
        except Exception as e:  # noqa: BLE001
            REPORT['node_types'][idname] = {'status': 'cannot_instantiate', 'detail': str(e)}
            bpy.data.materials.remove(mat)
            continue
        outputs = [s for s in node.outputs if s.enabled]
        wired = None
        shader_out = next((s for s in outputs if s.type == 'SHADER'), None)
        if shader_out is not None:
            # Shader node (incl. Goo "Set Depth", which also takes a Shader input).
            shader_in = next((s for s in node.inputs if s.type == 'SHADER'), None)
            if shader_in is not None:
                nt.links.new(bsdf.outputs[0], shader_in)
            nt.links.new(shader_out, out.inputs['Surface'])
            wired = 'surface'
        elif outputs:
            # Value/colour/vector node: route through Emission (the usual NPR pattern).
            emis = nt.nodes.new('ShaderNodeEmission')
            nt.links.new(outputs[0], emis.inputs['Color'])
            nt.links.new(emis.outputs[0], out.inputs['Surface'])
            wired = f'emission<-{outputs[0].name}'
            # A shader->RGB node needs a shader input: feed it a diffuse BSDF.
            shader_in = next((s for s in node.inputs if s.type == 'SHADER'), None)
            if shader_in is not None:
                diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
                nt.links.new(diff.outputs[0], shader_in)
                wired += ' (diffuse->shader input)'
        else:
            REPORT['node_types'][idname] = {'status': 'no_outputs'}
            bpy.data.materials.remove(mat)
            continue
        p = plane(f'cov_{i:03d}', scene, 0.9, ((i % 16) - 8, (i // 16) * 1.2, 0))
        p.data.materials.append(mat)
        REPORT['node_types'][idname] = {'status': 'pending', 'wired': wired, 'node_type': node.type,
                                        'material': mat.name, 'goo_only': idname in goo_nodes}
    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    apply_probe_option(rpdat)


# --------------------------------------------------------------------------
# 5. Run Armory's export stage (no khamake / Haxe / shader compiler).
# --------------------------------------------------------------------------
def apply_probe_option(rpdat):
    if ARGS.skip_world_probes:
        rpdat.arm_irradiance = False
        rpdat.arm_radiance = False
        HARNESS_NOTES.append('world irradiance/radiance probes disabled (--skip-world-probes)')


def armory_export():
    import arm.make as make
    import arm.make_state as state
    import arm.utils
    state.target = 'html5'
    state.is_play = False
    state.is_publish = False
    state.is_export = False
    wrd = bpy.data.worlds['Arm']
    fp = arm.utils.get_fp()
    os.chdir(fp)
    os.makedirs(os.path.join('Sources', arm.utils.safestr(wrd.arm_project_package)), exist_ok=True)
    make.export_data(fp, arm.utils.get_sdk_path())
    return arm.utils.get_fp_build()


def summarize_build(build_dir):
    files = []
    for d, _, fs in os.walk(build_dir):
        for f in fs:
            files.append(os.path.relpath(os.path.join(d, f), build_dir))
    files.sort()
    REPORT['build_dir'] = build_dir
    REPORT['build_file_count'] = len(files)
    REPORT['build_files_sample'] = files[:400]
    shaders = [f for f in files if f.startswith('compiled/Shaders/') and f.endswith('.glsl')]
    REPORT['generated_glsl_count'] = len(shaders)
    sources = []
    for d, _, fs in os.walk(os.path.join(os.path.dirname(build_dir), 'Sources')):
        sources += [os.path.relpath(os.path.join(d, f), os.path.dirname(build_dir)) for f in fs]
    REPORT['generated_sources'] = sorted(sources)


def inspect_scene_arm(build_dir, scene_name):
    path = None
    for ext in ('.json', '.arm'):
        cand = os.path.join(build_dir, 'compiled', 'Assets', scene_name + ext)
        if os.path.isfile(cand):
            path = cand
            break
    if path is None or path.endswith('.arm'):
        return {'found': path is not None, 'note': 'binary .arm not inspected' if path else None}
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    info = {'found': True, 'objects': {}}

    def walk(objs):
        for o in objs or []:
            entry = {'type': o.get('type'), 'traits': [t.get('class_name') for t in o.get('traits', []) or []]}
            if o.get('anim'):
                entry['anim'] = {k: (len(v) if isinstance(v, list) else v) for k, v in o['anim'].items()
                                 if k in ('tracks', 'begin', 'end', 'has_delta')}
            if o.get('bone_actions'):
                entry['bone_actions'] = o['bone_actions']
            if o.get('object_actions'):
                entry['object_actions'] = o['object_actions']
            info['objects'][o.get('name')] = entry
            walk(o.get('children'))

    walk(data.get('objects'))
    info['has_physics_world'] = any('PhysicsWorld' in str(t) for t in data.get('traits', []) or [])
    info['scene_traits'] = [t.get('class_name') for t in data.get('traits', []) or []]
    return info


def inspect_actions(build_dir):
    """Check that baked animation actually moves (slotted-action regression check)."""
    result = {}
    assets = os.path.join(build_dir, 'compiled', 'Assets', 'meshes')
    if not os.path.isdir(assets):
        return result
    for f in sorted(os.listdir(assets)):
        if not f.startswith('action_') or not f.endswith('.json'):
            continue
        with open(os.path.join(assets, f), encoding='utf-8') as fh:
            data = json.load(fh)
        tracks = {}

        def walk(objs):
            for o in objs or []:
                for tr in (o.get('anim') or {}).get('tracks', []):
                    vals = tr.get('values') or []
                    stride = 16 if tr.get('target') == 'transform' else 1
                    frames = [tuple(round(x, 4) for x in vals[i:i + stride]) for i in range(0, len(vals), stride)]
                    tracks[f"{o.get('name')}:{tr.get('target')}"] = {'frames': len(frames),
                                                                    'distinct': len(set(frames))}
                walk(o.get('children'))

        walk(data.get('objects'))
        result[f] = {'tracks': tracks,
                     'tracks_with_motion': sum(1 for t in tracks.values() if t['distinct'] > 1),
                     'track_count': len(tracks)}
    return result


def classify_materials():
    by_mat = {}
    for w in REPORT['warnings'] + REPORT['errors']:
        by_mat.setdefault(w['material'], []).append(w['text'])
    # Warnings emitted outside material.parse still name the tree.
    for w in REPORT['warnings']:
        m = re.search(r'Node tree "([^"]+)"', w['text'])
        if m and w['material'] is None:
            by_mat.setdefault(m.group(1), []).append(w['text'])
    for idname, entry in REPORT['node_types'].items():
        if entry.get('status') != 'pending':
            continue
        mat = entry['material']
        msgs = by_mat.get(mat, [])
        if mat in MATERIAL_EXCEPTIONS:
            entry['status'] = 'export_exception'
            entry['detail'] = MATERIAL_EXCEPTIONS[mat].strip().splitlines()[-1]
        elif any('not supported' in t for t in msgs):
            entry['status'] = 'unsupported'
            entry['detail'] = msgs
        elif msgs:
            entry['status'] = 'accepted_with_warnings'
            entry['detail'] = msgs
        else:
            entry['status'] = 'accepted'


def main():
    try:
        check_icons()
        register_armory()
        hook_armory()
        if ARGS.phase.startswith('gameplay'):
            build_gameplay_scene('Forward' if ARGS.phase.endswith('forward') else 'Deferred')
        else:
            build_material_scene()
        blend = os.path.join(OUT, 'project', 'fuzion_baseline.blend')
        os.makedirs(os.path.dirname(blend), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=blend)
        import arm.utils
        arm.utils.check_default_props()  # project name now taken from the .blend name
        step('build + save test scene', True, blend)

        attempts = 0
        while True:
            attempts += 1
            try:
                build_dir = armory_export()
                step('Armory export_data', True, f'attempt {attempts}')
                break
            except Exception:
                tb = traceback.format_exc()
                bad = [m for m in MATERIAL_EXCEPTIONS if bpy.data.materials.get(m)]
                if ARGS.phase == 'materials' and bad and attempts < 40:
                    # Drop the material that broke export and retry, so one bad
                    # node does not hide the results for all the others.
                    for m in bad:
                        mat = bpy.data.materials[m]
                        for o in [o for o in bpy.data.objects if o.data and getattr(o.data, 'materials', None)
                                  and mat.name in [x.name for x in o.data.materials if x]]:
                            bpy.data.objects.remove(o)
                        bpy.data.materials.remove(mat)
                    os.chdir(OUT)
                    continue
                step('Armory export_data', False, tb.strip().splitlines()[-1])
                REPORT['export_traceback'] = tb
                build_dir = None
                break

        if build_dir:
            summarize_build(build_dir)
            if ARGS.phase.startswith('gameplay'):
                REPORT['scene_arm'] = inspect_scene_arm(build_dir, 'AVTest')
                REPORT['level2_arm_exported'] = any(os.path.isfile(
                    os.path.join(build_dir, 'compiled', 'Assets', 'Level2' + e)) for e in ('.json', '.arm'))
                REPORT['actions'] = inspect_actions(build_dir)
        if ARGS.phase == 'materials':
            REPORT['material_exceptions'] = MATERIAL_EXCEPTIONS
            classify_materials()
    except Exception:
        tb = traceback.format_exc()
        REPORT['fatal'] = tb
        step('fatal', False, tb.strip().splitlines()[-1])
    finally:
        write_report()
        print(f'[fuzion-baseline] report: {os.path.join(OUT, "report.json")}')


main()
# Some Blender/bpy builds keep non-daemon threads alive after the script ends
# (observed with bpy 4.5.17), which hangs interpreter shutdown. The report is
# already on disk, so exit hard.
sys.stdout.flush()
sys.stderr.flush()
os._exit(0 if not REPORT.get('fatal') else 1)
