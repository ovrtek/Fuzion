"""A uniform world's lighting (docs/phase3/PHASE3_PLAN.md, 3.2 "Ambient").

Goo Engine lights a surface under a uniform world with exactly the world's
colour * strength. Armory derives its world lighting from spherical
harmonics, which for a node-based world come from a rendered (8-bit)
environment image and ignore the Background strength when the colour is
not linked, so they are not exact. For a uniform world the exporter
therefore writes colour * strength into the world data (fz_ambient_*), and
the Fuzion light library uses it in place of the harmonics. Worlds whose
colour or strength is linked to other nodes keep Armory's harmonics.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""


def _output_node(tree):
    outs = [n for n in tree.nodes if n.type == 'OUTPUT_WORLD' and getattr(n, 'target', 'ALL') in ('ALL', 'EEVEE')]
    for n in outs:
        if n.is_active_output:
            return n
    return outs[0] if outs else None


def uniform_world_lighting(world):
    """(r, g, b) = colour * strength when the world lights uniformly, else None."""
    if world is None:
        return (0.0, 0.0, 0.0)
    if not world.use_nodes or world.node_tree is None:
        return tuple(float(v) for v in world.color[:3])
    out = _output_node(world.node_tree)
    if out is None or not out.inputs[0].is_linked:
        return (0.0, 0.0, 0.0)
    node = out.inputs[0].links[0].from_node
    while node.type == 'REROUTE':
        if not node.inputs[0].is_linked:
            return None
        node = node.inputs[0].links[0].from_node
    if node.type not in ('BACKGROUND', 'EMISSION') or node.mute:
        return None
    colour, strength = node.inputs[0], node.inputs[1]
    if colour.is_linked or strength.is_linked:
        return None
    s = float(strength.default_value)
    return tuple(float(v) * s for v in colour.default_value[:3])
