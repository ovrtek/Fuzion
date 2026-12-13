#!/usr/bin/env python3
"""Fuzion Engine - draw an exported lit scene with its generated shaders and
the light uniforms the compiled game uploaded.

    python tools/tests/lit_scene_check.py --build <project>/build_<name> \
        --scene LitS2R --context mesh --headless-report <headless>/report.json \
        --state authored --out OUT.ppm

Draws every mesh object of the exported scene (JSON or binary .arm) with its
material's generated vertex and fragment shaders for one render context
(`mesh` in Forward projects, `fz_forward` for lit-node materials in Deferred
ones), through an OpenGL 4.5 core context (Mesa llvmpipe on headless Linux).

Light and world uniforms are not recomputed here: they are the values the
compiled game itself uploaded (Iron, Armory and fuzion.Lights running under
tools/tests/headless_krom, which records them for every capture the probe
saves). Transform uniforms (W, N, WVP, eye) come from the exported transforms,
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


def render(build, scene_name, context, uniforms, width, height):
    import moderngl
    shaders = os.path.join(build, 'compiled', 'Shaders')
    assets = os.path.join(build, 'compiled', 'Assets')
    scene = load_data(os.path.join(assets, scene_name))
    cam = find_object(scene['objects'], scene['camera_ref'])
    cam_data = next(c for c in scene['camera_datas'] if c['name'] == cam['data_ref'])
    V = np.linalg.inv(row_major(cam['transform']['values']))
    if cam_data.get('ortho'):
        l, r, b, t = cam_data['ortho']
        P = ortho(l, r, b, t, cam_data['near_plane'], cam_data['far_plane'])
    else:
        P = perspective(cam_data['fov'], width / height, cam_data['near_plane'], cam_data['far_plane'])
    cam_world = row_major(cam['transform']['values'])
    eye = cam_world[:3, 3]
    look = -cam_world[:3, 2] / np.linalg.norm(cam_world[:3, 2])  # Iron's _cameraLook

    try:
        ctx = moderngl.create_standalone_context(require=450, backend='egl') if sys.platform.startswith('linux') \
            else moderngl.create_standalone_context(require=450)
    except Exception as e:  # noqa: BLE001
        raise RuntimeError(f'no OpenGL 4.5 context: {e}')
    info = {k: ctx.info.get(k) for k in ('GL_RENDERER', 'GL_VERSION', 'GL_VENDOR')}
    fbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((width, height), components=4, dtype='f4')],
                          depth_attachment=ctx.depth_renderbuffer((width, height)))
    fbo.use()
    ctx.viewport = (0, 0, width, height)
    ctx.enable(moderngl.DEPTH_TEST)
    ctx.clear(1.0, 0.0, 1.0, 1.0)  # magenta: anything left uncovered shows up in the comparison
    drawn = []

    def walk(objs):
        for o in objs or []:
            yield o
            yield from walk(o.get('children'))

    for obj in walk(scene['objects']):
        if obj.get('type') != 'mesh_object' or not obj.get('material_refs'):
            continue
        mat = obj['material_refs'][0]
        sdata = load_data(os.path.join(shaders, f'{mat}_data'))
        con = next((c for c in sdata['shader_datas'][0]['contexts'] if c['name'] == context), None)
        if con is None:
            raise RuntimeError(f'material {mat} has no {context!r} context '
                               f"({[c['name'] for c in sdata['shader_datas'][0]['contexts']]})")
        vert = resolve_includes(os.path.join(shaders, con['vertex_shader'] + '.glsl'), [shaders])
        frag = resolve_includes(os.path.join(shaders, con['fragment_shader'] + '.glsl'), [shaders])
        prog = ctx.program(vertex_shader=vert, fragment_shader=frag)
        mesh_file, mesh_name = obj['data_ref'].split('/')
        mesh = load_data(os.path.join(assets, 'meshes', os.path.splitext(mesh_file)[0]))['mesh_datas'][0]
        W = row_major(obj['transform']['values'])
        for name, value in (('WVP', P @ V @ W), ('W', W), ('N', np.linalg.inv(W[:3, :3]).T), ('eye', eye),
                            ('fzEyeLook', look), ('fzProj', P),
                            ('posUnpack', mesh.get('scale_pos', 1.0)), ('texUnpack', mesh.get('scale_tex', 1.0))):
            set_uniform(prog, name, value)
        for name, value in uniforms.items():
            set_uniform(prog, name, value)
        if 'receiveShadow' in prog:
            prog['receiveShadow'].value = True
        content = []
        for va in mesh['vertex_arrays']:
            if va['attrib'] not in prog:
                continue
            comps = {'short4norm': 4, 'short2norm': 2}[va['data']]
            data = np.maximum(np.asarray(va['values'], dtype=np.float64) / 32767.0, -1.0).astype(np.float32)
            content.append((ctx.buffer(data.tobytes()), f'{comps}f', va['attrib']))
        idx = np.asarray(mesh['index_arrays'][0]['values'], dtype=np.uint32)
        vao = ctx.vertex_array(prog, content, index_buffer=ctx.buffer(idx.tobytes()), index_element_size=4)
        vao.render(moderngl.TRIANGLES)
        drawn.append({'object': obj['name'], 'material': mat, 'vertex_shader': con['vertex_shader'],
                      'fragment_shader': con['fragment_shader'],
                      'light_uniforms': sorted(n for n in uniforms if n in prog)})
    raw = np.frombuffer(fbo.read(components=4, dtype='f4'), dtype=np.float32).reshape(height, width, 4)
    linear = raw[::-1, :, :3].astype(np.float64)  # GL rows start at the bottom
    return linear, {'gl': info, 'drawn': drawn}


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
    args = ap.parse_args(argv)
    try:
        import moderngl  # noqa: F401
    except ImportError:
        print(json.dumps({'skipped': 'moderngl not installed'}))
        return 3
    with open(args.headless_report, encoding='utf-8') as f:
        uniforms = snapshot_for(json.load(f), args.state)
    try:
        linear, info = render(args.build, args.scene, args.context, uniforms, args.width, args.height)
    except RuntimeError as e:
        if str(e).startswith('no OpenGL'):
            print(json.dumps({'skipped': str(e)}))
            return 3
        raise
    img = np.rint(references.srgb_encode(linear) * 255.0).astype(np.uint8)
    parity_lib.write_image(args.out, img)
    info.update({'image': os.path.abspath(args.out), 'state': args.state, 'context': args.context,
                 'uniforms': uniforms, 'linear_max': float(linear.max())})
    with open(args.out + '.json', 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2)
    print(json.dumps({k: info[k] for k in ('image', 'gl', 'state', 'context')}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
