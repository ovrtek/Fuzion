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
    fz_shadow_bias Goo's shadow bias in world units, 0.05 * Bias (Goo's
                   shadow_buffer_bias, 1 by default): a sun's shadow is
                   compared this far towards the sun; a point or spot light's
                   at its axis distance (largest coordinate in the light's
                   own axes) minus this, as Goo does
    fz_shadow_near the axis distance's lower clamp: Goo's shadow clip start
                   (shadow_buffer_clip_start, 0.05 by default)
    fz_groups_0..3 Goo's light groups as Fuzion's canonical set (groups.py,
                   D26: four signed 32-bit words), only in projects with a
                   Shader Info node and only when the light is not in the
                   default group only (group_values); scalars, so JSON and
                   ArmPack both keep every bit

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
ARMORY_SHADOW_SLOTS = 4  # shadowMapPoint[4] / shadowMapSpot[4] in std/light.glsl without the atlas
GOO_SHADOW_BIAS_SCALE = 0.05  # eevee_shadows_cube.cc / eevee_shadows_cascade.cc: bias * 0.05
GOO_DEFAULT_SHADOW_BIAS = 1.0  # DNA_light_defaults.h
GOO_DEFAULT_SHADOW_CLIP_START = 0.05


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
    out['fz_shadow_bias'] = GOO_SHADOW_BIAS_SCALE * max(0.0, float(getattr(light, 'shadow_buffer_bias',
                                                                          GOO_DEFAULT_SHADOW_BIAS)))
    out['fz_shadow_near'] = float(getattr(light, 'shadow_buffer_clip_start', GOO_DEFAULT_SHADOW_CLIP_START))
    return out


def group_values(light, mapping) -> dict:
    """The fz_groups_* fields of a light (its data block) under the export's
    canonical mapping (groups.py); none for the default set, which
    fuzion.Lights assumes for a light without them (Shader Info gate 2b)."""
    from . import groups
    bits = mapping.light_set(light)
    if bits == groups.DEFAULT_SET:
        return {}
    return {f'fz_groups_{i}': int(b) for i, b in enumerate(bits)}


def light_cap(rpdat, world_defs: str, lit_nodes: bool = False) -> int:
    """How many point/spot lights Armory lights at a time in this project:
    one without clusters; with clusters, the render path's Max Lights when
    the shadow-map atlas is on or, from SDK patch 0012 (D13), in projects
    with lit-node materials; otherwise 4."""
    if '_Clusters' not in world_defs:
        return 1
    if rpdat.rp_shadowmap_atlas or lit_nodes:
        return int(rpdat.rp_max_lights)
    return ARMORY_UNCLUSTERED_MAX_LIGHTS


def cluster_cap(rpdat, world_defs: str, lit_nodes: bool = False) -> int:
    """How many of those lights reach one point of the screen (one light
    cluster): the render path's "Max Lights Shadows", at most Max Lights,
    where Max Lights applies (light_cap); otherwise 4."""
    cap = light_cap(rpdat, world_defs, lit_nodes)
    if '_Clusters' not in world_defs or not (rpdat.rp_shadowmap_atlas or lit_nodes):
        return cap
    return min(int(getattr(rpdat, 'rp_max_lights_cluster', cap)), cap)


def scene_light_warnings(scene, rpdat, world_defs: str, lit_nodes: bool) -> list:
    """Lights Armory (and so Fuzion) will not light, as messages (D8), and
    for projects with lit-node materials, lights Fuzion does not model."""
    lights = [o for o in scene.objects if o.type == 'LIGHT' and o.arm_export and not o.hide_render
              and o.data.energy != 0.0 and any(c != 0.0 for c in o.data.color)]
    suns = [o for o in lights if o.data.type == 'SUN']
    others = [o for o in lights if o.data.type != 'SUN']
    out = []
    cap = light_cap(rpdat, world_defs, lit_nodes)
    if len(others) > cap:
        why = ('turn on the shadow-map atlas to use Max Lights'
               if '_Clusters' in world_defs and not (rpdat.rp_shadowmap_atlas or lit_nodes) else 'raise Max Lights')
        out.append(f'Scene "{scene.name}" has {len(others)} point/spot/area lights, but Armory lights at most {cap} '
                   f'at a time in this project, so the others are ignored at run time ({why})')
    per_cluster = cluster_cap(rpdat, world_defs, lit_nodes)
    if per_cluster < min(len(others), cap):
        out.append(f'Scene "{scene.name}" has {len(others)} point/spot/area lights, but at most {per_cluster} of '
                   f'them light any one point of the screen (render path setting "Max Lights Shadows"); '
                   f'raise it to Max Lights to light every point with all of them')
    if len(suns) > 1:
        out.append(f'Scene "{scene.name}" has {len(suns)} suns; Armory and Fuzion light one sun only (C8)')
    if lit_nodes and getattr(rpdat, 'rp_shadows', False):
        out += shadow_warnings(others, rpdat, world_defs)
    areas = [o.name for o in others if o.data.type == 'AREA']
    if areas and lit_nodes:
        out.append(f'Area lights {", ".join(areas)} are lit like point lights in lit-node materials '
                   f'(Goo\'s area lighting is not implemented yet)')
    return out


def shadow_warnings(lights, rpdat, world_defs: str) -> list:
    """Shadow limits of Armory's maps that Goo does not have, for lit-node
    projects (point, spot and area lights; suns are not listed)."""
    out = []
    casting = [o for o in lights if o.data.use_shadow]
    narrow = [o.name for o in casting if o.data.type == 'SPOT' and o.data.arm_fov < o.data.spot_size]
    if narrow:
        out.append(f'Spot lights {", ".join(narrow)} draw their shadow map over a narrower field of view '
                   f'(Armory light setting "Field of View") than their cone, so the rim of the cone is lit '
                   f'without shadows; Goo shadows the whole cone. Set Field of View to at least Spot Size')
    if '_Clusters' in world_defs and not rpdat.rp_shadowmap_atlas:
        for label, kinds in (('point', ('POINT',)), ('spot and area', ('SPOT', 'AREA'))):
            n = len([o for o in casting if o.data.type in kinds])
            if n > ARMORY_SHADOW_SLOTS:
                out.append(f'{n} {label} lights cast shadows, but without the shadow-map atlas Armory binds '
                           f'only {ARMORY_SHADOW_SLOTS} {label} shadow maps; the others are lit without shadows '
                           f'(turn on the shadow-map atlas)')
    return out
