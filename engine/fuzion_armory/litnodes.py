"""Which materials are lit-node materials (docs/phase3/PHASE3_PLAN.md, 3.1).

A material is lit-node when a node that needs lighting inside the graph
(Shader to RGB; Shader Info, Light Groups and Light Info from M2/M3) can be
reached from its active Material Output, directly or inside a node group.
Every other material is exported exactly as stock Armory exports it.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
LIT_NODE_TYPES = frozenset({'SHADERTORGB'})


def _output_node(tree):
    outputs = [n for n in tree.nodes if n.type == 'OUTPUT_MATERIAL']
    for n in outputs:
        if n.is_active_output:
            return n
    return outputs[0] if outputs else None


def _tree_has_lit_nodes(tree, seen) -> bool:
    key = tree.as_pointer()
    if key in seen:
        return False
    seen.add(key)
    for n in tree.nodes:
        if n.mute:
            continue
        if n.type in LIT_NODE_TYPES:
            return True
        if n.type == 'GROUP' and n.node_tree is not None and _tree_has_lit_nodes(n.node_tree, seen):
            return True
    return False


def _upstream_has_lit_nodes(node, visited, seen_trees) -> bool:
    if node.as_pointer() in visited:
        return False
    visited.add(node.as_pointer())
    if node.mute:
        # A muted node passes its first matching input through
        pass
    elif node.type in LIT_NODE_TYPES:
        return True
    elif node.type == 'GROUP' and node.node_tree is not None and _tree_has_lit_nodes(node.node_tree, seen_trees):
        return True
    for inp in node.inputs:
        for link in inp.links:
            if link.is_muted:
                continue
            if _upstream_has_lit_nodes(link.from_node, visited, seen_trees):
                return True
    return False


def is_lit_node(material) -> bool:
    if material is None or not material.use_nodes or material.node_tree is None:
        return False
    out = _output_node(material.node_tree)
    if out is None:
        return False
    return _upstream_has_lit_nodes(out, set(), set())


def project_has_lit_nodes() -> bool:
    import bpy
    return any(is_lit_node(m) for m in bpy.data.materials if m.users)
