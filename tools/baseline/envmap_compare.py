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
   byte-identical in the two SDKs (`generator_identical`);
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

RADIANCE_MIP = re.compile(r'(?P<dir>(^|.*/)compiled/Assets/envmaps/)(?P<world>[^/]+)_radiance_(?P<mip>\d+)\.jpe?g$')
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
    if differ:
        return False, f'differ between the SDKs: {differ}'
    cmft = sum(1 for k in a if k.startswith('lib/armory_tools/cmft/'))
    kraffiti = sum(1 for k in a if k.startswith('Kha/'))
    if not cmft or not kraffiti:
        return False, f'found {cmft} cmft files and {kraffiti} kraffiti binaries; need both'
    return True, f'{len(GENERATOR_SCRIPTS)} Armory probe scripts, {cmft} cmft files and {kraffiti} kraffiti binaries identical'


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


def explain_radiance_difference(stock_project, fuzion_project, rel, stock_hashes, fuzion_hashes, generator):
    """Is the difference in radiance map `rel` cmft's run-to-run jitter?
    Returns {'explained': bool, 'reasons': [...], plus compare_jpegs' stats}."""
    m = RADIANCE_MIP.search(rel)
    if not m:
        return {'explained': False, 'reasons': ['not a cmft radiance map']}
    reasons = []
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
