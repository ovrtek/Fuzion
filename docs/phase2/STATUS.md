# Fuzion Engine — Phase 2 status (Fuzion 0.1 Foundation)

> **Phase 3 has started** (approved 13 December 2026). M0 is validated
> (`docs/phase3/M0_STATUS.md`); M1's first Windows run had 4 failures, now
> fixed, and M1 waits for its retest (`docs/phase3/M1_STATUS.md`); plan: `docs/phase3/PHASE3_PLAN.md`. This
> file stays the record of Phase 2. C13 remains outstanding (§9).

Status: **Phase 2 foundation validated on Windows** (13 December 2026).
On Goo Engine 4.4.3 and the Fuzion SDK built from your ArmorySDK-2026-2,
every Fuzion build compiles, starts in Krom on Direct3D 11, passes every
gameplay check and quits cleanly. The Twirl node renders pixel-identically
to Goo's own render. **C13**, a stock Kha/Kinc defect, is confirmed on your
GPU and remains outstanding (§9).

**Your fourth run** (round-4 test code `bb5e81b`, merged into `main` as `9aec513`; SDK `FuzionSDK-c12` built from
`d448c46`, results in `test-results/goo-4.4.3-windows-round4/`):

- **265 passed, 0 failed**, 1 skipped (the GLSL draw check: `moderngl` not
  installed), 70 XFAIL (stock copy showing C10 or C12), 4 informational
  (frame times). **Failures on the Fuzion SDK: 0. Failures on stock: 0.**
- **Krom gameplay, all three gameplay phases** (forward, deferred, binary
  scene data): game started, no script exception, logic node On Init and
  mouse print, character movement, trait keyboard input, object animation,
  skeletal animation, keyboard spawn, rigid-body fall, gamepad impulse, the
  switch to Level2, world irradiance equal to the exported 27 coefficients,
  a captured 1920×1080 frame, and Krom quitting by itself with exit code 0.
- **Twirl in Krom:** the 512×512 capture is **100% identical** to the
  analytic reference and to the Goo Engine 4.4.3 render (ΔE_OK 0, SSIM 1.0),
  and the Goo render matches the analytic reference exactly.
- **C13 confirmed.** Your driver copies 128 bytes per row for a 4-pixel-wide
  render target (16 bytes tight). Round 3's 4×4 self-test therefore wrote
  448 bytes past its buffer, which confirms the cause of the third run's
  failures (H2). The capture widths (1920 and 512 pixels) are multiples of
  128 bytes, so their reads were not padded.
- **Stock `gameplay_binary`** now passes everything except `physics_fall`
  (C12, expected), so its four failures last round had the same cause.
- **Original SDK unchanged:** 14,180 files, paths, sizes and modification
  times. Both SDK copies are intact after the run.
- **Frame times** (vsync-limited, so they show no rendering cost): mean
  16.7–16.9 ms, p95 18.9–20.6 ms in all four phases; stock and Fuzion
  `gameplay_binary` are within 0.03 ms.

**Earlier runs** (all 13 December 2026):

- **First run** (`c5245ed`): every export, C1, C2, Twirl translation and all
  six Krom compiles passed; every Krom build crashed with C10, fixed by patch
  0004 (`RUNTIME_FAILURE_ANALYSIS.md`).
- **Second run** (`aa54109`): the gameplay builds hung and the Twirl frame
  was black, both from the harness defect H1. It also exposed the stock
  exporter bug C12, fixed by patch 0005 (`RUNTIME_ANALYSIS_ROUND3.md`).
- **Third run** (`d448c46`): every Fuzion build started in Krom, but the runs
  ended early because of the probe's own 4×4 read-back self-test (H2), which
  triggers C13 (`RUNTIME_ANALYSIS_ROUND4.md`).

**Not covered by Phase 2** (carried forward, §9):

- Enemy AI and navigation, HUD and UI, a character controller, audio
  playback and object removal are not yet in the test scene.
- AV TEST itself has not been run on the Fuzion SDK.
- HTML5 (secondary, D4) has not been built.

**Phase 3** (Fuzion 0.2 NPR lighting): the implementation plan is in
`docs/phase3/PHASE3_PLAN.md`. It needs your approval of the decisions in its
§9 before implementation starts.

## 1. Summary

**Done and verified on your machine (Goo Engine 4.4.3, Windows, Direct3D 11)**

- **Fuzion SDK fork (D2).** A builder makes a version-controlled copy of an
  installed ArmorySDK-2026-2:
  - it proves the original was not changed during the copy
  - it applies the Fuzion patch series as git commits (five patches)
  - it installs the Fuzion extension package
  - it can verify the copy later

  14,180 files of your original SDK unchanged (`sdk.original_unchanged`).
- **C1 and C2 (D6).** Both reproduce automatically on stock Armory and are
  fixed in the Fuzion SDK, on Goo Engine 4.4.3 and on bpy 4.4.0 and 4.5.17.
- **C10.** With "Binary Scene Data" off, stock Iron cannot load scene data in
  Krom or HTML5. Patch 0004 converts JSON data into the typed arrays the
  binary loader produces.
  - In Krom: stock reproduces the crash in every JSON phase; every Fuzion
    JSON build starts and passes.
  - Iron's own loaders, compiled from each SDK, read every exported file,
    JSON and ArmPack, plus truncated and malformed irradiance cases.
- **C12.** Patch 0005 restores the scene frame after an armature's actions
  are baked. Reproduced on stock (a box authored at z = 4 exported at
  z = 0.94) and fixed in every gameplay phase; `physics_fall` passes in Krom.
- **Gameplay in Krom** in `gameplay_forward`, `gameplay_deferred` and
  `gameplay_binary` (§6): every check passes.
- **World irradiance in the running game.** Iron's loaded coefficients equal
  the 27 exported spherical-harmonic coefficients, from JSON and ArmPack.
- **Extension architecture and the first NPR node (Twirl).**
  - Fuzion translates Goo's `ShaderNodeTwirl`; stock rejects it.
  - The Krom capture, the Goo render and the analytic reference are
    pixel-identical (§5).
- **No regression.** Every generated file is byte-identical between stock and
  Fuzion except the files a fix is meant to change (§8).
- **Test infrastructure.** H1 and H2 are fixed; every Krom run reports how it
  ended, and the headless runner models Direct3D 11's padded row copies.
- **Goo render reference.** Blender's render dithering explained the earlier
  mismatch; the reference render turns it off.
- **Where `iron.data.Probe` lives.** `class Probe` is a second class in
  `<SDK>\armory\Sources\iron\data\WorldData.hx`, so there is no `Probe.hx`.
  Every compiled build records which Iron source Haxe used.

**Outstanding**

- **C13** (stock Kha/Kinc): on Direct3D 11, `Image.getPixels()` on a render
  target overruns its buffer whenever `width × 4` is not a multiple of your
  driver's 128-byte row pitch. Affects the logic nodes Get Image Color, Write
  Image and Draw To Image. Not fixed in the SDK (§9).
- The gameplay items listed above as not covered.
- The C1 fix seen in Goo's actual UI (the panel's draw code is verified to
  run without the error, but nobody has looked at the panel).

**Automated tests here** (Linux, no GPU, headless): Blender 4.4.0 gives
193 passed, 0 failed, 3 skipped, 33 XFAIL; Blender 4.5.17 gives 190 passed,
0 failed, 6 skipped, 33 XFAIL (§8).

## 2. Required deliverables

| Deliverable | Status | Where |
|---|---|---|
| A working desktop game build | **Done**: compiles and runs in Krom on Windows (Direct3D 11), every gameplay check passing, clean exit | `test-results/goo-4.4.3-windows-round4/` |
| Compatibility patches and source diffs | **Done** (C1, C2, extension hook, C10, C12) | `sdk/patches/0001…0005`, `sdk/README.md` |
| Automated test results | **Done**: Windows with Goo 4.4.3 (265 passed, 0 failed), and headless here on 4.4.0 and 4.5.17 | `docs/phase2/test-results/` |
| A verified asset and animation pipeline | **Done for the test scene**: meshes, materials, armature, skinning, object and bone actions, slotted actions and object placement, exported by Goo 4.4.3 and checked in Krom | §7 |
| A basic NPR node working in the game renderer | **Done**: Twirl, pixel-identical to Goo's render in Krom | §5 |
| A revised compatibility matrix | **Done** (C1–C13, H1, H2) | `docs/phase2/COMPATIBILITY_MATRIX.md` |
| Remaining blockers and next steps | **Done** | §9, §11 |

## 3. Immediate priorities

| # | Priority | Status |
|---|---|---|
| 1 | Verify the actual Goo Engine 4.4.3 and ArmorySDK-2026-2 installations | **Done on your machine.** |
| 2 | Confirm the complete Kha toolchain | **Done on your machine.** khamake, Haxe and krafix compiled all eight Krom builds. |
| 3 | Compile and launch a Krom test scene | **Done on your machine**: all four Fuzion phases start, draw and quit cleanly. |
| 4 | Verify traits, logic nodes, movement, input, physics, skeletal animation | **Done in Krom on your machine**, in three gameplay phases. |
| 5 | Reproduce and fix the compatibility bugs | **Done**: C1, C2, C10 and C12 reproduced on stock and fixed in Fuzion, verified on your machine. C13 confirmed; outstanding. |
| 6 | Automated regression tests and Goo-vs-Armory comparisons | **Done.** Goo render, Krom capture and analytic reference compared on your machine. |
| 7 | One simple custom shader node to validate the extension architecture | **Done**: Twirl, exact parity in Krom. |

## 4. What was built

```
sdk/
  BASE.json                upstream 26.02 identity + sha256 of every file the patches touch
  patches/0001-…C1.patch   props_ui.py: icon gate < (4, 4, 0)
  patches/0002-…C2.patch   exporter.py: choose an action slot when baking; restore afterwards
  patches/0003-…hook.patch node_meta.py + cycles.py: EXTENSION_NODES, loads fuzion_armory
  patches/0004-…C10.patch  Iron Data.hx + WorldData.hx: JSON scene data into typed arrays
  patches/0005-…C12.patch  exporter.py: restore the scene frame after baking bone actions
engine/
  fuzion_armory/           exporter extension (installed as armory/blender/fuzion_armory)
    nodes/twirl.py         Twirl parser
    glsl/fz_twirl.glsl     runtime GLSL emitted into materials (provenance-tracked)
  haxe/FuzionProbe.hx      test-only trait; inert unless Krom gets --fuzion-* arguments
tools/
  sdk/make_fuzion_sdk.py   build / --stock / --verify / --update-extension
  sdk/check_toolchain.py   read-only toolchain completeness check
  sdk/which_iron.py        read-only: which Iron source a Krom build compiled
  sdk/fuzion_profile.py    separate Goo Engine profile using the Fuzion SDK
  baseline/                harness (export, optional --compile/--run/--headless), wrapper,
                           summary, krom_runner.py (Krom run, exceptions, classpaths),
                           armpack_read.py, export_check.py (every referenced file exists)
  tests/run_tests.py       stock-vs-Fuzion regression and parity runner
  tests/unit_tests.py      tests that need neither Blender nor an SDK
  tests/glsl_exec_check.py draws Armory-generated shaders with OpenGL 4.5
  tests/iron_loader/       compiles Iron's own loaders from an SDK, runs them under Node.js
  tests/headless_krom/     runs a compiled krom.js under Node.js with a stand-in Krom
  parity/                  image metrics (OKLab ΔE, SSIM), analytic references, Goo renders
```

Design points:

- **The original installations are never modified.**
  - The fork builder only reads the source SDK. It compares file lists,
    sizes and modification times before and after the copy.
  - The test runner snapshots the original SDK around the whole run
    (`sdk.original_unchanged`).
  - It also checks that the Fuzion and stock copies have no changed tracked
    files afterwards.
  - Blender always runs with isolated profiles.
- **Patches are small and upstream-shaped.** The five patches change 6 files:
  +215/−13 lines in total, mostly the C2 slot logic, the hook and the C10
  field table. Every touched file's
  upstream hash is pinned, so a patch that would apply to a different SDK
  version is reported.
- **Node support lives outside Armory.** Adding a Goo node means:
  - add a `NodeSpec` to `engine/fuzion_armory/nodes/__init__.py`
  - add a parser
  - add a provenance-tracked GLSL file

  The hook refuses to override nodes Armory already supports.

## 5. Extension architecture test: Twirl

**Path.** The chain runs as follows:

1. `cycles.py` sees `node.type == 'TWIRL'`.
2. `node_meta.is_extension_node` routes it to `fuzion_armory.nodes.twirl.parse_twirl`.
3. The parser emits `fz_twirl(uv, center, amount)`.
4. It adds the function to the material shader once (Armory de-duplicates by
   signature).
5. The material compiles into the normal forward mesh pass.

**Results**

| Check | Result |
|---|---|
| Export, Fuzion SDK (4.4.0, 4.5.17) | Translated; `fz_twirl` defined once and called once in `NPR_Twirl_Mat_mesh.frag.glsl`. No warnings. |
| Export, stock SDK | Rejected ("material node type … not supported"), as expected |
| Generated vertex + fragment shader, exported mesh and camera, drawn with OpenGL 4.5 (llvmpipe) vs analytic reference | 100% identical pixels (ΔE_OK 0, SSIM 1.0) |
| Goo Engine's `node_twirl` + Blender's `node_tex_checker` GLSL (from the Goo source, run in memory) vs Fuzion's shader, same GPU | 100% identical pixels |
| Stock export of the same scene vs reference (sensitivity) | 50% of pixels differ, so the test catches a missing node |
| Maths: `fz_twirl` (rotation form) vs Goo's polar form | Max difference < 1e-9 over 200,000 random points, amounts −100…100 |
| **Your machine:** export of the real Goo Engine 4.4.3 node, Fuzion / stock | Translated / rejected |
| **Your machine:** Krom capture (Direct3D 11, 512×512) vs analytic reference | **100% identical pixels** (ΔE_OK 0, SSIM 1.0) |
| **Your machine:** Goo Engine 4.4.3 render vs analytic reference | **100% identical pixels** |
| **Your machine:** Krom capture vs Goo Engine 4.4.3 render | **100% identical pixels** |
| **Your machine:** frame time in Krom | mean 16.66 ms, p95 18.91 ms (vsync-limited) |

Images: `docs/phase2/test-results/parity/`:

- `twirl_analytic.png`
- `twirl_glsl_fuzion.png`
- `twirl_glsl_goo_nodes.png`
- `twirl_glsl_stock.png`

**Conclusion.** Twirl is **implemented**: the full chain from Goo's node to
Armory's runtime renderer, through Iron's render path on Direct3D 11,
reproduces Goo's render exactly.

**Limits of this evidence**

- The test is unlit and black and white, so any wrong pixel shows fully, but
  it does not exercise colour management or lighting.
- HTML5 (secondary, D4) is not tested.
- The frame time is vsync-limited and shows no rendering cost.

## 6. Gameplay checks (runtime probe)

The harness's AV TEST-style scene contains:

- a rigged character with three actions, one of them shared from another rig
- a crate with an object action and the bundled `SimpleRotateObject` trait
- a ground plane and a falling rigid body
- a bullet template
- a speaker
- a logic tree
- a second scene with its own camera

`FuzionProbe` drives the game in Krom by injecting input through Iron's own
listeners. It checks:

| Check | What it proves |
|---|---|
| `traits_keyboard` | A Haxe trait reacts to keyboard input (R rotates the crate) |
| `character_movement` | Keyboard → logic node → Translate Object moves the rig |
| `object_animation` | Object actions play |
| `skeletal_animation` | Logic node Play Action drives bone matrices on the skinned mesh |
| `physics_fall` | A rigid body falls and comes to rest on a collider |
| `logic_keyboard_spawn` | Keyboard → Spawn Object |
| `logic_gamepad_impulse` | Gamepad → Apply Impulse moves a rigid body |
| On Init and mouse | Logic node print lines, copied by the probe to `probe.json.log` |
| Scene transition | N → Set Scene; the probe instance in Level2 reports and quits Krom |
| Frame capture and frame times | Render-target capture (PPM) and mean, p50, p95 and max frame time |

At export level, the generated logic Haxe has the expected nodes and values,
the traits and rigid bodies are attached, and both scenes are exported.

- **Headless, here:** every check above except the frame capture passes in
  all three gameplay phases on the Fuzion SDK, on Blender 4.4.0 and 4.5.17.
  The probe recorded, for example, the box falling from z = 3.75 to rest at
  0.58 and the gamepad impulse lifting it to 2.87.
- **Physics check made stricter.** `physics_fall` now requires the box to
  fall from its *authored* height (4.0). That is how it caught C12 on stock,
  where the box is exported at 0.94.
- **Krom on your machine (fourth run):** every check above passes in all
  three gameplay phases on the Fuzion SDK, and each run quits by itself with
  exit code 0. On stock, `gameplay_binary` passes every check except
  `physics_fall` (C12); the stock JSON phases crash with C10, as expected.
- The probe writes a progress file as it goes, so a run that ends early
  still reports the checks it made and how it ended.
- **Probe log.** The probe also reports the world irradiance Iron loaded, and
  now writes every line the game logs to its log file.

## 7. Asset and animation pipeline

**Verified at export, on both Blender versions**

- Meshes, materials, armature, skin weights, object actions and bone actions
  export correctly.
- Baked bone actions have their authored peak angles: Idle 0.3, Attack 1.2,
  Shared Dodge −0.9 rad.
- Objects exported after the animated rig keep their scene positions (C12
  fixed; stock moves them to the rig's last baked frame).
- Every file the exported scenes refer to exists (`references_complete`).
- In the compiled game (headless), the skinned character animates, the crate's
  object action plays and the rigid bodies simulate.

**Workflow for AV TEST** (detail in `sdk/README.md`):

1. Make the Fuzion SDK from your installation with `make_fuzion_sdk.py`.
2. Start Goo Engine through `fuzion_profile.py`. This gives a separate
   profile, `ARMSDK` pointing at the Fuzion SDK, and leaves your normal
   profile and AV TEST untouched.
3. Open a *copy* or a separate git branch of AV TEST in that profile (engineering requirement 12:
   the stable AV TEST branch stays on the original SDK).
4. Goo materials whose nodes Fuzion supports export directly. Unsupported
   nodes are still reported by Armory as "not supported"; nothing is
   silently dropped.

## 8. Test results

**Your Windows runs**

- First run (13 December, commit `c5245ed`): 35 passed, 28 failed,
  8 skipped. Cause: C10 and the env-map JPEG comments
  (`RUNTIME_FAILURE_ANALYSIS.md`).
- Second run (13 December, commit `aa54109`): 82 passed, 31 failed,
  1 skipped, 17 XFAIL; 24 failures on the Fuzion SDK. Cause: the harness
  defect H1, Node.js 10 in the loader test, and dithering in the Goo render
  (`RUNTIME_ANALYSIS_ROUND3.md`). C10 is fixed in the one build that started
  (Twirl), and the env-map comparison passes.
- Third run (13 December, commit `d448c46`): 201 passed, 14 failed,
  3 skipped, 38 XFAIL; 10 failures on the Fuzion SDK, 4 on stock
  `gameplay_binary`. Every Fuzion build started without a script exception
  and the gameplay builds captured a frame. Cause of the failures: the probe's
  4×4 read-back self-test (H2, C13; `RUNTIME_ANALYSIS_ROUND4.md`).
- **Fourth run** (13 December; round-4 test code `bb5e81b`, merged into `main` as `9aec513`; `FuzionSDK-c12`):
  **265 passed, 0 failed**, 1 skipped, 70 XFAIL, 4 informational. Files:
  `test-results/goo-4.4.3-windows-round4/`.

  | Group | Result |
  |---|---|
  | Unit tests | 41 pass (numpy and Node.js tests included) |
  | SDK identity, integrity, Iron source compiled, original unchanged | 7 pass |
  | Export, every referenced file present (5 phases × 2 SDKs) | 20 pass |
  | C1, C2, C12 reproduced on stock / fixed (3 gameplay phases each) | 9 / 9 pass |
  | C10: Iron loader (irradiance cases, scene files, field table) | 14 pass + 3 XFAIL (stock JSON files) |
  | C10 in Krom: stock crash reproduced / Fuzion JSON builds start / fix compiled in | 4 / 3 / 2 pass |
  | Byte-identical output vs stock, material coverage | 6 pass |
  | Twirl translated / rejected; image parity (Krom, Goo render, analytic) | 2 pass; 3 pass (1 skipped: `moderngl`) |
  | Headless runs, Fuzion / stock | 53 pass / 21 pass + 32 XFAIL (C10, C12) |
  | **Krom runs, Fuzion (4 phases)** | **53 pass** |
  | Krom runs, stock | 18 pass + 35 XFAIL (C10 in the JSON phases, C12 physics) |
  | Frame times | 4 informational |

**This container** (current code). Full tables are in
`docs/phase2/test-results/blender-4.4.0/RESULTS.md` and
`docs/phase2/test-results/blender-4.5.17-LTS/RESULTS.md`, with `junit.xml`
and `results.json` alongside.

| Group | 4.4.0 | 4.5.17 |
|---|---|---|
| Unit (41) | 41 pass | 41 pass |
| SDK identity and integrity (5) | 5 pass | 5 pass |
| Which Iron source each SDK compiled / C10 fix present in `krom.js` | 2 / 2 pass | 2 / 2 pass |
| Export, and every referenced file present (5 phases × 2 SDKs) | 10 + 10 pass | 10 + 10 pass |
| C1 reproduced on stock / fixed (3 gameplay phases) | 3 / 3 pass | 3 skipped (not applicable) / 3 pass |
| C2 reproduced on stock / fixed | 3 / 3 pass | 3 / 3 pass |
| C12 reproduced on stock / fixed | 3 / 3 pass | 3 / 3 pass |
| C10 Iron loader, Fuzion: irradiance cases / scene files per phase / field table | 7 / 4 / 1 pass | 7 / 4 / 1 pass |
| C10 Iron loader, stock: crash reproduced / ArmPack irradiance / binary scene files / JSON scene files | pass / pass / pass / 3 XFAIL | pass / pass / pass / 3 XFAIL |
| Byte-identical output vs stock (5 phases; C2 action file and C12 transforms excepted) | 5 pass | 5 pass |
| Material coverage (no node lost support) | pass | pass |
| Twirl translated (Fuzion) / rejected (stock) | pass / pass | pass / pass |
| GLSL parity (4 comparisons) | 4 pass | 4 pass |
| khamake compile (4 phases × 2 SDKs; stand-in shader tools) | 8 pass | 8 pass |
| Headless, Fuzion: start, no exception, no missing file, draws, pixel reads fit (C13), gameplay checks (4 phases) | 50 pass | 50 pass |
| Headless, stock: `gameplay_binary` / JSON phases | 14 pass + physics XFAIL (C12) / 6 pass + 29 XFAIL (C10; the probe checks a crashed run never reached are now listed) | same |
| Krom parity, Goo render parity, Krom runtime | skipped (your machine) | skipped (your machine) |
| **Total** | **193 pass, 0 fail, 3 skip, 33 XFAIL** | **190 pass, 0 fail, 6 skip, 33 XFAIL** |

Environment for these runs:

- Linux container, no GPU
- world probes off (`--skip-world-probes`), because the source checkout has
  no `kraffiti`; the irradiance tests use your exported coefficients instead
- SDK: armory_legacy tag 26.02 (`36cb9e3e`), the same version as
  ArmorySDK-2026-2, used for both the stock copy and the Fuzion copy
- compile and Iron loader test: Kha `32a9716b` sources with its khamake,
  Haxe 4.2.5 and Node.js 10.13.0 (the version your SDK ships). The shader and
  image tools were copy-only stand-ins, so these builds cannot render; your
  machine uses the SDK's own tools.

## 9. Remaining blockers

| Blocker | Effect | Resolution |
|---|---|---|
| **C13** (outstanding): `Image.getPixels()` on a render target overruns its buffer on Direct3D 11 when `width × 4` is not a multiple of the driver's row pitch (128 bytes on your GPU; stock Kha/Kinc) | Crashes Krom later, with no script exception, in projects using Get Image Color, Write Image or Draw To Image. The Fuzion probe avoids it. | Recommended: Kha patch 0006 in the SDK fork (no native rebuild), with a headless regression test; see `RUNTIME_ANALYSIS_ROUND4.md` §5. Not needed for Phase 3, whose parity captures use the probe's safe read. Your decision on timing. |
| Your machine is not reachable from this session | Krom, the GPU and the Goo render can only run there | Each Phase 3 milestone ends with a Windows run, as in Phase 2 |
| The test scene lacks AI and navigation, HUD and UI, a character controller, audio playback and object removal | Those gameplay items are not yet tested | Add them in parallel with Phase 3 (`docs/phase3/PHASE3_PLAN.md` §8) |
| AV TEST has not been run on the Fuzion SDK | Phase 2 validated the harness scene, not the real project | Open a copy of AV TEST in the Fuzion profile and press Play; check C13 exposure (`WINDOWS_RETEST.md` §10) |
| C10 and C12 are still present upstream (armory_legacy `main`) | Anyone using stock Armory with JSON scene data, or with animated armatures and moving objects, hits them | Fixed in Fuzion. Offering patches 0004 and 0005 upstream is your decision. |
| AV TEST on the original SDK has C12 | Moving objects exported after an animated rig may start at the wrong position | Use the Fuzion SDK for AV TEST builds, or keep the stable branch aware of it (requirement 12) |
| No LICENSE file in the Fuzion repo | Packaging decisions are open | Your decision; see `docs/PROVENANCE.md` |

## 10. Reproducing the validation

`docs/phase2/WINDOWS_RETEST.md` is the procedure that produced the fourth
run. The same command reproduces it on any later checkout:

```powershell
py tools\tests\run_tests.py --blender $Goo --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk --work $Work --compile --run --headless --goo-render
```

If something fails, the per-phase logs are next to `RESULTS.md`:

- `fuzion/<phase>.log`
- `fuzion/<phase>/khamake.log`
- `fuzion/<phase>/krom.log` and `probe.json.log` (or `capture.ppm.log`)
- `fuzion/<phase>/probe.json.progress.json` (or `capture.ppm.progress.json`):
  how far the probe got
- `fuzion/<phase>/headless/report.json`
- `fuzion/<phase>/krom-cwd/stderr.txt` (Windows script exceptions)

## 11. Recommended next steps

1. **Approve the Phase 3 plan** (`docs/phase3/PHASE3_PLAN.md`), in particular
   its decisions in §9. Its first milestone is the lit-node infrastructure
   with Shader to RGB, then Shader Info, then Light Groups.
2. **Decide when to fix C13** (Kha patch 0006 recommended; a Kinc fix with our
   own Krom build would need your approval).
3. **Run AV TEST on the Fuzion SDK** (a copy, in the Fuzion profile) and check
   its C13 exposure.
4. Extend the gameplay scene with a navmesh and agent, a HUD, a character
   controller, audio playback and object removal, with probe checks for each.
   This can run alongside Phase 3.
