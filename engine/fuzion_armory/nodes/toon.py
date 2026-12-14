"""Toon BSDF (ShaderNodeBsdfToon) for Armory materials, under D18.

Stock Armory does not read the Toon BSDF: ``parse_shader`` warns that the
node type is not supported and leaves the surface at its default values.
Goo Engine 4.4.3 shades it as a Diffuse BSDF of the node's Color (negative
components clamped to 0) and Normal, and ignores Size, Smooth and the
Diffuse/Glossy component (the node's GPU function falls back to diffuse).
This parser gives Armory the surface values of exactly that Diffuse BSDF,
as Armory's own Diffuse BSDF parser writes them (roughness 0, the Diffuse
BSDF's default, and no specular).

Scope (D18, ``docs/phase3/PHASE3_PLAN.md`` §9.7): registered with a
condition (SDK patch 0015), so it parses a Toon BSDF only in projects that
already contain Goo-specific material nodes (``litnodes.project_has_goo_nodes``;
a Toon BSDF alone does not make a project eligible). Everywhere else the
condition declines, and Armory's own path for an unsupported node runs
unchanged, so such projects export byte for byte as stock.

Provenance: original Fuzion code; Goo's behaviour was read in its GPL source
(gpu_shader_material_toon.glsl, node_shader_bsdf_toon.cc) and no code was
copied; see docs/PROVENANCE.md.
"""
import arm.material.cycles as c

from .. import litnodes


def applies(node) -> bool:
    """Condition for SDK patch 0015: only in projects with Goo-node materials."""
    return litnodes.project_has_goo_nodes()


def parse_toon(node, out_socket, state) -> None:
    if state.parse_surface:
        c.write_normal(node.inputs['Normal'])
        color = c.parse_vector_input(node.inputs['Color'])
        state.out_basecol = f'max({color}, vec3(0.0))'
        state.out_roughness = '0.0'
        state.out_specular = '0.0'
