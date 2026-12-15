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

Gate 2a implements Diffuse Shading, Cast Shadows, Ambient Lighting and the
Half-lambert factor, with every light counting (Goo's default light groups).
Until their own gates, and with an export warning naming the material and
node each time (D25):

    Self Shadows         gives 1.0 (no shadow): gate 2c
    light groups         non-default groups on the node, its material or a
                         light, and Use Own Light Groups, are not applied:
                         every light counts. Gate 2b
    Shadow ID            a material with Goo's Shadow ID option on: Cast
                         Shadows keeps the shadow the object casts on itself,
                         which Goo leaves out. Phase 3 step 4 (D12)

The node's loop runs once per node and material, whichever of Diffuse
Shading, Cast Shadows and the Half-lambert factor are used: the first of them
parsed writes the call, the others read its results. Ambient Lighting is
written separately, so a node used only for it adds no light loop. Outside a
lit context (shadow-map and depth passes, vertex shaders) the outputs are
constants: no light, no shadow (1.0), no world light.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import re

import bpy

import arm.log as log
import arm.material.cycles as c
import arm.material.mat_state as mat_state

from .. import lighting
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
# Goo's DNA default of the four light-group integers (DNA_light_defaults.h,
# DNA_material_defaults.h, the Shader Info node's init), for lights,
# materials and Shader Info nodes alike. Read only when an owner has no named
# groups (group_settings): Goo's light-group script rewrites the stored bits
# from the named groups on load, render and edit, and the bit it writes for
# the default group depends on the build. The v4.4 release branch's script
# (745be868) writes (0, 0, 0, 1); the Goo Engine 4.4.3 build of the Windows
# acceptance runs wrote (0, 0, 0, -2147483648), bit 31 of the last integer
# read as a signed 32-bit value (docs/phase3/M2_STATUS.md 16.9).
DEFAULT_GROUPS = (0, 0, 0, 1)

# D25 warnings already given in this export (scene), so that a material
# parsed for several passes reports each case once
_warned = set()
_warned_export = [None]


def _bits(owner, attr: str):
    """Goo's four light-group integers of `owner` (unsigned), or None when
    the property does not exist (stock Blender)."""
    v = getattr(owner, attr, None)
    if v is None:
        return None
    return tuple(int(b) & 0xFFFFFFFF for b in v)


def group_settings(owner, shadow: bool = True) -> list:
    """Descriptions of `owner`'s light-group settings that differ from Goo's
    default group; empty when it is in the default group only. `shadow`:
    also the shadow groups (materials and Shader Info nodes; lights have
    none).

    Goo's named groups (goo_engine_light_groups.py's light_groups) decide
    when the owner has them: Goo derives the stored bits from them, in an
    encoding that differs between builds (DEFAULT_GROUPS), so the bits are
    not read then. Default membership is: no named group, Use Default Light
    Group on and, for shadows, Ignore Default Light Group Shadows off. Only
    an owner without named groups (no light-group script) is judged by its
    bits, against Goo's DNA default; any other value is reported."""
    out = []
    lg = getattr(owner, 'light_groups', None)
    if lg is not None:
        names = sorted(str(g.name) for g in getattr(lg, 'groups', ()))
        if names:
            out.append('named groups ' + ', '.join(f'"{n}"' for n in names))
        if not getattr(lg, 'use_default', True):
            out.append('Use Default Light Group off')
        if shadow and getattr(lg, 'ignore_default_shadow', False):
            out.append('Ignore Default Light Group Shadows on')
        return out
    attrs = (('light_group_bits', 'light group bits'),)
    if shadow:
        attrs += (('light_group_shadow_bits', 'shadow group bits'),)
    for attr, label in attrs:
        bits = _bits(owner, attr)
        if bits is not None and bits != DEFAULT_GROUPS:
            out.append(f'{label} {tuple(b - (1 << 32) if b & 0x80000000 else b for b in bits)}')
    return out


def light_group_report(node, material) -> list:
    """What gate 2a does not apply for this node: its own groups (Use Own
    Light Groups), else its material's, and every light object in the file
    whose groups are not Goo's default (group_settings). Empty when nothing
    differs."""
    parts = []
    if getattr(node, 'use_own_light_groups', False):
        # The node's own groups replace the material's; in the default group
        # only, they light it as Goo's default does
        own = group_settings(node)
        if own:
            parts.append(f'Use Own Light Groups on ({"; ".join(own)})')
    elif material is not None:
        mine = group_settings(material)
        if mine:
            parts.append(f'material groups: {"; ".join(mine)}')
    lights = []
    for obj in sorted((o for o in bpy.data.objects if o.type == 'LIGHT' and o.data is not None),
                      key=lambda o: o.name):
        theirs = group_settings(obj.data, shadow=False)
        if theirs:
            lights.append(f'light "{obj.name}" ({"; ".join(theirs)})')
    if lights:
        parts.append(', '.join(lights))
    return parts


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


def _warn_groups(material, node) -> None:
    if not _once(('groups', getattr(material, 'name', None), node.name)):
        return
    parts = light_group_report(node, material)
    if parts:
        log.warn(f'{_where(material, node)}: light groups are not implemented yet (Shader Info gate 2b, D25); '
                 f'every light counts in Diffuse Shading, Cast Shadows and the Half-lambert factor, as in Goo\'s '
                 f'default group, so they can differ from Goo. Not applied: {"; ".join(parts)}')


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

    _warn_groups(material, node)
    if name == 'Cast Shadows':
        _warn_shadow_id(material, node)
    if var + '_loop' not in state.parsed:
        state.parsed.add(var + '_loop')
        lighting.add_shader_info(frag)
        pos = c.parse_vector_input(node.inputs[0]) if node.inputs[0].is_linked else 'wposition'
        frag.write(f'vec3 {var}_diff; float {var}_cast; float {var}_hl;')
        frag.write(f'fz_shader_info({pos}, {var}_n, {var}_diff, {var}_cast, {var}_hl);')
    return f'{var}_{suffix}'
