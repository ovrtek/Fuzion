#!/usr/bin/env python3
"""Measures stock defect C20 for the C20 design proposal
(docs/phase3/C20_PROPOSAL.md). Investigation only: it changes nothing in any
SDK or project, and it runs no SDK binary.

Part 1, coverage (NumPy only). Stock Armory draws the World background as
Iron's sky dome (iron/data/ConstData.hx, read from the given SDK copy),
centred 3.5 below the camera and scaled to 0.95 x the camera's far plane
(Uniforms.hx, _skydomeMatrix), inner faces only ('clockwise' cull), depth
test 'less'. For each camera below it casts one ray per pixel and records
whether the dome's inner surface lies inside the camera's clip range there:
where it does not, nothing is drawn, so forward keeps an earlier frame
(RenderPathForward.hx clears only depth) and deferred shows black.
  - orthographic cameras with the planes stock Armory exports
    (-(end - start) .. +(end - start), C18) and with the D16 planes
    (start .. end);
  - perspective cameras (their planes are exported correctly);
  - a sweep of clip end and view direction, to show where C20 starts.
  A self-check compares the ray caster with the rasteriser the suite uses
  (tools/parity/references.py) on the C18 test camera.

Part 2, world shaders (--worlds, needs Blender as a Python module or Goo in
the background). Builds one test world per kind (solid colour, Background
strength, Environment Texture, Sky Texture, Window coordinates, transparent
film) and runs the stock exporter's make_world.create_world_shaders on each,
recording the world fragment shader it writes, its world defines and the
colour Armory clears to. write_probes.write_probes (cmft) is replaced by a
stub returning one mip level, so no SDK binary runs.

  python tools/investigations/c20_world_background.py --sdk <stock SDK copy> --out <dir>
  python tools/investigations/c20_world_background.py --sdk <dir> --out <dir> --worlds   (bpy)

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import json
import math
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'parity'))

import references  # noqa: E402  (tools/parity)

DROP = references.SKY_DOME_DROP    # 3.5, Uniforms.hx _skydomeMatrix
SCALE = references.SKY_DOME_SCALE  # 0.95 x the camera's far plane
SENSOR = 36.0                      # Blender's default sensor width (mm), fit Auto

# name, type, clip (start, end), ortho_scale or lens, (width, height), Blender
# rotation_euler in degrees (a camera looks down its local -Z)
CAMERAS = (
    ('c18_test_scenes', 'ORTHO', (2.0, 6.0), 10.0, (512, 512), (0, 0, 0)),
    ('m2_shadow_scenes', 'ORTHO', (0.1, 7.0), 2.0, (512, 512), (0, 0, 0)),
    ('blender_default_ortho', 'ORTHO', (0.1, 1000.0), 6.0, (1920, 1080), (0, 0, 0)),
    ('top_down_game', 'ORTHO', (2.0, 20.0), 12.0, (1920, 1080), (0, 0, 0)),
    ('isometric_game', 'ORTHO', (1.0, 50.0), 10.0, (1920, 1080), (54.736, 0, 45)),
    ('side_scroller', 'ORTHO', (0.1, 100.0), 20.0, (1920, 1080), (90, 0, 0)),
    ('wide_strategy_map', 'ORTHO', (0.1, 300.0), 400.0, (1920, 1080), (0, 0, 0)),
    ('gameplay_test_scenes', 'PERSP', (0.1, 1000.0), 50.0, (1920, 1080), (63.03, 0, 0)),
    ('c18_perspective_camera', 'PERSP', (0.5, 40.0), 50.0, (1920, 1080), (63.03, 0, 0)),
    ('third_person_short_far', 'PERSP', (0.1, 50.0), 35.0, (1920, 1080), (60, 0, 0)),
    ('top_down_perspective', 'PERSP', (0.1, 30.0), 50.0, (1920, 1080), (0, 0, 0)),
)
SWEEP_ENDS = (10.0, 20.0, 50.0, 69.0, 71.0, 100.0, 1000.0)
SWEEP_PITCH = (('down', 0.0), ('45_degrees', 45.0), ('horizontal', 90.0))
GRID = 160  # rays across the longer side of the view
EDGE = 1e-9  # barycentric tolerance: a ray along a shared edge must not fall between two triangles


def euler_xyz(deg):
    """Blender's rotation_euler (XYZ order) as a 3x3 matrix: Rz @ Ry @ Rx."""
    x, y, z = (math.radians(a) for a in deg)
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return rz @ ry @ rx


def rays(kind, size, res, rot, grid=GRID):
    """Per-pixel ray origins (relative to the camera) and unit directions,
    and the camera's forward axis. Sensor fit Auto: the longer side spans
    ortho_scale (orthographic) or the 36 mm sensor (perspective)."""
    w, h = res
    nx, ny = (grid, max(1, round(grid * h / w))) if w >= h else (max(1, round(grid * w / h)), grid)
    m = euler_xyz(rot)
    right, up, fwd = m[:, 0], m[:, 1], -m[:, 2]
    long_half = size / 2.0 if kind == 'ORTHO' else (SENSOR / 2.0) / size
    hx, hy = (long_half, long_half * h / w) if w >= h else (long_half * w / h, long_half)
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


def dome_exit_depth(mesh, far_exported, origin, direction, fwd, kind):
    """View depth of the dome's inner face each ray leaves the sphere
    through (Moller-Trumbore against every triangle), nan where none.
    Orthographic rays are lines (stock planes reach behind the camera)."""
    pos, tri = mesh
    centre = np.array([0.0, 0.0, -DROP])
    v = centre + SCALE * far_exported * pos
    best = np.full(len(origin), np.nan)
    for i0, i1, i2 in tri:
        p0, p1, p2 = v[i0], v[i1], v[i2]
        e1, e2 = p1 - p0, p2 - p0
        n = np.cross(e1, e2)
        if np.dot(n, (p0 + p1 + p2) / 3.0 - centre) < 0:
            n = -n  # outward
        facing_out = direction @ n > 0  # the ray leaves the sphere here: an inner face, kept by the cull
        if not facing_out.any():
            continue
        pvec = np.cross(direction, e2)
        det = pvec @ e1
        ok = facing_out & (np.abs(det) > 1e-12)
        inv = np.where(ok, 1.0 / np.where(ok, det, 1.0), 0.0)
        tvec = origin - p0
        a = np.einsum('ij,ij->i', tvec, pvec) * inv
        qvec = np.cross(tvec, e1)
        b = np.einsum('ij,ij->i', direction, qvec) * inv
        t = (qvec @ e2) * inv
        hit = ok & (a >= -EDGE) & (b >= -EDGE) & (a + b <= 1 + EDGE)  # shared edges count on both sides, as on a GPU
        if kind != 'ORTHO':
            hit &= t > 0
        depth = t * (direction @ fwd) + (origin @ fwd)
        best = np.where(hit & np.isnan(best), depth, best)
    return best


def coverage(mesh, kind, clip, size, res, rot, planes, grid=GRID):
    n, f = clip
    if kind == 'ORTHO' and planes == 'stock':
        near, far = -(f - n), f - n  # C18: what stock extract_ortho exports
    else:
        near, far = n, f
    origin, direction, fwd, shape = rays(kind, size, res, rot, grid)
    depth = dome_exit_depth(mesh, far, origin, direction, fwd, kind)
    filled = ~np.isnan(depth) & (depth >= near) & (depth <= far)
    return {'near_plane': near, 'far_plane': far, 'dome_radius': SCALE * far,
            'filled_pct': round(100.0 * float(filled.mean()), 2),
            'reason_unfilled': {
                'beyond_far_pct': round(100.0 * float((~np.isnan(depth) & (depth > far)).mean()), 2),
                'nearer_than_near_pct': round(100.0 * float((~np.isnan(depth) & (depth < near)).mean()), 2),
                'outside_sphere_pct': round(100.0 * float(np.isnan(depth).mean()), 2)},
            'grid': list(shape)}, filled.reshape(shape)


def self_check(mesh):
    """The ray caster against references.sky_dome_depth (the rasteriser the
    suite's C20 check uses) for the C18 test camera with the D16 planes."""
    cam = {'box': (-5.0, 5.0, -5.0, 5.0), 'location': (0.0, 0.0, 5.0), 'near': 2.0, 'far': 6.0}
    ref = references.sky_dome_depth(mesh, cam, 128, 128)
    ref_in = (ref >= 2.0) & (ref <= 6.0)
    _cov, mine = coverage(mesh, 'ORTHO', (2.0, 6.0), 10.0, (128, 128), (0, 0, 0), 'd16', grid=128)
    return {'pixels': int(mine.size), 'disagree': int((mine != ref_in).sum()),
            'filled_ray_caster': int(mine.sum()), 'filled_rasteriser': int(ref_in.sum())}


def part1(sdk, out):
    mesh = references.sky_dome_mesh(sdk)
    res = {'dome': {'vertices': int(len(mesh[0])), 'triangles': int(len(mesh[1])),
                    'drop': DROP, 'scale_of_far_plane': SCALE},
           'self_check': self_check(mesh), 'cameras': {}, 'sweep': {}}
    for name, kind, clip, size, reso, rot in CAMERAS:
        entry = {'type': kind, 'clip': list(clip), 'size': size, 'resolution': list(reso),
                 'rotation_deg': list(rot)}
        for planes in (('stock', 'd16') if kind == 'ORTHO' else ('exported',)):
            entry[planes], _ = coverage(mesh, kind, clip, size, reso, rot, planes)
        res['cameras'][name] = entry
    for kind, size, planes in (('ORTHO', 10.0, 'd16'), ('ORTHO', 10.0, 'stock'), ('PERSP', 50.0, 'exported')):
        key = f'{kind.lower()}_{planes}'
        res['sweep'][key] = {}
        for pname, pitch in SWEEP_PITCH:
            res['sweep'][key][pname] = {
                str(int(end)): coverage(mesh, kind, (0.1, end), size, (1920, 1080), (pitch, 0, 0), planes)[0]['filled_pct']
                for end in SWEEP_ENDS}
    res['image'] = coverage_image(mesh, out)
    with open(os.path.join(out, 'c20_coverage.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    return res


IMAGE_CAMERAS = ('c18_test_scenes', 'top_down_game', 'isometric_game', 'top_down_perspective')


def coverage_image(mesh, out):
    """One panel per camera: where the stock dome fills the background
    (blue-grey) and where nothing is drawn (magenta); orthographic cameras
    with stock's planes."""
    import parity_lib
    cams = {c[0]: c for c in CAMERAS}
    panels = []
    for name in IMAGE_CAMERAS:
        _n, kind, clip, size, reso, rot = cams[name]
        _cov, filled = coverage(mesh, kind, clip, size, reso, rot, 'stock' if kind == 'ORTHO' else 'exported')
        img = np.where(filled[..., None], np.array([92, 110, 140], np.uint8), np.array([255, 0, 255], np.uint8))
        img = np.repeat(np.repeat(img, 2, axis=0), 2, axis=1)
        pad = np.full((2 * GRID, 2 * GRID, 3), 255, np.uint8)
        y0 = (pad.shape[0] - img.shape[0]) // 2
        pad[y0:y0 + img.shape[0], :img.shape[1]] = img
        panels.append(pad)
        panels.append(np.full((2 * GRID, 8, 3), 255, np.uint8))
    parity_lib.write_png(os.path.join(out, 'c20_coverage.png'), np.concatenate(panels[:-1], axis=1))
    return {'file': 'c20_coverage.png', 'panels': list(IMAGE_CAMERAS),
            'legend': 'blue-grey: the stock sky dome fills the pixel; magenta: nothing is drawn '
                      '(forward keeps an earlier frame, deferred shows black)'}


# --------------------------------------------------------------------------
# Part 2: world shaders written by the stock exporter
# --------------------------------------------------------------------------
WORLD_CASES = ('solid_no_nodes', 'background_strength_2', 'environment_texture', 'sky_hosek_wilkie',
               'sky_nishita', 'window_coordinates', 'film_transparent')


def register_armory(sdk, out):
    import addon_utils
    import bpy
    addons_dir = os.path.join(out, 'scripts', 'addons')
    os.makedirs(addons_dir, exist_ok=True)
    shutil.copy(os.path.join(sdk, 'armory.py'), os.path.join(addons_dir, 'armory.py'))
    sys.path.insert(0, addons_dir)
    os.environ['ARMSDK'] = sdk
    addon_utils.enable('armory', default_set=True, persistent=True, handle_error=None)
    # Before sdk_path is set: its update starts Armory, which chmods the SDK's
    # binaries on Linux and macOS. This script must not touch the SDK.
    sys.modules['armory'].apply_unix_permissions = lambda s: None
    bpy.context.preferences.addons['armory'].preferences.sdk_path = sdk
    sys.modules['armory'].restart_armory(bpy.context)
    import arm.props
    import arm.utils
    if 'Arm' not in bpy.data.worlds:
        arm.props.create_wrd()
    arm.utils.check_default_props()  # the default render path


def build_world(bpy, case, image_path):
    scene = bpy.context.scene
    scene.render.film_transparent = case == 'film_transparent'
    w = bpy.data.worlds.new('W_' + case)
    w.color = (0.2, 0.3, 0.4)
    if case == 'solid_no_nodes':
        w.use_nodes = False
        return w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes.get('Background')
    bg.inputs['Color'].default_value = (0.2, 0.3, 0.4, 1.0)
    bg.inputs['Strength'].default_value = 2.0 if case == 'background_strength_2' else 1.0
    if case == 'environment_texture':
        env = nt.nodes.new('ShaderNodeTexEnvironment')
        env.image = bpy.data.images.load(image_path)
        nt.links.new(env.outputs['Color'], bg.inputs['Color'])
        bg.inputs['Strength'].default_value = 1.5
    elif case.startswith('sky_'):
        sky = nt.nodes.new('ShaderNodeTexSky')
        sky.sky_type = 'HOSEK_WILKIE' if case == 'sky_hosek_wilkie' else 'NISHITA'
        nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    elif case == 'window_coordinates':
        tc = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(tc.outputs['Window'], bg.inputs['Color'])
    return w


def part2(sdk, out):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    proj = os.path.join(out, 'worlds_project')
    os.makedirs(proj, exist_ok=True)
    register_armory(sdk, out)
    image = bpy.data.images.new('c20_env', 8, 4)
    image.pixels = [0.5] * (8 * 4 * 4)
    image_path = os.path.join(proj, 'c20_env.png')
    image.filepath_raw = image_path
    image.file_format = 'PNG'
    image.save()
    bpy.data.images.remove(image)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(proj, 'c20_worlds.blend'))
    import arm.make_world as make_world
    import arm.utils
    import arm.write_probes as write_probes
    write_probes.write_probes = lambda *a, **k: 1  # no cmft: only the shader text is wanted
    os.chdir(arm.utils.get_fp())
    result = {'blender': bpy.app.version_string, 'worlds': {}}
    for case in WORLD_CASES:
        w = build_world(bpy, case, image_path)
        bpy.context.scene.world = w
        make_world.create_world_shaders(w)
        name = arm.utils.safestr(w.name)
        sdir = os.path.join(arm.utils.get_fp_build(), 'compiled', 'Shaders')
        with open(os.path.join(sdir, f'World_{name}.frag.glsl'), encoding='utf-8') as fh:
            frag = fh.read()
        body = frag[frag.index('void main()'):]
        result['worlds'][case] = {
            'world_defs': w.world_defs,
            'arm_envtex_color': [round(float(c), 6) for c in w.arm_envtex_color],
            'arm_envtex_strength': round(float(w.arm_envtex_strength), 6),
            'uniforms': sorted(l.split()[-1].rstrip(';') for l in frag.splitlines() if l.startswith('uniform ')),
            'main': body,
            'uses_direction': any(tok in body for tok in ('pos', 'n)', 'n.', '(n', ' n;')),
        }
    with open(os.path.join(out, 'c20_worlds.json'), 'w', encoding='utf-8') as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
    return result


def main(argv=None):
    if argv is None:
        argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sdk', required=True, help='a stock ArmorySDK copy (only read)')
    ap.add_argument('--out', required=True)
    ap.add_argument('--worlds', action='store_true', help='part 2 (needs bpy)')
    args = ap.parse_args(argv)
    sdk, out = os.path.abspath(args.sdk), os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)
    if args.worlds:
        r = part2(sdk, out)
        for case, d in r['worlds'].items():
            print(f"{case:24s} defs={d['world_defs']!r:28s} strength={d['arm_envtex_strength']}")
        return 0
    r = part1(sdk, out)
    print('self-check:', r['self_check'])
    for name, e in r['cameras'].items():
        cells = ', '.join(f"{k} {e[k]['filled_pct']}% (far {e[k]['far_plane']:g})"
                          for k in ('stock', 'd16', 'exported') if k in e)
        print(f'{name:26s} {e["type"]:5s} {cells}')
    for key, rows in r['sweep'].items():
        for pitch, row in rows.items():
            print(f'sweep {key:16s} {pitch:11s}', row)
    return 0


if __name__ == '__main__':
    sys.exit(main())
