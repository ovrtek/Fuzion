#!/usr/bin/env python3
"""Fuzion Engine - compare a runtime capture with a reference image.

    python tools/parity/compare_images.py REFERENCE TEST [--out PREFIX]
        [--threshold 2.0] [--max-mean 1.0] [--max-over-pct 1.0] [--min-ssim 0.95]
    python tools/parity/compare_images.py --analytic npr_twirl TEST [--out PREFIX]
    python tools/parity/compare_images.py --write-analytic npr_twirl OUT.png

REFERENCE and TEST are .png or binary .ppm files of the same size (Goo Engine
renders, Krom captures from FuzionProbe, or an analytic reference from
references.py). Prints the metrics as JSON; with --out also writes
PREFIX.json and a difference heat map PREFIX.diff.png.

Metrics (see parity_lib.py): OKLab colour difference x100 (mean, p95, max),
the share of pixels whose difference exceeds --threshold, SSIM of OKLab
lightness, and the share of bit-identical pixels.
Exit code 0 when the pass criteria hold, 1 when they do not, 2 on error.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parity_lib  # noqa: E402
import references  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('images', nargs='*')
    ap.add_argument('--analytic', choices=sorted(references.SCENES), help='use an analytic reference image')
    ap.add_argument('--write-analytic', nargs=2, metavar=('SCENE', 'OUT'), help='write an analytic reference and exit')
    ap.add_argument('--width', type=int, default=512)
    ap.add_argument('--height', type=int, default=512)
    ap.add_argument('--out', help='output prefix for PREFIX.json and PREFIX.diff.png')
    ap.add_argument('--threshold', type=float, default=2.0, help='per-pixel dE_OK(x100) counted as different')
    ap.add_argument('--max-mean', type=float, default=1.0, help='pass if mean dE_OK(x100) <= this')
    ap.add_argument('--max-over-pct', type=float, default=1.0, help='pass if at most this %% of pixels exceed --threshold')
    ap.add_argument('--min-ssim', type=float, default=None, help='pass only if SSIM(lightness) >= this')
    args = ap.parse_args(argv)
    try:
        if args.write_analytic:
            scene, out = args.write_analytic
            parity_lib.write_image(out, references.SCENES[scene](args.width, args.height))
            print(out)
            return 0
        if args.analytic:
            if len(args.images) != 1:
                ap.error('--analytic takes exactly one TEST image')
            test = args.images[0]
            img = parity_lib.read_image(test)
            ref = (args.out or os.path.splitext(test)[0]) + f'.analytic_{args.analytic}.png'
            parity_lib.write_png(ref, references.SCENES[args.analytic](img.shape[1], img.shape[0]))
        else:
            if len(args.images) != 2:
                ap.error('give REFERENCE and TEST images')
            ref, test = args.images
        result = parity_lib.compare_files(ref, test, args.out, args.threshold, args.max_mean, args.max_over_pct,
                                          args.min_ssim)
    except (OSError, ValueError) as e:
        print(json.dumps({'ok': False, 'error': str(e)}, indent=2))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
