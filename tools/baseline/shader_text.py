"""Generated-shader text comparisons for the Toon BSDF checks (D18).

Fuzion's Toon BSDF parser (engine/fuzion_armory/nodes/toon.py) writes the
surface values of Armory's own Diffuse BSDF parser, except that the colour is
wrapped in ``max(<colour>, vec3(0.0))`` (Goo Engine clamps a Toon BSDF's
colour to non-negative values). So a material with a Toon BSDF must draw
with the same shader data and shader texts as its twin with a Diffuse BSDF
(roughness 0) once those clamps are taken out, with at least one more clamp
than the twin (compare_materials). The same comparison without the clamps
tells two exports of one material apart only by the names of the shader
files they share (shared_shader_names: Armory reuses an identical vertex
shader of an earlier material under that material's name).

Plain Python, no Blender: used by tools/baseline/fuzion_baseline.py (inside
Blender) and tools/tests/run_tests.py.
"""
import json
import os

CLAMP_LIMIT = 'vec3(0.0)'


def _close(text, start):
    """Index of the parenthesis closing the one at text[start]."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] == '(':
            depth += 1
        elif text[i] == ')':
            depth -= 1
            if depth == 0:
                return i
    raise ValueError('unbalanced parentheses in shader text')


def _split_args(args):
    out, depth, last = [], 0, 0
    for i, ch in enumerate(args):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif ch == ',' and depth == 0:
            out.append(args[last:i])
            last = i + 1
    out.append(args[last:])
    return out


def strip_clamps(text):
    """(text with every ``max(X, vec3(0.0))`` replaced by X, number replaced).
    Only a call to ``max`` itself (not ``fmax`` or ``imax``) with exactly those
    two arguments counts."""
    out, count, i = [], 0, 0
    while True:
        j = text.find('max(', i)
        if j < 0:
            out.append(text[i:])
            return ''.join(out), count
        if j > 0 and (text[j - 1].isalnum() or text[j - 1] == '_'):
            out.append(text[i:j + 4])
            i = j + 4
            continue
        end = _close(text, j + 3)
        args = _split_args(text[j + 4:end])
        if len(args) == 2 and args[1].strip() == CLAMP_LIMIT:
            inner, n = strip_clamps(args[0])
            out.append(text[i:j] + inner)
            count += 1 + n
            i = end + 1
        else:
            out.append(text[i:j + 4])
            i = j + 4


def load_shader_data(shader_dir, material):
    """A material's compiled shader data (``<material>_data.json``, or the
    binary ``.arm``), or None."""
    for ext in ('.json', '.arm'):
        path = os.path.join(shader_dir, f'{material}_data{ext}')
        if os.path.isfile(path):
            if ext == '.json':
                with open(path, encoding='utf-8') as fh:
                    return json.load(fh)
            import armpack_read
            return armpack_read.read_file(path)
    return None


def _contexts(data):
    out = {}
    for sd in (data or {}).get('shader_datas') or []:
        for ctx in sd.get('contexts') or []:
            out[ctx.get('name')] = ctx
    return out


def compare_materials(dir_a, mat_a, dir_b, mat_b, strip=True):
    """Compares what two materials draw with: their shader data, context by
    context (everything but the shader file names), and the text of every
    shader each context uses (Armory reuses an identical vertex shader of an
    earlier material, so file names are not compared, their texts are).

    strip=True: material a has Toon BSDFs, b the Diffuse BSDF twins; the
    texts are compared after strip_clamps and a must have at least one more
    clamp than b. strip=False: the texts must be identical.
    Returns {'contexts', 'shaders': {context/kind: [file a, file b]},
    'problems', 'different', 'extra_clamps', 'ok'}."""
    a, b = load_shader_data(dir_a, mat_a), load_shader_data(dir_b, mat_b)
    res = {'contexts': [], 'shaders': {}, 'problems': [], 'different': [], 'extra_clamps': 0, 'ok': False}
    if a is None or b is None:
        res['problems'].append(f"no shader data for {mat_a if a is None else mat_b}")
        return res
    ca, cb = _contexts(a), _contexts(b)
    if set(ca) != set(cb):
        res['problems'].append(f'contexts {sorted(ca)} vs {sorted(cb)}')
    for name in sorted(set(ca) & set(cb)):
        res['contexts'].append(name)
        sa = {k: v for k, v in ca[name].items() if k.endswith('_shader')}
        sb = {k: v for k, v in cb[name].items() if k.endswith('_shader')}
        rest_a = {k: v for k, v in ca[name].items() if not k.endswith('_shader')}
        rest_b = {k: v for k, v in cb[name].items() if not k.endswith('_shader')}
        if rest_a != rest_b:
            res['problems'].append(f'context {name}: shader data differs '
                                   f'({sorted(k for k in set(rest_a) | set(rest_b) if rest_a.get(k) != rest_b.get(k))})')
        if set(sa) != set(sb):
            res['problems'].append(f'context {name}: shader stages {sorted(sa)} vs {sorted(sb)}')
        for kind in sorted(set(sa) & set(sb)):
            fa, fb = sa[kind] + '.glsl', sb[kind] + '.glsl'
            res['shaders'][f'{name}/{kind}'] = [fa, fb]
            try:
                with open(os.path.join(dir_a, fa), encoding='utf-8', errors='replace') as fh:
                    ta = fh.read()
                with open(os.path.join(dir_b, fb), encoding='utf-8', errors='replace') as fh:
                    tb = fh.read()
            except OSError as e:
                res['problems'].append(f'{name}/{kind}: {e}')
                continue
            if strip:
                ta, na = strip_clamps(ta)
                tb, nb = strip_clamps(tb)
                res['extra_clamps'] += na - nb
            if ta != tb:
                res['different'].append(f'{name}/{kind}: {fa} vs {fb}')
    res['ok'] = (bool(res['shaders']) and not res['problems'] and not res['different']
                 and (res['extra_clamps'] >= 1 if strip else True))
    return res


def shared_shader_names(dir_a, dir_b, material):
    """{context/kind: [file a, file b]} when two exports of one material's
    shader data differ only in the names of shader files whose texts are
    identical (Armory names a reused identical shader after the material that
    first wrote it), else None. Everything else in the data must be equal,
    and at least one name must differ."""
    found = compare_materials(dir_a, material, dir_b, material, strip=False)
    if not found['ok']:
        return None
    renamed = {k: v for k, v in found['shaders'].items() if v[0] != v[1]}
    if not renamed:
        return None
    a, b = load_shader_data(dir_a, material), load_shader_data(dir_b, material)
    for sd in b.get('shader_datas') or []:
        for ctx in sd.get('contexts') or []:
            for kind in list(ctx):
                key = f"{ctx.get('name')}/{kind}"
                if key in renamed:
                    ctx[kind] = renamed[key][0][:-len('.glsl')]
    return renamed if a == b else None
