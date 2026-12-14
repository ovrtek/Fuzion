#!/usr/bin/env python3
"""Read-only check of a project's cameras for stock defect C20 (the World
background is drawn as a sky dome that can lie outside the camera's clip
range; docs/phase3/C20_PROPOSAL.md). Written for AV TEST, works on any
Armory project .blend. Investigation only.

It never changes the project:
  - the .blend is copied into --out and only the copy is opened (scripts in
    it are not run, use_scripts=False); nothing is ever saved;
  - linked libraries with relative paths are pointed back at the original
    project folder in memory only, so the copy finds them;
  - --out must not be inside the project folder;
  - the original's size, modification time and SHA-256 are recorded before
    and after, and the run fails if any of them changed;
  - Python writes no bytecode, so nothing is added to the SDK copy whose
    exporter functions and sky dome it reads.

For every camera of every scene it reports type, clip start and end,
orthographic scale or focal length, sensor fit, resolution, orientation
(pitch below the horizon, from the evaluated world matrix), parent,
constraints, animation and Armory traits; the project's Armory render path
(renderer, background, the play camera setting), the scene's World, and
which materials use Goo-specific nodes, Shader to RGB or a Toon BSDF.

C20 coverage: the near and far planes Krom uses come from stock Armory's
own exporter functions (ArmoryExporter.extract_ortho / extract_projection,
imported read-only from --sdk, called on Blender's calc_matrix_camera as the
exporter calls it). The sky dome (iron/data/ConstData.hx in --sdk) is ray
cast per pixel as in tools/investigations/c20_world_background.py:
  - at the authored pose, with an estimate of how much of the empty
    background is also not covered by scene geometry (Blender's ray cast
    over the scene's visible objects, as authored);
  - over a sweep of the camera's pitch from straight up to straight down,
    because traits can turn the camera at run time.

  blender --background --factory-startup --python tools/investigations/c20_camera_check.py -- \
      --blend <project.blend> --sdk <ArmorySDK copy, only read> --out <folder outside the project>

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import re
import shutil
import sys

sys.dont_write_bytecode = True  # read the SDK copy without adding __pycache__ to it

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import c20_world_background as c20  # noqa: E402

GRID = 160            # rays across the longer side of the view
SWEEP_STEP = 5        # degrees of pitch between sweep samples
# Goo Engine 4.4.3's own shader nodes, by node.type (enum_name_legacy in
# source/blender/nodes/shader/nodes/*.cc)
GOO_NODE_TYPES = frozenset({
    'SHADERINFO', 'LIGHT_INFO', 'SCREENSPACEINFO', 'SET_DEPTH', 'CURVATURE', 'TEX_HEXAGON',
    'TWIRL', 'WATER_RIPPLES', 'SDF_PRIMITIVE', 'SDF_OP', 'SDF_VECTOR_OP', 'SDF_NOISE',
    'OKLAB_COLOR_RAMP'})
# Stock Armory enums as stored when the add-on is not loaded (props_renderpath.py,
# props.py, props_traits.py PROP_TYPES_ENUM values)
RENDERERS = ('Forward', 'Deferred')
BACKGROUNDS = ('World', 'Clear', 'Off')
PLAY_CAMERAS = ('Scene', 'Viewport')
TRAIT_TYPES = {0: 'Haxe Script', 1: 'WebAssembly', 2: 'UI Canvas', 3: 'Bundled Script', 4: 'Logic Nodes'}


def file_state(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    st = os.stat(path)
    return {'size': st.st_size, 'mtime_ns': st.st_mtime_ns, 'sha256': h.hexdigest()}


def load_litnodes():
    """engine/fuzion_armory/litnodes.py by file path (it imports nothing at
    module level), and the node types the Fuzion extension translates, read
    from engine/fuzion_armory/nodes/__init__.py without importing Armory:
    the MATERIAL_NODES tuple only, as litnodes.goo_node_types reads it (the
    conditional nodes after it, such as the Toon BSDF, never make a project
    a Goo-node project)."""
    path = os.path.join(REPO, 'engine', 'fuzion_armory', 'litnodes.py')
    spec = importlib.util.spec_from_file_location('fz_litnodes_check', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    with open(os.path.join(REPO, 'engine', 'fuzion_armory', 'nodes', '__init__.py'), encoding='utf-8') as fh:
        text = fh.read()
    block = re.search(r'^MATERIAL_NODES = \((.*?)^\)', text, re.M | re.S)
    if block is None:
        raise SystemExit('engine/fuzion_armory/nodes/__init__.py: MATERIAL_NODES tuple not found')
    translated = frozenset(re.findall(r"NodeSpec\('([A-Z_]+)'", block.group(1)))
    return mod, translated | mod.LIT_NODE_TYPES


def prop(holder, name, default=None, enum=None):
    """An Armory property: through RNA when the add-on is loaded, else the
    stored ID property (an enum is stored as its value; unset means default)."""
    try:
        value = getattr(holder, name)
        return value
    except AttributeError:
        pass
    try:
        value = holder.get(name)
    except (AttributeError, TypeError):
        value = None
    if value is None:
        return default
    if enum is not None and isinstance(value, int):
        if isinstance(enum, dict):
            return enum.get(value, f'unknown ({value})')
        return enum[value] if 0 <= value < len(enum) else f'unknown ({value})'
    return value


def armory_settings(bpy):
    wrd = bpy.data.worlds.get('Arm')
    if wrd is None:
        return {'present': False, 'note': "no 'Arm' world: the project was never opened with Armory "
                                          "(stock defaults would be Deferred and World)",
                'render_paths': [], 'active_index': 0, 'play_renderpath': '', 'play_camera': 'Scene',
                'play_scene': None}
    rplist = prop(wrd, 'arm_rplist', default=[]) or []
    paths = [{'name': prop(rp, 'name', ''),
              'renderer': prop(rp, 'rp_renderer', 'Deferred', RENDERERS),
              'background': prop(rp, 'rp_background', 'World', BACKGROUNDS)} for rp in rplist]
    play_scene = prop(wrd, 'arm_play_scene', None)
    return {'present': True, 'render_paths': paths,
            'active_index': int(prop(wrd, 'arm_rplist_index', 0) or 0),
            'play_renderpath': prop(wrd, 'arm_play_renderpath', '') or '',
            'play_camera': prop(wrd, 'arm_play_camera', 'Scene', PLAY_CAMERAS),
            'play_scene': getattr(play_scene, 'name', None)}


def render_path_used(arm, for_play):
    """As arm.utils.get_rp: Play uses arm_play_renderpath when set, an export
    the list's active entry."""
    paths = arm['render_paths']
    if not paths:
        return {'name': '(none stored)', 'renderer': 'Deferred', 'background': 'World'}
    if for_play and arm['play_renderpath']:
        for rp in paths:
            if rp['name'] == arm['play_renderpath']:
                return rp
    i = arm['active_index']
    return paths[i] if 0 <= i < len(paths) else paths[0]


def material_report(bpy, litnodes, translated):
    out = {'goo_specific': {}, 'fuzion_translated': [], 'shader_to_rgb': [], 'toon_bsdf': []}
    for m in bpy.data.materials:
        if not m.users:
            continue
        found = [t for t in sorted(GOO_NODE_TYPES) if litnodes._material_has(m, frozenset({t}))]
        if found:
            out['goo_specific'][m.name] = found
        if litnodes._material_has(m, translated):
            out['fuzion_translated'].append(m.name)
        if litnodes._material_has(m, frozenset({'SHADERTORGB'})):
            out['shader_to_rgb'].append(m.name)
        if litnodes._material_has(m, frozenset({'BSDF_TOON'})):
            out['toon_bsdf'].append(m.name)
    out['project_has_goo_nodes_fuzion'] = bool(out['fuzion_translated'])
    return out


def world_report(scene):
    w = scene.world
    if w is None:
        return {'name': None}
    entry = {'name': w.name, 'use_nodes': bool(w.use_nodes), 'background': None,
             'film_transparent': bool(scene.render.film_transparent)}
    if w.use_nodes and w.node_tree is not None:
        outs = [n for n in w.node_tree.nodes if n.type == 'OUTPUT_WORLD']
        out = next((n for n in outs if n.is_active_output), outs[0] if outs else None)
        link = out.inputs['Surface'].links[0] if out and out.inputs['Surface'].links else None
        if link is not None and link.from_node.type == 'BACKGROUND':
            bg = link.from_node
            col, strength = bg.inputs['Color'], bg.inputs['Strength']
            entry['background'] = {
                'colour_source': col.links[0].from_node.type if col.links else 'colour',
                'colour': [round(x, 4) for x in col.default_value[:3]] if not col.links else None,
                'strength': round(strength.default_value, 4) if not strength.links else 'linked'}
        elif link is not None:
            entry['background'] = {'surface_from': link.from_node.type}
    else:
        entry['background'] = {'colour_source': 'world colour', 'colour': [round(x, 4) for x in w.color[:3]]}
    return entry


def traits(obj):
    rows = []
    for t in (prop(obj, 'arm_traitlist', []) or []):
        tree = prop(t, 'node_tree_prop', None)
        rows.append({'type': prop(t, 'type_prop', 'Haxe Script', TRAIT_TYPES),
                     'class': prop(t, 'class_name_prop', '') or '',
                     'node_tree': getattr(tree, 'name', None),
                     'enabled': bool(prop(t, 'enabled_prop', True))})
    return rows


def animation(obj):
    out = {}
    for label, idb in (('object', obj), ('camera_data', obj.data)):
        ad = getattr(idb, 'animation_data', None)
        if ad is None:
            continue
        act = ad.action
        paths = sorted({fc.data_path for fc in act.fcurves}) if act is not None and hasattr(act, 'fcurves') else []
        drivers = sorted({d.data_path for d in ad.drivers})
        if act is not None or drivers:
            out[label] = {'action': act.name if act else None, 'animated': paths, 'drivers': drivers}
    return out


def view_rays(kind, hx, hy, rot, grid=GRID):
    """Per-pixel ray origins (relative to the camera) and unit directions for
    a view of half-extent hx, hy (world units for orthographic, tangents of
    the half angles for perspective), and the forward axis."""
    nx, ny = (grid, max(1, round(grid * hy / hx))) if hx >= hy else (max(1, round(grid * hx / hy)), grid)
    right, up, fwd = rot[:, 0], rot[:, 1], -rot[:, 2]
    u = (np.arange(nx) + 0.5) / nx * 2.0 - 1.0
    v = 1.0 - (np.arange(ny) + 0.5) / ny * 2.0
    U, V = np.meshgrid(u * hx, v * hy)
    lateral = U[..., None] * right + V[..., None] * up
    if kind == 'ORTHO':
        origin = lateral.reshape(-1, 3)
        direction = np.broadcast_to(fwd, origin.shape).copy()
    else:
        d = lateral + fwd
        direction = (d / np.linalg.norm(d, axis=-1, keepdims=True)).reshape(-1, 3)
        origin = np.zeros_like(direction)
    return origin, direction, fwd, (ny, nx)


def dome_filled(mesh, kind, hx, hy, near, far, rot, grid=GRID):
    origin, direction, fwd, shape = view_rays(kind, hx, hy, rot, grid)
    depth = c20.dome_exit_depth(mesh, far, origin, direction, fwd, kind)
    filled = ~np.isnan(depth) & (depth >= near) & (depth <= far)
    return filled, origin, direction, fwd, shape


def pitch_rotation(pitch_deg):
    """A camera with no roll looking pitch_deg below the horizon (90 = straight
    down, -90 = straight up), facing +Y; the dome is symmetric about Z."""
    return c20.euler_xyz((90.0 - pitch_deg, 0.0, 0.0))


def geometry_gaps(scene, dg, cam_loc, filled, origin, direction, fwd, kind, near, far):
    """Of the rays with no dome, those that also hit no visible scene object
    between the near and far planes: background pixels that show C20."""
    from mathutils import Vector
    gaps = 0
    todo = np.flatnonzero(~filled.reshape(-1))
    for i in todo:
        d = direction[i]
        cos = float(d @ fwd)
        if kind == 'ORTHO':
            start = cam_loc + origin[i] + d * near
            length = far - near
        else:
            if cos <= 1e-6:
                gaps += 1
                continue
            start = cam_loc + d * (near / cos)
            length = (far - near) / cos
        hit = scene.ray_cast(dg, Vector(start.tolist()), Vector(d.tolist()), distance=float(length))
        if not hit[0]:
            gaps += 1
    return gaps


def camera_check(bpy, exporter, mesh, scene, dg, cam, background, world_present):
    data = cam.data
    render = scene.render
    ev = cam.evaluated_get(dg)
    mw = np.array(ev.matrix_world)
    rot = mw[:3, :3] / np.linalg.norm(mw[:3, :3], axis=0)
    loc = mw[:3, 3]
    fwd = -rot[:, 2]
    pitch = math.degrees(math.asin(max(-1.0, min(1.0, -fwd[2]))))
    proj = ev.calc_matrix_camera(dg, x=render.resolution_x, y=render.resolution_y,
                                 scale_x=render.pixel_aspect_x, scale_y=render.pixel_aspect_y)
    exported = {}
    aspect = (render.resolution_x * render.pixel_aspect_x) / (render.resolution_y * render.pixel_aspect_y)
    if data.type == 'ORTHO':
        exporter.ArmoryExporter.extract_ortho(exported, proj)
        left, right, bottom, top = exported['ortho']
        hx, hy = (right - left) / 2.0, (top - bottom) / 2.0
    elif data.type == 'PERSP':
        exporter.ArmoryExporter.extract_projection(exported, proj)
        # Iron: Mat4.persp(fov, window aspect); fov is vertical (exporter: 2 atan(1 / P[1][1]))
        hy = math.tan(exported['fov'] / 2.0)
        hx = hy * aspect
    else:
        exported = {}
    entry = {
        'camera': cam.name, 'is_scene_camera': scene.camera == cam, 'type': data.type,
        'clip_start': round(data.clip_start, 6), 'clip_end': round(data.clip_end, 6),
        'ortho_scale': round(data.ortho_scale, 6) if data.type == 'ORTHO' else None,
        'lens_mm': round(data.lens, 4) if data.type == 'PERSP' else None,
        'sensor': {'fit': data.sensor_fit, 'width': data.sensor_width, 'height': data.sensor_height},
        'shift': [round(data.shift_x, 6), round(data.shift_y, 6)],
        'resolution': [render.resolution_x, render.resolution_y],
        'pixel_aspect': [render.pixel_aspect_x, render.pixel_aspect_y],
        'location': [round(float(x), 4) for x in loc],
        'forward': [round(float(x), 4) for x in fwd],
        'pitch_below_horizon_deg': round(pitch, 2),
        'parent': cam.parent.name if cam.parent else None,
        'constraints': [f'{c.type}:{c.name}' for c in cam.constraints],
        'animation': animation(cam),
        'traits': traits(cam),
        'arm_frustum_culling': prop(data, 'arm_frustum_culling', True),
    }
    if data.type not in ('ORTHO', 'PERSP'):
        entry['verdict'] = f'not checked: {data.type} cameras are not drawn by Armory as a normal view'
        return entry
    near, far = exported['near_plane'], exported['far_plane']
    entry['krom_planes_stock'] = [round(near, 6), round(far, 6)]
    entry['dome_radius'] = round(c20.SCALE * far, 4)
    entry['dome_lowest_point_below_camera'] = round(c20.SCALE * far + c20.DROP, 4)
    filled, origin, direction, fw, shape = dome_filled(mesh, data.type, hx, hy, near, far, rot)
    entry['authored'] = {'grid': list(shape), 'dome_filled_pct': round(100.0 * float(filled.mean()), 2)}
    if not filled.all():
        gaps = geometry_gaps(scene, dg, loc, filled, origin, direction, fw, data.type, near, far)
        entry['authored']['empty_background_pct'] = round(100.0 * gaps / filled.size, 2)
    sweep = {}
    for p in range(-90, 91, SWEEP_STEP):
        f, *_ = dome_filled(mesh, data.type, hx, hy, near, far, pitch_rotation(float(p)))
        sweep[str(p)] = round(100.0 * float(f.mean()), 2)
    entry['pitch_sweep_dome_filled_pct'] = sweep
    full = [int(p) for p, v in sweep.items() if v >= 100.0]
    entry['pitches_fully_filled'] = [min(full), max(full)] if full else None
    if data.type == 'ORTHO':
        f16, *_ = dome_filled(mesh, data.type, hx, hy, data.clip_start, data.clip_end, rot)
        entry['authored']['dome_filled_pct_with_d16_planes'] = round(100.0 * float(f16.mean()), 2)
    entry['verdict'] = verdict(entry, background, world_present)
    return entry


def verdict(entry, background, world_present):
    if background == 'Clear':
        return 'NOT SUSCEPTIBLE: the render path background is Clear, so every frame starts from the clear colour'
    if background == 'Off':
        return ('NOT C20: the render path background is Off (No Clear); nothing is ever drawn behind the '
                'geometry, by design')
    if not world_present:
        return ('NOT C20, SAME SYMPTOM: background World but the scene has no World, so stock Armory draws '
                'nothing behind the geometry (forward keeps earlier frames, deferred shows black)')
    a = entry['authored']
    sweep = entry['pitch_sweep_dome_filled_pct']
    if a['dome_filled_pct'] < 100.0:
        empty = a.get('empty_background_pct', 0.0)
        return (f"SUSCEPTIBLE AT THE AUTHORED POSE: the sky dome misses {100.0 - a['dome_filled_pct']:.2f} % of "
                f"the view; {empty:.2f} % of the view also has no geometry in front (estimate, objects as authored)")
    worse = [int(p) for p, v in sweep.items() if v < 100.0]
    if worse:
        down = [p for p in worse if p > 0]
        up = [p for p in worse if p < 0]
        parts = []
        if down:
            parts.append(f'looking {min(down)} degrees or more below the horizon')
        if up:
            parts.append(f'looking {-max(up)} degrees or more above it')
        return ('NOT AT THE AUTHORED POSE, SUSCEPTIBLE IF THE CAMERA TURNS: the dome misses part of the view when '
                + ' or '.join(parts) + ' (with this clip range)')
    return 'NOT SUSCEPTIBLE: the sky dome fills the whole view at every pitch with this clip range'


def open_copy(bpy, blend, out):
    src_dir = os.path.dirname(os.path.abspath(blend))
    out_abs = os.path.abspath(out)
    if os.path.commonpath([src_dir, out_abs]) == src_dir:
        raise SystemExit(f'--out {out_abs} is inside the project folder {src_dir}; choose a folder outside it')
    copy_dir = os.path.join(out_abs, 'blend-copy')
    os.makedirs(copy_dir, exist_ok=True)
    copy = os.path.join(copy_dir, os.path.basename(blend))
    shutil.copyfile(blend, copy)
    bpy.ops.wm.open_mainfile(filepath=copy, load_ui=False, use_scripts=False)
    libs = []
    for lib in bpy.data.libraries:
        path = lib.filepath
        row = {'library': lib.name, 'path': path}
        if path.startswith('//'):
            absolute = os.path.normpath(os.path.join(src_dir, path[2:].replace('\\', os.sep).replace('/', os.sep)))
            row['resolved'] = absolute
            row['found'] = os.path.exists(absolute)
            if row['found']:
                lib.filepath = absolute  # in memory only; nothing is saved
                lib.reload()
        else:
            row['found'] = os.path.exists(bpy.path.abspath(path))
        libs.append(row)
    return copy, libs


def report_md(res):
    lines = ['# C20 camera check', '',
             f"Project file: `{res['blend']}` (opened as a copy; the original is "
             f"{'unchanged' if res['original_unchanged'] else 'CHANGED, see below'})",
             f"Blender: {res['blender']}; SDK read: `{res['sdk']}`", '']
    arm = res['armory']
    lines.append('## Armory render path')
    lines.append('')
    if not arm['present']:
        lines.append(arm['note'])
    for label in ('export', 'play'):
        rp = res['render_path_used'][label]
        lines.append(f"- {label}: `{rp['name']}`, renderer {rp['renderer']}, background {rp['background']}")
    lines.append(f"- Play camera: {arm['play_camera']} (Viewport means Play in viewport uses the 3D view's "
                 f"camera, which this check does not cover)")
    lines.append('')
    mats = res['materials']
    lines.append('## Materials')
    lines.append('')
    lines.append(f"- Goo-specific nodes: {len(mats['goo_specific'])} material(s)"
                 + (': ' + ', '.join(f'{k} ({", ".join(v)})' for k, v in mats['goo_specific'].items())
                    if mats['goo_specific'] else ''))
    lines.append(f"- Nodes the Fuzion extension translates: {', '.join(mats['fuzion_translated']) or 'none'}"
                 f" (a Goo-node project for D16, D17 and D20: {mats['project_has_goo_nodes_fuzion']})")
    lines.append(f"- Toon BSDF: {', '.join(mats['toon_bsdf']) or 'none'}")
    if mats['toon_bsdf']:
        lines.append('  (D18, SDK patch 0015: Fuzion shades a Toon BSDF as a Diffuse BSDF only in a project '
                     'with Goo-node materials; this project: '
                     + ('yes, so its Toon BSDF materials look different from stock Armory'
                        if mats['project_has_goo_nodes_fuzion'] else 'no, so they export as stock') + ')')
    lines.append('')
    for sc in res['scenes']:
        lines.append(f"## Scene `{sc['scene']}`" + (' (Play scene)' if sc['is_play_scene'] else ''))
        lines.append('')
        lines.append(f"World: `{sc['world'].get('name')}`; {json.dumps(sc['world'].get('background'))}; "
                     f"film transparent: {sc['world'].get('film_transparent')}")
        lines.append('')
        if not sc['cameras']:
            lines.append('No cameras.')
        for c in sc['cameras']:
            lines.append(f"### `{c['camera']}`" + (' (scene camera)' if c['is_scene_camera'] else ''))
            lines.append('')
            size = f"ortho scale {c['ortho_scale']}" if c['type'] == 'ORTHO' else f"lens {c['lens_mm']} mm"
            lines.append(f"- {c['type']}, clip {c['clip_start']} to {c['clip_end']}, {size}, "
                         f"resolution {c['resolution'][0]}x{c['resolution'][1]}, shift {c['shift']}")
            lines.append(f"- forward {c['forward']}, {c['pitch_below_horizon_deg']} degrees below the horizon; "
                         f"parent {c['parent']}; constraints {c['constraints'] or 'none'}; "
                         f"animation {c['animation'] or 'none'}")
            lines.append(f"- traits: {c['traits'] or 'none'}")
            if 'krom_planes_stock' in c:
                lines.append(f"- Krom planes (stock export): {c['krom_planes_stock']}; dome radius "
                             f"{c['dome_radius']}, lowest point {c['dome_lowest_point_below_camera']} below the camera")
                lines.append(f"- dome fills {c['authored']['dome_filled_pct']} % of the view at the authored pose"
                             + (f"; {c['authored']['empty_background_pct']} % shows neither dome nor geometry"
                                if 'empty_background_pct' in c['authored'] else ''))
                lines.append(f"- pitches (degrees below the horizon) where the dome fills the view: "
                             f"{c['pitches_fully_filled']}")
            lines.append(f"- **{c['verdict']}**")
            lines.append('')
    if res['libraries']:
        lines.append('## Linked libraries')
        lines.append('')
        for lib in res['libraries']:
            lines.append(f"- `{lib['path']}`: found {lib['found']}")
        lines.append('')
    lines.append('## Original file')
    lines.append('')
    lines.append(f"Before: {res['original_before']}  ")
    lines.append(f"After: {res['original_after']}")
    return '\n'.join(lines) + '\n'


def main(argv=None):
    if argv is None:
        argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--blend', required=True, help="the project's .blend (never opened or changed; a copy is)")
    ap.add_argument('--sdk', required=True, help='an ArmorySDK copy: its exporter and sky dome are only read')
    ap.add_argument('--out', required=True, help='a folder outside the project folder')
    args = ap.parse_args(argv)
    import bpy
    sys.path.insert(0, os.path.join(args.sdk, 'armory', 'blender'))
    import arm.exporter as exporter

    blend = os.path.abspath(args.blend)
    before = file_state(blend)
    os.makedirs(args.out, exist_ok=True)
    copy, libs = open_copy(bpy, blend, args.out)
    litnodes, translated = load_litnodes()
    mesh = c20.references.sky_dome_mesh(args.sdk)
    arm = armory_settings(bpy)
    used = {'export': render_path_used(arm, False), 'play': render_path_used(arm, True)}
    play_scene = arm['play_scene'] or bpy.context.scene.name
    res = {'blend': blend, 'copy': copy, 'sdk': os.path.abspath(args.sdk), 'blender': bpy.app.version_string,
           'armory': arm, 'render_path_used': used, 'libraries': libs,
           'materials': material_report(bpy, litnodes, translated), 'scenes': []}
    for scene in bpy.data.scenes:
        dg = scene.view_layers[0].depsgraph
        dg.update()
        background = used['play']['background'] if scene.name == play_scene else used['export']['background']
        sc = {'scene': scene.name, 'is_play_scene': scene.name == play_scene,
              'arm_export': bool(prop(scene, 'arm_export', True)), 'frame': scene.frame_current,
              'world': world_report(scene), 'cameras': []}
        for cam in sorted((o for o in scene.objects if o.type == 'CAMERA'), key=lambda o: o.name):
            sc['cameras'].append(camera_check(bpy, exporter, mesh, scene, dg, cam, background,
                                              scene.world is not None))
        res['scenes'].append(sc)
    after = file_state(blend)
    res['original_before'], res['original_after'] = before, after
    res['original_unchanged'] = before == after
    with open(os.path.join(args.out, 'c20_camera_check.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    with open(os.path.join(args.out, 'C20_CAMERA_CHECK.md'), 'w', encoding='utf-8') as fh:
        fh.write(report_md(res))
    print(report_md(res))
    if not res['original_unchanged']:
        raise SystemExit('the original .blend changed during the check: ' + json.dumps([before, after]))
    return res


if __name__ == '__main__':
    main()
