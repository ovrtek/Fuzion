#!/usr/bin/env python3
"""Fuzion Engine - draw an exported lit scene with its generated shaders and
the light uniforms the compiled game uploaded.

    python tools/tests/lit_scene_check.py --build <project>/build_<name> \
        --scene LitS2R --context mesh --headless-report <headless>/report.json \
        --state authored --out OUT.ppm

Draws every mesh object of the exported scene (JSON or binary .arm) with its
material's generated vertex and fragment shaders for one render context
(`mesh` in Forward projects, `fz_forward` for lit-node materials in Deferred
ones), through an OpenGL 4.5 core context (Mesa llvmpipe on headless Linux;
on Windows the default OpenGL GPU, recorded in the report).

Light and world uniforms are not recomputed here: they are the values the
compiled game itself uploaded (Iron, Armory and fuzion.Lights running under
tools/tests/headless_krom, which records them for every capture the probe
saves). Those values follow the graphics API the game was built for: a
Windows build is a Direct3D 11 build, whose shadow matrices carry Armory's
Direct3D bias (flipped v); the shadow maps drawn here follow the bias
compiled into the build (tools/tests/shadow_maps.py, compiled_bias).
Transform uniforms (W, N, WVP, eye) come from the exported transforms,
as Iron computes them. So the image tests the exporter's light data, the
runtime's uniform code and the generated GLSL together, against an analytic
reference, without Krom or a GPU.

The float result is written through Blender's Standard view transform (clip,
sRGB encode, 8 bits), which is what the Fuzion SDK's Standard tonemap does in
Krom (patch 0006), so the image compares directly with a Krom capture or a
Goo Engine render.

What it does not cover: krafix's translation to the target's shading
language, Iron's render path and compositor pass, the display. The Krom run
on Windows does.

Needs moderngl and numpy. Exit code 0 on success, 3 when no OpenGL 4.5
context can be created (test skipped).
Provenance: original Fuzion code (docs/PROVENANCE.md).
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'parity'))
sys.path.insert(0, os.path.join(HERE, '..', 'baseline'))
import parity_lib  # noqa: E402
import references  # noqa: E402
import shadow_maps  # noqa: E402
from glsl_exec_check import find_object, ortho, perspective, resolve_includes, row_major  # noqa: E402


def load_data(path_without_ext):
    """An exported scene or mesh file, JSON or ArmPack."""
    if os.path.isfile(path_without_ext + '.json'):
        with open(path_without_ext + '.json', encoding='utf-8') as f:
            return json.load(f)
    if os.path.isfile(path_without_ext + '.arm'):
        import armpack_read
        return armpack_read.read_file(path_without_ext + '.arm')
    raise FileNotFoundError(path_without_ext + '.json / .arm')


def snapshot_for(report, state):
    """The uniforms recorded when the probe saved the capture of `state`
    (capture.ppm.<state>.ppm), or of the first capture for state None."""
    snaps = report.get('uniform_snapshots') or []
    if not snaps:
        raise ValueError('the headless report has no uniform snapshots (was it run with a recording headless_krom?)')
    if state is None:
        return snaps[0]['uniforms']
    for s in snaps:
        if (s.get('file') or '').endswith('.' + state + '.ppm'):
            return s['uniforms']
    raise ValueError(f'no capture of state {state!r} in the headless report '
                     f'(captures: {[os.path.basename(s.get("file") or "") for s in snaps]})')


GL_INT, GL_BOOL = 0x1404, 0x8B56


def set_uniform(prog, name, value):
    if name not in prog:
        return
    u = prog[name]
    if u.gl_type in (GL_INT, GL_BOOL):
        u.value = int(np.asarray(value).reshape(-1)[0])
        return
    arr = np.asarray(value, dtype=np.float64)
    if arr.ndim == 2:
        arr = arr.T  # GL expects column-major
    data = np.ascontiguousarray(arr, dtype=np.float32).reshape(-1)
    want = getattr(u, 'array_length', 1) * getattr(u, 'dimension', 1)
    if data.size < want:
        data = np.concatenate([data, np.zeros(want - data.size, dtype=np.float32)])
    u.write(data[:want].tobytes())


def render(build, scene_name, context, uniforms, width, height, shadows=False, light_vps=None, stock=(),
           bias=None, view=None):
    """`bias`: Armory's shadow bias matrix the uniforms were computed with;
    by default the one compiled into the build's krom.js (OpenGL or
    Direct3D 11, shadow_maps.compiled_bias). `view`: the camera's view
    matrix (row-major) when a probe state moved the camera; by default the
    exported camera's."""
    import moderngl
    shaders = os.path.join(build, 'compiled', 'Shaders')
    assets = os.path.join(build, 'compiled', 'Assets')
    scene = load_data(os.path.join(assets, scene_name))
    cam = find_object(scene['objects'], scene['camera_ref'])
    cam_data = next(c for c in scene['camera_datas'] if c['name'] == cam['data_ref'])
    V = np.linalg.inv(row_major(cam['transform']['values'])) if view is None else np.asarray(view, dtype=np.float64)
    if cam_data.get('ortho'):
        l, r, b, t = cam_data['ortho']
        P = ortho(l, r, b, t, cam_data['near_plane'], cam_data['far_plane'])
    else:
        P = perspective(cam_data['fov'], width / height, cam_data['near_plane'], cam_data['far_plane'])
    cam_world = row_major(cam['transform']['values']) if view is None else np.linalg.inv(V)
    eye = cam_world[:3, 3]
    look = -cam_world[:3, 2] / np.linalg.norm(cam_world[:3, 2])  # Iron's _cameraLook

    try:
        ctx = moderngl.create_standalone_context(require=450, backend='egl') if sys.platform.startswith('linux') \
            else moderngl.create_standalone_context(require=450)
    except Exception as e:  # noqa: BLE001
        raise RuntimeError(f'no OpenGL 4.5 context: {e}')
    info = {k: ctx.info.get(k) for k in ('GL_RENDERER', 'GL_VERSION', 'GL_VENDOR')}
    meshes = {}

    def mesh_buffers(prog, obj):
        """A vertex array of the object's exported mesh for `prog`."""
        if obj['name'] not in meshes:
            mesh_file, _mesh_name = obj['data_ref'].split('/')
            meshes[obj['name']] = load_data(os.path.join(assets, 'meshes', os.path.splitext(mesh_file)[0]))['mesh_datas'][0]
        mesh = meshes[obj['name']]
        content = []
        for va in mesh['vertex_arrays']:
            if va['attrib'] not in prog:
                continue
            comps = {'short4norm': 4, 'short2norm': 2}[va['data']]
            data = np.maximum(np.asarray(va['values'], dtype=np.float64) / 32767.0, -1.0).astype(np.float32)
            content.append((ctx.buffer(data.tobytes()), f'{comps}f', va['attrib']))
        idx = np.asarray(mesh['index_arrays'][0]['values'], dtype=np.uint32)
        return ctx.vertex_array(prog, content, index_buffer=ctx.buffer(idx.tobytes()), index_element_size=4)

    shadow_textures, shadow_record, zero2d, zerocube = {}, None, None, None
    defs = shadow_maps.defines(shaders)
    if shadows and '_ShadowMap' in defs:
        if '_ShadowMapAtlas' in defs:
            raise RuntimeError('the shadow-map atlas is not modelled here (lit_s2r_atlas_* are checked in Krom)')
        if bias is None:
            bias, _convention, _path = shadow_maps.compiled_bias(build)
        casters = shadow_maps.make_casters(ctx, shaders, assets, scene, load_data, mesh_buffers,
                                           mesh_scale=lambda o: meshes[o['name']].get('scale_pos', 1.0))
        shadow_textures, shadow_record = shadow_maps.build(ctx, shaders, assets, scene, uniforms, casters, defs,
                                                           load_data, light_vps=light_vps, bias=bias)
        shadow_record['casters'] = [{'object': c.obj['name'], 'material': c.material, 'cull_mode': c.cull_mode}
                                    for c in casters]
        zero2d, zerocube = shadow_maps.zero_shadow_textures(ctx)

    fbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((width, height), components=4, dtype='f4')],
                          depth_attachment=ctx.depth_renderbuffer((width, height)))
    fbo.use()
    ctx.viewport = (0, 0, width, height)
    ctx.enable(moderngl.DEPTH_TEST)
    ctx.depth_func = '<'
    ctx.clear(1.0, 0.0, 1.0, 1.0)  # magenta: anything left uncovered shows up in the comparison
    drawn, not_drawn = [], []

    for obj in shadow_maps.walk(scene['objects']):
        if obj.get('type') != 'mesh_object' or not obj.get('material_refs'):
            continue
        mat = obj['material_refs'][0]
        if mat in stock:  # a shadow caster only; its pixels are left out of the comparison
            not_drawn.append({'object': obj['name'], 'material': mat})
            continue
        sdata = load_data(os.path.join(shaders, f'{mat}_data'))
        con = next((c for c in sdata['shader_datas'][0]['contexts'] if c['name'] == context), None)
        if con is None:
            raise RuntimeError(f'material {mat} has no {context!r} context '
                               f"({[c['name'] for c in sdata['shader_datas'][0]['contexts']]})")
        vert = resolve_includes(os.path.join(shaders, con['vertex_shader'] + '.glsl'), [shaders])
        frag = resolve_includes(os.path.join(shaders, con['fragment_shader'] + '.glsl'), [shaders])
        consts = {k: shadow_maps.compiled_const(shaders, k) for k in ('maxLights', 'maxLightsCluster')}
        frag, units, free_unit = shadow_maps.assign_bindings(frag, consts)
        vert, _vunits, _ = shadow_maps.assign_bindings(vert, consts, start=free_unit, shared=units)
        prog = ctx.program(vertex_shader=vert, fragment_shader=frag)
        vao = mesh_buffers(prog, obj)
        mesh = meshes[obj['name']]
        # Iron draws with worldUnpack: positions are exported divided by scale_pos
        W = shadow_maps.world_unpack(row_major(obj['transform']['values']), mesh.get('scale_pos', 1.0))
        for name, value in (('WVP', P @ V @ W), ('W', W), ('N', np.linalg.inv(W[:3, :3]).T), ('eye', eye),
                            ('fzEyeLook', look), ('fzProj', P),
                            ('posUnpack', mesh.get('scale_pos', 1.0)), ('texUnpack', mesh.get('scale_tex', 1.0))):
            set_uniform(prog, name, value)
        for name, value in uniforms.items():
            set_uniform(prog, name, value)
        if 'receiveShadow' in prog:
            prog['receiveShadow'].value = True
        bound = None
        if zero2d is not None:
            bound = shadow_maps.bind(shadow_textures, units, zero2d, zerocube)
        fbo.use()
        ctx.viewport = (0, 0, width, height)
        cull_mode = shadow_maps.material_cull_mode(scene, mat, con)
        shadow_maps.cull(ctx, cull_mode)
        vao.render(moderngl.TRIANGLES)
        ctx.disable(moderngl.CULL_FACE)
        entry = {'object': obj['name'], 'material': mat, 'vertex_shader': con['vertex_shader'],
                 'fragment_shader': con['fragment_shader'], 'cull_mode': cull_mode,
                 'light_uniforms': sorted(n for n in uniforms if n in prog)}
        if bound is not None:
            entry['shadow_samplers'] = bound
        drawn.append(entry)
    raw = np.frombuffer(fbo.read(components=4, dtype='f4'), dtype=np.float32).reshape(height, width, 4)
    linear = raw[::-1, :, :3].astype(np.float64)  # GL rows start at the bottom
    unknown = sorted(set(stock) - {e['material'] for e in not_drawn})
    if unknown:
        raise RuntimeError(f'--stock-material names no material of a mesh object: {unknown}')
    out = {'gl': info, 'drawn': drawn, 'not_drawn_stock': not_drawn}
    if shadow_record is not None:
        out['shadows'] = shadow_record
    return linear, out


def moved_camera_view(build, scene_name, state_record):
    """The view matrix the probe recorded for a state (FuzionProbe.cameraReport,
    Kha's column-major order), when that state moved or turned the camera
    away from its exported transform (the C18 camera_forward state, the C20
    camera_pan and camera_yaw states); None otherwise. A turn in place keeps
    the location, so the whole view matrix is compared, not the location."""
    cam = (state_record or {}).get('camera') or {}
    if not cam.get('v') or len(cam['v']) != 16 or not cam.get('world_loc'):
        return None
    scene = load_data(os.path.join(build, 'compiled', 'Assets', scene_name))
    obj = find_object(scene['objects'], scene['camera_ref'])
    exported_view = np.linalg.inv(row_major(obj['transform']['values']))
    recorded = shadow_maps.glsl_mat4(cam['v'])
    if np.abs(np.asarray(recorded, dtype=np.float64) - exported_view).max() < 1e-5:
        return None
    return recorded


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--build', required=True, help='Armory build folder (contains compiled/)')
    ap.add_argument('--scene', required=True)
    ap.add_argument('--context', default='mesh', help='render context: mesh (Forward) or fz_forward (Deferred)')
    ap.add_argument('--headless-report', required=True, help='report.json of tools/tests/headless_krom')
    ap.add_argument('--state', help='probe state whose uniforms to use (default: the first capture)')
    ap.add_argument('--width', type=int, default=512)
    ap.add_argument('--height', type=int, default=512)
    ap.add_argument('--out', required=True, help='output image (.ppm or .png), Standard view transform')
    ap.add_argument('--shadows', action='store_true',
                    help='draw the shadow maps Armory would (tools/tests/shadow_maps.py) and bind them')
    ap.add_argument('--states-json', help="the probe's capture.ppm.states.json: each light's own matrix "
                    'for the shadow maps (default: next to the headless report, if there)')
    ap.add_argument('--stock-material', action='append', default=[], metavar='NAME',
                    help='a stock Armory material in the scene (mixed scenes, D15): its objects cast shadows '
                         'but are not drawn (the comparison leaves their pixels out); repeatable')
    args = ap.parse_args(argv)
    try:
        import moderngl  # noqa: F401
    except ImportError:
        print(json.dumps({'skipped': 'moderngl not installed'}))
        return 3
    with open(args.headless_report, encoding='utf-8') as f:
        uniforms = snapshot_for(json.load(f), args.state)
    states_json = args.states_json or os.path.join(os.path.dirname(args.headless_report), 'capture.ppm.states.json')
    light_vps, view = {}, None
    if os.path.isfile(states_json):
        with open(states_json, encoding='utf-8') as f:
            recs = json.load(f).get('states') or []
        rec = next((r for r in recs if r.get('name') == args.state), recs[0] if recs and args.state is None else None)
        if args.shadows:
            light_vps = shadow_maps.light_vps_from_state(rec)
        view = moved_camera_view(args.build, args.scene, rec)
    try:
        linear, info = render(args.build, args.scene, args.context, uniforms, args.width, args.height,
                              shadows=args.shadows, light_vps=light_vps, stock=tuple(args.stock_material), view=view)
    except RuntimeError as e:
        if str(e).startswith('no OpenGL'):
            print(json.dumps({'skipped': str(e)}))
            return 3
        raise
    img = np.rint(references.srgb_encode(linear) * 255.0).astype(np.uint8)
    parity_lib.write_image(args.out, img)
    info.update({'image': os.path.abspath(args.out), 'state': args.state, 'context': args.context,
                 'shadow_maps': bool(args.shadows),
                 'uniforms': uniforms, 'linear_max': float(linear.max())})
    with open(args.out + '.json', 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2)
    print(json.dumps({k: info[k] for k in ('image', 'gl', 'state', 'context')}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
