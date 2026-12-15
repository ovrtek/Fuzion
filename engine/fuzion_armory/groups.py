"""Goo Engine light groups for Fuzion (exporter side): Shader Info gate 2b,
decision D26 (docs/phase3/SHADER_INFO_PLAN.md section 14).

Goo's light-group script (goo_engine_light_groups.py, read for its behaviour,
not copied) keeps, on lights, materials and Shader Info nodes, named groups
(`light_groups.groups`, each material or node group with Ignore Shadows),
Use Default Group and, on materials and nodes, Ignore Default Group Shadows.
From them it writes four 32-bit integers per owner (`light_group_bits`; on
materials and nodes also `light_group_shadow_bits`), on file load, at the
start of every render and on each material or light edit. It numbers only
the names found on lights, in Python set order, which changes between
Blender sessions, and the bit each number gets differs between Goo builds
(SHADER_INFO_PLAN.md 1.4, 1.5). A light and an owner meet when their sets
share a bit; only that, never a bit position, matters at run time.

Fuzion therefore never shades with the stored bits. Every export derives
one canonical mapping (D26):

    names       the named groups of the light objects Armory exports (any
                scene with Export on), each once, sorted by Unicode code
                point; exported lights only, so an orphaned light block or
                a light in an unexported scene cannot move bit positions
    positions   sorted name i -> bit i (0..126), the default group -> bit
                127; bit b is 1 << (b % 32) in word b // 32 (the formula of
                the Goo Engine 4.4.3 build of the acceptance runs), so the
                default set is (0, 0, 0, -2147483648) as signed integers
    sets        a light's set: its names' bits, plus the default bit with
                Use Default Group on. A material's or node's light set: the
                same (names no exported light has get no bit, as in Goo);
                its shadow set leaves out names marked Ignore Shadows and,
                with Ignore Default Group Shadows on, the default bit
    > 127 names Goo's own rule, on the sorted order: the name at index 127
                shares the default bit, later names get none (warned; Goo's
                result then changes between sessions, so no parity)

Where Goo's named-group property does not exist (stock Blender) every owner
is in the default group only. Nothing here writes a property or calls Goo's
resync: the .blend is never changed (D26 requirement 6).

The stored bits are read only to warn when they share differently from the
named groups (D26 requirements 4 and 5), and for material light groups that
Goo applies to a material's own BSDF lighting, which Fuzion does not yet
(Phase 3 M3), m3_warnings reports the difference (D27).

Provenance: original Fuzion code; the rules were re-derived from the
behaviour of Goo Engine's script and shaders (read, not copied). See
docs/PROVENANCE.md.
"""
WORD_BITS = 32
DEFAULT_BIT = 127
MAX_NAMED = 127  # Goo numbers named groups 0..126; 127 is the default group's
DEFAULT_SET = (0, 0, 0, -2147483648)
EMPTY_SET = (0, 0, 0, 0)

# Shader nodes whose lighting Goo masks by the material's light groups: its
# BSDF closures (legacy EEVEE's closure light loop). Emission, Holdout,
# Transparent and Ray Portal are not lit.
LIT_CLOSURE_TYPES = frozenset({
    # 'DIFFUSE_BSDF': the same node's type name in the bpy 4.4.0 module (C7);
    # Goo Engine 4.4.3 and Blender 4.5 call it 'BSDF_DIFFUSE'
    'BSDF_DIFFUSE', 'DIFFUSE_BSDF', 'BSDF_GLOSSY', 'BSDF_GLASS', 'BSDF_TRANSLUCENT', 'BSDF_PRINCIPLED', 'BSDF_TOON',
    'BSDF_SHEEN', 'BSDF_VELVET', 'BSDF_REFRACTION', 'BSDF_ANISOTROPIC', 'BSDF_HAIR', 'BSDF_HAIR_PRINCIPLED',
    'BSDF_METALLIC', 'SUBSURFACE_SCATTERING', 'EEVEE_SPECULAR'})


def signed(word: int) -> int:
    word = int(word) & 0xFFFFFFFF
    return word - (1 << 32) if word & 0x80000000 else word


def set_of(bits) -> tuple:
    """Four signed 32-bit words with the given bit numbers (0..127) set."""
    words = [0, 0, 0, 0]
    for b in bits:
        words[b // WORD_BITS] |= 1 << (b % WORD_BITS)
    return tuple(signed(w) for w in words)


def meet(a, b) -> bool:
    """True when two sets share a bit (Goo's test)."""
    return any((int(x) & int(y)) & 0xFFFFFFFF for x, y in zip(a, b))


def halves(bits) -> list:
    """The eight exact 16-bit halves (low, high per word) of a set: the
    layout of fz_in_groups and of fuzion.Lights' group uniforms."""
    out = []
    for b in bits:
        w = int(b) & 0xFFFFFFFF
        out += [w & 0xFFFF, w >> 16]
    return out


def glsl_set(bits) -> tuple:
    """The two ivec4 constants (words 0-1, words 2-3) of a set."""
    h = halves(bits)
    return f'ivec4({h[0]}, {h[1]}, {h[2]}, {h[3]})', f'ivec4({h[4]}, {h[5]}, {h[6]}, {h[7]})'


def _groups(owner):
    return getattr(owner, 'light_groups', None) if owner is not None else None


def names_of(owner) -> list:
    lg = _groups(owner)
    return [str(g.name) for g in getattr(lg, 'groups', ())] if lg is not None else []


def stored_bits(owner, attr: str):
    """Goo's stored integers (signed), or None where the property does not exist."""
    v = getattr(owner, attr, None) if owner is not None else None
    if v is None:
        return None
    return tuple(signed(b) for b in v)


def exported_scenes(data=None) -> list:
    import bpy
    data = data or bpy.data
    return [s for s in data.scenes if getattr(s, 'arm_export', True)]


def exported_lights(data=None) -> list:
    """The light objects Armory exports (objects of scenes with Export on,
    with their own Export on), each once, by name."""
    seen = {}
    for s in exported_scenes(data):
        for o in s.collection.all_objects:
            if o.type == 'LIGHT' and o.data is not None and getattr(o, 'arm_export', True):
                seen[o.name] = o
    return [seen[n] for n in sorted(seen)]


class Mapping:
    """The canonical numbering of one export (module docstring)."""

    def __init__(self, names):
        self.names = tuple(sorted(set(names)))
        self.index = {}
        self.merged = []   # index 127: shares the default bit (Goo's rule)
        self.dropped = []  # index >= 128: no bit (Goo's rule)
        for i, n in enumerate(self.names):
            if i < MAX_NAMED:
                self.index[n] = i
            elif i == MAX_NAMED:
                self.index[n] = DEFAULT_BIT
                self.merged.append(n)
            else:
                self.dropped.append(n)

    def bits(self, names) -> set:
        return {self.index[n] for n in names if n in self.index}

    def light_set(self, light) -> tuple:
        """A light's canonical set (`light` is its light data block)."""
        lg = _groups(light)
        if lg is None:
            return DEFAULT_SET
        bits = self.bits(names_of(light))
        if getattr(lg, 'use_default', True):
            bits.add(DEFAULT_BIT)
        return set_of(bits)

    def owner_sets(self, owner) -> tuple:
        """(light set, shadow set) of a material or Shader Info node."""
        lg = _groups(owner)
        if lg is None:
            return DEFAULT_SET, DEFAULT_SET
        light, shadow = set(), set()
        for g in getattr(lg, 'groups', ()):
            b = self.index.get(str(g.name))
            if b is None:
                continue
            light.add(b)
            if not getattr(g, 'ignore_shadow', False):
                shadow.add(b)
        if getattr(lg, 'use_default', True):
            light.add(DEFAULT_BIT)
            if not getattr(lg, 'ignore_default_shadow', False):
                shadow.add(DEFAULT_BIT)
        return set_of(light), set_of(shadow)


def mapping_for(lights) -> Mapping:
    return Mapping(n for o in lights for n in names_of(o.data))


# One mapping per export (the exporter's output object, as shader_info._once)
_cache = [None, None]


def _export_key():
    try:
        import arm.exporter
        return getattr(arm.exporter, 'current_output', None)
    except Exception:  # noqa: BLE001 - outside an export (tests)
        return None


def current() -> tuple:
    """(mapping, {light object name: canonical set}) of this export."""
    key = _export_key()
    if _cache[0] is not key or _cache[1] is None or key is None:
        lights = exported_lights()
        m = mapping_for(lights)
        _cache[0], _cache[1] = key, (m, {o.name: m.light_set(o.data) for o in lights})
    return _cache[1]


def node_owner(node, material):
    """The owner whose groups a Shader Info node uses: itself with Use Own
    Light Groups on, else its material (Goo, node_shader_shader_info.cc)."""
    return node if getattr(node, 'use_own_light_groups', False) else material


def excluded_lights(light_sets: dict, light_set, shadow_set) -> tuple:
    """(lights sharing no light bit, lights sharing a light bit but no shadow
    bit) of a node's sets, by name."""
    unlit = sorted(n for n, s in light_sets.items() if not meet(s, light_set))
    unshadowed = sorted(n for n, s in light_sets.items() if meet(s, light_set) and not meet(s, shadow_set))
    return unlit, unshadowed


# --------------------------------------------------------------------------
# Project warnings: more than 127 names, stale stored bits (D26)
# --------------------------------------------------------------------------

def too_many_warning(mapping: Mapping, data=None):
    """Goo numbers at most 127 named groups (it counts the names on every
    light in the file); past that its own result changes between sessions."""
    import bpy
    data = data or bpy.data
    total = sorted({n for light in data.lights for n in names_of(light)})
    if len(total) <= MAX_NAMED and not mapping.merged:
        return None
    parts = [f'{len(total)} named light groups are on the lights of this file; Goo Engine numbers at most '
             f'{MAX_NAMED}, and which names it then merges with the default group or leaves out changes between '
             f'Blender sessions, so Shader Info cannot match Goo for them']
    if mapping.merged or mapping.dropped:
        parts.append('Fuzion applies the same rule to the names sorted by code point: '
                     + (f'"{mapping.merged[0]}" shares the default group' if mapping.merged else '')
                     + ('; ' if mapping.merged and mapping.dropped else '')
                     + (f'{len(mapping.dropped)} later names get no group ({", ".join(mapping.dropped[:8])}'
                        f'{", ..." if len(mapping.dropped) > 8 else ""})' if mapping.dropped else ''))
    return 'Fuzion: ' + '. '.join(parts)


def group_owners(data=None) -> list:
    """(label, owner) of every material with a Shader Info node and every
    Shader Info node with Use Own Light Groups on, in materials and node
    groups, in a fixed order."""
    import bpy
    from . import litnodes
    data = data or bpy.data
    out = []
    for mat in sorted((m for m in data.materials if m.users), key=lambda m: m.name):
        if litnodes._material_has(mat, info_types()):
            out.append((f'material "{mat.name}"', mat))
    trees = [(f'node group "{g.name}"', g) for g in sorted(data.node_groups, key=lambda g: g.name)]
    trees += [(f'material "{m.name}"', m.node_tree) for m in sorted(data.materials, key=lambda m: m.name)
              if m.users and m.node_tree is not None]
    for label, tree in trees:
        for node in sorted(tree.nodes, key=lambda n: n.name):
            if litnodes._type_identifier(node) in info_types() and getattr(node, 'use_own_light_groups', False):
                out.append((f'Shader Info node "{node.name}" of {label}', node))
    return out


def info_types() -> frozenset:
    """Shader Info's type identifiers (the node table's, and a test stand-in
    routed to the same parser)."""
    from . import litnodes
    return frozenset(t for t in litnodes.LIT_NODE_TYPES if t != 'SHADERTORGB')


def project_has_shader_info(data=None) -> bool:
    import bpy
    from . import litnodes
    data = data or bpy.data
    types = info_types()
    return any(litnodes._material_has(m, types) for m in data.materials if m.users)


def stale_warnings(mapping: Mapping, lights, owners) -> list:
    """Where the stored bits of an exported light and a group owner share a
    light or a shadow bit differently from their named groups (positions are
    not compared). One message per owner."""
    out = []
    for label, owner in owners:
        stored_l = stored_bits(owner, 'light_group_bits')
        stored_s = stored_bits(owner, 'light_group_shadow_bits')
        if stored_l is None or _groups(owner) is None:
            continue
        canon_l, canon_s = mapping.owner_sets(owner)
        diffs = []
        for o in lights:
            sl = stored_bits(o.data, 'light_group_bits')
            if sl is None or _groups(o.data) is None:
                continue
            cl = mapping.light_set(o.data)
            if meet(sl, stored_l) != meet(cl, canon_l):
                diffs.append(f'light "{o.name}" {"shares no light group" if meet(cl, canon_l) else "shares a light group"} '
                             f'in the stored bits but {"does" if meet(cl, canon_l) else "does not"} by name')
            elif stored_s is not None and meet(cl, canon_l) and meet(sl, stored_s) != meet(cl, canon_s):
                diffs.append(f'light "{o.name}" {"shares no shadow group" if meet(cl, canon_s) else "shares a shadow group"} '
                             f'in the stored bits but {"does" if meet(cl, canon_s) else "does not"} by name')
        if diffs:
            out.append(f'Fuzion: the stored light-group bits of {label} do not match the named groups ('
                       + '; '.join(diffs) + '). Goo Engine recomputes these bits from the named groups when the file '
                       'loads, before every render and when a material or light changes, and numbers the groups '
                       'differently in each Blender session, so this usually means the bits had not been re-synced '
                       'yet, not that the project is set up wrongly. Fuzion uses the named groups, which is what Goo '
                       'renders (D26)')
    return out


def stored_record(lights, owners) -> dict:
    """The stored bits Fuzion read, for the export log (D26 checks)."""
    rec = {'lights': {}, 'owners': {}}
    for o in lights:
        b = stored_bits(o.data, 'light_group_bits')
        if b is not None:
            rec['lights'][o.name] = list(b)
    for label, owner in owners:
        b = stored_bits(owner, 'light_group_bits')
        if b is not None:
            rec['owners'][label] = [list(b), list(stored_bits(owner, 'light_group_shadow_bits') or ())]
    return rec


def first_scene_with_lights(data=None):
    for s in exported_scenes(data):
        if any(o.type == 'LIGHT' and getattr(o, 'arm_export', True) for o in s.collection.all_objects):
            return s
    return None


def project_warnings(data=None) -> tuple:
    """(messages, stored record) for the whole project: more than 127 named
    groups, and stale stored bits of Shader Info owners. Empty without a
    Shader Info node or without Goo's named-group property."""
    lights = exported_lights(data)
    owners = group_owners(data)
    if not owners:
        return [], None
    mapping = mapping_for(lights)
    msgs = []
    many = too_many_warning(mapping, data)
    if many:
        msgs.append(many)
    msgs += stale_warnings(mapping, lights, owners)
    return msgs, stored_record(lights, owners)


# --------------------------------------------------------------------------
# M3: material light groups on a material's own BSDF lighting (D27)
# --------------------------------------------------------------------------

def lights_on(scene) -> list:
    """The scene's exported lights that light anything (as
    lights.scene_light_warnings counts them), by name."""
    out = [o for o in scene.collection.all_objects if o.type == 'LIGHT' and o.data is not None
           and getattr(o, 'arm_export', True) and not o.hide_render and o.data.energy != 0.0
           and any(c != 0.0 for c in o.data.color)]
    return sorted(out, key=lambda o: o.name)


def scene_materials(scene) -> list:
    out, seen = [], set()
    for o in sorted(scene.collection.all_objects, key=lambda o: o.name):
        for slot in getattr(o, 'material_slots', ()):
            m = getattr(slot, 'material', None)
            if m is not None and m.name not in seen:
                seen.add(m.name)
                out.append(m)
    return sorted(out, key=lambda m: m.name)


def m3_warnings(scene, shadows: bool) -> list:
    """D27: one message per material of `scene` whose BSDF lighting (reached
    from its active output) Goo would mask by light groups differently from
    Fuzion, which lights every material with every light: the lights it
    shares no light group with (Goo does not light it with them) and, when
    the project draws shadows, the shadow-casting lights it shares a light
    group but no shadow group with (Goo lights it with them without their
    shadows). Nothing when every light meets every material; informational
    only, nothing exported changes."""
    from . import litnodes
    lights = lights_on(scene)
    if not lights:
        return []
    mats = [m for m in scene_materials(scene) if litnodes._material_has(m, LIT_CLOSURE_TYPES)]
    if not mats:
        return []
    if not any(_groups(o.data) is not None for o in lights) and not any(_groups(m) is not None for m in mats):
        return []
    mapping = mapping_for(exported_lights())
    out = []
    for mat in mats:
        mine, shadow = mapping.owner_sets(mat)
        unlit, unshadowed = [], []
        for o in lights:
            s = mapping.light_set(o.data)
            if not meet(s, mine):
                unlit.append(o.name)
            elif shadows and o.data.use_shadow and not meet(s, shadow):
                unshadowed.append(o.name)
        parts = []
        if unlit:
            parts.append(f'excluded lighting: it shares no light group with {_names(unlit)}, so Goo does not light '
                         f'it with {"them" if len(unlit) > 1 else "it"}, but Fuzion does')
        if unshadowed:
            parts.append(f'excluded shadows: it shares no shadow group with {_names(unshadowed)}, so Goo lights it '
                         f'with {"them" if len(unshadowed) > 1 else "it"} without {"their" if len(unshadowed) > 1 else "its"} '
                         f'shadows, but Fuzion draws them')
        if parts:
            out.append(f'Fuzion: material "{mat.name}" in scene "{scene.name}": ' + '; '.join(parts)
                       + '. Light groups on a material\'s own lighting are not implemented yet (Phase 3 M3); '
                       'Shader Info nodes follow them (D27, informational: nothing exported changes)')
    return out


def _names(names) -> str:
    return ', '.join(f'"{n}"' for n in names)
