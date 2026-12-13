# Fuzion Engine — Phase 2 status (Fuzion 0.1 Foundation)

Status: **Phase 2 work is ready to test on your machine. The runtime baseline is
not yet verified.** Everything that can run without your Goo Engine
installation, your ArmorySDK-2026-2 installation and a desktop GPU is built and
passes automatically. The steps that need those (Krom compile and run, Goo
renders) are scripted and wait on one run on your machine (§10).

Under your constraint, the NPR renderer work for Phase 3 does not start until
that run passes.

## 1. Summary

**Done and verified here**

- **Fuzion SDK fork (D2).** A builder makes a version-controlled copy of an
  installed ArmorySDK-2026-2:
  - it proves the original was not changed during the copy
  - it applies the Fuzion patch series as git commits
  - it installs the Fuzion extension package
  - it can verify the copy later
- **C1 and C2 (D6).**
  - Both reproduce automatically on stock Armory: C1 on 4.4.0, C2 on 4.4.0
    and 4.5.17.
  - Both are fixed in the Fuzion SDK.
  - Fuzion's exported files are byte-identical to stock Armory's, except the
    one action file C2 is meant to fix.
- **Extension architecture.** Patch 0003 adds a small hook to Armory's material
  exporter. Fuzion's node parsers live in a separate package (`fuzion_armory`),
  so Armory's dispatch tables are not edited per node.
- **First NPR node: Goo Engine's Twirl.**
  - It exports through the hook into a forward material.
  - The generated shaders were drawn on a GPU (Mesa llvmpipe, OpenGL 4.5).
    They produced exactly the same 512×512 image as an analytic reference and
    as Goo Engine's own node GLSL on the same GPU.
  - Stock Armory rejects the node. The test detects that: 50% of pixels differ.
- **Automated tests.** `tools/tests/run_tests.py` runs unit, SDK, export,
  C1/C2, regression, coverage, NPR and parity tests, and writes JUnit XML,
  JSON and Markdown.
  - Blender 4.4.0: 44 passed, 0 failed, 3 skipped.
  - Blender 4.5.17: 42 passed, 0 failed, 5 skipped.
  - Every skip needs your machine, or is C1 on 4.5, where it does not apply.
- **Separate profile.** `tools/sdk/fuzion_profile.py` runs Goo Engine with
  its own Blender profile pointed at the Fuzion SDK, so AV TEST keeps using
  the original SDK. Profile setup was tested; the GUI launch was not.

**Not verified yet (needs your machine)**

- That your Goo Engine 4.4.3 and ArmorySDK-2026-2 installations match what was
  inspected, and that your SDK has the complete Kha toolchain (Priorities 1–2).
- A Krom build and run of the test scenes (Priority 3), and the runtime
  gameplay checks (Priority 4).
- Twirl in the running game, and against a real Goo Engine render.
- The C1 fix in Goo's actual UI.

## 2. Required deliverables

| Deliverable | Status | Where |
|---|---|---|
| A working desktop game build | **Pending your run.** The build and run steps are automated; the toolchain is not available here. | `run_tests.py --compile --run` |
| Compatibility patches and source diffs | **Done** | `sdk/patches/0001…0003` (git format-patch), `sdk/README.md` |
| Automated test results | **Done** (export, GLSL, regression); runtime pending | `docs/phase2/test-results/` |
| A verified asset and animation pipeline | **Verified at export level** (meshes, materials, armature, skinning, object and bone actions including slotted actions); runtime pending | §7 |
| A basic NPR node working in the game renderer | **Shader-verified; runtime pending.** Twirl exports and its generated GLSL renders correctly on a GPU. Not yet seen in Krom. | §5, `test-results/parity/` |
| A revised compatibility matrix | **Done** | `docs/phase2/COMPATIBILITY_MATRIX.md` |
| Remaining blockers and next steps | **Done** | §9, §10 |

## 3. Immediate priorities

| # | Priority | Status |
|---|---|---|
| 1 | Verify the actual Goo Engine 4.4.3 and ArmorySDK-2026-2 installations | **Pending your run.** `make_fuzion_sdk.py` reports every file the patches touch that differs from upstream 26.02. `run_tests.py` records the Blender build. |
| 2 | Confirm the complete Kha toolchain | **Pending your run.** `check_toolchain.py --sdk <SDK> --run-versions`. The source checkout used here lacks it (empty Kha submodule). |
| 3 | Compile and launch a Krom test scene | **Pending your run.** Automated: khamake exactly as Armory's Play button runs it, then Krom with the probe. |
| 4 | Verify traits, logic nodes, movement, input, physics, skeletal animation | **Export verified; runtime checks written.** The probe has 10 runtime checks (§6). |
| 5 | Reproduce and fix the compatibility bugs | **Done** (C1, C2) |
| 6 | Automated regression tests and Goo-vs-Armory comparisons | **Done.** The Goo render comparison is scripted and runs on your machine. |
| 7 | One simple custom shader node to validate the extension architecture | **Done** at export and shader level (Twirl); runtime pending |

## 4. What was built

```
sdk/
  BASE.json                upstream 26.02 identity + sha256 of every file the patches touch
  patches/0001-…C1.patch   props_ui.py: icon gate < (4, 4, 0)
  patches/0002-…C2.patch   exporter.py: choose an action slot when baking; restore afterwards
  patches/0003-…hook.patch node_meta.py + cycles.py: EXTENSION_NODES, loads fuzion_armory
engine/
  fuzion_armory/           exporter extension (installed as armory/blender/fuzion_armory)
    nodes/twirl.py         Twirl parser
    glsl/fz_twirl.glsl     runtime GLSL emitted into materials (provenance-tracked)
  haxe/FuzionProbe.hx      test-only trait; inert unless Krom gets --fuzion-* arguments
tools/
  sdk/make_fuzion_sdk.py   build / --stock / --verify / --update-extension
  sdk/check_toolchain.py   read-only toolchain completeness check
  sdk/fuzion_profile.py    separate Goo Engine profile using the Fuzion SDK
  baseline/                harness (export, optional --compile/--run), wrapper, summary
  tests/run_tests.py       stock-vs-Fuzion regression and parity runner
  tests/unit_tests.py      tests that need neither Blender nor an SDK
  tests/glsl_exec_check.py draws Armory-generated shaders with OpenGL 4.5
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
- **Patches are small and upstream-shaped.** The three patches change 4 files:
  +112/−10 lines in total, mostly the C2 slot logic and the hook. Every touched file's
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

- Krom was not run. The shaders were compiled by Mesa's GLSL compiler, not
  krafix, and Iron's render path (lbuffer and compositor pass) was not
  involved.
- The export used a Python stand-in node with Goo's sockets, because no Goo
  binary was available. It is routed to the same parser. Goo's node type
  string `TWIRL` comes from its source (`enum_name_legacy`).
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
| On Init and mouse | Logic node print lines in the Krom log |
| Scene transition | N → Set Scene; the probe instance in Level2 reports and quits Krom |
| Frame capture and frame times | Render-target capture (PPM) and mean, p50, p95 and max frame time |

At export level, the generated logic Haxe has the expected nodes and values,
the traits and rigid bodies are attached, and both scenes are exported.
**Nothing has run in Krom yet.** The probe has not been compiled. Its APIs were
checked against the pinned Kha (`32a9716b`) and Iron sources.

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

Full tables: `docs/phase2/test-results/blender-4.4.0/RESULTS.md` and
`docs/phase2/test-results/blender-4.5.17-LTS/RESULTS.md`, with `junit.xml` and
`results.json` alongside.

| Group | 4.4.0 | 4.5.17 |
|---|---|---|
| Unit (12) | 12 pass | 12 pass |
| SDK identity and integrity (5) | 5 pass | 5 pass |
| Export (8: 4 phases × 2 SDKs) | 8 pass | 8 pass |
| C1 reproduced on stock / fixed | 2 / 2 pass | 2 skipped (not applicable) / 2 pass |
| C2 reproduced on stock / fixed | 2 / 2 pass | 2 / 2 pass |
| Byte-identical output vs stock (4 phases) | 4 pass | 4 pass |
| Material coverage (no node lost support) | pass | pass |
| Twirl translated (Fuzion) / rejected (stock) | pass / pass | pass / pass |
| GLSL parity (4 comparisons) | 4 pass | 4 pass |
| Krom parity, Goo render parity, runtime | skipped (your machine) | skipped (your machine) |

Environment for these runs:

- Linux container, no GPU
- world probes off (`--skip-world-probes`), because the source checkout has
  no `kraffiti`
- SDK: armory_legacy tag 26.02 (`36cb9e3e`), the same version as
  ArmorySDK-2026-2, used for both the stock copy and the Fuzion copy

## 9. Remaining blockers

| Blocker | Effect | Resolution |
|---|---|---|
| Your machine is not reachable from this session | No Goo binary, no installed SDK, no GPU, no Krom run | Run §10 on your machine, or share the folder (below) |
| The upstream checkout's Kha toolchain is incomplete; the forks it pins need credentials | Krom cannot be compiled here | Use your installed SDK, which should include it. Check with `check_toolchain.py`. |
| The test scene lacks AI and navigation, HUD and UI, character controller, audio playback and object removal | Those gameplay items are not yet tested | Add them after the first runtime run, so that run stays minimal |
| No LICENSE file in the Fuzion repo | Packaging decisions are open | Your decision; see `docs/PROVENANCE.md` |

Folder sharing: this cloud session can attach a folder from your computer only
if you add it in the Claude desktop app (Settings → Claude Code → Remote
Control). That page may not offer a way to add folders. Even if you add one,
it may not be usable from a cloud session. Running the commands below on your
machine always works, or you can run a Claude Code session there.

## 10. What to run on your machine

Use a terminal in the Fuzion checkout. On Windows, use `py` instead of
`python3` and `goo-engine\blender.exe`.

1. Check the toolchain of your installed SDK (read-only):
   ```bash
   python3 tools/sdk/check_toolchain.py --sdk /path/to/ArmorySDK-2026-2 --run-versions
   ```
2. Build the Fuzion SDK copy (the original is only read):
   ```bash
   python3 tools/sdk/make_fuzion_sdk.py --source /path/to/ArmorySDK-2026-2 --dest /path/to/FuzionSDK
   ```
3. Run the full suite with Goo Engine, including the Krom build, the runtime
   probe and the Goo reference render:
   ```bash
   python3 tools/tests/run_tests.py --blender /path/to/goo-engine/blender \
       --original-sdk /path/to/ArmorySDK-2026-2 --fuzion-sdk /path/to/FuzionSDK \
       --work /path/to/fuzion-test-work --compile --run --goo-render
   ```
   For the GLSL check, also run `pip install moderngl numpy`. It is skipped
   if moderngl is missing. A Goo source checkout can be added with
   `--goo-source`.
4. Send back `<work>/goo-4.4.3/RESULTS.md`, or commit the folder.

Expected time: a few minutes per phase for the export stage. The first khamake
compile takes longest.

If something fails, the per-phase logs are next to `RESULTS.md`:

- `fuzion/<phase>.log`
- `fuzion/<phase>/khamake.log`
- `fuzion/<phase>/krom.log`

## 11. Recommended next steps

1. **Run §10 and fix whatever the first real compile and run reveals.**
   Examples: C6 library paths, the probe's Haxe compile, render-target
   capture on Direct3D 11.

   This gates Phase 3 under your constraint.
2. Extend the gameplay scene with:
   - a navmesh and agent
   - an Armory2D or Zui HUD
   - a character controller
   - audio playback
   - object removal

   Then add probe checks for each.
3. Re-run the Twirl parity with a real Goo node and a Goo render.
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
