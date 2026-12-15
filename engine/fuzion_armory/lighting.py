"""Fuzion light library for lit-node materials (exporter side).

Writes, into a material's fragment shader, the GLSL that lights a surface
the way Goo Engine 4.4.3's legacy real-time engine does
(docs/phase3/PHASE3_PLAN.md, sections 1.1, 3.1-3.3):

    fz_direct(P, N, V, f0, roughness, out diffuse, out specular)
        sums every light Armory provides in this project's light mode
        (_Sun, _SinglePoint, _Clusters; one loop over all clustered lights,
        no cluster culling, up to Armory's light cap), each with Goo's units,
        diffuse term, spot cone, distance window and Armory's own shadow
        maps and filtering
    fz_ambient(N)
        a uniform world's colour * strength (exact), else Armory's
        spherical-harmonic world lighting
    fz_shade(basecol, roughness, metallic, occlusion, specular, emission, P, N, V)
        Goo's closure radiance: albedo * (direct diffuse + ambient * AO)
        + specular (approximate, D10) + emission; what Shader to RGB returns
    fz_shader_info(P, N, out diffuse, out castSh, out halfLambert)
        Goo's Shader Info light loop over the same lights (add_shader_info;
        only in materials with a Shader Info node): Diffuse Shading, Cast
        Shadows and the Half-lambert factor (SHADER_INFO_PLAN.md, gate 2a)

The code is generated for the project's light mode and shadow settings
(Armory's world_defs), as Armory's own make_mesh.make_forward_base does, and
uses Armory's uniforms (sunCol, pointCol, lightsArray, ...) together with
fuzion.Lights' (_fzSunData, _fzPointData, _fzLightsArray, ...).

What is not reproduced (all documented in the compatibility matrix):
specular is approximate; contact shadows and Goo's soft shadows; light
groups (Shader Info gate 2b, M3); Shader Info's Self Shadows (gate 2c);
several suns (Armory lights one); area lights are lit as point lights;
voxel GI/AO, SSRS and micro-shadowing are not applied to lit-node
materials.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import bpy

import arm.assets as assets
import arm.utils

from . import glsl

# Armory's colour-world irradiance: shIrradiance() of write_color_irradiance's
# coefficients is c4 * 1.13 * colour (shirr.glsl, write_probes.py)
ARMORY_COLOUR_IRRADIANCE = 0.886227 * 1.13

DEFINE_LIGHTS = 'rp_fuzion_lights'


def _defs() -> str:
    return bpy.data.worlds['Arm'].world_defs


def add_library(frag, vert=None) -> None:
    """Adds the Fuzion light library to a fragment shader (idempotent):
    includes, uniforms, and the fz_direct / fz_ambient / fz_shade functions."""
    if 'vec3 fz_shade' in frag.functions:
        return
    assets.add_khafile_def(DEFINE_LIGHTS)
    defs = _defs()

    frag.add_include('compiled.inc')
    frag.add_include('std/light.glsl')   # Armory's light uniforms and shadow samplers, brdf.glsl, math.glsl
    frag.add_include('std/brdf.glsl')
    frag.add_function(glsl.load('fz_sphere_integral'))
    frag.add_function(glsl.load('fz_lighting'))
    if '_ShadowMap' in defs:
        frag.add_function(glsl.load('fz_shadows'))

    frag.add_function(_direct_function(frag, defs))
    frag.add_function(_ambient_function(frag, defs))
    frag.add_function(_SHADE)


_SHADE = '''vec3 fz_shade(const vec3 basecol, const float roughness, const float metallic, const float occlusion,
	const float specular, const vec3 emission, const vec3 P, const vec3 N, const vec3 V) {
	vec3 albedo = surfaceAlbedo(basecol, metallic);
	vec3 f0 = surfaceF0(basecol, metallic);
	vec3 diffuse;
	vec3 spec;
	fz_direct(P, N, V, f0, roughness, diffuse, spec);
	return albedo * (diffuse + fz_ambient(N) * occlusion) + spec * specular + emission;
}'''


def _ambient_function(frag, defs: str) -> str:
    frag.add_uniform('vec4 fzWorldAmbient', link='_fzWorldAmbient')
    lines = ['vec3 fz_ambient(const vec3 N) {',
             '\tif (fzWorldAmbient.w > 0.5) return fzWorldAmbient.rgb;']
    if '_Irr' in defs:
        frag.add_include('std/shirr.glsl')
        frag.add_uniform('vec4 shirr[7]', link='_envmapIrradiance')
        frag.add_uniform('float envmapStrength', link='_envmapStrength')
        lines.append('\tvec3 e = shIrradiance(N, shirr);')
        if '_EnvTex' in defs:
            lines.append('\te /= PI;')
        elif '_EnvCol' in defs:
            lines.append(f'\te /= {ARMORY_COLOUR_IRRADIANCE:.6f};')
        if '_EnvLDR' in defs:
            lines.append('\te = pow(e, vec3(2.2));')
        lines.append('\treturn e * envmapStrength;')
    else:
        lines.append('\treturn vec3(0.0);')
    lines.append('}')
    return '\n'.join(lines)


def _sun_shadow(frag, defs: str, var: str) -> list:
    """Lines (inside the sun's block, after `vec3 L = sunDir;`) that set `var`
    to the sun's shadow-map term when the material receives shadows."""
    is_atlas = '_ShadowMapAtlas' in defs
    is_single_atlas = is_atlas and '_SingleAtlas' in defs
    shadowmap_sun = 'shadowMap'
    if is_atlas:
        shadowmap_sun = 'shadowMapAtlasSun' if not is_single_atlas else 'shadowMapAtlas'
        frag.add_uniform('vec2 smSizeUniform', '_shadowMapSize', included=True)
    frag.add_uniform(f'sampler2DShadow {shadowmap_sun}', top=True)
    # Goo's bias (fzSunData.w, world units): the shadow is compared
    # that far towards the sun, with no depth or normal offset of
    # Armory's (its Shadows Bias does not apply to lit-node materials)
    lines = ['\t\tif (receiveShadow) {',
             '\t\t\tvec3 Ps = P + L * fzSunData.w;']
    frag.add_include('std/shadows.glsl')
    if '_CSM' in defs:
        frag.add_uniform('vec4 casData[shadowmapCascades * 4 + 4]', '_cascadeData', included=True)
        frag.add_uniform('vec3 eye', '_cameraPosition')
        lines.append(f'\t\t\t{var} = shadowTestCascade({shadowmap_sun}, eye, Ps, 0.0);')
    else:
        # The sun's own matrix (fuzion.Lights): Armory's
        # _biasLightViewProjectionMatrix follows the last light drawn
        frag.add_uniform('mat4 fzSunShadowMatrix', '_fzSunShadowMatrix')
        lines += ['\t\t\tvec4 lp = fzSunShadowMatrix * vec4(Ps, 1.0);',
                  '\t\t\tvec3 lPos = lp.xyz / lp.w;',
                  f'\t\t\t{var} = PCF({shadowmap_sun}, lPos.xy, lPos.z, '
                  f'{"smSizeUniform" if is_atlas else "shadowmapSize"});']
    lines.append('\t\t}')
    return lines


def _point_uniforms(frag, is_spot: bool) -> None:
    frag.add_uniform('vec3 pointPos', link='_pointPosition')
    frag.add_uniform('vec3 pointCol', link='_pointColor')
    frag.add_uniform('vec4 fzPointData', link='_fzPointData')
    frag.add_uniform('vec4 fzPointData2', link='_fzPointData2')
    if is_spot:
        frag.add_uniform('vec3 spotDir', link='_spotDirection')
        frag.add_uniform('vec3 spotRight', link='_spotRight')
        frag.add_uniform('vec4 spotData', link='_spotData')


def _point_shadow(frag, is_spot: bool, var: str, indent: str = '\t\t') -> list:
    """Lines (after ld, dist and L of the single point or spot light) that
    multiply `var` by the light's shadow-map term."""
    # Goo's bias along the light's own axes (fz_cube_shadow_scale);
    # the light's own depth projection and matrix (fuzion.Lights)
    frag.add_include('std/shadows.glsl')
    frag.add_uniform('vec4 fzPointShadow', link='_fzPointShadow')
    frag.add_uniform('vec4 fzPointRot', link='_fzPointRot')
    lines = [f'{indent}if (receiveShadow && fzPointShadow.w >= 0.0) {{',
             f'{indent}\tfloat s = fz_cube_shadow_scale(-ld, fzPointRot, fzPointShadow.x, fzPointData2.z);']
    if is_spot:
        frag.add_uniform('mat4 fzSpotShadowMatrix', '_fzSpotShadowMatrix')
        frag.add_uniform('sampler2DShadow shadowMapSpot[1]', included=True)
        frag.add_uniform('sampler2D shadowMapSpotTransparent[1]', included=True)
        lines += [f'{indent}\tvec4 lPos = fzSpotShadowMatrix * vec4(pointPos - ld * s, 1.0);',
                  f'{indent}\t{var} *= shadowTest(shadowMapSpot[0], lPos.xyz / lPos.w, 0.0);']
    else:
        frag.add_uniform('samplerCubeShadow shadowMapPoint[1]', included=True)
        frag.add_uniform('samplerCube shadowMapPointTransparent[1]', included=True)
        lines.append(f'{indent}\t{var} *= PCFCube(shadowMapPoint[0], ld * s, -L, 0.0, fzPointShadow.yz, N);')
    lines.append(f'{indent}}}')
    return lines


def _cluster_uniforms(frag, defs: str) -> None:
    is_shadows = '_ShadowMap' in defs
    is_atlas = '_ShadowMapAtlas' in defs
    is_single_atlas = is_atlas and '_SingleAtlas' in defs
    is_spot = '_Spot' in defs
    frag.add_uniform('vec4 lightsArray[maxLights * 3]', link='_lightsArray')
    frag.add_uniform('vec4 fzLightsArray[maxLights * 4]', link='_fzLightsArray')
    frag.add_uniform('int fzLightCount', link='_fzLightCount')
    if is_spot:
        frag.add_uniform('vec4 lightsArraySpot[maxLights * 2]', link='_lightsArraySpot')
    if is_shadows:
        frag.add_include('std/shadows.glsl')
        if is_atlas:
            if not is_single_atlas:
                frag.add_uniform('sampler2DShadow shadowMapAtlasPoint', included=True)
            else:
                frag.add_uniform('sampler2DShadow shadowMapAtlas', top=True)
            frag.add_uniform('vec4 pointLightDataArray[maxLightsCluster]', link='_pointLightsAtlasArray', included=True)
        else:
            frag.add_uniform('samplerCubeShadow shadowMapPoint[4]', included=True)
        if is_spot:
            if is_atlas:
                if not is_single_atlas:
                    frag.add_uniform('sampler2DShadow shadowMapAtlasSpot', included=True)
                else:
                    frag.add_uniform('sampler2DShadow shadowMapAtlas', top=True)
            else:
                frag.add_uniform('sampler2DShadow shadowMapSpot[4]', included=True)
            frag.add_uniform('mat4 LWVPSpotArray[maxLightsCluster]',
                             link='_biasLightWorldViewProjectionMatrixSpotArray', included=True)


def _cluster_shadow(defs: str, var: str, indent: str = '\t\t') -> list:
    """Lines (in the clustered loop, after ld, dist, L, fz0, fz1 and isSpot)
    that multiply `var` by light i's shadow-map term."""
    is_atlas = '_ShadowMapAtlas' in defs
    is_single_atlas = is_atlas and '_SingleAtlas' in defs
    is_spot = '_Spot' in defs
    t = indent
    # fz2 = (Goo bias, lightProj.xy, shadow slot), fz3 = rotation: each
    # light's own depth projection, and the map Inc.drawShadowMap drew
    # for it (stock shaders index the maps by cluster index, C16)
    lines = [f'{t}if (receiveShadow && lightsArray[i * 3 + 2].z != 0.0) {{',
             f'{t}\tvec4 fz2 = fzLightsArray[i * 4 + 2];',
             f'{t}\tfloat s = fz_cube_shadow_scale(-ld, fzLightsArray[i * 4 + 3], fz2.x, fz1.z);']
    if not is_atlas:
        lines.append(f'{t}\tint slot = int(fz2.w);')
    if is_spot:
        lines += [f'{t}\tif (isSpot) {{',
                  f'{t}\t\tvec4 lPos = LWVPSpotArray[i] * vec4(lightsArray[i * 3].xyz - ld * s, 1.0);']
        if is_atlas:
            atlas = 'shadowMapAtlasSpot' if not is_single_atlas else 'shadowMapAtlas'
            lines.append(f'{t}\t\t{var} *= shadowTest({atlas}, lPos.xyz / lPos.w, 0.0);')
        else:
            lines += [f'{t}\t\t{"if" if k == 0 else "else if"} (slot == {k}) {var} *= shadowTest(shadowMapSpot[{k}], lPos.xyz / lPos.w, 0.0);'
                      for k in range(4)]
        lines += [f'{t}\t}}', f'{t}\telse {{']
    if is_atlas:
        atlas = 'shadowMapAtlasPoint' if not is_single_atlas else 'shadowMapAtlas'
        lines.append(f'{t}\t\t{var} *= PCFFakeCube({atlas}, ld * s, -L, 0.0, fz2.yz, N, i);')
    else:
        lines += [f'{t}\t\t{"if" if k == 0 else "else if"} (slot == {k}) {var} *= PCFCube(shadowMapPoint[{k}], ld * s, -L, 0.0, fz2.yz, N);'
                  for k in range(4)]
    if is_spot:
        lines.append(f'{t}\t}}')
    lines.append(f'{t}}}')
    return lines


def _direct_function(frag, defs: str) -> str:
    is_shadows = '_ShadowMap' in defs
    is_spot = '_Spot' in defs

    body = ['void fz_direct(const vec3 P, const vec3 N, const vec3 V, const vec3 f0, const float roughness,',
            '\tout vec3 diffuse, out vec3 specular) {',
            '\tdiffuse = vec3(0.0);',
            '\tspecular = vec3(0.0);']

    if is_shadows:
        frag.add_uniform('bool receiveShadow')

    # --- Sun (Armory lights one sun) ---------------------------------------
    if '_Sun' in defs:
        frag.add_uniform('vec3 sunCol', '_sunColor')
        frag.add_uniform('vec3 sunDir', '_sunDirection')
        frag.add_uniform('vec4 fzSunData', link='_fzSunData')
        body += ['\t{',
                 '\t\tvec3 L = sunDir;',
                 '\t\tfloat vis = 1.0;']
        if is_shadows:
            body += _sun_shadow(frag, defs, 'vis')
        body += ['\t\tdiffuse += sunCol * fzSunData.x * fz_sun_diffuse(N, L, fzSunData.y) * vis;',
                 '\t\tfloat ff = fzSunData.y * fzSunData.y / (1.0 + fzSunData.y * fzSunData.y);',
                 '\t\tspecular += sunCol * fzSunData.z * fz_specular(N, V, L, f0, roughness, ff) * vis;',
                 '\t}']

    # --- One point or spot light --------------------------------------------
    if '_SinglePoint' in defs:
        _point_uniforms(frag, is_spot)
        body += ['\t{',
                 '\t\tvec3 ld = pointPos - P;',
                 '\t\tfloat dist = length(ld);',
                 '\t\tvec3 L = ld / dist;',
                 '\t\tfloat vis = fz_distance_window(dist * dist, fzPointData.w);']
        if is_spot:
            # As Armory: with _Spot, the project's one light is a spot light
            body.append('\t\tvis *= fz_spot_mask(L, spotDir, spotRight, spotData.zw, spotData.x, fzPointData2.x);')
        if is_shadows:
            body += _point_shadow(frag, is_spot, 'vis')
        body += ['\t\tdiffuse += pointCol * fzPointData.x * fz_point_diffuse(N, L, dist, fzPointData.y, fzPointData.z) * vis;',
                 '\t\tfloat ff = fz_point_form_factor(dist, fzPointData.y, fzPointData.z);',
                 '\t\tspecular += pointCol * fzPointData2.y * fz_specular(N, V, L, f0, roughness, ff) * vis;',
                 '\t}']

    # --- Clustered lights: every light, no cluster culling (D8) ------------
    if '_Clusters' in defs:
        _cluster_uniforms(frag, defs)
        body += ['\tfor (int i = 0; i < min(fzLightCount, maxLights); i++) {',
                 '\t\tvec3 ld = lightsArray[i * 3].xyz - P;',
                 '\t\tfloat dist = length(ld);',
                 '\t\tvec3 L = ld / dist;',
                 '\t\tvec4 fz0 = fzLightsArray[i * 4];',
                 '\t\tvec4 fz1 = fzLightsArray[i * 4 + 1];',
                 '\t\tfloat vis = fz_distance_window(dist * dist, fz0.w);']
        if is_spot:
            body += ['\t\tbool isSpot = lightsArray[i * 3 + 2].y != 0.0;',
                     '\t\tif (isSpot) vis *= fz_spot_mask(L, lightsArraySpot[i * 2].xyz, lightsArraySpot[i * 2 + 1].xyz,',
                     '\t\t\tvec2(lightsArray[i * 3].w, lightsArray[i * 3 + 1].w), lightsArray[i * 3 + 2].y, fz1.x);']
        if is_shadows:
            body += _cluster_shadow(defs, 'vis')
        body += ['\t\tvec3 col = lightsArray[i * 3 + 1].xyz;',
                 '\t\tdiffuse += col * fz0.x * fz_point_diffuse(N, L, dist, fz0.y, fz0.z) * vis;',
                 '\t\tfloat ff = fz_point_form_factor(dist, fz0.y, fz0.z);',
                 '\t\tspecular += col * fz1.y * fz_specular(N, V, L, f0, roughness, ff) * vis;',
                 '\t}']

    body.append('}')
    return '\n'.join(body)


def add_shader_info(frag, grouped: bool = False) -> None:
    """Adds the Fuzion light library and fz_shader_info, or with `grouped`
    its light-group variant fz_shader_info_g and fz_in_groups (idempotent)."""
    add_library(frag)
    if ('void fz_shader_info_g' if grouped else 'void fz_shader_info') in frag.functions:
        return
    if grouped:
        frag.add_function(glsl.load('fz_groups'))
    frag.add_function(_shader_info_function(frag, _defs(), grouped))


def _indent(lines):
    return ['\t' + ln for ln in lines]


def _shader_info_function(frag, defs: str, grouped: bool = False) -> str:
    """Goo's Shader Info node (calc_shader_info in Goo 4.4.3's legacy engine,
    read for its behaviour, not copied; SHADER_INFO_PLAN.md section 1.2), over
    the same lights as fz_direct:

        diffuse      sum of each light's diffuse radiance with no visibility
                     (no shadow, spot cone or distance window)
        castSh       1 - sum((1 - window * cone * shadow) * w) / max(sum(w), 1),
                     w = the brightest channel of the light's colour in Goo's
                     units times its diffuse factor; the area outside a
                     spot's cone and beyond the distance window counts as
                     shadow, and the floor of 1 dilutes dim lights' shadows
        halfLambert  sum (not average) of 0.5 * N.L + 0.5 over the lights;
                     the sun's L is its direction

    fz_shader_info: every light counts, as for Goo's default light groups
    (gate 2a). fz_shader_info_g (gate 2b, SHADER_INFO_PLAN.md 14.1 rule 6)
    takes the node's light set (lg0, lg1) and shadow set (sg0, sg1): a light
    sharing no light-group bit is skipped entirely; one sharing a light bit
    but no shadow bit adds to diffuse and halfLambert but to neither sum of
    castSh. The parser uses it only for a node whose sets leave out one of
    the project's lights, so every other node keeps gate 2a's function.
    Self Shadows is gate 2c (the parser warns where a material needs it)."""
    is_shadows = '_ShadowMap' in defs
    is_spot = '_Spot' in defs
    name = 'fz_shader_info_g' if grouped else 'fz_shader_info'
    sets = 'const ivec4 lg0, const ivec4 lg1, const ivec4 sg0, const ivec4 sg1, ' if grouped else ''
    body = [f'void {name}(const vec3 P, const vec3 Nin, {sets}out vec3 diffuse, out float castSh, '
            'out float halfLambert) {',
            '\tvec3 N = normalize(Nin);',
            '\tdiffuse = vec3(0.0);',
            '\thalfLambert = 0.0;',
            '\tfloat wsum = 0.0;',
            '\tfloat castSum = 0.0;']
    if is_shadows:
        frag.add_uniform('bool receiveShadow')

    def light(head, lit, tail, g0, g1):
        # head + lit: the light's geometry, Diffuse Shading and Half-lambert;
        # tail: its Cast Shadows weight. Grouped: the light set decides all of
        # it, the shadow set the tail
        if not grouped:
            return head + lit + tail
        return ([f'\t\tif (fz_in_groups({g0}, {g1}, lg0, lg1)) {{'] + _indent(head + lit)
                + [f'\t\t\tif (fz_in_groups({g0}, {g1}, sg0, sg1)) {{'] + _indent(_indent(tail))
                + ['\t\t\t}', '\t\t}'])

    if '_Sun' in defs:
        frag.add_uniform('vec3 sunCol', '_sunColor')
        frag.add_uniform('vec3 sunDir', '_sunDirection')
        frag.add_uniform('vec4 fzSunData', link='_fzSunData')
        if grouped:
            frag.add_uniform('vec4 fzSunGroups[2]', link='_fzSunGroups')
        head = ['\t\tvec3 L = sunDir;',
                '\t\tvec3 c = sunCol * fzSunData.x;']
        lit = ['\t\tdiffuse += c * fz_sun_diffuse(N, L, fzSunData.y);',
               '\t\thalfLambert += 0.5 * dot(L, N) + 0.5;']
        tail = ['\t\tfloat sh = 1.0;']
        if is_shadows:
            tail += _sun_shadow(frag, defs, 'sh')
        tail += ['\t\tfloat w = max(c.r, max(c.g, c.b));',
                 '\t\tcastSum += (1.0 - sh) * w;',
                 '\t\twsum += w;']
        body += ['\t{'] + light(head, lit, tail, 'fzSunGroups[0]', 'fzSunGroups[1]') + ['\t}']

    if '_SinglePoint' in defs:
        _point_uniforms(frag, is_spot)
        if grouped:
            frag.add_uniform('vec4 fzPointGroups[2]', link='_fzPointGroups')
        head = ['\t\tvec3 ld = pointPos - P;',
                '\t\tfloat dist = length(ld);',
                '\t\tvec3 L = ld / dist;',
                '\t\tvec3 c = pointCol * fzPointData.x;']
        lit = ['\t\tdiffuse += c * fz_point_diffuse(N, L, dist, fzPointData.y, fzPointData.z);',
               '\t\thalfLambert += 0.5 * dot(L, N) + 0.5;']
        tail = ['\t\tfloat atten = fz_distance_window(dist * dist, fzPointData.w);']
        if is_spot:
            tail.append('\t\tatten *= fz_spot_mask(L, spotDir, spotRight, spotData.zw, spotData.x, fzPointData2.x);')
        tail.append('\t\tfloat sh = 1.0;')
        if is_shadows:
            tail += _point_shadow(frag, is_spot, 'sh')
        tail += ['\t\tfloat w = max(c.r, max(c.g, c.b));',
                 '\t\tcastSum += (1.0 - atten * sh) * w;',
                 '\t\twsum += w;']
        body += ['\t{'] + light(head, lit, tail, 'fzPointGroups[0]', 'fzPointGroups[1]') + ['\t}']

    if '_Clusters' in defs:
        _cluster_uniforms(frag, defs)
        if grouped:
            frag.add_uniform('vec4 fzLightGroups[maxLights * 2]', link='_fzLightGroups')
        head = ['\t\tvec3 ld = lightsArray[i * 3].xyz - P;',
                '\t\tfloat dist = length(ld);',
                '\t\tvec3 L = ld / dist;',
                '\t\tvec4 fz0 = fzLightsArray[i * 4];',
                '\t\tvec4 fz1 = fzLightsArray[i * 4 + 1];',
                '\t\tvec3 c = lightsArray[i * 3 + 1].xyz * fz0.x;']
        lit = ['\t\tdiffuse += c * fz_point_diffuse(N, L, dist, fz0.y, fz0.z);',
               '\t\thalfLambert += 0.5 * dot(L, N) + 0.5;']
        tail = ['\t\tfloat atten = fz_distance_window(dist * dist, fz0.w);']
        if is_spot:
            tail += ['\t\tbool isSpot = lightsArray[i * 3 + 2].y != 0.0;',
                     '\t\tif (isSpot) atten *= fz_spot_mask(L, lightsArraySpot[i * 2].xyz, lightsArraySpot[i * 2 + 1].xyz,',
                     '\t\t\tvec2(lightsArray[i * 3].w, lightsArray[i * 3 + 1].w), lightsArray[i * 3 + 2].y, fz1.x);']
        tail.append('\t\tfloat sh = 1.0;')
        if is_shadows:
            tail += _cluster_shadow(defs, 'sh')
        tail += ['\t\tfloat w = max(c.r, max(c.g, c.b));',
                 '\t\tcastSum += (1.0 - atten * sh) * w;',
                 '\t\twsum += w;']
        body.append('\tfor (int i = 0; i < min(fzLightCount, maxLights); i++) {')
        body += light(head, lit, tail, 'fzLightGroups[i * 2]', 'fzLightGroups[i * 2 + 1]')
        body.append('\t}')

    body += ['\tcastSh = 1.0 - castSum / max(wsum, 1.0);',
             '}']
    return '\n'.join(body)


def flat_skinned_users(material) -> bool:
    """True when `material` has skinned users and every one of them is
    flat-shaded: its evaluated mesh has face normals only (no smooth face,
    no custom normals). Those are shaded with the deformed faces' normals,
    as Goo shades them. Smooth-shaded skinned meshes keep GPU skinning's
    rotated vertex normals (a documented difference at blended joints)."""
    import arm.material.mat_state as mat_state
    users = (mat_state.mat_users or {}).get(material) or []
    skinned = [o for o in users if arm.utils.export_bone_data(o)]
    if not skinned:
        return False
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for o in skinned:
        me = o.evaluated_get(depsgraph).data
        if getattr(me, 'normals_domain', None) != 'FACE':
            return False
    return True


def draws_back_faces(mat) -> bool:
    """Whether the material's camera contexts draw back faces, as the SDK
    decides it (make_mesh.draws_back_faces, patch 0013: the cull_modes hook,
    so Goo's Backface Culling for lit-node materials); Armory's Two-Sided on
    an SDK without that patch."""
    import arm.material.make_mesh as make_mesh
    if hasattr(make_mesh, 'draws_back_faces'):
        return bool(make_mesh.draws_back_faces())
    return bool(getattr(mat, 'arm_two_sided', False))


def write_forward_lighting(con_mesh, parse_opacity: bool) -> None:
    """Replaces Armory's forward lighting (make_mesh.make_forward_base, after
    the node graph) for a lit-node material: defines vVec, dotNV, direct and
    indirect, which make_forward turns into the fragment colour."""
    import arm.material.mat_state as mat_state

    vert = con_mesh.vert
    frag = con_mesh.frag
    defs = _defs()

    # The view vector, per fragment, as Goo's EEVEE computes it: towards the
    # camera, or the camera's backward axis for an orthographic camera
    # (projection [3][3] is 1 there, 0 for a perspective one). Armory
    # interpolates eyeDir = eye - wposition from the vertex shader, but writes
    # that line before wposition is assigned (Fuzion C15), and has no
    # orthographic case.
    frag.add_uniform('vec3 eye', '_cameraPosition')
    frag.add_uniform('vec3 fzEyeLook', '_cameraLook')
    frag.add_uniform('mat4 fzProj', '_projectionMatrix')
    frag.write_attrib('vec3 vVec = fzProj[3][3] == 0.0 ? normalize(eye - wposition) : -fzEyeLook;')

    # The shading normal, before the node graph reads it (attributes come
    # first in main()).
    mat = mat_state.material
    # Drawn from both sides (D15: Goo's Backface Culling off; else Armory's
    # Two-Sided): make_base flips n on back faces only after the node graph,
    # so a Shader to RGB in the graph would light a back face with its
    # front's normal.
    two_sided = draws_back_faces(mat)
    if con_mesh.is_elem('bone') and flat_skinned_users(mat):
        # Goo shades a deformed flat-shaded mesh with the deformed faces'
        # normals; GPU skinning rotates each vertex's normal by its own bone
        # blend and interpolates them, which bends the shading across a face
        # whose vertices have different weights. The deformed triangle's own
        # normal, turned towards the viewer (as Goo turns a back face's):
        frag.write_attrib('n = normalize(cross(dFdx(wposition), dFdy(wposition)));')
        frag.write_attrib('if (dot(n, vVec) < 0.0) n = -n;')
    elif two_sided:
        frag.write_attrib('if (!gl_FrontFacing) n = -n;')
    frag.write_attrib('float dotNV = max(dot(n, vVec), 0.0);')
    if two_sided:
        # Undo make_base's flip, written after the node graph: n already faces
        # the viewer
        frag.write('if (!gl_FrontFacing) n = -n;')

    add_library(frag, vert)

    shadeless = mat_state.emission_type == mat_state.EmissionType.SHADELESS
    frag.write('vec3 albedo = surfaceAlbedo(basecol, metallic);')
    frag.write('vec3 f0 = surfaceF0(basecol, metallic);')
    if shadeless:
        # Armory discards the direct light of emission-only materials (below);
        # skip the light loop. The usual Goo setup, Shader to RGB -> ... ->
        # Emission, is such a material: its lighting is all in Shader to RGB.
        frag.write('vec3 direct = vec3(0.0);')
    else:
        frag.write('vec3 fzDiffuse;')
        frag.write('vec3 fzSpecular;')
        frag.write('fz_direct(wposition, n, vVec, f0, roughness, fzDiffuse, fzSpecular);')
        frag.write('vec3 direct = albedo * fzDiffuse + fzSpecular * specular;')
    frag.write('vec3 indirect = albedo * fz_ambient(n) * occlusion;')

    # Approximate world reflections (D10), as Armory computes them, weighted
    # by the material's specular so that diffuse-only graphs get none
    if '_Brdf' in defs and ('_Rad' in defs or '_EnvCol' in defs):
        frag.add_uniform('sampler2D senvmapBrdf', link='$brdf.png')
        frag.add_uniform('float envmapStrength', link='_envmapStrength')
        frag.write('vec2 envBRDF = texelFetch(senvmapBrdf, ivec2(vec2(dotNV, 1.0 - roughness) * 256.0), 0).xy;')
        if '_Rad' in defs:
            frag.add_uniform('sampler2D senvmapRadiance', link='_envmapRadiance')
            frag.add_uniform('int envmapNumMipmaps', link='_envmapNumMipmaps')
            frag.write('vec3 reflectionWorld = reflect(-vVec, n);')
            frag.write('float lod = getMipFromRoughness(roughness, envmapNumMipmaps);')
            frag.write('vec3 prefilteredColor = textureLod(senvmapRadiance, envMapEquirect(reflectionWorld), lod).rgb;')
            if '_EnvLDR' in defs:
                frag.write('prefilteredColor = pow(prefilteredColor, vec3(2.2));')
        else:
            frag.add_uniform('vec3 backgroundCol', link='_backgroundCol')
            frag.write('vec3 prefilteredColor = backgroundCol;')
        frag.write('indirect += prefilteredColor * (f0 * envBRDF.x + envBRDF.y) * specular * envmapStrength * occlusion;')

    if mat_state.emission_type != mat_state.EmissionType.NO_EMISSION:
        frag.write('indirect += emissionCol;')
