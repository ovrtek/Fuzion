"""Shader to RGB (ShaderNodeShaderToRGB, Blender/Goo Engine) for Armory materials.

In Goo Engine 4.4.3's legacy real-time engine the node returns the radiance
its Shader input has accumulated where it is evaluated (lights, world
lighting, emission) and 1 - transmittance as Alpha. Armory has no lit value
inside a node graph, so the Fuzion parser reduces the incoming shader to
Armory's eight surface values and lights them with the Fuzion light library
(engine/fuzion_armory/lighting.py, fz_shade): exact for Diffuse (and Toon,
which Goo shades as Diffuse), Emission and their Mix/Add combinations;
approximate for specular closures (D10). Transparent and Holdout closures
follow Armory's own reduction (opacity, occlusion) and are not exact.

Parsing the inner shader overwrites the parser's current surface values and
the material's emission type, so both are saved and restored around it: a
Shader to RGB feeding, say, a Principled BSDF's roughness must not change
that Principled BSDF's other inputs.

Outside a context that is lit (the shadow-map and depth passes, which parse
the graph only for its opacity, or a vertex/tessellation shader) the Color
output is the unlit surface colour plus emission.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import arm.log as log
import arm.material.cycles as c
import arm.material.mat_state as mat_state

from .. import lighting

LIT_CONTEXTS = ('mesh', 'fz_forward', 'blend', 'translucent')

_OUTS = ('out_basecol', 'out_roughness', 'out_metallic', 'out_occlusion', 'out_specular',
         'out_opacity', 'out_ior', 'out_emission_col')


def _context_name(state) -> str:
    con = getattr(state, 'con', None)
    data = getattr(con, 'data', None)
    return data.get('name', '') if isinstance(data, dict) else ''


def parse_shader_to_rgb(node, out_socket, state) -> str:
    want_alpha = out_socket.identifier == 'Alpha'
    shader_in = node.inputs[0]
    if not shader_in.is_linked:
        # No closure: no radiance, fully transmissive
        return '0.0' if want_alpha else 'vec3(0.0)'

    saved = [getattr(state, a) for a in _OUTS]
    saved_emission = mat_state.emission_type
    saved_surface, saved_opacity = state.parse_surface, state.parse_opacity
    state.parse_surface = True
    state.parse_opacity = True
    try:
        bc, rough, met, occ, spec, opac, _ior, emi = c.parse_shader_input(shader_in)
    finally:
        for a, v in zip(_OUTS, saved):
            setattr(state, a, v)
        mat_state.emission_type = saved_emission
        state.parse_surface, state.parse_opacity = saved_surface, saved_opacity

    if want_alpha:
        return f'clamp({opac}, 0.0, 1.0)'

    if state.curshader is not state.frag or _context_name(state) not in LIT_CONTEXTS:
        return f'({bc} + {emi})'

    if mat_state.material is not None and getattr(mat_state.material, 'arm_blending', False):
        log.warn(f'Material "{mat_state.material.name}": Shader to RGB is lit, but the rest of a '
                 f'blended material is not (Armory draws blended materials unlit)')
    lighting.add_library(state.frag)
    return f'fz_shade({bc}, {rough}, {met}, {occ}, {spec}, {emi}, wposition, n, vVec)'
