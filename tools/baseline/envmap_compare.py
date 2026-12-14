"""Stock-vs-Fuzion comparison of the radiance maps Armory generates with cmft.

Armory's `write_probes.py` renders the world (`env_<world>.jpg`), scales it
with kraffiti (`env_<world>_radiance.jpg`, cmft's input), and runs cmft twice:
spherical harmonics (`env_<world>_irradiance.*`) and the mip-mapped radiance
filter (`env_<world>_radiance_<n>.hdr`, converted to JPEG by kraffiti; mips 8
and 9 are kraffiti downscales of mip 7).

Two exports of the same world on the same SDK were seen to differ by a level
or two in whole cube faces of the radiance maps (M1 Windows retest). The
suspected cause, not experimentally confirmed (`docs/phase3/M1_RETEST_ANALYSIS.md`
§9.3, §9.7): with OpenCL on (Armory's default preference `cmft_use_opencl`)
cmft's OpenCL device takes (mip, face) tasks from the top mip down while CPU
threads take them from the bottom up (cmft `cubemapfilter.cpp`,
`RadianceFilterTaskList::getFromTop` and `getFromBottom`), so which device
filters a given face depends on timing, and the two devices round
differently.

`explain_radiance_difference` accepts such a difference only when all of
these hold, and reports any that does not:

1. the generator is the same: Armory's probe scripts (`write_probes.py`,
   which builds cmft's command line, and its callers `make_world.py` and
   `nodes_texture.py`), the cmft binaries and the kraffiti binaries are
   byte-identical in the two SDKs (`generator_identical`), a script differing
   only by a Fuzion patch hunk listed in KNOWN_SCRIPT_CHANGES excepted (the
   hunk must undo to the other SDK's file exactly);
2. the inputs are the same: cmft's input map (`<world>_radiance.jpg`) and the
   irradiance file are byte-identical in the two exports, so the scene, the
   world render and the scaling did not change;
3. the coding is the same: every JPEG header segment (quantisation and
   Huffman tables, frame and scan headers) is byte-identical, so only the
   coded pixels differ;
4. the pixels differ by at most MAX_LEVEL_DIFF levels in every channel and
   by at most MAX_MEAN_DIFF levels on average over the whole image.

Every other generated file, including every other env map, is still compared
byte for byte (Blender's per-run JPEG comment stamps excepted, as before).

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import hashlib
import os
import re

import numpy as np

import jpeg_baseline
import rgbe

RADIANCE_MIP = re.compile(r'(?P<dir>(^|.*/)compiled/Assets/envmaps/)(?P<world>[^/]+)_radiance_(?P<mip>\d+)\.jpe?g$')
# cmft's own Radiance HDR mips (worlds Armory exports as HDR): compared
# decoded, as evidence only; no difference in one is ever accepted (D21)
RADIANCE_HDR_MIP = re.compile(r'(?P<dir>(^|.*/)compiled/Assets/envmaps/)(?P<world>[^/]+)_radiance_(?P<mip>\d+)\.hdr$')
# The largest difference cmft's CPU/GPU split was seen to make (Windows M1
# retest: 2 levels in mip 0, mean 0.0079 levels) is 2 levels; a genuine change
# of the world's colour or strength by 1 % moves every pixel of a mid-grey map
# by about 1.3 levels, which MAX_MEAN_DIFF rejects.
MAX_LEVEL_DIFF = 2
MAX_MEAN_DIFF = 0.1


def _sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


# The Armory code that builds cmft's command line (write_probes.py) and the
# code that calls it with the world's settings (make_world.py for world
# probes, nodes_texture.py for environment-texture worlds).
GENERATOR_SCRIPTS = ('armory/blender/arm/write_probes.py', 'armory/blender/arm/make_world.py',
                     'armory/blender/arm/material/cycles_nodes/nodes_texture.py')

# Fuzion SDK patches that change a probe script outside its radiance-map
# code. A script that differs between the two SDKs still counts as the same
# generator when undoing exactly these patches' hunks for it, and nothing
# else, gives the other SDK's file (`known_changes_only`).
#
# 0016 (C20): make_world.create_world_shaders lists the world's shader-data
# contexts and asks the 'world_contexts' extension hook for more, after the
# world's shaders are written; build() then generates the probes as before.
# Fuzion's hook only adds a context, a khafile define and an `Arm` world
# define, and returns nothing unless the C20 setting is on in a Goo-node
# project with an orthographic camera. The probe code (build()'s probe
# branch, write_probes.py, nodes_texture.py) is untouched, and condition 2
# below still requires byte-identical cmft inputs.
PATCHES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                           'sdk', 'patches')
KNOWN_SCRIPT_CHANGES = {
    'armory/blender/arm/make_world.py':
        ('0016-Let-extensions-draw-the-World-background-for-orthographic-cameras-Fuzion-C20.patch',),
}
HUNK_HEADER = re.compile(r'^@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@')


def patch_hunks(patch_path, rel):
    """[(old_lines, new_lines)] of the hunks a git patch makes to file `rel`
    (lines without their newline). Reads each hunk's line counts from its
    header, so a removed line that starts with '--' is still a removed line."""
    with open(patch_path, encoding='utf-8') as f:
        lines = f.read().replace('\r\n', '\n').split('\n')
    hunks, i, in_file = [], 0, False
    while i < len(lines):
        line = lines[i]
        i += 1
        if line.startswith('diff --git '):
            in_file = line == f'diff --git a/{rel} b/{rel}'
            continue
        m = HUNK_HEADER.match(line) if in_file else None
        if not m:
            continue
        n_old = int(m.group(1)) if m.group(1) is not None else 1
        n_new = int(m.group(2)) if m.group(2) is not None else 1
        old, new = [], []
        while len(old) < n_old or len(new) < n_new:
            if i >= len(lines):
                raise ValueError(f'{os.path.basename(patch_path)}: hunk for {rel} is cut short')
            body = lines[i]
            i += 1
            if body.startswith('\\'):
                continue  # "\ No newline at end of file"
            tag, text = body[:1], body[1:]
            if tag == ' ':
                old.append(text)
                new.append(text)
            elif tag == '-':
                old.append(text)
            elif tag == '+':
                new.append(text)
            else:
                raise ValueError(f'{os.path.basename(patch_path)}: unexpected line in a hunk for {rel}: {body!r}')
        hunks.append((old, new))
    return hunks


def known_changes_only(base_path, patched_path, rel, patches_dir=None):
    """(True, detail) when undoing the hunks KNOWN_SCRIPT_CHANGES lists for
    `rel` in `patched_path`, each found exactly once, gives `base_path`'s file
    (line endings aside); else (False, why)."""
    names = KNOWN_SCRIPT_CHANGES.get(rel)
    if not names:
        return False, 'no known Fuzion change'
    with open(base_path, 'rb') as f:
        base = f.read().decode('utf-8').replace('\r\n', '\n')
    with open(patched_path, 'rb') as f:
        text = f.read().decode('utf-8').replace('\r\n', '\n')
    for name in names:
        path = os.path.join(patches_dir or PATCHES_DIR, name)
        if not os.path.isfile(path):
            return False, f'{name} not found'
        try:
            hunks = patch_hunks(path, rel)
        except ValueError as e:
            return False, str(e)
        if not hunks:
            return False, f'{name} has no hunk for {rel}'
        for old, new in hunks:
            block, original = '\n'.join(new) + '\n', '\n'.join(old) + '\n'
            if text.count(block) != 1:
                return False, f'a {name[:4]} hunk is not in it exactly once'
            text = text.replace(block, original)
    if text != base:
        return False, f'differs by more than {", ".join(n[:4] for n in names)}'
    return True, f'differs only by patch {", ".join(n[:4] for n in names)}'


def generator_files(sdk):
    """{relative path: sha256} of the files that turn a world render into
    radiance maps: Armory's probe scripts, cmft and kraffiti."""
    out = {}
    for rel in GENERATOR_SCRIPTS:
        path = os.path.join(sdk, *rel.split('/'))
        if os.path.isfile(path):
            out[rel] = _sha(path)
    cmft = os.path.join(sdk, 'lib', 'armory_tools', 'cmft')
    if os.path.isdir(cmft):
        for f in sorted(os.listdir(cmft)):
            if os.path.isfile(os.path.join(cmft, f)):
                out['lib/armory_tools/cmft/' + f] = _sha(os.path.join(cmft, f))
    tools = os.path.join(sdk, 'Kha', 'Kinc', 'Tools')
    if os.path.isdir(tools):
        for plat in sorted(os.listdir(tools)):
            d = os.path.join(tools, plat)
            if os.path.isdir(d):
                for f in sorted(os.listdir(d)):
                    if f.lower().startswith('kraffiti') and os.path.isfile(os.path.join(d, f)):
                        out[f'Kha/Kinc/Tools/{plat}/{f}'] = _sha(os.path.join(d, f))
    return out


def generator_identical(stock_sdk, fuzion_sdk):
    """(identical, detail): are the env-map generators of the two SDKs the same files?"""
    a, b = generator_files(stock_sdk), generator_files(fuzion_sdk)
    missing = [rel.rsplit('/', 1)[-1] for rel in GENERATOR_SCRIPTS if rel not in a or rel not in b]
    if missing:
        return False, f'{", ".join(missing)} not found in both SDKs'
    differ = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    known = []
    for rel in [k for k in differ if k in KNOWN_SCRIPT_CHANGES and k in a and k in b]:
        sides = [os.path.join(sdk, *rel.split('/')) for sdk in (stock_sdk, fuzion_sdk)]
        ok, why = known_changes_only(sides[0], sides[1], rel)
        if not ok:  # either SDK may be the patched one (previous-SDK comparisons)
            ok, why = known_changes_only(sides[1], sides[0], rel)
        if ok:
            differ.remove(rel)
            known.append(f'{rel.rsplit("/", 1)[-1]} {why}')
    if differ:
        return False, f'differ between the SDKs: {differ}'
    cmft = sum(1 for k in a if k.startswith('lib/armory_tools/cmft/'))
    kraffiti = sum(1 for k in a if k.startswith('Kha/'))
    if not cmft or not kraffiti:
        return False, f'found {cmft} cmft files and {kraffiti} kraffiti binaries; need both'
    if not known:
        return True, f'{len(GENERATOR_SCRIPTS)} Armory probe scripts, {cmft} cmft files and {kraffiti} kraffiti binaries identical'
    return True, (f'{len(GENERATOR_SCRIPTS) - len(known)} Armory probe scripts, {cmft} cmft files and {kraffiti} '
                  f'kraffiti binaries identical; {"; ".join(known)}, outside the radiance-map code')


def compare_jpegs(a_bytes, b_bytes):
    """Pixel statistics of two JPEGs and whether they are within the cmft jitter
    bounds. {'ok', 'reasons', 'pixels', 'pixels_differing', 'max_level_diff',
    'mean_level_diff', 'bbox'}."""
    reasons = []
    try:
        ha, hb = jpeg_baseline.header_segments(a_bytes), jpeg_baseline.header_segments(b_bytes)
    except jpeg_baseline.JpegError as e:
        return {'ok': False, 'reasons': [f'not a readable JPEG: {e}']}
    if ha != hb:
        names = sorted({f'0x{m:02x}' for (m, p) in set(ha) ^ set(hb)})
        reasons.append(f'JPEG coding parameters differ (segments {names})')
    try:
        da, db = jpeg_baseline.decode(a_bytes), jpeg_baseline.decode(b_bytes)
    except jpeg_baseline.JpegError as e:
        return {'ok': False, 'reasons': reasons + [f'cannot decode: {e}']}
    if da['rgb'].shape != db['rgb'].shape:
        return {'ok': False, 'reasons': reasons + [f"sizes differ: {da['rgb'].shape} vs {db['rgb'].shape}"]}
    diff = np.abs(da['rgb'].astype(int) - db['rgb'].astype(int))
    per_pixel = diff.max(axis=-1) if diff.ndim == 3 else diff
    ys, xs = np.nonzero(per_pixel)
    stats = {'pixels': int(per_pixel.size), 'pixels_differing': int(len(ys)),
             'max_level_diff': int(diff.max()), 'mean_level_diff': round(float(diff.mean()), 5),
             'bbox': [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(ys) else None}
    if stats['max_level_diff'] > MAX_LEVEL_DIFF:
        reasons.append(f"a channel differs by {stats['max_level_diff']} levels (limit {MAX_LEVEL_DIFF})")
    if stats['mean_level_diff'] > MAX_MEAN_DIFF:
        reasons.append(f"mean difference {stats['mean_level_diff']} levels (limit {MAX_MEAN_DIFF})")
    return dict(stats, ok=not reasons, reasons=reasons)


def compare_hdrs(a_path, b_path):
    """Decoded statistics of two Radiance HDR files (evidence only):
    {'pixels', 'pixels_differing', 'max_abs_diff', 'max_rel_diff' (of the
    larger value, where it is above 1e-6), 'mean_abs_diff', 'bbox', 'reasons'}."""
    try:
        wa, ha, ra = rgbe.read_hdr(a_path)
        wb, hb, rb = rgbe.read_hdr(b_path)
    except (OSError, ValueError) as e:
        return {'reasons': [f'not a readable HDR file: {e}']}
    if (wa, ha) != (wb, hb):
        return {'reasons': [f'sizes differ: {wa} x {ha} vs {wb} x {hb}']}
    a, b = np.array(ra, dtype=np.float64), np.array(rb, dtype=np.float64)
    diff = np.abs(a - b)
    big = np.maximum(np.abs(a), np.abs(b))
    rel = np.where(big > 1e-6, diff / np.maximum(big, 1e-6), 0.0)
    per_pixel = diff.max(axis=-1)
    ys, xs = np.nonzero(per_pixel)
    return {'pixels': int(per_pixel.size), 'pixels_differing': int(len(ys)),
            'max_abs_diff': float(diff.max()), 'max_rel_diff': round(float(rel.max()), 6),
            'mean_abs_diff': float(diff.mean()),
            'bbox': [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(ys) else None,
            'reasons': []}


def explain_radiance_difference(stock_project, fuzion_project, rel, stock_hashes, fuzion_hashes, generator,
                                opencl_off=False):
    """Is the difference in radiance map `rel` cmft's run-to-run jitter?
    Returns {'explained': bool, 'reasons': [...], plus compare_jpegs' stats}.
    An HDR mip is compared decoded but never explained (no allowance, D21);
    with `opencl_off` (both exports ran cmft without OpenCL, D21 option a)
    nothing is explained: byte identity is required."""
    mh = RADIANCE_HDR_MIP.search(rel)
    if mh:
        stats = compare_hdrs(os.path.join(stock_project, rel), os.path.join(fuzion_project, rel))
        reasons = stats.pop('reasons') + ['an HDR radiance mip: no allowance (D21); decoded statistics are evidence']
        return dict(stats, explained=False, reasons=reasons, mip=int(mh.group('mip')), format='hdr')
    m = RADIANCE_MIP.search(rel)
    if not m:
        return {'explained': False, 'reasons': ['not a cmft radiance map']}
    reasons = []
    if opencl_off:
        reasons.append('both exports ran cmft without OpenCL (D21 option a): byte identity is required')
    gen_ok, gen_detail = generator
    if not gen_ok:
        reasons.append(f'env-map generator not identical ({gen_detail})')
    base = m.group('dir') + m.group('world')
    for what, candidates in (('cmft input map', [base + '_radiance.jpg', base + '_radiance.hdr']),
                             ('irradiance', [base + '_irradiance.arm', base + '_irradiance.json'])):
        present = [c for c in candidates if c in stock_hashes or c in fuzion_hashes]
        if not present:
            reasons.append(f'{what} not exported')
        for c in present:
            if stock_hashes.get(c) != fuzion_hashes.get(c):
                reasons.append(f'{what} {c.rsplit("/", 1)[-1]} differs')
    with open(os.path.join(stock_project, rel), 'rb') as f:
        a = f.read()
    with open(os.path.join(fuzion_project, rel), 'rb') as f:
        b = f.read()
    stats = compare_jpegs(a, b)
    reasons += stats.pop('reasons')
    stats.pop('ok', None)
    return dict(stats, explained=not reasons, reasons=reasons, mip=int(m.group('mip')))
