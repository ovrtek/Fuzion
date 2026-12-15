#!/usr/bin/env python3
"""Fuzion Engine - checks on a real OpenGL 4.5 GPU that fz_in_groups (the
light-group test of Shader Info gate 2b, engine/fuzion_armory/glsl/
fz_groups.glsl) answers as Goo's test does for sets that use every word and
the bits at each word and half-word boundary, including bit 31 (the sign
bit) and bit 127 (Fuzion's default group).

Each case is one small program: a light set passed as fuzion.Lights passes
it (eight 16-bit halves in two vec4 uniforms, groups.halves) and a node set
written as the parser writes it (two ivec4 constants, groups.glsl_set). The answer must
equal groups.meet on the four signed words. The same cases are also drawn
with the halves' upper bits dropped (each half & 0x7FFF): that mutation must
change some answers, so the check notices a sign or high-half error.

    python tools/tests/groups_gl_check.py --out result.json

Prints the result as JSON. Exit code 0 on success, 1 on a wrong answer, 3
when no OpenGL 4.5 context can be created (test skipped).
Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'engine'))

BITS = (0, 1, 15, 16, 30, 31, 32, 47, 48, 63, 64, 95, 96, 111, 112, 126, 127)


def load_module(name):
    """engine/fuzion_armory/<name>.py without importing the package (which
    needs Blender's bpy)."""
    import importlib.util
    path = os.path.join(REPO, 'engine', 'fuzion_armory', *name.split('.')) + '.py'
    if name == 'glsl':
        path = os.path.join(REPO, 'engine', 'fuzion_armory', 'glsl', '__init__.py')
    spec = importlib.util.spec_from_file_location('fz_check_' + name.replace('.', '_'), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cases(groups):
    """(light set, node set) pairs: every single bit against itself, its
    neighbours and the same bit of another word; empty sets; full words."""
    out = []
    for a in BITS:
        out.append(({a}, {a}))
        for b in (a - 1, a + 1, (a + 32) % 128, (a + 16) % 128):
            if 0 <= b < 128:
                out.append(({a}, {b}))
    out += [(set(), set()), (set(), {127}), ({127}, set()), (set(range(128)), {5}), ({5}, set(range(128))),
            (set(range(0, 128, 2)), set(range(1, 128, 2))), ({31, 63, 95, 127}, {31}), ({31, 63, 95, 127}, {30})]
    for x, y in itertools.combinations((0, 31, 32, 127), 2):
        out.append(({x, y}, {y}))
    return [(groups.set_of(a), groups.set_of(b)) for a, b in out]


FRAG = """#version 450
{fn}
uniform vec4 la;
uniform vec4 lb;
out vec4 fragColor;
void main() {{
    fragColor = vec4(fz_in_groups(la, lb, {g0}, {g1}) ? 1.0 : 0.0);
}}
"""
VERT = """#version 450
in vec2 pos;
void main() { gl_Position = vec4(pos, 0.0, 1.0); }
"""


def run(ctx, groups, glsl, pairs, mutate=False):
    """One program per case, its node set as constants and the light set as
    two vec4 uniforms (as in the generated shaders), so no uniform array
    layout is involved."""
    import moderngl
    import numpy as np
    quad = ctx.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], dtype='f4').tobytes())
    fbo = ctx.simple_framebuffer((1, 1), components=4, dtype='f4')
    fbo.use()
    out = []
    for light, node in pairs:
        g0, g1 = groups.glsl_set(node)
        prog = ctx.program(vertex_shader=VERT, fragment_shader=FRAG.format(fn=glsl.load('fz_groups'), g0=g0, g1=g1))
        h = groups.halves(light)
        if mutate:
            h = [v & 0x7FFF for v in h]
        for name, vals in (('la', h[:4]), ('lb', h[4:])):
            if name in prog:  # inactive where the node's words are zero
                prog[name].value = tuple(float(v) for v in vals)
        vao = ctx.simple_vertex_array(prog, quad, 'pos')
        fbo.clear()
        vao.render(moderngl.TRIANGLE_STRIP)
        px = np.frombuffer(fbo.read(components=4, dtype='f4'), dtype='f4')
        out.append(bool(px[0] > 0.5))
        vao.release()
        prog.release()
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--out')
    args = ap.parse_args(argv)
    try:
        import moderngl
        ctx = moderngl.create_standalone_context(require=450, backend='egl') if sys.platform.startswith('linux') \
            else moderngl.create_standalone_context(require=450)
    except Exception as e:  # noqa: BLE001 - no GPU or driver here
        print(json.dumps({'skipped': f'no OpenGL 4.5 context: {e}'}))
        return 3
    groups = load_module('groups')
    glsl = load_module('glsl')
    pairs = cases(groups)
    want = [groups.meet(a, b) for a, b in pairs]
    got = run(ctx, groups, glsl, pairs)
    mutated = run(ctx, groups, glsl, pairs, mutate=True)
    wrong = [i for i, (g, w) in enumerate(zip(got, want)) if g != w]
    result = {'renderer': ctx.info.get('GL_RENDERER'), 'cases': len(pairs), 'meet': sum(want),
              'wrong': [{'light': list(pairs[i][0]), 'node': list(pairs[i][1]), 'want': want[i]} for i in wrong],
              'mutation_changes': sum(m != w for m, w in zip(mutated, want))}
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        with open(args.out, 'w', encoding='utf-8') as f:
            f.write(text + '\n')
    return 1 if wrong or not result['mutation_changes'] else 0


if __name__ == '__main__':
    sys.exit(main())
