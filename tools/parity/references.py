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

lit_transfer (build_transfer_scene): the same camera and plane; emission =
    a grey value per patch, 32 columns: column i (u in [i/32, (i+1)/32))
    holds linear i/31 in the top half (v > 0.5) and 0.05 * i/31 in the
    bottom half. The expected pixel is Blender's Standard view transform:
    clip to 0..1, then the piecewise sRGB encoding (IEC 61966-2-1), rounded
    to 8 bits. Patches are compared at their centres (transfer_patches).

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


TRANSFER_COLUMNS = 32
TRANSFER_LOW_SCALE = 0.05


def srgb_encode(linear):
    """Piecewise sRGB encoding of linear values clipped to 0..1 (float)."""
    c = np.clip(np.asarray(linear, dtype=np.float64), 0.0, 1.0)
    return np.where(c < 0.0031308, c * 12.92, 1.055 * np.power(c, 1.0 / 2.4) - 0.055)


def transfer_values():
    """Linear emission per patch: (top row of 32, bottom row of 32)."""
    full = np.arange(TRANSFER_COLUMNS) / (TRANSFER_COLUMNS - 1)
    return full, full * TRANSFER_LOW_SCALE


def transfer_expected8():
    """Expected 8-bit value per patch, (top, bottom), Standard view transform."""
    top, bottom = transfer_values()
    return (np.rint(srgb_encode(top) * 255).astype(int), np.rint(srgb_encode(bottom) * 255).astype(int))


def lit_transfer(width=512, height=512):
    """uint8 RGB image (top row first) of the lit_transfer parity scene."""
    u = (np.arange(width) + 0.5) / width
    v = 1.0 - (np.arange(height) + 0.5) / height
    col = np.floor(u * TRANSFER_COLUMNS) / (TRANSFER_COLUMNS - 1)
    lin = np.where(v[:, None] > 0.5, col[None, :], col[None, :] * TRANSFER_LOW_SCALE)
    img = np.rint(srgb_encode(lin) * 255).astype(np.uint8)
    return np.repeat(img[:, :, None], 3, axis=2)


def transfer_patches(rgb8):
    """Median 8-bit value (mean of R, G, B) of the central half of every patch:
    (top, bottom) arrays of 32. Patch edges are skipped so that sampling and
    rasterisation differences at the boundaries do not count."""
    img = np.asarray(rgb8, dtype=np.float64)
    if img.ndim == 3:
        img = img[:, :, :3].mean(axis=2)
    h, w = img.shape
    pw = w / TRANSFER_COLUMNS
    out = []
    for y0, y1 in ((h * 0.125, h * 0.375), (h * 0.625, h * 0.875)):
        row = []
        for i in range(TRANSFER_COLUMNS):
            x0, x1 = int(round((i + 0.25) * pw)), int(round((i + 0.75) * pw))
            row.append(float(np.median(img[int(round(y0)):int(round(y1)), x0:max(x1, x0 + 1)])))
        out.append(np.array(row))
    return out[0], out[1]


def compare_transfer(rgb8, tolerance=1.0):
    """Patch-centre comparison with the Standard view transform. Returns a dict
    with ok, the worst error in 8-bit steps, where it is, and every patch."""
    exp_top, exp_bottom = transfer_expected8()
    got_top, got_bottom = transfer_patches(rgb8)
    err_top, err_bottom = got_top - exp_top, got_bottom - exp_bottom
    worst = max(np.abs(err_top).max(), np.abs(err_bottom).max())
    where = None
    for name, err, lin in (('top', err_top, transfer_values()[0]), ('bottom', err_bottom, transfer_values()[1])):
        i = int(np.abs(err).argmax())
        if abs(err[i]) == worst:
            where = {'half': name, 'column': i, 'linear': float(lin[i]), 'error_steps': float(err[i])}
            break
    return {'ok': bool(worst <= tolerance), 'tolerance_steps': tolerance, 'max_error_steps': float(worst),
            'worst': where, 'patches_over_tolerance': int((np.abs(err_top) > tolerance).sum()
                                                          + (np.abs(err_bottom) > tolerance).sum()),
            'expected': {'top': exp_top.tolist(), 'bottom': exp_bottom.tolist()},
            'measured': {'top': got_top.tolist(), 'bottom': got_bottom.tolist()}}


SCENES = {'npr_twirl': npr_twirl, 'lit_transfer': lit_transfer}
