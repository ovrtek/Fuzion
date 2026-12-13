# Fuzion Engine — Phase 1 Feasibility Report

**Status:** draft for review. No engine code has been changed.
**Date:** 2026-12-13
**Scope:** Phase 1 only (compatibility and feasibility). Nothing in this report starts Phase 2.

---

## 1. Summary

**Verdict: feasible, as a set of modular extensions to Armory's material exporter and forward renderer.** There is no need to embed EEVEE or rewrite either engine. Neither is recommended.

What was established:

1. **Exact versions were identified and inspected.**
   - Goo Engine 4.4.3 is the `goo-engine-v4.4-release` branch at `745be86`, based on Blender 4.4.3.
   - ArmorySDK-2026-2 is `armory3d/armory_legacy` tag `26.02` at `36cb9e3`.
   - Section 2 lists commits and what each was compared against.
2. **The export-stage baseline works.** Armory 26.02 registers on the Blender 4.4 Python API. It exports a gameplay test scene, with both the forward and deferred renderers, containing:
   - traits and logic nodes
   - rigid bodies
   - a skinned rig with actions
   - object animation
   - a speaker
   - a second scene

   The same run on Blender 4.5.17 LTS, which Armory officially supports, gives identical gameplay results.
3. **Two real compatibility bugs were found.** Both have small fixes:
   - **C1:** a missing UI icon in Blender 4.4 that breaks drawing of the Armory play/stop UI.
   - **C2:** shared actions with slots are baked as frozen poses, with no warning. This affects 4.4 and 4.5.
4. **None of Goo's 13 new shader nodes are exported by Armory today.** Every one fails with "material node type … not supported". Goo also adds engine-level features that Armory ignores entirely:
   - light groups
   - Shadow ID self-shadow separation
   - the restored EEVEE Legacy material and scene settings
5. **The central architectural gap.** Armory turns a material graph into PBR surface parameters (base colour, roughness, …) and lights the surface *after* the graph. Goo's core NPR tools need lighting results *inside* the graph:
   - Shader Info
   - Shader to RGB
   - light groups

   So Fuzion has to generate lighting code that node outputs can read. This is the one change that needs your approval before Phase 3 (decision D1).

What is **not** verified (see §11 and §14):

- The compile and run stage: Haxe, khamake, krafix shader compilation, and Krom or HTML5 execution.
- Your actual Goo Engine 4.4.3 install.
- The OVRTEK AV TEST project.

From this environment, the Kha toolchain at the commits ArmorySDK pins could not be assembled. Your computer and project files were not reachable either. The harness in `tools/baseline/` is ready to run on your machine.

**Decisions needed from you** (detail in §10):

| # | Decision | Recommendation |
|---|---|---|
| D1 | How lit-node features (Shader Info, Shader to RGB, light groups) are rendered | Forward path only. Deferred projects keep working; lit-node materials draw in a forward pass. |
| D2 | How Fuzion's changes to Armory are maintained | A version-controlled fork of ArmorySDK 26.02 with small hook patches plus a separate `fuzion` module. |
| D3 | Licence policy for runtime shader code | Runtime GLSL is clean-room or ported from permissively licensed (MIT) originals, never copied from Goo's GPL GLSL. |
| D4 | Target platforms for 1.0 | Krom/desktop first. HTML5/WebGL2 is best-effort, with documented feature fallbacks. |
| D5 | Outline approach | Inverted hull (per material) plus an optional post-process edge pass. Line Art/Grease Pencil export is deferred. |
| D6 | Fixing C1/C2 in the SDK copy used by the AV TEST stable branch | Yes, as two small patches on the version-controlled copy (never the original install). |

---

## 2. Scope, sources and method

### 2.1 Versions inspected

| Component | Source | Revision | Notes |
|---|---|---|---|
| Goo Engine 4.4.3 | `github.com/dillongoostudios/goo-engine`, branch `goo-engine-v4.4-release` | `745be868b640f48373f3c165b5ed3761bdf7fc57` (2026-11-24, "Merge pull request #133") | Details below the table. |
| Blender 4.4.3 (Goo's base) | `projects.blender.org/blender/blender` tag `v4.4.3` | `802179c5` | Used to diff Goo against. |
| EEVEE Legacy reference | Blender tag `v4.1.1` | — | Used to tell Goo's resurrected legacy engine apart from Goo's own changes to it. |
| ArmorySDK-2026-2 | `github.com/armory3d/armory_legacy` tag `26.02` | `36cb9e3e0d18448a55f76e4473ccc398811a6839` (2026-02-05) | Details below the table. |
| Kha (pinned by SDK) | `armory3d/Kha` | `32a9716b` | Contains Tools/linux_x64 at `61a4aa9`. Pins Kinc `6d4b229` and KincTools `35e72a7`. |

Goo Engine 4.4.3:

- The repo has no tags.
- `BLENDER_VERSION 404`, patch 3, `version_cycle " Goo Engine"`.
- Binaries are distributed via Patreon only.

ArmorySDK-2026-2:

- A monorepo: `armory/` (add-on and runtime, including iron and zui), `armorcore`, `Krom`, `lib/` (haxebullet, haxerecast, armory2d, armory_tools), `nodejs`, plus the Kha submodule.
- The add-on declares `bl_info` version `(2025, 9, 0)` and Blender `(4, 5, 0)`.
- A later tag `26.12` exists. It was not used, per "do not upgrade".
- The older `armsdk` repository stops at 2024.12. `armory3d/armory` is now a different project, so it is not the SDK.

### 2.2 What could not be accessed

- **Your installed copies.** No computer folder was shared with this session, so your Goo Engine binary, your ArmorySDK-2026-2 install and the AV TEST project were not available. All findings come from upstream sources at the matching revisions.
  - Your SDK may contain local changes. If so, re-run the harness against it (Appendix A).
- **Goo Engine features page** (`dillongoostudios.com/gooengine-features`). It was unreachable from this environment, so the inventory in §5 comes from source inspection only and was not cross-checked against the page.
- **Compile/run toolchain.** The Kha submodule's armory3d forks of khamake, Kinc and KincTools could not be fetched without credentials. Assembling an equivalent toolchain from upstream Kode repositories was attempted and stopped before execution. So Haxe compilation, krafix shader compilation and Krom runtime were not run here.
- **Exact Blender 4.4.3 Python module.** The harness used `bpy` 4.4.0 from PyPI as the 4.4 stand-in, with `bpy` 4.5.17 LTS as a control. One 4.4.0-only upstream bug (C7) showed up and is not present in 4.4.3.

### 2.3 Method

1. Diffed Goo against Blender v4.4.3: 6429 files differ. Of these, 5692 are under `tests/files`; most of the rest are icons and release assets. Every code change in source, scripts and the RNA/DNA layers was read.
2. Diffed Goo's `draw/engines/gooengine/` against EEVEE Legacy from v4.1.1, to separate restored legacy code from Goo additions.
3. Audited Armory 26.02's exporter in these areas:
   - `arm/material/*`, `arm/exporter.py`, `make*.py`, `write_data.py`, `props*.py`
   - runtime: `Sources/iron`, `Shaders/`
   - the Blender API calls it makes on 4.4
4. Built a headless harness (`tools/baseline/`):
   - It registers the Armory add-on from an SDK copy into an isolated Blender profile.
   - It builds test scenes and runs Armory's full Python export stage (`make.export_data`).
   - It then inspects what was written: scene JSON, baked actions, generated GLSL, `khafile.js`.
   - It never modifies the SDK.

---

## 3. Baseline results (export stage)

Full results are in `docs/phase1/baseline-results/bpy-4.4.0/` and `.../bpy-4.5.17/` (summary, per-phase JSON report, log).

### 3.1 Steps

| Step | 4.4.0 forward | 4.4.0 deferred | 4.5.17 forward | 4.5.17 deferred |
|---|---|---|---|---|
| Static icon check | flags C1 | flags C1 | literal missing, but not reached on 4.5 | same |
| Register Armory add-on | PASS | PASS | PASS | PASS |
| Build and save test scene | PASS | PASS | PASS | PASS |
| `make.export_data` | PASS | PASS | PASS | PASS |
| Generated GLSL files | 44 | 46 | 44 | 46 |
| Exporter warnings | 2 (Level2 has no world/camera, as designed) | 2 | 2 | 2 |

### 3.2 What the gameplay scene exported

| Item | Result |
|---|---|
| Scenes | `AVTest` and `Level2` both exported. |
| Haxe trait | Bundled `armory.trait.SimpleRotateObject` attached to `Crate`. |
| Logic Nodes | Tree `AV_Gameplay` compiled to the Haxe source `arm.node.AV_Gameplay` (92 lines) and attached to `AV_Rig`. It uses On Init, Print, Keyboard, Mouse, Gamepad, Spawn Object, Apply Impulse, Play Action From, Set Scene. |
| Physics | `PhysicsWorld` scene trait; `RigidBody` on `Ground` and `Crate`. |
| Skinned rig | `AV_Rig` with skinned mesh `AV_Frame`; bone actions exported. |
| Bone action `AV_Idle` (active) | moves (Arm bone: 19 of 20 distinct frames). |
| Bone action `AV_Attack` (NLA strip) | moves (19 of 20). |
| Bone action `AV_Shared_Dodge` (NLA strip, slot from another rig) | **frozen: 1 of 20 distinct frames, no warning (C2).** |
| Object action `CrateAction` | moves (30 of 30). |
| Speaker | exported as `speaker_object`. |
| Lights | Sun, point and spot exported. |
| Build configuration | `khafile.js` generated, with renderer defines (forward: `arm_csm`, `arm_clusters`, `rp_renderer=Forward`, …). |

### 3.3 Shader-node coverage (every `ShaderNode*` type in the build)

| Build | accepted | with warnings | unsupported | other |
|---|---|---|---|---|
| bpy 4.4.0 | 66 | 2 | 26 | 2 (abstract base, Script) |
| bpy 4.5.17 | 67 | 2 | 26 | 2 |

The only differences between the two builds:

- Diffuse BSDF is accepted on 4.5.17 but not on 4.4.0. This is upstream bug C7 and does not apply to Goo 4.4.3.
- 4.5.17 has a new Volume Coefficients node, which is unsupported.

**Material translation on 4.4.x (4.4.1 and later) therefore behaves like the officially supported 4.5.** The NPR-relevant gaps are listed in §8.

---

## 4. Compatibility issues

Severity scale:

- **High**: breaks a workflow.
- **Medium**: silently wrong output.
- **Low**: cosmetic or latent.

| ID | Severity | Affects | Issue | Evidence | Proposed fix |
|---|---|---|---|---|---|
| C1 | High (UI) | Blender/Goo 4.4.x | `props_ui.py:771-776` and `:1449-1453` use the icon `SEQUENCE_COLOR_01` for `3.0 <= version < 4.5`. Blender 4.4 already renamed it to `STRIP_COLOR_01`, so drawing the Armory play/stop panel raises an error while a game is running or building. | Static check against the build's icon enum; both lines flagged on 4.4.0. | Change the gate to `< (4, 4, 0)`. Two lines. |
| C2 | Medium (silent) | Blender 4.4 and 4.5 (slotted actions) | Armory bakes actions by swapping `animation_data.action` (`exporter.py` ≈1100–1205) without setting `action_slot`. An action whose slot was authored on another rig (a shared or library action) bakes as a frozen pose, with no warning. | `AV_Shared_Dodge` bakes with 0 moving tracks on 4.4.0 and on 4.5.17. | When baking, assign a matching slot (or the action's first slot) and warn when the slot was authored for a different ID. |
| C3 | Medium (parity) | Goo | Armory reads almost none of the EEVEE Legacy settings that Goo restores. For example, bloom "follow Blender" only applies for Blender < 4.3, although Goo restores `scene.eevee.bloom_*`. | `props_ui.py:1918` and `write_data.py:625` gate on `< (4, 3, 0)`. | Fuzion maps Goo/EEVEE Legacy settings to `arm_*` properties (§9.9). |
| C4 | High (NPR) | Goo | All 13 Goo nodes fail with "material node type … not supported". The material is then not exported correctly. | Source audit; `cycles.py` dispatches on `node.type` through `node_meta.ALL_NODES`. | Fuzion node parsers (§9). |
| C5 | Low (robustness) | All Unix hosts | On every start, Armory chmods SDK binaries to `0o777` (`armory.py:501-542`). It raises `FileNotFoundError` if any of them is missing, for example in an SDK without the Kha submodule. | First harness run. | Tolerate missing files; use `0o755`. Optional. |
| C6 | Low (unverified) | All | `write_data.py` adds library paths `iron` and `lib/zui`, which do not exist in 26.02: iron and zui now live in `armory/Sources`. This is probably harmless because the sources are found another way. | Source audit. | Confirm during the first real compile. |
| C7 | N/A for Goo | bpy 4.4.0 only | Diffuse BSDF reports `DIFFUSE_BSDF` instead of `BSDF_DIFFUSE`. This is an upstream 4.4.0 bug, fixed in 4.4.1. | Checked Blender v4.4.0–v4.5.0 sources. | None. Mentioned only so the 4.4.0 baseline is not misread. |
| C8 | Medium (parity) | All | Armory evaluates a single shadowed sun (`sunCol`/`sunDir` with cascaded shadow maps) plus clustered point and spot lights. Goo, like EEVEE Legacy, lights with any number of suns, each with cascades, and up to 128 lights. | `make_mesh.py:717-757`; Goo `MAX_LIGHT 128`. | Document. Optionally add a second shadowed sun later (§9.2). |
| C9 | Medium (parity) | All | Colour management differs: Armory tonemaps with its own operator (default Filmic; options Off, Filmic, Filmic2, Reinhard, Uncharted). Blender/Goo renders use the scene view transform (AgX by default; NPR work often uses Standard). | `props_renderpath.py:613`. | Map view transform to Armory: Standard → tonemap Off. AgX needs a new operator or LUT. |

Armory officially lists Blender 4.5, 4.2, 3.6 and 3.3. On 4.4 it only shows a warning; it does not block (`armory.py:314`). Apart from C1 and C2, nothing in the export stage behaved differently on 4.4 than on 4.5.

---

## 5. Goo Engine 4.4.3 NPR inventory (from source)

### 5.1 How Goo renders

- Goo brings back **EEVEE Legacy** as a separate draw engine in `source/blender/draw/engines/gooengine/`:
  - render engine idname `BLENDER_EEVEE`, shown as "Goo Engine"
  - draw engine idname `EEVEE`
  - shader infos `eevee_legacy_*`

  It also restores the old draw-list GPU API to support that engine.
- It runs next to the stock EEVEE Next engine (`BLENDER_EEVEE_NEXT`).
- The GLSL for Goo's new nodes returns early unless `EEVEE_ENGINE` is defined. So **Shader Info, Set Depth, Screenspace Info and Curvature only work in the Goo engine**; under EEVEE Next they compile to no-ops. This matters for reference renders: they must use the Goo engine.
- EEVEE Legacy is a forward renderer with a depth prepass. Lighting is evaluated per material in the fragment shader, which is the same model as Armory's forward path.

### 5.2 New shader nodes (13 registered)

Node sources are `source/blender/nodes/shader/nodes/node_shader_<name>.cc`. GLSL is `source/blender/gpu/shaders/material/gpu_shader_material_<name>.glsl`. Lighting helpers are in `gooengine/shaders/closure_eval_surface_lib.glsl`.

| Node (idname / `node.type`) | Inputs → outputs | Implementation notes | Needs Goo engine |
|---|---|---|---|
| **Shader Info** `ShaderNodeShaderInfo` / `SHADERINFO` | WorldPosition, Normal → Diffuse Shading (col), Cast Shadows, Self Shadows, Ambient Lighting (col), Half-lambert factor | `calc_shader_info()` loops over lights; details below the table. | yes |
| **Light Info** `ShaderNodeLightInfo` / `LIGHT_INFO` | (pointer to a light object) → Light Color, Light Power, Perceptual Power | Values are captured as uniforms when the shader compiles. Perceptual Power is sRGB → L\*. `node_shader_light_info_new.cc` exists but is not compiled. | no |
| **Screenspace Info** `ShaderNodeScreenspaceInfo` / `SCREENSPACEINFO` | View Position → Scene Color, Scene Depth | Scene Color reads `refractColorBuffer`, so it needs screen refraction (`USE_REFRACTION`). Scene Depth reads the HiZ `maxzBuffer` and converts to positive view-space depth. | yes |
| **Set Depth** `ShaderNodeSetDepth` / `SET_DEPTH` | Shader, View Depth (default `abs(viewPosition.z)`) → Shader | Writes `gl_FragDepth = get_depth_from_view_z(...)`. | yes |
| **Curvature** `ShaderNodeCurvature` / `CURVATURE` | Samples (≤64, default 8), Sample Radius, Thickness, Scale → Scene Curvature, Scene Rim | Screen-space depth sampling along 8 rotated directions × N × 2 taps from `maxzBuffer`. Texel size is hard-coded to 1/1920 × 1/1080. Uses `alphaHashOffset` for jitter. | yes |
| **Hex Grid Texture** `ShaderNodeTexHexagon` / `TEX_HEXAGON` | Vector, Scale, Size, Radius, Roundness → Value, Color, Hex Coords, Position, Cell UV, Cell ID | GLSL plus a CPU multi-function (so it also works in Geometry Nodes). Uses `hash_vec3_to_vec3`. | no |
| **Twirl** `ShaderNodeTwirl` / `TWIRL` | vector inputs → Vector | About 15 lines of pure maths. | no |
| **Water Ripples** `ShaderNodeWaterRipples` / `WATER_RIPPLES` | Vector, Time, Scale, Intensity, Speed, Detail, Bias (+ Mode) → Distorted Vector, Mask | Hash-based procedural. **Time is usually animated**, which needs a runtime uniform in Armory. | no |
| **Sdf Primitive** `ShaderNodeSdfPrimitive` / `SDF_PRIMITIVE` | position and shape parameters → distance | 16 3D and 28 2D primitives. | no |
| **Sdf Operator** `ShaderNodeSdfOp` / `SDF_OP` | distances → distance | About 33 operations: union/intersection/difference with smooth, stairs, chamfer, columns, round variants, and others. | no |
| **Sdf Vector Operator** `ShaderNodeSdfVectorOp` / `SDF_VECTOR_OP` | vector → vector | About 23 operations: twist, bend, repeat, polar, tileset, grid, and others. | no |
| **Sdf Noise** `ShaderNodeSdfNoise` / `SDF_NOISE` | position → distance | fbm SDF. | no |
| **OKLab Color Ramp** `ShaderNodeOKLabColorRamp` / `OKLAB_COLOR_RAMP` | Fac → Color, Alpha | 1–2 stops are computed in the shader. 3 or more stops are baked into a 257-texel colour-band texture via `BKE_colorband_evaluate_oklab`. Has a multi-function. | no |

How Shader Info is computed (`calc_shader_info()`):

- It loops over all lights. A light is skipped when its `light_group_bits` share no bit with the material's (or the node's) light groups.
- **Diffuse Shading** is the sum of `l_color × l_diff × light_diffuse(...)`. **It is not multiplied by shadow visibility**: shadows are separate outputs. Area lights are masked to their front side.
- **Cast Shadows** is `1 − Σ(1 − vis·contact)·w / max(Σw, 1)`, where `w = max(l_color) × l_diff`. Only lights in the shadow light groups contribute.
- **Self Shadows** uses the same weighting, but samples shadows with the Shadow ID test inverted, so only shadows the object casts on itself remain.
- **Half-lambert** is the *sum* over lights of `0.5·dot(L, N) + 0.5`. It is not averaged.
- **Ambient** is `probe_evaluate_world_diff(N)`, the world diffuse irradiance.
- `use_own_light_groups` gives the node its own `light_group_bits[4]` and `light_group_shadow_bits[4]`, passed to GLSL with `floatBitsToInt`.

Stock nodes that Goo modified (Principled, Subsurface Scattering, Gabor, Specular, World Normals, Vector Math) only add the legacy-engine closure path. No new behaviour needs exporting.

### 5.3 Engine-level features

| Feature | Where | Behaviour |
|---|---|---|
| **Light Groups** | `int light_group_bits[4]` on Light (default `{0,0,0,1}`), Material (`light_group_bits`, `light_group_shadow_bits`) and the Shader Info node. UI and name management in `scripts/startup/goo_engine_light_groups.py`. | Details below the table. |
| **Shadow ID / Check Self Shadowing** | `Material.check_shadow_id` (`MA_SHADOW_ID`) → per-material define `USE_SHADOW_ID`. Shadow pass writes the object `resource_id` into a parallel `R16UI` layer (`R32UI` with `use_shadow_id_high_bitdepth`): `shadow_cube_id_pool`, `shadow_cascade_id_pool`. | Details below the table. |
| **Restored EEVEE Legacy settings** | Scene `eevee.*`: `use_bloom` and bloom parameters, SSR, GTAO, `shadow_cube_size`, `shadow_cascade_size`, `use_shadow_high_bitdepth`, `use_shadow_id_high_bitdepth`, `use_soft_shadows`, volumetrics, SSS, `gi_*`. Light: `shadow_buffer_bias`, `clip_end`, contact shadows. Material: `blend_method`, `shadow_method`, `show_transparent_back`, `use_screen_refraction`, `refraction_depth`, `use_sss_translucency`, `alpha_threshold`. | Same meaning as in Blender ≤ 4.1. |
| **Custom holdout** | `BKE_material_use_custom_holdout()` returns true when `blend_method != SOLID`. | Holdout behaviour for blended materials. |
| **Bloom render pass** | `EEVEE_RENDER_PASS_BLOOM` | Compositing input. |
| **Colour band OKLab** | Stock colour-band evaluation gains OKLab support (shared with the OKLab ramp). | |
| **Grease Pencil and other non-shading changes** | Texture modifier random UV/fill, auto-close strokes, Geometry Nodes `gn_camera_override`, constraint `invert_all`. | Authoring tools. Not runtime NPR. |

Light Groups:

- There are 128 named groups. The Python layer maps a name to a bit with `index = bit // 32`, `mask = 1 << ((bit + 1) % 32)`. Bit 127 is the default group.
- A light lights a surface only if their bits intersect. Shadows are gated the same way by the material's shadow groups.
- **An exporter should read the packed `light_group_bits` integers directly** rather than re-deriving them from names.

Shadow ID:

- Sampling gathers the four ID texels around the sample (`textureGather` on a `usampler2DArray`), compares each with the receiver's `resource_id`, and bilinearly mixes the matches. A magic `+0.50195` offset is applied to the fractional position.
- In normal lighting the match counts as lit, so shadows an object casts on itself are removed.
- Shader Info "Self Shadows" inverts the test, so only self-shadows remain.

### 5.4 Items from your list that are not separate Goo features

- **Half-Lambert** and **custom toon lighting**:
  - Half-Lambert is a Shader Info output.
  - In Goo, "toon lighting" is a material-graph pattern: Shader Info or Shader to RGB, then a colour ramp, constant interpolation or OKLab ramp, then Emission.
  - **Toon BSDF** falls back to Diffuse in Goo's engine too (`gpu_shader_material_toon.glsl`, "Fallback to diffuse").
- **Outlines.** Goo has **no outline node or outline pass**. Goo outline workflows use one of:
  - an inverted hull (Solidify with flipped normals plus a backface-culled material)
  - Line Art or Freestyle (stock Blender)
  - screen-space edges built from Screenspace Info, Curvature or depth
- **Grease Pencil / Line Art.** These are stock Blender. Goo only adds small authoring tweaks (above).
- **Shader to RGB** is stock EEVEE Legacy and works in Goo's engine. It is central to most NPR graphs, so it is treated as an NPR requirement.

---

## 6. Armory 26.02 rendering architecture (relevant parts)

**Material translation**

- `arm/material/cycles.py` walks the node graph. `node_meta.ALL_NODES` (`node_meta.py:65`) is a module-level dict mapping `node.type` (or `bl_idname` for custom nodes) to parse functions.
- Shader nodes reduce to fixed surface outputs: base colour, roughness, metallic, occlusion, specular, opacity, emission, IOR.
- **There is no node that can see lit radiance.** Lighting is added after the graph by `make_mesh.py`.
- `parse_shader` (`cycles.py:214`) accepts a fixed tuple of BSDF types. It excludes `BSDF_REFRACTION` and `BSDF_TOON`, although `parse_bsdfrefraction` exists. `parse_bsdftoon` is an empty, unregistered stub (`nodes_shader.py:274`).
- Holdout only sets occlusion to 0 (`nodes_shader.py:250`).

**Forward path** (`make_mesh.make_forward_base`, `make_mesh.py:583`)

- Emits per-material fragment lighting for one sun (`sunCol`, `sunDir`, cascaded `shadowTestCascade` with PCF) plus clustered point and spot lights (`make_cluster.write`, `sampleLight`).
- **Light data:** the `lightsArray` uniform holds 3 vec4 per light (position; colour; bias, spot cut-off, has-shadow). It is filled in `Sources/iron/object/LightObject.hx` (≈line 521). The light limit is `rp_max_lights` (options start at 4, 8, 16).
- **Optional passes:**
  - `rp_depthprepass`
  - `rp_depth_texture`: a depth copy for materials with `arm_depth_read`
  - `rp_ssrefr`: copies colour before drawing refractive meshes
  - `rp_bloom`

**Deferred path**

- Writes a G-buffer; lighting runs in the `deferred_light` pass (`make_mesh.make_deferred`, `make_mesh.py:196`).

**Material properties**

- `arm_cast_shadow`, `arm_receive_shadow`, `arm_blending*`, `arm_discard`, `arm_two_sided`, `arm_cull_mode`, `arm_depth_read`, `arm_custom_material`.
- `arm_next_pass`: an extra pass per mesh through `MeshObject` `nextPass`. This is a ready-made hook for inverted-hull outlines.
- Value, RGB and image nodes can be exposed as runtime parameters (`arm_material_param`).

**Platform layer**

- Kha `TextureFormat` offers RGBA32, L8, RGBA128, DEPTH16, RGBA64, A32 (R32F) and A16. **There are no integer formats**, so Goo's `R16UI` Shadow ID layer must be emulated with R32F (exact up to 2²⁴ IDs) and four manual texel fetches.
- Krom is the default "Play" target. Shaders are GLSL cross-compiled by krafix to HLSL, Metal, SPIR-V or GLSL ES.
- WebGL2 (GLSL ES 3.0) has no `textureGather`. `floatBitsToInt` and `gl_FragDepth` exist there.

**Not present in Armory**

- Grease Pencil export.
- An outline system.
- Any reading of light groups or Shadow ID.

---

## 7. NPR compatibility matrix

**Legend**

- **Path:** F = forward, D = deferred.
- **Effort** (rough, one engineer, including reference scene and test):
  - S: up to 3 days
  - M: 1–2 weeks
  - L: 2–4 weeks
  - XL: more than a month
- **Parity risk:** how hard it is to match Goo's output, not just compile.
- **Phase:** 0.1–0.4 as in your roadmap.

### 7.1 Lighting and shading

| Feature | Goo implementation | Armory 26.02 today | Required Fuzion work | Path | Platform notes | Effort | Parity risk | Phase |
|---|---|---|---|---|---|---|---|---|
| **Lit-node infrastructure** (prerequisite) | Closure evaluation available anywhere in the graph | None: lighting is after the graph | Emit a GLSL light-loop library (sun with cascades plus cluster loop) that node outputs can call. Generate the material in "lit-node mode" when the graph contains Shader Info, Shader to RGB or light groups. | F (D: draw as forward, see D1) | All | L | — | 0.2 |
| **Shader to RGB** | EEVEE Legacy closure-to-colour | Unsupported | Evaluate the incoming BSDF with the light loop; output colour. | F | All | M | Medium: Armory's BRDF differs from EEVEE's | 0.2 |
| **Shader Info → Diffuse Shading** | Σ light colour × diffuse term, unshadowed | Unsupported | Light-loop function with the same weighting; area lights front-masked. | F | All | M | Medium: light units and falloff must match | 0.2 |
| **Shader Info → Cast Shadows** | Weighted shadow visibility (see §5.2) | Unsupported | Same weighting over Armory's sun cascades and spot/point shadow atlas. | F | All | M | Medium: shadow filtering (PCF vs Goo soft shadows) differs | 0.2 |
| **Shader Info → Self Shadows** | Shadow ID, inverted test | Unsupported | Needs the Shadow ID buffer (below). Without it, output the same value as Cast Shadows and warn. | F | All (R32F) | M (after Shadow ID) | Medium | 0.2 |
| **Shader Info → Ambient Lighting** | World diffuse irradiance | Unsupported | Use Armory's irradiance spherical harmonics (`shIrradiance(n, shirr)` from `_envmapIrradiance`, or constant world colour when probes are off). | F/D | All | S | Low–Medium | 0.2 |
| **Shader Info → Half-lambert factor** | Σ(0.5·N·L + 0.5) | Unsupported | Trivial inside the light loop. | F | All | S | Low | 0.2 |
| **Light Groups (lighting mask)** | 4×32-bit masks on Light and Material | Not read | Export `light_group_bits` per light and per material. Add a parallel uniform array per light, 4 ints packed as float bits, keeping `lightsArray`'s stride unchanged. Skip a light when the masks don't intersect. Applies to *all* lighting of the material, not only Shader Info. | F | All | M | Low | 0.2 |
| **Light Groups (shadow mask)** | `light_group_shadow_bits` | Not read | Same data; gate the shadow lookup. | F | All | S | Low | 0.2 |
| **Per-node light groups** (Shader Info "own light groups") | Node-local masks | — | Constant masks in the generated GLSL. | F | All | S | Low | 0.2 |
| **Light Info** | Uniforms captured from a light object | Unsupported | Bind to the runtime light's colour and strength through an object reference, so animated lights update. Goo captures at compile time, so decide whether to match that or improve on it. | F/D | All | S | Low | 0.2 |
| **Shadow ID (Check Self Shadowing)** | `R16UI`/`R32UI` ID layer, `textureGather` compare | None | Add an R32F (`A32`) ID target to the shadow-map pass; write the object ID in the shadowmap shader. In lit materials, do 4 `texelFetch` + compare + bilinear mix. Cascade and cube-atlas layouts differ from Goo's. | F | WebGL2 needs `EXT_color_buffer_float` for R32F targets | L | Medium: atlas layout and bias differ | 0.2 |
| **Toon BSDF** | Falls back to Diffuse | Unsupported (stub) | Map to diffuse, as Goo does. Optionally offer a true toon BSDF as a Fuzion extension. | F/D | All | S | Low | 0.2 |
| **Multiple shadowed suns** | Yes | One sun | Optional: a second sun with cascades, or treat extra suns as unshadowed. | F/D | All | M | — | 0.4 |
| **Area lights in Shader Info** | Front-masked | Armory has area lights through its own path | Include in the light loop when enabled. | F | All | S | Medium | 0.2 |

### 7.2 Depth and screen space

| Feature | Goo implementation | Armory 26.02 today | Required Fuzion work | Path | Platform notes | Effort | Parity risk | Phase |
|---|---|---|---|---|---|---|---|---|
| **Set Depth** | `gl_FragDepth` from view depth | Unsupported | Write `gl_FragDepth` in mesh and depth or shadow contexts. Disables early-Z for those materials. | F/D | `gl_FragDepth` OK on WebGL2. **krafix → HLSL `SV_Depth` still needs verifying.** | M | Low | 0.3 |
| **Screenspace Info → Scene Depth** | HiZ `maxzBuffer` | `rp_depth_texture` copy exists | Enable the depth copy when this node is used; convert to positive view depth. | F | All | S | Low | 0.3 |
| **Screenspace Info → Scene Color** | `refractColorBuffer` (screen refraction) | `rp_ssrefr` copy exists | Reuse the SS-refraction colour copy. The material is drawn after opaque geometry, like Goo's refraction materials. | F | All | M | Medium: draw ordering | 0.3 |
| **Curvature (Scene Curvature, Scene Rim)** | Screen-space depth taps, fixed 1920×1080 texel size | Unsupported | Port the sampling over the depth copy; use the real screen size. Options: match Goo's fixed texel size for parity, or use the real one. | F | Cost scales with Samples | M | Medium: noise and jitter differ (`alphaHashOffset`) | 0.3 |
| **Scene-colour / depth-based effects** (soft particles, intersection lines, fog) | Built from the two nodes above | Partly (manual) | Comes with the two nodes above. | F | — | — | — | 0.3 |

### 7.3 Procedural nodes

| Feature | Goo implementation | Armory 26.02 today | Required Fuzion work | Path | Platform notes | Effort | Parity risk | Phase |
|---|---|---|---|---|---|---|---|---|
| **Twirl** | Pure GLSL | Unsupported | GLSL function and parser. | F/D | All | S | Low | 0.3 (or earlier, §15) |
| **Hex Grid Texture** | GLSL plus hash | Unsupported | Port; match Blender's hash functions exactly. | F/D | All | S–M | Low if hashes match | 0.3 |
| **Water Ripples** | GLSL plus hash; Time input | Unsupported | Port. Map an animated or driven Time input to a runtime uniform (`_time`, or a material parameter). | F/D | All | M | Low | 0.3 |
| **SDF Primitive / Operator / Vector Operator / Noise** | About 75 functions, MIT-origin (Inigo Quilez, hg_sdf) | Unsupported | Port from the MIT originals. Mostly mechanical, but large. | F/D | Shader size grows | L | Low | 0.3 |
| **OKLab Color Ramp** | 1–2 stops computed; 3+ baked to a 257-texel texture | Unsupported | Generate GLSL for ≤ N stops, or bake a 1D texture at export time (Armory already exports image assets). | F/D | All | M | Low | 0.3 |
| **Colour band OKLab interpolation** | Stock ramp with OKLab mode | Armory's ramp ignores it | Add an OKLab path to the ramp parser. | F/D | All | S | Low | 0.3 |

### 7.4 Transparency, outlines and compositing

| Feature | Goo implementation | Armory 26.02 today | Required Fuzion work | Path | Platform notes | Effort | Parity risk | Phase |
|---|---|---|---|---|---|---|---|---|
| **Blend modes** (`blend_method` Opaque, Clip, Hashed, Blend) and `alpha_threshold` | EEVEE Legacy | Separate `arm_blending` and `arm_discard` | Map Goo settings to `arm_*` at export. Hashed has no Armory equivalent: use clip plus dither. | F/D | All | S | Medium (Hashed) | 0.4 |
| **`shadow_method`, `show_transparent_back`** | EEVEE Legacy | `arm_cast_shadow`, cull mode | Map them. | F/D | All | S | Low | 0.4 |
| **Screen refraction** (`use_screen_refraction`, `refraction_depth`) | EEVEE Legacy | `rp_ssrefr` exists; `BSDF_REFRACTION` excluded by `parse_shader` | Enable the refraction parser; map the settings. | F | All | M | Medium | 0.4 |
| **Holdout / custom holdout** | Holdout closure; custom holdout for blended materials | Holdout only sets occlusion to 0 | Write alpha 0 and colour 0 to the framebuffer; define how the clear colour composes. Only meaningful if compositing over something else. | F | All | M | Medium | 0.4 |
| **Outlines: inverted hull** | Modelling technique (Solidify, flipped normals) | Works if modelled; `arm_next_pass` exists | Fuzion "Outline" material option that generates a `next_pass` shell: vertex extrusion along normals, front-face culled, screen-space-constant width, skinned. | F/D | All | M | Low | 0.4 |
| **Outlines: screen-space edge pass** | Built from depth/curvature in material graphs | None | Post-process pass on depth (and normals in deferred) with per-material mask IDs. | F/D | All | M | Medium | 0.4 |
| **Line Art / Grease Pencil / Freestyle** | Stock Blender (offline, geometry-based) | No Grease Pencil export | Options: bake Line Art to mesh strips at export (static only), or a runtime silhouette-edge extractor. Both are large and approximate. | — | — | XL | High | 0.4 (investigate) |
| **Bloom** (restored EEVEE settings) | EEVEE Legacy bloom | `rp_bloom` with own parameters | Map `scene.eevee.bloom_*` to Armory bloom (fixes C3). | F/D | All | S | Medium (kernel differs) | 0.4 |
| **AO node / GTAO** | EEVEE Legacy GTAO | Armory SSAO; AO node unsupported | Map GTAO settings; implement the AO node from the SSAO buffer (approximate). | D (F partial) | All | M | High | 0.4 |
| **Render passes / compositor** (bloom pass, AOVs, cryptomatte) | Offline compositor | Not applicable at runtime | Out of scope, except what is reproduced as post-processing. Document. | — | — | — | — | 0.4 (document) |
| **Colour management** (view transform, look, exposure) | Blender OCIO | Own tonemap operator | Standard → tonemap Off; Filmic → nearest; AgX → new operator or LUT. Needed for any parity measurement. | post | All | S–M | Medium | 0.1 (Standard) / 0.4 (AgX) |

### 7.5 Cross-cutting requirements

| Requirement | Notes | Phase |
|---|---|---|
| **Skinned and animated meshes** | Every lit-node and depth feature must run in Armory's skinning variant: positions and normals come from skinned vertex data, and the shadow pass also needs the Shadow ID output. Every reference scene gets a skinned variant. | all |
| **Animated node inputs** | Goo scenes drive node values with keyframes or drivers (e.g. `#frame` into Water Ripples Time). Armory only exposes explicitly marked parameters. Fuzion needs an export-time mapping from animated node sockets to runtime uniforms. | 0.3 |
| **Deferred renderer** | Lit-node materials need per-material light-loop data that a G-buffer does not carry. Recommended: draw them in a forward sub-pass after the deferred lighting (D1). | 0.2 |

---

## 8. Stock-node coverage relevant to NPR

These Armory-unsupported stock nodes appear often in NPR graphs. All come from the harness table in §3.3.

| Node | Why it matters | Work |
|---|---|---|
| Shader to RGB | Core of most toon graphs | Lit-node (§7.1) |
| Toon BSDF | Old toon setups | Map to diffuse |
| Float Curve | Shaping light ramps | Bake a curve LUT; same approach as RGB Curves, which already works |
| White Noise Texture | Hash-based variation | Port |
| Ambient Occlusion (colour output) | Cavity masks | Approximation (§7.4) |
| Refraction BSDF | Glass and screens | Enable the existing parser |
| Metallic BSDF | Metal parts on Antivirus frames | Map to Principled with metallic = 1 |
| Gabor Texture | Hatching-like patterns | Port (moderate) |
| Mix (legacy MixRGB) | Old files | Convert at export |

Two nodes export with a warning because Armory reads sockets that changed in Blender 4.x:

- Voronoi: "Exponent".
- Vector Rotate: "Rotation".

Small parser updates fix both.

---

## 9. Architecture requirements and proposed design

### 9.1 Principles

- **No changes to your installed SDK or Goo build.** Fuzion lives in this repository and in a version-controlled copy (fork) of ArmorySDK 26.02 (D2).
- **Hooks, not rewrites.** The Armory exporter already dispatches nodes through `node_meta.ALL_NODES`. Goo nodes have built-in `node.type` values (`SHADERINFO`, `TEX_HEXAGON`, …), so a `fuzion` module can register parsers without changing `cycles.py`'s dispatch. Two things do need small, well-defined hook points in `make_mesh.py`:
  - lit-node mode
  - Shadow ID in the shadowmap context
- **Feature flags.** Every Fuzion feature is detected from the materials and scene and emits code only when used. A project with no Goo nodes must produce **byte-identical shaders** to stock Armory. This is the regression test for "preserve existing functionality".

### 9.2 Lit-node materials (the central change, D1)

- Add a GLSL library, `fuzion_lighting.glsl`. It exposes:
  - `fz_light_loop_diffuse(P, N, groups)`
  - `fz_light_loop_shadows(P, N, groups, shadowGroups)`
  - `fz_eval_closure(closure, P, N, V)`
  - a half-Lambert accumulator

  They are built on Armory's existing sun-cascade sampling and cluster light iteration (`make_cluster`).
- When a material graph contains Shader Info, Shader to RGB or uses light groups, `make_mesh` generates it in **lit-node mode**:
  - Node outputs can call the loop functions.
  - The final surface goes through the normal Armory lighting, masked by light groups.
  - If the graph ends in Emission (typical for toon), lighting is skipped.
- **Deferred projects:** lit-node materials are drawn in a forward pass after deferred lighting. Armory already supports mixed forward drawing for blended materials. Every other material stays deferred.

### 9.3 Light groups

Data layout:

- Exporter: write `light_group_bits[4]` per light and `light_group_bits` and `light_group_shadow_bits` per material into the scene JSON.
- Runtime: `LightObject.hx` fills a new `lightGroupsArray` uniform, 4 ints per light stored as float bits, in the same order as `lightsArray`. The sun gets its own uniform.

Masking is decided by material type:

| Material type | How groups are applied |
|---|---|
| Forward | Compile-time constants per material. |
| Deferred | Not possible without a G-buffer channel, so material masks force the forward pass. |

### 9.4 Shadow ID

- The shadow-map render target gains an R32F ID attachment at atlas resolution. It is only allocated when any material uses Shadow ID or Self Shadows.
- The shadowmap fragment shader writes the object ID. The receiving shader compares 4 fetched texels and mixes them bilinearly, as Goo does.
- WebGL2 needs `EXT_color_buffer_float` for this. Without it, the feature falls back to no ID separation and logs a warning.

### 9.5 Screen-space inputs

- **Scene Depth and Curvature** reuse `rp_depth_texture`, switched on automatically when used.
- **Scene Color** reuses the `rp_ssrefr` colour copy. The material is moved to the refraction draw stage.
- Curvature also needs the real screen size passed in, instead of Goo's hard-coded 1920×1080. Matching Goo exactly at 1080p remains an option.

### 9.6 Set Depth

- Write `gl_FragDepth` in both the mesh and the depth/shadow contexts, so the depth prepass and shadows agree.
- Mark the material so it is not batched with early-Z assumptions.
- **Krafix's HLSL output for `gl_FragDepth` must be verified in Phase 2.**

### 9.7 Procedural node library

- One GLSL include per family: `fz_twirl`, `fz_hex`, `fz_ripples`, `fz_sdf_*`, `fz_oklab`.
- Ported from permissive originals or written clean-room (D3).
- Blender's hash functions must be matched bit-for-bit for Hex Grid, Water Ripples and White Noise. Otherwise cell IDs and random colours differ.

### 9.8 Outlines

- **Inverted hull:** a Fuzion material option that generates the `arm_next_pass` shell shader, supporting skinning.
- **Screen-space edges:** an optional post pass with per-material masks.
- Line Art export is an investigation item, not a commitment (§7.4).

### 9.9 Material and scene settings mapping

Fuzion reads the Goo/EEVEE Legacy settings and fills the equivalent Armory settings at export time, without overriding anything the user set explicitly on the Armory side:

- `blend_method` → `arm_blending` / `arm_discard`
- `shadow_method` → `arm_cast_shadow`
- `show_transparent_back` → cull mode
- `use_screen_refraction` → `rp_ssrefr`
- `scene.eevee.bloom_*` → Armory bloom
- `use_soft_shadows` → PCF
- `shadow_cube_size` / `shadow_cascade_size` → shadow map sizes

### 9.10 Test and parity infrastructure (prerequisite for every feature)

- **Reference renders:** headless Goo render with the Goo engine (`BLENDER_EEVEE`), fixed resolution and samples, Standard view transform, fixed camera and frame.
- **Runtime capture:** a Fuzion test trait that waits N frames, renders the final frame into a render target, reads it back (`kha.Image.getPixels`) and saves a PNG through Krom. Frame times are captured the same way.
- **Metrics:** per-pixel ΔE in OKLab plus SSIM, with a per-feature tolerance and a diff image. A feature is "done" only when its scene passes. Each test exists in static, moving-light and skinned variants.
- **Shader regression:** hash every generated shader for a corpus of Goo-free projects and compare with stock Armory (§9.1).

### 9.11 Branches

| Branch | Contents |
|---|---|
| `avtest/stable` | AV TEST on the SDK copy, plus only the C1/C2 fixes (D6). |
| `fuzion/dev` | NPR work. Merges into AV TEST only after the parity and regression suites pass. |

The current work branch `claude/gifted-franklin-lva7e6` only carries Phase 1 documents and tools.

---

## 10. Decisions requiring approval

| # | Decision | Recommendation | Benefits | Risks | Alternatives |
|---|---|---|---|---|---|
| D1 | Lit-node rendering model | Forward-only lit-node materials; in deferred projects they draw in a forward pass | Matches how Goo renders; smallest change to Armory; deferred projects keep working | Forward light loops cost more per pixel with many lights; mixed passes add ordering edge cases | (a) Extend the G-buffer with lighting terms: large, and loses per-material light groups. (b) Forward-only projects. (c) Embed EEVEE Legacy: rejected, because it is a Blender-internal C/C++ engine tied to Blender's GPU and draw-manager layers and cannot run in Kha/Krom. |
| D2 | Maintenance model | Fork ArmorySDK 26.02 into a separate version-controlled repository with minimal hook patches, plus a `fuzion` module | Clean diff against upstream; reproducible SDK; no edits to the installed SDK | Merging later Armory versions takes effort (upgrades need your authorisation anyway) | Pure add-on monkey-patching (fragile across Armory updates); copying Armory into this repo (large) |
| D3 | Runtime shader licence policy | Runtime GLSL is clean-room or ported from MIT/public-domain originals; GPL Goo code may inform the exporter only | Games built with Fuzion stay free of GPL obligations from shader code | Clean-room ports take longer; harder to match Goo bit-for-bit | Port Goo GLSL directly and accept GPL implications for shipped games (get legal review first) |
| D4 | Target platforms for 1.0 | Krom desktop (Windows first?), HTML5 best-effort | Integer and float render targets, `gl_FragDepth` and HLSL all available | Web build gets fallbacks for Shadow ID | Make WebGL2 a full target, which constrains Shadow ID and Curvature cost |
| D5 | Outline approach | Inverted hull plus optional screen-space edges; Line Art deferred | Real-time, works with skinning, low risk | Hull artefacts on hard edges (needs smoothed normals) | Runtime silhouette edge extraction; baked Line Art (static only) |
| D6 | Fix C1/C2 in the SDK copy used by AV TEST | Yes | Removes a UI break and silent animation loss | Tiny diff to maintain | Leave as-is and avoid shared actions |

**Please also confirm:**

- Your OS and GPU.
- The exact path and build of your Goo Engine binary.
- That your ArmorySDK-2026-2 install includes `Kha/` with its submodules.
- Where the AV TEST project lives.

---

## 11. Gameplay verification status

| System (from your list) | Export-stage evidence | Compile / runtime |
|---|---|---|
| Logic Node execution | Tree compiled to Haxe source and attached | **Not run** |
| Haxe Traits and lifecycle callbacks | Bundled trait attached | **Not run** |
| Keyboard, mouse, gamepad | Input logic nodes exported | **Not run** |
| Rigidbody physics and collisions | `PhysicsWorld` and `RigidBody` traits exported | **Not run** (haxebullet not compiled) |
| Character movement and camera | Not covered by harness | **Not run** |
| Skeletal animation | Bone actions baked; **C2 freezes shared-rig actions** | **Not run** |
| Spawning and removal | Spawn node exported | **Not run** |
| Enemy AI and navigation | Not covered (needs a recast build and navmesh) | **Not run** |
| UI and HUD | Not covered (Armory2D canvas) | **Not run** |
| Runtime audio | Speaker exported | **Not run** |
| Scene transitions | Second scene and Set Scene node exported | **Not run** |
| Game compilation | `khafile.js` and shaders generated; khamake, Haxe and krafix not run | **Not run** |

Phase 2 (0.1) starts by closing every "Not run" row on your machine, using AV TEST plus the harness scene.

---

## 12. Asset pipeline proposal

1. **Model, texture, rig and animate** in Goo Engine as today. For shared actions, Fuzion's C2 fix bakes them correctly; until then, keep one slot per rig.
2. **Assign materials** with Goo nodes. Fuzion reads Goo nodes and settings directly, so there is **no shader recreation**.
3. **Export** through Armory's normal Play/Build. The Fuzion exporter:
   - reports every node it cannot translate, naming the material and node (never silently dropping it)
   - records which features each material uses
4. **Run** in Krom. The same scene can be rendered as a Goo reference for parity checks.

**Planned automated conversions** (each logs a warning):

| Conversion | What is lost |
|---|---|
| OKLab ramps with many stops → baked 1D texture | Nothing at 257 texels |
| Float Curve → lookup texture | Nothing at 257 texels |
| Toon BSDF → diffuse | Nothing; same as Goo |
| Hashed blend → dither | Temporal noise pattern |

**Not convertible without manual work:**

- Line Art / Grease Pencil strokes.
- Compositor node setups.
- Volumetrics beyond Armory's own.

---

## 13. Licensing

| Component | Licence | Consequence for Fuzion |
|---|---|---|
| Goo Engine / Blender | GPL (Blender: GPL-2.0-or-later for most source; node files carry GPL-2.0-or-later headers) | Fuzion does not need to redistribute Goo. If a modified Goo build is ever shipped, GPL source obligations apply. |
| Goo SDF GLSL | Headers credit Inigo Quilez and Mercury hg_sdf (MIT-origin) | Port from the MIT originals, not from Goo's files. |
| Goo OKLab ramp | Based on Björn Ottosson's OKLab and aras-p's `oklab_gradient_test` | Use the original OKLab maths. Check that repository's licence before copying code. |
| Armory exporter (`armory/blender/arm`) | **GPL-2.0** (`armory/blender/arm/LICENSE.md`) | Fuzion exporter code becomes GPL-2.0 too; it is not shipped inside games. |
| Armory runtime, Iron, Kha | zlib | Runtime changes stay zlib-compatible. |
| haxebullet, Recast | zlib | — |
| V8 (Krom) | BSD-3 | — |
| cmft, uglifyjs | BSD-2 | — |

Two more points:

- **Runtime shaders ship inside games** (D3). GLSL copied or derived from Goo's GPL files would make each shipped game carry GPL-derived code. This report is not legal advice; get a legal review before any commercial release.
- **Branding.** Describe Fuzion as "supports Goo Engine materials". Avoid wording or logos that imply Dillon Goo Studios endorses it.

---

## 14. Risks and blockers

| Risk / blocker | Impact | Mitigation |
|---|---|---|
| **Compile/run not verified.** The Kha submodule's armory3d forks (khamake, Kinc, KincTools) were not publicly fetchable. | The baseline is export-stage only. | Run the harness and an Armory build on your machine (Appendix A). Archive your working SDK (with Kha) into a private repository so builds stay reproducible. |
| Your installed Goo/SDK could differ from upstream at the same revision | Findings may not transfer | The harness detects Goo nodes, icon issues and export behaviour on your binary. |
| bpy 4.4.0 used instead of 4.4.3 | Minor API differences (C7) | Re-run on Goo 4.4.3. |
| Lit-node codegen complexity | Largest work item | Build behind a feature flag with Goo-free byte-identity tests. |
| Light model differences (units, falloff, BRDF, PCF vs soft shadows) | Visual parity | Per-feature parity scenes; documented tolerances. |
| Shader size and compile time growth | Build time, mobile/web limits | Emit only the features in use; share includes. |
| WebGL2 limits (no `textureGather`, float render-target extension) | Web feature set | D4 fallbacks. |
| `gl_FragDepth` through krafix → HLSL | Set Depth on Windows | Verify early in Phase 2. |
| Goo features page not cross-checked | Possible undocumented gaps | Inventory came from code, which is authoritative. Re-check when the page is reachable. |
| Grease Pencil / Line Art | No runtime equivalent | Investigation only; documented limitation. |

---

## 15. Recommended implementation order

Each step ends with its tests passing:

- **Reference scene:** a Goo render.
- **Runtime test:** a Krom capture.
- **Parity threshold.**
- **Frame time recorded.**
- **Goo-free shader byte-identity.**

### Phase 2 — Fuzion 0.1 Foundation

1. Run the harness on your Goo 4.4.3 binary and SDK copy. Build and run in Krom; record compile errors. **Acceptance:** export, Haxe compile, shader compile and Krom launch all succeed for the harness scene and for AV TEST.
2. Create the SDK fork (D2) and the `avtest/stable` branch. Apply the C1 and C2 fixes. **Acceptance:** the shared action moves after baking; the play/stop UI draws on 4.4.
3. Gameplay checklist on AV TEST, covering every row of §11, including gamepad, physics, skinned animation, audio, UI, navigation and scene change. **Acceptance:** a signed-off checklist with frame times.
4. Parity tooling (§9.10) plus colour-management mapping for Standard. **Acceptance:** a plain Principled scene renders within tolerance in Goo and Krom. This calibrates the light model.
5. *Recommended early start:* **Twirl, Hex Grid and OKLab ramp.** These are pure functions, so they prove node registration, reference scenes and parity tooling without touching lighting.

### Phase 3 — Fuzion 0.2 NPR Lighting

6. Lit-node infrastructure in forward, plus Shader to RGB.
7. Shader Info outputs (Diffuse, Cast Shadows, Ambient, Half-Lambert) and Toon BSDF → diffuse.
8. Light groups (lighting and shadow masks, per-node groups) and Light Info.
9. Shadow ID buffer and Self Shadows.
10. Deferred projects: forward pass for lit-node materials (D1).
    - **Acceptance for 6–10:** moving sun, point and spot lights; a skinned Antivirus test rig; light-group and self-shadow scenes within tolerance.

### Phase 4 — Fuzion 0.3 Advanced NPR

11. Screenspace Info (depth, then colour).
12. Curvature.
13. Set Depth (mesh and shadow contexts).
14. Water Ripples (plus animated-input mapping), SDF family, OKLab colour band, Float Curve, White Noise, Gabor, Voronoi and Vector Rotate fixes.

### Phase 5 — Fuzion 0.4 Rendering Completion

15. Material and scene settings mapping (blend, shadow and refraction modes, bloom), holdout, refraction BSDF.
16. Inverted-hull outline option, then the screen-space edge pass.
17. AgX colour management; optional second shadowed sun; AO node approximation.
18. Line Art / Grease Pencil investigation report.
19. Performance pass and the full feature audit against §7.

### Phase 6 — Fuzion 1.0 Validation

20. An animated Antivirus Frame scene with every supported feature, checked as follows:
    - side-by-side Goo reference vs runtime
    - gameplay checklist re-run
    - frame-time report
    - limitations document

---

## Appendix A — Reproducing the baseline on your machine

The harness never modifies the SDK or your Blender/Goo profile:

- It copies `armory.py` into an isolated profile under the output folder.
- It redirects `BLENDER_USER_*` there.
- It disables Armory's start-up chmod.

Use a **copy** of the SDK anyway.

Linux or macOS:

```bash
tools/baseline/run_baseline.sh --blender "/path/to/goo-engine/blender" --sdk "/path/to/ArmorySDK-2026-2-copy" --out ./baseline-goo443
```

Run it **without** `--skip-world-probes` locally. That flag only exists because this environment had no image tools.

The results are in `baseline-goo443/summary.md`. Look for:

- `Goo Engine nodes present: True`
- the node-coverage table, which now includes the 13 Goo nodes
- the baked-action lines

See `tools/baseline/README.md` for Windows commands and how to read the results.

To reproduce the bpy runs from this report:

```bash
python3 -m venv venv-bpy44 && venv-bpy44/bin/pip install bpy==4.4.0 "numpy<2"
```

```bash
tools/baseline/run_baseline.sh --python venv-bpy44/bin/python --sdk /path/to/armory_legacy-26.02 --out ./baseline-bpy440 --skip-world-probes
```

## Appendix B — Key source references

**Goo Engine**

- Engine: `source/blender/draw/engines/gooengine/`
- Shader Info and Screenspace Info: `shaders/closure_eval_surface_lib.glsl`
- Shadow ID: `shaders/lights_lib.glsl`, `sample_ID_texture`
- Shader defines: `eevee_shaders.cc` ≈1337–1347
- Light groups UI: `scripts/startup/goo_engine_light_groups.py`
- Node files: `source/blender/nodes/shader/nodes/node_shader_{shader_info,light_info,screenspace_info,set_depth,curvature,tex_hexagon,twirl,water_ripples,sdf_primitive,sdf_op,sdf_vector_op,sdf_noise,oklab_color_ramp}.cc`
- GLSL: `source/blender/gpu/shaders/material/gpu_shader_material_*.glsl`

**Armory**

- Version gate: `armory.py:314`
- chmod at start-up: `armory.py:501-542`
- Icon (C1): `arm/props_ui.py:771-776`, `:1449-1453`
- Action bake (C2): `arm/exporter.py` ≈1100–1205
- Node dispatch: `arm/material/cycles.py:214`, `arm/material/node_meta.py:65`
- Shader node parsers: `arm/material/cycles_nodes/nodes_shader.py:250-274`
- Mesh shaders: `arm/material/make_mesh.py` (deferred :196, forward :583, sun lighting :717-757)
- Clustered lights: `arm/material/make_cluster.py:13`
- Light data: `Sources/iron/object/LightObject.hx:54, 521`
- Tonemap: `arm/props_renderpath.py:613`
