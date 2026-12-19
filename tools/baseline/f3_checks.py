"""F3-A acceptance checks run inside the harness (docs/phase3/F3_A_DESIGN.md
section 6): the light-group key in Armory's material signature (SDK patch
0018, engine nodes/shader_info.py group_signature and group_recache).

The harness (fuzion_baseline.py) calls setup() with its own namespace, then:

  build_scene(phase)            the scene of an f3_* phase (main())
  before_main_export(phase)     the clean-start controls unregister hooks
                                before the first export of their process
  after_main_export(phase, build_dir)
                                the phase's sub-runs, each in its own new
                                project folder under <out>/<phase>/f3/
  record_signatures()           A8: every material's stored signature after
                                the main export, in every phase
  key_consistency(build_dir)    A11b: every Shader Info instance written into
                                a shader against the key's entries, the
                                independent oracle and the decoded constants,
                                in every phase

Phases (run_tests.F3_PHASES; all export only):
  f3_cache          A1 (previous SDK) / A2 (this SDK), A6, A7
  f3_control        A3: this SDK with both hooks unregistered before the
                    first export
  f3_changes_json   A4, JSON scene data
  f3_changes_binary A4, binary (ArmPack) scene data
  f3_live           A5: live-patch emulation (export_scene, no export_data)
  f3_batch_fresh    A10a: B-1, two materials with one layout, Batch Materials
  f3_batch_cached   A10b: B-2, cached Batch Materials
  f3_batch_control  A10b-ctl: material_signature on, material_recache off
  f3_batch_clean    A10c: Clean after the cached Batch Materials state
  f3_nested         A8's Goo-free material with deeply nested and repeated
                    node groups (also on the stock SDK)
  f3_perf_groups    A15 on the infogroups scene (Batch Materials off and on)
  f3_perf_goofree   A15 on a Goo-free scene

Three measurements per export step (section 6.1), reported separately:
  correctness   the set constants decoded from each material's written
                fragment shaders against an independent oracle (below) and,
                byte for byte, against a fresh export of the same state into
                an empty build folder
  changed       files whose SHA-256 differs from the previous export's
  written       files whose modification time moved from a fixed past time
                given to every file under compiled/ before the export

The oracle re-derives D26's canonical sets from the scene's declared group
names and flags (names of exported lights' groups sorted by code point,
name i -> bit i, index 127 shares the default bit 127, later names none;
bit b is 1 << (b % 32) in word b // 32) without importing
fuzion_armory.groups or fuzion_armory.nodes.shader_info, so a key computed
with the generator's own wrong calculation still fails here. It works on
Python sets of bit numbers, not on the engine's word arithmetic.

"Flags forced" means every material's arm_cached flag is set (True) or
cleared (False) at the exporter's entry, as an interactive session leaves
materials nobody edited (the D18 Toon cache check and
tools/investigations/f3_group_cache.py do the same). Sub-run scenes use
16 x 8 spheres instead of the parity scenes' 128 x 64 (the same radius and
centre, so the same bounds): meshes play no part in F3 and the build stays
small enough to export twice per step.

Provenance: original Fuzion test code; see docs/PROVENANCE.md.
"""
import hashlib
import json
import os
import re
import shutil
import statistics
import time

import c27_compare  # F3A-10 option (a): the cached-against-fresh comparison under C27

H = None  # the harness module's namespace (setup)

NEW_NAME = '!F3 first'    # '!' (U+0021) sorts before every group name the scenes use
SECOND_NAME = '!F3 second'
KEY_PREFIX = '|fzgroups:'
KEY_TAIL = re.compile(r'\|fzgroups:[0-9a-f]{64}$')
SENTINEL = 1_000_000_000 * 10 ** 9  # 2001-09-09: any rewrite moves the time on
SHADER_INFO_IDNAMES = ('ShaderNodeShaderInfo', 'FuzionTestShaderInfo')
DEFAULT_BIT = 127
G_CALL = re.compile(r'(?<!void )\bfz_shader_info_g\([^;]*?\b(fzinfo_\w+?)_n,\s*'
                    + r',\s*'.join([r'ivec4\(([-\d, ]+)\)'] * 4))
U_CALL = re.compile(r'(?<!void )\bfz_shader_info\([^;]*?\b(fzinfo_\w+?)_n,')
LIGHT_SPHERE = (16, 8)  # segments, rings of the sub-runs' spheres
DEEP_LEVELS = 72        # nesting of the deep Goo-free material (more than R2's withdrawn limit of 64)
DEEP_REPEAT = 12        # instances of one group side by side in it
PERF_RUNS = 5

F3_PHASES = ('f3_cache', 'f3_control', 'f3_changes_json', 'f3_changes_binary', 'f3_live', 'f3_batch_fresh',
             'f3_batch_cached', 'f3_batch_control', 'f3_batch_clean', 'f3_nested', 'f3_perf_groups',
             'f3_perf_goofree')
# Clean-start controls: hooks unregistered before the process's first export
CONTROL_UNREGISTER = {'f3_control': ('material_signature', 'material_recache'),
                      'f3_batch_control': ('material_recache',)}


def setup(ns):
    global H
    H = ns


def bpy():
    import bpy as b
    return b


# --------------------------------------------------------------------------
# The independent oracle (D26's rules from the declared names)
# --------------------------------------------------------------------------
def _lg(owner):
    return getattr(owner, 'light_groups', None) if owner is not None else None


def _names(owner):
    lg = _lg(owner)
    return [str(g.name) for g in lg.groups] if lg is not None else []


class Oracle:
    """Canonical sets of the current scene data, as Python sets of bits."""

    def __init__(self, data):
        seen = {}
        for s in data.scenes:
            if not getattr(s, 'arm_export', True):
                continue
            for o in s.collection.all_objects:
                if o.type == 'LIGHT' and o.data is not None and getattr(o, 'arm_export', True):
                    seen[o.name] = o
        self.lights = [seen[k] for k in sorted(seen)]
        names = sorted({n for o in self.lights for n in _names(o.data)})
        self.names = names
        self.bit = {}
        for i, n in enumerate(names):
            if i < DEFAULT_BIT:
                self.bit[n] = i
            elif i == DEFAULT_BIT:
                self.bit[n] = DEFAULT_BIT
        self.light_bits = {o.name: self._light(o.data) for o in self.lights}

    def _light(self, ld):
        lg = _lg(ld)
        if lg is None:
            return {DEFAULT_BIT}
        b = {self.bit[n] for n in _names(ld) if n in self.bit}
        if getattr(lg, 'use_default', True):
            b.add(DEFAULT_BIT)
        return b

    def owner(self, owner):
        lg = _lg(owner)
        if lg is None:
            return {DEFAULT_BIT}, {DEFAULT_BIT}
        light, shadow = set(), set()
        for g in lg.groups:
            n = str(g.name)
            if n in self.bit:
                light.add(self.bit[n])
                if not getattr(g, 'ignore_shadow', False):
                    shadow.add(self.bit[n])
        if getattr(lg, 'use_default', True):
            light.add(DEFAULT_BIT)
            if not getattr(lg, 'ignore_default_shadow', False):
                shadow.add(DEFAULT_BIT)
        return light, shadow

    def expect(self, node, material):
        """{'grouped', 'light', 'shadow', 'words'} of a Shader Info node."""
        owner = node if getattr(node, 'use_own_light_groups', False) else material
        ls, ss = self.owner(owner)
        grouped = any(not (lb & ls and lb & ss) for lb in self.light_bits.values())
        return {'grouped': grouped, 'light': halves(ls), 'shadow': halves(ss), 'words': words(ls) + words(ss),
                'owner': 'node' if owner is node else 'material'}


def words(bits):
    w = [0, 0, 0, 0]
    for b in bits:
        w[b // 32] |= 1 << (b % 32)
    return [x - (1 << 32) if x & 0x80000000 else x for x in w]


def halves(bits):
    out = []
    for x in words(bits):
        x &= 0xFFFFFFFF
        out += [x & 0xFFFF, x >> 16]
    return out


def words_to_halves(ws):
    out = []
    for x in ws:
        x = int(x) & 0xFFFFFFFF
        out += [x & 0xFFFF, x >> 16]
    return out


def is_info(node):
    return node.bl_idname in SHADER_INFO_IDNAMES


def instances(material, limit=4096):
    """{path tuple: node} of every Shader Info node in the material's tree
    and, at any depth, its node groups (every instance; linked or not)."""
    out = {}
    tree = getattr(material, 'node_tree', None)
    if tree is None:
        return out
    stack = [(tree, (), ())]
    while stack and len(out) <= limit:
        t, prefix, on_path = stack.pop()
        for n in t.nodes:
            if n.type == 'GROUP' and n.node_tree is not None:
                if any(n.node_tree == x for x in on_path) or len(on_path) > 400:
                    continue
                stack.append((n.node_tree, prefix + (n.name,), on_path + (n.node_tree,)))
            elif is_info(n):
                out[prefix + (n.name,)] = n
    return out


def reachable(material):
    """Paths of the nodes graph-reachable upstream from the material's
    output nodes, through node groups (a superset of what Armory parses)."""
    found = set()
    tree = getattr(material, 'node_tree', None)
    if tree is None:
        return found
    todo = [(tree, (), [n for n in tree.nodes if n.type == 'OUTPUT_MATERIAL'], 0)]
    while todo:
        t, prefix, starts, depth = todo.pop()
        stack, seen = list(starts), set()
        while stack:
            n = stack.pop()
            if n.name in seen:
                continue
            seen.add(n.name)
            found.add(prefix + (n.name,))
            if n.type == 'GROUP' and n.node_tree is not None and depth < 400:
                todo.append((n.node_tree, prefix + (n.name,),
                             [m for m in n.node_tree.nodes if m.type == 'GROUP_OUTPUT'], depth + 1))
            for i in n.inputs:
                for link in i.links:
                    stack.append(link.from_node)
    return found


def var_of(path):
    """The variable Armory names a Shader Info instance by (cycles.node_name:
    the enclosing group nodes' names in front, then safesrc)."""
    import arm.utils
    s = path[-1]
    for p in path[:-1]:
        s = p + '_' + s
    s = arm.utils.safesrc(s)
    if '__' in s:
        s = s.replace('_', '_x')
    return 'fzinfo_' + s


def decode(text):
    """{variable: {'grouped', 'light', 'shadow'}} of the shader's calls."""
    out = {}
    for m in G_CALL.finditer(text):
        v = [[int(x) for x in m.group(k).split(',')] for k in range(2, 6)]
        out[m.group(1)] = {'grouped': True, 'light': v[0] + v[1], 'shadow': v[2] + v[3]}
    for m in U_CALL.finditer(text):
        out.setdefault(m.group(1), {'grouped': False})
    return out


def engine():
    """fuzion_armory.nodes.shader_info where it has the F3-A key, else None."""
    try:
        from fuzion_armory.nodes import shader_info as si
    except ImportError:
        return None
    return si if hasattr(si, 'group_entries') else None


def stored_key(sig):
    m = KEY_TAIL.search(sig or '')
    return m.group(0) if m else ''


# --------------------------------------------------------------------------
# Build folders: inventories, written files, the materials' shaders
# --------------------------------------------------------------------------
def inventory(build):
    """{'Assets/...' or 'Shaders/...': sha256} under compiled/."""
    out = {}
    base = os.path.join(build, 'compiled')
    for sub in ('Assets', 'Shaders'):
        root = os.path.join(base, sub)
        for d, _, fs in os.walk(root):
            for f in fs:
                p = os.path.join(d, f)
                with open(p, 'rb') as fh:
                    out[os.path.relpath(p, base).replace(os.sep, '/')] = hashlib.sha256(fh.read()).hexdigest()
    return out


def stamp(build):
    base = os.path.join(build, 'compiled')
    for d, _, fs in os.walk(base):
        for f in fs:
            os.utime(os.path.join(d, f), ns=(SENTINEL, SENTINEL))


def written_files(build):
    out = []
    base = os.path.join(build, 'compiled')
    for d, _, fs in os.walk(base):
        for f in fs:
            p = os.path.join(d, f)
            if os.stat(p).st_mtime_ns != SENTINEL:
                out.append(os.path.relpath(p, base).replace(os.sep, '/'))
    return sorted(out)


def classify_written(glsl, inv, mats, prev):
    """For each .glsl file the export wrote: whose fragment shader it is,
    or, for C27 (diagnostic), whether its text equals another file's in the
    same build (an identical shader Armory did not merge) and whether its
    content changed."""
    frag_of, used_by = {}, {}
    for n, m in mats.items():
        for f in m['frags']:
            frag_of.setdefault(f'Shaders/{f}', []).append(n)
        for f in m.get('files') or []:
            used_by.setdefault(f'Shaders/{f}', []).append(n)
    prefixes = tuple(f"Shaders/{m['shader_data'].rsplit('_data.', 1)[0]}_" for m in mats.values()
                     if '_data.' in m['shader_data'])
    out = {}
    for g in glsl:
        twins = sorted(k for k, v in inv.items() if v == inv.get(g) and k != g and k.endswith('.glsl'))
        # a material shader file: one a material's shader data names, or one
        # named after a material's shader data (a file no data names any
        # more); anything else (compositor_pass, the render path's) is not
        out[g] = {'fragment_of': frag_of.get(g, []), 'used_by': used_by.get(g, []),
                  'material_shader': g in used_by or g.startswith(prefixes),
                  'identical_text_in': twins,
                  'content_changed': prev is not None and (prev or {}).get(g) != inv.get(g),
                  'new_file': prev is not None and g not in (prev or {})}
    return out


def scene_files(build):
    assets = os.path.join(build, 'compiled', 'Assets')
    if not os.path.isdir(assets):
        return []
    return sorted(f for f in os.listdir(assets) if f.endswith(('.json', '.arm'))
                  and os.path.isfile(os.path.join(assets, f)))


SHADER_STAGES = ('vertex_shader', 'fragment_shader', 'geometry_shader', 'tesscontrol_shader', 'tesseval_shader')


def material_shaders(build):
    """{material: {'shader_data': file, 'frags': [files]}} of every material
    entry of every exported scene file."""
    out = {}
    for f in scene_files(build):
        data = H['load_scene_data'](os.path.join(build, 'compiled', 'Assets', f))
        for m in (data.get('material_datas') or []) if isinstance(data, dict) else []:
            ref = str(m.get('shader', ''))
            sd_file = ref.split('/', 1)[0]
            if not sd_file.endswith(('.json', '.arm')):  # binary scene data names it without one
                sd_file = next((sd_file + e for e in ('.arm', '.json')
                                if os.path.isfile(os.path.join(build, 'compiled', 'Shaders', sd_file + e))),
                               sd_file + '.arm')
            rec = out.setdefault(m.get('name'), {'shader_data': sd_file, 'frags': [], 'files': [], 'scenes': []})
            rec['scenes'].append(f)
            path = os.path.join(build, 'compiled', 'Shaders', sd_file)
            if not rec['files'] and os.path.isfile(path):
                sd = H['load_scene_data'](path)
                for s in sd.get('shader_datas') or []:
                    for c in s.get('contexts') or []:
                        for stage in SHADER_STAGES:
                            fs = c.get(stage)
                            if fs and fs + '.glsl' not in rec['files']:
                                rec['files'].append(fs + '.glsl')
                            if stage == 'fragment_shader' and fs and fs + '.glsl' not in rec['frags']:
                                rec['frags'].append(fs + '.glsl')
    return out


def material_records(build, oracle=None, data=None):
    """Per exported material with a Shader Info node or call: its shaders,
    the decoded calls, the oracle's values, the key's entries (this SDK),
    correctness (every call equal to the oracle) and A11b's consistency."""
    data = data or bpy().data
    oracle = oracle or Oracle(data)
    si = engine()
    shaders = material_shaders(build)
    out = {}
    for name in sorted(n for n in shaders if n):
        mat = data.materials.get(name)
        if mat is None:
            continue
        inst = instances(mat)
        calls, texts = {}, {}
        for f in shaders[name]['frags']:
            p = os.path.join(build, 'compiled', 'Shaders', f)
            if os.path.isfile(p):
                with open(p, encoding='utf-8', errors='replace') as fh:
                    text = fh.read()
                texts[f] = hashlib.sha256(text.encode('utf-8')).hexdigest()
                for v, d in decode(text).items():
                    calls.setdefault(v, d)
        if not inst and not calls:
            continue
        by_var = {}
        for path in inst:
            by_var.setdefault(var_of(path), []).append(path)
        expected = {'/'.join(p): oracle.expect(n, mat) for p, n in inst.items()}
        problems = []
        for v, d in sorted(calls.items()):
            paths = by_var.get(v) or []
            if len(paths) != 1:
                problems.append(f'call {v}: {"no" if not paths else "several"} Shader Info instance(s) named so')
                continue
            e = expected['/'.join(paths[0])]
            if d['grouped'] != e['grouped']:
                problems.append(f'call {v}: {"grouped" if d["grouped"] else "ungrouped"} call, oracle '
                                f'{"grouped" if e["grouped"] else "ungrouped"}')
            elif d['grouped'] and (d['light'] != e['light'] or d['shadow'] != e['shadow']):
                problems.append(f'call {v}: constants {d["light"]}/{d["shadow"]}, oracle {e["light"]}/{e["shadow"]}')
        rec = {'shader_data': shaders[name]['shader_data'], 'frags': shaders[name]['frags'], 'frag_sha': texts,
               'calls': calls, 'oracle': expected, 'correct': not problems and bool(calls),
               'grouped_calls': sum(1 for d in calls.values() if d['grouped']), 'problems': problems,
               'signature_key': stored_key(mat.signature), 'flag': bool(mat.arm_cached)}
        if si is not None:
            rec['a11b'] = a11b(si, mat, inst, calls, expected, by_var)
        out[name] = rec
    return out


def a11b(si, mat, inst, calls, expected, by_var):
    """Key-to-shader consistency of one material (requirement 3)."""
    entries = si.group_entries(mat, data=bpy().data)
    key = si.group_signature(mat)
    ent = {'/'.join(p): v for p, v in entries}
    ent_var = {}
    for p, v in entries:
        ent_var.setdefault(var_of(p), []).append('/'.join(p))
    reach = reachable(mat)
    problems, conservative = [], []
    for v, d in sorted(calls.items()):
        paths = ent_var.get(v) or []
        if len(paths) != 1:
            problems.append(f'emitted {v}: {"missing from" if not paths else "ambiguous in"} the key\'s entries')
            continue
        val = ent[paths[0]]
        e = expected.get(paths[0])
        if d['grouped']:
            if val == 'all' or words_to_halves(val[:4]) != d['light'] or words_to_halves(val[4:]) != d['shadow']:
                problems.append(f'emitted {v}: entry {val} does not match the shader constants')
            elif e is None or val != e['words']:
                problems.append(f'emitted {v}: entry {val} does not match the oracle {e and e["words"]}')
        elif val != 'all':
            problems.append(f'emitted {v} ungrouped, entry {val}')
    emitted = {p for v in calls for p in ent_var.get(v, [])}
    for p in sorted(ent):
        if p in emitted:
            continue
        unreached = tuple(p.split('/')) not in reach
        conservative.append({'path': p, 'graph_unreachable': unreached, 'value': ent[p]})
        if not unreached:
            problems.append(f'entry {p} has no call in the shaders but is reachable from the Material Output')
    missing_nodes = sorted('/'.join(p) for p, n in inst.items()
                           if any(o.is_linked for o in n.outputs if o.name in si.SET_OUTPUTS
                                  or getattr(o, 'identifier', None) in si.SET_OUTPUTS)
                           and '/'.join(p) not in ent)
    if missing_nodes:
        problems.append(f'Shader Info instances with a linked set-reading output missing from the entries: '
                        f'{missing_nodes}')
    all_ungrouped = bool(entries) and all(v == 'all' for _, v in entries)
    if (all_ungrouped or not entries) and key != '':
        problems.append(f'no grouped instance but key {key!r}')
    if any(v != 'all' for _, v in entries) and not KEY_TAIL.fullmatch(key):
        problems.append(f'grouped instance(s) but key {key!r}')
    import arm.material.node_meta as nm
    stored_check = 'material_signature' in (getattr(nm, 'EXTENSION_HOOKS', None) or {})
    if stored_check and stored_key(mat.signature) != key:
        problems.append(f'stored signature ends with {stored_key(mat.signature)!r}, key {key!r}')
    return {'ok': not problems, 'problems': problems, 'entries': len(entries), 'key': key,
            'all_ungrouped': all_ungrouped, 'conservative': conservative,
            'stored_key_checked': stored_check}


# --------------------------------------------------------------------------
# Sub-run projects and export steps
# --------------------------------------------------------------------------
class Project:
    """A new project folder (the build folder follows the .blend)."""

    def __init__(self, name):
        self.name = name
        self.root = os.path.join(H['OUT'], 'f3', name)
        self.blend = os.path.join(self.root, 'project', 'f3.blend')
        if os.path.isdir(self.root):
            shutil.rmtree(self.root)
        self.use()

    def use(self):
        os.makedirs(os.path.dirname(self.blend), exist_ok=True)
        bpy().ops.wm.save_as_mainfile(filepath=self.blend)
        os.chdir(os.path.dirname(self.blend))  # the fresh export's folder may be removed next

    def build(self):
        import arm.utils
        return arm.utils.get_fp_build()

    def fresh(self, step):
        """Exports the current state into an empty build folder; returns
        its inventory and material records, then removes it."""
        path = os.path.join(self.root, 'fresh', step, 'f3.blend')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        bpy().ops.wm.save_as_mainfile(filepath=path)
        # A new project: no stored signature, flags clear (Batch Materials
        # would otherwise group by the incremental project's stored
        # signatures); the incremental project's state is put back after
        saved = {m.name: (m.signature, bool(m.arm_cached)) for m in bpy().data.materials}
        reset_project_state()
        try:
            with Forced(None):
                build = H['armory_export']()
            inv = inventory(build)
            snap = c27_compare.snapshot(build)
            mats = material_records(build)
            scenes = scene_files(build)
            sizes = {f: os.path.getsize(os.path.join(build, 'compiled', 'Assets', f)) for f in scenes}
            dims = scene_dimensions(build)
        finally:
            for m in bpy().data.materials:
                if m.name in saved:
                    m.signature, m.arm_cached = saved[m.name]
            self.use()
        if not os.environ.get('FUZION_F3_KEEP_FRESH'):  # kept for inspection only when asked
            shutil.rmtree(os.path.dirname(path), ignore_errors=True)
        return inv, mats, sizes, snap, dims


STATE = {'force': None, 'entry': None, 'check': None}


class Forced:
    def __init__(self, force):
        self.force = force

    def __enter__(self):
        self.prev = STATE['force']
        STATE['force'] = self.force

    def __exit__(self, *a):
        STATE['force'] = self.prev


class Wrappers:
    """export_scene: records every material's flag at the exporter's entry,
    then forces it (STATE['force']); get_signature: records each material's
    flag when Armory's signature check reaches it (A5). Hook timers (A15)."""

    def __enter__(self):
        import arm.exporter as ex
        self.ex = ex
        self.orig_export = ex.ArmoryExporter.__dict__['export_scene']
        self.orig_sig = ex.ArmoryExporter.__dict__['get_signature']
        orig_export, orig_sig = self.orig_export, self.orig_sig

        def export_scene(cls, *a, **k):
            mats = bpy().data.materials
            if STATE['entry'] is None:
                STATE['entry'] = {m.name: bool(m.arm_cached) for m in mats}
            if STATE['force'] is not None:
                for m in mats:
                    m.arm_cached = STATE['force']
            return orig_export.__func__(cls, *a, **k)

        def get_signature(self_, mat):
            if STATE['check'] is not None and mat is not None:
                STATE['check'].setdefault(mat.name, bool(mat.arm_cached))
            return orig_sig(self_, mat)
        ex.ArmoryExporter.export_scene = classmethod(export_scene)
        ex.ArmoryExporter.get_signature = get_signature
        return self

    def __exit__(self, *a):
        self.ex.ArmoryExporter.export_scene = self.orig_export
        self.ex.ArmoryExporter.get_signature = self.orig_sig


def live_export():
    """What live_patch.patch_export does before khamake: export_scene of the
    current scene, cache invalidation off, no export_data (so no bulk flag
    clearing)."""
    import arm.assets
    import arm.exporter as ex
    import arm.utils
    b = bpy()
    arm.assets.invalidate_enabled = False
    with arm.utils.WorkingDir(arm.utils.get_fp()):
        path = arm.utils.get_fp_build() + '/compiled/Assets/' + arm.utils.safestr(b.context.scene.name) + '.arm'
        ex.ArmoryExporter.export_scene(b.context, path, scene=b.context.scene)
    return arm.utils.get_fp_build()


def clean_export():
    """Armory's Clean, then an export (flags as Clean leaves them)."""
    import arm.make
    arm.make.clean()
    return H['armory_export']()


def run_step(proj, name, force=None, how='data', fresh=True, prev=None, scope=None, controls=False):
    """One export into the project's build folder, measured (section 6.1).
    prev: the previous step's inventory (for 'changed'). scope: a function
    restricting the fresh comparison to the files an export path writes
    (live patching: the current scene's file and its materials' files).
    controls: also run c27_compare's negative controls on this step's pair
    of exports (F3A-10 requirement 4)."""
    build = proj.build()
    if os.path.isdir(os.path.join(build, 'compiled')):
        stamp(build)
    STATE['entry'], STATE['check'] = None, {}
    rec = {'step': name, 'flags_forced': force, 'how': how}
    t0 = time.perf_counter()
    with Forced(force):
        if how == 'data':
            build = H['armory_export']()
        elif how == 'live':
            build = live_export()
        elif how == 'clean':
            build = clean_export()
    rec['seconds'] = round(time.perf_counter() - t0, 3)
    rec['flags_at_entry'], rec['flags_at_check'] = STATE['entry'], STATE['check']
    STATE['entry'], STATE['check'] = None, None
    inv = inventory(build)
    rec['written'] = written_files(build)
    if os.environ.get('FUZION_F3_KEEP_FRESH'):  # inspection only: a copy of each step's compiled folder
        shutil.copytree(os.path.join(build, 'compiled'), os.path.join(proj.root, 'steps', name), dirs_exist_ok=True)
    rec['changed'] = sorted(k for k in set(inv) | set(prev or {}) if (prev or {}).get(k) != inv.get(k)) \
        if prev is not None else None
    data = bpy().data
    rec['signatures_with_key'] = sorted(m.name for m in data.materials if KEY_PREFIX in (m.signature or ''))
    mats = material_records(build)
    rec['materials'] = mats
    shaders = [m for m in mats.values() if m['calls']]
    rec['info_materials'] = len(shaders)
    rec['correct'] = sum(1 for m in shaders if m['correct'])
    rec['stale'] = sorted(n for n, m in mats.items() if m['calls'] and not m['correct'])
    rec['scene_files'] = {f: os.path.getsize(os.path.join(build, 'compiled', 'Assets', f))
                          for f in scene_files(build)}
    material_glsl = {}
    for n, m in mats.items():
        material_glsl[n] = sorted(f'Shaders/{f}' for f in m['frags'])
    rec['frag_written'] = sorted(n for n, fs in material_glsl.items() if any(f in rec['written'] for f in fs))
    rec['frag_changed'] = (sorted(n for n, fs in material_glsl.items() if any(f in rec['changed'] for f in fs))
                           if rec['changed'] is not None else None)
    rec['glsl_written'] = sorted(f for f in rec['written'] if f.endswith('.glsl'))
    rec['glsl_written_classified'] = classify_written(rec['glsl_written'], inv, material_shaders(build), prev)
    if fresh:
        snap = c27_compare.snapshot(build)
        finv, fmats, fsizes, fsnap, fdims = proj.fresh(name)
        a, b = inv, finv
        scope_mats = None
        if scope is not None:
            keep = scope(build, mats)
            scope_mats = {n for n in mats if keep(f"Shaders/{mats[n]['shader_data']}")}
            a = {k: v for k, v in inv.items() if keep(k)}
            b = {k: v for k, v in finv.items() if keep(k)}
            rec['fresh_scope'] = sorted(k for k in set(a) | set(b))
        only_inc = sorted(set(a) - set(b))
        only_fresh = sorted(set(b) - set(a))
        differ = sorted(k for k in set(a) & set(b) if a[k] != b[k])
        empty = sorted(f for f, s in list(rec['scene_files'].items()) + list(fsizes.items()) if not s)
        expected_scene = expected_scene_file()
        missing_scene = [f for f in [expected_scene] if f and (f not in rec['scene_files'] or f not in fsizes)]
        rec['fresh'] = {'equal': not (only_inc or only_fresh or differ or empty or missing_scene),
                        'only_incremental': only_inc, 'only_fresh': only_fresh, 'differ': differ,
                        'empty_scene_files': empty, 'expected_scene_file': expected_scene,
                        'missing_scene_file': missing_scene, 'files': len(b),
                        'fresh_correct': sum(1 for m in fmats.values() if m['calls'] and m['correct']),
                        'fresh_stale': sorted(n for n, m in fmats.items() if m['calls'] and not m['correct']),
                        # correctness against the fresh export: every material's decoded calls equal
                        'constants_differ': sorted(n for n in set(mats) | set(fmats)
                                                   if (mats.get(n) or {}).get('calls')
                                                   != (fmats.get(n) or {}).get('calls')
                                                   and (scope_mats is None or n in scope_mats))}
        idims = scene_dimensions(build)
        if scope is not None:  # live patching rewrites the current scene's file only
            idims = {f: v for f, v in idims.items() if keep(f'Assets/{f}')}
            fdims = {f: v for f, v in fdims.items() if keep(f'Assets/{f}')}
        rec['fresh']['dimension_differences'] = dimension_differences(idims, fdims)
        # F3A-10 option (a): the same pair of exports compared by c27_compare
        # (raw bytes, recognised C27 kinds, shader content, unexpected). A
        # pass condition only for A4 and A6 (run_tests.py); recorded elsewhere.
        if scope is not None:
            snap = {k: v for k, v in snap.items() if keep(k)}
            fsnap = {k: v for k, v in fsnap.items() if keep(k)}
        rec['fresh']['c27'] = c27_compare.compare(snap, fsnap, written=rec['written'], previous=prev)
        if controls:
            rec['fresh']['c27_controls'] = c27_compare.negative_controls(snap, fsnap, rec['written'], prev)
    return rec, inv


def expected_scene_file():
    b = bpy()
    import arm.utils
    ext = '.arm' if b.data.worlds['Arm'].arm_minimize else '.json'
    return arm.utils.safestr(b.context.scene.name) + ext


def scene_dimensions(build):
    """{scene file: {object path: dimensions}} of every exported scene file
    (JSON or binary, decoded with the harness's reader)."""
    out = {}
    for f in scene_files(build):
        data = H['load_scene_data'](os.path.join(build, 'compiled', 'Assets', f))
        data = json.loads(json.dumps(data, default=list))
        objs = {}

        def walk(lst, prefix=''):
            for o in lst or []:
                if not isinstance(o, dict):
                    continue
                path = prefix + str(o.get('name'))
                if 'dimensions' in o:
                    objs[path] = o.get('dimensions')
                walk(o.get('children'), path + '/')
        walk(data.get('objects') if isinstance(data, dict) else None)
        out[f] = objs
    return out


def dimension_differences(inc, fresh):
    """Objects whose exported dimensions differ between the incremental and
    the fresh export (requirement 4: reported for investigation, never put
    down to C26 or exempted). Objects present in one export only are
    reported too."""
    out = []
    for f in sorted(set(inc) | set(fresh)):
        a, b = inc.get(f) or {}, fresh.get(f) or {}
        for o in sorted(set(a) | set(b)):
            if a.get(o) != b.get(o):
                out.append(f'{f}: {o}: incremental {a.get(o)}, fresh {b.get(o)}')
    return out


def lighten_spheres(scene):
    """Replaces the scene's high-resolution sphere meshes with 16 x 8 ones of
    the same radius (the harness's deterministic uv_sphere), keeping their
    materials."""
    b = bpy()
    done = []
    for o in sorted(scene.objects, key=lambda o: o.name):
        if o.type != 'MESH' or len(o.data.vertices) < 2000:
            continue
        me = o.data
        radius = max(abs(v.co.z) for v in me.vertices)
        tmp = H['uv_sphere'](o.name + '_f3', scene, radius, *LIGHT_SPHERE)
        new = tmp.data
        b.data.objects.remove(tmp)
        for m in me.materials:
            new.materials.append(m)
        o.data = new
        if me.users == 0:
            b.data.meshes.remove(me)
        done.append(o.name)
    return done


def prepare(scene=None):
    """Sub-run settings, once per process: probes off, cache on, Armory's
    cache invalidation off (setting properties must not delete the folders
    of an earlier project)."""
    import arm.assets
    arm.assets.invalidate_enabled = False
    b = bpy()
    wrd = b.data.worlds['Arm']
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.arm_irradiance = False
    rpdat.arm_radiance = False
    wrd.arm_cache_build = True
    return {'cache_build': True, 'lightened': lighten_spheres(scene or b.context.scene)}


def reset_project_state():
    """A newly created project's material state: no stored signature, flags
    clear (what a fresh .blend has before its first export)."""
    for m in bpy().data.materials:
        m.signature = ''
        m.arm_cached = False


# --------------------------------------------------------------------------
# Edits
# --------------------------------------------------------------------------
def light(name):
    return bpy().data.objects[name]


def first_light():
    return Oracle(bpy().data).lights[0]


def add_name(owner, name, ignore=False):
    g = owner.light_groups.groups.add()
    g.name = name
    if ignore:
        g.ignore_shadow = True


def remove_name(owner, name):
    gs = owner.light_groups.groups
    i = gs.find(name)
    if i >= 0:
        gs.remove(i)
    return i >= 0


def all_owners():
    """Every light data, material and Shader Info node (in materials and node
    groups) with light-group properties."""
    b = bpy()
    out = [ld for ld in b.data.lights if _lg(ld) is not None]
    out += [m for m in b.data.materials if _lg(m) is not None]
    trees = [m.node_tree for m in b.data.materials if m.node_tree is not None]
    trees += [g for g in b.data.node_groups if getattr(g, 'library', None) is None]
    for t in trees:
        out += [n for n in t.nodes if is_info(n) and _lg(n) is not None]
    return out


def rename_everywhere(old, new):
    n = 0
    for owner in all_owners():
        lg = _lg(owner)
        if getattr(getattr(owner, 'id_data', owner), 'library', None) is not None:
            continue
        for g in lg.groups:
            if str(g.name) == old:
                g.name = new
                n += 1
    return n


# --------------------------------------------------------------------------
# Fixtures
# --------------------------------------------------------------------------
def _new_info_node(nt, name='Shader Info'):
    idname, _kind = H['shader_info_node_type']()
    n = nt.nodes.new(idname)
    n.name = name
    return n


def _emission_out(nt, colour_socket=None, strength=1.0):
    out = nt.nodes.get('Material Output') or nt.nodes.new('ShaderNodeOutputMaterial')
    emis = nt.nodes.new('ShaderNodeEmission')
    if colour_socket is not None:
        nt.links.new(colour_socket, emis.inputs['Color'])
    emis.inputs['Strength'].default_value = strength
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    return emis


def _blank_material(name):
    b = bpy()
    mat = b.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL':
            nt.nodes.remove(n)
    return mat


def _info_group_tree(name, own=None):
    """A node group: Shader Info's Diffuse Shading to the group output."""
    b = bpy()
    g = b.data.node_groups.new(name, 'ShaderNodeTree')
    g.interface.new_socket('Colour', in_out='OUTPUT', socket_type='NodeSocketColor')
    gout = g.nodes.new('NodeGroupOutput')
    info = _new_info_node(g)
    if own is not None:
        info.use_own_light_groups = True
        H['apply_owner_groups'](info, own[0], own[1])
    g.links.new(info.outputs['Diffuse Shading'], gout.inputs[0])
    return g


def _wrap_tree(name, inner, node_name):
    """A node group holding one instance of `inner`, its output passed on."""
    b = bpy()
    g = b.data.node_groups.new(name, 'ShaderNodeTree')
    g.interface.new_socket('Colour', in_out='OUTPUT', socket_type='NodeSocketColor')
    gout = g.nodes.new('NodeGroupOutput')
    n = g.nodes.new('ShaderNodeGroup')
    n.node_tree = inner
    n.name = node_name
    g.links.new(n.outputs[0], gout.inputs[0])
    return g


def _group_node(nt, tree, name):
    n = nt.nodes.new('ShaderNodeGroup')
    n.node_tree = tree
    n.name = name
    return n


def _mix_add(nt, a, b):
    m = nt.nodes.new('ShaderNodeMix')
    m.data_type = 'RGBA'
    m.blend_type = 'ADD'
    m.inputs['Factor'].default_value = 1.0
    nt.links.new(a, m.inputs[6])
    nt.links.new(b, m.inputs[7])
    return m.outputs[2]


def place(name, material, loc, scene=None):
    o = H['cube'](name, scene or bpy().context.scene, 0.3, loc)
    o.data.materials.append(material)
    return o


def build_group_fixtures(scene):
    """A4's node-group cases (correction 3): nested, repeated, and a local and
    a linked node group of the same name; each on a small cube outside the
    parity view. Returns their record."""
    b = bpy()
    rec = {}
    # Nested: Outer > Inner > Shader Info with its own groups
    inner = _info_group_tree('F3_InnerG', own=(['g040'], False))
    outer = _wrap_tree('F3_OuterG', inner, 'Inner')
    mat = _blank_material('F3_Nested_Mat')
    nt = mat.node_tree
    _emission_out(nt, _group_node(nt, outer, 'Outer').outputs[0])
    H['apply_owner_groups'](mat, ['g080'], True)
    place('F3_Nested', mat, (4.0, 4.0, 0.2), scene)
    rec['nested'] = {'material': mat.name, 'paths': [['Outer', 'Inner', 'Shader Info']]}
    # Repeated: two instances of one group, the material's groups
    rep = _info_group_tree('F3_RepG')
    mat = _blank_material('F3_Repeat_Mat')
    nt = mat.node_tree
    a, c = _group_node(nt, rep, 'RepA'), _group_node(nt, rep, 'RepB')
    _emission_out(nt, _mix_add(nt, a.outputs[0], c.outputs[0]))
    H['apply_owner_groups'](mat, ['g080'], False)
    place('F3_Repeat', mat, (4.6, 4.0, 0.2), scene)
    rec['repeated'] = {'material': mat.name, 'paths': [['RepA', 'Shader Info'], ['RepB', 'Shader Info']]}
    # Local and linked node groups both named F3_Shared
    lib_path = os.path.join(H['OUT'], 'f3_library', 'f3_library.blend')
    os.makedirs(os.path.dirname(lib_path), exist_ok=True)
    tmp = _info_group_tree('F3_Shared')
    b.data.libraries.write(lib_path, {tmp}, fake_user=True)
    b.data.node_groups.remove(tmp)
    with b.data.libraries.load(lib_path, link=True, relative=False) as (src, dst):
        dst.node_groups = ['F3_Shared']
    linked = dst.node_groups[0]
    local = _info_group_tree('F3_Shared', own=(['g031'], False))
    mat = _blank_material('F3_Linked_Mat')
    nt = mat.node_tree
    _emission_out(nt, _mix_add(nt, _group_node(nt, local, 'Local').outputs[0],
                               _group_node(nt, linked, 'Linked').outputs[0]))
    H['apply_owner_groups'](mat, ['g040'], True)
    place('F3_Linked', mat, (5.2, 4.0, 0.2), scene)
    rec['linked'] = {'material': mat.name, 'library': os.path.basename(lib_path),
                     'local_tree': local.name, 'linked_tree': linked.name,
                     'linked_is_library_data': linked.library is not None,
                     'same_name': local.name == linked.name,
                     'paths': [['Local', 'Shader Info'], ['Linked', 'Shader Info']]}
    return rec


def deep_goo_free_material(name='F3_Deep_Mat', levels=DEEP_LEVELS, repeat=DEEP_REPEAT):
    """A Goo-free material using a chain of `levels` nested node groups (an RGB
    colour at the bottom) and one group instanced `repeat` times side by side
    (requirement 2: no depth limit, groups without Shader Info never walked)."""
    b = bpy()
    leaf = b.data.node_groups.new(f'{name}_L0', 'ShaderNodeTree')
    leaf.interface.new_socket('Colour', in_out='OUTPUT', socket_type='NodeSocketColor')
    rgb = leaf.nodes.new('ShaderNodeRGB')
    rgb.outputs[0].default_value = (0.3, 0.5, 0.7, 1.0)
    leaf.links.new(rgb.outputs[0], leaf.nodes.new('NodeGroupOutput').inputs[0])
    tree = leaf
    for i in range(1, levels):
        tree = _wrap_tree(f'{name}_L{i}', tree, f'D{i}')
    mat = _blank_material(name)
    nt = mat.node_tree
    acc = _group_node(nt, tree, 'Deep').outputs[0]
    for k in range(repeat):
        acc = _mix_add(nt, acc, _group_node(nt, leaf, f'Rep{k:02d}').outputs[0])
    _emission_out(nt, acc, 0.5)
    return mat


def add_second_scene(light_name='F3_SecondLight', group='#second', export=False):
    """A second scene with one light in its own group (sorting before every
    name of the infogroups set), Export off unless asked."""
    b = bpy()
    s = b.data.scenes.new('F3Second')
    s.arm_export = export
    o = b.data.objects.new(light_name, b.data.lights.new(light_name, 'POINT'))
    s.collection.objects.link(o)
    o.location = (0.0, 0.0, 3.0)
    H['apply_owner_groups'](o.data, [group], True)
    cam = b.data.objects.new('F3SecondCamera', b.data.cameras.new('F3SecondCamera'))
    s.collection.objects.link(cam)
    s.camera = cam
    s.world = b.context.scene.world
    return s


def chain_layouts(materials):
    """Gives each material a distinct node layout (k Math ADD 0 nodes before
    its Emission's Strength, k = its index), so that no two share a Batch
    Materials signature: a fixture-isolation choice (A10b), not a production
    distinction."""
    for k, mat in enumerate(materials):
        nt = mat.node_tree
        emis = next(n for n in nt.nodes if n.type == 'EMISSION')
        sock = emis.inputs['Strength']
        value = sock.default_value
        src = None
        if sock.is_linked:
            src = sock.links[0].from_socket
        for _ in range(k):
            m = nt.nodes.new('ShaderNodeMath')
            m.operation = 'ADD'
            m.inputs[1].default_value = 0.0
            if src is not None:
                nt.links.new(src, m.inputs[0])
            else:
                m.inputs[0].default_value = value
            src = m.outputs[0]
        if src is not None:
            nt.links.new(src, sock)


def batch_signatures():
    """{material: Batch Materials signature} as mat_batch computes it now."""
    import arm.material.mat_batch as mb
    b = bpy()
    out = {}
    for mat in b.data.materials:
        users = [o for o in b.context.scene.objects if o.type == 'MESH' and mat.name in
                 [m.name for m in o.data.materials if m]]
        if users and mat.node_tree is not None:
            out[mat.name] = mb.get_signature(mat, users[0])
    return out


def shared_groups(sigs):
    by = {}
    for m, s in sigs.items():
        by.setdefault(s, []).append(m)
    return sorted(sorted(v) for v in by.values() if len(v) > 1)


def set_batch(on):
    bpy().data.worlds['Arm'].arm_batch_materials = bool(on)


# --------------------------------------------------------------------------
# Scenes of the f3_* phases (harness main())
# --------------------------------------------------------------------------
def build_scene(phase):
    b = bpy()
    rec = {'phase': phase}
    if phase in ('f3_cache', 'f3_control', 'f3_live', 'f3_perf_groups', 'f3_batch_cached', 'f3_batch_control',
                 'f3_batch_clean'):
        H['build_s2r_scene']('infogroups', 'forward')
        if phase == 'f3_live':
            rec['second_scene'] = add_second_scene().name
    elif phase in ('f3_changes_json', 'f3_changes_binary'):
        H['build_s2r_scene']('infogroups', 'forward')
        scene = b.context.scene
        rec['fixtures'] = build_group_fixtures(scene)
        deep = deep_goo_free_material()
        place('F3_Deep', deep, (5.8, 4.0, 0.2), scene)
        rec['deep_material'] = deep.name
        rec['second_scene'] = add_second_scene().name
        b.data.worlds['Arm'].arm_minimize = phase.endswith('binary')
    elif phase == 'f3_batch_fresh':
        build_b1_scene()
    elif phase == 'f3_nested':
        build_goo_free_scene(deep=True)
    elif phase == 'f3_perf_goofree':
        H['build_identity_scene']('points', 'forward')
    else:
        raise ValueError(phase)
    b.data.worlds['Arm'].arm_minimize = bool(b.data.worlds['Arm'].arm_minimize)
    rec['scene_data'] = 'binary' if b.data.worlds['Arm'].arm_minimize else 'json'
    H['REPORT']['f3'] = rec


def build_b1_scene():
    """B-1 (A10a): the infogroups lights and two materials with one node
    layout (Shader Info Diffuse Shading to Emission, the same strength) and
    different groups, on two spheres."""
    b = bpy()
    H['clear_startup_objects']()
    scene = b.context.scene
    scene.name = 'F3Batch'
    H['parity_camera'](scene)
    H['uniform_world'](scene, H['S2R_WORLD'])
    idname, kind = H['shader_info_node_type']()
    for name in H['INFO_GROUP_LIGHTS']:
        spec = H['S2R_LIGHTS'][name]
        o = H['link'](b.data.objects.new(name, b.data.lights.new(name, spec['kind'])), scene)
        o.data.color = spec['color']
        o.data.energy = spec['energy']
        o.data.use_shadow = False
        if spec['kind'] != 'SUN':
            o.location = spec['location']
        if 'rotation' in spec:
            o.rotation_euler = spec['rotation']
        names, use_default = H['INFO_GROUP_LIGHTS'][name]
        H['apply_owner_groups'](o.data, names, use_default)
    for i, (mname, groups) in enumerate((('F3_BatchA_Mat', (['g031'], False)),
                                         ('F3_BatchB_Mat', (['g080'], False)))):
        mat = _blank_material(mname)
        nt = mat.node_tree
        info = nt.nodes.new(idname)
        info.name = 'Shader Info'
        _emission_out(nt, info.outputs['Diffuse Shading'], 0.4)
        H['apply_owner_groups'](mat, groups[0], groups[1])
        o = H['uv_sphere'](f'F3_Batch{"AB"[i]}', scene, 0.4, *LIGHT_SPHERE, (-0.5 + i, 0.0, 0.4))
        o.data.materials.append(mat)
    import arm.utils
    arm.utils.check_default_props()
    wrd = b.data.worlds['Arm']
    wrd.arm_minimize = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    H['apply_probe_option'](rpdat)


def build_goo_free_scene(deep=True):
    b = bpy()
    H['clear_startup_objects']()
    scene = b.context.scene
    scene.name = 'F3Nested'
    cam = H['link'](b.data.objects.new('Camera', b.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -6.0, 3.0)
    cam.rotation_euler = (1.1, 0.0, 0.0)
    scene.camera = cam
    sun = H['link'](b.data.objects.new('Sun', b.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.5, 0.2, 0.0)
    mat = deep_goo_free_material()
    o = H['cube']('F3_Deep', scene, 1.0, (0.0, 0.0, 0.5))
    o.data.materials.append(mat)
    # Two Goo-free materials with one layout (identical vertex shaders): the
    # stock demonstration of C27 (sub_nested)
    o2 = H['cube']('F3_Plain', scene, 1.0, (1.5, 0.0, 0.5))
    o2.data.materials.append(H['principled_material']('F3_Plain_Mat', (0.6, 0.4, 0.2, 1.0)))
    o3 = H['cube']('F3_Plain2', scene, 1.0, (-1.5, 0.0, 0.5))
    o3.data.materials.append(H['principled_material']('F3_Plain2_Mat', (0.2, 0.4, 0.6, 1.0)))
    import arm.utils
    arm.utils.check_default_props()
    wrd = b.data.worlds['Arm']
    wrd.arm_minimize = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    H['apply_probe_option'](rpdat)
    H['REPORT']['f3_deep'] = {'material': mat.name, 'levels': DEEP_LEVELS, 'repeat': DEEP_REPEAT}


def before_main_export(phase):
    """The clean-start controls: hooks unregistered before this process's
    first export (A3, A10b-ctl), so no stored key can exist."""
    names = CONTROL_UNREGISTER.get(phase)
    if not names:
        return
    import arm.material.node_meta as nm
    hooks = getattr(nm, 'EXTENSION_HOOKS', None) or {}
    removed = [n for n in names if hooks.pop(n, None) is not None]
    reset_project_state()
    H['REPORT'].setdefault('f3', {})['unregistered_before_first_export'] = removed


# --------------------------------------------------------------------------
# A8 and A11b in every phase
# --------------------------------------------------------------------------
def record_signatures():
    b = bpy()
    si = engine()
    out = {}
    for m in sorted(b.data.materials, key=lambda m: m.name):
        if not m.signature:
            continue
        rec = {'signature': m.signature}
        if si is not None:
            rec['key'] = si.group_signature(m)
        out[m.name] = rec
    H['REPORT']['material_signatures'] = out


def key_consistency(build_dir):
    try:
        mats = material_records(build_dir)
    except Exception as e:  # noqa: BLE001 - recorded, checked by run_tests
        H['REPORT']['f3_key_consistency'] = {'error': f'{type(e).__name__}: {e}'}
        return
    summary = {'materials': len(mats), 'with_calls': sum(1 for m in mats.values() if m['calls']),
               'oracle_correct': sum(1 for m in mats.values() if m['calls'] and m['correct']),
               'oracle_problems': {n: m['problems'] for n, m in mats.items() if m['problems']},
               'engine': engine() is not None}
    if engine() is not None:
        summary['a11b_ok'] = sum(1 for m in mats.values() if m['a11b']['ok'])
        summary['a11b_problems'] = {n: m['a11b']['problems'] for n, m in mats.items() if not m['a11b']['ok']}
        summary['conservative'] = {n: m['a11b']['conservative'] for n, m in mats.items() if m['a11b']['conservative']}
        summary['all_ungrouped'] = sorted(n for n, m in mats.items() if m['a11b']['all_ungrouped'])
    summary['per_material'] = {n: {'calls': m['calls'], 'oracle': m['oracle'], 'correct': m['correct'],
                                   'a11b': m.get('a11b')} for n, m in mats.items()}
    H['REPORT']['f3_key_consistency'] = summary


# --------------------------------------------------------------------------
# The sub-runs
# --------------------------------------------------------------------------
def after_main_export(phase, build_dir):
    """Runs the phase's sub-runs; the main export's report entries stay as
    they were (warnings logged by the sub-runs are kept apart)."""
    rep = H['REPORT']
    n_warn, n_err = len(rep['warnings']), len(rep['errors'])
    rec = rep.setdefault('f3', {})
    rec['engine_key'] = engine() is not None
    import arm.material.node_meta as nm
    rec['sdk_hooks'] = {'extension_signature': hasattr(nm, 'extension_signature'),
                        'extension_recache': hasattr(nm, 'extension_recache'),
                        'registered': sorted(k for k in (getattr(nm, 'EXTENSION_HOOKS', None) or {})
                                             if k.startswith('material_'))}
    if engine() is not None:
        rec['engine_key_prefix'] = engine().KEY_PREFIX
    fn = SUBRUNS.get(phase)
    if fn is None:
        return
    t0 = time.perf_counter()
    try:
        with Wrappers():
            fn(rec)
        H['step']('F3 sub-runs', True, f'{phase}')
    except Exception:  # noqa: BLE001 - recorded, checked by run_tests
        import traceback
        rec['error'] = traceback.format_exc()
        H['step']('F3 sub-runs', False, rec['error'].strip().splitlines()[-1])
    finally:
        rec['seconds'] = round(time.perf_counter() - t0, 2)
        rec['subrun_warnings'] = rep['warnings'][n_warn:]
        rec['subrun_errors'] = rep['errors'][n_err:]
        del rep['warnings'][n_warn:]
        del rep['errors'][n_err:]


def shift(on, name=NEW_NAME, target=None):
    target = target or first_light()
    if on:
        if target.data.light_groups.groups.find(name) < 0:
            add_name(target.data, name)
    else:
        remove_name(target.data, name)
    return target.name


def steps_runner(proj):
    state = {'prev': None, 'steps': []}

    def go(name, force=None, how='data', fresh=True, scope=None, controls=False, **extra):
        values = oracle_keys()
        rec, inv = run_step(proj, name, force, how, fresh, state['prev'], scope, controls)
        rec.update(extra)
        # Fixture validity: the materials whose expected sets this step's edit changed
        rec['oracle_changed'] = (sorted(n for n in set(values) | set(state.get('values') or {})
                                        if values.get(n) != (state.get('values') or {}).get(n))
                                 if state.get('values') is not None else None)
        state['values'] = values
        state['prev'] = inv
        state['steps'].append(rec)
        return rec
    return go, state


def sub_cache(rec):
    """A1 (previous SDK) / A2 (this SDK) and A7: the F3 tool's steps, then
    the shift again and Armory's Clean (A1: Clean after a stale state)."""
    b = bpy()
    rec['prepare'] = prepare()
    proj = Project('cache')
    go, st = steps_runner(proj)
    target = first_light().name
    rec['cache'] = {'target_light': target, 'new_name': NEW_NAME, 'steps': st['steps']}
    go('fresh', None)
    go('again_cached', True)
    shift(True)
    go('shift_cached', True)
    go('shift_cleared', False, controls=True)  # C27-C: duplicates left from the cached steps
    shift(False)
    go('unshift_cached', True)
    shift(True)
    go('reshift_cached', True)
    go('clean', None, how='clean')
    shift(False)
    # A6: no unnecessary rewrites, and the conservative case (F3A-9)
    scene = b.context.scene
    unreached = _blank_material('F3_Unreached_Mat')
    nt = unreached.node_tree
    info = _new_info_node(nt)
    m = nt.nodes.new('ShaderNodeMath')  # fed by the loop output, read by nothing
    nt.links.new(info.outputs['Diffuse Shading'], m.inputs[0])
    _emission_out(nt, None, 0.3)
    H['apply_owner_groups'](unreached, ['g031'], False)
    place('F3_Unreached', unreached, (4.0, 4.0, 0.2), scene)
    ambient = _blank_material('F3_AmbientOnly_Mat')
    nt = ambient.node_tree
    info = _new_info_node(nt)
    _emission_out(nt, info.outputs['Ambient Lighting'], 0.3)
    H['apply_owner_groups'](ambient, ['g031'], False)
    place('F3_AmbientOnly', ambient, (4.6, 4.0, 0.2), scene)
    plain = H['principled_material']('F3_Unrelated_Mat', (0.5, 0.5, 0.5, 1.0))
    place('F3_Unrelated', plain, (5.2, 4.0, 0.2), scene)
    proj = Project('rewrites')
    go, st = steps_runner(proj)
    rec['rewrites'] = {'steps': st['steps'], 'conservative': unreached.name, 'control': ambient.name,
                       'unrelated': plain.name}
    go('fresh', None)
    go('again_cached', True, controls=True)
    # F3A-10 requirement 3: the same cached export twice more with no edit;
    # do the C27 duplicates stay as they are, or do more appear?
    go('again_cached_2', True)
    go('again_cached_3', True)
    rec['rewrites']['renamed'] = {'g031': 'g031x', 'owners': rename_everywhere('g031', 'g031x')}
    go('rename_order_kept', True)
    light('GrpPoint').data.energy *= 1.5
    light('GrpPoint').data.color = (0.9, 0.9, 1.0)
    light('GrpSpot').location = (0.4, -2.3, 3.1)
    go('light_edit_no_input', True)
    bsdf = plain.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (0.2, 0.6, 0.3, 1.0)
    go('unrelated_material_edit', True)
    shift(True)
    go('shift_cached', True)
    shift(False)


def sub_control(rec):
    """A3: this SDK, both hooks unregistered before the first export (the
    main export included), every signature reset and every flag cleared at
    the start, a new project and build folder; then A1's steps."""
    rec['prepare'] = prepare()
    reset_project_state()
    proj = Project('control')
    go, st = steps_runner(proj)
    rec['control'] = {'steps': st['steps']}
    go('fresh', None)
    go('again_cached', True)
    shift(True)
    go('shift_cached', True)
    go('clean', None, how='clean')
    shift(False)


def sub_changes(rec):
    """A4: each change case with flags forced, compared with a fresh export
    of the same state (JSON or binary scene data, as the phase's)."""
    b = bpy()
    rec['prepare'] = prepare()
    proj = Project('changes')
    go, st = steps_runner(proj)
    rec['changes'] = {'steps': st['steps']}
    second = b.data.scenes['F3Second']
    go('fresh', None)
    go('again_cached', True, controls=True)
    shift(True, target=light('GrpLost'))
    go('group_added', True)
    rename_everywhere('g031', 'g031x')
    go('group_renamed_order_kept', True)
    rename_everywhere('g080', '!!g080')
    go('group_renamed_order_changed', True)
    shift(False, target=light('GrpLost'))
    go('group_deleted', True)
    lost = light('GrpLost')
    ld = lost.data
    b.data.objects.remove(lost)
    b.data.lights.remove(ld)
    go('light_deleted', True)
    gp = light('GrpPoint').data
    remove_name(gp, 'g031x')
    add_name(gp, 'g040')
    go('light_moved_between_groups', True)
    sp = light('GrpSpot').data
    sp.light_groups.use_default = not sp.light_groups.use_default
    go('light_use_default_toggled', True)
    second.arm_export = True
    go('scene_export_toggled_on', True)
    sl = light('F3_SecondLight')
    second.collection.objects.unlink(sl)
    b.context.scene.collection.objects.link(sl)
    go('light_moved_between_scenes', True)
    own = b.data.materials['S2R_GrpOwnDiffuse_Mat'].node_tree.nodes['Shader Info']
    own.use_own_light_groups = not own.use_own_light_groups
    go('node_use_own_toggled', True)
    own_hl = b.data.materials['S2R_GrpOwnHL_Mat'].node_tree.nodes['Shader Info']
    add_name(own_hl, '#second')
    go('node_own_groups_changed', True)
    add_name(b.data.materials['S2R_GrpNamedCast_Mat'], '!!g080', ignore=True)
    go('material_groups_changed', True)
    # Grouped to ungrouped: every exported light's names and the default
    # group on the material, none ignoring shadows; then back
    flip = b.data.materials['S2R_GrpDefaultHL_Mat']
    before = [str(g.name) for g in flip.light_groups.groups]
    names = sorted({n for o in Oracle(b.data).lights for n in _names(o.data)})
    for n in names:
        if n not in before:
            add_name(flip, n)
    flip.light_groups.use_default = True
    go('grouped_to_ungrouped', True, flipped=flip.name)
    for n in names:
        if n not in before:
            remove_name(flip, n)
    go('ungrouped_to_grouped', True, flipped=flip.name)
    inner = b.data.node_groups['F3_InnerG'].nodes['Shader Info']
    add_name(inner, '#second')
    go('nested_instance_changed', True)
    rep = b.data.materials['F3_Repeat_Mat']
    rep.light_groups.use_default = True
    go('repeated_instances_changed', True)
    local = next(g for g in b.data.node_groups if g.name == 'F3_Shared' and g.library is None)
    add_name(local.nodes['Shader Info'], '!!g080')
    go('local_group_changed_beside_linked_same_name', True)


def scope_current_scene(build, mats):
    """Live patching re-exports the current scene only: its scene file and
    the files of the materials it uses (shader data and the shaders that
    data refers to)."""
    import arm.utils
    b = bpy()
    scene = arm.utils.safestr(b.context.scene.name)
    keep = {f'Assets/{scene}.json', f'Assets/{scene}.arm'}
    used = set()
    for o in b.context.scene.objects:
        if o.type == 'MESH':
            used |= {m.name for m in o.data.materials if m}
    for name in used:
        m = mats.get(name)
        sd = None
        if m is not None:
            sd = m['shader_data']
            keep |= {f'Shaders/{f}' for f in m['frags']}
        sd = sd or f'{arm.utils.safestr(name)}_data.json'
        keep.add(f'Shaders/{sd}')
        path = os.path.join(build, 'compiled', 'Shaders', sd)
        if os.path.isfile(path):
            data = H['load_scene_data'](path)
            for s in data.get('shader_datas') or []:
                for c in s.get('contexts') or []:
                    for k in ('vertex_shader', 'fragment_shader'):
                        if c.get(k):
                            keep.add(f'Shaders/{c[k]}.glsl')
    return lambda k: k in keep


def retained(step, keys_before, keys_after):
    """A5: did a grouped material whose expected sets changed keep its flag
    set up to Armory's check? Recorded at the exporter's entry and at the
    exporter's signature check. With Batch Materials on, the recheck
    (material_recache) runs between the two, before mat_batch.build's own
    check: a flag set at entry and clear at the signature check is the
    recheck at work, and counts as exercised; with it off (A10b-ctl) the
    flag stays set. Without Batch Materials only the signature check
    counts (R3 A5)."""
    changed = sorted(n for n in keys_after if keys_after.get(n) != keys_before.get(n))
    entry = step['flags_at_entry'] or {}
    check = step['flags_at_check'] or {}
    at_entry = sorted(n for n in changed if entry.get(n) is True)
    at_check = sorted(n for n in changed if check.get(n) is True)
    batch = bool(bpy().data.worlds['Arm'].arm_batch_materials)
    exercised = bool(at_check) or (batch and bool(at_entry))
    return {'key_changed': changed, 'flag_set_at_entry': at_entry, 'reached_check_with_flag_set': at_check,
            'batch_materials': batch, 'exercised': exercised,
            'note': None if exercised else 'retained-cache behaviour not exercised'}


def oracle_keys():
    """{material: the oracle's grouped values} (a stand-in for 'key changed'
    that does not depend on the engine)."""
    b = bpy()
    o = Oracle(b.data)
    out = {}
    for m in b.data.materials:
        inst = instances(m)
        if inst:
            out[m.name] = json.dumps(sorted(('/'.join(p), o.expect(n, m)['words'], o.expect(n, m)['grouped'])
                                            for p, n in inst.items()))
    return out


def sub_live(rec):
    """A5: live-patch emulation after each edit; flags not forced."""
    b = bpy()
    rec['prepare'] = prepare()
    proj = Project('live')
    go, st = steps_runner(proj)
    rec['live'] = {'steps': st['steps']}
    go('fresh', None)
    second = b.data.scenes['F3Second']
    for name, edit in (('live_light_group_change', lambda: shift(True, target=light('GrpLost'))),
                       ('live_light_deleted', lambda: _delete_light('GrpPoint2')),
                       ('live_scene_export_toggled', lambda: setattr(second, 'arm_export', True))):
        k0 = oracle_keys()
        edit()
        k1 = oracle_keys()
        step = go(name, None, how='live', scope=scope_current_scene)
        step['retained'] = retained(step, k0, k1)


def _delete_light(name):
    b = bpy()
    o = light(name)
    ld = o.data
    b.data.objects.remove(o)
    b.data.lights.remove(ld)


def sub_batch_fresh(rec):
    """A10a: Batch Materials on, a fresh export of the B-1 scene."""
    rec['prepare'] = prepare()
    set_batch(True)
    sigs = batch_signatures()
    rec['batch_signatures_shared'] = shared_groups(sigs)
    proj = Project('batch_fresh')
    go, st = steps_runner(proj)
    rec['batch_fresh'] = {'steps': st['steps']}
    step = go('fresh', None, fresh=False)
    build = proj.build()
    step['inventory'] = inventory(build)
    step['scene_material_refs'] = {}
    step['scene_without_refs'] = {}
    for f in scene_files(build):
        data = json.loads(json.dumps(H['load_scene_data'](os.path.join(build, 'compiled', 'Assets', f)),
                                     default=list))
        refs = {}
        for m in data.get('material_datas') or []:
            refs[m.get('name')] = m.get('shader')
            m['shader'] = ''
        step['scene_material_refs'][f] = refs
        step['scene_without_refs'][f] = hashlib.sha256(json.dumps(data, sort_keys=True).encode('utf-8')).hexdigest()
    set_batch(False)


def _batch_fixture(rec):
    b = bpy()
    rec['prepare'] = prepare()
    mats = sorted((m for m in b.data.materials if instances(m)), key=lambda m: m.name)
    rec['unmodified_batch_signatures_shared'] = shared_groups(batch_signatures())
    chain_layouts(mats)
    set_batch(True)
    sigs = batch_signatures()
    rec['batch_signatures_shared'] = shared_groups(sigs)
    rec['isolated'] = not rec['batch_signatures_shared']
    return mats


def _pre_edit(step, rec):
    ok = step['info_materials'] > 0 and step['correct'] == step['info_materials'] and rec['isolated']
    rec['pre_edit'] = {'correct': step['correct'], 'of': step['info_materials'], 'isolated': rec['isolated'],
                       'ok': ok}
    if not ok:
        rec['stopped'] = ('pre-edit state not 21 of 21 correct or materials share a batch signature: the '
                          'cached reproduction would be contaminated (requirement 1); later steps not run')
    return ok


def sub_batch_cached(rec, name='batch_cached'):
    """A10b (and A10b-ctl with material_recache unregistered): fresh, the
    pre-edit check, shift_cached (flags forced), the A5 light-group edit
    (live-patch emulation, flags not forced)."""
    _batch_fixture(rec)
    reset_project_state()
    proj = Project(name)
    go, st = steps_runner(proj)
    rec[name] = {'steps': st['steps']}
    step = go('fresh', None)
    if not _pre_edit(step, rec):
        return
    shift(True)
    go('shift_cached', True)
    k0 = oracle_keys()
    shift(True, name=SECOND_NAME, target=light('GrpPoint'))
    k1 = oracle_keys()
    step = go('live_light_group_change', None, how='live', scope=scope_current_scene)
    step['retained'] = retained(step, k0, k1)


def sub_batch_clean(rec):
    """A10c: the cached Batch Materials state of A10b, then Armory's Clean and
    an export."""
    _batch_fixture(rec)
    reset_project_state()
    proj = Project('batch_clean')
    go, st = steps_runner(proj)
    rec['batch_clean'] = {'steps': st['steps']}
    step = go('fresh', None)
    if not _pre_edit(step, rec):
        return
    shift(True)
    go('shift_cached', True)
    go('clean', None, how='clean')


def sub_nested(rec):
    """A8's deep Goo-free material: exported (the main export); its key ''
    and the time the key takes for it (this SDK). Then a Goo-free cached
    export compared with a fresh one, on every SDK (the stock SDK included):
    C27's demonstration without any Fuzion node."""
    b = bpy()
    rec['prepare'] = prepare()
    proj = Project('nested')
    go, st = steps_runner(proj)
    rec['goo_free_cache'] = {'steps': st['steps']}
    go('fresh', None)
    go('again_cached', True, controls=True)
    go('again_cleared', False)
    mat = b.data.materials['F3_Deep_Mat']
    si = engine()
    out = {'levels': DEEP_LEVELS, 'repeat': DEEP_REPEAT, 'signature': mat.signature}
    if si is not None:
        t0 = time.perf_counter()
        out['key'] = si.group_signature(mat)
        out['key_seconds'] = round(time.perf_counter() - t0, 6)
        out['relevant_groups'] = len(si.info_groups(b.data))
    rec['nested'] = out


def _timed_hooks():
    """Wraps the registered material hooks with timers (A15)."""
    import arm.material.node_meta as nm
    hooks = getattr(nm, 'EXTENSION_HOOKS', None) or {}
    acc = {}
    for name in ('material_signature', 'material_recache'):
        f = hooks.get(name)
        if f is None:
            continue
        acc[name] = [0.0, 0]

        def timed(*a, _f=f, _n=name):
            t = time.perf_counter()
            try:
                return _f(*a)
            finally:
                acc[_n][0] += time.perf_counter() - t
                acc[_n][1] += 1
        hooks[name] = timed
    return acc


def sub_perf(rec):
    """A15: export_data into one build folder (as Play), one warm-up and
    PERF_RUNS timed runs, Batch Materials off and (lit-node scene) on; hook
    time measured inside the hooks."""
    b = bpy()
    rec['prepare'] = prepare()
    acc = _timed_hooks()
    modes = [False, True] if rec['phase'] == 'f3_perf_groups' else [False]
    out = {}
    for batch in modes:
        set_batch(batch)
        proj = Project('perf_batch' if batch else 'perf')
        runs = []
        for i in range(PERF_RUNS + 1):
            for v in acc.values():
                v[0], v[1] = 0.0, 0
            for m in b.data.materials:  # every material rebuilt and written in every run
                m.arm_cached = False
            t0 = time.perf_counter()
            build = H['armory_export']()
            total = time.perf_counter() - t0
            if i:
                runs.append({'total': total, 'hooks': {k: {'seconds': v[0], 'calls': v[1]} for k, v in acc.items()}})
        # what the last run generated: with Batch Materials on, how many
        # shader data files the materials share (explains a time difference
        # that is not the hooks')
        shaders = material_shaders(build)
        glsl = [f for f in inventory(build) if f.endswith('.glsl')]
        out['batch_on' if batch else 'batch_off'] = {
            'runs': runs, 'total_median': statistics.median(r['total'] for r in runs),
            'hook_median': {k: statistics.median(r['hooks'][k]['seconds'] for r in runs) for k in acc},
            'hook_calls': {k: runs[-1]['hooks'][k]['calls'] for k in acc},
            'materials': len(b.data.materials),
            'shader_data_used': len({m['shader_data'] for m in shaders.values()}),
            'materials_exported': len(shaders), 'glsl_files': len(glsl)}
        shutil.rmtree(proj.root, ignore_errors=True)
    set_batch(False)
    rec['perf'] = out


SUBRUNS = {'f3_cache': sub_cache, 'f3_control': sub_control, 'f3_changes_json': sub_changes,
           'f3_changes_binary': sub_changes, 'f3_live': sub_live, 'f3_batch_fresh': sub_batch_fresh,
           'f3_batch_cached': sub_batch_cached,
           'f3_batch_control': lambda rec: sub_batch_cached(rec, 'batch_control'),
           'f3_batch_clean': sub_batch_clean, 'f3_nested': sub_nested, 'f3_perf_groups': sub_perf,
           'f3_perf_goofree': sub_perf}
