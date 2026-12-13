#!/usr/bin/env python3
"""Fuzion Engine - evaluate a runtime GLSL snippet on a GPU (or software GPU).

Draws one full-screen triangle into a 32-bit float target of SIZE x SIZE
pixels; pixel (i, j) (column i, row j from the bottom) computes CALL with
    a = A0 + (A1 - A0) * i / (SIZE - 1),   b = B0 + (B1 - B0) * j / (SIZE - 1)
and the result (a float) is written to OUT as a .npy array [j][i].

    python tools/tests/glsl_snippet_eval.py --snippet fz_sphere_integral \\
        --call "fz_sphere_integral(a, b)" --a -1 1 --b 0 1 --size 253 --out values.npy

Prints a JSON line with the GL renderer. Exit codes: 0 done, 3 skipped (no
moderngl or no OpenGL 4.5 context), 1 shader error.

Provenance: original Fuzion code.
"""
import argparse
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
GLSL_DIR = os.path.join(HERE, '..', '..', 'engine', 'fuzion_armory', 'glsl')


def load(name):
    """The snippet as the exporter emits it, through the package's own loader
    (loaded by path: importing the package needs Armory's modules)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('fuzion_glsl_loader', os.path.join(GLSL_DIR, '__init__.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.load(name)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--snippet', required=True, help='engine/fuzion_armory/glsl/<name>.glsl')
    ap.add_argument('--call', required=True, help='GLSL float expression in a and b')
    ap.add_argument('--a', type=float, nargs=2, default=(0.0, 1.0))
    ap.add_argument('--b', type=float, nargs=2, default=(0.0, 1.0))
    ap.add_argument('--size', type=int, default=64)
    ap.add_argument('--out', required=True)
    args = ap.parse_args(argv)
    try:
        import moderngl
        import numpy as np
    except ImportError as e:
        print(json.dumps({'skipped': f'{e.name} not installed'}))
        return 3
    try:
        ctx = moderngl.create_standalone_context(require=450, backend='egl') if sys.platform.startswith('linux') \
            else moderngl.create_standalone_context(require=450)
    except Exception as e:  # noqa: BLE001
        print(json.dumps({'skipped': f'no OpenGL 4.5 context: {e}'}))
        return 3
    n = args.size
    frag = '\n'.join([
        '#version 450',
        'out vec4 fragColor;',
        load(args.snippet),
        'void main() {',
        '\tvec2 ij = floor(gl_FragCoord.xy);',
        f'\tfloat a = {args.a[0]!r} + ({args.a[1]!r} - {args.a[0]!r}) * ij.x / {float(n - 1)!r};',
        f'\tfloat b = {args.b[0]!r} + ({args.b[1]!r} - {args.b[0]!r}) * ij.y / {float(n - 1)!r};',
        f'\tfragColor = vec4({args.call}, 0.0, 0.0, 1.0);',
        '}',
    ])
    vert = '#version 450\nvoid main() { vec2 p = vec2((gl_VertexID << 1) & 2, gl_VertexID & 2);' \
           ' gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }'
    try:
        prog = ctx.program(vertex_shader=vert, fragment_shader=frag)
    except Exception as e:  # noqa: BLE001
        print(json.dumps({'error': str(e)}))
        return 1
    fbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((n, n), components=4, dtype='f4')])
    fbo.use()
    ctx.viewport = (0, 0, n, n)
    ctx.vertex_array(prog, []).render(moderngl.TRIANGLES, vertices=3)
    raw = np.frombuffer(fbo.read(components=4, dtype='f4'), dtype=np.float32).reshape(n, n, 4)
    np.save(args.out, raw[:, :, 0])
    print(json.dumps({'gl': {k: ctx.info.get(k) for k in ('GL_RENDERER', 'GL_VERSION', 'GL_VENDOR')},
                      'out': os.path.abspath(args.out)}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
