#!/usr/bin/env python3
"""Fuzion Engine - checks on a real OpenGL 4.5 GPU that the shadow maps
tools/tests/shadow_maps.py draws are addressed correctly for both of
Armory's bias matrices (OpenGL builds, and Direct3D 11 builds such as Krom
on Windows).

A quad covering the upper half of a light's clip space (y > 0) is drawn into
a depth map with shadow_maps.render_depth; the map is stored with
shadow_maps.orient_rows for the bias, then sampled through a sampler2DShadow,
as the generated shaders do, at two points behind the quad's plane: one under
the quad (y = +0.5, must be in shadow) and one beside it (y = -0.5, lit).
The same is done with the Direct3D bias and the rows NOT reversed (the
GLSL check before the fix found in the Windows M2 run): there the two
answers must come out swapped.

    python tools/tests/shadow_bias_gl_check.py --out result.json

Prints the result as JSON. Exit code 0 on success, 3 when no OpenGL 4.5
context can be created (test skipped).
Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shadow_maps  # noqa: E402

QUAD_VS = """#version 450
uniform mat4 clip;
in vec3 pos;
void main() { gl_Position = clip * vec4(pos, 1.0); }
"""
DEPTH_FS = """#version 450
void main() {}
"""
SAMPLE_VS = """#version 450
in vec2 pos;
void main() { gl_Position = vec4(pos, 0.0, 1.0); }
"""
# Pixel 0 tests a point under the quad, pixel 1 a point beside it; both lie
# behind the quad's plane (clip z 0.5 > 0)
SAMPLE_FS = """#version 450
uniform mat4 bias;
uniform sampler2DShadow shadowMap;
out vec4 fragColor;
void main() {
    float y = gl_FragCoord.x < 1.0 ? 0.5 : -0.5;
    vec4 lPos = bias * vec4(0.25, y, 0.5, 1.0);
    fragColor = vec4(texture(shadowMap, lPos.xyz / lPos.w));
}
"""


class _Quad:
    """A caster for shadow_maps.render_depth: the clip-space rectangle
    x in [-1, 1], y in [0, 1] at clip z 0 (drawn with the identity clip)."""

    def __init__(self, ctx):
        self.prog = ctx.program(vertex_shader=QUAD_VS, fragment_shader=DEPTH_FS)
        verts = np.array([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 0, 0, 1, 1, 0, -1, 1, 0], dtype=np.float32)
        self.vao = ctx.vertex_array(self.prog, [(ctx.buffer(verts.tobytes()), '3f', 'pos')])

    def draw(self, ctx, clip):
        import moderngl
        self.prog['clip'].write(np.ascontiguousarray(np.asarray(clip, dtype=np.float64).T, dtype=np.float32).tobytes())
        self.vao.render(moderngl.TRIANGLES)


def sample(ctx, tex, bias):
    """[shadow under the quad, shadow beside it] (1 lit, 0 in shadow)."""
    import moderngl
    prog = ctx.program(vertex_shader=SAMPLE_VS, fragment_shader=SAMPLE_FS)
    tri = np.array([-1, -1, 3, -1, -1, 3], dtype=np.float32)
    vao = ctx.vertex_array(prog, [(ctx.buffer(tri.tobytes()), '2f', 'pos')])
    prog['bias'].write(np.ascontiguousarray(np.asarray(bias, dtype=np.float64).T, dtype=np.float32).tobytes())
    tex.use(location=0)
    prog['shadowMap'].value = 0
    fbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((2, 1), components=4, dtype='f4')])
    fbo.use()
    ctx.viewport = (0, 0, 2, 1)
    ctx.disable(moderngl.DEPTH_TEST)
    vao.render(moderngl.TRIANGLES)
    px = np.frombuffer(fbo.read(components=4, dtype='f4'), dtype=np.float32).reshape(2, 4)
    return [round(float(px[0, 0]), 4), round(float(px[1, 0]), 4)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--out', required=True)
    args = ap.parse_args(argv)
    try:
        import moderngl
        ctx = moderngl.create_standalone_context(require=450, backend='egl') if sys.platform.startswith('linux') \
            else moderngl.create_standalone_context(require=450)
    except Exception as e:  # noqa: BLE001
        print(json.dumps({'skipped': f'no OpenGL 4.5 context: {e}'}))
        return 3
    size = 64
    tex, depth = shadow_maps.render_depth(ctx, (size, size), [_Quad(ctx)], [np.eye(4)])
    tex.release()
    result = {'gl': {k: ctx.info.get(k) for k in ('GL_RENDERER', 'GL_VERSION', 'GL_VENDOR')},
              'quad_rows_drawn': [int(np.argmax(depth[:, 0] < 1.0)), int(size - np.argmax(depth[::-1, 0] < 1.0))]}
    for name, bias in shadow_maps.KNOWN_BIASES.items():
        result[name] = sample(ctx, shadow_maps.shadow_texture_2d(ctx, (size, size), shadow_maps.orient_rows(depth, bias)),
                              bias)
    # The pre-fix behaviour: Direct3D bias, rows as OpenGL drew them
    result['direct3d_rows_not_reversed'] = sample(ctx, shadow_maps.shadow_texture_2d(ctx, (size, size), depth),
                                                  shadow_maps.D3D_BIAS)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=1)
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main())
