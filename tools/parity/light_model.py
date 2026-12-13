"""Fuzion Engine - analytic model of how Goo Engine 4.4.3 lights a surface.

Reference values for the Phase 3 lighting parity tests (docs/phase3/PHASE3_PLAN.md,
section 1.1). It models Goo's legacy real-time engine for sun, point and spot
lights; area lights are Phase 5 and raise NotImplementedError rather than
returning something approximate.

    radiance   l_color = colour * energy * shape_power(type, radius)
    diffuse    light_diffuse(): form factor * I(N.L, form factor)
    visibility spot cone (smoothstep on the cone ellipse), back side of spots,
               distance window from the influence radius (light threshold)

I(z, f) is the horizon-clipped sphere integral: the diffuse illuminance from a
uniformly bright sphere of form factor f (f = sin^2 of its angular radius)
whose centre lies at cos(theta) = z from the normal, divided by pi * f so that
I(z, 0) = max(z, 0). sphere_integral_exact() evaluates the closed form
(Snyder 1996, "Area light sources for real-time graphics"; Lagarde and de
Rousiers 2014, "Moving Frostbite to Physically Based Rendering", section 4.7).

Goo does not evaluate that formula: it reads a 64 x 64 table (stored as 16-bit
floats and sampled with bilinear filtering). Between the table's nodes,
bilinear interpolation differs from the exact curve by up to 2e-2, so Fuzion
reproduces Goo's sampling instead (sphere_integral_nodes): the closed form at
the same 64 x 64 nodes, then the same bilinear interpolation. Fuzion's runtime
GLSL (engine/fuzion_armory/glsl/fz_sphere_integral.glsl) does the same;
tools/tests/unit_tests.py measures both against Goo's own table when a Goo
source checkout is given, without copying any of its values.

Armory's own light units are included for comparison (armory_*): the same
point light is about 2.53 times brighter in Goo, the same sun 0.979 times.

Provenance: original Fuzion code. The formulas were re-derived and written
from the publications above and from the behaviour observed in Goo Engine's
sources (which the author has read); no Goo or Blender code or table values
are copied. See docs/PROVENANCE.md.
"""
import math

import numpy as np

LUT_SIZE = 64
MAX_SUN_ANGLE = math.radians(179.9)
ARMORY_SUN_SCALE = 0.325    # arm/exporter.py export_light: sun strength
ARMORY_POINT_SCALE = 0.01   # arm/exporter.py export_light: point and spot strength
GOO_LIGHT_THRESHOLD = 0.01  # scene.eevee.light_threshold default


# --------------------------------------------------------------------------
# Horizon-clipped sphere integral.
# --------------------------------------------------------------------------
def sphere_integral_exact(z, f):
    """I(z, f), the closed form, element-wise. z = cos(theta) in [-1, 1],
    f = form factor in [0, 1]."""
    z, f = np.broadcast_arrays(np.asarray(z, dtype=np.float64), np.asarray(f, dtype=np.float64))
    out = np.array(np.maximum(z, 0.0), dtype=np.float64)  # an array even for scalar input
    part = (z * z <= f) & (f > 0.0)  # the sphere straddles the horizon
    if part.any():
        zz, ff = z[part], f[part]
        sin_t = np.sqrt(np.maximum(1.0 - zz * zz, 1e-30))
        x = np.sqrt(np.maximum(1.0 / ff - 1.0, 0.0))
        y = np.clip(-x * zz / sin_t, -1.0, 1.0)
        s = sin_t * np.sqrt(1.0 - y * y)
        illum = (zz * np.arccos(y) - x * s) * ff + np.arctan2(s, x)
        out[part] = np.maximum(illum, 0.0) / (np.pi * ff)
    return out


def sphere_integral_table(size=LUT_SIZE, half_float=False):
    """The closed form at the table nodes: row i is f = i / (size - 1), column j
    is z = 2 j / (size - 1) - 1. half_float rounds the values to 16-bit floats,
    as a GPU_RGBA16F texture stores them."""
    n = np.arange(size) / (size - 1)
    zz, ff = np.meshgrid(n * 2.0 - 1.0, n)
    t = sphere_integral_exact(zz, ff)
    return t.astype(np.float16).astype(np.float64) if half_float else t


def sample_table(table, z, f, weight_bits=None):
    """Bilinear lookup the way a 64 x 64 texture is read with
    uv = (z / 2 + 1/2, f) * 63/64 + 0.5/64 and linear filtering: the
    texel-space coordinate is then exactly (z / 2 + 1/2) * 63 and f * 63.
    weight_bits rounds the interpolation weights as fixed-point filtering
    hardware does (8 sub-texel bits on common GPUs); None keeps them exact."""
    size = table.shape[0]
    z, f = np.broadcast_arrays(np.asarray(z, dtype=np.float64), np.asarray(f, dtype=np.float64))
    x = np.clip((z * 0.5 + 0.5) * (size - 1), 0.0, size - 1)
    y = np.clip(f * (size - 1), 0.0, size - 1)
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    x1, y1 = np.minimum(x0 + 1, size - 1), np.minimum(y0 + 1, size - 1)
    wx, wy = x - x0, y - y0
    if weight_bits:
        k = float(1 << weight_bits)
        wx, wy = np.round(wx * k) / k, np.round(wy * k) / k
    a = table[y0, x0] * (1.0 - wx) + table[y0, x1] * wx
    b = table[y1, x0] * (1.0 - wx) + table[y1, x1] * wx
    return a * (1.0 - wy) + b * wy


_NODES = None


def sphere_integral_nodes(z, f):
    """Fuzion's sphere integral: the closed form at the 64 x 64 nodes, sampled
    bilinearly as Goo samples its table (what fz_sphere_integral computes)."""
    global _NODES
    if _NODES is None:
        _NODES = sphere_integral_table()
    return sample_table(_NODES, z, f)


def goo_table_from_source(goo_source):
    """Goo Engine's own 64 x 64 table, read at test time from a local Goo source
    checkout (eevee_lut.cc). Used only to measure Fuzion against it; never
    written into Fuzion. Returns None when the file or table is not found."""
    import os
    import re
    path = os.path.join(goo_source, 'source', 'blender', 'draw', 'engines', 'eevee_next', 'eevee_lut.cc')
    if not os.path.isfile(path):
        return None
    with open(path, encoding='utf-8', errors='replace') as fh:
        src = fh.read()
    start = src.find('ltc_disk_integral[64][64]')
    if start < 0:
        return None
    body = src[src.index('{', start):src.index('};', start)]
    vals = [float(v) for v in re.findall(r'\{(-?[0-9.]+(?:e-?[0-9]+)?)f?\}', body)]
    if len(vals) != LUT_SIZE * LUT_SIZE:
        return None
    return np.array(vals, dtype=np.float64).reshape(LUT_SIZE, LUT_SIZE)


def sphere_integral_goo(z, f, table, weight_bits=8):
    """Goo's lookup: its table as a 16-bit float texture, bilinear filtering."""
    return sample_table(table.astype(np.float16).astype(np.float64), z, f, weight_bits)


# --------------------------------------------------------------------------
# Light units and per-light terms (Goo).
# --------------------------------------------------------------------------
def light_radius(kind, radius=0.1, sun_angle=None):
    """The radius Goo shades with: point and spot lights use the light's radius
    (shadow_soft_size); a sun uses tan(angle / 2). Both at least 0.001."""
    if kind == 'SUN':
        angle = math.radians(0.526) if sun_angle is None else sun_angle  # Blender's default sun angle
        return max(0.001, math.tan(min(angle, MAX_SUN_ANGLE) / 2.0))
    if kind in ('POINT', 'SPOT'):
        return max(0.001, radius)
    raise NotImplementedError(f'{kind} lights are not modelled (area lights: Phase 5)')


def shape_power(kind, r):
    """Factor from the light's energy to the radiance of its shape."""
    if kind in ('POINT', 'SPOT'):
        return 1.0 / (4.0 * math.pi * r * r * math.pi)  # flux to radiance of a sphere of radius r
    if kind == 'SUN':
        return (1.0 + 1.0 / (r * r)) / math.pi          # irradiance to radiance of the sun disk
    raise NotImplementedError(f'{kind} lights are not modelled (area lights: Phase 5)')


def light_color(kind, color, energy, r):
    """l_color: colour * energy * shape power."""
    return np.asarray(color, dtype=np.float64) * energy * shape_power(kind, r)


def influence_radius(color, energy, diffuse_factor=1.0, specular_factor=1.0,
                     threshold=GOO_LIGHT_THRESHOLD, custom_distance=None):
    """Distance at which the light's power falls to the light threshold (or the
    light's custom distance when it has one)."""
    if custom_distance is not None:
        return custom_distance
    power = max(color) * abs(energy / 100.0) * max(diffuse_factor, specular_factor)
    return math.sqrt(max(1e-16, power / max(1e-16, threshold)))


def distance_window(dist, influence):
    """Smooth cut-off towards the influence radius: (1 - (d^2 / R^2)^2)^2, clamped."""
    q = np.asarray(dist, dtype=np.float64) ** 2 / max(1e-4, influence * influence)
    return np.clip(1.0 - q * q, 0.0, 1.0) ** 2


def spot_mask(to_light, forward, right, up, spot_size, spot_blend, scale=(1.0, 1.0, 1.0)):
    """Cone mask of a spot light at a point; to_light is the vector from the
    point to the light (any leading shape, last axis xyz). forward is the
    direction the light shines (its -Z axis). Includes the back-side test."""
    v = np.asarray(to_light, dtype=np.float64)
    z = v @ np.asarray(forward, dtype=np.float64)
    with np.errstate(divide='ignore', invalid='ignore'):
        lx = (v @ np.asarray(right, dtype=np.float64)) / z / (scale[0] / scale[2])
        ly = (v @ np.asarray(up, dtype=np.float64)) / z / (scale[1] / scale[2])
    ellipse = 1.0 / np.sqrt(1.0 + lx * lx + ly * ly)
    size = math.cos(spot_size / 2.0)
    blend = (1.0 - size) * spot_blend
    t = np.clip((ellipse - size) / blend, 0.0, 1.0)
    mask = t * t * (3.0 - 2.0 * t)
    return np.where(z < 0.0, np.nan_to_num(mask), 0.0)  # in front: the light shines along forward


def light_diffuse(kind, n_dot_l, dist=None, r=0.1, soft_falloff=True, integral=sphere_integral_nodes):
    """Goo's diffuse term for one light (no colour, no visibility).
    Sun: f = r^2 / (1 + r^2) with r = tan(angle / 2).
    Point/spot with soft falloff (the default): a disk of radius r at distance d,
    f = r^2 / (d^2 + r^2). Without soft falloff: a sphere, f = r^2 / d^2, and 1
    inside the sphere."""
    nl = np.asarray(n_dot_l, dtype=np.float64)
    if kind == 'SUN':
        ff = r * r / (1.0 + r * r)
        return ff * integral(nl, np.full_like(nl, ff))
    if kind not in ('POINT', 'SPOT'):
        raise NotImplementedError(f'{kind} lights are not modelled (area lights: Phase 5)')
    d = np.asarray(dist, dtype=np.float64)
    if soft_falloff:
        rr = (r / d) ** 2
        ff = rr / (1.0 + rr)
        return ff * integral(nl, ff)
    ff = np.minimum((r / d) ** 2, 1.0)
    return np.where(d < r, 1.0, ff * integral(nl, ff))


def diffuse_radiance(kind, color, energy, n_dot_l, dist=None, radius=0.1, sun_angle=None,
                     soft_falloff=True, diffuse_factor=1.0, integral=sphere_integral_nodes):
    """l_color * l_diff * light_diffuse, without visibility: the light's
    contribution to Shader Info's Diffuse Shading."""
    r = light_radius(kind, radius, sun_angle)
    term = light_diffuse(kind, n_dot_l, dist, r, soft_falloff, integral)
    return light_color(kind, color, energy, r)[..., :] * diffuse_factor * np.asarray(term)[..., None]


# --------------------------------------------------------------------------
# Shader Info outputs (plan 1.1).
# --------------------------------------------------------------------------
def shader_info(lights, normal, position):
    """Shader Info for one surface point. lights: list of dicts with kind,
    color, energy, and position (point/spot) or direction (sun, the direction
    it shines), radius / sun_angle, soft_falloff, diffuse_factor, visibility
    (shadow-map visibility, default 1), spot_size, spot_blend, right, up,
    forward (spot), threshold, custom_distance. Returns Diffuse Shading,
    Cast Shadows and Half-Lambert as Goo computes them: Diffuse Shading has no
    visibility at all; Cast Shadows weighs each light's visibility (shadow,
    cone and distance window) by max(l_color) * l_diff; Half-Lambert is a sum
    over the lights."""
    n = np.asarray(normal, dtype=np.float64)
    n = n / np.linalg.norm(n)
    p = np.asarray(position, dtype=np.float64)
    diffuse = np.zeros(3)
    occluded = weights = half_lambert = 0.0
    for li in lights:
        kind = li['kind']
        if kind == 'SUN':
            to_light = -np.asarray(li['direction'], dtype=np.float64)
            dist = None
        else:
            to_light = np.asarray(li['position'], dtype=np.float64) - p
            dist = float(np.linalg.norm(to_light))
        L = to_light / np.linalg.norm(to_light)
        nl = float(n @ L)
        r = light_radius(kind, li.get('radius', 0.1), li.get('sun_angle'))
        l_col = light_color(kind, li['color'], li['energy'], r)
        l_diff = li.get('diffuse_factor', 1.0)
        diffuse += l_col * l_diff * float(light_diffuse(kind, nl, dist, r, li.get('soft_falloff', True)))
        vis = li.get('visibility', 1.0)
        if kind != 'SUN':
            vis *= float(distance_window(dist, influence_radius(
                li['color'], li['energy'], l_diff, li.get('specular_factor', 1.0),
                li.get('threshold', GOO_LIGHT_THRESHOLD), li.get('custom_distance'))))
        if kind == 'SPOT':
            vis *= float(spot_mask(to_light, li['forward'], li['right'], li['up'], li['spot_size'], li['spot_blend'],
                                   li.get('scale', (1.0, 1.0, 1.0))))
        w = float(max(l_col)) * l_diff
        occluded += (1.0 - vis) * w
        weights += w
        half_lambert += 0.5 * nl + 0.5
    return {'diffuse_shading': diffuse, 'cast_shadows': 1.0 - occluded / max(weights, 1.0),
            'half_lambert': half_lambert}


# --------------------------------------------------------------------------
# Armory (stock) units, for comparison.
# --------------------------------------------------------------------------
def armory_diffuse(kind, color, energy, n_dot_l, dist=None):
    """Stock Armory's diffuse light for the same light: sun C*E*0.325*max(N.L, 0),
    point/spot C*E*0.01*max(N.L, 0)/d^2 (before its own falloff and cone)."""
    nl = np.maximum(np.asarray(n_dot_l, dtype=np.float64), 0.0)
    c = np.asarray(color, dtype=np.float64) * energy
    if kind == 'SUN':
        return c * ARMORY_SUN_SCALE * nl[..., None]
    if kind in ('POINT', 'SPOT'):
        return c * ARMORY_POINT_SCALE * (nl / np.asarray(dist, dtype=np.float64) ** 2)[..., None]
    raise NotImplementedError(kind)


def goo_over_armory(kind):
    """Brightness ratio of the same small light, Goo / Armory, far from a point light."""
    if kind == 'SUN':
        return (1.0 / math.pi) / ARMORY_SUN_SCALE
    return (1.0 / (4.0 * math.pi * math.pi)) / ARMORY_POINT_SCALE
