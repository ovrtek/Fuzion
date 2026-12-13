# Fuzion Engine — Phase 2 status (Fuzion 0.1 Foundation)

Status: **Phase 2 runs end to end here without a GPU. On your Windows machine
every Fuzion build now starts in real Krom; the gameplay checks there are still
to be confirmed.**

- **Your first run (13 December 2026)** confirmed every export, C1, C2, Twirl
  translation, all six Krom compiles, and that the original SDK was unchanged.
  Every Krom build then crashed with C10, which patch 0004 fixes.
- **Your second run** (Fuzion `aa54109`): the C10 fix took effect, but the
  gameplay builds hung and the Twirl frame was black. Both came from a defect
  in our test harness (H1). It also exposed **C12**, a stock exporter bug
  that patch 0005 fixes. Analysis: `RUNTIME_ANALYSIS_ROUND3.md`.
- **Your third run** (Fuzion `d448c46`, `FuzionSDK-c12`): 201 passed,
  10 Fuzion failures. All three gameplay builds started in Krom with no
  script exception and captured a non-black 1920×1080 frame. The mouse print,
  the Level2 switch and the world irradiance never arrived, and the Twirl
  build wrote no capture.
  - **All of these most likely share one cause, in our test probe (H2)**, not
    in Armory, Iron or the Fuzion patches. Round 3 added a 4×4 read-back
    self-test to the probe. On Direct3D 11 that read copies more bytes than
    Kha's buffer holds, corrupting Krom's memory, and Krom dies a moment
    later without a script exception.
  - The overrun itself is a stock Kha/Kinc defect, now recorded as **C13**.
    It also affects three stock Armory logic nodes. It is not fixed in the
    SDK yet; your next run measures whether your GPU triggers it.
  - No Armory gameplay code was changed. The probe no longer uses
    `getPixels()`, and the harness now reports how every Krom run ended.
  - Analysis: `RUNTIME_ANALYSIS_ROUND4.md`.
- **Here, without a GPU**, the headless runner now models Direct3D 11's padded
  row copy. Under it, last round's builds stop where your Windows runs did,
  and the new builds pass every check.
- **The Krom run must be repeated** on your machine with the same SDK
  (`FuzionSDK-c12`; no new patch): `WINDOWS_RETEST.md`.

Phase 3 does not start until that rerun passes.

## 1. Summary

**Done and verified**

- **Fuzion SDK fork (D2).** A builder makes a version-controlled copy of an
  installed ArmorySDK-2026-2:
  - it proves the original was not changed during the copy
  - it applies the Fuzion patch series as git commits (now five patches)
  - it installs the Fuzion extension package
  - it can verify the copy later

  Verified on your machine: 14,180 files of your original SDK unchanged.
- **C1 and C2 (D6).** Both reproduce automatically on stock Armory and are
  fixed in the Fuzion SDK. Verified on Goo Engine 4.4.3 on Windows, and on
  bpy 4.4.0 and 4.5.17 here.
- **C10** (found by your first run). With "Binary Scene Data" off, stock Iron
  cannot load scene data in Krom or HTML5. Patch 0004 converts JSON data into
  the typed arrays the binary loader produces.
  - Iron's own loaders, compiled from each SDK: stock reproduces your
    exception; Fuzion loads every exported file, from JSON and binary.
  - Headless: the stock JSON builds crash with C10 and the Fuzion builds
    start.
- **C12** (found by your second run). Patch 0005 restores the scene frame
  after an armature's actions are baked. Reproduced on stock (a box authored
  at z = 4 exported at z = 0.94) and fixed, in every gameplay phase, on both
  Blender versions.
- **H1, the harness defect.** Fixed. Every export is now checked for missing
  referenced files, and every headless run for missing files and for drawing.
- **H2, the probe defect** (found by your third run). Fixed. The probe reads
  render targets into buffers with room for any row padding, measures how
  many bytes Krom copies per row, and writes a progress file as it goes. The
  harness decodes Krom's exit code and lists every check, with how far the
  run got when a check was not reached.
- **C13** (found by your third run, stock Kha/Kinc). On Direct3D 11,
  `Image.getPixels()` on a render target can copy padded rows into a tight
  buffer. Identified from the source and reproduced under the headless model;
  confirmation on your GPU pending. Not fixed in the SDK yet (§9).
- **Goo render mismatch.** Blender's render dithering, measured: dither 1.0
  reproduces your numbers (20.61% vs 20.58% of pixels over threshold), and
  dither 0 gives an exact match. The reference render now turns it off.
- **Where `iron.data.Probe` lives.** `class Probe` is a second class in
  `<SDK>\armory\Sources\iron\data\WorldData.hx`, so there is no `Probe.hx`.
  Every compiled build records which Iron source Haxe used.
- **`env_World.jpg` regression failures.** Only Blender's per-run JPEG
  comments differ; the image data is identical. Your second run passed this
  test in all five phases.
- **Gameplay in the compiled game (headless).** In `gameplay_forward`,
  `gameplay_deferred` and `gameplay_binary` on the Fuzion SDK: traits, logic
  nodes (On Init, keyboard, mouse, gamepad), character movement, object and
  skeletal animation, rigid-body physics, spawning and the scene switch all
  pass, with no exception and no missing file.
- **Extension architecture and the first NPR node (Twirl).**
  - Fuzion translates Goo's `ShaderNodeTwirl`; stock rejects it. Verified
    with Goo Engine 4.4.3 on your machine.
  - The generated shaders draw the same 512×512 image as an analytic
    reference and as Goo's own node GLSL (software GPU here).
  - The compiled Twirl game starts and draws (headless).
- **Automated tests here:** Blender 4.4.0 gives 193 passed, 0 failed,
  3 skipped, 33 XFAIL; Blender 4.5.17 gives
  190 passed, 0 failed, 6 skipped, 33 XFAIL. XFAIL means the stock copy shows C10 or C12, as expected (§8).

**Verified on your machine in the third run**

- All three Fuzion gameplay builds start in Krom on Direct3D 11, run without
  a script exception, and capture a non-black 1920×1080 frame.

**Not verified yet (needs your rerun)**

- The gameplay checks in the real Krom (the third run ended before them),
  with real input timing.
- The Twirl capture against the analytic image and the Goo render.
- Whether your GPU pads render-target rows (C13).
- The world irradiance in the running game (needs world probes, which only
  your machine bakes).
- The C1 fix seen in Goo's actual UI.

## 2. Required deliverables

| Deliverable | Status | Where |
|---|---|---|
| A working desktop game build | **Compiles and starts in Krom on Windows, drawing a frame; runs headless here with every gameplay check passing; Krom gameplay checks pending** | `WINDOWS_RETEST.md` |
| Compatibility patches and source diffs | **Done** (C1, C2, extension hook, C10, C12) | `sdk/patches/0001…0005`, `sdk/README.md` |
| Automated test results | **Done here**, including headless runs; Windows runtime pending | `docs/phase2/test-results/` |
| A verified asset and animation pipeline | **Verified at export on Goo Engine 4.4.3 and in the compiled game headless** (meshes, materials, armature, skinning, object and bone actions, slotted actions, object placement); Krom pending | §7 |
| A basic NPR node working in the game renderer | **Exported by Goo 4.4.3, shader-verified, and drawn by the compiled game headless**; the image in Krom pending | §5, `test-results/parity/` |
| A revised compatibility matrix | **Done** (C10–C13, H1, H2) | `docs/phase2/COMPATIBILITY_MATRIX.md` |
| Remaining blockers and next steps | **Done** | §9, §11 |

## 3. Immediate priorities

| # | Priority | Status |
|---|---|---|
| 1 | Verify the actual Goo Engine 4.4.3 and ArmorySDK-2026-2 installations | **Done on your machine.** |
| 2 | Confirm the complete Kha toolchain | **Done on your machine.** khamake, Haxe and krafix compiled all eight Krom builds of your second run. |
| 3 | Compile and launch a Krom test scene | **Done on your machine** (third run): the gameplay builds start and draw. The runs then ended early (H2, fixed); the Twirl capture is pending. |
| 4 | Verify traits, logic nodes, movement, input, physics, skeletal animation | **Pass in the compiled game headless.** In Krom the third run ended before the checks (H2); rerun pending. |
| 5 | Reproduce and fix the compatibility bugs | **Done**: C1, C2 verified on your machine; C10 and C12 reproduced and fixed (C10 confirmed in Krom). C13 identified; fix after your measurement. |
| 6 | Automated regression tests and Goo-vs-Armory comparisons | **Done.** The Goo render comparison ran on your machine; its mismatch is dithering, fixed. |
| 7 | One simple custom shader node to validate the extension architecture | **Done** at export and shader level (Twirl); drawn headless. Krom image pending. |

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

Images: `docs/phase2/test-results/parity/`:

- `twirl_analytic.png`
- `twirl_glsl_fuzion.png`
- `twirl_glsl_goo_nodes.png`
- `twirl_glsl_stock.png`

**Limits of this evidence**

- On your machine the Twirl build compiled with krafix for Direct3D 11. In
  your second run it drew nothing (H1). In your third run it started with no
  script exception, but Krom died before writing the capture (H2, §8). Here
  the fixed build draws (headless); the image itself needs Krom.
- The images above come from Mesa's GLSL compiler. Iron's render path
  (lbuffer and compositor pass) was not involved.
- Here the export used a Python stand-in node with Goo's sockets. On your
  machine the real Goo Engine 4.4.3 node was exported (`npr.twirl.fuzion_translates`).
- That is why the matrix lists Twirl as **Partially implemented**.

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
- **Krom on your machine:** in your third run the gameplay builds started
  and captured a frame at game time 1.0 s, then ended before the mouse step
  at 2.1 s (H2). The progress file added this round records each check as
  soon as it is made, so a run that ends early still reports what it did.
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
3. Open a *copy* or a separate git branch of AV TEST in that profile (D12:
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
| The Krom gameplay checks have not run to completion yet | Input, physics, animation and the scene switch in Krom, and the Twirl image, are unverified, and Phase 3 is gated | Rerun with the probe fix (H2): `WINDOWS_RETEST.md` |
| C13: `Image.getPixels()` on a render target can overrun its buffer on Direct3D 11 (stock Kha/Kinc) | Crashes Krom later, with no script exception, in projects using Get Image Color, Write Image or Draw To Image | Your next run measures your GPU's row size. If it pads, I recommend Kha patch 0006 (no native rebuild); see `RUNTIME_ANALYSIS_ROUND4.md` §5 |
| Your machine is not reachable from this session | Krom, the GPU and the Goo render can only run there | Run the retest and send the files listed in its step 9 |
| The test scene lacks AI and navigation, HUD and UI, a character controller, audio playback and object removal | Those gameplay items are not yet tested | Add them after the first successful Krom run, so that run stays minimal |
| C10 and C12 are still present upstream (armory_legacy `main`) | Anyone using stock Armory with JSON scene data, or with animated armatures and moving objects, hits them | Fixed in Fuzion. Offering patches 0004 and 0005 upstream is your decision. |
| AV TEST on the original SDK has C12 | Moving objects exported after an animated rig may start at the wrong position | Check a copy in the Fuzion profile (`WINDOWS_RETEST.md` §10) |
| No LICENSE file in the Fuzion repo | Packaging decisions are open | Your decision; see `docs/PROVENANCE.md` |

## 10. What to run on your machine

Follow `docs/phase2/WINDOWS_RETEST.md`. In short:

1. Update the checkout (merge this round into `main`).
2. Reuse `C:\Fuzion\FuzionSDK-c12` (the patch series did not change) and
   verify it.
3. Run `run_tests.py` with `--compile --run --headless --goo-render`, and
   note what the Krom windows show.
4. Check that "Failures on the Fuzion SDK" is 0, that no `stderr.txt` exists
   under `fuzion\`, and that no log says "Could not load".
5. Read the row sizes in the capture's `.diag.json` (C13).
6. Send `RESULTS.md`, `results.json`, `junit.xml`, the Twirl capture and the
   diag files.

If something fails, the per-phase logs are next to `RESULTS.md`:

- `fuzion/<phase>.log`
- `fuzion/<phase>/khamake.log`
- `fuzion/<phase>/krom.log` and `probe.json.log` (or `capture.ppm.log`)
- `fuzion/<phase>/probe.json.progress.json` (or `capture.ppm.progress.json`):
  how far the probe got
- `fuzion/<phase>/headless/report.json`
- `fuzion/<phase>/krom-cwd/stderr.txt` (Windows script exceptions)

## 11. Recommended next steps

1. **Run the Windows retest and fix whatever the real Krom run reveals**,
   reviewing each new problem on its own. Candidates: input timing and the
   Krom-vs-analytic image comparison.

   This gates Phase 3 under your constraint.
2. **Decide on C13** once the measurement is in: Kha patch 0006
   (recommended), a Kinc fix with our own Krom build (needs your approval), or
   documentation only if AV TEST does not read render-target pixels.
3. Extend the gameplay scene with:
   - a navmesh and agent
   - an Armory2D or Zui HUD
   - a character controller
   - audio playback
   - object removal

   Then add probe checks for each. They can be verified headless first.
4. Add the automatic Standard view transform → tonemap Off mapping (C9). Every
   lit parity scene needs it.
5. Start Phase 3 (Fuzion 0.2 NPR lighting) with the lit-node infrastructure,
   in a forward pass in deferred projects too (D1). Order:
   - Half-Lambert and Diffuse Shading
   - Cast Shadows
   - Light Groups
   - Shadow ID and Self Shadows

   Each feature gets a reference scene, a skinned variant and a parity test
   in the same framework.
