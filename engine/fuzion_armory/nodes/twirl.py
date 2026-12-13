"""Twirl (Goo Engine ShaderNodeTwirl) for Armory materials.

Goo Engine 4.4.3 declares the node as
    inputs:  Vector (vector, default 0,0,0), Center (vector, default 0.5,0.5,0), Amount (float, default 0)
    outputs: Vector
and implements it for the GPU only (no CPU/Cycles or Geometry Nodes path).
An unlinked Vector input therefore evaluates to its default value, not to
texture coordinates; Armory's input parser does the same.
"""
import arm.material.cycles as c

from .. import glsl


def parse_twirl(node, out_socket, state) -> str:
    vector = c.get_vector_input(node, ['Vector'])
    center = c.get_vector_input(node, ['Center'])
    amount = c.get_value_input(node, ['Amount'])
    state.curshader.add_function(glsl.load('fz_twirl'))
    return f'fz_twirl({vector}, {center}, {amount})'
