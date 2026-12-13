# Fuzion baseline harness

A headless check of the Armory add-on in a given Blender or Goo Engine build,
against one SDK copy. It builds test scenes, runs Armory's Python export
stage, and inspects the output. Optionally it then compiles the game with
khamake and runs it in Krom with the Fuzion runtime probe.

To compare a stock SDK copy with the Fuzion SDK automatically, use
`tools/tests/run_tests.py` (see `tools/tests/README.md`). It calls this harness
once per SDK and phase.

## Phases

| Phase | What it builds and checks |
|---|---|
| `gameplay_forward` | AV TEST-style scene, forward renderer. Contents below the table. |
| `gameplay_deferred` | The same scene with the deferred renderer. |
| `gameplay_binary` | The same scene, forward renderer, with Armory's default "Binary Scene Data" on (`.arm` files). The other phases export JSON (C10). |
| `materials` | One plane per shader-node type found in the build, Goo Engine nodes included. Records whether Armory translates each one. |
| `npr_twirl` | Parity scene for Goo Engine's Twirl node. Orthographic camera over a 2×2 plane: emission = Checker(Twirl(UV)), Standard view transform, tonemap and anti-aliasing off, 512×512. Without Goo nodes in the build, a Python stand-in with the same sockets is used. |

The gameplay scene contains:

- camera, and sun, point and spot lights
- a skinned two-bone rig with an active action, an NLA action and an action
  shared from another rig (the C2 case)
- an animated crate with the `SimpleRotateObject` trait
- a ground plane and a falling rigid body
- a speaker
- a logic tree using On Init, Print, Keyboard, Mouse, Gamepad, Spawn Object,
  Apply Impulse, Translate Object (W key), Play Action and Set Scene
- a second scene, Level2, with its own camera
- the `FuzionProbe` trait, on the AVTest camera and on the Level2 cube

Each phase inspects:

- the scene JSON, traits and logic-node Haxe
- baked actions: does every track move, with the authored angle?
- the generated GLSL
- Armory warnings and errors per material
- the Armory player UI drawn in its "game running" state (the C1 check)
- sha256 of every generated file, for stock-versus-Fuzion comparison
- that every file the exported scenes refer to was written (`export_check.py`)
- that objects exported after the animated rig are at their scene positions
  (the C12 check)

The harness exports with `assets.invalidate_enabled = False`, as Armory's own
Play, Build and Publish buttons do. Without it, Armory's shader-cache
invalidation deletes exported shaders during the export (H1,
`docs/phase2/RUNTIME_ANALYSIS_ROUND3.md`).

### Optional: `--compile`, `--headless` and `--run`

- **`--compile`** runs `node Kha/make krom -g <api> --shaderversion 330 --to build/debug`
  in the project, as Armory's Play button does. It needs the complete Kha
  toolchain in the SDK. Check that first with `tools/sdk/check_toolchain.py`.
  `--kha`, `--haxe` (a folder) and `--node` replace the SDK's tools;
  `--stand-in-tools` (Linux and macOS) replaces krafix, kraffiti and oggenc with
  copy-only stand-ins, for builds that are only run headless.
- **`--headless`** compiles, then runs the build's `krom.js` under Node.js with
  a stand-in Krom (`tools/tests/headless_krom/`), with the same probe
  arguments. No window or GPU is needed. It reports `headless:` steps: the
  game started, no script exceptions, every requested file exists, the render
  path issued draw calls, and every probe check. Nothing is rendered, so no
  image is checked.
- **`--run`** starts the build in the SDK's Krom with `--fuzion-probe` and
  `--fuzion-capture`. The `FuzionProbe` trait (`engine/haxe/FuzionProbe.hx`,
  copied into the project's `Sources`) then:
  - injects keyboard, mouse and gamepad input through Iron's input listeners
  - checks traits, movement, object and skeletal animation, physics,
    spawning and impulse
  - switches to Level2
  - captures one frame to `capture.ppm`
  - records frame times
  - quits Krom

  It needs a desktop session (window and GPU). Without these arguments the
  trait does nothing, so Armory's normal Play button is unaffected.

  Where Krom runs and what it leaves:

  - Krom runs in `<out>/<phase>/krom-cwd`, never in the SDK. On Windows,
    Krom writes script exceptions to `stderr.txt` in that folder.
  - Its console output is in `krom.log`. On Windows, that log stays empty:
    Kinc writes with `WriteConsoleW`, which writes nothing to a redirected file.
  - So the probe also writes every line the game logs, including its own
    `FUZION_PROBE` lines, the logic nodes' Print output and Kha's asset
    errors, to `probe.json.log` (`capture.ppm.log` in `npr_twirl`).
  - After a script exception, Krom is stopped 10 s later. The line naming the
    error becomes the step's detail. If the game does not start, the detail
    names the files Kha could not load, or the last line the game logged.
  - The capture must not be a single colour. `capture.ppm.diag.json` records
    its min, max and mean, the attempts, a render-target read-back test, and
    how many bytes Krom copies per row (`row_bytes`, and `row_bytes_4px` for
    C13).
  - The probe never reads a render target with `getPixels()`: on Direct3D 11
    that can overrun its buffer (C13). It reads into a buffer with room for
    row padding and de-strides by the measured row size.
  - The probe rewrites a progress file, `probe.json.progress.json` (or
    `capture.ppm.progress.json`), after every step and every half second:
    frames, game time, step reached, last event, irradiance and the checks
    made so far. When Krom ends early, the checks it did make are taken from
    there, and every check it never reached fails as `not reached`, with
    how the run ended.
  - Krom's exit code is decoded (Windows NTSTATUS codes such as
    `0xC0000374 STATUS_HEAP_CORRUPTION`, POSIX signals). The step
    `Krom quit by itself (exit code 0)` fails on any other ending: the probe
    ends every run itself. On Windows, the crash dialog is switched off for
    Krom so that a crash ends the run at once.
  - `report.json` records the Haxe classpaths of the build (`compile.iron_source`),
    which show where Iron was compiled from.

## Safety

- The SDK is only read. `armory.py` is copied into an isolated add-on folder
  under `--out`. Python bytecode is not written.
- Blender's user folders are redirected to `--out/_isolated_profile/<phase>`
  (`BLENDER_USER_*`), and Blender starts with `--factory-startup`. Your Goo
  Engine preferences and add-ons are not touched.
- Armory's start-up routine that chmods SDK binaries to 0777 is disabled
  inside the harness process.
- Point `--sdk` at a copy: a Fuzion SDK, or a stock copy from
  `make_fuzion_sdk.py --stock`.

## Run it

### Linux or macOS

```bash
tools/baseline/run_baseline.sh --blender "/path/to/goo-engine/blender" --sdk "/path/to/FuzionSDK" --out ./baseline-goo443
```

To also compile and run in Krom:

```bash
tools/baseline/run_baseline.sh --blender "/path/to/goo-engine/blender" --sdk "/path/to/FuzionSDK" --out ./baseline-goo443 --phases "gameplay_forward npr_twirl" --compile --run
```

On macOS the binary is inside the app bundle, for example
`/Applications/Goo Engine.app/Contents/MacOS/Blender`.

`--skip-world-probes` turns off world irradiance and radiance probe
generation (Cycles + kraffiti + cmft). Use it only where those tools are
missing, as in the cloud environment used for Phase 1 and 2.

### Windows

The launcher is a bash script. Run it from Git Bash, or use
`tools/tests/run_tests.py`, which is plain Python and handles the isolated
profiles itself. The Windows path has not been tested yet.

## Read the results

Open `<out>/summary.md`. On a Goo Engine 4.4.3 build with the Fuzion SDK:

| What to check | Expected |
|---|---|
| `Blender:` line | `4.4.3 … (Goo Engine nodes present: True)` |
| Steps | All PASS. A FAIL line shows the error; an export failure also appends its traceback. |
| `SDK copy:` line | `Fuzion`, with five patches |
| `UI draw …` (C1) | `ok` for both panels. Stock Armory on 4.4.x fails with `SEQUENCE_COLOR_01`. |
| `Baked action …AV_Shared_Dodge` (C2) | The Arm track moves. Stock Armory bakes it frozen. |
| Twirl line (`npr_twirl`) | Node `ShaderNodeTwirl (goo_engine_node)`, one shader using `fz_twirl` |
| khamake / Krom lines | Return code 0. `headless:` and `runtime:` steps PASS, including "no script exceptions", "the render path draws" and the world irradiance check. A capture that is not a single colour. |

Per-phase raw data is in `<out>/<phase>/report.json`. The exported project
(`.blend`, `build_*/`, generated shaders, Haxe sources) is in
`<out>/<phase>/project/`. The khamake and Krom logs are in `<out>/<phase>/`.

Phase 1 results are in `docs/phase1/baseline-results/`. Phase 2 regression
results are in `docs/phase2/test-results/`.

## Files

| File | Purpose |
|---|---|
| `run_baseline.sh` | Launcher: isolated profile per phase, logs, summary |
| `fuzion_baseline.py` | The harness. Runs inside Blender (`blender -b --python … -- args`) or with a Python that has the `bpy` module. |
| `summarize_baseline.py` | Writes `summary.md` from the per-phase reports |
| `krom_runner.py` | Starts Krom in its own working folder, collects script exceptions and probe lines, stops a frozen Krom; reads a build's Haxe classpaths |
| `export_check.py` | Lists every file an exported scene refers to that does not exist |
| `armpack_read.py` | Reads Armory's binary `.arm` files (ArmPack) in Python, so the harness can inspect binary exports |
| `envmap_compare.py` | Stock-vs-Fuzion comparison of cmft's radiance maps: accepts cmft's GPU/CPU run-to-run jitter only with the same generator, inputs and JPEG coding and within 2 levels (mean 0.1); `docs/phase3/M1_RETEST_ANALYSIS.md` §9 |
| `envmap_repeat.py` | Repeats Armory's radiance-map step (cmft, kraffiti) several times with OpenCL on and off and reports whether and where the results vary; run on Windows (`docs/phase3/WINDOWS_M1_ENVMAP.md`) |
