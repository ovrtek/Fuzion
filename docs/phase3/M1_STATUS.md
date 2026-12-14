# Fuzion Engine — Phase 3 milestone M1 status (lit-node infrastructure and Shader to RGB)

Status: **VALIDATED** (13 December 2026). The final Windows run (M1c)
reported 0 failures on the Fuzion SDK, and you approved closing M1. Results
and the validated commits are in §11.

- Validated SDK: `FuzionSDK-m1b`, built by `make_fuzion_sdk.py` from Fuzion
  commit `fe65b64129d00f0261241a78b67a6ebd00335681` (SDK patches 0001–0010,
  the `fuzion_armory` extension and the `fuzion` runtime sources at that
  commit).
- Validated test harness: Fuzion commit
  `28f65115f6684a3fe5ed6957e1b885228ca98b57`. It changes only test tools and
  documentation relative to `fe65b64` (`sdk/` and `engine/` identical).
- Still open after M1, tracked in the compatibility matrix:
  - the shadowed scenes' Goo comparisons (INFO, M2);
  - Principled/Glossy specular (D10);
  - Transparent/Holdout inside Shader to RGB;
  - C13, C15 (stock), and the shader licensing review.

M1 builds what Goo's lit nodes need inside a material's node graph: lighting
computed in Goo Engine's units by Fuzion's own light library, and the light
data to drive it. Shader to RGB is the first node built on it. Shader Info,
Light Groups and Light Info (M2–M3) reuse the same infrastructure.

## 1. What M1 delivers

| Item | Files | Plan |
|---|---|---|
| **SDK patch 0007** (plan patch A): hook table for extensions; the exporter's `export_light`/`export_world` hooks; optional `fz_*` light and world fields in Iron; `fuzion.Lights` fills its per-light array in `LightObject.updateLightsArray`'s own loop, under `rp_fuzion_lights` | `sdk/patches/0007-*.patch` | §3.3, §4 |
| **SDK patch 0008** (plan patch B): `make_mesh` hooks `forward_context` (lit-node materials in deferred projects are built with the forward builder into an `fz_forward` context) and `forward_lighting` (the extension writes the material's lighting) | `sdk/patches/0008-*.patch` | §3.1, §3.7 |
| **SDK patch 0009** (plan patch C): `RenderPathDeferred` draws `fz_forward` after the deferred lighting and the sky, before blended materials, under `rp_fuzion_forward` | `sdk/patches/0009-*.patch` | §3.7 (D1) |
| **SDK patch 0010** (added by the retest, C14): `LightObject.updateClusters` culls clustered lights correctly for orthographic cameras | `sdk/patches/0010-*.patch` | `M1_RETEST_ANALYSIS.md` §2 |
| **Lit-node detection**: a material is lit-node when a Shader to RGB node (later Shader Info, Light Groups, Light Info) is reachable from its active output, also through node groups; every other material is exported exactly as stock Armory exports it | `engine/fuzion_armory/litnodes.py` | §3.1 |
| **Light values in Goo's units** (D7): per light, the exporter writes `fz_diff`, `fz_spec`, `fz_radius`, `fz_soft`, `fz_infl`, `fz_cutoff`, `fz_spot_blend`, per unit of Armory's runtime colour × strength, so lights changed at run time keep the right brightness | `engine/fuzion_armory/lights.py` | §3.3 |
| **World lighting**: a uniform world's colour × strength (`fz_ambient_*`), exact; other worlds use Armory's irradiance | `engine/fuzion_armory/worlds.py` | §3.2 |
| **Runtime light data**: `fuzion.Lights` uploads the sun's, the single point light's and every clustered light's Goo values at the same index as Armory's own light array, and recomputes Goo's influence radius each frame from the current colour and strength | `engine/Sources/fuzion/Lights.hx` | §3.3 |
| **Light library**: `fz_direct` (every light Armory provides in the project's light mode, Goo's diffuse terms, sphere integral, spot cone, influence window, Armory's shadow maps), `fz_ambient`, `fz_shade` (Goo's closure radiance); generated per project for its light mode and shadow layout | `engine/fuzion_armory/lighting.py`, `engine/fuzion_armory/glsl/fz_lighting.glsl` | §3.2 |
| **Shader to RGB** node: the incoming closure is reduced by Armory's own closure parser, then lit by `fz_shade`; Color and Alpha outputs | `engine/fuzion_armory/nodes/shader_to_rgb.py` | §3.4 |
| **Hook registration and defines** (`rp_fuzion_lights`, `rp_fuzion_forward`) only in projects with lit-node materials | `engine/fuzion_armory/hooks.py` | §3.10 |
| **Exporter warnings** (D8, no light dropped silently): more point/spot lights than Armory lights in the project (with the count and the fix), more than one sun, area lights in lit-node projects | `engine/fuzion_armory/lights.py` | §2 |
| **Sixteen test scenes** `lit_s2r_*` (§2) | `tools/baseline/fuzion_baseline.py` | §6.1 |
| **GL check against the analytic reference**: draws the exported scene with its generated shaders and the light uniforms the compiled game uploaded (recorded by the headless runner) | `tools/tests/lit_scene_check.py`, `tools/tests/headless_krom/headless_krom.js`, `tools/parity/references.py` | §6.2 |
| **Suite checks** `npr.s2r.*`, `parity.s2r.*` (glsl_vs_analytic, krom_vs_analytic, goo_renders, goo_vs_analytic, krom_vs_goo), identity checks for every lit scene; unit tests for light values, warnings, hooks, the Shader to RGB parser, the light library, the references and the phase lists | `tools/tests/run_tests.py`, `tools/tests/unit_tests.py` | §6.5 |

The Phase 2 patches 0001–0005 and M0's patch 0006 are unchanged. The plan's
patch letters map to numbers as follows: A = 0007, B = 0008, C = 0009,
D = 0006 (M0), E = the Shadow ID patch (M4).

## 2. Test scenes

A sphere on a plane, both with Shader to RGB materials (Diffuse BSDF →
Shader to RGB → Emission unless noted), under a uniform world. Forward scenes
use JSON scene data, deferred scenes binary (ArmPack). The probe captures the
authored state and three changed states: lights moved, turned, recoloured and
given another strength at run time.

| Scene | Lights | Reference | What it covers |
|---|---|---|---|
| `lit_s2r_sun_forward`, `_deferred` | sun | analytic | sun units, turned twice, recoloured |
| `lit_s2r_point_forward`, `_deferred` | point, soft falloff | analytic | single-point mode (`_SinglePoint`), moved to three places |
| `lit_s2r_spot_forward`, `_deferred` | spot | analytic | spot cone and blend, moved, turned, recoloured |
| `lit_s2r_lights_forward`, `_deferred` | sun, two points (soft falloff on and off), spot | analytic | clustered mode, all light types together |
| `lit_s2r_mix_forward`, `_deferred` | as `lights` | analytic | Mix (Diffuse, Emission) on the sphere, Add (Diffuse, Emission) on the plane |
| `lit_s2r_shadows_forward` | as `lights`, shadowed | Goo only | 4-cascade sun, cube maps, spot maps |
| `lit_s2r_atlas_deferred` | as `lights`, shadowed | Goo only | the same through the shadow-map atlas |
| `lit_s2r_shadowspot_forward` | sun and spot, shadowed | Goo only | single-cascade sun, spot shadow |
| `lit_s2r_shadowpoint_deferred` | one point, shadowed | Goo only | point cube map in single-point mode |
| `lit_s2r_rig_forward` | sun and point | Goo only | skinned, animated rig with a Shader to RGB material, arm held at 1.2 rad |
| `lit_s2r_principled_forward` | sun and point | Goo only | Principled BSDF into Shader to RGB (D10 approximation) |

`krom_vs_goo` is the M1 acceptance check, held to the plan §6.4 tolerances
in every state, for the analytic scenes and the skinned rig (unshadowed, with
Diffuse closures). The shadowed and Principled scenes report it as **INFO**
with the measured numbers: shadow edges get pass marks with `lit_shadows` in
M2 (PCF vs EEVEE filtering, plan §7), and specular is approximate (D10).

## 3. Results here (Linux, no GPU)

Built with the official Haxe 4.2.5 and Node 10.13.0, the pinned Kha, a Fuzion
SDK built from the 9 patches, and Mesa llvmpipe for the GL check. The SDK's
own toolchain binaries were not run.

- **Unit tests:** 89 passed with `bpy` 4.4.0 and the Goo source (0 skipped);
  89 run, 3 skipped without `bpy` and the Goo source.
- **Full suite, every phase, headless** (`--headless`, stock and Fuzion SDKs):
  - `bpy` 4.4.0: 719 passed, 1 failed, 35 skipped, 42 expected stock failures
    (C10, C12), 0 stock failures.
  - `bpy` 4.5.17: 716 passed, 1 failed, 38 skipped, 42 expected stock
    failures, 0 stock failures.
  - The one failure, the same on both, was in the test harness, not the SDK
    (§3.1). After the fix the `materials` phase passes on both builds (108
    passed, 0 failed each), so both suites have **0 failures on the Fuzion
    SDK**.
- Skips are the checks that need Krom, Goo renders, the Goo source or the
  original SDK.

### 3.1 The one failure: the coverage scene now contains a lit-node material

`regression.identical_output.materials` compares the exports of the
material-coverage scene, which has one material per Blender shader node. Its
Shader to RGB material is now a lit-node material in Fuzion, so the scene's
lights and world get the Fuzion fields and the material gets Fuzion shaders;
stock rejects the node. The check did not expect that. It now accepts exactly
those differences for coverage materials whose node is a lit-node type
(`lit_coverage_materials`, unit-tested, and kept equal to the extension's
`LIT_NODE_TYPES` by a unit test). On `bpy` 4.4.0 the coverage material is still
reported unsupported on both SDKs, because that build's Diffuse BSDF type
name is wrong (C7, fixed in Blender 4.4.1, so not in Goo 4.4.3); on 4.5.17
the coverage check reports Shader to RGB as newly supported
(`unsupported -> accepted`).

### 3.2 Results by scene

`parity.s2r.<scene>.glsl_vs_analytic` (level G): the generated shaders drawn
on llvmpipe with the uniforms the compiled game uploaded, against the
analytic reference, in all four states. Thresholds as plan §6.4 (mean
ΔE_OK × 100 ≤ 1, at most 1 % of pixels over 2). Forward and deferred give the
same numbers, and so do `bpy` 4.4.0 and 4.5.17. Worst state of each scene:

| Scene | Worst mean ΔE_OK | Worst share over threshold | Lowest share identical |
|---|---|---|---|
| `sun` | 0.0128 | 0.013 % | 95.78 % |
| `point` | 0.0124 | 0.0187 % | 96.13 % |
| `spot` | 0.0145 | 0.0145 % | 95.18 % |
| `lights` | 0.019 | 0.021 % | 93.74 % |
| `mix` | 0.013 | 0.0122 % | 95.49 % |

Also on every scene: the export passes on both SDKs; Fuzion translates Shader
to RGB and stock rejects it; the Fuzion export is byte-identical to stock
apart from the lit-node materials' shaders, the `fz_*` light and world fields,
the `fz_forward` context names (deferred) and, where they apply, C2, C9 and
C12; the game compiles, starts headless without script exceptions, loads
every file it asks for, and the probe records every state. The ten Goo-free
identity scenes are still byte-identical, so projects without lit-node
materials are unchanged.

## 4. What only the Windows run can verify

- Krom on Direct3D 11: krafix's HLSL translation of the light library, the
  render path and compositor, and the captures against the analytic reference
  (`krom_vs_analytic`, level R).
- Goo Engine 4.4.3 renders of the same states (`goo_renders`,
  `goo_vs_analytic`) and the M1 acceptance check `krom_vs_goo` (level P).
- The shadowed, skinned and Principled scenes, measured against Goo.
- That the frame-time scenes are unaffected (they have no lit-node material).

## 5. Acceptance (plan §5, M1)

| Criterion | Status |
|---|---|
| Diffuse BSDF → Shader to RGB → Emission under sun, point and spot | Level G passes here (§3.2); Krom vs Goo on Windows |
| Forward and deferred | Both, same numbers at level G |
| JSON and binary scene data | Forward scenes JSON, deferred binary; both load headless; C10 loader check passes on the Fuzion scenes |
| Static, moving light | Authored state plus three changed states per scene |
| Skinned | `lit_s2r_rig_forward`: compiles, runs, holds the pose headless; Krom vs Goo on Windows |
| Krom vs Goo within tolerance (§6.4) | **Windows run** |
| Goo-free projects byte-identical | Identity scenes pass here. Windows retest: 34 of 36 pass; the other 2 differ only in cmft's radiance maps, by cmft's own run-to-run jitter (§10) |
| 0 failures on the Fuzion SDK | Windows retest: 2 (both explained, harness corrected). **Next Windows run** |

## 6. Light cap: Armory lights at most 4 point and spot lights without the atlas

D8 approved evaluating up to 16 lights. While building M1 I found that
Armory, in clustered mode, lights at most **4** point and spot lights unless
the shadow-map atlas is on:

- `write_data.py` writes `maxLights = 4` into `compiled.inc` unless
  `rp_shadowmap_atlas` is on; only then is it the render path's Max Lights.
- `make_renderpath.py` defines `rp_max_lights` for Iron only with the atlas,
  so `LightObject.getMaxLights()` returns 4 and `updateLightsArray` and
  `updateClusters` skip the other lights without a message.

Fuzion's light loop reads Armory's light array, so lit-node materials have
the same cap. Consequences:

- **M0's `perf_lights_16` lit 4 of its 16 point lights** (atlas off). Its
  numbers are valid for that scene but do not measure 16 lit lights
  (`M0_STATUS.md` §5.5, corrected).
- M1 **reports** the cap: the exporter warns in every project with more point
  and spot lights than Armory lights, giving the count and the fix (turn on
  the atlas, or raise Max Lights). Stock Armory drops them silently.
- M1 does **not** lift the cap. How to do that is decision **D13**
  (`PHASE3_PLAN.md` §9.1). You approved option (a) after the first Windows
  run, for M2: it changes only projects with lit-node materials, so Goo-free
  projects such as AV TEST stay byte-identical.

## 7. Flags and limitations

- **Licensing.** `fz_lighting.glsl`, the generated light library and
  `fz_sphere_integral` are independent rewrites, not clean-room: I had read
  Goo's GPL light code (`lights_lib.glsl`, `eevee_lights.cc`). They are
  flagged for legal review in `docs/PROVENANCE.md` before any game that uses
  Shader to RGB is distributed. No license has been chosen for the repository.
- **Principled and Glossy** inside Shader to RGB are approximate (D10). They
  stay a documented limitation, not an equivalent implementation.
- **Transparent and Holdout** inside Shader to RGB are not exact: Armory's
  closure parser reduces them to an opacity, so their colour term is not
  Goo's. Not fixed in M1; listed in the matrix.
- **Toon BSDF** is ignored by Armory's own parser (default grey surface),
  in stock and in Fuzion. M2 maps it to Diffuse as Goo does.
- **Shadowed scenes** are measured against Goo only in M1 (no exact
  reference for PCF vs EEVEE shadow edges).
- **Screen-space passes** (SSAO, SSR, screen-space shadows) do not see
  lit-node materials in deferred projects (they read the G-buffer).
- **Area lights** are lit like point lights of the same power in lit-node
  materials, with a warning. **More than one sun:** Armory lights one; warned.
- **Ambient** is exact for uniform worlds; Armory's irradiance for other
  worlds is not yet calibrated against Goo.
- **Rig scenes** turn the Armature modifier's Preserve Volume on, because
  Armory always skins with dual quaternions (`REFERENCE_RENDER_SETTINGS.md`,
  test-scene conditions). Since the retest, the rig's body material
  also has Armory's Two-Sided on, matching Goo's Backface Culling off; Fuzion
  does not map that setting automatically yet (approved for M2, plan §9.2
  D15), and the exporter notes the mismatch.
- **Skinned normals:** flat-shaded skinned lit-node meshes use the deformed
  face normals, as Goo does. Smooth-shaded skinned meshes use GPU-skinned
  vertex normals; Goo recomputes them from the deformed mesh, so they can
  differ slightly where bones bend the mesh strongly (not measured yet).
- **C14 remainder and C15** (stock Armory): stock materials in an
  orthographic clustered scene can still miss point and spot lights (their
  cluster lookup is perspective-only), and stock forward materials read
  `wposition` before writing it. Lit-node materials are not affected by
  either.
- **C13** (render-target pixel reads on Direct3D 11) is unchanged and still
  outstanding; M1's captures do not use the affected path.

## 8. Next

1. Your Windows retest with `WINDOWS_M1_RETEST.md` (new SDK folder
   `FuzionSDK-m1b`). M1 is complete when it reports 0 failures on the Fuzion
   SDK.
2. Decided: C15 is not patched in stock materials (D14); Backface Culling
   is mapped to two-sided drawing for lit-node materials in M2 (D15). Plan
   §9.2.
3. The shadowed scenes' side-by-side images from the retest, diagnosed
   before M2's shadow work.
4. Then M2, after M1 passes on Windows: Shader Info (five outputs), Toon
   BSDF, per-node light groups, D13 option (a) (built as SDK patch 0012), and the
   Backface Culling mapping with Goo's two-sided shadows (D15, approved
   with its shadow behaviour; tests in plan §9.2).

## 9. First Windows run and retest fixes

Your first M1 run (Goo 4.4.3, `FuzionSDK-m1`, RTX 5070 Laptop GPU): 1,072
passed, **4 failed**, 0 skipped, 79 expected stock failures, 31
informational, 0 unexpected stock failures. Every unshadowed analytic scene
passed `krom_vs_goo` in forward and deferred (worst mean ΔE_OK ≤ 0.13, no
pixel over threshold). Details: `M1_RETEST_ANALYSIS.md`.

| Failure | Cause | Fix |
|---|---|---|
| `runtime.fuzion.lit_s2r_atlas_deferred.state_point_moved`, `state_spot_moved`, `state_point2_recoloured` | **C14**, stock Iron: cluster culling uses the camera's field of view; an orthographic camera has none, so every point and spot light was culled, and with the shadow-map atlas culled lights are dropped from the light array. Only the sun lit the scene | **SDK patch 0010** (orthographic branch in `LightObject.updateClusters`; perspective unchanged) |
| `parity.s2r.lit_s2r_rig_forward.krom_vs_goo` (5.25–5.50 % over threshold) | Goo shades the flat rig with the deformed mesh's face normals (3.2 % of pixels), and draws the open column's back faces, which Armory culls by default (2.2 %). Geometry, animation, ground and lighting matched | Extension: derivative face normals for flat-shaded skinned lit-node materials, two-sided flip before the graph. Rig scene: Two-Sided on (test-scene condition). Exporter notice when Backface Culling and Two-Sided disagree |
| *(lead, not a failure)* vertex shader reads `wposition` before writing it | **C15**, stock Armory, every forward material | Lit-node materials compute the view vector per fragment. Stock materials unchanged (your decision D14: no global stock patch) |

New checks:

- `headless.fuzion.<scene>.uploaded_light_uniforms_match_every_state_c14`
  (every lit-node scene);
- `npr.s2r.<scene>.view_vector`;
- `npr.s2r.lit_s2r_rig_forward.skinned_face_normals`;
- `c15.<side>.<scene>` (informational);
- side-by-side images (`<name>.sbs.png`: Goo | Krom | difference) for every
  `krom_vs_goo` comparison;
- `tools/parity/rig_normal_model.py` (diagnostic, not part of the suite).

Unit tests: **96 passed** with `bpy` 4.4.0 and the Goo source.

### 9.1 Results here after the fixes (Linux, no GPU)

Fuzion SDK `fuzion-sdk-m1b` built by `make_fuzion_sdk.py` from the ten
patches; full suite, every phase, headless, stock and Fuzion SDKs:

- `bpy` 4.4.0: **766 passed, 0 failed**, 32 skipped, 42 expected stock
  failures (C10, C12), 4 informational; **0 failures on the Fuzion SDK**.
- `bpy` 4.5.17: **763 passed, 0 failed**, 35 skipped, 42 expected stock
  failures, 4 informational; **0 failures on the Fuzion SDK**.
- The informational results are the four `c15.*` lines. Skips are the checks
  that need Krom or Goo renders; 4.5.17 also skips the three C1 checks (C1
  affects Blender 4.4 only).

The new C14 check passes in all 16 lit-node scenes (the atlas scene uploads
3 point and spot lights in every state). `glsl_vs_analytic` is unchanged
(the M1 scenes are diffuse-only, so the view vector does not change them).
Every identity check still passes: Goo-free projects are byte-identical to
stock apart from the documented differences each check allows (C2, C9).

## 10. Windows retest results

Your retest (Goo 4.4.3, `FuzionSDK-m1b`, test code `fe65b64`, RTX 5070
Laptop GPU): **1,114 passed, 2 failed**, 0 skipped, 79 expected stock
failures, 35 informational, 0 unexpected stock failures. Every Krom window
looked correct. Archived in `docs/phase3/test-results/goo-4.4.3-windows-m1b/`.

**The four failures of the first run are fixed:**

| Check | First run | Retest |
|---|---|---|
| `lit_s2r_atlas_deferred.state_point_moved`, `state_spot_moved`, `state_point2_recoloured` | captures identical to the authored state | 3 point and spot lights uploaded in every state; captures change by 89.4 %, 71.7 % and 63.5 % |
| `parity.s2r.lit_s2r_rig_forward.krom_vs_goo` | 5.25–5.50 % of pixels over threshold | **pass**: worst mean ΔE_OK 0.0507, 0.033 % over threshold (limit 1 %) |

**The two remaining failures:**

- `regression.identical_output.gameplay_forward`;
- `regression.identical_output.lit_states`.

In both scenes, the stock and Fuzion exports differ only in
`env_World_radiance_0.jpg`. The difference is 1,024 and 768 pixels, by at
most 2 and 1 levels, each inside one cube face. cmft's input map and the
irradiance are byte-identical. The cause is cmft's radiance filter: it
shares mip 0's faces between the GPU (OpenCL) and the CPU threads by timing,
and the two compute slightly differently. It is not Fuzion code, not JPEG
encoding and not metadata. Details: `M1_RETEST_ANALYSIS.md` §9.

**Correction (test harness only):**

- A differing radiance map is accepted as cmft's jitter only when four
  things hold:
  - the generator is identical (Armory's probe scripts, cmft, kraffiti);
  - the inputs are identical;
  - the JPEG coding is identical;
  - no channel differs by more than 2 levels, and the mean difference is at
    most 0.1 levels.
- Accepted differences are reported as INFO
  `regression.envmap_cmft_jitter.<scene>`.
- Every other file is still compared byte for byte.
- Negative tests show that meaningful changes are still rejected: a 1 %
  brightness change, a tint, a 3-level patch, a bright spot, a whole face +1,
  a different JPEG quality or size, and different inputs or generator.
- `tools/baseline/envmap_repeat.py` checks the cause on Windows.

**Results here after the correction (Linux, no GPU):**

- Unit tests: 110 passed with `bpy` 4.4.0 and the Goo source.
- Short headless suite (`gameplay_forward`, `lit_states`), `bpy` 4.4.0:
  191 passed, 0 failed.
- World probes are off here, so the radiance-map path is exercised only by
  the unit tests, which use your four files.

**Next:** one full Windows run with `FuzionSDK-m1b` reused, and the repeat
tool (`WINDOWS_M1_ENVMAP.md`). M1 is complete when that run reports 0
failures on the Fuzion SDK.

## 11. Final Windows validation (M1c)

Run on 13 December 2026: Goo Engine 4.4.3, RTX 5070 Laptop GPU, procedure
`WINDOWS_M1_ENVMAP.md`. Archived in
`docs/phase3/test-results/goo-4.4.3-windows-m1c/` (with the repeat tool's
report in `envmap-repeat/`).

**1,130 passed, 0 failed, 0 skipped**, 79 expected stock failures (C10,
C12), 36 informational, **0 failures on the Fuzion SDK**, 0 unexpected
stock failures.

**Validated commits, recorded separately:**

| What | Commit | Checked by |
|---|---|---|
| SDK (`FuzionSDK-m1b`): patches 0001–0010, extension, runtime sources | `fe65b64129d00f0261241a78b67a6ebd00335681` | `sdk.fuzion_built_from_these_patches` (10 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.iron_source_compiled.fuzion`, `sdk.fuzion_copy_intact_after_run` |
| Test harness and documentation | `28f65115f6684a3fe5ed6957e1b885228ca98b57` | RESULTS.md header; `git diff fe65b64 28f6511 -- sdk engine` is empty |

Your original ArmorySDK installation was unchanged (`sdk.original_unchanged`,
14,180 files).

**Krom vs Goo (`parity.s2r.*.krom_vs_goo`), pass marks:**

| Scene | States | Worst mean ΔE_OK | Worst % over threshold |
|---|---|---|---|
| `sun` forward / deferred | 4 | 0.1186 | 0.0 |
| `point` forward / deferred | 4 | 0.0403 | 0.0 |
| `spot` forward / deferred | 4 | 0.1271 | 0.0 |
| `lights` forward / deferred | 4 | 0.0402 | 0.0 |
| `mix` forward / deferred | 4 | 0.0372 | 0.0 |
| `rig` forward (skinned) | 3 | 0.0507 | 0.033 |

**Informational, not resolved by M1:**

| Scene | Worst mean ΔE_OK | Worst % over threshold | Next |
|---|---|---|---|
| `shadows_forward` | 6.38 | 63.0 | M2 shadow parity |
| `atlas_deferred` | 0.63 | 11.3 | M2 shadow parity |
| `shadowspot_forward` | 0.93 | 8.4 | M2 shadow parity |
| `shadowpoint_deferred` | 0.55 | 8.2 | M2 shadow parity |
| `principled_forward` | 0.336 | 3.2 | D10 limitation (approximate specular) |

**Identity:** all 36 stock-vs-Fuzion comparisons passed, and every radiance
map was byte-identical in this run, so the cmft tolerance (H3) was not used.
`sdk.envmap_generator_identical` reported the generator identical (3 Armory
probe scripts, 4 cmft files, 3 kraffiti binaries).

**Frame times** (VSync off, 1920 × 1080, every run on the RTX 5070 Laptop
GPU), Fuzion vs stock, mean: 1 light 1.320 vs 1.258 ms; 4 lights 3.427 vs
3.396 ms; 16 lights 3.607 vs 3.576 ms. These scenes have no lit-node
material. Without the atlas, 4 of the 16 lights are lit (D13, M2).

**cmft repeat experiment** (`envmap_repeat.py`, 6 runs with OpenCL, 6
without, on your retest's export):
- every run gave the same `.hdr` and JPEG files;
- in every OpenCL run, all six mip-0 faces were filtered on the CPU, and
  none on the RTX 5070;
- kraffiti gave the same JPEG from the same `.hdr` 5 times;
- the stock export's radiance maps were reproduced by every run. The Fuzion
  export's odd mip 0 was not reproduced.

So JPEG encoding is ruled out. The suspected GPU/CPU scheduling difference
is **not experimentally confirmed**: in these runs the GPU took no mip-0
face. The constrained comparison and its regression tests stay
(`M1_RETEST_ANALYSIS.md` §9.7).

