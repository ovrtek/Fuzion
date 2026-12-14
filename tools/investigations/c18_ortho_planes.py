#!/usr/bin/env python3
"""Demonstrates stock defect C18 (docs/phase3/C18_PROPOSAL.md): how stock
Armory exports an orthographic camera's clip planes, and what that does at
run time. Investigation only: it changes nothing in any SDK or project.

It runs the stock exporter's own functions (ArmoryExporter.extract_ortho and
extract_projection, imported read-only from a stock SDK copy) on real Blender
cameras, with the same projection matrix the exporter asks Blender for
(Object.calc_matrix_camera). The run-time effects are computed with Iron's
and Armory's formulas, transcribed from the 26.02 sources (file and line
given next to each):

  1. exported values: expected (Blender's own matrix, clip start and end,
     lens shift) against actual (stock extract_ortho);
  2. clipping: which view distances each projection draws, and an image of a
     small test scene drawn with Blender's projection and with Iron's
     projection built from the stock values (Mat4.ortho, CameraObject.hx:64);
  3. depth precision (24-bit depth buffer);
  4. other run-time users of the planes: _cameraPlaneProj (Uniforms.hx:603),
     RayCaster.getDirection (picking), the deferred position reconstruction
     (gbuffer.glsl getPos) and Armory's sun-shadow cascades for orthographic
     cameras (LightObject.setCascade), which use the light's planes;
  5. with --blends, the orthographic test scenes of the Fuzion suite: where
     their geometry lies against the stock and the correct planes.

Run with Blender as a Python module, or Blender/Goo in the background:
  python tools/investigations/c18_ortho_planes.py --sdk <stock SDK copy> --out <dir>
  blender --background --factory-startup --python tools/investigations/c18_ortho_planes.py -- --sdk <dir> --out <dir>

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'parity'))

DEPTH_BITS = 24  # Armory's main depth target (DEPTH24)

# Cameras: (name, clip_start, clip_end, ortho_scale, (res_x, res_y), (shift_x, shift_y))
CASES = (
    ('blender_default', 0.1, 1000.0, 2.0, (512, 512), (0.0, 0.0)),
    ('m2_shadowed_scenes', 0.1, 7.0, 2.0, (512, 512), (0.0, 0.0)),
    ('top_down_game', 2.0, 20.0, 12.0, (1920, 1080), (0.0, 0.0)),
    ('isometric_shifted', 1.0, 50.0, 10.0, (1920, 1080), (0.2, -0.1)),
    ('clip_away_from_camera', 3.0, 5.5, 2.0, (512, 512), (0.0, 0.0)),
)


def iron_ortho(l, r, b, t, n, f):
    """Iron's Mat4.ortho (Mat4.hx:489), row-major."""
    return np.array([[2 / (r - l), 0, 0, -(r + l) / (r - l)],
                     [0, 2 / (t - b), 0, -(t + b) / (t - b)],
                     [0, 0, -2 / (f - n), -(f + n) / (f - n)],
                     [0, 0, 0, 1]], dtype=np.float64)


def ndc_z(P, dist):
    """NDC depth of a point `dist` in front of the camera (view z = -dist)."""
    v = P @ np.array([0.0, 0.0, -dist, 1.0])
    return v[2] / v[3]


def drawn_range(P):
    """View distances whose NDC depth is inside [-1, 1] (orthographic: linear)."""
    a, b = ndc_z(P, 0.0), ndc_z(P, 1.0) - ndc_z(P, 0.0)
    lo, hi = (-1.0 - a) / b, (1.0 - a) / b
    return min(lo, hi), max(lo, hi)


def expected_from_matrix(m):
    """Left, right, bottom, top, near, far from a row-major orthographic matrix."""
    l = -(1.0 + m[0][3]) / m[0][0]
    r = (1.0 - m[0][3]) / m[0][0]
    b = -(1.0 + m[1][3]) / m[1][1]
    t = (1.0 - m[1][3]) / m[1][1]
    n = (1.0 + m[2][3]) / m[2][2]
    f = -(1.0 - m[2][3]) / m[2][2]
    return [l, r, b, t], n, f


def make_camera(bpy, name, clip, ortho_scale, res, shift, persp=False):
    scene = bpy.context.scene
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.resolution_percentage = 100
    cam = bpy.data.cameras.new(name)
    cam.type = 'PERSP' if persp else 'ORTHO'
    cam.ortho_scale = ortho_scale
    cam.clip_start, cam.clip_end = clip
    cam.shift_x, cam.shift_y = shift
    ob = bpy.data.objects.new(name, cam)
    scene.collection.objects.link(ob)
    return ob


def calc_proj(bpy, ob):
    """The matrix stock export_camera asks Blender for (exporter.py:2143)."""
    render = bpy.context.scene.render
    dg = bpy.context.evaluated_depsgraph_get()
    return ob.calc_matrix_camera(dg, x=render.resolution_x, y=render.resolution_y,
                                 scale_x=render.pixel_aspect_x, scale_y=render.pixel_aspect_y)


def exported(bpy, exporter, case):
    name, n, f, scale, res, shift = case
    ob = make_camera(bpy, name, (n, f), scale, res, shift)
    proj = calc_proj(bpy, ob)
    actual = {}
    exporter.ArmoryExporter.extract_ortho(actual, proj)
    m = [[proj[i][j] for j in range(4)] for i in range(4)]
    box, en, ef = expected_from_matrix(m)
    P_blender = np.array(m, dtype=np.float64)
    P_stock = iron_ortho(*actual['ortho'], actual['near_plane'], actual['far_plane'])
    P_fixed = iron_ortho(*box, en, ef)
    return {
        'camera': {'clip_start': n, 'clip_end': f, 'ortho_scale': scale, 'resolution': list(res),
                   'shift': list(shift)},
        'blender_matrix_row3': m[3],
        'expected': {'ortho': box, 'near_plane': en, 'far_plane': ef},
        'actual_stock': {'ortho': actual['ortho'], 'near_plane': actual['near_plane'],
                         'far_plane': actual['far_plane']},
        'drawn_distances': {'blender': drawn_range(P_blender), 'stock_iron': drawn_range(P_stock),
                            'corrected_iron': drawn_range(P_fixed)},
        'corrected_matches_blender': bool(np.allclose(P_fixed, P_blender, rtol=1e-5, atol=1e-6)),
        'depth_step_mm': {'blender': 1000.0 * (ef - en) / 2 ** DEPTH_BITS,
                          'stock': 1000.0 * (actual['far_plane'] - actual['near_plane']) / 2 ** DEPTH_BITS},
    }


def perspective_check(bpy, exporter):
    """The perspective path is not part of C18: record what it exports."""
    ob = make_camera(bpy, 'persp', (0.1, 100.0), 2.0, (1920, 1080), (0.0, 0.0), persp=True)
    proj = calc_proj(bpy, ob)
    out = {}
    exporter.ArmoryExporter.extract_projection(out, proj)
    return {'clip': [0.1, 100.0], 'exported': out}


# Test scene for the image: a top-down camera, clip 2-20, ortho scale 12,
# 1920x1080 shown at 480x270. Axis-aligned rectangles at constant depth:
# (name, distance in front of the camera, x0, x1, y0, y1 in view units, colour)
DEMO = (
    ('ground with a hole', 10.0, None, None, None, None, (128, 128, 128)),
    ('pit floor (19, between stock far 18 and far 20)', 19.0, -1.5, 1.5, -1.5, 1.5, (200, 40, 40)),
    ('roof beam (1 behind the camera)', -1.0, -6.0, 6.0, 2.0, 2.8, (40, 80, 220)),
    ('lamp top (1 in front, nearer than clip start 2)', 1.0, 3.0, 4.0, -2.0, -1.0, (240, 200, 40)),
)
HOLE = (-1.5, 1.5, -1.5, 1.5)


def render_demo(P, box, size=(480, 270)):
    """Draws DEMO with projection P as a GPU would: clip to NDC depth [-1, 1],
    depth test (smaller NDC depth wins), black background."""
    w, h = size
    l, r, b, t = box
    xs = l + (np.arange(w) + 0.5) / w * (r - l)
    ys = t - (np.arange(h) + 0.5) / h * (t - b)
    X, Y = np.meshgrid(xs, ys)
    img = np.zeros((h, w, 3), np.uint8)
    zbuf = np.full((h, w), np.inf)
    for name, dist, x0, x1, y0, y1, col in DEMO:
        z = ndc_z(P, dist)
        if not -1.0 <= z <= 1.0:
            continue  # clipped
        if x0 is None:
            cover = ~((X > HOLE[0]) & (X < HOLE[1]) & (Y > HOLE[2]) & (Y < HOLE[3]))
        else:
            cover = (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)
        win = cover & (z < zbuf)
        img[win] = col
        zbuf[win] = z
    return img


def runtime_effects(P_stock, P_fixed, stock, fixed):
    """Armory/Iron consumers of the planes, with stock and corrected values."""
    def camera_plane_proj(n, f):  # Uniforms.hx:603
        return [f / (f - n), (-f * n) / (f - n)]

    def ray_points(P):  # RayCaster.getDirection: unproject NDC z -1 and +1 at the centre
        inv = np.linalg.inv(P)
        pts = []
        for z in (-1.0, 1.0):
            v = inv @ np.array([0.0, 0.0, z, 1.0])
            pts.append(-(v[2] / v[3]))  # distance in front of the camera
        return pts

    def getpos_error(P, n, f, dist, x=3.0):
        """gbuffer.glsl getPos for a point at view (x, 0, -dist), eye at the origin
        looking down -z; viewRay from pass_viewray.vert (far-plane point - eye)."""
        cp = camera_plane_proj(n, f)
        depth = ndc_z(P, dist)
        inv = np.linalg.inv(P)
        clip = P @ np.array([x, 0.0, -dist, 1.0])
        ndc_x = clip[0] / clip[3]
        far_pt = inv @ np.array([ndc_x, 0.0, 1.0, 1.0])
        view_ray = far_pt[:3] / far_pt[3]
        view_ray = view_ray / np.linalg.norm(view_ray)
        linear = cp[1] / ((depth * 0.5 + 0.5) - cp[0])
        p = view_ray * (linear / np.dot([0.0, 0.0, -1.0], view_ray))
        return float(np.linalg.norm(p - np.array([x, 0.0, -dist])))

    out = {}
    for label, P, (n, f) in (('stock', P_stock, stock), ('corrected', P_fixed, fixed)):
        out[label] = {'near_far': [n, f], 'cameraPlaneProj': camera_plane_proj(n, f),
                      'pick_ray_from_to_distance': ray_points(P),
                      'deferred_getPos_error_at_10': getpos_error(P, n, f, 10.0)}
    # perspective sanity check of the same getPos transcription: exact
    n, f, fov = 2.0, 20.0, 0.8
    tf = 1.0 / math.tan(fov / 2)
    Pp = np.array([[tf, 0, 0, 0], [0, tf, 0, 0], [0, 0, -(f + n) / (f - n), -2 * f * n / (f - n)], [0, 0, -1, 0]])
    out['perspective_getPos_error_at_10'] = getpos_error(Pp, n, f, 10.0)
    return out


def cascade_corners(camera, light_near, light_far):
    """Armory's sun-shadow cascade volume for an orthographic camera, in the
    camera's view space: LightObject.setCascade builds camSlicedP from the
    camera's ortho box and the LIGHT's near and far planes (LightObject.hx:187
    with cascades, :204 without) and fits the shadow map to the corners of
    inverse(camSlicedP * V). `camera` holds the exported raw values; its
    near_plane and far_plane are deliberately passed to show they are unused."""
    box = camera['ortho']
    P = iron_ortho(*box, light_near, light_far)
    inv = np.linalg.inv(P)
    pts = []
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1):
                v = inv @ np.array([x, y, z, 1.0])
                pts.append(tuple(round(c, 6) for c in v[:3] / v[3]))
    return sorted(pts)


def shadow_cascades(cases, light_clip=(3.0, 5.5)):
    """Stock against corrected camera values in Armory's sun cascades: the
    camera's planes do not change the cascade volume; its ortho box (the lens
    shift that stock drops) does."""
    out = {'light_clip': list(light_clip)}
    for name in ('m2_shadowed_scenes', 'isometric_shifted'):
        c = cases[name]
        stock = cascade_corners(c['actual_stock'], *light_clip)
        planes_only = cascade_corners({'ortho': c['actual_stock']['ortho'], 'near_plane': c['expected']['near_plane'],
                                       'far_plane': c['expected']['far_plane']}, *light_clip)
        corrected = cascade_corners(c['expected'], *light_clip)
        out[name] = {'same_volume_when_only_the_planes_are_corrected': stock == planes_only,
                     'same_volume_when_the_box_is_corrected_too': stock == corrected}
    return out


def scan_blends(bpy, root):
    """For every saved test scene under root (<phase>/project/fuzion_baseline.blend,
    as the suite leaves them), the depth range of each mesh object in front of
    every orthographic scene camera, and whether any of it lies where stock
    Armory and Blender/Goo differ: drawn only by stock ([-(end - start), start))
    or only by Blender/Goo ((end - start, end])."""
    import glob
    rows = []
    for blend in sorted(glob.glob(os.path.join(root, '*', 'project', 'fuzion_baseline.blend'))):
        phase = blend.split(os.sep)[-3]
        bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False)
        dg = bpy.context.evaluated_depsgraph_get()
        for scene in bpy.data.scenes:
            for cam in [o for o in scene.objects if o.type == 'CAMERA']:
                if cam.data.type != 'ORTHO':
                    continue
                n, f = cam.data.clip_start, cam.data.clip_end
                d = f - n
                inv = cam.matrix_world.inverted()
                lo, hi, hits = math.inf, -math.inf, []
                for ob in scene.objects:
                    if ob.type != 'MESH':
                        continue
                    ev = ob.evaluated_get(dg)
                    me = ev.to_mesh()
                    depths = [-(inv @ (ev.matrix_world @ v.co)).z for v in me.vertices]
                    ev.to_mesh_clear()
                    if not depths:
                        continue
                    a, b = min(depths), max(depths)
                    lo, hi = min(lo, a), max(hi, b)
                    if a < n or b > d:
                        hits.append({'object': ob.name, 'depths': [round(a, 4), round(b, 4)]})
                rows.append({'phase': phase, 'scene': scene.name, 'camera': cam.name,
                             'is_scene_camera': scene.camera == cam, 'clip': [round(n, 4), round(f, 4)],
                             'stock_planes': [round(-d, 4), round(d, 4)],
                             'geometry_depths': [round(lo, 4), round(hi, 4)],
                             'objects_where_stock_and_goo_differ': hits})
    return rows


def main(argv=None):
    if argv is None:
        argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sdk', required=True, help='a stock ArmorySDK copy (only read)')
    ap.add_argument('--out', required=True)
    ap.add_argument('--blends', help='a suite work folder (<phase>/project/fuzion_baseline.blend): '
                                     'report the depth range of every orthographic test scene')
    args = ap.parse_args(argv)
    import bpy
    sys.path.insert(0, os.path.join(args.sdk, 'armory', 'blender'))
    import arm.exporter as exporter
    import parity_lib
    os.makedirs(args.out, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)

    result = {'cases': {}, 'blender': bpy.app.version_string}
    for case in CASES:
        result['cases'][case[0]] = exported(bpy, exporter, case)
    result['perspective'] = perspective_check(bpy, exporter)

    demo = result['cases']['top_down_game']
    P_bl = iron_ortho(*demo['expected']['ortho'], demo['expected']['near_plane'], demo['expected']['far_plane'])
    a = demo['actual_stock']
    P_st = iron_ortho(*a['ortho'], a['near_plane'], a['far_plane'])
    box = demo['expected']['ortho']
    img_bl, img_st = render_demo(P_bl, box), render_demo(P_st, box)
    diff = np.where(np.any(img_bl != img_st, axis=-1)[..., None], np.array([255, 0, 255], np.uint8), (img_bl // 4))
    sep = np.full((img_bl.shape[0], 6, 3), 255, np.uint8)
    parity_lib.write_png(os.path.join(args.out, 'c18_clipping_demo.png'),
                         np.concatenate([img_bl, sep, img_st, sep, diff], axis=1))
    result['demo'] = {'image': 'c18_clipping_demo.png',
                      'panels': ['Blender/Goo projection (clip 2-20)', 'stock Armory export in Iron',
                                 'pixels that differ (magenta)'],
                      'objects': [d[0] for d in DEMO],
                      'pixels_differing_pct': round(100.0 * float(np.mean(np.any(img_bl != img_st, axis=-1))), 2)}
    result['runtime'] = runtime_effects(P_st, P_bl, (a['near_plane'], a['far_plane']),
                                        (demo['expected']['near_plane'], demo['expected']['far_plane']))
    result['shadow_cascades'] = shadow_cascades(result['cases'])
    if args.blends:
        result['suite_scenes'] = scan_blends(bpy, args.blends)
    with open(os.path.join(args.out, 'c18_ortho_planes.json'), 'w', encoding='utf-8') as fp:
        json.dump(result, fp, indent=1)
    for name, c in result['cases'].items():
        print(f"{name}: clip {c['camera']['clip_start']}-{c['camera']['clip_end']} -> stock near "
              f"{c['actual_stock']['near_plane']:.4f} far {c['actual_stock']['far_plane']:.4f}; expected "
              f"{c['expected']['near_plane']:.4f}..{c['expected']['far_plane']:.4f}; stock box "
              f"{[round(v, 4) for v in c['actual_stock']['ortho']]} expected {[round(v, 4) for v in c['expected']['ortho']]}; "
              f"corrected == Blender: {c['corrected_matches_blender']}")
    print('runtime:', json.dumps(result['runtime']))
    print('shadow cascades:', json.dumps(result['shadow_cascades']))
    print('demo:', json.dumps(result['demo']))
    for row in result.get('suite_scenes', []):
        print(f"{row['phase']}: {row['scene']}/{row['camera']} clip {row['clip']} stock {row['stock_planes']} "
              f"geometry {row['geometry_depths']} differing: {row['objects_where_stock_and_goo_differ']}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
