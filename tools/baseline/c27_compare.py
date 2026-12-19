"""Fuzion Engine - compare a cached Armory export with a fresh one under
F3-A decision F3A-10 option (a): candidate stock defect C27.

C27 (docs/phase3/F3_A_DESIGN.md 11.3): in a cached export, Armory's
vertex-shader merge (make_mesh / make_depth -> assets.vs_equal ->
Shader.is_equal) cannot match a shader it did not write in this export, so
a later material whose vertex shader is identical writes its own copy and
the materials after it name that copy. The texts are the same; the file
names and the extra files differ.

compare() keeps four results apart:

  raw              the byte-for-byte comparison of compiled/Assets and
                   compiled/Shaders, names and bytes. Never reported as
                   identical unless every file is.
  recognised       each raw difference shown to be one of the three C27
                   kinds below, with its evidence.
  shader_content   every (shader data file, shader data, context, stage)
                   reference resolves in both exports, and the file it names
                   has the same bytes in both.
  unexpected       every raw difference that is not a recognised C27 kind,
                   every empty file, every unresolved reference.

The three C27 kinds (each requires all of its conditions):

  C27-A  unmerged duplicate vertex shader: a Shaders/<M>_<C>.vert.glsl file
         only in the cached export; the context <C> of <M>_data names it
         (it is that material's own shader for that context); at every
         position the cached export names it, the fresh export names one
         other file, which is in both exports with the same bytes and whose
         bytes equal the duplicate's.
  C27-B  redirected vertex-shader reference: a Shaders/*_data.(json|arm)
         file in both exports whose bytes differ, where the only differing
         values are vertex_shader fields of contexts, each naming a C27-A
         duplicate in the cached export and the file with the same bytes in
         the fresh one; with those values replaced by the fresh export's,
         the file's bytes equal the fresh file's exactly.
  C27-C  orphaned duplicate vertex shader: a Shaders/<M>_<C>.vert.glsl file
         only in the cached export, named by no shader data, not written by
         this export, present with the same bytes in the export before (left
         by an earlier cached export), where <M>_data has a context <C> and
         the fresh export's vertex shader for it has the same bytes.

Anything else is unexpected: a fragment, geometry or tessellation shader,
scene data, any other asset or configuration file, any other shader-data
field. Pure Python (the standard library and armpack_read); no Blender.

Written for Fuzion; MIT, see docs/PROVENANCE.md.
"""
import hashlib
import json
import os
import re
import struct

import armpack_read

SCOPE = ('Assets', 'Shaders')
DATA = re.compile(r'^Shaders/([^/]+)_data\.(json|arm)$')
VERT = re.compile(r'^Shaders/([^/]+)\.vert\.glsl$')
STAGES = ('vertex_shader', 'fragment_shader', 'geometry_shader', 'tesscontrol_shader', 'tesseval_shader')
FIELD = 'vertex_shader'  # the only field C27 changes
KINDS = ('C27-A', 'C27-B', 'C27-C')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def snapshot(build):
    """{'Assets/...' or 'Shaders/...': bytes} of build/compiled."""
    out = {}
    base = os.path.join(build, 'compiled')
    for sub in SCOPE:
        for d, _, fs in os.walk(os.path.join(base, sub)):
            for f in fs:
                p = os.path.join(d, f)
                with open(p, 'rb') as fh:
                    out[os.path.relpath(p, base).replace(os.sep, '/')] = fh.read()
    return out


def _glsl(name):
    return f'Shaders/{name}.glsl'


def _load(rel, raw):
    if rel.endswith('.json'):
        return json.loads(raw.decode('utf-8'))
    return armpack_read.decode(raw)


def _pack_str(s):
    b = s.encode('utf-8')
    n = len(b)
    if n <= 31:
        return struct.pack('B', 0xA0 | n) + b
    if n <= 0xFF:
        return b'\xd9' + struct.pack('B', n) + b
    if n <= 0xFFFF:
        return b'\xda' + struct.pack('<H', n) + b
    return b'\xdb' + struct.pack('<I', n) + b


_JSON_FIELD = re.compile(rb'"vertex_shader"\s*:\s*"((?:[^"\\]|\\.)*)"')


def occurrences(rel, raw):
    """[(start, end, value)]: the vertex_shader values in the file's bytes,
    in order; [start, end) is the span a replacement value takes (the
    string's characters in JSON, the whole string token in ArmPack). value
    None: the key is not followed by a string."""
    if rel.endswith('.json'):
        return [(m.start(1), m.end(1), json.loads(b'"' + m.group(1) + b'"'))
                for m in _JSON_FIELD.finditer(raw)]
    key = _pack_str(FIELD)
    out = []
    i = raw.find(key)
    while i >= 0:
        j = i + len(key)
        h = raw[j] if j < len(raw) else None
        if h is not None and 0xA0 <= h <= 0xBF:
            n, s = h & 0x1F, j + 1
        elif h == 0xD9 and j + 2 <= len(raw):
            n, s = raw[j + 1], j + 2
        elif h == 0xDA and j + 3 <= len(raw):
            n, s = struct.unpack_from('<H', raw, j + 1)[0], j + 3
        elif h == 0xDB and j + 5 <= len(raw):
            n, s = struct.unpack_from('<I', raw, j + 1)[0], j + 5
        else:
            out.append((j, j, None))
            i = raw.find(key, j)
            continue
        try:
            v = raw[s:s + n].decode('utf-8')
        except UnicodeDecodeError:
            v = None
        out.append((j, s + n, v))
        i = raw.find(key, s + n)
    return out


def substitute(rel, raw, occ, values):
    """raw with each occurrence's value replaced by values[i]."""
    parts, last = [], 0
    for (s, e, _), v in zip(occ, values):
        parts.append(raw[last:s])
        parts.append(json.dumps(v)[1:-1].encode('utf-8') if rel.endswith('.json') else _pack_str(v))
        last = e
    parts.append(raw[last:])
    return b''.join(parts)


def references(files):
    """(refs, problems). refs: {(data file, shader data index, its name,
    context index, its name, stage): shader name} of every shader-data file;
    problems: [(file, text)] for files that cannot be read."""
    refs, problems = {}, []
    for rel in sorted(files):
        if not DATA.match(rel):
            continue
        try:
            data = _load(rel, files[rel])
        except Exception as e:  # noqa: BLE001 - recorded, never accepted
            problems.append((rel, f'cannot be read: {type(e).__name__}: {e}'))
            continue
        sds = data.get('shader_datas') if isinstance(data, dict) else None
        if sds is None and isinstance(data, dict) and isinstance(data.get('contexts'), list):
            sds = [data]  # a World's shader data: {'contexts': [...]} (make_world.py)
        if not isinstance(sds, list):
            problems.append((rel, 'neither shader_datas nor contexts'))
            continue
        for i, sd in enumerate(sds):
            for j, c in enumerate((sd or {}).get('contexts') or []):
                for st in STAGES:
                    if c.get(st):
                        refs[(rel, i, sd.get('name'), j, c.get('name'), st)] = c[st]
    return refs, problems


def _pos(p):
    return f'{p[0]} {p[2]}/{p[4]} {p[5]}'


def compare(inc, fresh, written=None, previous=None):
    """inc, fresh: {path: bytes} (snapshot()). written: the paths the cached
    export wrote (None: not known, so no C27-C). previous: {path: sha256}
    of the export before (None: none, so no C27-C)."""
    ish = {k: sha(v) for k, v in inc.items()}
    fsh = {k: sha(v) for k, v in fresh.items()}
    only_inc = sorted(set(inc) - set(fresh))
    only_fresh = sorted(set(fresh) - set(inc))
    differ = sorted(k for k in set(inc) & set(fresh) if ish[k] != fsh[k])
    raw = {'identical': not (only_inc or only_fresh or differ), 'files_cached': len(inc),
           'files_fresh': len(fresh), 'differ': differ, 'only_cached': only_inc, 'only_fresh': only_fresh}
    unexpected = []

    def bad(f, why):
        unexpected.append({'file': f, 'reason': why})

    irefs, iprob = references(inc)
    frefs, fprob = references(fresh)
    for f, why in iprob:
        bad(f, 'cached export: shader data ' + why)
    for f, why in fprob:
        bad(f, 'fresh export: shader data ' + why)

    # shader_content: every reference resolves; same positions, same bytes
    unresolved = sorted({f'cached {_pos(p)} -> {n}' for p, n in irefs.items() if _glsl(n) not in inc}
                        | {f'fresh {_pos(p)} -> {n}' for p, n in frefs.items() if _glsl(n) not in fresh})
    mismatch = []
    for p in sorted(set(irefs) | set(frefs), key=str):
        a, b = irefs.get(p), frefs.get(p)
        if a is None or b is None:
            mismatch.append(f'{_pos(p)}: only in the {"fresh" if a is None else "cached"} export')
        elif _glsl(a) in inc and _glsl(b) in fresh and ish[_glsl(a)] != fsh[_glsl(b)]:
            mismatch.append(f'{_pos(p)}: {a} (cached) and {b} (fresh) differ in content')
    content = {'equal': not unresolved and not mismatch and not iprob and not fprob,
               'references': len(irefs), 'unresolved': unresolved, 'mismatch': mismatch}
    for u in unresolved:
        bad(u.split(' ')[1], 'unresolved shader reference: ' + u)

    for k in sorted(inc):
        if not inc[k]:
            bad(k, 'empty file in the cached export')

    recognised = []
    a_files = {}
    by_name = {}
    for p, n in irefs.items():
        if p[5] == FIELD:
            by_name.setdefault(_glsl(n), []).append(p)

    def owner_ok(f, positions):
        """Named after its material and context: positions holds (M_data, C)
        naming f, f being Shaders/M_C.vert.glsl."""
        for p in positions:
            m = DATA.match(p[0])
            if m and f == f'Shaders/{m.group(1)}_{p[4]}.vert.glsl':
                return p
        return None

    # C27-A and C27-C: the extra files
    for k in only_inc:
        if not VERT.match(k):
            bad(k, 'only in the cached export, not a vertex shader (no C27 kind)')
            continue
        pos = by_name.get(k) or []
        if pos:  # C27-A
            own = owner_ok(k, pos)
            if own is None:
                bad(k, 'only in the cached export, named by shader data but not after the material and context '
                       'that use it: cannot be attributed to C27')
                continue
            originals, problems = set(), []
            for p in pos:
                fn = frefs.get(p)
                if fn is None:
                    problems.append(f'{_pos(p)} has no fresh counterpart')
                    continue
                g = _glsl(fn)
                if g == k or g not in fresh or g not in inc:
                    problems.append(f'{_pos(p)}: fresh names {fn}, not in both exports')
                elif fsh[g] != ish[k]:
                    problems.append(f'{_pos(p)}: fresh {fn} differs in content from {k}')
                elif ish[g] != fsh[g]:
                    problems.append(f'{_pos(p)}: the original {fn} differs between the exports')
                originals.add(g)
            if problems or len(originals) != 1:
                bad(k, 'only in the cached export, not a C27 duplicate: '
                       + ('; '.join(problems[:4]) or f'several originals {sorted(originals)}'))
                continue
            a_files[k] = originals.pop()
            recognised.append({'file': k, 'kind': 'C27-A', 'original': a_files[k], 'sha256': ish[k],
                               'owner': f'{own[0]} {own[4]}', 'named_by': len(pos),
                               'written_by_this_export': None if written is None else k in written})
        else:  # C27-C
            cands = [p for p in frefs if p[5] == FIELD and DATA.match(p[0])
                     and k == f'Shaders/{DATA.match(p[0]).group(1)}_{p[4]}.vert.glsl']
            orig = sorted({_glsl(frefs[p]) for p in cands})
            why = None
            if not cands:
                why = 'named by no shader data and named after no material context of the fresh export'
            elif len(orig) != 1 or orig[0] not in fresh or fsh[orig[0]] != ish[k]:
                why = f'no fresh vertex shader with the same bytes for its context (fresh names {orig})'
            elif orig[0] not in inc or ish[orig[0]] != fsh[orig[0]]:
                why = f'the original {orig[0]} is not the same in both exports'
            elif written is None or previous is None:
                why = 'cannot be shown to be left by an earlier export (no record of the export before)'
            elif k in written:
                why = 'written by this export, named by nothing'
            elif previous.get(k) != ish[k]:
                why = 'not in the export before with the same bytes'
            if why:
                bad(k, 'only in the cached export, not a C27 orphan: ' + why)
                continue
            recognised.append({'file': k, 'kind': 'C27-C', 'original': orig[0], 'sha256': ish[k],
                               'owner': f'{cands[0][0]} {cands[0][4]}', 'named_by': 0,
                               'written_by_this_export': False})

    # C27-B: shader data naming a duplicate; everything else in both must be equal
    for k in differ:
        if not DATA.match(k):
            kind = ('shader' if k.endswith('.glsl') else 'scene data' if k.startswith('Assets/')
                    else 'file')
            bad(k, f'{kind} differs in content (no C27 kind)')
            continue
        io, fo = occurrences(k, inc[k]), occurrences(k, fresh[k])
        ivals = [n for p, n in sorted(irefs.items(), key=lambda x: (x[0][1], x[0][3]))
                 if p[0] == k and p[5] == FIELD]
        fvals = [n for p, n in sorted(frefs.items(), key=lambda x: (x[0][1], x[0][3]))
                 if p[0] == k and p[5] == FIELD]
        if [v for _, _, v in io] != ivals or [v for _, _, v in fo] != fvals or len(io) != len(fo):
            bad(k, 'shader data differs and its vertex_shader fields cannot be located exactly')
            continue
        fields, problems = [], []
        for (_, _, a), (_, _, b) in zip(io, fo):
            if a == b:
                continue
            ga, gb = _glsl(a), _glsl(b)
            if a_files.get(ga) != gb:
                problems.append(f'vertex_shader {a} (cached) / {b} (fresh): not a recognised C27-A duplicate '
                                f'and its original')
            fields.append({'cached': a, 'fresh': b})
        if problems:
            bad(k, 'shader data differs: ' + '; '.join(problems[:4]))
            continue
        if not fields:
            bad(k, 'shader data differs outside its vertex_shader fields')
            continue
        if substitute(k, inc[k], io, [b for _, _, b in fo]) != fresh[k]:
            bad(k, 'shader data differs outside its vertex_shader fields (bytes not equal after the vertex_shader '
                   'values are replaced by the fresh ones)')
            continue
        recognised.append({'file': k, 'kind': 'C27-B', 'fields': fields,
                           'bytes_equal_after_substitution': True})

    for k in only_fresh:
        bad(k, 'missing from the cached export')

    covered = {r['file'] for r in recognised}
    uncovered = sorted((set(only_inc) | set(differ)) - covered)
    for k in uncovered:
        if not any(u['file'] == k for u in unexpected):
            bad(k, 'not covered by a C27 kind')
    counts = {kd: sum(1 for r in recognised if r['kind'] == kd) for kd in KINDS}
    no_unexpected = not unexpected
    return {'raw': raw, 'recognised': recognised, 'counts': counts, 'unexpected': unexpected,
            'shader_content': content, 'no_unexpected': no_unexpected,
            'equivalent': no_unexpected and content['equal'] and not only_fresh and not uncovered}


# --------------------------------------------------------------------------
# Negative controls on a real pair of exports
# --------------------------------------------------------------------------
def _first(files, pred):
    return next((k for k in sorted(files) if pred(k)), None)


def _flip_last(b):
    return b[:-1] + bytes([b[-1] ^ 0x01]) if b else b'\x00'


def _redirect(rel, raw, frm, to):
    occ = occurrences(rel, raw)
    return substitute(rel, raw, occ, [to if v == frm else v for _, _, v in occ])


def _set_compare_mode(rel, raw):
    """The first context's compare_mode value changed (same length)."""
    if rel.endswith('.json'):
        m = re.search(rb'"compare_mode"\s*:\s*"([^"]+)"', raw)
        if not m:
            return None
        v = m.group(1)
        return raw[:m.start(1)] + v[:-1] + (b'x' if v[-1:] != b'x' else b'y') + raw[m.end(1):]
    key = _pack_str('compare_mode')
    i = raw.find(key)
    if i < 0 or not (0xA0 <= raw[i + len(key)] <= 0xBF):
        return None
    j = i + len(key)
    n = raw[j] & 0x1F
    end = j + 1 + n
    last = raw[end - 1:end]
    return raw[:end - 1] + (b'x' if last != b'x' else b'y') + raw[end:]


_STALE = re.compile(rb'ivec4\((\d+)')


def negative_controls(inc, fresh, written=None, previous=None):
    """Mutations of the cached export that compare() must reject, and the
    unmutated pair it must accept (when it does). Returns [{'case',
    'applicable', 'expected', 'equivalent', 'ok', 'detail'}]."""
    base = compare(inc, fresh, written, previous)
    out = [{'case': 'unmutated', 'applicable': True, 'expected': 'equivalent',
            'equivalent': base['equivalent'], 'ok': base['equivalent'], 'detail': base['counts']}]
    dup = next((r['file'] for r in base['recognised'] if r['kind'] == 'C27-A'), None)
    orphan = next((r['file'] for r in base['recognised'] if r['kind'] == 'C27-C'), None)
    # a redirected shader data file other than a duplicate's own material's
    # (so the mutations below test the reference, not the attribution)
    owners = {r['owner'].split(' ')[0] for r in base['recognised'] if r['kind'] == 'C27-A'}
    bs = [r['file'] for r in base['recognised'] if r['kind'] == 'C27-B']
    redirected = next((f for f in bs if f not in owners), bs[0] if bs else None)
    any_dup = dup or orphan

    def case(name, mutate):
        try:
            files = mutate(dict(inc))
        except Exception as e:  # noqa: BLE001
            out.append({'case': name, 'applicable': False, 'detail': f'{type(e).__name__}: {e}'})
            return
        if files is None:
            out.append({'case': name, 'applicable': False, 'detail': 'nothing in this export to mutate'})
            return
        r = compare(files, fresh, written, previous)
        out.append({'case': name, 'applicable': True, 'expected': 'not equivalent', 'equivalent': r['equivalent'],
                    'ok': not r['equivalent'], 'detail': [u['reason'] for u in r['unexpected'][:3]]
                    + r['shader_content']['mismatch'][:2]})

    def m_dup_byte(f):
        if not any_dup:
            return None
        f[any_dup] = _flip_last(f[any_dup])
        return f

    def m_frag(f):
        k = _first(f, lambda x: x.endswith('.frag.glsl') and x in fresh and f[x] == fresh[x])
        if k is None:
            return None
        f[k] = _flip_last(f[k])
        return f

    def m_stale(f):
        k = _first(f, lambda x: x.endswith('.frag.glsl') and _STALE.search(f[x]) and x in fresh)
        if k is None:
            return None
        m = _STALE.search(f[k])
        n = int(m.group(1))
        f[k] = f[k][:m.start(1)] + str(n + 1 if n < 65535 else n - 1).encode() + f[k][m.end(1):]
        return f

    def m_unresolved(f):
        if not redirected:
            return None
        frm = next(fl['cached'] for r in base['recognised'] if r['file'] == redirected for fl in r['fields'])
        f[redirected] = _redirect(redirected, f[redirected], frm, frm + '_missing')
        return f

    def m_other_content(f):
        if not redirected:
            return None
        frm = next(fl['cached'] for r in base['recognised'] if r['file'] == redirected for fl in r['fields'])
        other = _first(f, lambda x: VERT.match(x) and x != _glsl(frm) and x in fresh
                       and sha(f[x]) != sha(f[_glsl(frm)]))
        if other is None:
            return None
        f[redirected] = _redirect(redirected, f[redirected], frm, VERT.match(other).group(1) + '.vert')
        return f

    def m_scene(f):
        k = _first(f, lambda x: x.startswith('Assets/') and x.endswith(('.json', '.arm')) and x in fresh)
        if k is None:
            return None
        f[k] = _flip_last(f[k])
        return f

    def m_extra(f):
        k = _first(f, lambda x: x.endswith('.frag.glsl'))
        if k is None:
            return None
        f['Shaders/F3_Unexpected_mesh.frag.glsl'] = f[k]
        return f

    def m_metadata(f):
        k = redirected or _first(f, lambda x: DATA.match(x) is not None and x in fresh)
        if k is None:
            return None
        v = _set_compare_mode(k, f[k])
        if v is None:
            return None
        f[k] = v
        return f

    def m_missing(f):
        k = _first(f, lambda x: x.endswith('.frag.glsl') and x in fresh)
        if k is None:
            return None
        del f[k]
        return f

    def m_empty(f):
        k = _first(f, lambda x: x.startswith('Assets/') and x in fresh)
        if k is None:
            return None
        f[k] = b''
        return f

    def m_unattributable(f):
        if not dup:
            return None
        new = 'F3_NotAMaterial_mesh.vert'
        old = dup[len('Shaders/'):-len('.glsl')]
        f[_glsl(new)] = f.pop(dup)
        for k in list(f):
            if DATA.match(k) and old.encode() in f[k]:
                f[k] = _redirect(k, f[k], old, new)
        return f

    def m_unattributable_orphan(f):
        k = _first(f, lambda x: VERT.match(x) and x in fresh)
        if k is None:
            return None
        f['Shaders/F3_NotAMaterial_shadowmap.vert.glsl'] = f[k]
        return f

    case('duplicate_differs_by_one_byte', m_dup_byte)
    case('fragment_shader_changed', m_frag)
    case('light_group_constant_stale', m_stale)
    case('shader_reference_unresolved', m_unresolved)
    case('reference_to_different_content', m_other_content)
    case('scene_file_changed', m_scene)
    case('unexpected_file', m_extra)
    case('shader_metadata_changed', m_metadata)
    case('expected_file_missing', m_missing)
    case('expected_file_empty', m_empty)
    case('duplicate_not_attributable', m_unattributable)
    case('unreferenced_copy_not_attributable', m_unattributable_orphan)
    return out
