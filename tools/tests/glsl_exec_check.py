#!/usr/bin/env python3
"""Fuzion Engine - execute an Armory-generated material shader on a software GPU.

    python tools/tests/glsl_exec_check.py --build <project>/build_<name> \
        --material NPR_Twirl_Mat --mesh TwirlPlane --scene NPRTwirl --out OUT.ppm

Takes the files Armory's exporter wrote (compiled/Shaders/<mat>_mesh.vert.glsl
and .frag.glsl, compiled/Assets/meshes/mesh_<mesh>.json and the scene JSON)
and draws the mesh with those exact shaders through an OpenGL 4.5 core
context (Mesa llvmpipe in headless Linux, or the desktop driver elsewhere):

  * `#include`s are resolved from compiled/Shaders, as krafix does,
  * vertex data is the exported short4norm/short2norm arrays, unpacked by the
    generated vertex shader itself (posUnpack/texUnpack uniforms),
  * W, V and P come from the exported object/camera transforms and the
    camera's ortho bounds or field of view, as Iron computes them.

This checks the generated GLSL - node translation, UV conventions, mesh
export - independently of the Kha toolchain. It is not the Krom runtime:
krafix's cross-compilation, Iron's render path (lbuffer, compositor pass)
and the display are not involved; tools/baseline --run covers those.

--goo-source DIR swaps in a fragment shader assembled at run time from Goo
Engine's own node GLSL (DIR = a Goo Engine source checkout; nothing from it
is stored in this repository or in any build output): the same mesh, vertex
shader and UV convention, but Twirl and Checker evaluated by Goo's
node_twirl() and Blender's node_tex_checker(). Comparing that image with the
Fuzion one isolates the node maths from everything else.

Needs `moderngl` (pip install moderngl) and an OpenGL 4.5 driver; on headless
Linux also libEGL with Mesa (apt install libegl1 libegl-mesa0).
Exit code 0 on success, 3 when no GL context can be created (test skipped).
"""
import argparse
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'parity'))
import parity_lib  # noqa: E402


def resolve_includes(path, roots, seen=None):
    seen = set() if seen is None else seen
    out = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            m = re.match(r'\s*#include\s+"([^"]+)"', line)
            if not m:
                out.append(line)
                continue
            for root in [os.path.dirname(path)] + roots:
                cand = os.path.normpath(os.path.join(root, m.group(1)))
                if os.path.isfile(cand):
                    break
            else:
                raise FileNotFoundError(f'{path}: cannot resolve #include "{m.group(1)}"')
            if cand not in seen:  # include guards make repeats empty anyway
                seen.add(cand)
                out.append(resolve_includes(cand, roots, seen) + '\n')
    return ''.join(out)


GOO_NODE_FILES = {
    'twirl': 'source/blender/gpu/shaders/material/gpu_shader_material_twirl.glsl',
    'checker': 'source/blender/gpu/shaders/material/gpu_shader_material_tex_checker.glsl',
}


def goo_twirl_checker_frag(goo_source, amount, scale):
    """Fragment shader for the npr_twirl scene built from Goo Engine's node GLSL
    (read from a local checkout at run time, never copied into Fuzion)."""
    parts = []
    for key, rel in GOO_NODE_FILES.items():
        path = os.path.join(goo_source, *rel.split('/'))
        with open(path, encoding='utf-8') as f:
            # Blender's GPU module provides its own preprocessor; the includes in
            # these two files only pull math helpers they do not use.
            parts.append(''.join(ln for ln in f if not ln.lstrip().startswith('#include')))
    return '\n'.join([
        '#version 450',
        'in vec2 texCoord;',
        'out vec4 fragColor[1];',
        '// Blender\'s GPU library supplies mod(int, int); GLSL 4.50 has no integer overload.',
        'int mod(int a, int b) { return a - b * (a / b); }',
        *parts,
        'void main() {',
        '\tvec3 uv = vec3(texCoord.x, 1.0 - texCoord.y, 0.0);  // Armory UV convention, as in the generated shader',
        '\tvec3 tw;',
        f'\tnode_twirl(uv, vec3(0.5, 0.5, 0.0), {float(amount)!r}, tw);',
        '\tvec4 col;',
        '\tfloat fac;',
        f'\tnode_tex_checker(tw, vec4(1.0), vec4(0.0, 0.0, 0.0, 1.0), {float(scale)!r}, col, fac);',
        '\tfragColor[0] = vec4(col.rgb, 1.0);',
        '}',
    ])


def row_major(values):
    return np.array(values, dtype=np.float64).reshape(4, 4)


def ortho(l, r, b, t, n, f):
    return np.array([[2 / (r - l), 0, 0, -(r + l) / (r - l)],
                     [0, 2 / (t - b), 0, -(t + b) / (t - b)],
                     [0, 0, -2 / (f - n), -(f + n) / (f - n)],
                     [0, 0, 0, 1]])


def perspective(fov, aspect, n, f):
    k = 1.0 / math.tan(fov / 2)
    return np.array([[k / aspect, 0, 0, 0], [0, k, 0, 0],
                     [0, 0, (f + n) / (n - f), 2 * f * n / (n - f)], [0, 0, -1, 0]])


def find_object(objs, name):
    for o in objs or []:
        if o.get('name') == name:
            return o
        hit = find_object(o.get('children'), name)
        if hit:
            return hit
    return None


def render(build, material, mesh_name, scene_name, width, height, frag_override=None):
    import moderngl
    shaders = os.path.join(build, 'compiled', 'Shaders')
    assets = os.path.join(build, 'compiled', 'Assets')
    vert = resolve_includes(os.path.join(shaders, f'{material}_mesh.vert.glsl'), [shaders])
    frag = frag_override or resolve_includes(os.path.join(shaders, f'{material}_mesh.frag.glsl'), [shaders])
    with open(os.path.join(assets, 'meshes', f'mesh_{mesh_name}.json'), encoding='utf-8') as f:
        mesh = json.load(f)['mesh_datas'][0]
    with open(os.path.join(assets, f'{scene_name}.json'), encoding='utf-8') as f:
        scene = json.load(f)

    obj = find_object(scene['objects'], mesh_name)
    cam = find_object(scene['objects'], scene['camera_ref'])
    cam_data = next(c for c in scene['camera_datas'] if c['name'] == cam['data_ref'])
    W = row_major(obj['transform']['values'])
    V = np.linalg.inv(row_major(cam['transform']['values']))
    if cam_data.get('ortho'):
        l, r, b, t = cam_data['ortho']
        P = ortho(l, r, b, t, cam_data['near_plane'], cam_data['far_plane'])
    else:
        P = perspective(cam_data['fov'], width / height, cam_data['near_plane'], cam_data['far_plane'])
    WVP = P @ V @ W
    eye = row_major(cam['transform']['values'])[:3, 3]
    N = np.linalg.inv(W[:3, :3]).T

    try:
        ctx = moderngl.create_standalone_context(require=450, backend='egl') if sys.platform.startswith('linux') \
            else moderngl.create_standalone_context(require=450)
    except Exception as e:  # noqa: BLE001
        raise RuntimeError(f'no OpenGL 4.5 context: {e}')
    info = {k: ctx.info.get(k) for k in ('GL_RENDERER', 'GL_VERSION', 'GL_VENDOR')}
    prog = ctx.program(vertex_shader=vert, fragment_shader=frag)

    def put(name, value):
        if name in prog:
            u = prog[name]
            arr = np.asarray(value, dtype=np.float32)
            if arr.ndim == 2:
                arr = arr.T  # GL expects column-major
            u.write(np.ascontiguousarray(arr).tobytes()) if arr.ndim else setattr(u, 'value', float(arr))

    put('WVP', WVP)
    put('W', W)
    put('N', N)
    put('eye', eye)
    put('posUnpack', mesh.get('scale_pos', 1.0))
    put('texUnpack', mesh.get('scale_tex', 1.0))
    put('envmapStrength', 1.0)

    # Iron uploads short4norm/short2norm vertex data and lets the GPU normalise
    # it. moderngl has no normalised-int16 format, so apply the same OpenGL
    # rule here (f = max(c / 32767, -1)) and upload floats.
    content, count = [], None
    for va in mesh['vertex_arrays']:
        if va['attrib'] not in prog:
            continue
        comps = {'short4norm': 4, 'short2norm': 2}[va['data']]
        data = np.maximum(np.array(va['values'], dtype=np.float64) / 32767.0, -1.0).astype(np.float32)
        count = len(data) // comps
        content.append((ctx.buffer(data.tobytes()), f'{comps}f', va['attrib']))
    idx = np.array(mesh['index_arrays'][0]['values'], dtype=np.uint32)
    vao = ctx.vertex_array(prog, content, index_buffer=ctx.buffer(idx.tobytes()), index_element_size=4)
    fbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((width, height), components=4, dtype='f4')],
                          depth_attachment=ctx.depth_renderbuffer((width, height)))
    fbo.use()
    ctx.viewport = (0, 0, width, height)
    ctx.enable(moderngl.DEPTH_TEST)
    ctx.clear(1.0, 0.0, 1.0, 1.0)  # magenta: anything not covered by the mesh shows up in the diff
    vao.render(moderngl.TRIANGLES)
    raw = np.frombuffer(fbo.read(components=4, dtype='f4'), dtype=np.float32).reshape(height, width, 4)
    rgb = np.clip(raw[::-1, :, :3], 0.0, 1.0)  # GL rows start at the bottom
    img = (rgb * 255.0 + 0.5).astype(np.uint8)
    return img, {'gl': info, 'vertices': count, 'indices': len(idx), 'uniforms': sorted(n for n in prog)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--build', required=True, help='Armory build folder (contains compiled/)')
    ap.add_argument('--material', required=True)
    ap.add_argument('--mesh', required=True)
    ap.add_argument('--scene', required=True)
    ap.add_argument('--width', type=int, default=512)
    ap.add_argument('--height', type=int, default=512)
    ap.add_argument('--out', required=True, help='output image (.ppm or .png)')
    ap.add_argument('--goo-source', help="Goo Engine source checkout: evaluate the nodes with Goo's own GLSL instead")
    ap.add_argument('--amount', type=float, default=8.0, help='Twirl amount (with --goo-source)')
    ap.add_argument('--scale', type=float, default=8.0, help='Checker scale (with --goo-source)')
    args = ap.parse_args(argv)
    try:
        import moderngl  # noqa: F401
    except ImportError:
        print(json.dumps({'skipped': 'moderngl not installed'}))
        return 3
    try:
        frag = goo_twirl_checker_frag(args.goo_source, args.amount, args.scale) if args.goo_source else None
        img, info = render(args.build, args.material, args.mesh, args.scene, args.width, args.height, frag)
        info['fragment_shader'] = 'goo_engine_node_glsl' if frag else 'armory_generated'
    except RuntimeError as e:
        print(json.dumps({'skipped': str(e)}))
        return 3
    parity_lib.write_image(args.out, img)
    info['image'] = os.path.abspath(args.out)
    with open(args.out + '.json', 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2)
    print(json.dumps(info))
    return 0


if __name__ == '__main__':
    sys.exit(main())
