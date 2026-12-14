"""C20 investigation: where stock Armory's World background (the sky dome)
shows in an orthographic view, predicted from Iron's own dome mesh and
compared with Krom captures.

Iron draws the World background as a unit sphere (ConstData.skydomePos,
528 triangles) placed 3.5 below the camera and scaled to 0.95 x the camera's
far plane (Uniforms.hx, _skydomeMatrix), with cull mode 'clockwise', depth
test 'less' and no depth write. Around a perspective camera that sphere
encloses the view. An orthographic camera looks along parallel rays, so it
sees only the part of the sphere's lower inner surface that lies inside its
clip range: a ring at lateral distance just under the sphere's radius.

For every C18 coverage scene and state this tool predicts, per pixel:
  dome     the dome's lower inner surface lies inside the camera's planes
  forward  the dome is drawn after the meshes ('mesh' pass), so it shows
           where it is nearer than every panel or where no panel is drawn
  deferred the dome is drawn after the deferred light pass and before the
           'fz_forward' pass (patch 0003): lit-node panels cover it; only the
           stock-material panel (G-buffer) can be behind it
and compares the prediction with the pixels of the world colour in the Krom
captures (`--images`, the parity/c18 folder of a run). It also checks that,
in forward scenes, every other pixel the reference predicts empty holds the
previous state's capture (forward clears depth only under a World
background: RenderPathForward.hx, `clearTarget(null, 1.0)`).

Usage:
  python c20_sky_dome.py --sdk <FuzionSDK> --reports <work>/<blender>/fuzion
                         --images <run>/parity/c18 --out c20.json
The reports give the scenes' geometry (the s2r and c18 records); they are
the same for every run of the same harness revision.
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'parity'))
import parity_lib  # noqa: E402
import references  # noqa: E402

SCENES = ('orthoclip', 'orthoshift', 'orthoshiftonly', 'orthooff', 'orthoworld')


def analyse(reports, images, sdk):
    mesh = references.sky_dome_mesh(sdk)
    out = {}
    for name in SCENES:
        for renderer in ('forward', 'deferred'):
            phase = f'lit_s2r_{name}_{renderer}'
            rp = os.path.join(reports, phase, 'report.json')
            if not os.path.isfile(rp):
                continue
            with open(rp, encoding='utf-8') as f:
                rep = json.load(f)
            s2r = rep['s2r']
            w, h = s2r['camera']['resolution']
            world8 = np.rint(references.srgb_encode(np.array(s2r['world'])) * 255.0)
            states = list(s2r['states'])
            res, prev = {}, None
            for state in states:
                sbs = os.path.join(images, f'{phase}.krom_vs_analytic.{state}.sbs.png')
                if not os.path.isfile(sbs):
                    continue
                k = parity_lib.read_image(sbs).astype(np.int64)[:, w:2 * w]
                m = references.quad_masks(s2r, w, h, 'krom', state)
                pred = references.sky_dome_visible(s2r, mesh, renderer, w, h, 'krom', state)
                seen = np.abs(k - world8).max(axis=2) <= 4
                r = {'predicted_dome_px': int(pred.sum()), 'world_colour_px': int(seen.sum()),
                     'both': int((pred & seen).sum()), 'predicted_only': int((pred & ~seen).sum()),
                     'seen_only': int((seen & ~pred).sum()),
                     'dome_over_panels_px': int((pred & ~m['empty']).sum())}
                # Pixels the reference predicts empty and the dome does not cover
                rest = m['empty'] & ~pred
                vals, cnt = np.unique(k[rest].reshape(-1, 3), axis=0, return_counts=True)
                r['other_empty_px'] = int(rest.sum())
                r['other_empty_colours'] = [[v.tolist(), int(c)] for v, c in
                                            sorted(zip(vals, cnt), key=lambda x: -x[1])[:4]]
                if renderer == 'forward' and prev is not None:
                    same = (np.abs(k - prev).max(axis=2) <= 1) & rest
                    r['other_empty_equal_previous_state_px'] = int(same.sum())
                res[state] = r
                prev = k
            out[phase] = res
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--sdk', required=True)
    ap.add_argument('--reports', required=True, help='<work>/<blender>/fuzion: per-phase report.json')
    ap.add_argument('--images', required=True, help='parity/c18 folder with the krom_vs_analytic sbs images')
    ap.add_argument('--out')
    a = ap.parse_args()
    out = analyse(a.reports, a.images, a.sdk)
    for phase, res in out.items():
        for state, r in res.items():
            print(f"{phase:32s} {state:15s} dome predicted {r['predicted_dome_px']:6d}  world-colour seen "
                  f"{r['world_colour_px']:6d}  both {r['both']:6d}  predicted only {r['predicted_only']:4d}  "
                  f"seen only {r['seen_only']:4d}  over panels {r['dome_over_panels_px']:5d}  other empty "
                  f"{r['other_empty_px']:6d} {r['other_empty_colours'][:2]}"
                  + (f"  = previous state {r['other_empty_equal_previous_state_px']}"
                     if 'other_empty_equal_previous_state_px' in r else ''))
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as f:
            json.dump(out, f, indent=1)


if __name__ == '__main__':
    main()
