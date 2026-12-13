"""Fuzion Engine - analytic reference images for parity scenes.

These are computed directly from the scene definition, independently of both
renderers, so a mismatch can be attributed: if Goo Engine and the analytic
image agree but the Krom capture does not, the Fuzion runtime is wrong; if the
analytic image disagrees with Goo Engine, the scene or this reference is.

npr_twirl (tools/baseline/fuzion_baseline.py, build_twirl_scene):
    orthographic camera, ortho scale 2, looking down at a 2x2 plane with UVs
    0..1 that exactly fills a square frame; emission colour =
    Checker(scale S, white/black) sampled at Twirl(UV, centre (0.5, 0.5),
    amount A). Pixel centres are sampled (no anti-aliasing), so every pixel is
    exactly black or white.

Twirl is evaluated with the polar form used by Goo Engine's node (angle about
the centre increased by distance * amount), written here from that
definition; the runtime shader fz_twirl uses an equivalent rotation-matrix
form, see tools/tests/unit_tests.py. Checker follows Blender's GPU checker
texture: cells of size 1/S, with colour 1 where the x and y cell indices
have different parity (z = 0).
"""
import numpy as np


def twirl_polar(u, v, cx, cy, amount):
    dx, dy = u - cx, v - cy
    r = np.hypot(dx, dy)
    ang = np.arctan2(dy, dx) + r * amount
    return cx + r * np.cos(ang), cy + r * np.sin(ang)


def checker(x, y, scale):
    px = (x * scale + 0.000001) * 0.999999
    py = (y * scale + 0.000001) * 0.999999
    xi = np.abs(np.floor(px)).astype(np.int64)
    yi = np.abs(np.floor(py)).astype(np.int64)
    return (xi % 2) != (yi % 2)  # True -> Color1 (white)


def npr_twirl(width=512, height=512, amount=8.0, scale=8.0, center=(0.5, 0.5)):
    """uint8 RGB image (top row first) of the npr_twirl parity scene."""
    u = (np.arange(width) + 0.5) / width
    v = 1.0 - (np.arange(height) + 0.5) / height  # image row 0 is the top of the frame (v = 1)
    uu, vv = np.meshgrid(u, v)
    tx, ty = twirl_polar(uu, vv, center[0], center[1], amount)
    white = checker(tx, ty, scale)
    img = np.where(white[:, :, None], 255, 0).astype(np.uint8)
    return np.repeat(img, 3, axis=2)


SCENES = {'npr_twirl': npr_twirl}
