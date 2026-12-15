"""Material node parsers provided by Fuzion.

Each entry maps a Blender/Goo Engine node type identifier (``node.type``,
or ``bl_idname`` for Python-defined nodes) to a parse function with
Armory's signature ``parse(node, out_socket, state) -> GLSL expression``.
"""
from dataclasses import dataclass
from typing import Callable, Optional

from . import shader_info, shader_to_rgb, toon, twirl


@dataclass(frozen=True)
class NodeSpec:
    type_identifier: str
    parse_func: Callable
    dxdy: str = 'dynamic'   # 'always' | 'never' | 'dynamic', see Armory's ComputeDXDYVariant
    source: str = ''        # Goo Engine node this implements (for reports)
    applies: Optional[Callable] = None  # condition (SDK patch 0015); None: always


MATERIAL_NODES = (
    # Goo Engine: ShaderNodeTwirl (enum_name_legacy "TWIRL"), inputs Vector, Center, Amount; output Vector.
    NodeSpec('TWIRL', twirl.parse_twirl, 'dynamic', 'ShaderNodeTwirl'),
    # Blender/Goo Engine: ShaderNodeShaderToRGB, input Shader; outputs Color, Alpha.
    # Lit inside the graph (lit-node material); not re-evaluated for bump derivatives.
    NodeSpec('SHADERTORGB', shader_to_rgb.parse_shader_to_rgb, 'never', 'ShaderNodeShaderToRGB'),
    # Goo Engine: ShaderNodeShaderInfo (enum_name_legacy "SHADERINFO"), inputs WorldPosition, Normal;
    # outputs Diffuse Shading, Cast Shadows, Self Shadows, Ambient Lighting, Half-lambert factor.
    # Lit inside the graph (lit-node material); one light loop per node; not re-evaluated for bump.
    NodeSpec('SHADERINFO', shader_info.parse_shader_info, 'never', 'ShaderNodeShaderInfo'),
)

# Stock Blender nodes that stock Armory does not read, handled only where a
# condition holds (SDK patch 0015). They are not Goo-specific: they never make
# a project a Goo-node project (litnodes.goo_node_types reads MATERIAL_NODES
# only), and where the condition declines Armory's own path runs unchanged.
CONDITIONAL_NODES = (
    # Blender/Goo Engine: ShaderNodeBsdfToon, inputs Color, Size, Smooth, Normal;
    # output BSDF. Goo shades it as a Diffuse BSDF (D18): only in projects with
    # Goo-node materials.
    NodeSpec('BSDF_TOON', toon.parse_toon, 'dynamic', 'ShaderNodeBsdfToon', applies=toon.applies),
)
