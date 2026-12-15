"""Which materials are lit-node materials (docs/phase3/PHASE3_PLAN.md, 3.1).

A material is lit-node when a node that needs lighting inside the graph
(Shader to RGB, Shader Info; Light Groups and Light Info from M3) can be
reached from its active Material Output, directly or inside a node group.
Every other material is exported exactly as stock Armory exports it.

A material is Goo-node when any node the Fuzion extension translates (the
lit-node types and procedural nodes such as Twirl, nodes.MATERIAL_NODES) can
be reached the same way. Settings that apply only to projects with Goo-node
materials (C18: D16, D17) use project_has_goo_nodes.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
LIT_NODE_TYPES = frozenset({'SHADERTORGB', 'SHADERINFO'})


def _output_node(tree):
    outputs = [n for n in tree.nodes if n.type == 'OUTPUT_MATERIAL']
    for n in outputs:
        if n.is_active_output:
            return n
    return outputs[0] if outputs else None


def _type_identifier(node) -> str:
    # As Armory's node table keys nodes: node.type, or bl_idname for custom nodes
    return node.bl_idname if node.type == 'CUSTOM' else node.type


def _tree_has_lit_nodes(tree, seen, types=LIT_NODE_TYPES) -> bool:
    key = tree.as_pointer()
    if key in seen:
        return False
    seen.add(key)
    for n in tree.nodes:
        if n.mute:
            continue
        if _type_identifier(n) in types:
            return True
        if n.type == 'GROUP' and n.node_tree is not None and _tree_has_lit_nodes(n.node_tree, seen, types):
            return True
    return False


def _upstream_has_lit_nodes(node, visited, seen_trees, types=LIT_NODE_TYPES) -> bool:
    if node.as_pointer() in visited:
        return False
    visited.add(node.as_pointer())
    if node.mute:
        # A muted node passes its first matching input through
        pass
    elif _type_identifier(node) in types:
        return True
    elif node.type == 'GROUP' and node.node_tree is not None and \
            _tree_has_lit_nodes(node.node_tree, seen_trees, types):
        return True
    for inp in node.inputs:
        for link in inp.links:
            if link.is_muted:
                continue
            if _upstream_has_lit_nodes(link.from_node, visited, seen_trees, types):
                return True
    return False


def _material_has(material, types) -> bool:
    if material is None or not material.use_nodes or material.node_tree is None:
        return False
    out = _output_node(material.node_tree)
    if out is None:
        return False
    return _upstream_has_lit_nodes(out, set(), set(), types)


def is_lit_node(material) -> bool:
    return _material_has(material, LIT_NODE_TYPES)


def project_has_lit_nodes() -> bool:
    import bpy
    return any(is_lit_node(m) for m in bpy.data.materials if m.users)


def goo_node_types() -> frozenset:
    """Every node type the extension translates (nodes.MATERIAL_NODES)."""
    from . import nodes
    return frozenset(spec.type_identifier for spec in nodes.MATERIAL_NODES) | LIT_NODE_TYPES


def is_goo_node(material) -> bool:
    return _material_has(material, goo_node_types())


def project_has_goo_nodes() -> bool:
    import bpy
    return any(is_goo_node(m) for m in bpy.data.materials if m.users)
