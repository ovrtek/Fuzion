"""Diagnoses lit_s2r_rig_forward, Krom vs Goo (Phase 3 M1 retest): ray-traces
the posed rig scene of a phase's .blend and shades it with the Goo light
model (tools/parity/references.py) twice:

  goo     flat face normals of the deformed mesh (what Blender/Goo shade with)
  armory  per-vertex normals rotated by each vertex's blended bone rotation and
          interpolated across the triangle (what GPU skinning gives)

Writes both images, compares each with the Krom captures and reports which
pixels (ground, body front faces, body back faces) differ. On the M1 Windows
captures the goo model reproduced the Krom-vs-Goo numbers (5.41% of pixels
over threshold) and the armory model left only the back faces, which Krom
culled (docs/phase3/M1_RETEST_ANALYSIS.md).

Run with Blender's Python (bpy), e.g.:
    python rig_normal_model.py <phase>/project/fuzion_baseline.blend \
        <phase>/project/build_fuzion_baseline/debug/krom/fuzion_states.json \
        <phase>/report.json <phase>/capture.ppm <out dir>

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector, Quaternion

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import parity_lib  # noqa: E402
import references  # noqa: E402
blend, states_path, report_path, cap_prefix, out = sys.argv[1:6]
import types
_src = open(os.path.join(HERE, 'goo_reference_render.py'), encoding='utf-8').read()  # its helpers, not its main()
_src = _src[:_src.index('\ndef main(')] if '\ndef main(' in _src else _src
grr = types.ModuleType('grr')
exec(compile(_src, 'goo_reference_render.py', 'exec'), grr.__dict__)
os.makedirs(out, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=blend)
scene = bpy.data.scenes['LitS2R']
bpy.context.window.scene = scene if bpy.context.window else None
report = json.load(open(report_path))
s2r = report['s2r']
states = {s['name']: s for s in json.load(open(states_path))['states']}

W, H = s2r['camera']['resolution']
cam = scene.camera


def rays():
    frame = [cam.matrix_world @ v for v in cam.data.view_frame(scene=scene)]
    tr, br, bl, tl = frame
    origin = cam.matrix_world.translation
    dirs = np.zeros((H, W, 3))
    for y in range(H):
        fy = (y + 0.5) / H
        left = tl.lerp(bl, fy)
        right = tr.lerp(br, fy)
        for x in range(W):
            p = left.lerp(right, (x + 0.5) / W)
            d = (p - origin).normalized()
            dirs[y, x] = d
    return origin, dirs


def skinned_vertex_quats(body, rig):
    """Per vertex: blended rotation quaternion of its bones (DQ real part)."""
    quats = []
    pose = rig.pose
    groups = {g.index: g.name for g in body.vertex_groups}
    for v in body.data.vertices:
        acc = np.zeros(4)
        total = 0.0
        q0 = None
        for g in v.groups:
            pb = pose.bones.get(groups[g.group])
            if pb is None or g.weight == 0.0:
                continue
            m = rig.matrix_world @ pb.matrix @ pb.bone.matrix_local.inverted() @ rig.matrix_world.inverted()
            q = m.to_quaternion()
            qa = np.array([q.w, q.x, q.y, q.z])
            if q0 is None:
                q0 = qa
            if np.dot(qa, q0) < 0:
                qa = -qa
            acc += g.weight * qa
            total += g.weight
        acc /= np.linalg.norm(acc)
        quats.append(Quaternion(acc))
    return quats


def render_state(name, origin, dirs):
    snap = grr.snapshot(scene)
    problems, frame = grr.apply_state(scene, states[name])
    assert not problems, problems
    dg = bpy.context.evaluated_depsgraph_get()
    body = scene.objects['AV_Frame']
    rig = scene.objects['AV_Rig']
    body_eval = body.evaluated_get(dg)
    me_eval = body_eval.to_mesh()
    mw = body_eval.matrix_world
    rest = body.data
    quats = skinned_vertex_quats(body, rig)
    # rest-pose loop normals (flat), world space
    rest.calc_loop_triangles()
    me_eval.calc_loop_triangles()
    nm = body.matrix_world.to_3x3()
    rest_loop_n = [(nm @ l.normal).normalized() for l in rest.loops] if hasattr(rest.loops[0], 'normal') else None
    rest_corner = [Vector(n.vector) for n in rest.corner_normals]
    pos = np.zeros((H, W, 3))
    n_goo = np.zeros((H, W, 3))
    n_arm = np.zeros((H, W, 3))
    kind = np.zeros((H, W), dtype=np.int8)  # 0 none, 1 plane, 2 body front, 3 body back
    tris_by_poly = {}
    for t in me_eval.loop_triangles:
        tris_by_poly.setdefault(t.polygon_index, []).append(t)
    for y in range(H):
        for x in range(W):
            d = Vector(dirs[y, x])
            hit, loc, nrm, idx, obj, _ = scene.ray_cast(dg, origin, d)
            if not hit:
                continue
            pos[y, x] = loc
            if obj.name != 'AV_Frame':
                kind[y, x] = 1
                n_goo[y, x] = n_arm[y, x] = nrm
                continue
            back = d.dot(nrm) > 0
            kind[y, x] = 3 if back else 2
            n_goo[y, x] = -nrm if back else nrm
            # barycentric in the deformed triangle containing loc
            best = None
            lp = mw.inverted() @ loc
            for t in tris_by_poly[idx]:
                a, b, c = (me_eval.vertices[me_eval.loops[li].vertex_index].co for li in t.loops)
                v0, v1, v2 = b - a, c - a, lp - a
                d00, d01, d11 = v0.dot(v0), v0.dot(v1), v1.dot(v1)
                d20, d21 = v2.dot(v0), v2.dot(v1)
                den = d00 * d11 - d01 * d01
                vb = (d11 * d20 - d01 * d21) / den
                wb = (d00 * d21 - d01 * d20) / den
                ub = 1 - vb - wb
                err = min(ub, vb, wb)
                if best is None or err > best[0]:
                    best = (err, t, (ub, vb, wb))
            _, t, bc = best
            n = Vector((0, 0, 0))
            for li, wgt in zip(t.loops, bc):
                vi = me_eval.loops[li].vertex_index
                n += wgt * (quats[vi] @ (nm @ rest_corner[li]).normalized())
            n.normalize()
            n_arm[y, x] = -n if back else n
    body_eval.to_mesh_clear()
    lights = s2r['states'][name]
    imgs = {}
    for label, nrm in (('goo', n_goo), ('armory', n_arm)):
        light = references.goo_diffuse_light(lights, pos, nrm, s2r.get('light_threshold', 0.01))
        alb = np.where((kind >= 2)[..., None], np.array(s2r['albedo']['S2R_Sphere_Mat']),
                       np.array(s2r['albedo']['S2R_Plane_Mat']))
        rad = alb * (light + np.array(s2r['world']))
        rad = np.where((kind == 0)[..., None], np.array(s2r['world']), rad)
        img = np.rint(references.srgb_encode(rad) * 255.0).astype(np.uint8)
        imgs[label] = img
        parity_lib.write_png(os.path.join(out, f'{name}.{label}.png'), img)
    grr.restore(scene, snap)
    return imgs, kind


origin, dirs = rays()
for name in ('pose_held', 'pose_held_point_moved', 'pose_held_sun_turned'):
    imgs, kind = render_state(name, origin, dirs)
    krom = parity_lib.read_image(f'{cap_prefix}.{name}.ppm')
    for label, img in imgs.items():
        m, de = parity_lib.compare(img, krom)
        parity_lib.write_png(os.path.join(out, f"{name}.krom_vs_{label}.diff.png"), parity_lib.heatmap(de))
        print(name, f'krom vs {label}-model:', {k: m[k] for k in ('delta_e_ok_mean', 'pixels_over_threshold_pct', 'identical_pixels_pct')})
        over = de > m['threshold']
        print(name, f'  pixels over threshold by region ({label}):',
              {region: int((over & (kind == k)).sum()) for k, region in
               ((0, 'background'), (1, 'ground'), (2, 'body front faces'), (3, 'body back faces'))})
    m, _ = parity_lib.compare(imgs["goo"], imgs["armory"])
    print(name, 'goo-model vs armory-model:', {k: m[k] for k in ('delta_e_ok_mean', 'pixels_over_threshold_pct')})
    print(name, 'pixels: body front', int((kind == 2).sum()), 'body back', int((kind == 3).sum()), 'plane', int((kind == 1).sum()))
    np.save(os.path.join(out, f'{name}.kind.npy'), kind)
