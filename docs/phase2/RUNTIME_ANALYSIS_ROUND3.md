# Phase 2, round 3: the gameplay hang, the black Twirl frame and C12

This analyses your second Windows run (13 December 2026, 06:55 UTC, Fuzion
commit `aa54109`, Goo Engine 4.4.3, SDK `C:\Fuzion\FuzionSDK-c10-new`):
82 passed, 31 failed (24 on the Fuzion SDK, 7 on the stock copy),
1 skipped, 17 XFAIL.

**Status**

- **The gameplay hang was a defect in our test harness**, not in Armory, not
  in Fuzion, and not in your AV TEST setup (§2). It also caused the black
  Twirl frame (§3). Both are fixed, and the harness now checks for this kind
  of defect.
- **The run also exposed a real stock Armory exporter bug, C12** (§4). Objects
  exported after an animated armature are written at the wrong frame. It is
  fixed in the Fuzion SDK by patch 0005.
- **The Goo render mismatch is Blender's render dithering** (§5). The fix is in
  the reference-render script.
- **The Iron loader test** used a JavaScript name that your SDK's Node.js 10.13
  does not have (§6). Fixed.
- **Verified here without a GPU**: a new headless runner runs the compiled
  `krom.js` under Node.js (§7). With the fixes, every gameplay check passes on
  the Fuzion SDK in all three gameplay phases, on Blender 4.4.0 and 4.5.17.
- **Still needs your machine**: the real Krom run on Direct3D 11, the frame
  capture, and the Goo render. Phase 3 still waits for that run
  (`WINDOWS_RETEST.md`).

## 1. What each failure was

| Your result | Count | Cause | Status |
|---|---|---|---|
| `runtime.fuzion.gameplay_{forward,deferred,binary}.*` and `runtime.stock.gameplay_binary.*`: Krom timed out after 120 s with no probe output and no exception | 24 (4 × 6) | **H1, harness defect.** The harness's export deleted the materials' shader data and the world shaders after writing them. Iron then waits forever for files that are not there (§2). | Fixed in the harness. New checks: `export.*.references_complete`, `headless.*` |
| `c10.fixed.gameplay_forward`, `c10.fixed.gameplay_deferred` | 2 | These need a started game, so H1 blocked them | Will run in the rerun |
| `parity.twirl.krom_vs_analytic`, `parity.twirl.krom_vs_goo_render` | 2 | The capture was all black. **Also H1**: the world shaders were missing, so Iron never drew a frame (§3) | Fixed with H1. New checks: `headless.*.the_render_path_draws`; the capture check now fails on a uniform frame |
| `parity.twirl.goo_render_vs_analytic` (20.58% of pixels over threshold) | 1 | Blender's render dithering (§5) | Dither off in the reference render |
| `c10.loader.fuzion`, `c10.loader.stock`: `run_failed` at `krom_stub.js:23` | 2 | `globalThis` does not exist in your SDK's Node.js v10.13 (§6) | Fixed; tested with Node.js 10.13.0 and 8.9.3 |
| `parity.twirl.glsl_fuzion_vs_analytic` skipped | — | `moderngl` not installed | Optional |

24 Fuzion failures: 18 runtime, 2 `c10.fixed`, 1 `c10.loader.fuzion` and
3 parity. 7 stock failures: 6 runtime on `gameplay_binary` and
`c10.loader.stock`. None of them is a defect in the Fuzion SDK's runtime code.

## 2. H1: the harness lost the exported shaders

**What happened.** Armory has a property update that empties
`build_<project>\compiled\Shaders` when the bone count changes, so that shaders
recompile. Armory's own Play, Build and Publish buttons switch that off for the
duration of a build. The harness calls Armory's export function directly and
did not switch it off.

The chain, in the stock 26.02 sources:

1. `props_renderpath.py:640`: `arm_skin_max_bones` has
   `update=assets.invalidate_shader_cache`.
2. `assets.py:133-146`: `invalidate_shader_cache` deletes `compiled/Shaders`
   (and the `krom-resources` folders), unless `assets.invalidate_enabled` is
   `False`.
3. `exporter.py:2652-2657`: every scene export sets
   `rpdat.arm_skin_max_bones = max_bones` when "Auto Bones" is on (the
   default). Blender runs the update on every assignment, even when the value
   does not change.
4. `props_ui.py:1252/1313/1361`: `ArmoryPlayButton`,
   `ArmoryBuildProjectButton` and `ArmoryPublishProjectButton` set
   `assets.invalidate_enabled = False` around the build. The harness's
   `armory_export()` called `make.export_data()` without it.

Recorded here with a Python audit hook on file deletions, two deletions happen
per gameplay export:

- **Scene `AVTest`:** the deletion removes `World_World.vert.glsl` and
  `.frag.glsl`, which `make_world.build()` had already written.
- **Scene `Level2`:** the second deletion removes everything `AVTest` wrote:
  `Ground_Mat_data.json`, `AV_Frame_Mat_armskin_data.json`,
  `Crate_Mat_data.json`, `Bullet_Mat_data.json`, `PhysBox_Mat_data.json` and
  their GLSL.

**Why the game hung without an error.**

- Iron loads a material's shader data with `Data.getBlob`.
- When the file is missing, Kha's loader reports it only with a trace
  (`url : Ground_Mat_data.json, error : Could not load blob(s)`), and the
  load's callback never runs.
- The scene therefore never finishes loading. Objects, and their traits, are
  created only after loading completes. The probe trait sits on the camera,
  so it never started and wrote nothing.
- On Windows that trace goes to Krom's console, which a redirected log does
  not capture (C11), so nothing visible remained.

**Why it hit all four builds.** It is in the harness's export step, so it
affected stock and Fuzion alike. The stock `gameplay_forward` and
`gameplay_deferred` builds crashed earlier, on C10, while loading the world;
that is why only the stock `gameplay_binary` build showed the hang.

**Why earlier runs did not show it.** Before your Windows runs, no game build
had been compiled and started; only the export and Iron's loaders were tested.

**Why AV TEST is not affected.** Building or playing from Goo Engine's UI goes
through Armory's buttons, which disable the invalidation.

**The fix** (`tools/baseline/fuzion_baseline.py`, `armory_export()`): the
harness now sets `assets.invalidate_enabled = False` around
`make.export_data()`, as Armory's buttons do, and restores it afterwards.

**New checks, so this class of defect is caught before Krom runs:**

- `export.<side>.<phase>.references_complete`
  (`tools/baseline/export_check.py`): every file the exported scenes refer to
  must exist. That covers meshes, bone and object actions, material shader
  data, every shader each shader-data file names, and world-probe files. On
  the builds of the earlier runs it reports exactly the seven missing files
  above. On the new builds every reference is present (62 to 66 per
  gameplay phase, 600 in `materials`).
- `headless.<side>.<phase>.every_file_the_game_requested_exists`: the
  headless run (§7) lists every file the game asks for.
- When the real Krom run does not start, the failure detail now names the
  files Kha could not load, or the last lines the game logged.

## 3. The black Twirl frame

The Twirl scene has only one scene, so only the first deletion of §2 hit it:
its material survived and the game started. The world shaders
(`World_World.*.d3d11`) were gone.

Iron draws nothing until every shader it has started loading has arrived:

- `RenderPath.hx:49`: `ready` is `loading == 0`.
- `RenderPath.hx:124`: `renderFrame` returns at once while not ready.
- `RenderPath.hx:567-589`: `loadShader` increments `loading` and decrements
  it in the load callback.
- `Scene.hx:236`: the scene starts loading
  `shader_datas/World_World/World_World`.

The world shader's load never completed, so no frame was ever drawn, and the
probe captured an empty, black frame. That is why `krom_vs_analytic` showed
exactly 50% identical pixels: the black half of the checker.

**Evidence here** (headless, counting the game's draw calls):

- The old Twirl build issued 0 draw calls in 242 frames and requested the two
  missing world shaders.
- The fixed build issued 744 indexed draws in 242 frames; the gameplay builds
  11,541 to 12,517 in 238.

**New checks:**

- `headless.<side>.<phase>.the_render_path_draws_draw_calls_issued` fails if
  no draw call is made.
- `runtime.<side>.<phase>.frame_captured` now fails when the captured frame
  is a single colour. The detail gives the frame's min, max and mean, and a
  render-target read-back self-test (`capture.ppm.diag.json`).

  > **Correction (round 4).** This self-test read a 4×4 render target with
  > `getPixels()`. On Direct3D 11 that read overruns its buffer when the
  > driver pads rows (C13), and it most likely caused the early ends of your
  > third run (H2). It has been replaced; see `RUNTIME_ANALYSIS_ROUND4.md`.
- The probe retries a uniform capture up to six times, 0.25 s apart, before
  saving it.

Whether the Krom capture then matches the analytic image on Direct3D 11 is
for the rerun to show.

## 4. C12: objects exported at the last baked animation frame

**A stock Armory exporter bug.** It is independent of the harness, and it
affects scenes with animated armatures, AV TEST included.

- `ArmoryExporter.write_bone_matrices()` (`exporter.py:603`) bakes each bone
  action by calling `scene.frame_set(i)` for every frame.
- `execute()` saves the scene frame at the start (`exporter.py:2619`) and
  restores it only after the whole scene is written (`exporter.py:2790`).
- Every object exported after an armature is therefore written at the last
  frame of the last baked action, instead of the scene's current frame.

**Effect on the test scene.**

| Object | Authored position | Stock export | Fuzion export |
|---|---|---|---|
| `PhysBox` (rigid body) | z = 4.0 | z = 0.9425 (Blender's rigid-body simulation at that frame) | z = 4.0 |
| `Crate` (object action) | z = 3.0 | z = 3.7253 (its action at that frame) | z = 3.0 |

In the game, stock's box starts almost on the ground and never visibly falls.
The probe's physics check now compares with the authored height, so it fails
on stock.

**In AV TEST.** Objects exported after an animated rig carry its last baked
frame when they are animated, simulated, constrained or driven. Static objects
are unaffected. Whether it is visible depends on export order and on which
objects move.

**The fix**, `sdk/patches/0005-Restore-the-scene-frame-after-exporting-bone-actions-Fuzion-C12.patch`:

- It saves `(frame_current, frame_subframe)` before an armature's actions are
  baked.
- It restores them with the armature's other settings right after.
- It only adds six lines to `exporter.py`, and changes nothing for scenes
  without baked armature actions.

**Tests:**

- `c12.reproduced_on_stock.<phase>` and `c12.fixed.<phase>`: every exported
  mesh object's location is compared with Blender's at the scene frame.
- `unit.C12Patch`: the patch's scope.
- `regression.identical_output.<gameplay phase>`: the exported scene file may
  now differ from stock only in object transforms. The test parses both files,
  removes transforms, and still requires everything else to be equal. It
  names the moved objects.
- The stock physics check is XFAIL when, and only when, the same build's
  `c12` check found the stock defect.

**Also observed, not changed.** Iron's `Time` starts at 0, so the first frame
after loading has a delta of the whole loading time, and physics catches up
in one go. In the headless run the box starts at z = 3.75, not 4.0. This is
stock behaviour, and the probe's check allows for it.

## 5. The Goo render mismatch: render dithering

When Blender writes an 8-bit image it adds dither noise (Render Properties →
Output → Post Processing → Dither, default 1.0). On a black-and-white checker
the noise lifts black pixels by one or more 8-bit steps. One step up from
black is a large difference in OKLab (6.7 on the ×100 scale; the threshold is
2.0), so about a fifth of all pixels fail.

**Measured here** with `tools/parity/dither_experiment.py`. This is the parity
scene, with Twirl bypassed so that only the image output path is measured,
rendered with Cycles on the CPU at 1 sample:

| | Identical pixels | Mean ΔE | Over threshold |
|---|---|---|---|
| Your Goo render (dither default, with Twirl) | 79.42% | 1.383 | 20.58% |
| Here, dither 1.0 | 79.39% | 1.385 | 20.61% |
| Here, dither 0.0 | 100% | 0.0 | 0.0% |

Results are in `test-results/dither/`.

**The fix.** `goo_reference_render.py` now sets `dither_intensity = 0` and
records it in the render's JSON. The Goo render itself (EEVEE, with Twirl) is
compared again in the rerun.

## 6. The Iron loader test on Node.js 10.13

- `krom_stub.js` used `globalThis`, which Node.js has only from version 12.
- Your SDK ships Node.js v10.13.0 on Windows (v8.9.3 on Linux).
- It now uses `global`.
- The test passes with the official Node.js 10.13.0 and 8.9.3 builds:
  31 of 31 cases on the Fuzion SDK, and the expected C10 failures on stock.
- A unit test (`unit.NodeScripts.test_no_syntax_newer_than_node_8`) rejects
  newer syntax in both Node.js scripts.

## 7. Headless runs: the compiled game without a GPU

`tools/tests/headless_krom/headless_krom.js` runs the compiled `krom.js`
under Node.js with a stand-in for Krom:

- It serves files from the build folder and records every file requested,
  and every missing one.
- Graphics and audio calls do nothing, but are counted.
- Each frame advances time by 1/60 s.
- It writes a report with exceptions, log lines, files, Krom calls and frames.

It runs on your SDK's Node.js. `run_tests.py --headless` runs it after each
compile, alongside or instead of Krom.

**What it shows:** scene loading, traits, logic nodes, injected input,
physics, animation, spawning, the scene switch, and every file loaded.

**What it cannot show:** anything about images, real shader compilation,
physical input devices or audio output.

**Toolchain here.** The SDK's pinned shader and image tools (krafix, kraffiti)
were not run in this container. The local runs compiled with Kha's own
khamake under the official Node.js 10.13.0 and Haxe 4.2.5, with copy-only
stand-ins for krafix, kraffiti and oggenc (`--stand-in-tools`, Linux and macOS
only). Such builds cannot render, which does not matter headless. On your
machine `--headless` uses the real tools.

**Results here** (bpy 4.4.0 and 4.5.17, world probes off):

| | Fuzion SDK | Stock copy |
|---|---|---|
| `gameplay_forward`, `gameplay_deferred` | Starts; all 7 gameplay checks, On Init, mouse and scene switch pass; every requested file exists; draws | C10 crash (XFAIL) |
| `gameplay_binary` | Same as above | Starts and draws; every check passes except `physics_fall` (C12, XFAIL) |
| `npr_twirl` | Starts; no exception; every file exists; 744 draws | C10 crash (XFAIL) |

**Totals:**

- Blender 4.4.0: 178 passed, 0 failed, 3 skipped, 19 XFAIL.
- Blender 4.5.17: 175 passed, 0 failed, 6 skipped, 19 XFAIL.
- 0 failures on either SDK.
- Tables: `test-results/blender-4.4.0/RESULTS.md` and
  `test-results/blender-4.5.17-LTS/RESULTS.md`.

## 8. Other harness changes

- **Probe log.** The probe now logs every line the game writes, not only its
  own, to `<probe.json>.log` or `<capture.ppm>.log`. Kha's asset errors are
  then visible on Windows.
- **Scene name in JSON builds.** In JSON builds the second scene is named
  `Level2.json`. The probe did not recognise it as Level2, so the Level2
  instance re-ran the checks and overwrote `probe.json`. Fixed.
- **Error lines.** Failure details quote the line that names the error, not
  a source excerpt.
- **New options.** `run_tests.py` accepts `--headless`; `--stand-in-tools`
  (Linux and macOS only); and `--kha`, `--haxe` and `--node`, which now apply
  to the compile as well as the Iron loader test.

## 9. Acceptance status after this round

| Requirement | Status |
|---|---|
| Krom start-up without exceptions (forward, deferred, binary, Twirl) | Headless here: **yes**, on the Fuzion SDK. Krom on Windows: rerun pending. |
| Gameplay assertions execute and pass | Headless here: **all 7 checks, On Init, mouse and scene switch pass** in all three gameplay phases. Krom on Windows: pending. |
| `probe.json` | Written headless. Krom: pending. |
| `capture.ppm` that shows the scene | Pending. A uniform frame now fails. |
| Twirl renders in the game | Headless: the render path draws. The image needs Krom. |
| World irradiance in the running game | Needs world probes on, so your machine (`world_irradiance_equals_the_exported_sh_coefficients`). |
| No unexplained Fuzion regressions | 0 Fuzion failures here on both Blender versions. The only stock differences are C2's action file and C12's transforms. |
| Original installation unchanged | `sdk.original_unchanged` on every run |
| Fixes reproducible from GitHub | Patch 0005 is applied by `make_fuzion_sdk.py` and checked by `sdk.fuzion_built_from_these_patches`; the harness fixes are in the repository |
