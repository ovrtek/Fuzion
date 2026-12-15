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
    albedo * (sum of Goo's diffuse light + world colour). In the shadowed
    sets (M2) each light is multiplied by the sphere's hard shadow as Goo
    computes it with soft shadows off, Goo's bias included
    (goo_shadow_visibility); shadow-map filtering is left out, and its edges
    are compared apart (s2r_shadow_edge_band). The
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
import os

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


GOO_SHADOW_BIAS_SCALE = 0.05  # Goo: cube and cascade bias = 0.05 * the light's Bias, in world units


def goo_shadow_offset(li, to_light):
    """How far Goo's shadow bias moves a shaded point towards the light, in
    world units along the light direction (Euclidean).

    Goo's legacy EEVEE (soft shadows off) compares, for point and spot lights,
    the largest axis of the light-to-point vector in the light's own axes
    (its object matrix's normalised right, up and Z columns; sample_cube_shadow
    and eevee_light_matrix_get) minus 0.05 * Bias with the cube shadow map,
    clamped to the shadow clip start; for a sun, the cascade depth minus
    0.05 * Bias. Moving the point towards the light by the offset returned
    here gives exactly the same comparison on an exact shadow map: for a sun
    the depth shrinks by the offset; for a local light the largest axis
    shrinks by offset * (largest axis / length). Records without the light's
    axes are taken as unrotated."""
    bias = GOO_SHADOW_BIAS_SCALE * max(float(li.get('shadow_bias', 1.0)), 0.0)
    if li['kind'] == 'SUN':
        return np.full(to_light.shape[:-1], bias)
    dist = np.linalg.norm(to_light, axis=-1)
    if all(k in li for k in ('right', 'up', 'forward')):
        axes = np.array([li['right'], li['up'], [-c for c in li['forward']]], dtype=np.float64)
        local = to_light @ axes.T
    else:
        local = to_light
    axis = np.max(np.abs(local), axis=-1)
    near = max(float(li.get('clip_start', 0.05)), 1e-8)
    shrink = np.clip(np.minimum(bias, axis - near), 0.0, None)  # Goo: max(near, axis - bias)
    return shrink * dist / np.maximum(axis, 1e-12)


def sphere_blocks(origin, direction, t_max, center, radius, eps=1e-7):
    """True where the segment origin + t * direction, 0 < t < t_max (unit
    direction), passes through the sphere."""
    oc = origin - np.asarray(center, dtype=np.float64)
    b = np.einsum('...i,...i->...', oc, direction)
    c = np.einsum('...i,...i->...', oc, oc) - radius * radius
    disc = b * b - c
    root = np.sqrt(np.maximum(disc, 0.0))
    t1, t2 = -b - root, -b + root
    hit = ((t1 > eps) & (t1 < t_max)) | ((t2 > eps) & (t2 < t_max))
    return (disc >= 0.0) & hit


def goo_shadow_visibility(li, pos, sphere):
    """Hard shadow of the sphere for one light (1 lit, 0 shadowed) as Goo's
    legacy EEVEE gives it with soft shadows off and an exact shadow map: the
    shaded point moved towards the light by Goo's bias (goo_shadow_offset),
    then tested against the sphere. The plane at z = 0 casts no shadow on
    anything above it from lights above it."""
    if not li.get('shadow'):
        return np.ones(pos.shape[:-1])
    if li['kind'] == 'SUN':
        L = -np.asarray(li['direction'], dtype=np.float64)
        L = np.broadcast_to(L / np.linalg.norm(L), pos.shape)
        t_max = np.full(pos.shape[:-1], np.inf)
        to_light = L
    else:
        to_light = np.asarray(li['position'], dtype=np.float64) - pos
        dist = np.linalg.norm(to_light, axis=-1)
        L = to_light / np.maximum(dist, 1e-12)[..., None]
    off = goo_shadow_offset(li, to_light)
    origin = pos + L * off[..., None]
    if li['kind'] != 'SUN':
        t_max = np.maximum(dist - off, 0.0)
    blocked = sphere_blocks(origin, L, t_max, sphere['center'], sphere['radius'])
    return np.where(blocked, 0.0, 1.0)


def s2r_shadow_masks(s2r, state='authored', width=512, height=512):
    """{light name: visibility (height, width)} for the shadow-casting lights
    of a lit_s2r state."""
    if s2r.get('objects'):
        pos, _nrm, _which = cull_geometry(s2r, width, height)
        return {li['name']: cull_shadow_visibility(li, pos, s2r['objects'])
                for li in s2r['states'][state] if li.get('shadow')}
    pos, _nrm, _on = s2r_geometry(s2r['sphere'], width, height, s2r['camera'].get('ortho_scale', 2.0))
    return {li['name']: goo_shadow_visibility(li, pos, s2r['sphere'])
            for li in s2r['states'][state] if li.get('shadow')}


# lit_s2r_cull (Phase 3 M2, D15): objects on the plane z = 0, each a closed
# sphere ('sphere') or the lower half of a sphere, open at the top ('bowl'),
# from the report's s2r.objects: name, shape, center, radius, material,
# backface_culling, stock (a stock Armory material: a shadow caster whose own
# pixels are left out of the comparisons, s2r_exclude_mask).

def _sphere_roots(origin, direction, center, radius):
    oc = origin - np.asarray(center, dtype=np.float64)
    b = np.einsum('...i,...i->...', oc, direction)
    c = np.einsum('...i,...i->...', oc, oc) - radius * radius
    disc = b * b - c
    root = np.sqrt(np.maximum(disc, 0.0))
    return disc >= 0.0, -b - root, -b + root


def cull_geometry(s2r, width=512, height=512):
    """First surface seen at each pixel by the orthographic top-down camera:
    (position, shading normal, object index or -1 for the plane). A bowl is
    seen from inside: its inner surface is a back face, drawn only with
    Backface Culling off and then shaded with the normal flipped, as Goo
    (and Armory, for drawn back faces) shades it; with Backface Culling on
    the camera sees what lies under it."""
    xx, yy = _pixel_grid(width, height, s2r['camera'].get('ortho_scale', 2.0))
    best_z = np.zeros(xx.shape)
    which = np.full(xx.shape, -1, dtype=np.int64)
    nrm = np.zeros(xx.shape + (3,))
    nrm[..., 2] = 1.0
    for i, ob in enumerate(s2r['objects']):
        cx, cy, cz = ob['center']
        r = ob['radius']
        d2 = (xx - cx) ** 2 + (yy - cy) ** 2
        inside = d2 < r * r
        h = np.sqrt(np.maximum(r * r - d2, 0.0))
        if ob['shape'] == 'sphere':
            z, sign = cz + h, 1.0
        elif ob['shape'] == 'bowl':
            if ob.get('backface_culling'):
                continue
            z, sign = cz - h, -1.0
        else:
            raise ValueError(f"unknown shape {ob['shape']!r}")
        hit = inside & (z > best_z)
        best_z = np.where(hit, z, best_z)
        which = np.where(hit, i, which)
        n = np.stack([xx - cx, yy - cy, z - cz], axis=-1) * (sign / r)
        nrm = np.where(hit[..., None], n, nrm)
    pos = np.stack([xx, yy, best_z], axis=-1)
    return pos, nrm, which


def cull_shadow_visibility(li, pos, objects, eps=1e-7):
    """Goo's hard shadow of every object for one light: closed spheres block
    where the ray to the light crosses them; bowls only where it crosses
    their lower half (the part that exists), whichever side it meets (Goo's
    shadow pass draws both sides). The shaded point is moved towards the
    light by Goo's bias first (goo_shadow_offset)."""
    if not li.get('shadow'):
        return np.ones(pos.shape[:-1])
    if li['kind'] == 'SUN':
        L = -np.asarray(li['direction'], dtype=np.float64)
        L = np.broadcast_to(L / np.linalg.norm(L), pos.shape)
        to_light = L
    else:
        to_light = np.asarray(li['position'], dtype=np.float64) - pos
        dist = np.linalg.norm(to_light, axis=-1)
        L = to_light / np.maximum(dist, 1e-12)[..., None]
    off = goo_shadow_offset(li, to_light)
    origin = pos + L * off[..., None]
    t_max = np.full(pos.shape[:-1], np.inf) if li['kind'] == 'SUN' else np.maximum(dist - off, 0.0)
    blocked = np.zeros(pos.shape[:-1], dtype=bool)
    for ob in objects:
        real, t1, t2 = _sphere_roots(origin, L, ob['center'], ob['radius'])
        ok1 = (t1 > eps) & (t1 < t_max)
        ok2 = (t2 > eps) & (t2 < t_max)
        if ob['shape'] == 'bowl':
            cz = ob['center'][2]
            ok1 &= origin[..., 2] + t1 * L[..., 2] <= cz
            ok2 &= origin[..., 2] + t2 * L[..., 2] <= cz
        blocked |= real & (ok1 | ok2)
    return np.where(blocked, 0.0, 1.0)


def s2r_exclude_mask(s2r, state='authored', width=512, height=512):
    """Pixels the comparisons leave out (the stock-material objects of the
    cull scene, whose shading is Armory's own), or None."""
    if not s2r.get('objects') or not any(ob.get('stock') for ob in s2r['objects']):
        return None
    _pos, _nrm, which = cull_geometry(s2r, width, height)
    stock = [i for i, ob in enumerate(s2r['objects']) if ob.get('stock')]
    return np.isin(which, stock)


def lit_cull(s2r, state='authored', width=512, height=512):
    """Linear radiance of the cull scene: albedo * (shadowed Goo diffuse light
    of every light + world colour) per lit-node surface; stock objects are
    filled with their own albedo * world (left out of the comparisons)."""
    pos, nrm, which = cull_geometry(s2r, width, height)
    light = np.zeros(pos.shape, dtype=np.float64)
    for li in s2r['states'][state]:
        light += goo_diffuse_light([li], pos, nrm, s2r.get('light_threshold', 0.01)) * \
            cull_shadow_visibility(li, pos, s2r['objects'])[..., None]
    shaders = s2r['closures']
    albedo = np.zeros(pos.shape)
    emission = np.zeros(pos.shape)
    for i, ob in [(-1, {'material': 'S2R_Plane_Mat'})] + list(enumerate(s2r['objects'])):
        mask = (which == i)[..., None]
        if ob.get('stock'):
            albedo = np.where(mask, np.array(ob.get('albedo', (0.5, 0.5, 0.5))), albedo)
            continue
        m = shaders[ob['material']]
        if not m.get('exact'):
            raise ValueError(f"material {ob['material']} has no exact reference (specular, D10)")
        albedo = np.where(mask, np.array(m['diffuse_albedo']), albedo)
        emission = np.where(mask, np.array(m['emission']), emission)
    stock = s2r_exclude_mask(s2r, state, width, height)
    if stock is not None:
        light = np.where(stock[..., None], 0.0, light)
    return albedo * (light + np.array(s2r['world'])) + emission


def dilate(mask, px):
    """Square dilation of a boolean mask by px pixels (no SciPy)."""
    out = mask.copy()
    h, w = mask.shape
    for dy in range(-px, px + 1):
        for dx in range(-px, px + 1):
            src = mask[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]
            out[max(0, dy):h - max(0, -dy), max(0, dx):w - max(0, -dx)] |= src
    return out


def s2r_shadow_edge_band(s2r, state='authored', width=512, height=512, px=3):
    """Pixels within px of a shadow boundary of any shadow-casting light
    (plan 6.4: shadow edges are measured apart, PCF and EEVEE filters
    differ). The boundary is where a light's analytic visibility changes
    between neighbouring pixels; a light that adds nothing visible there
    still counts (the band is about shadow-map filtering, not brightness)."""
    band = np.zeros((height, width), dtype=bool)
    for vis in s2r_shadow_masks(s2r, state, width, height).values():
        edge = np.zeros_like(band)
        dx = vis[:, 1:] != vis[:, :-1]
        dy = vis[1:, :] != vis[:-1, :]
        edge[:, 1:] |= dx
        edge[:, :-1] |= dx
        edge[1:, :] |= dy
        edge[:-1, :] |= dy
        band |= edge
    return dilate(band, px) if band.any() else band


# --------------------------------------------------------------------------
# C18 scenes (SDK patch 0014; D16, D17): horizontal panels at depths either
# side of an orthographic camera's stock and corrected clip planes. Which
# panel a pixel shows depends on the planes and the view box the engine
# uses, so the reference is drawn for a given camera model:
#   'krom'  what the Fuzion SDK should export (c18['expected_fuzion'])
#   'goo'   Blender's camera (clip start/end, box with the lens shift), what
#           Goo Engine renders
#   a dict  {'ortho': [l, r, b, t], 'near_plane': n, 'far_plane': f}
# --------------------------------------------------------------------------
def quad_camera(s2r, which='krom', state='authored'):
    """The camera of `state` (a state may move it: camera_states, and turn
    it: camera_axes, its right, up and forward axes in world space)."""
    c18 = s2r['c18']
    cam = c18['camera']
    model = which if isinstance(which, dict) else \
        (cam['corrected'] if which == 'goo' else c18['expected_fuzion'])
    location = (s2r.get('camera_states') or {}).get(state) or cam['location']
    axes = (s2r.get('camera_axes') or {}).get(state) or \
        {'right': [1.0, 0.0, 0.0], 'up': [0.0, 1.0, 0.0], 'forward': [0.0, 0.0, -1.0]}
    return {'location': location, 'box': list(model['ortho']), 'near': model['near_plane'],
            'far': model['far_plane'], 'right': list(axes['right']), 'up': list(axes['up']),
            'forward': list(axes['forward'])}


def _top_down(cam):
    """Raises unless `cam` looks straight down (any turn about its view axis)."""
    if np.dot(cam['forward'], [0.0, 0.0, -1.0]) < 1.0 - 1e-6:
        raise ValueError(f"a top-down camera is needed here; this one looks along {cam['forward']}")


def quad_geometry(s2r, width=512, height=512, which='krom', state='authored'):
    """(position, normal, panel index or -1 where no panel is drawn) of the
    top-down orthographic camera `which` (quad_camera) in `state`. A panel is
    drawn where its depth (camera height - z) lies within the near and far
    planes; the nearest drawn panel wins (behind-the-camera depths are
    negative)."""
    cam = quad_camera(s2r, which, state)
    _top_down(cam)
    l, r, b, t = cam['box']
    cx, cy, cz = cam['location']
    u = l + (np.arange(width) + 0.5) * ((r - l) / width)
    v = t - (np.arange(height) + 0.5) * ((t - b) / height)
    uu, vv = np.meshgrid(u, v)
    rx, ry = cam['right'][0], cam['right'][1]
    ux, uy = cam['up'][0], cam['up'][1]
    xx = cx + uu * rx + vv * ux
    yy = cy + uu * ry + vv * uy
    best = np.full(xx.shape, np.inf)
    which_q = np.full(xx.shape, -1, dtype=np.int64)
    zz = np.zeros(xx.shape)
    for i, q in enumerate(s2r['quads']):
        d = cz - q['z']
        if not cam['near'] <= d <= cam['far']:
            continue
        inside = np.zeros(xx.shape, dtype=bool)
        for x0, x1, y0, y1 in q['rects']:
            inside |= (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
        hit = inside & (d < best)
        best = np.where(hit, d, best)
        which_q = np.where(hit, i, which_q)
        zz = np.where(hit, q['z'], zz)
    pos = np.stack([xx, yy, zz], axis=-1)
    nrm = np.zeros(pos.shape)
    nrm[..., 2] = 1.0
    return pos, nrm, which_q


def quad_masks(s2r, width=512, height=512, which='krom', state='authored'):
    """{'empty': no panel drawn, 'stock': a stock-material panel drawn,
    'which': panel index map} for the camera `which` in `state`."""
    _pos, _nrm, wq = quad_geometry(s2r, width, height, which, state)
    stock = [i for i, q in enumerate(s2r['quads']) if q.get('stock')]
    return {'empty': wq < 0, 'stock': np.isin(wq, stock), 'which': wq}


# --------------------------------------------------------------------------
# C20 (stock Armory): the World background in an orthographic view. Iron
# draws it as a unit sphere (ConstData.skydomePos/skydomeIndices) centred
# SKY_DOME_DROP below the camera and scaled to SKY_DOME_SCALE x the camera's
# far plane (Uniforms.hx, _skydomeMatrix), cull mode 'clockwise' (the inner
# faces), depth test 'less', no depth write. A top-down orthographic camera
# sees only the part of the sphere's lower inner surface that lies inside
# its clip range: a ring just inside the sphere's radius.
# --------------------------------------------------------------------------
SKY_DOME_DROP = 3.5
SKY_DOME_SCALE = 0.95


def sky_dome_mesh(sdk):
    """(vertices (n, 3), triangles (m, 3)) of Iron's sky dome, read from the
    SDK copy's iron/data/ConstData.hx."""
    import re
    path = os.path.join(sdk, 'armory', 'Sources', 'iron', 'data', 'ConstData.hx')
    with open(path, encoding='utf-8') as f:
        text = f.read()

    def arr(name):
        m = re.search(r'static var ' + name + r'\s*=\s*\[([^\]]*)\]', text)
        if not m:
            raise ValueError(f'{name} not found in {path}')
        return [float(x) for x in m.group(1).split(',') if x.strip()]
    return np.array(arr('skydomePos')).reshape(-1, 3), np.array(arr('skydomeIndices'), dtype=np.int64).reshape(-1, 3)


def sky_dome_depth(mesh, cam, width=512, height=512):
    """View depth per pixel of the dome's lower inner surface (the faces the
    'clockwise' cull keeps for a camera looking down), inf where the pixel's
    ray misses it; `cam` as quad_camera gives it."""
    pos, tri = mesh[0], mesh[1]
    if 'right' in cam and np.dot(cam['right'], [1.0, 0.0, 0.0]) < 1.0 - 1e-6:
        raise ValueError('sky_dome_depth: a camera turned about its view axis needs sky_dome_rays')
    l, r, b, t = cam['box']
    cx, cy, cz = cam['location']
    centre = np.array([cx, cy, cz - SKY_DOME_DROP])
    v = centre + SKY_DOME_SCALE * cam['far'] * pos
    xs = cx + l + (np.arange(width) + 0.5) * ((r - l) / width)
    ys = cy + t - (np.arange(height) + 0.5) * ((t - b) / height)
    depth = np.full((height, width), np.inf)
    for i0, i1, i2 in tri:
        p0, p1, p2 = v[i0], v[i1], v[i2]
        n = np.cross(p1 - p0, p2 - p0)
        if np.dot(n, (p0 + p1 + p2) / 3.0 - centre) < 0:
            n = -n  # outward
        if n[2] >= 0:  # seen from outside, or edge-on: culled
            continue
        ix = np.nonzero((xs >= min(p0[0], p1[0], p2[0])) & (xs <= max(p0[0], p1[0], p2[0])))[0]
        iy = np.nonzero((ys >= min(p0[1], p1[1], p2[1])) & (ys <= max(p0[1], p1[1], p2[1])))[0]
        d = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
        if not len(ix) or not len(iy) or abs(d) < 1e-12:
            continue
        X, Y = np.meshgrid(xs[ix], ys[iy])
        w0 = ((p1[1] - p2[1]) * (X - p2[0]) + (p2[0] - p1[0]) * (Y - p2[1])) / d
        w1 = ((p2[1] - p0[1]) * (X - p2[0]) + (p0[0] - p2[0]) * (Y - p2[1])) / d
        w2 = 1.0 - w0 - w1
        z = w0 * p0[2] + w1 * p1[2] + w2 * p2[2]
        dd = np.where((w0 >= 0) & (w1 >= 0) & (w2 >= 0), cz - z, np.inf)
        depth[np.ix_(iy, ix)] = np.minimum(depth[np.ix_(iy, ix)], dd)
    return depth


def sky_dome_mesh_normals(sdk):
    """(vertices, triangles, vertex normals) of Iron's sky dome: the normals
    (ConstData.skydomeNor) are what the world vertex shader passes on, and the
    world fragment shader's direction is -normalize(normal)."""
    import re
    pos, tri = sky_dome_mesh(sdk)
    path = os.path.join(sdk, 'armory', 'Sources', 'iron', 'data', 'ConstData.hx')
    with open(path, encoding='utf-8') as f:
        text = f.read()
    m = re.search(r'static var skydomeNor\s*=\s*\[([^\]]*)\]', text)
    if not m:
        raise ValueError(f'skydomeNor not found in {path}')
    nor = np.array([float(x) for x in m.group(1).split(',') if x.strip()]).reshape(-1, 3)
    if nor.shape != pos.shape:
        raise ValueError(f'skydomeNor has {len(nor)} normals for {len(pos)} vertices')
    return pos, tri, nor


def sky_dome_rays(mesh, cam, width=512, height=512):
    """Stock Armory's sky dome seen by any camera: per pixel, (view depth of
    the dome's visible inner surface, inf where no ray meets it; the world
    shader's direction there, -normalize of the interpolated vertex normal).

    `mesh` from sky_dome_mesh_normals; `cam`: location, right, up, forward
    (world axes), far, and either 'box' (orthographic: parallel rays from
    the image plane) or 'fov' (perspective, square pixels: rays from the
    camera). The dome is the unit mesh scaled to SKY_DOME_SCALE x far and
    centred SKY_DOME_DROP below the camera (Iron's _skydomeMatrix); the
    rays start inside it, so each meets one inner face (the 'clockwise'
    cull keeps those)."""
    pos, tri, nor = mesh
    loc = np.asarray(cam['location'], dtype=np.float64)
    right, up, fwd = (np.asarray(cam[k], dtype=np.float64) for k in ('right', 'up', 'forward'))
    centre = loc - np.array([0.0, 0.0, SKY_DOME_DROP])
    v = centre + SKY_DOME_SCALE * cam['far'] * pos
    xs = (np.arange(width) + 0.5) / width
    ys = (np.arange(height) + 0.5) / height
    X, Y = np.meshgrid(xs, ys)
    if 'fov' in cam and cam['fov'] is not None:
        tan = np.tan(cam['fov'] / 2.0)
        sx = (2.0 * X - 1.0) * tan * (width / height)
        sy = (1.0 - 2.0 * Y) * tan
        d = fwd + sx[..., None] * right + sy[..., None] * up
        d /= np.linalg.norm(d, axis=-1, keepdims=True)
        o = np.broadcast_to(loc, d.shape)
    else:
        l, r, b, t = cam['box']
        uu = l + X * (r - l)
        vv = t - Y * (t - b)
        o = loc + uu[..., None] * right + vv[..., None] * up
        d = np.broadcast_to(fwd, o.shape)
    persp = 'fov' in cam and cam['fov'] is not None
    best = np.full((height, width), np.inf)
    direction = np.zeros((height, width, 3))
    for i0, i1, i2 in tri:
        p0, p1, p2 = v[i0], v[i1], v[i2]
        e1, e2 = p1 - p0, p2 - p0
        nf = np.cross(e1, e2)
        if np.dot(nf, (p0 + p1 + p2) / 3.0 - centre) < 0:
            nf = -nf  # outward
        # Only inner faces are drawn: a ray leaving the sphere through the face
        inner = np.einsum('...k,k->...', d, nf) > 0.0
        pv = np.cross(d, e2)
        det = pv @ e1
        ok = np.abs(det) > 1e-12
        inv = np.where(ok, 1.0 / np.where(ok, det, 1.0), 0.0)
        tv = o - p0
        bu = np.einsum('...k,...k->...', tv, pv) * inv
        qv = np.cross(tv, e1)
        bv = np.einsum('...k,...k->...', d, qv) * inv
        tt = (qv @ e2) * inv
        # Orthographic rays are whole lines (the clip range decides, and it
        # may begin behind the camera); perspective rays start at the camera
        hit = ok & inner & (bu >= 0.0) & (bv >= 0.0) & (bu + bv <= 1.0) & ((tt > 0.0) | (not persp)) & \
            (np.abs(tt) < np.abs(best))
        if not hit.any():
            continue
        best = np.where(hit, tt, best)
        n = (1.0 - bu - bv)[..., None] * nor[i0] + bu[..., None] * nor[i1] + bv[..., None] * nor[i2]
        direction = np.where(hit[..., None], -n, direction)
    depth = best * np.einsum('...k,k->...', d, fwd)
    norm = np.linalg.norm(direction, axis=-1, keepdims=True)
    direction = np.where(norm > 0, direction / np.where(norm > 0, norm, 1.0), 0.0)
    return depth, direction


def env_cells(direction, cells):
    """Armory's envMapEquirect (std/math.glsl) on cells of an equirectangular
    image: (column, row from the top, distance from the nearest cell edge in
    texels of a `px`-texel cell is left to the caller: here in cell units)
    for directions (..., 3)."""
    cols, rows = cells
    d = np.asarray(direction, dtype=np.float64)
    z = np.clip(d[..., 2] / np.maximum(np.linalg.norm(d, axis=-1), 1e-12), -1.0, 1.0)
    phi = np.arccos(z)
    theta = np.arctan2(-d[..., 1], d[..., 0]) + np.pi
    u = (theta / (2.0 * np.pi)) % 1.0 * cols
    v = phi / np.pi * rows
    margin = np.minimum.reduce([u - np.floor(u), np.ceil(u) - u, v - np.floor(v), np.ceil(v) - v])
    return np.floor(u).astype(np.int64) % cols, np.minimum(np.floor(v).astype(np.int64), rows - 1), margin


def sky_dome_visible(s2r, mesh, renderer, width=512, height=512, which='krom', state='authored'):
    """Pixels where stock Armory's World background shows in a C18 scene.
    Forward draws it after the meshes: it shows where it lies inside the
    planes and nearer than every panel. Deferred draws it after the light
    pass and before the 'fz_forward' pass (patch 0003): lit-node panels are
    drawn over it, so only empty pixels and a stock (G-buffer) panel behind
    it show it."""
    cam = quad_camera(s2r, which, state)
    _pos, _nrm, wq = quad_geometry(s2r, width, height, which, state)
    dome = sky_dome_depth(mesh, cam, width, height)
    inside = (dome >= cam['near']) & (dome <= cam['far'])
    z = np.array([q['z'] for q in s2r['quads']])
    panel = np.where(wq >= 0, cam['location'][2] - z[np.maximum(wq, 0)], np.inf)
    if renderer == 'forward':
        return inside & (dome < panel)
    stock = np.isin(wq, [i for i, q in enumerate(s2r['quads']) if q.get('stock')])
    return inside & ((wq < 0) | (stock & (dome < panel)))


def lit_quads(s2r, state='authored', width=512, height=512, which='krom'):
    """Linear radiance of a C18 scene: lit-node panels as their closures
    (Emission, or Diffuse lit by the state's lights and the world); a stock
    panel and the empty background are filled with their colour and the
    world colour (both left out of the comparisons, quad_masks)."""
    pos, nrm, wq = quad_geometry(s2r, width, height, which, state)
    world = np.array(s2r['world'])
    light = goo_diffuse_light(s2r['states'][state], pos, nrm, s2r.get('light_threshold', 0.01))
    out = np.broadcast_to(world, pos.shape).copy()
    for i, q in enumerate(s2r['quads']):
        mask = (wq == i)[..., None]
        if q.get('stock'):
            out = np.where(mask, np.array(q['emission']), out)
            continue
        m = s2r['closures'][q['material']]
        out = np.where(mask, np.array(m['diffuse_albedo']) * (light + world) + np.array(m['emission']), out)
    return out


def lit_quads8(s2r, state='authored', width=512, height=512, which='krom'):
    return np.rint(srgb_encode(lit_quads(s2r, state, width, height, which)) * 255.0).astype(np.uint8)


# --------------------------------------------------------------------------
# Shader Info, gate 2a (Phase 3 M2 part 2 step 2; SHADER_INFO_PLAN.md 1.2):
# Goo's Shader Info node (calc_shader_info in Goo 4.4.3's legacy engine, read
# for its behaviour, not copied), for every light (Goo's default groups):
#   Diffuse Shading      sum of l_color * l_diff * diffuse term (no visibility)
#   Half-lambert factor  sum of 0.5 * N.L + 0.5 (a sum, not an average)
#   Cast Shadows         1 - sum((1 - window * cone * shadow) * w) / max(sum w, 1),
#                        w = max(l_color) * l_diff
#   Ambient Lighting     the world's diffuse light (a uniform world: colour *
#                        strength)
# The report's s2r.info: materials {name: output, scale, times, ramp,
# albedo}, ground [{x: [x0, x1], material}]; the spheres are s2r.objects,
# as in the cull scene. A material's 'output' 'S2R' is a Shader to RGB of a
# Diffuse BSDF of its albedo (no Shader Info), optionally times a Shader
# Info output.
#
# Negative controls (SHADER_INFO_PLAN.md 6.1): the same terms with one of
# Goo's rules broken; each must fail the comparisons of the scenes it
# changes, so the comparisons can tell them apart.
# --------------------------------------------------------------------------
INFO_MUTATIONS = {
    'shadowed_diffuse': 'Diffuse Shading multiplied by the visibility (shadow, cone, window)',
    'cone_ignored': 'Cast Shadows without the spot cone and the distance window',
    'averaged_half_lambert': 'Half-lambert factor averaged over the lights',
    'sum_denominator': 'Cast Shadows divided by sum(w) instead of max(sum(w), 1)',
    # Not a Shader Info rule: C21's stock behaviour (Background Strength
    # ignored) in the lit-node world term, so that the Strength-2 worlds of
    # the Shader Info scenes are shown to be measured
    'world_strength_ignored': 'the world term (Ambient Lighting, Shader to RGB) without the Background Strength',
    # Gate 2b (D26; SHADER_INFO_PLAN.md 14.4): Goo's light-group rules broken
    'groups_ignored': 'light groups ignored: every light lights every Shader Info node, with its shadows',
    'light_set_for_shadows': 'the light set used as the shadow set (Ignore Shadows of every kind lost)',
    'unshadowed_in_sums': 'lights outside the shadow set kept in Cast Shadows\' sums, as unshadowed',
    'material_set_for_own': 'the material\'s groups used for a node with Use Own Light Groups',
    'ignore_shadow_ignored': 'Ignore Shadows of named groups ignored',
    'ignore_default_shadow_ignored': 'Ignore Default Group Shadows ignored',
    'sign_bit_dropped': 'the group test without bit 31 of each word (signed 32-bit words read unsigned and cut)',
    'upper_words_dropped': 'the group test on words 0 and 1 only (the second ivec4 lost)',
}
GROUP_MUTATIONS = ('groups_ignored', 'light_set_for_shadows', 'unshadowed_in_sums', 'material_set_for_own',
                   'ignore_shadow_ignored', 'ignore_default_shadow_ignored', 'sign_bit_dropped',
                   'upper_words_dropped')


# --------------------------------------------------------------------------
# Light groups, gate 2b (D26). The report's s2r.info.groups records, from
# the scene, each light's named groups and Use Default Group ('lights'), and
# each material's groups and those of its Shader Info node ('materials':
# {name: {'material': owner, 'own': owner or None}}, an owner being
# {'groups': [[name, ignore_shadow]], 'use_default', 'ignore_default_shadow'};
# 'own' is set when the node has Use Own Light Groups on). The sets are
# derived here from Goo's rules, independently of the exporter
# (engine/fuzion_armory/groups.py): the names on the scene's lights, sorted
# by code point, get bits 0..126 in that order (the 128th name shares the
# default group's bit, later names get none), the default group bit 127; bit
# b is bit b % 32 of word b // 32. A light reaches a node's light loop when
# their sets share a bit, and counts in Cast Shadows' sums only when it also
# shares one with the node's shadow set (Goo's calc_shader_info, read for
# its behaviour). Without a groups record every light and owner is in the
# default group only (gate 2a).
# --------------------------------------------------------------------------
GROUP_WORD_BITS, GROUP_DEFAULT_BIT, GROUP_MAX_NAMED = 32, 127, 127


def group_numbering(groups):
    names = sorted({n for li in groups['lights'].values() for n in li.get('names') or ()})
    out = {}
    for i, n in enumerate(names):
        if i <= GROUP_MAX_NAMED:
            out[n] = i if i < GROUP_MAX_NAMED else GROUP_DEFAULT_BIT
    return out


def group_words(bits):
    w = [0, 0, 0, 0]
    for b in bits:
        w[b // GROUP_WORD_BITS] |= 1 << (b % GROUP_WORD_BITS)
    return w


def group_light_words(numbering, rec):
    bits = {numbering[n] for n in rec.get('names') or () if n in numbering}
    if rec.get('use_default', True):
        bits.add(GROUP_DEFAULT_BIT)
    return group_words(bits)


def group_owner_words(numbering, rec, mutate=None):
    """(light words, shadow words) of a material or node record."""
    light, shadow = set(), set()
    for name, ignore in rec.get('groups') or ():
        b = numbering.get(name)
        if b is None:
            continue
        light.add(b)
        if not ignore or mutate == 'ignore_shadow_ignored':
            shadow.add(b)
    if rec.get('use_default', True):
        light.add(GROUP_DEFAULT_BIT)
        if not rec.get('ignore_default_shadow') or mutate == 'ignore_default_shadow_ignored':
            shadow.add(GROUP_DEFAULT_BIT)
    if mutate == 'light_set_for_shadows':
        shadow = set(light)
    return group_words(light), group_words(shadow)


def groups_meet(a, b, mutate=None):
    words = range(2) if mutate == 'upper_words_dropped' else range(4)
    mask = 0x7FFFFFFF if mutate == 'sign_bit_dropped' else 0xFFFFFFFF
    return any(a[i] & b[i] & mask for i in words)


def default_groups(light_names, materials):
    owner = {'groups': [], 'use_default': True, 'ignore_default_shadow': False}
    return {'lights': {n: {'names': [], 'use_default': True} for n in light_names},
            'materials': {m: {'material': owner, 'own': None} for m in materials}}


def node_light_roles(info, material, light_names, mutate=None):
    """{light name: 'shadow' (in the node's light and shadow sets), 'lit'
    (light set only: Diffuse Shading and Half-lambert factor, not Cast
    Shadows' sums) or None (neither: no output)} for the Shader Info node of
    `material`."""
    if mutate == 'groups_ignored':
        return {n: 'shadow' for n in light_names}
    groups = info.get('groups') or default_groups(light_names, [material])
    numbering = group_numbering(groups)
    m = groups['materials'][material]
    owner = m['own'] if m.get('own') and mutate != 'material_set_for_own' else m['material']
    ls, ss = group_owner_words(numbering, owner, mutate)
    out = {}
    for n in light_names:
        lw = group_light_words(numbering, groups['lights'][n])
        out[n] = None if not groups_meet(lw, ls, mutate) else ('shadow' if groups_meet(lw, ss, mutate) else 'lit')
    return out


def group_excluded_lights(s2r):
    """Names of the lights no Shader Info node of a light-group scene meets
    (node_light_roles None for every material): Goo lights nothing with them,
    so leaving one out cannot change the reference. [] without light groups."""
    info = s2r.get('info') or {}
    groups = info.get('groups')
    if not groups:
        return []
    names = sorted(groups['lights'])
    roles = [node_light_roles(info, m, names) for m in sorted(groups['materials'])]
    return [n for n in names if all(r[n] is None for r in roles)]


def with_light_in_default_group(s2r, name):
    """A copy of a light-group scene record with light `name` also in Goo's
    default group: what the reference would show if the game lit the
    default-group materials with a light its groups exclude."""
    import copy
    out = copy.deepcopy(s2r)
    out['info']['groups']['lights'][name]['use_default'] = True
    return out


def shader_info_terms(lights, pos, nrm, objects=None, threshold=0.01, mutate=None, roles=None):
    """Goo's Shader Info outputs (but Ambient Lighting) at each point: a dict
    of arrays over pos's leading shape (Diffuse Shading with a last axis of
    3). Shadows are Goo's hard shadows of `objects` (cull_shadow_visibility)
    for lights that cast them. `roles`: node_light_roles (None: every light
    in both sets). `mutate`: one of INFO_MUTATIONS (negative controls)."""
    import light_model as lm
    shape = pos.shape[:-1]
    diffuse = np.zeros(pos.shape, dtype=np.float64)
    hl = np.zeros(shape)
    cast_sum, wsum = np.zeros(shape), 0.0
    for li in lights:
        role = 'shadow' if roles is None else roles.get(li['name'])
        if role is None:  # shares no light group with the node: Goo skips it
            continue
        kind = li['kind']
        r = lm.light_radius(kind, li.get('radius', 0.1), li.get('sun_angle'))
        l_col = lm.light_color(kind, li['color'], li['energy'], r) * li.get('diffuse_factor', 1.0)
        if kind == 'SUN':
            L = -np.asarray(li['direction'], dtype=np.float64)
            nl = nrm @ (L / np.linalg.norm(L))
            term = lm.light_diffuse('SUN', nl, r=r)
            atten = np.ones(shape)
        else:
            to_light = np.asarray(li['position'], dtype=np.float64) - pos
            dist = np.linalg.norm(to_light, axis=-1)
            nl = np.einsum('...i,...i->...', nrm, to_light) / dist
            term = lm.light_diffuse(kind, nl, dist, r, li.get('soft_falloff', True))
            atten = lm.distance_window(dist, lm.influence_radius(
                li['color'], li['energy'], li.get('diffuse_factor', 1.0), li.get('specular_factor', 1.0),
                threshold, li.get('custom_distance')))
            if kind == 'SPOT':
                atten = atten * lm.spot_mask(to_light, li['forward'], li['right'], li['up'], li['spot_size'],
                                             li['spot_blend'], li.get('scale', (1.0, 1.0, 1.0)))
        atten = np.broadcast_to(np.asarray(atten, dtype=np.float64), shape)
        sh = cull_shadow_visibility(li, pos, objects) if objects is not None else np.ones(shape)
        d = l_col * np.asarray(term)[..., None]
        if mutate == 'shadowed_diffuse':
            d = d * (atten * sh)[..., None]
        diffuse += d
        hl += 0.5 * nl + 0.5
        w = float(np.max(l_col))
        if role == 'lit':  # a light group but no shadow group: not in Cast Shadows' sums
            if mutate == 'unshadowed_in_sums':
                wsum += w
            continue
        vis = sh if mutate == 'cone_ignored' else atten * sh
        cast_sum += (1.0 - vis) * w
        wsum += w
    if mutate == 'averaged_half_lambert' and lights:
        hl = hl / len(lights)
    denom = wsum if mutate == 'sum_denominator' else max(wsum, 1.0)
    return {'Diffuse Shading': diffuse, 'Cast Shadows': 1.0 - cast_sum / max(denom, 1e-12),
            'Half-lambert factor': hl}


def info_surfaces(s2r, which, pos):
    """[(mask, material name)] of a Shader Info scene: the objects, then the
    ground halves."""
    out = [(which == i, ob['material']) for i, ob in enumerate(s2r['objects'])]
    for g in s2r['info']['ground']:
        x0, x1 = g['x']
        out.append(((which == -1) & (pos[..., 0] >= x0) & (pos[..., 0] < x1), g['material']))
    return out


def info_world(s2r):
    """Goo's world light for a uniform world: colour * strength (the report's
    s2r.world is that product; s2r.info.world_strength records the strength
    the scene's Background node has)."""
    return np.asarray(s2r['world'], dtype=np.float64)


def info_material_colour(s2r, m, t, s2r_radiance):
    """A Shader Info material's emission colour from the terms `t` at its
    pixels (n, ...); s2r_radiance: Shader to RGB of a Diffuse BSDF of the
    material's albedo there (n, 3), for 'S2R' materials."""
    def colour(v):
        v = np.asarray(v, dtype=np.float64)
        return v if v.ndim == 2 else np.repeat(v[:, None], 3, axis=1)
    if m.get('ramp'):
        fac = np.asarray(t[m['output']], dtype=np.float64)
        fac = fac if fac.ndim == 1 else fac[:, 0]
        fac = fac * m['ramp']['scale']
        stops = m['ramp']['stops']
        if len(stops) != 2:
            raise ValueError('the reference models two-stop constant ramps (exact in Goo and Armory)')
        return np.where((fac > stops[1][0])[:, None], np.array(stops[1][1]), np.array(stops[0][1]))
    base = s2r_radiance if m['output'] == 'S2R' else colour(t[m['output']])
    strength = m.get('scale', 1.0) * (np.asarray(t[m['times']])[:, None] if m.get('times') else 1.0)
    return base * strength


def lit_info(s2r, state='authored', width=512, height=512, mutate=None):
    """Linear radiance of a Shader Info scene: each surface's emission-only
    material shows Shader Info outputs (fuzion_baseline INFO_MATERIALS), or
    a Shader to RGB of a Diffuse BSDF ('S2R'), alone or times an output."""
    if mutate is not None and mutate not in INFO_MUTATIONS:
        raise ValueError(f'unknown negative control {mutate!r}; one of {sorted(INFO_MUTATIONS)}')
    pos, nrm, which = cull_geometry(s2r, width, height)
    info = s2r['info']
    lights = s2r['states'][state]
    threshold = s2r.get('light_threshold', 0.01)
    world = info_world(s2r)
    if mutate == 'world_strength_ignored':
        world = world / float(info.get('world_strength') or 1.0)
    out = np.zeros(pos.shape, dtype=np.float64)
    names = [li['name'] for li in lights]
    for mask, name in info_surfaces(s2r, which, pos):
        if not mask.any():
            continue
        m = info['materials'][name]
        p, n = pos[mask], nrm[mask]
        roles = node_light_roles(info, name, names, mutate)
        t = shader_info_terms(lights, p, n, s2r['objects'], threshold, mutate, roles)
        t['Ambient Lighting'] = np.broadcast_to(world, p.shape)
        rad = None
        if m['output'] == 'S2R' and info.get('groups'):
            raise ValueError('Goo masks a material\'s own BSDF lighting by its light groups (Phase 3 M3, not '
                             'modelled): a light-group scene must not have Shader to RGB materials')
        if m['output'] == 'S2R':
            light = np.zeros(p.shape)
            for li in lights:
                light += goo_diffuse_light([li], p, n, threshold) * \
                    cull_shadow_visibility(li, p, s2r['objects'])[..., None]
            rad = np.array(m['albedo']) * (light + world)
        out[mask] = info_material_colour(s2r, m, t, rad)
    return out


def info_ramp_margin(s2r, state='authored', width=512, height=512):
    """{material: (mask, fac - threshold per pixel)} for the constant-ramp
    materials, where fac is the ramp's input (a Shader Info output, its red
    channel for a colour, times the ramp scale): positive where the ramp
    gives its second stop; +inf outside the material. The toon check's
    expected side and distance from the step."""
    pos, nrm, which = cull_geometry(s2r, width, height)
    info = s2r['info']
    out = {}
    for mask, name in info_surfaces(s2r, which, pos):
        m = info['materials'][name]
        if not m.get('ramp') or not mask.any():
            continue
        lights = s2r['states'][state]
        t = shader_info_terms(lights, pos[mask], nrm[mask], s2r['objects'], s2r.get('light_threshold', 0.01),
                              roles=node_light_roles(info, name, [li['name'] for li in lights]))
        fac = np.asarray(t[m['output']], dtype=np.float64)
        fac = (fac if fac.ndim == 1 else fac[:, 0]) * m['ramp']['scale']
        signed = np.full(mask.shape, np.inf)
        signed[mask] = fac - m['ramp']['stops'][1][0]
        out[name] = (mask, signed)
    return out


def lit_s2r(s2r, state='authored', width=512, height=512):
    """Linear radiance of a lit_s2r scene for one probe state (the report's
    's2r' record). Returns (height, width, 3) floats. In shadowed scenes
    each light is multiplied by its Goo hard shadow (goo_shadow_visibility)."""
    if s2r.get('quads'):
        return lit_quads(s2r, state, width, height)
    if s2r.get('info'):
        return lit_info(s2r, state, width, height)
    if s2r.get('objects'):
        return lit_cull(s2r, state, width, height)
    pos, nrm, on_sphere = s2r_geometry(s2r['sphere'], width, height, s2r['camera'].get('ortho_scale', 2.0))
    lights = s2r['states'][state]
    if s2r.get('shadows'):
        light = np.zeros(pos.shape, dtype=np.float64)
        for li in lights:
            light += goo_diffuse_light([li], pos, nrm, s2r.get('light_threshold', 0.01)) * \
                goo_shadow_visibility(li, pos, s2r['sphere'])[..., None]
    else:
        light = goo_diffuse_light(lights, pos, nrm, s2r.get('light_threshold', 0.01))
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


def lit_info8(s2r, state='authored', width=512, height=512, mutate=None):
    """lit_info (optionally a negative control) as 8-bit sRGB."""
    return np.rint(srgb_encode(lit_info(s2r, state, width, height, mutate)) * 255.0).astype(np.uint8)


SCENES = {'npr_twirl': npr_twirl, 'lit_transfer': lit_transfer}
