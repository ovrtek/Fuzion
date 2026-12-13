# Fuzion baseline summary

## gameplay_forward

- Blender: `4.5.17 LTS` hash `2f5ec98689b8` built 2026-11-24 (Goo Engine nodes present: False)
- Elapsed: 0.23 s
- PASS static icon check
- PASS register Armory add-on
- PASS build + save test scene
- PASS Armory export_data
- Icon literals missing in this build: `SEQUENCE_COLOR_01` (armory/blender/arm/props_ui.py:774), `SEQUENCE_COLOR_01` (armory/blender/arm/props_ui.py:1452)
- Generated GLSL files: 44; build files: 58
- Scene exported: True; Level2 exported: True
  - `Ground` (mesh_object): traits=armory.trait.physics.bullet.RigidBody,armory.trait.internal.UniformsManager
  - `AV_Rig` (object): traits=arm.node.AV_Gameplay; bone_actions=action_AV_Rig_AV_Idle.json,action_AV_Rig_AV_Attack.json,action_AV_Rig_AV_Shared_Dodge.json
  - `AV_Frame` (mesh_object): traits=armory.trait.internal.UniformsManager
  - `Crate` (mesh_object): traits=armory.trait.SimpleRotateObject,armory.trait.physics.bullet.RigidBody,armory.trait.internal.UniformsManager; object_actions=action_CrateAction.json
  - `Bullet` (mesh_object): traits=armory.trait.internal.UniformsManager
- Baked action `action_AV_Rig_AV_Attack.json`: 1/2 tracks move (Root:transform 1/20, Arm:transform 19/20)
- Baked action `action_AV_Rig_AV_Idle.json`: 1/2 tracks move (Root:transform 1/20, Arm:transform 19/20)
- Baked action `action_AV_Rig_AV_Shared_Dodge.json`: 0/2 tracks move (Root:transform 1/20, Arm:transform 1/20)
- Baked action `action_CrateAction.json`: 1/1 tracks move (CrateAction:zloc 30/30)
- Rig actions: {"actions": ["AV_Idle", "AV_Attack", "AV_Shared_Dodge"], "action_has_slots_api": true, "slots": {"AV_Idle": ["OBAV_Rig"], "AV_Attack": ["OBAV_Rig"], "AV_Shared_Dodge": ["OBDonor_Rig"]}, "legacy_fcurves": {"AV_Idle": 3, "AV_Attack": 3, "AV_Shared_Dodge": 3}, "nla_strips": {"AV_Attack": {"action_slot": "OBAV_Rig"}, "AV_Shared_Dodge": {"action_slot": "OBDonor_Rig"}}}

## gameplay_deferred

- Blender: `4.5.17 LTS` hash `2f5ec98689b8` built 2026-11-24 (Goo Engine nodes present: False)
- Elapsed: 0.24 s
- PASS static icon check
- PASS register Armory add-on
- PASS build + save test scene
- PASS Armory export_data
- Icon literals missing in this build: `SEQUENCE_COLOR_01` (armory/blender/arm/props_ui.py:774), `SEQUENCE_COLOR_01` (armory/blender/arm/props_ui.py:1452)
- Generated GLSL files: 46; build files: 60
- Scene exported: True; Level2 exported: True
  - `Ground` (mesh_object): traits=armory.trait.physics.bullet.RigidBody,armory.trait.internal.UniformsManager
  - `AV_Rig` (object): traits=arm.node.AV_Gameplay; bone_actions=action_AV_Rig_AV_Idle.json,action_AV_Rig_AV_Attack.json,action_AV_Rig_AV_Shared_Dodge.json
  - `AV_Frame` (mesh_object): traits=armory.trait.internal.UniformsManager
  - `Crate` (mesh_object): traits=armory.trait.SimpleRotateObject,armory.trait.physics.bullet.RigidBody,armory.trait.internal.UniformsManager; object_actions=action_CrateAction.json
  - `Bullet` (mesh_object): traits=armory.trait.internal.UniformsManager
- Baked action `action_AV_Rig_AV_Attack.json`: 1/2 tracks move (Root:transform 1/20, Arm:transform 19/20)
- Baked action `action_AV_Rig_AV_Idle.json`: 1/2 tracks move (Root:transform 1/20, Arm:transform 19/20)
- Baked action `action_AV_Rig_AV_Shared_Dodge.json`: 0/2 tracks move (Root:transform 1/20, Arm:transform 1/20)
- Baked action `action_CrateAction.json`: 1/1 tracks move (CrateAction:zloc 30/30)
- Rig actions: {"actions": ["AV_Idle", "AV_Attack", "AV_Shared_Dodge"], "action_has_slots_api": true, "slots": {"AV_Idle": ["OBAV_Rig"], "AV_Attack": ["OBAV_Rig"], "AV_Shared_Dodge": ["OBDonor_Rig"]}, "legacy_fcurves": {"AV_Idle": 3, "AV_Attack": 3, "AV_Shared_Dodge": 3}, "nla_strips": {"AV_Attack": {"action_slot": "OBAV_Rig"}, "AV_Shared_Dodge": {"action_slot": "OBDonor_Rig"}}}

## materials

- Blender: `4.5.17 LTS` hash `2f5ec98689b8` built 2026-11-24 (Goo Engine nodes present: False)
- Elapsed: 1.45 s
- PASS static icon check
- PASS register Armory add-on
- PASS build + save test scene
- PASS Armory export_data
- Icon literals missing in this build: `SEQUENCE_COLOR_01` (armory/blender/arm/props_ui.py:774), `SEQUENCE_COLOR_01` (armory/blender/arm/props_ui.py:1452)
- Generated GLSL files: 157; build files: 350

Shader node coverage: {"cannot_instantiate": 1, "accepted": 67, "unsupported": 26, "no_outputs": 1, "accepted_with_warnings": 2}

| Node | node.type | Goo-only | Armory status | Detail |
|---|---|---|---|---|
| ShaderNode |  |  | cannot_instantiate | Error: Node type ShaderNode undefined
 |
| ShaderNodeAddShader | ADD_SHADER |  | accepted |  |
| ShaderNodeAmbientOcclusion | AMBIENT_OCCLUSION |  | unsupported | Node tree "cov_ShaderNodeAmbientOcclusion": material node type AMBIENT_OCCLUSION not supported |
| ShaderNodeAttribute | ATTRIBUTE |  | accepted |  |
| ShaderNodeBackground | BACKGROUND |  | unsupported | Node tree "cov_ShaderNodeBackground": material node type BACKGROUND not supported |
| ShaderNodeBevel | BEVEL |  | unsupported | Node tree "cov_ShaderNodeBevel": material node type BEVEL not supported |
| ShaderNodeBlackbody | BLACKBODY |  | accepted |  |
| ShaderNodeBrightContrast | BRIGHTCONTRAST |  | accepted |  |
| ShaderNodeBsdfAnisotropic | BSDF_GLOSSY |  | accepted |  |
| ShaderNodeBsdfDiffuse | BSDF_DIFFUSE |  | accepted |  |
| ShaderNodeBsdfGlass | BSDF_GLASS |  | accepted |  |
| ShaderNodeBsdfHair | BSDF_HAIR |  | unsupported | Node tree "cov_ShaderNodeBsdfHair": material node type BSDF_HAIR not supported |
| ShaderNodeBsdfHairPrincipled | BSDF_HAIR_PRINCIPLED |  | unsupported | Node tree "cov_ShaderNodeBsdfHairPrincipled": material node type BSDF_HAIR_PRINCIPLED not supported |
| ShaderNodeBsdfMetallic | BSDF_METALLIC |  | unsupported | Node tree "cov_ShaderNodeBsdfMetallic": material node type BSDF_METALLIC not supported |
| ShaderNodeBsdfPrincipled | BSDF_PRINCIPLED |  | accepted |  |
| ShaderNodeBsdfRayPortal | BSDF_RAY_PORTAL |  | unsupported | Node tree "cov_ShaderNodeBsdfRayPortal": material node type BSDF_RAY_PORTAL not supported |
| ShaderNodeBsdfRefraction | BSDF_REFRACTION |  | unsupported | Node tree "cov_ShaderNodeBsdfRefraction": material node type BSDF_REFRACTION not supported |
| ShaderNodeBsdfSheen | BSDF_SHEEN |  | accepted |  |
| ShaderNodeBsdfToon | BSDF_TOON |  | unsupported | Node tree "cov_ShaderNodeBsdfToon": material node type BSDF_TOON not supported |
| ShaderNodeBsdfTranslucent | BSDF_TRANSLUCENT |  | accepted |  |
| ShaderNodeBsdfTransparent | BSDF_TRANSPARENT |  | accepted |  |
| ShaderNodeBump | BUMP |  | accepted |  |
| ShaderNodeCameraData | CAMERA |  | accepted |  |
| ShaderNodeClamp | CLAMP |  | accepted |  |
| ShaderNodeCombineColor | COMBINE_COLOR |  | accepted |  |
| ShaderNodeCombineHSV | COMBHSV |  | accepted |  |
| ShaderNodeCombineRGB | COMBRGB |  | accepted |  |
| ShaderNodeCombineXYZ | COMBXYZ |  | accepted |  |
| ShaderNodeDisplacement | DISPLACEMENT |  | accepted |  |
| ShaderNodeEeveeSpecular | EEVEE_SPECULAR |  | unsupported | Node tree "cov_ShaderNodeEeveeSpecular": material node type EEVEE_SPECULAR not supported |
| ShaderNodeEmission | EMISSION |  | accepted |  |
| ShaderNodeFloatCurve | CURVE_FLOAT |  | unsupported | Node tree "cov_ShaderNodeFloatCurve": material node type CURVE_FLOAT not supported |
| ShaderNodeFresnel | FRESNEL |  | accepted |  |
| ShaderNodeGamma | GAMMA |  | accepted |  |
| ShaderNodeHairInfo | HAIR_INFO |  | accepted |  |
| ShaderNodeHoldout | HOLDOUT |  | accepted |  |
| ShaderNodeHueSaturation | HUE_SAT |  | accepted |  |
| ShaderNodeInvert | INVERT |  | accepted |  |
| ShaderNodeLayerWeight | LAYER_WEIGHT |  | accepted |  |
| ShaderNodeLightFalloff | LIGHT_FALLOFF |  | accepted |  |
| ShaderNodeLightPath | LIGHT_PATH |  | accepted |  |
| ShaderNodeMapRange | MAP_RANGE |  | accepted |  |
| ShaderNodeMapping | MAPPING |  | accepted |  |
| ShaderNodeMath | MATH |  | accepted |  |
| ShaderNodeMix | MIX |  | accepted |  |
| ShaderNodeMixRGB | MIX_RGB |  | unsupported | Node tree "cov_ShaderNodeMixRGB": material node type MIX_RGB not supported |
| ShaderNodeMixShader | MIX_SHADER |  | accepted |  |
| ShaderNodeNewGeometry | NEW_GEOMETRY |  | accepted |  |
| ShaderNodeNormal | NORMAL |  | accepted |  |
| ShaderNodeNormalMap | NORMAL_MAP |  | accepted |  |
| ShaderNodeObjectInfo | OBJECT_INFO |  | accepted |  |
| ShaderNodeParticleInfo | PARTICLE_INFO |  | accepted |  |
| ShaderNodePointInfo | POINT_INFO |  | unsupported | Node tree "cov_ShaderNodePointInfo": material node type POINT_INFO not supported |
| ShaderNodeRGB | RGB |  | accepted |  |
| ShaderNodeRGBCurve | CURVE_RGB |  | accepted |  |
| ShaderNodeRGBToBW | RGBTOBW |  | accepted |  |
| ShaderNodeScript |  |  | no_outputs |  |
| ShaderNodeSeparateColor | SEPARATE_COLOR |  | accepted |  |
| ShaderNodeSeparateHSV | SEPHSV |  | accepted |  |
| ShaderNodeSeparateRGB | SEPRGB |  | accepted |  |
| ShaderNodeSeparateXYZ | SEPXYZ |  | accepted |  |
| ShaderNodeShaderToRGB | SHADERTORGB |  | unsupported | Node tree "cov_ShaderNodeShaderToRGB": material node type SHADERTORGB not supported |
| ShaderNodeSqueeze | SQUEEZE |  | unsupported | Node tree "cov_ShaderNodeSqueeze": material node type SQUEEZE not supported |
| ShaderNodeSubsurfaceScattering | SUBSURFACE_SCATTERING |  | accepted |  |
| ShaderNodeTangent | TANGENT |  | accepted |  |
| ShaderNodeTexBrick | TEX_BRICK |  | accepted |  |
| ShaderNodeTexChecker | TEX_CHECKER |  | accepted |  |
| ShaderNodeTexCoord | TEX_COORD |  | accepted |  |
| ShaderNodeTexEnvironment | TEX_ENVIRONMENT |  | unsupported | Environment Texture node is not supported for object node trees, using default value |
| ShaderNodeTexGabor | TEX_GABOR |  | unsupported | Node tree "cov_ShaderNodeTexGabor": material node type TEX_GABOR not supported |
| ShaderNodeTexGradient | TEX_GRADIENT |  | accepted |  |
| ShaderNodeTexIES | TEX_IES |  | unsupported | Node tree "cov_ShaderNodeTexIES": material node type TEX_IES not supported |
| ShaderNodeTexImage | TEX_IMAGE |  | accepted |  |
| ShaderNodeTexMagic | TEX_MAGIC |  | accepted |  |
| ShaderNodeTexNoise | TEX_NOISE |  | accepted |  |
| ShaderNodeTexPointDensity | TEX_POINTDENSITY |  | accepted |  |
| ShaderNodeTexSky | TEX_SKY |  | accepted |  |
| ShaderNodeTexVoronoi | TEX_VORONOI |  | accepted_with_warnings | Input "Exponent" not found on node "Voronoi Texture", returning default 1.0 |
| ShaderNodeTexWave | TEX_WAVE |  | accepted |  |
| ShaderNodeTexWhiteNoise | TEX_WHITE_NOISE |  | unsupported | Node tree "cov_ShaderNodeTexWhiteNoise": material node type TEX_WHITE_NOISE not supported |
| ShaderNodeUVAlongStroke | UVALONGSTROKE |  | unsupported | Node tree "cov_ShaderNodeUVAlongStroke": material node type UVALONGSTROKE not supported |
| ShaderNodeUVMap | UVMAP |  | accepted |  |
| ShaderNodeValToRGB | VALTORGB |  | accepted |  |
| ShaderNodeValue | VALUE |  | accepted |  |
| ShaderNodeVectorCurve | CURVE_VEC |  | accepted |  |
| ShaderNodeVectorDisplacement | VECTOR_DISPLACEMENT |  | unsupported | Node tree "cov_ShaderNodeVectorDisplacement": material node type VECTOR_DISPLACEMENT not supported |
| ShaderNodeVectorMath | VECT_MATH |  | accepted |  |
| ShaderNodeVectorRotate | VECTOR_ROTATE |  | accepted_with_warnings | Input "Rotation" not found on node "Vector Rotate", returning default None |
| ShaderNodeVectorTransform | VECT_TRANSFORM |  | accepted |  |
| ShaderNodeVertexColor | VERTEX_COLOR |  | accepted |  |
| ShaderNodeVolumeAbsorption | VOLUME_ABSORPTION |  | unsupported | Node tree "cov_ShaderNodeVolumeAbsorption": material node type VOLUME_ABSORPTION not supported |
| ShaderNodeVolumeCoefficients | VOLUME_COEFFICIENTS |  | unsupported | Node tree "cov_ShaderNodeVolumeCoefficients": material node type VOLUME_COEFFICIENTS not supported |
| ShaderNodeVolumeInfo | VOLUME_INFO |  | unsupported | Node tree "cov_ShaderNodeVolumeInfo": material node type VOLUME_INFO not supported |
| ShaderNodeVolumePrincipled | PRINCIPLED_VOLUME |  | unsupported | Node tree "cov_ShaderNodeVolumePrincipled": material node type PRINCIPLED_VOLUME not supported |
| ShaderNodeVolumeScatter | VOLUME_SCATTER |  | unsupported | Node tree "cov_ShaderNodeVolumeScatter": material node type VOLUME_SCATTER not supported |
| ShaderNodeWavelength | WAVELENGTH |  | accepted |  |
| ShaderNodeWireframe | WIREFRAME |  | accepted |  |
