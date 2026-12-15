"""Fuzion Engine - render a Goo Engine reference image for a parity scene.

Run with the Goo Engine 4.4.3 binary, from its own isolated profile:

    goo-engine -b --factory-startup PROJECT.blend --python tools/parity/goo_reference_render.py -- \
        --out /path/to/goo_reference.png [--engine BLENDER_EEVEE] [--samples 1] [--states STATES.json]

PROJECT.blend is a scene saved by the regression harness, e.g.
<results>/npr_twirl/project/fuzion_baseline.blend. The script renders the
active scene's camera with Goo Engine's real-time engine and writes:

    OUT            the render as an 8-bit RGB PNG (view transform from the scene,
                   Standard in the parity scenes)
    OUT.ppm        the same pixels as a binary PPM (top row first), the format
                   the Krom probe writes, so comparisons need no PNG decoder
    OUT.json       Blender/Goo version, engine, resolution, timing, and every
                   pinned setting with the scene's value and Goo's default

Render settings are pinned for parity (docs/phase3/REFERENCE_RENDER_SETTINGS.md,
plan section 6.3): Standard view transform with Look None, exposure 0 and
gamma 1; no dither; 1 sample (no temporal jitter, so no anti-aliasing) and
pixel filter 0; soft shadows off and contact shadows off on every light;
shadow cube size, cascade size and cascade count taken from the Armory
render path the harness saved into the scene (scene["fuzion_armory"]); AO,
SSR, bloom, motion blur and volumetric lights off; opaque film. Settings that
Fuzion is meant to reproduce (the light threshold, light units, the world)
are left as the scene has them and recorded. A setting this build does not
have is listed under settings_missing, never silently skipped.

With --states, the states file the probe uses (fuzion_states.json) is
applied one state at a time, each from the authored scene, and every state is
rendered to OUT-stem.<state>.png (+ .ppm): object location and rotation
(Iron quaternion order x, y, z, w), light colour and strength scale, and an
action held at an exported frame index (the scene frame is the action's
first frame plus the index, as Armory's exporter numbers baked frames), and a
camera made perspective with a given field of view and clip range (the
probe's 'cameras' key, C20).

OUT.json also records Goo's stored light-group bits after the first render
(light_group_bits): Goo's own script recomputes them from the named light
groups when the file loads and before every render, numbering the names in
this session's order, so they show which lights Goo lets light and shadow
each material and Shader Info node in this session (gate 2b, D26: the
harness compares which sets meet, not the numbers).

If the .blend was produced on a build without Goo nodes (the harness then
uses a Python stand-in node called "Twirl"), the stand-in is replaced by Goo
Engine's ShaderNodeTwirl with the same inputs and links before rendering.

Provenance: original Fuzion code.
"""
import json
import os
import sys
import time

import bpy

ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []


def parse_args():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--engine', default='BLENDER_EEVEE',
                    help="render engine id (Goo Engine's real-time engine is BLENDER_EEVEE)")
    ap.add_argument('--samples', type=int, default=1)
    ap.add_argument('--states', help='fuzion_states.json: also render every state')
    return ap.parse_args(ARGV)


def replace_stand_in_nodes(report):
    for mat in bpy.data.materials:
        if not mat.node_tree:
            continue
        nt = mat.node_tree
        for node in list(nt.nodes):
            if node.bl_idname in ('ShaderNodeTwirl',) or node.name != 'Twirl':
                continue
            if not hasattr(bpy.types, 'ShaderNodeTwirl'):
                raise SystemExit('This build has no ShaderNodeTwirl: run the script with Goo Engine.')
            new = nt.nodes.new('ShaderNodeTwirl')
            new.location = node.location
            for name in ('Vector', 'Center', 'Amount'):
                old_in = node.inputs.get(name)
                if old_in is None:
                    continue
                if hasattr(old_in, 'default_value'):
                    try:
                        new.inputs[name].default_value = old_in.default_value
                    except (TypeError, ValueError):
                        pass
                for link in old_in.links:
                    nt.links.new(link.from_socket, new.inputs[name])
            old_out = node.outputs.get('Vector')
            if old_out is not None:
                for link in list(old_out.links):
                    nt.links.new(new.outputs['Vector'], link.to_socket)
            report.setdefault('replaced_nodes', []).append(f'{mat.name}/{node.name} ({node.bl_idname})')
            nt.nodes.remove(node)
            new.name = 'Twirl'


# Goo Engine 4.4.3 defaults (DNA_scene_defaults.h, DNA_light_defaults.h and the
# OpenColorIO configuration of that build), for the record in OUT.json.
GOO_DEFAULTS = {
    'view_settings.view_transform': 'AgX', 'view_settings.look': 'None', 'view_settings.exposure': 0.0,
    'view_settings.gamma': 1.0, 'render.dither_intensity': 1.0, 'eevee.taa_render_samples': 64,
    'render.filter_size': 1.5, 'eevee.use_soft_shadows': True, 'light.use_contact_shadow': False,
    'eevee.shadow_cube_size': '512', 'eevee.shadow_cascade_size': '1024', 'light.shadow_cascade_count': 4,
    'eevee.use_gtao': False, 'eevee.use_bloom': False, 'eevee.use_ssr': False,
    'render.use_motion_blur': False, 'eevee.use_volumetric_lights': True, 'render.film_transparent': False,
    'eevee.light_threshold': 0.01, 'eevee.use_shadow_high_bitdepth': False,
}


def armory_settings(scene):
    """The Armory render-path values the harness saved into the scene."""
    raw = scene.get('fuzion_armory')
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except (TypeError, ValueError):
        return {}


def pin(report, owner_name, owner, attr, value, why, key=None):
    key = key or f'{owner_name}.{attr}'
    if owner is None or not hasattr(owner, attr):
        report['settings_missing'].append(key)
        return
    before = getattr(owner, attr)
    try:
        setattr(owner, attr, value)
    except (TypeError, ValueError) as e:
        report['settings_missing'].append(f'{key} (cannot set {value!r}: {e})')
        return
    report['settings'].append({'setting': key, 'value': getattr(owner, attr), 'target': value, 'scene_value': before,
                               'goo_default': GOO_DEFAULTS.get(key), 'why': why})


def record(report, owner_name, owner, attr, why):
    key = f'{owner_name}.{attr}'
    if owner is None or not hasattr(owner, attr):
        report['settings_missing'].append(key)
        return
    report['settings'].append({'setting': key, 'value': getattr(owner, attr), 'scene_value': getattr(owner, attr),
                               'goo_default': GOO_DEFAULTS.get(key), 'why': why, 'pinned': False})


def world_record(scene):
    """Whether the world is one uniform colour (a Background node with nothing linked into it)."""
    w = scene.world
    if w is None:
        return {'world': None, 'uniform': True, 'colour': [0.0, 0.0, 0.0], 'strength': 0.0}
    if not w.use_nodes or not w.node_tree:
        return {'world': w.name, 'uniform': True, 'colour': list(w.color), 'strength': 1.0}
    out = next((n for n in w.node_tree.nodes if n.bl_idname == 'ShaderNodeOutputWorld' and n.is_active_output), None)
    links = out.inputs['Surface'].links if out else []
    bg = links[0].from_node if links else None
    if bg is None or bg.bl_idname != 'ShaderNodeBackground':
        return {'world': w.name, 'uniform': False, 'detail': f'surface is {bg.bl_idname if bg else None}'}
    uniform = not bg.inputs['Color'].is_linked and not bg.inputs['Strength'].is_linked
    rec = {'world': w.name, 'uniform': uniform, 'colour': list(bg.inputs['Color'].default_value)[:3],
           'strength': bg.inputs['Strength'].default_value}
    if not uniform:
        # what feeds the Background node: the C20 scenes declare a Sky Texture
        # or an Environment Texture world (run_tests.goo_settings_problems)
        col = bg.inputs['Color'].links
        rec['color_from'] = col[0].from_node.bl_idname if col else None
        rec['strength_linked'] = bg.inputs['Strength'].is_linked
        rec['detail'] = (f"Background Color from {rec['color_from']}"
                         + ('; Strength linked' if rec['strength_linked'] else ''))
    return rec


def pin_settings(scene, engine, samples, report):
    try:
        scene.render.engine = engine
    except TypeError as e:  # the engine enum is dynamic; Blender names the valid ids in the error
        raise SystemExit(f'render engine {engine} not available in this build: {e}')
    report['engine'] = engine
    report['samples'] = samples
    report['settings'], report['settings_missing'] = [], []
    vs, r, ee = scene.view_settings, scene.render, getattr(scene, 'eevee', None)
    arm = armory_settings(scene)
    report['armory'] = arm or 'not recorded in the scene (scene["fuzion_armory"] missing)'
    # Colour: Blender's Standard view transform is what Fuzion's Standard (sRGB) output reproduces (C9).
    pin(report, 'view_settings', vs, 'view_transform', 'Standard', 'the transfer Fuzion reproduces exactly (C9)')
    pin(report, 'view_settings', vs, 'look', 'None', 'no grading look')
    pin(report, 'view_settings', vs, 'exposure', 0.0, 'no exposure change')
    pin(report, 'view_settings', vs, 'gamma', 1.0, 'no extra gamma')
    # Blender dithers 8-bit output by default (dither_intensity 1.0): black pixels
    # become 0 or 1 at random. That is invisible but, near black, it is a large
    # OKLab difference (one sRGB step above 0 is dE_OK x100 = 6.7), and neither
    # the analytic reference nor Krom dithers. Parity renders are not dithered.
    pin(report, 'render', r, 'dither_intensity', 0.0, 'no random noise in 8-bit output')
    # Sampling: one sample means no temporal anti-aliasing and no soft-shadow accumulation.
    pin(report, 'eevee', ee, 'taa_render_samples', samples, 'one sample: no temporal accumulation')
    pin(report, 'render', r, 'filter_size', 0.0, 'no film reconstruction blur')
    # Shadows.
    pin(report, 'eevee', ee, 'use_soft_shadows', False, 'Armory and Fuzion draw hard (PCF) shadow-map shadows')
    for ob in scene.objects:
        if ob.type == 'LIGHT':
            pin(report, f'light[{ob.name}]', ob.data, 'use_contact_shadow', False,
                'no screen-space contact shadows in Armory', key='light.use_contact_shadow')
    if arm.get('shadowmap_cube'):
        pin(report, 'eevee', ee, 'shadow_cube_size', str(arm['shadowmap_cube']), "Armory's rp_shadowmap_cube")
    else:
        record(report, 'eevee', ee, 'shadow_cube_size', 'Armory value not recorded: left as the scene has it')
    if arm.get('shadowmap_cascade'):
        pin(report, 'eevee', ee, 'shadow_cascade_size', str(arm['shadowmap_cascade']), "Armory's rp_shadowmap_cascade")
    else:
        record(report, 'eevee', ee, 'shadow_cascade_size', 'Armory value not recorded: left as the scene has it')
    if arm.get('shadowmap_cascades'):
        for ob in scene.objects:
            if ob.type == 'LIGHT' and ob.data.type == 'SUN':
                pin(report, f'light[{ob.name}]', ob.data, 'shadow_cascade_count', int(arm['shadowmap_cascades']),
                    "Armory's rp_shadowmap_cascades", key='light.shadow_cascade_count')
    # Effects Armory renders differently or not at all; off on both sides.
    for attr, why in (('use_gtao', "Armory's SSAO is a different effect"), ('use_bloom', 'post effect, not part of parity'),
                      ('use_ssr', 'post effect, not part of parity'),
                      ('use_volumetric_lights', 'no volumes in parity scenes')):
        pin(report, 'eevee', ee, attr, False, why)
    # Motion blur has one switch: scene.render.use_motion_blur (R_MBLUR). Goo's
    # legacy EEVEE blurs only when it is on (gooengine/eevee_engine.cc,
    # eevee_motion_blur.cc: scene->r.mode & R_MBLUR, with eevee.motion_blur_max
    # > 0). Blender 4.2 removed eevee.use_motion_blur and moved its value into
    # R_MBLUR when old files load (versioning_400.cc), so Goo 4.4.3 has no
    # eevee.use_motion_blur to pin.
    pin(report, 'render', r, 'use_motion_blur', False,
        "no motion blur in parity; the only switch Goo's legacy EEVEE reads (R_MBLUR)")
    report.setdefault('notes', []).append(
        'eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur '
        "switch that Goo's legacy EEVEE reads, and it is pinned off")
    pin(report, 'render', r, 'film_transparent', False, 'opaque film, as Krom draws')
    # Kept as authored: these are part of what Fuzion must reproduce.
    record(report, 'eevee', ee, 'light_threshold', "Goo's light influence radius; Fuzion reproduces it (plan 1.1)")
    record(report, 'eevee', ee, 'use_shadow_high_bitdepth', 'shadow-map precision, as authored')
    report['world'] = world_record(scene)
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGB'
    r.image_settings.color_depth = '8'
    report['view_transform'] = vs.view_transform
    report['dither_intensity'] = getattr(r, 'dither_intensity', None)
    report['resolution'] = [r.resolution_x * r.resolution_percentage // 100,
                            r.resolution_y * r.resolution_percentage // 100]


def png_to_ppm(png, ppm):
    img = bpy.data.images.load(png, check_existing=False)
    w, h = img.size
    px = [0.0] * (w * h * img.channels)
    img.pixels.foreach_get(px)
    ch = img.channels
    import numpy as np  # bundled with Blender / Goo Engine
    a = np.asarray(px, dtype=np.float64).reshape(h, w, ch)[::-1, :, :3]  # Blender stores the bottom row first
    data = np.clip(a * 255.0 + 0.5, 0, 255).astype(np.uint8)
    with open(ppm, 'wb') as f:
        f.write(f'P6\n{w} {h}\n255\n'.encode('ascii'))
        f.write(data.tobytes())
    bpy.data.images.remove(img)


def _signed32(v):
    v = int(v) & 0xFFFFFFFF
    return v - (1 << 32) if v & 0x80000000 else v


def light_group_bits():
    """{'lights': {light object: [4 signed words]}, 'owners': {label: [light
    words, shadow words]}} of Goo's stored light-group bits as they are now;
    None in a build without them. Labels as the harness writes them:
    material "M", and Shader Info node "N" of material "M" for a node with
    Use Own Light Groups on."""
    if 'light_group_bits' not in bpy.types.Light.bl_rna.properties:
        return None
    out = {'lights': {}, 'owners': {}}
    for o in sorted((o for o in bpy.data.objects if o.type == 'LIGHT' and o.data is not None), key=lambda o: o.name):
        out['lights'][o.name] = [_signed32(v) for v in o.data.light_group_bits]

    def owner(label, x):
        if 'light_group_bits' in x.bl_rna.properties and 'light_group_shadow_bits' in x.bl_rna.properties:
            out['owners'][label] = [[_signed32(v) for v in x.light_group_bits],
                                    [_signed32(v) for v in x.light_group_shadow_bits]]
    for mat in sorted(bpy.data.materials, key=lambda m: m.name):
        owner(f'material "{mat.name}"', mat)
        for node in sorted(mat.node_tree.nodes if mat.node_tree else (), key=lambda n: n.name):
            if node.bl_idname == 'ShaderNodeShaderInfo' and getattr(node, 'use_own_light_groups', False):
                owner(f'Shader Info node "{node.name}" of material "{mat.name}"', node)
    return out


def render(scene, out, report):
    scene.render.filepath = out
    t = time.time()
    bpy.ops.render.render(write_still=True)
    report['render_seconds'] = round(time.time() - t, 3)
    png_to_ppm(out, out + '.ppm')
    report['png'] = out
    report['ppm'] = out + '.ppm'


def armature_of(ob):
    """The armature that deforms ob (Iron puts the animation on the skinned mesh)."""
    if ob.type == 'ARMATURE':
        return ob
    for m in ob.modifiers:
        if m.type == 'ARMATURE' and m.object is not None:
            return m.object
    return ob.parent if ob.parent is not None and ob.parent.type == 'ARMATURE' else None


def assign_action(arm, action):
    ad = arm.animation_data or arm.animation_data_create()
    ad.action = action
    # Blender 4.4 slotted actions: an action assigned without a matching slot animates nothing.
    if hasattr(ad, 'action_slot') and ad.action_slot is None and getattr(action, 'slots', None):
        slot = next((s for s in action.slots if getattr(s, 'target_id_type', 'OBJECT') == 'OBJECT'), action.slots[0])
        ad.action_slot = slot


def snapshot(scene):
    objs = {o.name: (o.location.copy(), o.rotation_mode, o.rotation_quaternion.copy(), o.rotation_euler.copy())
            for o in scene.objects}
    lights = {o.name: (tuple(o.data.color), o.data.energy) for o in scene.objects if o.type == 'LIGHT'}
    cams = {o.name: (o.data.type, o.data.angle, o.data.clip_start, o.data.clip_end)
            for o in scene.objects if o.type == 'CAMERA'}
    actions = {}
    for o in scene.objects:
        if o.type == 'ARMATURE':
            ad = o.animation_data
            actions[o.name] = (ad.action if ad else None, getattr(ad, 'action_slot', None) if ad else None)
    return objs, lights, actions, cams, scene.frame_current


def restore(scene, snap):
    objs, lights, actions, cams, frame = snap
    for name, (kind, angle, start, end) in cams.items():
        d = scene.objects[name].data
        d.type, d.angle, d.clip_start, d.clip_end = kind, angle, start, end
    for name, (loc, mode, q, e) in objs.items():
        o = scene.objects[name]
        o.location, o.rotation_mode, o.rotation_quaternion, o.rotation_euler = loc, mode, q, e
    for name, (col, energy) in lights.items():
        scene.objects[name].data.color, scene.objects[name].data.energy = col, energy
    for name, (action, slot) in actions.items():
        o = scene.objects[name]
        if o.animation_data:
            o.animation_data.action = action
            if slot is not None and hasattr(o.animation_data, 'action_slot'):
                o.animation_data.action_slot = slot
    scene.frame_set(frame)


def apply_state(scene, st):
    """Applies one state of the probe's states file; returns the problems found."""
    problems = []
    for name, spec in (st.get('objects') or {}).items():
        o = scene.objects.get(name)
        if o is None:
            problems.append(f'no object {name}')
            continue
        if 'loc' in spec:
            o.location = spec['loc']
        if 'rot' in spec:
            x, y, z, w = spec['rot']  # Iron order
            o.rotation_mode = 'QUATERNION'
            o.rotation_quaternion = (w, x, y, z)
    for name, spec in (st.get('lights') or {}).items():
        o = scene.objects.get(name)
        if o is None or o.type != 'LIGHT':
            problems.append(f'no light {name}')
            continue
        if 'color' in spec:
            o.data.color = spec['color'][:3]
        if 'strength_scale' in spec:
            o.data.energy *= spec['strength_scale']
    for name, spec in (st.get('cameras') or {}).items():
        # C20: the probe makes the camera perspective as Set Camera Type does
        o = scene.objects.get(name)
        if o is None or o.type != 'CAMERA' or spec.get('type') != 'perspective':
            problems.append(f'{name}: no camera, or camera type {spec.get("type")} not handled')
            continue
        o.data.type = 'PERSP'
        o.data.angle = spec['fov']
        o.data.clip_start, o.data.clip_end = spec['near'], spec['far']
    frame = None
    for name, spec in (st.get('actions') or {}).items():
        o = scene.objects.get(name)
        arm = armature_of(o) if o is not None else None
        action = bpy.data.actions.get(spec.get('action', ''))
        if arm is None or action is None:
            problems.append(f'{name}: no armature or no action {spec.get("action")}')
            continue
        assign_action(arm, action)
        frame = int(round(action.frame_range[0])) + int(spec.get('frame_index', 0))
    if frame is not None:
        scene.frame_set(frame)
    return problems, frame


def render_states(scene, states_path, out):
    with open(states_path, encoding='utf-8') as f:
        spec = json.load(f)
    stem, ext = os.path.splitext(out)
    base = snapshot(scene)
    done = []
    for st in spec.get('states', []):
        restore(scene, base)
        problems, frame = apply_state(scene, st)
        path = f'{stem}.{st["name"]}{ext}'
        rep = {}
        render(scene, path, rep)
        done.append({'name': st['name'], 'png': path, 'ppm': rep['ppm'], 'frame': frame, 'problems': problems,
                     'render_seconds': rep['render_seconds']})
    restore(scene, base)
    return done


def main():
    args = parse_args()
    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    scene = bpy.context.scene
    report = {
        'blend': bpy.data.filepath,
        'scene': scene.name,
        'blender': {'version_string': bpy.app.version_string,
                    'build_hash': bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes)
                    else str(bpy.app.build_hash),
                    'is_goo_engine': hasattr(bpy.types, 'ShaderNodeShaderInfo')},
    }
    replace_stand_in_nodes(report)
    pin_settings(scene, args.engine, args.samples, report)
    render(scene, out, report)
    report['light_group_bits'] = light_group_bits()
    if args.states:
        report['states'] = render_states(scene, args.states, out)
    with open(out + '.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    print('[fuzion-goo-reference] ' + json.dumps(report))


main()
