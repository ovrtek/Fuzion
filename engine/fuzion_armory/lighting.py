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

The code is generated for the project's light mode and shadow settings
(Armory's world_defs), as Armory's own make_mesh.make_forward_base does, and
uses Armory's uniforms (sunCol, pointCol, lightsArray, ...) together with
fuzion.Lights' (_fzSunData, _fzPointData, _fzLightsArray, ...).

What is not reproduced (all documented in the compatibility matrix):
specular is approximate; contact shadows and Goo's soft shadows; light
groups (M3); several suns (Armory lights one); area lights are lit as point
lights; voxel GI/AO, SSRS and micro-shadowing are not applied to lit-node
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


def _direct_function(frag, defs: str) -> str:
    is_shadows = '_ShadowMap' in defs
    is_atlas = '_ShadowMapAtlas' in defs
    is_single_atlas = is_atlas and '_SingleAtlas' in defs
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
            shadowmap_sun = 'shadowMap'
            if is_atlas:
                shadowmap_sun = 'shadowMapAtlasSun' if not is_single_atlas else 'shadowMapAtlas'
                frag.add_uniform('vec2 smSizeUniform', '_shadowMapSize', included=True)
            frag.add_uniform(f'sampler2DShadow {shadowmap_sun}', top=True)
            frag.add_uniform('float shadowsBias', '_sunShadowsBias')
            body.append('\t\tif (receiveShadow) {')
            if '_CSM' in defs:
                frag.add_include('std/shadows.glsl')
                frag.add_uniform('vec4 casData[shadowmapCascades * 4 + 4]', '_cascadeData', included=True)
                frag.add_uniform('vec3 eye', '_cameraPosition')
                body.append(f'\t\t\tvis = shadowTestCascade({shadowmap_sun}, eye, P + N * shadowsBias * 10, shadowsBias);')
            else:
                # Armory interpolates LVP * position from the vertex shader; the
                # sun's projection is orthographic, so this is the same value
                frag.add_include('std/shadows.glsl')
                frag.add_uniform('mat4 fzLVP', '_biasLightViewProjectionMatrix')
                body += ['\t\t\tvec4 lp = fzLVP * vec4(P, 1.0);',
                         '\t\t\tvec3 lPos = lp.xyz / lp.w;',
                         '\t\t\tconst vec2 smSize = shadowmapSize;',
                         f'\t\t\tvis = PCF({shadowmap_sun}, lPos.xy, lPos.z - shadowsBias, smSize);']
            body.append('\t\t}')
        body += ['\t\tdiffuse += sunCol * fzSunData.x * fz_sun_diffuse(N, L, fzSunData.y) * vis;',
                 '\t\tfloat ff = fzSunData.y * fzSunData.y / (1.0 + fzSunData.y * fzSunData.y);',
                 '\t\tspecular += sunCol * fzSunData.z * fz_specular(N, V, L, f0, roughness, ff) * vis;',
                 '\t}']

    # --- One point or spot light --------------------------------------------
    if '_SinglePoint' in defs:
        frag.add_uniform('vec3 pointPos', link='_pointPosition')
        frag.add_uniform('vec3 pointCol', link='_pointColor')
        frag.add_uniform('vec4 fzPointData', link='_fzPointData')
        frag.add_uniform('vec4 fzPointData2', link='_fzPointData2')
        if is_spot:
            frag.add_uniform('vec3 spotDir', link='_spotDirection')
            frag.add_uniform('vec3 spotRight', link='_spotRight')
            frag.add_uniform('vec4 spotData', link='_spotData')
        body += ['\t{',
                 '\t\tvec3 ld = pointPos - P;',
                 '\t\tfloat dist = length(ld);',
                 '\t\tvec3 L = ld / dist;',
                 '\t\tfloat vis = fz_distance_window(dist * dist, fzPointData.w);']
        if is_spot:
            # As Armory: with _Spot, the project's one light is a spot light
            body.append('\t\tvis *= fz_spot_mask(L, spotDir, spotRight, spotData.zw, spotData.x, fzPointData2.x);')
        if is_shadows:
            frag.add_uniform('float pointBias', link='_pointShadowsBias')
            if is_spot:
                frag.add_uniform('mat4 LWVPSpot[1]', link='_biasLightViewProjectionMatrixSpotArray', included=True)
                frag.add_uniform('sampler2DShadow shadowMapSpot[1]', included=True)
                frag.add_uniform('sampler2D shadowMapSpotTransparent[1]', included=True)
                body += ['\t\tif (receiveShadow) {',
                         '\t\t\tvec4 lPos = LWVPSpot[0] * vec4(P + N * pointBias * 10, 1.0);',
                         '\t\t\tvis *= shadowTest(shadowMapSpot[0], lPos.xyz / lPos.w, pointBias);',
                         '\t\t}']
            else:
                frag.add_uniform('vec2 lightProj', link='_lightPlaneProj', included=True)
                frag.add_uniform('samplerCubeShadow shadowMapPoint[1]', included=True)
                frag.add_uniform('samplerCube shadowMapPointTransparent[1]', included=True)
                body += ['\t\tif (receiveShadow) {',
                         '\t\t\tvis *= PCFCube(shadowMapPoint[0], ld, -L, pointBias, lightProj, N);',
                         '\t\t}']
        body += ['\t\tdiffuse += pointCol * fzPointData.x * fz_point_diffuse(N, L, dist, fzPointData.y, fzPointData.z) * vis;',
                 '\t\tfloat ff = fz_point_form_factor(dist, fzPointData.y, fzPointData.z);',
                 '\t\tspecular += pointCol * fzPointData2.y * fz_specular(N, V, L, f0, roughness, ff) * vis;',
                 '\t}']

    # --- Clustered lights: every light, no cluster culling (D8) ------------
    if '_Clusters' in defs:
        frag.add_uniform('vec4 lightsArray[maxLights * 3]', link='_lightsArray')
        frag.add_uniform('vec4 fzLightsArray[maxLights * 2]', link='_fzLightsArray')
        frag.add_uniform('int fzLightCount', link='_fzLightCount')
        if is_spot:
            frag.add_uniform('vec4 lightsArraySpot[maxLights * 2]', link='_lightsArraySpot')
        if is_shadows:
            frag.add_uniform('vec2 lightProj', link='_lightPlaneProj', included=True)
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
        body += ['\tfor (int i = 0; i < min(fzLightCount, maxLights); i++) {',
                 '\t\tvec3 ld = lightsArray[i * 3].xyz - P;',
                 '\t\tfloat dist = length(ld);',
                 '\t\tvec3 L = ld / dist;',
                 '\t\tvec4 fz0 = fzLightsArray[i * 2];',
                 '\t\tvec4 fz1 = fzLightsArray[i * 2 + 1];',
                 '\t\tfloat vis = fz_distance_window(dist * dist, fz0.w);']
        if is_spot:
            body += ['\t\tbool isSpot = lightsArray[i * 3 + 2].y != 0.0;',
                     '\t\tif (isSpot) vis *= fz_spot_mask(L, lightsArraySpot[i * 2].xyz, lightsArraySpot[i * 2 + 1].xyz,',
                     '\t\t\tvec2(lightsArray[i * 3].w, lightsArray[i * 3 + 1].w), lightsArray[i * 3 + 2].y, fz1.x);']
        if is_shadows:
            body += ['\t\tfloat bias = lightsArray[i * 3 + 2].x;',
                     '\t\tif (receiveShadow && lightsArray[i * 3 + 2].z != 0.0) {']
            if is_spot:
                body += ['\t\t\tif (isSpot) {',
                         '\t\t\t\tvec4 lPos = LWVPSpotArray[i] * vec4(P + N * bias * 10, 1.0);']
                if is_atlas:
                    atlas = 'shadowMapAtlasSpot' if not is_single_atlas else 'shadowMapAtlas'
                    body.append(f'\t\t\t\tvis *= shadowTest({atlas}, lPos.xyz / lPos.w, bias);')
                else:
                    body += [f'\t\t\t\t{"if" if k == 0 else "else if"} (i == {k}) vis *= shadowTest(shadowMapSpot[{k}], lPos.xyz / lPos.w, bias);'
                             for k in range(4)]
                body += ['\t\t\t}', '\t\t\telse {']
            if is_atlas:
                atlas = 'shadowMapAtlasPoint' if not is_single_atlas else 'shadowMapAtlas'
                body.append(f'\t\t\t\tvis *= PCFFakeCube({atlas}, ld, -L, bias, lightProj, N, i);')
            else:
                body += [f'\t\t\t\t{"if" if k == 0 else "else if"} (i == {k}) vis *= PCFCube(shadowMapPoint[{k}], ld, -L, bias, lightProj, N);'
                         for k in range(4)]
            if is_spot:
                body.append('\t\t\t}')
            body.append('\t\t}')
        body += ['\t\tvec3 col = lightsArray[i * 3 + 1].xyz;',
                 '\t\tdiffuse += col * fz0.x * fz_point_diffuse(N, L, dist, fz0.y, fz0.z) * vis;',
                 '\t\tfloat ff = fz_point_form_factor(dist, fz0.y, fz0.z);',
                 '\t\tspecular += col * fz1.y * fz_specular(N, V, L, f0, roughness, ff) * vis;',
                 '\t}']

    body.append('}')
    return '\n'.join(body)


def write_forward_lighting(con_mesh, parse_opacity: bool) -> None:
    """Replaces Armory's forward lighting (make_mesh.make_forward_base, after
    the node graph) for a lit-node material: defines vVec, dotNV, direct and
    indirect, which make_forward turns into the fragment colour."""
    import arm.material.mat_state as mat_state

    vert = con_mesh.vert
    frag = con_mesh.frag
    tese = con_mesh.tese
    defs = _defs()

    frag.write_attrib('vec3 vVec = normalize(eyeDir);')
    frag.write_attrib('float dotNV = max(dot(n, vVec), 0.0);')
    sh = tese if tese is not None else vert
    sh.add_out('vec3 eyeDir')
    sh.add_uniform('vec3 eye', '_cameraPosition')
    sh.write('eyeDir = eye - wposition;')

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
