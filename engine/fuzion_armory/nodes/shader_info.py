"""Shader Info (Goo Engine ShaderNodeShaderInfo) for Armory materials.

Goo Engine 4.4.3's legacy real-time engine evaluates, where the node sits in
the graph, one loop over every light in the node's light groups
(calc_shader_info; read for its behaviour, not copied;
docs/phase3/SHADER_INFO_PLAN.md section 1.2):

    Diffuse Shading      each light's diffuse radiance, with no visibility
                         (no shadow, spot cone or distance window)
    Cast Shadows         1 - sum((1 - visibility) * w) / max(sum(w), 1);
                         visibility includes the spot cone and the distance
                         window
    Self Shadows         the same weighting of the shadow-map term alone
    Ambient Lighting     the world's diffuse lighting at the normal
    Half-lambert factor  sum of 0.5 * N.L + 0.5 (a sum, not an average)

Gate 2a implemented Diffuse Shading, Cast Shadows, Ambient Lighting and the
Half-lambert factor. Gate 2b applies light groups (SHADER_INFO_PLAN.md 14.1,
D26; groups.py): the node uses its own groups with Use Own Light Groups on,
else its material's. A light sharing no light-group bit with that light set
adds nothing to the three loop outputs; one sharing a light bit but no
shadow-group bit adds to Diffuse Shading and the Half-lambert factor but is
left out of both sums of Cast Shadows. Ambient Lighting has no groups. A
node whose sets leave out none of the project's exported lights calls gate
2a's fz_shader_info unchanged; any other, fz_shader_info_g with its two sets
as constants (Fuzion's canonical bits). Gate 2b replaced the D25
light-group fallback and its warning (D28). Until their own gates, and with
an export warning naming the material and node each time (D25):

    Self Shadows         gives 1.0 (no shadow): gate 2c
    Shadow ID            a material with Goo's Shadow ID option on: Cast
                         Shadows keeps the shadow the object casts on itself,
                         which Goo leaves out. Phase 3 step 4 (D12)

The node's loop runs once per node and material, whichever of Diffuse
Shading, Cast Shadows and the Half-lambert factor are used: the first of them
parsed writes the call, the others read its results. Ambient Lighting is
written separately, so a node used only for it adds no light loop. Outside a
lit context (shadow-map and depth passes, vertex shaders) the outputs are
constants: no light, no shadow (1.0), no world light.

The light and shadow sets written as constants depend on the project's
lights and named groups, not only on the material's node tree, which is all
Armory's material signature records. group_signature is therefore added to
both signature formats (SDK patch 0018, hook 'material_signature', F3-A,
docs/phase3/F3_A_DESIGN.md): one entry per Shader Info instance whose
set-reading outputs (SET_OUTPUTS, shared with the parser) are linked, by
its path of node names, with its sets when grouped. A material whose
instances are all ungrouped contributes '', so its signature is unchanged.
group_recache tells the exporter, before Batch Materials builds shaders,
where the key stored at the end of a material's signature no longer
matches (hook 'material_recache', F3A-8).

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import hashlib
import json
import re

import arm.log as log
import arm.material.cycles as c
import arm.material.mat_state as mat_state

from .. import groups, lighting, litnodes
from .shader_to_rgb import LIT_CONTEXTS, _context_name

# Output socket identifier -> (result variable suffix, unlit constant)
OUTPUTS = {
    'Diffuse Shading': ('diff', 'vec3(0.0)'),
    'Cast Shadows': ('cast', '1.0'),
    'Self Shadows': ('self', '1.0'),
    'Ambient Lighting': ('amb', 'vec3(0.0)'),
    'Half-lambert factor': ('hl', '0.0'),
}
# Outputs computed by fz_shader_info's light loop (light groups apply to them)
LOOP_OUTPUTS = ('Diffuse Shading', 'Cast Shadows', 'Half-lambert factor')
# Outputs whose generated code reads the node's light and shadow sets
# (node_sets): the parser and the material signature's key (group_entries)
# both use this one definition. Gate 2c adds Self Shadows when it reads them.
SET_OUTPUTS = LOOP_OUTPUTS
# The key appended to a material's signature (F3-A): the prefix and 64
# lower-case hex digits of a SHA-256, always the last 74 characters
KEY_PREFIX = '|fzgroups:'
KEY_LENGTH = len(KEY_PREFIX) + 64
# D25 warnings already given in this export (scene), so that a material
# parsed for several passes reports each case once
_warned = set()
_warned_export = [None]


def _once(key) -> bool:
    """True the first time `key` is seen in this export."""
    try:
        import arm.exporter
        export = getattr(arm.exporter, 'current_output', None)
    except Exception:  # noqa: BLE001 - outside an export (tests)
        export = None
    # Holds the export's output object itself (not its id, which a later
    # export's object could reuse once this one is freed)
    if _warned_export[0] is not export:
        _warned_export[0] = export
        _warned.clear()
    if key in _warned:
        return False
    _warned.add(key)
    return True


def _where(material, node) -> str:
    mat = material.name if material is not None else '?'
    return f'Material "{mat}", Shader Info node "{node.name}"'


def _warn_self_shadows(material, node) -> None:
    if _once(('self', getattr(material, 'name', None), node.name)):
        log.warn(f'{_where(material, node)}: the Self Shadows output is not implemented yet (Shader Info gate 2c, '
                 f'D25); Fuzion gives 1.0 (no shadow) there, which is not what Goo renders')


def node_sets(node, material) -> tuple:
    """(light set, shadow set, lights left out of the light set, lights left
    out of the shadow set only) of a Shader Info node in this export
    (groups.py: canonical bits from the named groups, D26)."""
    mapping, light_sets = groups.current()
    ls, ss = mapping.owner_sets(groups.node_owner(node, material))
    unlit, unshadowed = groups.excluded_lights(light_sets, ls, ss)
    return ls, ss, unlit, unshadowed


def _note_groups(material, node, unlit, unshadowed) -> None:
    """Which lights the node's groups leave out, once per export (log)."""
    if not (unlit or unshadowed) or not _once(('groups', getattr(material, 'name', None), node.name)):
        return
    own = 'its own light groups (Use Own Light Groups)' if getattr(node, 'use_own_light_groups', False) \
        else 'its material\'s light groups'
    parts = []
    if unlit:
        parts.append('no light from ' + ', '.join(f'"{n}"' for n in unlit))
    if unshadowed:
        parts.append('no shadow weight from ' + ', '.join(f'"{n}"' for n in unshadowed))
    log.info(f'{_where(material, node)}: {own} give {" and ".join(parts)} (light groups, Shader Info gate 2b)')


def _warn_shadow_id(material, node) -> None:
    if material is None or not getattr(material, 'check_shadow_id', False):
        return
    if _once(('shadow_id', material.name, node.name)):
        log.warn(f'{_where(material, node)}: Shadow ID is not implemented yet (Phase 3 step 4, D12); with it on, '
                 f'Goo leaves the shadow the object casts on itself out of Cast Shadows, Fuzion keeps it')


def _var_name(node) -> str:
    try:
        base = c.node_name(node.name)
    except Exception:  # noqa: BLE001 - outside a full parser state (tests)
        base = re.sub(r'\W', '_', node.name)
    return 'fzinfo_' + base


def parse_shader_info(node, out_socket, state) -> str:
    name = out_socket.identifier
    if name not in OUTPUTS:
        name = out_socket.name
    if name not in OUTPUTS:
        raise ValueError(f'Shader Info: unknown output {out_socket.identifier!r}')
    suffix, unlit = OUTPUTS[name]
    material = mat_state.material

    if name == 'Self Shadows':
        # D25: until gate 2c, in every pass
        _warn_self_shadows(material, node)
        return '1.0'

    if state.curshader is not state.frag or _context_name(state) not in LIT_CONTEXTS:
        return unlit

    var = _var_name(node)
    frag = state.frag
    nor_key = var + '_nor'
    if nor_key not in state.parsed:
        state.parsed.add(nor_key)
        nor = c.parse_vector_input(node.inputs[1]) if node.inputs[1].is_linked else 'n'
        frag.write(f'vec3 {var}_n = {nor};')

    if name == 'Ambient Lighting':
        if var + '_amb' not in state.parsed:
            state.parsed.add(var + '_amb')
            lighting.add_library(frag)
            frag.write(f'vec3 {var}_amb = fz_ambient(normalize({var}_n));')
        return f'{var}_amb'

    if name == 'Cast Shadows':
        _warn_shadow_id(material, node)
    # Every output left reads the node's sets (SET_OUTPUTS: the material
    # signature's key, group_entries, counts the same outputs)
    if name in SET_OUTPUTS and var + '_loop' not in state.parsed:
        state.parsed.add(var + '_loop')
        ls, ss, no_light, no_shadow = node_sets(node, material)
        grouped = bool(no_light or no_shadow)
        _note_groups(material, node, no_light, no_shadow)
        lighting.add_shader_info(frag, grouped)
        pos = c.parse_vector_input(node.inputs[0]) if node.inputs[0].is_linked else 'wposition'
        frag.write(f'vec3 {var}_diff; float {var}_cast; float {var}_hl;')
        if grouped:
            sets = ', '.join(groups.glsl_set(ls) + groups.glsl_set(ss))
            frag.write(f'fz_shader_info_g({pos}, {var}_n, {sets}, {var}_diff, {var}_cast, {var}_hl);')
        else:
            frag.write(f'fz_shader_info({pos}, {var}_n, {var}_diff, {var}_cast, {var}_hl);')
    return f'{var}_{suffix}'


# --------------------------------------------------------------------------
# The light-group key in Armory's material signature (F3-A, SDK patch 0018)
# --------------------------------------------------------------------------

def _output_name(socket) -> str:
    """An output's name as the parser reads it (identifier, else name)."""
    ident = getattr(socket, 'identifier', None)
    return ident if ident in OUTPUTS else socket.name


def _is_info(node, types=None) -> bool:
    return litnodes._type_identifier(node) in (groups.info_types() if types is None else types)


def reads_sets(node) -> bool:
    """A Shader Info node with an output linked that reads its sets. Linked
    counts, reachable or not from the Material Output: the key must never
    be narrower than what the parser may write (F3A-9, conservative)."""
    return any(o.is_linked for o in node.outputs if _output_name(o) in SET_OUTPUTS)


def _shader_trees(data):
    return [g for g in data.node_groups if getattr(g, 'bl_idname', 'ShaderNodeTree') == 'ShaderNodeTree']


def relevant_groups(data) -> list:
    """The shader node groups that hold a Shader Info node at any depth (a
    fixpoint over the groups, so a group that contains itself, which only
    corrupt data can have, cannot stop it). In memory only: never part of a
    signature."""
    trees = _shader_trees(data)
    types = groups.info_types()
    held = [g for g in trees if any(_is_info(n, types) for n in g.nodes)]
    grown = True
    while grown:
        grown = False
        for g in trees:
            if g not in held and any(n.type == 'GROUP' and n.node_tree is not None and n.node_tree in held
                                     for n in g.nodes):
                held.append(g)
                grown = True
    return held


# One result per export (the exporter's output object, as groups.current)
_relevant = [None, None]


def info_groups(data=None) -> list:
    """relevant_groups of this export, computed once per export."""
    if data is not None:
        return relevant_groups(data)
    key = groups._export_key()
    if _relevant[0] is not key or _relevant[1] is None or key is None:
        import bpy
        _relevant[0], _relevant[1] = key, relevant_groups(bpy.data)
    return _relevant[1]


def group_entries(material, data=None) -> list:
    """[(path, value)], sorted by path, for each Shader Info instance of the
    material (its tree and, at any depth, the node groups that hold one)
    with a set-reading output linked. path: the node names from the
    material's tree down to the node (structural, so same-named groups,
    repeated instances and nesting each get their own entry); value: 'all'
    for an instance whose sets leave out no exported light (the ungrouped
    call), else its light and shadow sets as eight signed integers, from
    node_sets, as the parser writes them. Groups without a Shader Info node
    are never walked, so materials without one cost one scan of their own
    tree; there is no depth limit (an explicit stack, not recursion)."""
    tree = getattr(material, 'node_tree', None) if material is not None else None
    if tree is None:
        return []
    relevant = info_groups(data)
    types = groups.info_types()
    out = []
    stack = [(tree, (), ())]
    while stack:
        tree, prefix, on_path = stack.pop()
        for node in tree.nodes:
            if node.type == 'GROUP':
                sub = node.node_tree
                if sub is None or sub not in relevant:
                    continue
                if any(sub == t for t in on_path):
                    raise RuntimeError(f'node group "{sub.name}" contains itself and holds a Shader Info node '
                                       f'(material "{material.name}")')
                stack.append((sub, prefix + (node.name,), on_path + (sub,)))
            elif _is_info(node, types) and reads_sets(node):
                ls, ss, unlit, unshadowed = node_sets(node, material)
                value = [int(b) for b in ls] + [int(b) for b in ss] if (unlit or unshadowed) else 'all'
                out.append((list(prefix) + [node.name], value))
    out.sort(key=lambda e: e[0])
    return out


def key_of(entries) -> str:
    """'' when every instance is ungrouped (or there is none), else the
    prefix and the SHA-256 of the entries' canonical JSON."""
    if all(v == 'all' for _, v in entries):
        return ''
    blob = json.dumps([[p, v] for p, v in entries], separators=(',', ':'), ensure_ascii=True)
    return KEY_PREFIX + hashlib.sha256(blob.encode('ascii')).hexdigest()


def group_signature(material) -> str:
    """Hook 'material_signature' (SDK patch 0018): appended last to the
    material's signatures."""
    return key_of(group_entries(material))


def stored_group_key(signature) -> str:
    """The key at the end of a stored signature (either format), or ''."""
    if not signature or len(signature) < KEY_LENGTH:
        return ''
    tail = signature[-KEY_LENGTH:]
    digits = tail[len(KEY_PREFIX):]
    if tail.startswith(KEY_PREFIX) and all(c in '0123456789abcdef' for c in digits):
        return tail
    return ''


def group_recache(material) -> bool:
    """Hook 'material_recache' (SDK patch 0018, F3A-8): True where the key
    stored with the material's signature differs from its key now, so
    Batch Materials rebuilds it even with its cached flag set. False
    wherever neither has a key, so other materials keep their caching."""
    return group_signature(material) != stored_group_key(getattr(material, 'signature', ''))
