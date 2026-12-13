# Fuzion Engine — Phase 2 status (Fuzion 0.1 Foundation)

Status: **Phase 2 is partly verified on your Windows machine. The runtime
baseline is not yet confirmed.**

- **Your run of 13 December 2026** (Goo Engine 4.4.3, ArmorySDK-2026-2,
  Windows, Direct3D 11) confirmed:
  - every export
  - C1, C2 and Twirl translation
  - all six Krom compiles
  - that the original SDK was left unchanged
- **Then every Krom build crashed at start-up**, stock and Fuzion alike:
  `irradianceParsed.irradiance.getFloat32 is not a function`.
- **That crash is C10**, a defect in stock Iron's handling of JSON scene data.
  It is fixed in the Fuzion SDK by patch 0004 and verified with Iron's own
  loading code. The analysis is in `RUNTIME_FAILURE_ANALYSIS.md`.
- **The Krom run must be repeated** on your machine. The steps are in
  `WINDOWS_RETEST.md`.

Phase 3 does not start until that rerun passes.

## 1. Summary

**Done and verified**

- **Fuzion SDK fork (D2).** A builder makes a version-controlled copy of an
  installed ArmorySDK-2026-2:
  - it proves the original was not changed during the copy
  - it applies the Fuzion patch series as git commits (now four patches)
  - it installs the Fuzion extension package
  - it can verify the copy later

  Verified on your machine: 14,180 files of your original SDK unchanged.
- **C1 and C2 (D6).**
  - Both reproduce automatically on stock Armory and are fixed in the Fuzion
    SDK.
  - Verified on Goo Engine 4.4.3 on Windows, and on bpy 4.4.0 and 4.5.17
    here.
- **C10 (new, found by your run).**
  - With "Binary Scene Data" off, stock Iron cannot load scene data in Krom
    or HTML5.
  - Irradiance is only the first typed field it reaches; transforms, meshes
    and actions fail the same way.
  - Patch 0004 converts JSON data into the same typed arrays the binary
    loader produces. The binary path is unchanged.
  - Iron's own `Probe` and `Data.getSceneRaw`, compiled from each SDK and run
    under Node.js:
    - stock reproduces your exception exactly
    - Fuzion loads every exported file, from JSON and binary
- **Where `iron.data.Probe` lives.** `class Probe` is a second class in
  `<SDK>\armory\Sources\iron\data\WorldData.hx`, so there is no `Probe.hx`.
  - Iron is bundled inside Armory 26.02.
  - Every compiled build now records which Iron source Haxe used
    (`sdk.iron_source_compiled`, `tools/sdk/which_iron.py`).
- **`env_World.jpg` regression failures.** Only Blender's per-run JPEG comments
  differ (the `.blend` path, the date and timings); the image data is
  identical. The comparison now allows exactly those fields and nothing else.
- **Test harness on Windows.**
  - Krom's console output never reaches a redirected log on Windows, so the
    probe now writes its own log.
  - Krom no longer runs inside the SDK copies.
  - A start-up exception is reported as an error, not a timeout.
- **Extension architecture and the first NPR node (Twirl).**
  - Fuzion translates Goo's `ShaderNodeTwirl` and stock Armory rejects it.
    That is verified with Goo Engine 4.4.3 on your machine.
  - The generated shaders draw the same 512×512 image as an analytic
    reference and as Goo's own node GLSL (software GPU here).
- **Automated tests.**
  - Here: Blender 4.4.0 gives 78 passed, 0 failed, 3 skipped, 3 XFAIL;
    Blender 4.5.17 gives 75 passed, 0 failed, 6 skipped, 3 XFAIL.
  - XFAIL means the stock copy shows C10, as expected (§8).

**Not verified yet (needs your rerun)**

- Krom start-up without exceptions, and the runtime gameplay checks:
  - traits and logic nodes
  - input
  - movement
  - physics
  - skeletal animation
  - spawning
  - the scene switch
  - frame capture
- Twirl in the running game, and against a real Goo Engine render.
- The C1 fix seen in Goo's actual UI.

## 2. Required deliverables

| Deliverable | Status | Where |
|---|---|---|
| A working desktop game build | **Compiles on Windows; start-up fixed in source, rerun pending** | `WINDOWS_RETEST.md` |
| Compatibility patches and source diffs | **Done** (C1, C2, extension hook, C10) | `sdk/patches/0001…0004`, `sdk/README.md` |
| Automated test results | **Done here**; Windows export and compile results received; Windows runtime pending | `docs/phase2/test-results/` |
| A verified asset and animation pipeline | **Verified at export level on Goo Engine 4.4.3** (meshes, materials, armature, skinning, object and bone actions, slotted actions); runtime pending | §7 |
| A basic NPR node working in the game renderer | **Exported by Goo 4.4.3 and shader-verified; runtime pending** | §5, `test-results/parity/` |
| A revised compatibility matrix | **Done** (C10, C11 added) | `docs/phase2/COMPATIBILITY_MATRIX.md` |
| Remaining blockers and next steps | **Done** | §9, §11 |

## 3. Immediate priorities

| # | Priority | Status |
|---|---|---|
| 1 | Verify the actual Goo Engine 4.4.3 and ArmorySDK-2026-2 installations | **Done on your machine.** Goo Engine 4.4.3 was detected with its NPR nodes. The SDK copies were built and checked, and the original was unchanged. |
| 2 | Confirm the complete Kha toolchain | **Done on your machine.** khamake, Haxe and krafix compiled all six Krom builds. |
| 3 | Compile and launch a Krom test scene | **Compile done. Launch failed (C10). Fix in patch 0004; rerun pending.** |
| 4 | Verify traits, logic nodes, movement, input, physics, skeletal animation | **Export verified. Runtime checks pending**, because they were blocked by C10 in your run. |
| 5 | Reproduce and fix the compatibility bugs | **Done**: C1 and C2 verified on your machine. C10 reproduced and fixed (Krom confirmation pending). |
| 6 | Automated regression tests and Goo-vs-Armory comparisons | **Done.** The Goo render comparison runs in the rerun. |
| 7 | One simple custom shader node to validate the extension architecture | **Done** at export and shader level (Twirl). Runtime pending. |

## 4. What was built

```
sdk/
  BASE.json                upstream 26.02 identity + sha256 of every file the patches touch
  patches/0001-…C1.patch   props_ui.py: icon gate < (4, 4, 0)
  patches/0002-…C2.patch   exporter.py: choose an action slot when baking; restore afterwards
  patches/0003-…hook.patch node_meta.py + cycles.py: EXTENSION_NODES, loads fuzion_armory
  patches/0004-…C10.patch  Iron Data.hx + WorldData.hx: JSON scene data into typed arrays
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
  baseline/                harness (export, optional --compile/--run), wrapper, summary,
                           krom_runner.py (Krom run, exceptions, classpaths), armpack_read.py
  tests/run_tests.py       stock-vs-Fuzion regression and parity runner
  tests/unit_tests.py      tests that need neither Blender nor an SDK
  tests/glsl_exec_check.py draws Armory-generated shaders with OpenGL 4.5
  tests/iron_loader/       compiles Iron's own loaders from an SDK, runs them under Node.js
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
- **Patches are small and upstream-shaped.** The four patches change 6 files:
  +209/−13 lines in total, mostly the C2 slot logic, the hook and the C10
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

- The Twirl build compiled with krafix for Direct3D 11 on your machine, but
  it did not run: it hit C10 at start-up like every other build.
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
- **Compile.** On your machine the probe compiled into all six game builds
  (three per SDK); `krom.js` contains its argument handling.
- **Not yet run.** The checks did not execute: Krom stopped at C10 before the
  first frame.
- **New check.** The probe now also reports the world irradiance Iron
  loaded. The harness compares it with the exported coefficients.

## 7. Asset and animation pipeline

**Verified at export, on both Blender versions**

- Meshes, materials, armature, skin weights, object actions and bone actions
  export correctly.
- Baked bone actions have their authored peak angles: Idle 0.3, Attack 1.2,
  Shared Dodge −0.9 rad.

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

**Your Windows run (13 December 2026, commit `c5245ed`)**

- 35 passed, 28 failed, 8 skipped.
- The 28 failures were:
  - C10 at Krom start-up: 6 failures, plus 18 checks that depend on a started
    game
  - JPEG metadata in `env_World.jpg`: 4 failures
- Details and the fixes are in `RUNTIME_FAILURE_ANALYSIS.md`.

**This container** (current code). Full tables are in
`docs/phase2/test-results/blender-4.4.0/RESULTS.md` and
`docs/phase2/test-results/blender-4.5.17-LTS/RESULTS.md`, with `junit.xml`
and `results.json` alongside.

| Group | 4.4.0 | 4.5.17 |
|---|---|---|
| Unit (24) | 24 pass | 24 pass |
| SDK identity and integrity (5) | 5 pass | 5 pass |
| Export (10: 5 phases × 2 SDKs) | 10 pass | 10 pass |
| C1 reproduced on stock / fixed (3 gameplay phases) | 3 / 3 pass | 3 skipped (not applicable) / 3 pass |
| C2 reproduced on stock / fixed | 3 / 3 pass | 3 / 3 pass |
| C10 Iron loader, Fuzion: irradiance cases / scene files per phase / field table | 7 / 4 / 1 pass | 7 / 4 / 1 pass |
| C10 Iron loader, stock: crash reproduced / ArmPack irradiance / binary scene files / JSON scene files | pass / pass / pass / 3 XFAIL | pass / pass / pass / 3 XFAIL |
| Byte-identical output vs stock (5 phases) | 5 pass | 5 pass |
| Material coverage (no node lost support) | pass | pass |
| Twirl translated (Fuzion) / rejected (stock) | pass / pass | pass / pass |
| GLSL parity (4 comparisons) | 4 pass | 4 pass |
| Krom parity, Goo render parity, runtime | skipped (your machine) | skipped (your machine) |
| **Total** | **78 pass, 0 fail, 3 skip, 3 XFAIL** | **75 pass, 0 fail, 6 skip, 3 XFAIL** |

Environment for these runs:

- Linux container, no GPU
- world probes off (`--skip-world-probes`), because the source checkout has
  no `kraffiti`. The irradiance tests use your exported coefficients instead.
- SDK: armory_legacy tag 26.02 (`36cb9e3e`), the same version as
  ArmorySDK-2026-2, used for both the stock copy and the Fuzion copy
- Iron loader test: Kha `32a9716b` sources, Haxe 4.2.5, Node.js 22.
  Your machine uses the SDK's own Haxe and Node.js.

## 9. Remaining blockers

| Blocker | Effect | Resolution |
|---|---|---|
| The Krom runtime has not run successfully yet | The gameplay, capture and Twirl runtime checks are unverified, and Phase 3 is gated | Rerun with patch 0004: `WINDOWS_RETEST.md` |
| Your machine is not reachable from this session | Krom, the GPU and the Goo render can only run there | Run the retest and send `RESULTS.md`, `results.json` and `junit.xml` |
| The test scene lacks AI and navigation, HUD and UI, character controller, audio playback and object removal | Those gameplay items are not yet tested | Add them after the first successful runtime run, so that run stays minimal |
| C10 is still present upstream (armory_legacy `main`) | Anyone using stock Armory with JSON scene data hits it | Fixed in Fuzion. Offering patch 0004 upstream is your decision. |
| No LICENSE file in the Fuzion repo | Packaging decisions are open | Your decision; see `docs/PROVENANCE.md` |

## 10. What to run on your machine

Follow `docs/phase2/WINDOWS_RETEST.md`. In short:

1. Update the checkout.
2. Install numpy.
3. Build a new Fuzion SDK into a new folder, keeping the old one.
4. Verify it contains patch 0004.
5. Run `run_tests.py` with `--compile --run --goo-render`.
6. Check that "Failures on the Fuzion SDK" is 0 and that no `stderr.txt`
   exists under `fuzion\`.

The results folder for your Goo binary is
`<work>\goo-4.4.3-Goo-Engine`. The earlier instructions said `goo-4.4.3`,
which was wrong.

If something fails, the per-phase logs are next to `RESULTS.md`:

- `fuzion/<phase>.log`
- `fuzion/<phase>/khamake.log`
- `fuzion/<phase>/krom.log`
- `fuzion/<phase>/probe.json.log`
- `fuzion/<phase>/krom-cwd/stderr.txt` (Windows script exceptions)

## 11. Recommended next steps

1. **Run the Windows retest and fix whatever the first real run reveals**,
   reviewing each new exception on its own. Candidates: render-target capture
   on Direct3D 11, and input injection timing.

   This gates Phase 3 under your constraint.
2. Extend the gameplay scene with:
   - a navmesh and agent
   - an Armory2D or Zui HUD
   - a character controller
   - audio playback
   - object removal

   Then add probe checks for each.
3. Compare the Twirl Krom capture with the Goo render (`parity.twirl.*`).
   This is included in the rerun.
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
