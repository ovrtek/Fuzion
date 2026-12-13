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

lit_s2r_<lights>_<renderer> (build_s2r_scene, Phase 3 M1): the same camera
    above a sphere (centre and radius in the report) standing on a plane at
    z = 0; both Diffuse BSDF -> Shader to RGB -> Emission, so the pixel is
    albedo * (sum of Goo's diffuse light + world colour), no shadows. The
    lights are evaluated with tools/parity/light_model.py (Goo's units,
    sphere integral, distance window, spot cone), from the light records the
    harness takes from Blender for each probe state (lit_s2r). The sphere
    uses its exact normal; the exported mesh's interpolated normals differ by
    less than an 8-bit step except along the silhouette.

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


def _pixel_grid(width, height, ortho_scale=2.0):
    """World x, y at pixel centres of an orthographic camera looking down -Z
    (row 0 at the top)."""
    half = ortho_scale / 2.0
    x = -half + (np.arange(width) + 0.5) * (ortho_scale / width)
    y = half - (np.arange(height) + 0.5) * (ortho_scale / height)
    return np.meshgrid(x, y)


def s2r_geometry(sphere, width=512, height=512, ortho_scale=2.0):
    """Position, normal and which surface (True = sphere) at each pixel."""
    xx, yy = _pixel_grid(width, height, ortho_scale)
    cx, cy, cz = sphere['center']
    r = sphere['radius']
    d2 = (xx - cx) ** 2 + (yy - cy) ** 2
    on_sphere = d2 < r * r
    z_sphere = cz + np.sqrt(np.maximum(r * r - d2, 0.0))
    pos = np.stack([xx, yy, np.where(on_sphere, z_sphere, 0.0)], axis=-1)
    nrm = np.where(on_sphere[..., None], (pos - np.array([cx, cy, cz])) / r, np.array([0.0, 0.0, 1.0]))
    return pos, nrm, on_sphere


def goo_diffuse_light(lights, pos, nrm, threshold=0.01):
    """Sum over the lights of Goo's diffuse light at each point (colour, no
    albedo): l_color * l_diff * diffuse term * visibility (spot cone and
    distance window; no shadows)."""
    import light_model as lm
    total = np.zeros(pos.shape, dtype=np.float64)
    for li in lights:
        kind = li['kind']
        r = lm.light_radius(kind, li.get('radius', 0.1), li.get('sun_angle'))
        l_col = lm.light_color(kind, li['color'], li['energy'], r) * li.get('diffuse_factor', 1.0)
        if kind == 'SUN':
            L = -np.asarray(li['direction'], dtype=np.float64)
            L = L / np.linalg.norm(L)
            nl = nrm @ L
            term = lm.light_diffuse('SUN', nl, r=r)
            vis = 1.0
        else:
            to_light = np.asarray(li['position'], dtype=np.float64) - pos
            dist = np.linalg.norm(to_light, axis=-1)
            nl = np.einsum('...i,...i->...', nrm, to_light) / dist
            term = lm.light_diffuse(kind, nl, dist, r, li.get('soft_falloff', True))
            vis = lm.distance_window(dist, lm.influence_radius(
                li['color'], li['energy'], li.get('diffuse_factor', 1.0), li.get('specular_factor', 1.0),
                threshold, li.get('custom_distance')))
            if kind == 'SPOT':
                vis = vis * lm.spot_mask(to_light, li['forward'], li['right'], li['up'], li['spot_size'],
                                         li['spot_blend'], li.get('scale', (1.0, 1.0, 1.0)))
        total += l_col * (np.asarray(term) * vis)[..., None]
    return total


def lit_s2r(s2r, state='authored', width=512, height=512):
    """Linear radiance of a lit_s2r scene for one probe state (the report's
    's2r' record). Returns (height, width, 3) floats."""
    pos, nrm, on_sphere = s2r_geometry(s2r['sphere'], width, height, s2r['camera'].get('ortho_scale', 2.0))
    light = goo_diffuse_light(s2r['states'][state], pos, nrm, s2r.get('light_threshold', 0.01))
    shaders = s2r.get('closures') or {k: {'exact': True, 'diffuse_albedo': v, 'emission': [0.0, 0.0, 0.0]}
                                      for k, v in s2r['albedo'].items()}
    if not all(m.get('exact') for m in shaders.values()):
        raise ValueError('this scene has a lit-node material without an exact reference (specular, D10)')

    def per_pixel(key):
        return np.where(on_sphere[..., None], np.array(shaders['S2R_Sphere_Mat'][key]),
                        np.array(shaders['S2R_Plane_Mat'][key]))
    # Goo: Shader to RGB of Mix/Add(Diffuse, Emission) = the diffuse closure's
    # weight * albedo * (lights + world) + the emission's weight * emission
    return per_pixel('diffuse_albedo') * (light + np.array(s2r['world'])) + per_pixel('emission')


def lit_s2r8(s2r, state='authored', width=512, height=512):
    """lit_s2r through Blender's Standard view transform, as 8-bit sRGB."""
    return np.rint(srgb_encode(lit_s2r(s2r, state, width, height)) * 255.0).astype(np.uint8)


SCENES = {'npr_twirl': npr_twirl, 'lit_transfer': lit_transfer}
