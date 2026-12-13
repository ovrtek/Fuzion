# Fuzion Engine — compatibility matrix (revised after the Phase 2 Windows validation)

This revision replaces the planning matrix in the Phase 1 report (§7). It covers:

- every Goo Engine 4.4.3 NPR feature found in the source inventory (Phase 1 §5)
- the Armory compatibility issues C1–C15, and the harness defects H1–H3
- the gameplay systems that must keep working

**No feature has been dropped.** Anything not yet built stays listed as *Not
implemented*, with its planned phase.

**Phase 3 M0 update (13 December 2026).** Decisions D7–D12 are approved and
milestone M0 (the lighting test foundation) is implemented. Rows changed by M0
are C9, the new C.2 rows for the sphere integral, light count, influence
radius, soft and contact shadows, and the colour-management, anti-aliasing and
dither rows in C.4. M0 counts as complete only after a Windows run with 0
failures on the Fuzion SDK (`docs/phase3/M0_STATUS.md`).

**M0 validated (13 December 2026).** The Windows retest on the same SDK
reported 526 passed, 0 failed, 0 skipped, 0 failures on the Fuzion SDK, and
you approved M0 as validated. The colour transfer (C9 Standard) and the
sphere integral passed on your GPU; the six frame-time runs rendered on the
RTX 5070 Laptop GPU. Results: `docs/phase3/test-results/goo-4.4.3-windows-m0-final/`;
details: `docs/phase3/M0_STATUS.md` §5. M1 has started.

**Phase 3 M1 update (13 December 2026): implemented, waiting for its Windows
run.** M1 adds the lit-node lighting infrastructure and the Shader to RGB node
(SDK patches 0007–0009, `fuzion.Lights`, `fz_lighting.glsl`). Rows changed by
M1: C.2 (lit-node infrastructure, Shader to RGB, light units, influence radius,
number of lights, ambient, area lights, multiple suns), A (skinning, Preserve
Volume), D (Shader to RGB) and E (forward pass in deferred projects, skinned
lit-node scene, the 16-light frame-time correction). Every changed row stays
*Partially implemented* until the Windows run measures Krom and Goo
(`docs/phase3/M1_STATUS.md`). M1 found that Armory lights at most 4 point and
spot lights without the shadow-map atlas; decision **D13** option (a) is
approved for M2 (`docs/phase3/PHASE3_PLAN.md` §9.1).

**M1 first Windows run (13 December 2026): 4 failures, fixed, waiting for
the retest.** 1,072 passed, 4 failed, 79 expected stock failures. Every
unshadowed Shader to RGB scene matched Goo in Krom, forward and deferred. The
failures: the shadow-map atlas scene lit no point or spot light (new stock
Iron defect **C14**, fixed by SDK patch 0010), and the skinned rig differed
from Goo by 5.4 % of pixels (face normals of the deformed mesh, and back
faces; fixed in the extension and the scene). A third finding, **C15**, is a
stock forward-shader defect avoided in lit-node materials; by your decision
D14 it is not patched in stock materials. The Backface Culling → Two-Sided
mapping for lit-node materials (D15) is approved for M2. Rows changed: B
(C14, C15), C.2 (Shader to RGB, shadows, view vector), E (skinned meshes,
two-sided materials). Details: `docs/phase3/M1_RETEST_ANALYSIS.md`; the
retest builds `FuzionSDK-m1b` (`docs/phase3/WINDOWS_M1_RETEST.md`).

**M1 Windows retest (13 December 2026): the 4 failures are fixed; 2
explained identity failures; waiting for one more run.** 1,114 passed,
2 failed, 79 expected stock failures, 35 informational.
- The atlas scene now lights all its point and spot lights in every state.
- The skinned rig matches Goo: 0.033 % of pixels over threshold.
- The 2 failures are cmft's radiance maps, which differ between exports by
  at most 2 levels inside one cube face. cmft shares the faces between the
  GPU and the CPU threads by timing. This is a harness defect (**H3**),
  corrected in the test harness only, so `FuzionSDK-m1b` is reused.

**M1 final Windows run (M1c, 13 December 2026): 0 Fuzion failures; M1
VALIDATED and closed on your approval.** 1,130 passed, 0 failed, 0 skipped,
79 expected stock failures, 36 informational, 0 unexpected stock failures
(SDK `FuzionSDK-m1b` built from Fuzion commit `fe65b64`; test harness at
`28f6511`; `docs/phase3/M1_STATUS.md` §11).
- Every unshadowed Shader to RGB scene and the skinned rig match Goo in
  Krom (worst mean ΔE_OK 0.127, at most 0.033 % of pixels over threshold).
- All 36 identity comparisons were byte-identical, radiance maps included.
- Rows validated by this run are marked *Implemented* below. Rows that still
  have open parts stay *Partially implemented*, with what is missing.
- **Still open, not resolved by M1:** the shadowed scenes' Goo comparisons
  (INFO, M2) and the Principled scene (D10).
- H3's suspected cause (cmft's GPU/CPU split) is **not experimentally
  confirmed**: 12 repeat runs on your machine gave identical output.

**M2 authorised (13 December 2026):** D13 option (a), D15 (camera culling
and two-sided shadows) and shadow parity, with Shader Info and Toon BSDF as
planned (`docs/phase3/PHASE3_PLAN.md` §5, §9).

**First M0 Windows run (13 December 2026), superseded by the retest above.** 510 passed, 3 failed.
The colour transfer, the light states, the identity corpus and every Phase 2
check passed in real Krom. The 3 failures had one cause: the reference-render
check asked for `eevee.use_motion_blur`, which Blender 4.2 removed. Motion
blur was already off through `render.use_motion_blur`, the switch Goo reads.
The GPU attribution of the frame-time runs was also wrong (busiest-engine rule
on a hybrid laptop). Both are fixed in the test harness, and the retest
reuses `FuzionSDK-m0` (`docs/phase3/WINDOWS_M0_RETEST.md`).

## Legend

**Status**

| Status | Meaning |
|---|---|
| **Implemented** | Code complete *and* verified in the running Krom game, with visual parity measured against a Goo Engine render where that applies. |
| **Partially implemented** | Some Fuzion code exists. The row says what is missing, including missing verification. |
| **Not implemented** | No Fuzion code yet. The row gives the planned phase. |
| **Technically blocked** | Cannot be reproduced exactly in a real-time Armory runtime with any known approach. The row gives the closest achievable approximation. Needs your acceptance as a documented limitation. |

**Verification levels.** Each level is recorded separately; ✅ means done, ⏳ pending, — not applicable.

| Level | What it checks |
|---|---|
| **E** (export) | Armory's exporter accepts the scene and generates GLSL, data and Haxe without errors. Automated (`tools/tests/run_tests.py`). |
| **G** (GLSL executed) | The generated shaders were compiled and drawn on a GPU and compared with a reference image. In Phase 2 this ran on Mesa llvmpipe, a software OpenGL 4.5 driver (`tools/tests/glsl_exec_check.py`). This tests the shader code, not the game runtime. |
| **H** (headless) | The compiled game (`krom.js`) run under Node.js with a stand-in Krom (`--headless`, `tools/tests/headless_krom`). Scene loading, traits, logic nodes, injected input, physics, animation, the scene switch and file loading run for real; graphics and audio calls are only counted, so no image is checked. |
| **R** (runtime) | Running inside a Krom build of the game (`--compile --run` with the probe). |
| **P** (parity) | Compared with a Goo Engine 4.4.3 render of the same scene (`tools/parity`). |
| **S** (skinned) | Also verified on an animated, skinned mesh. |

Builds used in Phase 2:

- **E, R and P on your machine:** Goo Engine 4.4.3 on Windows, the Fuzion SDK
  built from your ArmorySDK-2026-2, Krom on Direct3D 11. Fourth run: 265
  passed, 0 failed (`docs/phase2/test-results/goo-4.4.3-windows-round4/`).
- **E, G and H here:** `bpy` 4.4.0 and 4.5.17 (PyPI), Goo Engine's own node
  GLSL from its source tag at commit `745be86`, Mesa llvmpipe.

## A. Engine foundation and gameplay (must not regress)

| System | Status | E | G | H | R | Evidence / notes |
|---|---|---|---|---|---|---|
| Armory export stage on Blender/Goo 4.4 | **Implemented (export)** | ✅ | — | — | — | Exports succeed on both SDKs, in every phase, on 4.4.0, 4.5.17 and Goo 4.4.3. Every referenced file is written. Outputs are byte-identical to stock Armory, except for the C2 and C12 fixes and cmft's run-to-run radiance-map jitter (H3). |
| Armory player UI (play/stop panel) on 4.4 | **Implemented** (C1 fixed) | ✅ | — | — | ⏳ GUI | The headless draw check passes, on your Goo 4.4.3 too. Confirming it visually in Goo's UI needs your machine. |
| Haxe traits (bundled `SimpleRotateObject`) | **Verified in Krom** | ✅ | — | ✅ | ✅ | Probe check `traits_keyboard` passes in the compiled game. |
| Logic nodes (On Init, Print, Keyboard, Mouse, Gamepad, Spawn, Apply Impulse, Translate Object, Play Action, Set Scene) | **Verified in Krom** | ✅ | — | ✅ | ✅ | Every logic-node path the probe drives passes in the compiled game. |
| Keyboard, mouse and gamepad input | **Verified in Krom** (injected input) | ✅ | — | ✅ | ✅ | The probe injects input through Iron's own listeners, in Krom on your machine. Physical devices need a manual check. |
| Character movement | **Verified in Krom** | ✅ | — | ✅ | ✅ | W held → Translate Object on `AV_Rig` (probe check `character_movement`). The AV TEST character controller itself is not yet in the test scene. |
| Rigid-body physics and collision | **Verified in Krom** | ✅ | — | ✅ | ✅ | `physics_fall` (from the authored height) and `logic_gamepad_impulse` pass. Needed C12 for correct start positions. |
| Object animation | **Verified in Krom** | ✅ | — | ✅ | ✅ | Probe check `object_animation`. |
| Skeletal animation and skinning | **Verified in Krom** | ✅ | — | ✅ | ✅ | Bone actions bake with their authored angles (C2 fixed). Probe check `skeletal_animation`. Armory always skins with dual quaternions; Blender's Armature modifier uses linear blending unless Preserve Volume is on, so a bent joint can differ in shape between Goo and the game. Parity scenes with rigs turn Preserve Volume on (`REFERENCE_RENDER_SETTINGS.md`, test-scene conditions). **Flagged Armory behaviour**, not a Fuzion change. |
| Slotted actions (Blender 4.4+) | **Implemented** (C2 fixed) | ✅ | — | ✅ | ✅ | Shared action authored on another rig: baked peak −0.9 rad, as authored. Stock bakes 0.0. |
| Object placement next to animated rigs | **Implemented** (C12 fixed) | ✅ | — | ✅ | ✅ | Stock exports objects after an animated armature at its last baked frame. Patch 0005. |
| Object spawning and removal | **Verified in Krom** (spawning); removal not tested | ✅ | — | ✅ | ✅ | Probe check `logic_keyboard_spawn`. Removal is not yet tested. |
| Scene transitions | **Verified in Krom** | ✅ | — | ✅ | ✅ | N → Set Scene: the probe instance in Level2 reports. |
| Runtime audio | Export-only | ✅ | — | — | ⏳ | A speaker with a sound is exported and loaded. No playback check yet. |
| Enemy AI and navigation | **Not covered yet** | ⏳ | — | ⏳ | ⏳ | Not in the test scene. To be added with navmesh and agents alongside Phase 3 (STATUS §11). |
| UI and HUD (Zui / Armory2D canvas) | **Not covered yet** | ⏳ | — | ⏳ | ⏳ | Not in the test scene. To be added alongside Phase 3. |
| Krom desktop build (D4) | **Implemented** (Windows, Direct3D 11) | ✅ | — | ✅ | ✅ | Fourth run: all four Fuzion phases compile, start, pass every check and quit with exit code 0. Earlier runs hit C10, H1 and H2, all fixed (`RUNTIME_ANALYSIS_ROUND4.md`). Other desktop targets (OpenGL, Vulkan, macOS, Linux) not tested. |
| Binary scene data (Armory's default) | **Verified in Krom** | ✅ | — | ✅ | ✅ | `gameplay_binary`: every check passes on Fuzion; stock passes too, except physics (C12). |
| JSON scene data ("Binary Scene Data" off) | **Implemented** (C10 fixed) | ✅ | — | ✅ | ✅ | Stock Iron cannot load it in Krom or HTML5 (C10); the stock headless runs crash with it. Fuzion's start and pass. |
| HTML5 build | Not tested | ⏳ | — | — | ⏳ | Secondary (D4). The harness accepts `--target html5`. |
| Frame-time measurement | Ready; vsync-limited | — | — | — | ✅ | Fourth run, mean 16.7–16.9 ms and p95 18.9–20.6 ms in every phase; stock and Fuzion `gameplay_binary` within 0.03 ms. Vsync hides rendering cost; Phase 3 adds a vsync-off measurement for lighting features. |

## B. Armory compatibility issues found in Phase 1

| ID | Issue | Status | Verification |
|---|---|---|---|
| C1 | Wrong icon name breaks the play/stop panel on 4.4 | **Fixed**: patch 0001 | Reproduced on stock 4.4.0 and Goo 4.4.3 (`SEQUENCE_COLOR_01` not found) and fixed in Fuzion: the panel's draw code runs without the error. Not applicable on 4.5. E ✅, visual check in Goo's UI ⏳ |
| C2 | Actions bake from the wrong slot, giving frozen poses (4.4, 4.5) | **Fixed**: patch 0002 | Reproduced on stock 4.4.0, 4.5.17 and Goo 4.4.3 and fixed in Fuzion. Only that action file changes. E ✅, H ✅, R ✅ (`skeletal_animation` in Krom) |
| C3 | Goo's restored EEVEE Legacy settings are ignored | Not implemented | Phase 5 settings mapping |
| C4 | All 13 Goo nodes rejected | **Partially implemented** | Extension point (patch 0003) plus 1 of 13 nodes (Twirl, validated in Krom) |
| C5 | Armory chmods SDK binaries and fails if any is missing | Not changed | The harness disables the chmod in its own process. Change Armory only if it causes problems on a complete SDK. |
| C6 | Stale library paths `iron` and `lib/zui` | **Harmless** (`iron`); `lib/zui` unverified | Armory's khafile adds `<SDK>/iron`, which does not exist in 26.02. Iron is bundled in `armory/Sources/iron`. khamake only adds a nonexistent classpath; your Windows compile succeeded with it. `sdk.iron_source_compiled` now checks where Iron comes from. |
| C7 | bpy 4.4.0 Diffuse BSDF type name | Not applicable to Goo | — |
| C8 | One shadowed sun in Armory, many in Goo | Not implemented | Documented. Optional in Phase 5. |
| C9 | Colour management differs | **Partially implemented** | **M0:** SDK patch 0006 adds a tonemap option "Standard (sRGB)". It applies the exact piecewise sRGB curve of Blender's Standard view transform. Armory's "None" uses `pow(c, 1/2.2)`, which is up to 9 8-bit steps off near black; "Off" writes linear values. The option is chosen in the render path, not mapped automatically from the view transform: an automatic mapping would change how existing projects look and break the byte-identity guarantee for Goo-free projects (plan §3.9, as amended). Verified here: export, define and shader compile (headless), and the reference maths (unit tests). Goo-free projects still export byte-identically, except that the compositor shader source carries the inactive `#ifdef _CToneStandard` block; the identity test accepts only that block (`docs/phase3/M0_STATUS.md` §3). **Verified on Windows (M0 final run):** the `lit_transfer` grey ramp in Krom is within one 8-bit step of the analytic Standard values on all 64 patches and of Goo's render; Goo's render is exact (`parity.transfer.*`). AgX, Filmic and looks are not implemented (Phase 5). |
| C10 | JSON scene data crashes Krom and HTML5: `irradianceParsed.irradiance.getFloat32 is not a function` | **Fixed: patch 0004** | Found by your Windows run, on stock and Fuzion alike. Cause: `Json.parse` gives plain arrays where Iron expects Kha typed arrays. Every typed field fails, not only irradiance. Still present in upstream `main`. Reproduced and fixed by running Iron's own loaders compiled from each SDK. Stock stays XFAIL. See `RUNTIME_FAILURE_ANALYSIS.md`. E ✅, H ✅, R ✅ (fourth run: stock JSON builds crash in Krom, Fuzion's start and pass every check) |
| C11 | Test harness on Windows: empty Krom log (Kinc's `WriteConsoleW`), `stderr.txt` written into SDK copies, timeouts hiding exceptions | **Fixed in the harness** | Krom runs in a per-phase `krom-cwd`. The probe writes everything the game logs to its own log. Exceptions are reported. Your second run used it: no `stderr.txt` in the SDK copies. |
| C12 | Objects exported after an animated armature are written at its last baked frame (rigid bodies, animated or constrained objects start in the wrong place) | **Fixed: patch 0005** | Found through your second run. `write_bone_matrices()` steps the scene frame; stock restores it only after the whole scene. Test scene: a box authored at z = 4 is exported at z = 0.94 by stock and at 4 by Fuzion. Reproduced and fixed in every gameplay phase, on 4.4.0 and 4.5.17; affects AV TEST on the original SDK. Stock physics check stays XFAIL. See `RUNTIME_ANALYSIS_ROUND3.md` §4. E ✅, H ✅, R ✅ (`physics_fall` in Krom) |
| C13 | *(Stock Kha/Kinc, Direct3D 11.)* `kha.Image.getPixels()` on a render target allocates `width × 4` bytes per row, but Kinc's Direct3D 11 read copies the driver's padded `RowPitch` per row. When the driver pads, the copy overruns the buffer and corrupts Krom's heap; Krom crashes later with no script exception. Affects the stock logic nodes Get Image Color, Write Image and Draw To Image. | **Confirmed on your GPU; outstanding (not fixed in the SDK)** | Found through your third run (see H2). Traced in the Kha, armorcore and Kinc sources Kha pins; reproduced under the headless runner's Direct3D 11 model. **Fourth run:** your driver copies 128 bytes per row for a 4-pixel-wide target (16 tight), so any render-target width whose `width × 4` is not a multiple of 128 overruns. OpenGL builds are not affected. Fix options (Kha patch 0006 recommended) in `RUNTIME_ANALYSIS_ROUND4.md` §5. |
| C14 | *(Stock Iron, found by the M1 Windows run.)* `LightObject.updateClusters` builds cluster bounds from the camera's field of view. An orthographic camera has none, so every point and spot light is marked culled. With the shadow-map atlas, culled lights are removed from the light array: only the sun lights the scene and no atlas tile is drawn. Without the atlas, the lights mark no cluster, so stock clustered materials miss them. | **Partially fixed: patch 0010** | Patch 0010 adds an orthographic branch (perspective unchanged). Reproduced from your M1 report (0 lights uploaded in every state) and fixed: the atlas scene uploads 3 lights per state (`headless.fuzion.*.uploaded_light_uniforms_match_every_state_c14`, every lit-node scene). **Not fixed (stock shaders):** the GLSL cluster lookup computes the depth slice with the perspective formula, and Armory's exporter writes an orthographic camera's near and far planes wrongly (−(f−n), +(f−n)), so stock materials in orthographic clustered scenes can still miss point and spot lights. Lit-node materials do not use the cluster texture. Krom verification: Windows retest. |
| C15 | *(Stock Armory, found from your M1 review.)* `make_mesh` (forward) and `make_finalize` write `eyeDir = eye - wposition;` before `wposition` is written in the vertex shader, so the view vector reads an undefined output (zero on Direct3D 11 with SPIRV-Cross, most likely). Specular, Fresnel and reflections of every stock forward material are affected; diffuse is not. | **Outstanding (stock); avoided in lit-node materials** | Measured: 3 of 13 vertex shaders in `gameplay_forward` (stock and Fuzion alike; also `gameplay_binary`), none in deferred projects (informational check `c15.<side>.<scene>`, scanner `tools/baseline/glsl_checks.py`). Lit-node materials compute the view vector per fragment (`npr.s2r.*.view_vector`). **Decided (D14, 13 December 2026): no global stock patch.** Stock forward materials, AV TEST's included, keep their behaviour; an explicitly opt-in correction may be proposed later, never on by default (`docs/phase3/PHASE3_PLAN.md` §9.2). |
| H1 | *(Harness defect, not Armory.)* The test harness exported without Armory's build guard, so Armory's shader-cache invalidation deleted the exported material shader data and world shaders. Games hung while loading; the Twirl game drew nothing. | **Fixed in the harness** | Armory's own Play, Build and Publish set the guard, so AV TEST was not affected. New checks: every referenced file exists after export; headless runs report missing files and whether the render path draws. See `RUNTIME_ANALYSIS_ROUND3.md` §2–3. |
| H2 | *(Probe defect, not Armory.)* Round 3 added a read-back self-test to the test probe that read a 4×4 render target with `getPixels()`, which triggers C13 (448 bytes past the buffer with your driver's 128-byte rows). Krom then died without a script exception: the gameplay runs before the mouse step, the Twirl and stock binary runs before writing the capture. | **Fixed in the probe and harness; confirmed** | Fourth run: every Krom run reaches its end and quits with exit code 0. The probe now reads render targets into buffers with room for any padding, measures Krom's row size, and writes a progress file. The harness decodes Krom's exit code, lists every probe check with how far the run got, and has a new step that fails unless Krom quit by itself. The headless runner models Direct3D 11's padded rows. See `RUNTIME_ANALYSIS_ROUND4.md`. |
| H3 | *(Harness defect, not Armory or Fuzion.)* The identity check required cmft's radiance maps (`<world>_radiance_<n>.jpg`) to be byte-identical between stock and Fuzion exports. cmft's radiance filter shares each mip's cube faces between the OpenCL GPU and CPU threads by timing, and the two round differently. In the M1 retest, 2 of 36 scenes differed by at most 2 levels inside one cube face, with identical inputs, and the stock export of one scene equalled the Fuzion export of the other. | **Fixed in the harness; validated (M1 final run); cause suspected, not confirmed** | A differing radiance map is accepted only with the same generator (Armory's probe scripts, cmft, kraffiti), the same cmft input and irradiance, the same JPEG coding, at most 2 levels per channel and a mean of at most 0.1 levels. It is reported as INFO `regression.envmap_cmft_jitter`. Every other file is still compared byte for byte. Negative tests and the documented blind spot (at most 2 levels over about 5 % of one map): `M1_RETEST_ANALYSIS.md` §9. `tools/baseline/envmap_repeat.py` tested the cause on your machine: 12 runs (6 with OpenCL, 6 without) gave identical output, with every mip-0 face filtered on the CPU, and kraffiti was deterministic. So the GPU/CPU split is **suspected but not experimentally confirmed**. The comparison and its tests stay as they are. In the M1 final run all 36 identity comparisons were byte-identical, so the tolerance was not used. |

Other findings:

- **Goo render vs analytic (Windows, 20.58% of pixels over threshold).**
  Blender's render dithering. Measured: dither 1.0 reproduces the numbers,
  dither 0 matches exactly. The reference render now sets dither 0
  (`RUNTIME_ANALYSIS_ROUND3.md` §5).
- **Iron's first frame after loading** has a time delta equal to the whole
  loading time, so physics catches up in one go (stock behaviour, not
  changed). The probe allows for it.

- **`env_World.jpg` byte differences** between stock and Fuzion builds (Windows run).
  - Cause: Blender writes the `.blend` path, the date and render timings into
    every rendered JPEG as comments.
  - The image data is identical.
  - The regression test now allows only those per-run fields to differ, and
    still requires every other byte to be identical (`RUNTIME_FAILURE_ANALYSIS.md` §5).
- **`env_World_radiance_<n>.jpg` differences** between stock and Fuzion builds
  (M1 Windows retest). These are cmft's radiance maps.
  - Cause: cmft filters the cube faces on the GPU or on CPU threads, decided
    by timing, so two exports can differ by a level or two inside a face.
  - cmft's input and the irradiance are identical.
  - The identity check accepts this only under strict preconditions (H3).
- **Haxe 4.3.3** compiles `ArmPack.readMap` into a double read that corrupts
  binary decoding. The SDK's pinned Haxe and Haxe 4.2.5 are correct. This
  matters for any future Haxe upgrade (not authorised).

- Armory's stock `tex_checker` applies its edge epsilon differently from Blender's (`(co + 1e-6) * scale` instead of `(co * scale + 1e-6) * 0.999999`). The result differs only when a coordinate lies within about 1e-5 of a cell edge. No pixel differed in the 512×512 parity scene. Not a Fuzion change; noted for exact-parity work.

## C. Goo Engine NPR features

### C.1 Shader nodes (13)

| Node | Status | E | G | R | P | S | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|---|---|---|---|---|
| **Twirl** (`TWIRL`) | **Implemented** | ✅ | ✅ | ✅ | ✅ | — | None for Krom. HTML5 untested (D4). Skinned variant not applicable: a pure UV function. Fourth run: the Krom capture (Direct3D 11, 512×512), the Goo Engine 4.4.3 render and the analytic reference are 100% identical (ΔE_OK 0, SSIM 1.0). | 0.1 (done early as the architecture test) | **Exact, measured** |
| Hex Grid Texture (`TEX_HEXAGON`) | Not implemented | | | | | | Port; match Blender's hash functions | 0.3 | Exact if hashes match |
| Water Ripples (`WATER_RIPPLES`) | Not implemented | | | | | | Port; map animated Time to a runtime uniform | 0.3 | Exact maths; animation mapping needed |
| SDF Primitive (`SDF_PRIMITIVE`) | Not implemented | | | | | | Port from the MIT originals (44 primitives) | 0.3 | Exact |
| SDF Operator (`SDF_OP`) | Not implemented | | | | | | Port from the MIT originals (about 33 operations) | 0.3 | Exact |
| SDF Vector Operator (`SDF_VECTOR_OP`) | Not implemented | | | | | | Port from the MIT originals (about 23 operations) | 0.3 | Exact |
| SDF Noise (`SDF_NOISE`) | Not implemented | | | | | | Port | 0.3 | Exact if hashes match |
| OKLab Color Ramp (`OKLAB_COLOR_RAMP`) | Not implemented | | | | | | GLSL for few stops; 1-D texture for many | 0.3 | Exact for computed stops; texture sampling within 1/256 |
| Shader Info (`SHADERINFO`) | Not implemented | | | | | | Phase 3 plan M2: light loop in Goo's units, all five outputs, Goo's quirks kept | 0.2 | Diffuse Shading, Half-Lambert: exact; Ambient: exact for uniform worlds; Cast Shadows: close (PCF vs EEVEE filtering) |
| Light Info (`LIGHT_INFO`) | Not implemented | | | | | | Phase 3 plan M3: bind to runtime light data, updated per frame | 0.2 | Exact for constant lights |
| Screenspace Info (`SCREENSPACEINFO`) | Not implemented | | | | | | Depth copy and scene-colour copy | 0.3 | Close; draw order must match |
| Set Depth (`SET_DEPTH`) | Not implemented | | | | | | `gl_FragDepth` in mesh and shadow contexts; check krafix → HLSL | 0.3 | Exact |
| Curvature (`CURVATURE`) | Not implemented | | | | | | Port sampling over the depth copy | 0.3 | Approximate: Goo jitters per TAA sample and accumulates; Armory renders single frames |

### C.2 Lighting and shading features

Planned in `docs/phase3/PHASE3_PLAN.md` (milestones M0–M5). Decisions D7–D12
were approved on 13 December 2026. M0 (test foundation) is validated on
Windows; M1's first Windows run had 4 failures, now fixed, and M1 waits for
its retest; M2–M5 follow, each
after the previous milestone's Windows run has 0 Fuzion failures.

M1 verification levels so far (`docs/phase3/M1_STATUS.md`): **E** and **H** on
4.4.0 and 4.5.17, Fuzion and stock; **G** on Mesa llvmpipe against the
analytic reference. **R** and **P** (Krom on Direct3D 11 and Goo 4.4.3
renders of the same states) passed for the unshadowed scenes in the first
Windows run; the atlas and rig scenes need the retest.

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Lit-node infrastructure (lighting results inside the node graph, D1) | **Implemented (M1, validated)** | Done: a material with a lit node is detected at export and lit by Fuzion's light library (`fz_direct`, `fz_ambient`, `fz_shade`), generated for the project's light mode (sun, single point, clusters) and shadow layout; light data in Goo's units uploaded each frame by `fuzion.Lights` (patch 0007); exporter hooks (patch 0008); a forward `fz_forward` pass in deferred projects (patch 0009). Goo-free projects export byte-identically to stock (identity scenes). Verified E, G, H, and R and P on Windows (M1 final run). Shader Info (M2) and Light Groups (M3) build on it. | 0.2 | — |
| Shader to RGB | **Partially implemented (M1 validated for diffuse and emission)** | Translates the incoming closure into the light loop's radiance. Level G: Diffuse, Emission, Mix and Add of them match the analytic reference on llvmpipe (worst mean ΔE_OK 0.019, at most 0.021 % of pixels over threshold) in forward and deferred projects, with a sun, point and spot lights moved, turned and recoloured. Principled and Glossy highlights are an approximation (D10, **documented limitation, not equivalent**); their scenes are only measured against Goo. Transparent and Holdout closures inside Shader to RGB are **not exact**: Armory reduces them to an opacity, so their colour term is not Goo's (open item). **First Windows run:** R and P passed for every unshadowed scene (sun, point, spot, all lights, mixes; forward and deferred; worst mean ΔE_OK ≤ 0.13 against Goo, no pixel over threshold). Since the retest the view vector is computed per fragment as in Goo (perspective: towards the camera; orthographic: the camera's forward axis), avoiding stock C15. **Validated on Windows (M1 final run):** every Diffuse/Emission scene and their mixes, forward and deferred, and the skinned rig match Goo (worst mean ΔE_OK 0.127, at most 0.033 % of pixels over threshold). Still open: Principled/Glossy specular (approximate, D10; the Principled scene measured 0.336 mean ΔE_OK, 3.2 % over threshold, INFO) and Transparent/Holdout inputs. | 0.2 | Exact for Diffuse/Emission and their mixes and sums (level G so far); specular approximate (D10); Transparent/Holdout inputs not exact |
| Half-Lambert (Shader Info output) | Not implemented | M2, inside the light loop (a sum over lights, as in Goo) | 0.2 | Exact |
| Custom toon lighting (Shader Info / Shader to RGB → ramp) | Not implemented | M2 `lit_toon` scene; needs Goo's light units (D7) and the exact sRGB output (M0) | 0.2 | Exact away from shadow edges |
| Cast shadows and self-shadows as separate outputs | Not implemented | M2 (Cast Shadows; Self Shadows provisional), M4 (Self Shadows with Shadow ID) | 0.2 | Close; shadow edges differ (PCF vs EEVEE filtering) |
| Shadow ID filtering (Check Self Shadowing) | Not implemented | M4: ID layer in the shadow-map pass; 4-tap compare (D12) | 0.2 | Close; atlas layout and bias differ |
| Light Groups (lighting mask) | Not implemented | M3: export the packed bits; masked materials lit by the Fuzion library (D11) | 0.2 | Exact |
| Light Groups (shadow mask) | Not implemented | M3: same data; gate shadow lookups | 0.2 | Exact |
| Per-node light groups | Not implemented | M2: constants in the generated GLSL | 0.2 | Exact |
| Ambient lighting (Shader Info output) | **Partially implemented (M1)** | `fz_ambient`: a uniform world's colour × strength, exact (level G, used by every Shader to RGB scene). Other worlds use Armory's irradiance SH, without Goo's calibration yet; the Goo renders of the Windows run measure it. The Shader Info output itself is M2. | 0.2 | Exact for uniform worlds; close otherwise |
| Area lights in lit-node materials and Shader Info | Not implemented | M1: an area light is lit like a point light of the same power in lit-node materials, and the exporter warns, naming each one. Goo's LTC area lighting is not in Phase 3 (plan §2). | 0.4 | Approximate |
| Toon BSDF (falls back to Diffuse in Goo) | Not implemented | M2: map to Diffuse with the node's colour. Until then Armory's own Toon BSDF parser ignores the node (the surface keeps Armory's default grey), in stock Armory and inside Fuzion's Shader to RGB alike | 0.2 | Exact (same fallback) |
| Multiple shadowed suns | Not implemented | Optional second cascaded sun. M1: the exporter warns when a scene has more than one sun, since Armory and Fuzion light only one | 0.4 | Limited by Armory's single-sun design (C8) |
| Soft-falloff sphere integral (`fz_sphere_integral`) | Partially implemented (M0) | GLSL written from the published closed form, sampled at Goo's 64 × 64 nodes. Level G: on Mesa llvmpipe it is within 2.7e-4 of Goo's own table lookup (M0 target 1e-3); the same check passed on your GPU in the final M0 run. The exact curve would differ from Goo by up to 2e-2. Used by every lit-node material from M1 for soft-falloff lights. Legal review flagged in `docs/PROVENANCE.md`. | 0.2 | Exact (within 3e-4) |
| Light units and per-type diffuse terms (sun, point, spot; soft falloff on and off) | **Implemented (M1, validated)** | The exporter writes Goo's units per light (`fz_diff`, `fz_spec`, `fz_radius`, `fz_soft`, `fz_spot_blend`; unit-tested against `tools/parity/light_model.py`), and lit-node materials use them (D7: point and spot lights 2.533 times brighter than in stock Armory materials, a sun 0.979 times). Colour and strength changed at run time keep the right brightness. Level G: matches the analytic reference with a sun, point and spot light. Windows (M1 final run): R and P pass for sun, point and spot, moved, turned and recoloured. | 0.2 | Exact |
| Light influence radius (light threshold, custom distance) and its smooth cut-off | **Implemented (M1, validated)** | `fz_influence` with the scene's light threshold and each light's custom distance (`fz_infl`, `fz_cutoff`). Level G in the light-state scenes. Stock Armory materials keep their hard cluster radius. Windows (M1 final run): R and P pass in the light-state scenes. | 0.2 | Exact |
| Number of lights | **Partially implemented (M1)** | Goo evaluates up to 128 lights; lit-node materials read Armory's light array, so they light as many as Armory does. **Found in M1:** without the shadow-map atlas Armory lights at most **4** point and spot lights (`write_data.py`, `getMaxLights`), whatever Max Lights says; with the atlas, Max Lights (16 by default). The exporter now warns in every project that has more lights than its cap, with the count and the fix, so no light is dropped silently (stock Armory drops them without a message). **D13 option (a) approved for M2** (plan §9.1): lit-node projects will use Max Lights without the atlas (patch 0011). | 0.2 | 4 lights without the atlas, Max Lights (16) with it (**documented limitation** until D13); frame times at 1, 4 and 16 lights in M5 |
| Soft shadows from the light radius (`use_soft_shadows`, on by default in Goo) | Not implemented | Armory draws PCF shadows with a fixed kernel. Parity renders turn Goo's soft shadows off (`docs/phase3/REFERENCE_RENDER_SETTINGS.md`). **Flagged deviation from Goo's default look.** | 0.4 (candidate) | Approximate (radius-dependent PCF kernel) |
| Contact shadows (per light, off by default) | Not implemented | Screen-space ray march against depth. Parity scenes keep them off (test-scene conditions) | 0.4 | Close |
| Screen-space effects on lit-node materials (SSAO, SSR, SSRS, voxel AO/GI) | Not implemented | Lit-node materials draw in the `fz_forward` pass after Armory's deferred G-buffer, so Armory's screen-space passes do not see them. Goo applies its own GTAO and SSR to them. Planned with C.4's AO and refraction rows. | 0.4 | Close |
| Shadows in lit-node materials (sun, point and spot; atlas and separate maps) | Partially implemented (M1) | Lit-node materials use Armory's own shadow maps and filtering, and honour the material's Receive Shadow setting and each light's shadow flag as stock Armory does. Shadowed scenes (`lit_s2r_shadows_forward`, `shadowspot`, `shadowpoint`, `atlas`) are measured against Goo only, not the analytic reference (PCF vs EEVEE filtering); they gain exact checks with Shader Info's Cast Shadows output in M2. **First Windows run (INFO):** `shadowspot` up to 8.4 % and `shadowpoint` up to 8.2 % of pixels over threshold; `shadows_forward` up to 63 %, larger than shadow edges alone explain, **not yet explained**; `atlas` up to 99 % because of C14 (fixed by patch 0010). The retest writes Goo, Krom and difference images side by side for diagnosis. **M1 final run (INFO, unchanged, not resolved):** `shadows_forward` up to 63.0 %, `atlas` 11.3 %, `shadowspot` 8.4 %, `shadowpoint` 8.2 % of pixels over threshold. Diagnosed and given pass marks in M2. | 0.2 | Close (shadow edges); `shadows_forward` open |

### C.3 Depth and screen space

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Scene depth sampling | Not implemented | Screenspace Info | 0.3 | Close |
| Scene colour sampling | Not implemented | Screenspace Info, refraction copy | 0.3 | Close |
| Depth-based effects (soft intersections, fog, edges) | Not implemented | Built from the two rows above | 0.3 | Close |
| Programmable depth (Set Depth) | Not implemented | See C.1 | 0.3 | Exact |

### C.4 Transparency, masking, outlines and compositing

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Blend modes Opaque, Clip, Blend; alpha threshold | Not implemented | Map to `arm_blending` and `arm_discard` | 0.4 | Exact for Opaque, Clip, Blend |
| Blend mode Hashed | Not implemented | Clip plus dither | 0.4 | Approximate: needs EEVEE's temporal accumulation |
| `shadow_method`, `show_transparent_back` | Not implemented | Map to `arm_cast_shadow` and cull mode | 0.4 | Exact |
| Screen refraction | Not implemented | Enable the refraction parser; map settings | 0.4 | Close |
| Holdout and custom holdout | Not implemented | Write alpha 0 and colour 0; define composition | 0.4 | Close |
| Material-specific masking (mask IDs for outlines and effects) | Not implemented | Per-material mask ID target | 0.4 | — |
| Outlines: inverted hull (D5) | Not implemented | Fuzion outline option generating a `next_pass` shell, including skinned meshes | 0.4 (may move earlier) | Exact for a modelled hull |
| Outlines: screen-space edges (D5) | Not implemented | Post pass on depth and normals with mask IDs | 0.4 | Approximate (Goo users build these in material graphs) |
| Line Art / Freestyle lines | **Technically blocked (exact)** | Approximations: bake Line Art to meshes at export (static geometry only), or runtime silhouette and crease extraction. Both are large. | 0.4 (investigate) | Blender computes these lines offline from the whole scene's geometry; a game cannot reproduce that exactly per frame |
| Grease Pencil objects in game | Not implemented | Investigate converting strokes to mesh ribbons at export | 0.4 (investigate) | Approximate |
| Bloom (restored EEVEE settings) | Not implemented | Map `eevee.bloom_*` to Armory bloom (C3) | 0.4 | Approximate (different kernel) |
| Ambient Occlusion node and GTAO | Not implemented | Map to Armory SSAO | 0.4 | Approximate |
| Render passes (bloom pass, AOVs, cryptomatte) and the compositor | **Technically blocked (as offline passes)** | Reproduce chosen effects as Armory post-process passes instead | 0.4 (document) | Blender's compositor runs after rendering on finished passes; Armory has no runtime compositor graph |
| Colour management: Standard | Partially implemented (M0) | Tonemap "Standard (sRGB)" (patch 0006, see C9). Krom and Goo grey ramp within one 8-bit step on Windows (M0 final run). Not chosen automatically from the view transform. | 0.2 | Exact (within one 8-bit step) |
| Colour management: Filmic, AgX, looks | Not implemented | LUT or new operator. AgX is Goo's **default** view transform, so a Goo scene left at its defaults will not match until this is done (**flagged deviation**). | 0.4 | Close with a LUT |
| Render anti-aliasing (64 samples and a 1.5 px film filter by default) | Not implemented | Armory has its own FXAA, SMAA and TAA; none is the same filter. Parity renders use one sample and no filter on both sides. **Flagged deviation from Goo's default look.** | 0.4 | Approximate |
| Output dither (on by default in Goo) | Not implemented | Cosmetic noise of up to one 8-bit step. Not planned unless requested. **Flagged deviation.** | — | Exact if added (noise pattern aside) |

### C.5 Engine-level Goo features

| Feature | Status | Notes |
|---|---|---|
| Restored EEVEE Legacy settings (scene, light and material) | Not implemented | Settings mapping (C3), phases 0.2–0.4 |
| Colour-band OKLab interpolation (stock Color Ramp) | Not implemented | Phase 0.3 |
| Goo authoring tweaks (texture modifier random UV, auto-close strokes, Geometry Nodes camera override, constraint invert) | Not applicable at runtime | These are evaluated in Blender before export; the exporter sees their results |

## D. Stock-node gaps relevant to NPR (unchanged from Phase 1 §8)

Toon BSDF, Float Curve, White Noise, AO (colour), Refraction BSDF,
Metallic BSDF, Gabor, legacy MixRGB: all **Not implemented**, phases 0.2–0.4.
Shader to RGB: **Partially implemented** in M1 (see C.2).

The coverage regression test confirms Fuzion supports every node stock Armory
supports. On 4.4.0: 66 accepted, 2 accepted with warnings, 26 unsupported.

## E. Cross-cutting

| Requirement | Status | Notes |
|---|---|---|
| Frame-time measurement (VSync off) | Implemented in the harness (M0) | `perf_lights_1`, `perf_lights_4`, `perf_lights_16`: a deferred 1920×1080 scene with a shadowed sun and 1, 4 or 16 point lights, stock vs Fuzion; mean, p50, p95, p99 and max frame time over at least 300 frames and 8 s after a 2 s warm-up. The report records which GPU Krom used, sampled inside the timed window and decided by which adapter holds Krom's GPU memory (`runtime.gpu`). **Final M0 run, RTX 5070 Laptop GPU:** means of 1.315, 3.369 and 3.571 ms (Fuzion SDK) against 1.325, 3.397 and 3.576 ms (stock). The step from 1 to 4 lights is CPU-bound: Armory switches from its single-light path to light clusters rebuilt on the CPU every frame (Krom used over one full core, the RTX's 3D engine 27–29 % busy). The rendering adapter is named only when the memory counters single it out. Lit-node materials are added in M5. **Correction found in M1:** the scene had no shadow-map atlas, so Armory lit 4 of the 16 point lights (`M0_STATUS.md` §5.5). The 16-light figure therefore measures a 16-light scene with 4 lit, and the "nearly flat" 4-to-16 step is withdrawn. M5 measures 16 lit lights under D13. |
| Skinned and animated meshes with NPR materials | Partially implemented (M1) | `lit_s2r_rig_forward`: a skinned, animated rig with a Shader to RGB material under moving lights. Exported, compiled and run headless here: the skinned lit-node shader is built, and each light state is captured with the arm held at its posed angle (1.2 rad). It has no analytic reference; the Windows run compares Krom with Goo for the posed states. **First Windows run:** pose and light states correct, but 5.2–5.5 % of pixels over threshold (limit 1 %): Goo shades the flat rig with the deformed mesh's face normals, and draws the open column's back faces. **Fixed:** flat-shaded skinned lit-node materials now use the deformed face normals (screen-space derivatives), and the rig scene sets Two-Sided (next row). A model of both effects matches your Krom capture to within 5 front-face pixels. **Validated on Windows (M1 final run):** the rig matches Goo (worst mean ΔE_OK 0.0507, 0.033 % of pixels over threshold). Still open: smooth-shaded skinned meshes use GPU-skinned vertex normals, which can differ slightly from Goo's recomputed ones (not measured yet). Every later lit-node and depth feature also needs a skinned variant (S column). |
| Two-sided materials (Goo's Backface Culling off vs Armory's Two-Sided) | Partially implemented (M1 retest); mapping planned for M2 | Blender, and so Goo, draws both sides of a face unless Backface Culling is on; Armory culls back faces unless the material's Two-Sided is on. Fuzion does **not** map one to the other automatically yet: the exporter notes each lit-node material where they disagree. Lit-node materials with Two-Sided flip the back-face normal before the node graph (Armory's own flip comes after it). **Automatic mapping approved for M2 (D15):** lit-node materials only, the authored Backface Culling decides, no global render setting changes, tested forward and deferred, frame-time cost measured. Goo's legacy shadow pass never culls, so M2 also draws lit-node materials' shadow maps two-sided (differs from stock only for open meshes); **this shadow behaviour was approved on 13 December 2026**. M2 tests open, closed and mixed lit-node/stock scenes in forward and deferred, with Goo-vs-Krom shadow comparisons and frame times. Design: `docs/phase3/PHASE3_PLAN.md` §9.2. |
| Animated node inputs (keyframes or drivers on node sockets) | Not implemented | Needed for Water Ripples Time and similar; phase 0.3 |
| Forward NPR pass in deferred projects (D1) | **Implemented (M1, validated)** | Patch 0009: deferred render paths draw extension forward contexts (`fz_forward`) after the deferred light pass, into the same HDR target and depth. Deferred Shader to RGB scenes match the forward ones and the analytic reference at level G, and Goo in Krom on Windows (M1 final run). |
| Direct support for Goo materials (no manual shader recreation) | **Architecture in place and validated** | The extension point routes Goo node types to Fuzion parsers. Twirl is the first, with exact parity in Krom. |
