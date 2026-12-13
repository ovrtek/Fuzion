# Fuzion Engine — Phase 3 milestone M0 status (lighting test foundation)

Status: **provisional** (13 December 2026). The first Windows run had
3 failures on the Fuzion SDK, all with one cause in the test harness (§4). The
harness is fixed and waits for a Windows retest (`WINDOWS_M0_RETEST.md`).
M0 is complete only when a Windows run reports **0 failures on the Fuzion
SDK**. M1 does not start before that.

M0 adds no NPR feature. It builds what M1–M5 are measured with: an exact
colour transfer, Goo reference renders under recorded settings, an analytic
light model, light animation and fixed poses in the running game, frame-time
measurement with GPU identification, and a byte-identity corpus that shows
Goo-free projects are unchanged.

## 1. What M0 delivers

| Item | Files | Plan |
|---|---|---|
| **Standard (sRGB) output transform**: a new tonemap choice that applies the exact piecewise sRGB curve. Opt-in; existing projects keep their tonemap | `sdk/patches/0006-Add-a-Standard-sRGB-output-transform-Fuzion-C9.patch` | §3.9 |
| **`lit_transfer` scene**: two rows of 32 emission patches (0–1, and 0–0.05 for the dark end), captured in Krom and rendered by Goo, compared patch by patch with Blender's Standard view transform | `tools/baseline/fuzion_baseline.py`, `tools/parity/references.py` | §3.9, §6.1 |
| **Reference-render settings**: the Goo render pins every setting that the Fuzion side does not compute (accumulation, film filter, dither, soft shadows, effects that are off in Armory) and copies Armory's shadow-map sizes. Every changed setting is recorded in the render's JSON and listed by the suite | `tools/parity/goo_reference_render.py`, `REFERENCE_RENDER_SETTINGS.md` | §6.3 |
| **`lit_states` scene and probe states**: the probe moves a light, changes its colour and strength, turns a spot light and holds the arm at an exported frame, capturing each state. Goo renders the same states as M1's references | `engine/haxe/FuzionProbe.hx`, `tools/baseline/fuzion_baseline.py`, `goo_reference_render.py --states` | §6.1 |
| **Analytic light model** in Goo's units: light colour and shape power, soft falloff, influence radius and distance window, spot mask, sun, the five Shader Info outputs, and the Goo ÷ Armory brightness ratio | `tools/parity/light_model.py` | §1.1, §3.2 |
| **`fz_sphere_integral`**: the GLSL function M1 uses for Goo's sphere-light diffuse term | `engine/fuzion_armory/glsl/fz_sphere_integral.glsl` | §3.2 |
| **Frame-time scenes** `perf_lights_1`, `_4`, `_16`: 25 cubes, a shadowed sun and 1, 4 or 16 point lights; VSync off, 2 s warm-up, at least 300 frames and 8 s (4 s in the first Windows run); mean, p50, p95, p99 and max | `tools/baseline/fuzion_baseline.py`, `engine/haxe/FuzionProbe.hx` | §6.4 |
| **GPU identification**: which adapter each Krom run rendered on, from the GPU memory Krom holds on each adapter, each adapter's engine load for Krom, which adapters drive a display (DXGI), `nvidia-smi` and Krom's CPU load. Frame-time runs are sampled inside the timed window (rewritten after the first Windows run, §4.2) | `tools/baseline/gpu_info.py`, `tools/baseline/krom_runner.py` | §6.4 |
| **Identity corpus**: ten Goo-free scenes (sun; one point; one spot; three points; sun, points and spot with the shadow atlas; each forward and deferred) that must export byte-identically on stock and Fuzion | `tools/baseline/fuzion_baseline.py`, `tools/tests/run_tests.py` | §3.10, §6.5 |
| **Tests**: unit tests for the light model, the sphere integral (Python and GLSL on a GPU), the transfer reference, the C9 block, GPU parsing and the probe states; suite checks `parity.transfer.*`, `parity.states.goo_renders`, `parity.goo_settings.*`, `perf.perf_lights_*`, `runtime.gpu` | `tools/tests/unit_tests.py`, `tools/tests/run_tests.py`, `tools/tests/glsl_snippet_eval.py` | §6.5 |

The Phase 2 patches 0001–0005 are unchanged. Patch 0006 is the first of the
four D9 patches, written early because colour transfer is part of M0 (the
plan's patch D).

## 2. Measurements made here

**Sphere integral** (the diffuse term of Goo's sphere lights):

| Comparison | Largest difference |
|---|---|
| Goo's 64 × 64 table vs the closed form, at the table's nodes | 1.9 × 10⁻⁶ |
| Exact closed form vs Goo's sampled lookup | 2.0 × 10⁻² |
| Fuzion's model (closed form at the nodes, then bilinear) vs Goo's lookup | 2.43 × 10⁻⁴ |
| `fz_sphere_integral` GLSL (llvmpipe) vs Goo's lookup | 2.7 × 10⁻⁴ |
| `fz_sphere_integral` GLSL vs Fuzion's Python model | 4.5 × 10⁻⁵ |

So Goo's table is the closed form sampled on a grid. Matching Goo means
following its sampling, not the exact curve: the exact curve alone would be
off by 2 %. Fuzion computes the node values from the formula, so no table
values are copied from Goo (§6 below).

**Light units** (D7): for the same Blender light, Goo's diffuse lighting is
**2.533 ×** Armory's for point and spot lights and **0.979 ×** for a sun with
the default angle. Lit-node materials will use Goo's units; stock materials
keep Armory's.

## 3. Results here (Linux, no GPU)

Headless runs: each compiled game runs under Node.js in place of Krom, with
stand-in shader and image tools. They check everything except the images,
real input timing and frame times. Results: `test-results/m0-headless-*`.

| Run | Passed | Failed | Skipped | XFAIL (stock defects) | Fuzion failures |
|---|---:|---:|---:|---:|---:|
| Blender 4.4.0, all 20 phases | 376 | 0 | 5 | 33 | **0** |
| Blender 4.5.17, all 20 phases | 373 | 0 | 8 | 33 | **0** |
| Blender 4.4.0, `perf_lights_1` only (the Windows step-8 rerun) | 99 | 0 | 2 | 0 | **0** |
| After the retest fixes (§4): Blender 4.4.0, all 20 phases | 382 | 0 | 5 | 33 | **0** |
| After the retest fixes (§4): Blender 4.5.17, all 20 phases | 379 | 0 | 8 | 33 | **0** |

- The skips are the checks that need Krom or Goo: `parity.twirl` and
  `parity.transfer` against Krom and Goo, and the Krom runtime. On 4.5 also the
  three C1 checks, since C1 only affects Blender 4.4.
- Unit tests, including the GLSL sphere integral and the comparison with Goo's
  table: 60 passed, none skipped; 68 after the retest fixes (new tests for
  the settings check, Goo's motion-blur switch, the GPU rules on a hybrid
  laptop and the sampling window).
- `lit_transfer`: the Fuzion build compiles with the Standard option; stock
  cannot select it.
- `lit_states`: all five states applied; the arm holds exported frame 9 at
  1.2 rad.
- Identity corpus: all ten scenes pass `regression.identical_output`. Scene
  data, materials, generated shaders and `compiled.inc` are byte-identical to
  stock. **One documented exception:** Armory copies its compositor shader
  source into every build, so that file carries patch 0006's
  `#ifdef _CToneStandard` block even when nothing selects it. The check
  accepts the file only if removing exactly that block gives the stock file
  byte for byte, and only if `_CToneStandard` is not defined (it is defined
  only in `lit_transfer`, which selects Standard). The shader preprocessor
  drops an undefined `#ifdef` block before compiling, so the block cannot
  change what the GPU runs. Compiled GPU shader binaries are not part of this
  comparison. The other phases differ from stock only by the documented C2,
  C12 and C9 allowances.

## 4. First Windows run (13 December 2026)

Goo Engine 4.4.3, `C:\Fuzion\FuzionSDK-m0` built from `f506d8f` (`main` with
M0 merged), real Krom on Direct3D 11 plus the headless runs: **510 passed,
3 failed, 2 skipped, 70 XFAIL; 3 failures on the Fuzion SDK, 0 on stock.**

**Passed on your machine:**

- **Colour transfer.** Goo's render matches Blender's Standard transform
  exactly (0 steps on all 64 patches). Krom is within one 8-bit step on every
  patch (`parity.transfer.krom_vs_standard`, `krom_vs_goo_render`). The two
  patches that are one step off are among the values closest to an 8-bit
  rounding boundary: exact values 223.54 and 27.51, Krom 223 and 27. A
  difference of a few hundredths of a step from GPU arithmetic flips them.
  The stock build, with no Standard option, is 73 steps off on 61 of 64
  patches, so the check can fail.
- **Light states in real Krom.** All five states on both SDKs: the light moved
  (65.8 % of pixels changed), changed colour and strength (65.2 %), the sun
  turned (71.6 %), and the arm held exported frame 9 at 1.2 rad (7.2 %).
  Goo rendered all five states as M1's references.
- **Identity corpus.** All ten Goo-free scenes, the frame-time scenes and
  `lit_transfer` are byte-identical to stock apart from the documented
  allowances (C2, C9, and Blender's JPEG date and file-name comments in the
  environment map).
- **Phase 2 regressions.** Gameplay in forward, deferred and binary, Twirl
  still pixel-identical to Goo, C1, C2, C10 and C12, original SDK unchanged.
- `unit.LightModel.test_goo_table`: Fuzion's sphere-integral model against
  Goo's own table, read from your Goo checkout.

**Skipped:** `unit.SphereIntegralGLSL` and the Twirl GLSL check, because
`moderngl` was not installed in the Python that ran the suite. The
sphere-integral criterion on your GPU is therefore still open.

### 4.1 The three failures: one wrong setting name in the harness

`parity.goo_settings.states`, `.transfer` and `.twirl` each reported
"settings this build lacks: `eevee.use_motion_blur`".

- Goo 4.4.3 has no such setting. Blender 4.2 removed it and moves its value
  into `render.use_motion_blur` when an older file loads
  (`blenloader/intern/versioning_400.cc`).
- Goo's legacy EEVEE blurs only when `render.use_motion_blur` is on:
  `scene->r.mode & R_MBLUR` in `draw/engines/gooengine/eevee_engine.cc`
  (line 471) and `eevee_motion_blur.cc` (line 56), together with
  `eevee.motion_blur_max > 0`. No other switch is read.
- The reference render already set `render.use_motion_blur` off, and each
  render's record shows it off. So the renders were made with motion blur
  off, as documented; only the required-settings list was wrong. My smoke test
  with plain Blender 4.4 had listed the same setting as missing, and I wrongly
  took it for one of Goo's legacy settings.

**Fix:** the list no longer names `eevee.use_motion_blur`, and the
render's notes explain why. The check is also stricter: each pinned setting
must now read back with the value set. A unit test reads Goo's source to
confirm that `R_MBLUR` is the switch.

### 4.2 GPU attribution was wrong; the frame times are not affected

`runtime.gpu` named the Intel GPU for most runs, the RTX 5070 only for
`perf_lights_1`, and "not identified" for `lit_states`. Two faults in the
sampler explain this:

1. **Timing.** The sample started 1.5 s after Krom and ran `nvidia-smi` only
   after about 3 s of counter samples, so most short runs had already ended.
   `nvidia-smi` "does not list Krom" in exactly the runs that end quickly: the
   Fuzion gameplay, Twirl, `lit_transfer` and `lit_states` runs, and stock
   `gameplay_binary` and `lit_transfer`. It lists Krom in the runs still open
   at that point: the six frame-time runs, and the stock JSON scenes, which
   stay open for the grace period after the known C10 crash. `lit_states`
   (55 frames) ended before any counter sample.
2. **The rule.** The adapter named was the one whose 3D engine was busiest
   for Krom. On this laptop the Intel GPU drives the built-in display, so
   every frame the RTX 5070 renders is copied to it, and its 3D engine works
   for Krom too. In `perf_lights_1` (1.26 ms frames) the RTX 5070 was the
   busier one (66 %). In `perf_lights_4` and `_16` the frames took longer
   (3.4 to 3.6 ms, §4.3), and Intel's 3D load for Krom (32 to 35 %) was at
   least the RTX's, so the rule named Intel. The old record kept only the
   winner, so the RTX's load in those runs is not known.

The scenes cannot have changed the adapter itself. Kinc creates the Direct3D
device before any scene loads, with the same `Krom.exe`, and `nvidia-smi`
listed Krom in all six frame-time runs. **Krom very likely rendered on the
RTX 5070 in every frame-time run;** the Intel labels came from the rule.
This is not yet proven, so the frame times below stay labelled provisional
until the retest records the new signals.

**Fix** (`gpu_info.py`, `krom_runner.py`):

- **Which adapter holds Krom's GPU memory** decides. The rendering adapter
  holds the render targets, shadow maps, textures and meshes. The display
  adapter holds only the frame-sized buffers it shows.
- **Engine load is still recorded** for every adapter, but no longer decides
  on its own; where it has to, the report says "by 3D engine load only: not
  conclusive".
- **DXGI display outputs** record which adapter drives the screen, so the
  report can say "frames shown through Intel(R) Graphics".
- **`nvidia-smi` runs first**, while Krom certainly runs.
- **Liveness:** a sample that outlives Krom identifies nothing and says so.
- **The frame-time scenes are sampled inside the timed window.** The window is
  now 8 s, so the sample fits in it, and the report says whether it did.
- **Krom's CPU load is recorded** to tell CPU-limited frames from GPU-limited
  ones.
- `runtime.gpu` groups runs by rendering adapter, not by the exact text.
  Before, any two runs looked like "different adapters" because their
  percentages differed.

### 4.3 Frame times (VSync off, 1920 × 1080, deferred; GPU label provisional)

| Scene | Fuzion SDK mean / p95 / p99 | Stock mean / p95 / p99 |
|---|---|---|
| `perf_lights_1` | 1.256 / 2.002 / 2.396 ms | 1.242 / 1.910 / 2.320 ms |
| `perf_lights_4` | 3.382 / 3.753 / 4.063 ms | 3.407 / 3.773 / 4.926 ms |
| `perf_lights_16` | 3.554 / 3.905 / 4.262 ms | 3.563 / 3.977 / 4.334 ms |

- Stock and Fuzion SDK are within 1.1 % of each other at every light count,
  as expected: these scenes use stock materials, and M0 changes nothing they
  draw.
- **The step from 1 to 4 lights is Armory's light mode, not light cost.**
  With one point light Armory uses its single-light path; with more than one
  it switches to clustered lighting (`make_renderpath.py`: `_SinglePoint`
  vs `_Clusters`). The clusters are rebuilt on the CPU every frame
  (`LightObject.updateClusters`, called from `RenderPath`). That fits the
  nearly flat cost from 4 to 16 lights and the lower RTX load. The retest
  records Krom's CPU load to check this.

## 5. Acceptance (plan §5)

| Criterion | Here | Windows run 1 |
|---|---|---|
| Grey ramp: Krom = Goo within 1/255 (`parity.transfer.krom_vs_goo_render`) | Reference and comparison code unit-tested; a `pow(c, 1/2.2)` output (Armory's "None") fails it by 9 steps, so the check can fail | **Pass**: every patch within 1 step; stock fails by 73 steps |
| `fz_sphere_integral` within 1e-3 of Goo's table | **2.7 × 10⁻⁴** (llvmpipe) | **Not measured**: moderngl missing; retest |
| Goo-free corpus byte-identical | **Pass**, 10 scenes, Blender 4.4.0 and 4.5.17, with the one compositor-source exception in §3 | **Pass**, 10 scenes |
| 0 failures on the Fuzion SDK | **Pass** (headless) | **3 failures** (§4.1, harness); retest |

Also recorded, without a pass mark: frame times at 1, 4 and 16 lights,
stock vs Fuzion SDK, both with stock materials (the lit-node comparison is
M5); the GPU each Krom run used (target: the RTX 5070 Laptop GPU); Goo's
renders of the `lit_states` states, the references for M1.

## 6. Flags and limitations

- **Deviations from Goo's default look** (plan §6.3, approved in principle): AgX,
  Goo's 64-sample anti-aliasing with a 1.5 px filter, soft shadows, dither,
  and the effects that are off by default. They are pinned only in parity
  renders and stay in the compatibility matrix. Details in
  `REFERENCE_RENDER_SETTINGS.md`.
- **Standard (sRGB) is opt-in.** The plan first proposed choosing it
  automatically from the view transform. That would have changed existing
  projects, so it is a tonemap choice instead (plan §3.9). With Post Process
  enabled it is not applied, and the exporter warns.
- **Licensing.** `fz_sphere_integral` is an independent rewrite from
  published formulas, not clean-room work: I had read Goo's GPL table and
  lookup code. It is flagged for legal review before any build that ships
  it (`docs/PROVENANCE.md`). In M0 it only runs inside the tests; it reaches
  games from M1. Goo's table is read from your Goo source checkout at test
  time only and is never copied into Fuzion.
- **More than 16 lights** (D8): Armory drops lights past `max_lights`
  without a message; Goo takes up to 128. The exporter warning is M1 work.
- **Area lights** are outside the light model (`NotImplementedError`), as in
  the plan's scope; they stay in the matrix.
- **Moved to M1:** calibrating Armory's spherical-harmonic ambient against
  Goo's world lighting. It needs a lit material, which only exists from M1.
- **C13** (stock Kha/Kinc: `getPixels()` on Direct3D 11 render targets)
  remains outstanding and tracked separately (`docs/phase2/STATUS.md` §9).
  M0's captures are not affected: the probe never calls `getPixels()` on
  Krom and reads render targets into buffers with room for the driver's row
  padding, as in Phase 2.

## 7. Next

1. Your Windows retest, `WINDOWS_M0_RETEST.md`. Only test-harness files
   changed, so it reuses `C:\Fuzion\FuzionSDK-m0` (step 2 there checks this).
2. If it has 0 Fuzion failures: M0 is complete; then M1 (lit-node
   infrastructure and Shader to RGB, D9 patches A–C).
3. If it does not: each failure is analysed separately before M1.

Provenance: original Fuzion documentation.
