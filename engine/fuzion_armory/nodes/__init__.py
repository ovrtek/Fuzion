"""Material node parsers provided by Fuzion.

Each entry maps a Blender/Goo Engine node type identifier (``node.type``,
or ``bl_idname`` for Python-defined nodes) to a parse function with
Armory's signature ``parse(node, out_socket, state) -> GLSL expression``.
"""
from dataclasses import dataclass
from typing import Callable

from . import shader_to_rgb, twirl


@dataclass(frozen=True)
class NodeSpec:
    type_identifier: str
    parse_func: Callable
    dxdy: str = 'dynamic'   # 'always' | 'never' | 'dynamic', see Armory's ComputeDXDYVariant
    source: str = ''        # Goo Engine node this implements (for reports)


MATERIAL_NODES = (
    # Goo Engine: ShaderNodeTwirl (enum_name_legacy "TWIRL"), inputs Vector, Center, Amount; output Vector.
    NodeSpec('TWIRL', twirl.parse_twirl, 'dynamic', 'ShaderNodeTwirl'),
    # Blender/Goo Engine: ShaderNodeShaderToRGB, input Shader; outputs Color, Alpha.
    # Lit inside the graph (lit-node material); not re-evaluated for bump derivatives.
    NodeSpec('SHADERTORGB', shader_to_rgb.parse_shader_to_rgb, 'never', 'ShaderNodeShaderToRGB'),
)
