#!/usr/bin/env python3
"""Checks the analytic Goo shadow model (references.goo_shadow_visibility)
against real Goo Engine renders, with the suite's own comparison and pass
marks (run_tests.compare, the shadow-edge band of PHASE3_PLAN.md 6.4).

Input: the side-by-side images a Windows run writes for every krom_vs_goo
comparison (parity/s2r/<scene>.krom_vs_goo.<state>.sbs.png: Goo | Krom |
difference) and the Fuzion report.json of each scene, exported with the
current scene definitions (the light, sphere and state records the reference
is drawn from).

--coarse-sun-texel T: renders made before M2 used the camera's default clip
end (1000), so Goo's sun cascades had texels of about T = 0.54 m (2 * 275 m /
1024) and its sun shadow is a coarse, bilinearly filtered smear that the
exact model does not describe. With T given, the sun's shadow is taken out of
the model and the plane pixels it could reach (within the sphere's radius
plus two texels of the sun ray through the sphere's centre, on the shadow
side) are left out of the comparison; every other pixel is still compared.
M2's scenes set the camera clip end to 7.0, so their Goo renders have texels
of about one image pixel and need no such exclusion.

Usage:
  python tools/parity/goo_shadow_model_check.py --sbs-dir <dir> \
      --reports <work>/blender-4.4.0/fuzion --scenes lit_s2r_shadows_forward,... \
      [--coarse-sun-texel 0.537] [--out <dir>]

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import copy
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'tests'))
import parity_lib  # noqa: E402
import references  # noqa: E402


def coarse_sun_zone(s2r, state, pos, on_sphere, texel):
    """Plane pixels a sun cascade with `texel`-sized texels can shade around
    the sphere: within radius + 2 texels of the sun ray through the sphere's
    centre, on the side away from the sun."""
    zone = np.zeros(pos.shape[:-1], bool)
    for li in s2r['states'][state]:
        if li['kind'] != 'SUN' or not li.get('shadow'):
            continue
        L = -np.asarray(li['direction'], dtype=np.float64)
        L /= np.linalg.norm(L)
        v = pos - np.asarray(s2r['sphere']['center'], dtype=np.float64)
        along = v @ L
        d = np.linalg.norm(v - along[..., None] * L, axis=-1)
        zone |= (d < s2r['sphere']['radius'] + 2.0 * texel) & (along < 0.0) & ~on_sphere
    return zone


def without_sun_shadow(s2r, state):
    s = copy.deepcopy(s2r)
    for li in s['states'][state]:
        if li['kind'] == 'SUN':
            li['shadow'] = False
    return s


def check_scene(scene, report, sbs_dir, out_dir, texel=None):
    import run_tests as rt
    s2r = report['s2r']
    w, h = (s2r.get('camera') or {}).get('resolution') or (512, 512)
    results = {}
    for state in s2r['states']:
        sbs = os.path.join(sbs_dir, f'{scene}.krom_vs_goo.{state}.sbs.png')
        if not os.path.isfile(sbs):
            results[state] = {'ok': None, 'reasons': [f'no Goo render ({os.path.basename(sbs)})']}
            continue
        goo = np.ascontiguousarray(parity_lib.read_image(sbs)[:, :w, :3])
        model, exclude = s2r, None
        if texel:
            pos, _nrm, on = references.s2r_geometry(s2r['sphere'], w, h, s2r['camera'].get('ortho_scale', 2.0))
            exclude = coarse_sun_zone(s2r, state, pos, on, texel)
            model = without_sun_shadow(s2r, state)
            if not exclude.any():
                exclude = None
        band = references.s2r_shadow_edge_band(model, state, w, h, px=rt.S2R_BAND_PX)
        ref_png = os.path.join(out_dir, f'{scene}.{state}.model.png')
        goo_png = os.path.join(out_dir, f'{scene}.{state}.goo.png')
        parity_lib.write_png(ref_png, references.lit_s2r8(model, state, w, h))
        parity_lib.write_png(goo_png, goo)
        r = rt.compare(ref_png, goo_png, os.path.join(out_dir, f'{scene}.{state}'), band=band, exclude=exclude)
        m = r['metrics']
        results[state] = {'ok': r['ok'], 'reasons': r['reasons'], 'delta_e_ok_mean': m['delta_e_ok_mean'],
                          'pixels_over_threshold_pct': m['pixels_over_threshold_pct'],
                          'band_pixels_over_threshold_pct': m['band']['pixels_over_threshold_pct'],
                          'excluded_pixels': m.get('excluded_pixels', 0)}
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sbs-dir', required=True, help='folder with <scene>.krom_vs_goo.<state>.sbs.png')
    ap.add_argument('--reports', required=True, help='folder with <scene>/report.json (Fuzion exports)')
    ap.add_argument('--scenes', required=True, help='comma-separated lit_s2r scene names')
    ap.add_argument('--coarse-sun-texel', type=float, default=None,
                    help="Goo's sun cascade texel in metres for renders made before M2 (0.537 for M1)")
    ap.add_argument('--out', default=None, help='output folder (default: <sbs-dir>/../goo_shadow_model)')
    args = ap.parse_args(argv)
    out = args.out or os.path.join(os.path.dirname(os.path.abspath(args.sbs_dir)), 'goo_shadow_model')
    os.makedirs(out, exist_ok=True)
    summary, failed = {}, 0
    for scene in [s for s in args.scenes.split(',') if s]:
        with open(os.path.join(args.reports, scene, 'report.json'), encoding='utf-8') as f:
            report = json.load(f)
        summary[scene] = check_scene(scene, report, args.sbs_dir, out, args.coarse_sun_texel)
        for state, r in summary[scene].items():
            if r['ok'] is None:
                print(f'{scene} {state}: SKIP {r["reasons"][0]}')
                continue
            failed += not r['ok']
            print(f"{scene} {state}: {'PASS' if r['ok'] else 'FAIL'} mean dE_OK {r['delta_e_ok_mean']}, "
                  f"{r['pixels_over_threshold_pct']}% over threshold, band {r['band_pixels_over_threshold_pct']}% "
                  f"over 10, {r['excluded_pixels']} px left out" + (f" - {'; '.join(r['reasons'])}" if r['reasons'] else ''))
    with open(os.path.join(out, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump({'coarse_sun_texel': args.coarse_sun_texel, 'scenes': summary}, f, indent=1)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
