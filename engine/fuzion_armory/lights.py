"""Goo Engine light values for Armory lights (exporter side).

For projects with lit-node materials, each exported light gets the values
Goo Engine 4.4.3's legacy real-time engine shades with, in addition to
Armory's own fields (docs/phase3/PHASE3_PLAN.md, sections 1.1 and 3.3).
They are expressed per unit of Armory's runtime colour * strength, so that
lights animated or changed at run time (Armory's strength and colour) keep
the right brightness:

    fz_radius      Goo's shading radius: max(0.001, radius) for point and
                   spot lights, max(0.001, tan(min(angle, 179.9 deg) / 2))
                   for a sun
    fz_soft        soft falloff (use_soft_falloff): the light is a disk
    fz_diff        shape power / Armory strength scale * diffuse factor
    fz_spec        shape power / Armory strength scale * specular factor
    fz_infl        R^2 = max(colour) * |strength| * fz_infl is Goo's
                   influence radius from the scene's light threshold
    fz_cutoff      the light's custom distance, when it has one
    fz_spot_blend  Goo's spot blend, (1 - cos(size / 2)) * blend

Shape power (Goo, light_shape_radiance_get): point and spot 1 / (4 pi r^2 pi),
sun (1 + 1 / r^2) / pi. Armory's strength scale (exporter.py, export_light):
sun 0.325, others 0.01.

Area lights are not modelled (Goo shades them with LTC integrals; Phase 5):
they get the values of a point light of the same power and the exporter
warns. Projects without lit-node materials get no extra fields, so their
exported data stays byte-identical to stock Armory.

Provenance: original Fuzion code; the formulas were re-derived from the
behaviour of Goo Engine's sources (read, not copied). See docs/PROVENANCE.md.
"""
import math

import bpy

ARMORY_STRENGTH_SCALE = {'SUN': 0.325, 'POINT': 0.01, 'SPOT': 0.01, 'AREA': 0.01}
MAX_SUN_ANGLE = math.radians(179.9)
ARMORY_UNCLUSTERED_MAX_LIGHTS = 4  # compiled.inc / LightObject.getMaxLights without the atlas


def goo_radius(light) -> float:
    if light.type == 'SUN':
        return max(0.001, math.tan(min(light.angle, MAX_SUN_ANGLE) / 2.0))
    if light.type == 'AREA':
        sx = max(0.003, light.size * 0.5)
        sy = max(0.003, (light.size_y if light.shape in ('RECTANGLE', 'ELLIPSE') else light.size) * 0.5)
        return max(0.001, math.hypot(sx, sy) * 0.5)
    return max(0.001, light.shadow_soft_size)


def shape_power(light, r: float) -> float:
    if light.type == 'SUN':
        return (1.0 + 1.0 / (r * r)) / math.pi
    return 1.0 / (4.0 * math.pi * r * r * math.pi)


def light_values(light, light_threshold: float) -> dict:
    """The fz_* fields for one Blender light."""
    k = ARMORY_STRENGTH_SCALE[light.type]
    r = goo_radius(light)
    power = shape_power(light, r) / k
    diff = float(light.diffuse_factor)
    spec = float(light.specular_factor)
    out = {
        'fz_radius': r,
        'fz_soft': bool(getattr(light, 'use_soft_falloff', True)),
        'fz_diff': power * diff,
        'fz_spec': power * spec,
        'fz_infl': max(diff, spec) / (100.0 * k * max(1e-16, light_threshold)),
    }
    if getattr(light, 'use_custom_distance', False):
        out['fz_cutoff'] = float(light.cutoff_distance)
    if light.type == 'SPOT':
        out['fz_spot_blend'] = (1.0 - math.cos(light.spot_size / 2.0)) * light.spot_blend
    return out


def light_cap(rpdat, world_defs: str) -> int:
    """How many point/spot lights Armory lights at a time in this project."""
    if '_Clusters' not in world_defs:
        return 1
    if rpdat.rp_shadowmap_atlas:
        return int(rpdat.rp_max_lights)
    return ARMORY_UNCLUSTERED_MAX_LIGHTS


def scene_light_warnings(scene, rpdat, world_defs: str, lit_nodes: bool) -> list:
    """Lights Armory (and so Fuzion) will not light, as messages (D8), and
    for projects with lit-node materials, lights Fuzion does not model."""
    lights = [o for o in scene.objects if o.type == 'LIGHT' and o.arm_export and not o.hide_render
              and o.data.energy != 0.0 and any(c != 0.0 for c in o.data.color)]
    suns = [o for o in lights if o.data.type == 'SUN']
    others = [o for o in lights if o.data.type != 'SUN']
    out = []
    cap = light_cap(rpdat, world_defs)
    if len(others) > cap:
        why = ('turn on the shadow-map atlas to use Max Lights' if '_Clusters' in world_defs and not rpdat.rp_shadowmap_atlas
               else 'raise Max Lights')
        out.append(f'Scene "{scene.name}" has {len(others)} point/spot/area lights, but Armory lights at most {cap} '
                   f'at a time in this project, so the others are ignored at run time ({why})')
    if len(suns) > 1:
        out.append(f'Scene "{scene.name}" has {len(suns)} suns; Armory and Fuzion light one sun only (C8)')
    areas = [o.name for o in others if o.data.type == 'AREA']
    if areas and lit_nodes:
        out.append(f'Area lights {", ".join(areas)} are lit like point lights in lit-node materials '
                   f'(Goo\'s area lighting is not implemented yet)')
    return out
