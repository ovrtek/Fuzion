# Fuzion automated tests

| Script | Needs | What it does |
|---|---|---|
| `run_tests.py` | Blender/Goo Engine (or a Python with `bpy`), a Fuzion SDK, and either the original SDK or a stock copy | The full regression and parity run. Details below. |
| `unit_tests.py` | Python 3 (numpy for some tests; Node.js for four: `FUZION_NODE`, else `PATH`; `run_tests.py` sets it from `--node` or the Fuzion SDK) | Extension contract, Twirl maths, patch scope and field table, C12 patch, ArmPack reader, Krom runner, exit codes and log parsing, partial JSON files, export completeness check, scene transform comparison, env-map rule, Node.js script syntax, headless runner with a fake game, its Direct3D 11 row model and overrun stop, the probe never calling `getPixels()` on Krom, image tools. No Blender, no SDK. |
| `iron_loader/iron_loader.py` | An SDK with Kha, its Haxe and Node.js (numpy for the ArmPack cases) | Compiles Iron's own `Probe` and `Data.getSceneRaw` from the SDK and runs them under Node.js with a stand-in for Krom's file loading. Checks irradiance (JSON and ArmPack, valid and invalid) and every exported scene file. `run_tests.py` runs it on both SDKs. |
| `headless_krom/headless_krom.js` | Node.js 8.9 or newer (the SDK's own works) | Runs a compiled `krom.js` with a stand-in Krom: no window, no GPU. Records every file the game requests, script exceptions, log lines, Krom calls (draw calls included) and frames. Render-target reads follow Kinc's Direct3D 11 copy: rows padded to `--row-pitch-align` bytes (default 256), and a buffer too small for the copy stops the run, where the native Krom would corrupt its heap (C13). `run_tests.py --headless` runs it after each compile. |
| `headless_krom/stand_in_tool.py` | Python 3 | Copy-only stand-ins for krafix, kraffiti and oggenc, for compiling where the SDK's tools cannot run (`--stand-in-tools`, Linux and macOS). Such builds cannot render. |
| `glsl_exec_check.py` | `moderngl`, OpenGL 4.5 (Mesa llvmpipe on headless Linux) | Draws Armory-generated material shaders with the exported mesh and camera. Can substitute Goo Engine's node GLSL from a source checkout. |
| `../parity/compare_images.py` | numpy | Compares two images, or one image with an analytic reference. Reports OKLab ΔE, SSIM and a diff heat map. |
| `../parity/goo_reference_render.py` | Goo Engine binary | Renders the reference image of a parity scene with Goo's real-time engine |

## Full run

```bash
python3 tools/tests/run_tests.py --blender /path/to/goo-engine/blender \
    --original-sdk /path/to/ArmorySDK-2026-2 --fuzion-sdk /path/to/FuzionSDK \
    --work /path/to/fuzion-test-work [--compile --run --headless] [--goo-render] [--goo-source /path/to/goo-src]
```

On Windows, use the PowerShell procedure in `docs/phase2/WINDOWS_RETEST.md`.

The runner:

1. Runs the unit tests.
2. Makes a stock copy of the original SDK once, at `<work>/stock-sdk`, and
   reuses it afterwards. You can pass an existing copy with `--stock-sdk`.
3. Runs the harness phases on both the stock and the Fuzion SDK, each with an
   isolated Blender profile.
4. Checks the results.

Results go to `<work>/<label>/`, where `<label>` names the build, for example
`goo-4.4.3-Goo-Engine` for Goo Engine 4.4.3:

- `RESULTS.md`
- `results.json`
- `junit.xml`
- `parity/` images and metrics
- per-phase logs

Exit code 1 if any test failed. XFAIL results do not count as failures.

**Stock results and XFAIL.** The stock copy is the unmodified reference.
- A stock result that shows a documented stock defect is **XFAIL** (expected
  failure), not FAIL. Today that is C10 on the JSON phases, and C12 for the
  stock physics check, but only when the same build's `c12` check found the
  stock defect.
- Any other stock failure is FAIL, and so is any Fuzion failure.
- `RESULTS.md` counts Fuzion failures and stock failures separately.

| Group | Checks |
|---|---|
| `unit.*` | `unit_tests.py` |
| `sdk.*` | The Fuzion SDK was built from this checkout's patches and extension. Both copies are intact after the run. The original SDK is unchanged (paths, sizes, mtimes). With `--compile`, Haxe compiled Iron only from that SDK's `armory/Sources` (`sdk.iron_source_compiled.*`). |
| `export.*` | Armory's export succeeds for each phase on each SDK. `export.*.references_complete`: every file the exported scenes refer to exists (meshes, actions, shader data, every shader they name, world-probe files). |
| `c1.*`, `c2.*`, `c12.*` | The bug reproduces on stock (skipped where it does not apply) and is fixed in Fuzion. For C12, every exported mesh object must be at its scene position. |
| `c10.*` | Iron's loaders (`iron_loader/`) read JSON and ArmPack irradiance and every exported scene file into the expected typed arrays (Fuzion). The stock SDK shows the C10 crash (XFAIL). The patch's field table matches `SceneFormat.hx`. With `--compile/--run`: the fix is compiled into Fuzion's `krom.js`, the stock crash reproduces in Krom, and Fuzion's JSON builds start. |
| `regression.identical_output.*` | Every generated file is byte-identical between stock and Fuzion, except the files a fix is meant to change (C2's action file; files of newly supported nodes). Gameplay scene files may differ only in object transforms (C12): both files are parsed and must be equal with transforms removed. One documented exception: rendered env-map JPEGs may differ only in Blender's per-run comment fields (`.blend` path, date, timings, memory). All other bytes must be identical. A material's `_data` file may differ only in the name of a shared shader file whose text is identical (Armory names a reused vertex shader after the first material that wrote it; `shader_text.shared_shader_names`): every other field must be equal. |
| `regression.material_coverage` | No shader node lost support |
| `regression.previous_fuzion_identical.*` | (`--previous-fuzion-sdk <validated Fuzion SDK>`) Selected earlier scenes (`PREVIOUS_SDK_PHASES`) are also exported, export only, with an earlier, validated Fuzion SDK and must be byte-identical to this SDK's exports (env maps: the same two exceptions as above). The earlier SDK is only read: `sdk.previous_fuzion_intact_before_run` and `sdk.previous_fuzion_unchanged` check it with git and a fingerprint of every file. |
| `toon.*` | (D18) In the Toon-only `identity_toon_*` scenes every Toon BSDF is left to stock Armory, with stock's warning; in the Goo-node `lit_s2r_toon_*` scenes every Toon BSDF goes to the extension, and its shaders equal its Diffuse BSDF twin's apart from the colour clamp (`tools/baseline/shader_text.py`). `toon.identity_toon_forward.cache_follows_eligibility`: with the build cache on and the Toon material untouched, its shader follows the project gaining and losing a Goo-node material, and with patch 0015's signature term disabled the stale shader is kept (the control). |
| `c20.*`, `parity.c20.*`, `perf.c20_cost` | (C20, patch 0016) Export: the setting registered, the camera flag only where the setting takes effect, the World pass context's fields, constants, vertex shader and define (none when off), the note, and the flag at run time. `lit_s2r_orthofill*`: the world colour exactly where nothing is drawn and nowhere else, the stock-material panel at 0.999 × Clip End always drawn, GLSL, Krom and Goo against the analytic reference and Krom against Goo with the background included. `lit_s2r_orthoworld*` (setting off): stock C20 as documented. `lit_s2r_orthosky_*`, `_orthoenv*`: one colour along the forward axis in the orthographic states (the image cell, or Krom's own sky), the stock dome predicted per pixel in the perspective state, the same with the setting on and off. `lit_s2r_orthofillpost_*`: each Krom capture equals `lit_s2r_orthofill_*`'s with Armory's vignette applied, the World pass's pixels included (`vignette_krom`). `lit_s2r_orthofillshadow_*`: the shadowed scene with the setting on gives `lit_s2r_orthoshadow_*`'s images (`same_as_setting_off_*`) and keeps the shadowed scenes' own checks. `perf_world_*`: the flag and context only for the orthographic camera with the setting on; `perf.c20_cost` the frame-time cost (information). |
| `npr.twirl.*` | Fuzion translates Twirl; stock rejects it |
| `parity.twirl.*` | Generated GLSL vs analytic reference. Goo node GLSL vs Fuzion (`--goo-source`). Krom capture vs reference (`--run`). Goo render vs reference and vs Krom (`--goo-render`). Plus a sensitivity check that stock output fails. |
| `runtime.*` | (`--compile/--run`) khamake, Krom start, no script exceptions (`stderr.txt` on Windows, `Trace:` lines elsewhere), every probe check, scene switch, world irradiance equal to the exported coefficients, a captured frame that is not a single colour (`capture.ppm.diag.json`), and Krom quitting by itself with exit code 0. When the game does not start, the detail names the files Kha could not load. A check the run never reached fails as `not reached`, with Krom's decoded exit code and the probe's last progress report. |
| `headless.*` | (`--headless`) The compiled game under Node.js: game started, no script exceptions, every requested file exists, the render path draws, render-target pixel reads fit their buffers (C13), and every probe check, as for `runtime.*`. No image is checked. |
| `perf.*` | (`--run`) frame times per side. Informational: Krom runs vsync-limited. |

Parity thresholds (`parity_lib.evaluate`):

- mean ΔE_OK×100 ≤ 1.0
- at most 1% of pixels with ΔE_OK×100 > 2

The Twirl scene is black and white, so any wrong pixel counts fully.

Toolchain options, for the compile, the headless run and the Iron loader test:

- `--kha`: default `<SDK>/Kha`
- `--haxe`: the Haxe executable; default `<Kha>/Tools/<platform>/haxe`
- `--node`: default `<SDK>/nodejs/node`
- `--stand-in-tools`: compile with copy-only krafix/kraffiti/oggenc (Linux and
  macOS; with `--headless`, not `--run`)

Use the SDK's own tools. Haxe 4.3.3 miscompiles `ArmPack.readMap`; see
`docs/phase2/RUNTIME_FAILURE_ANALYSIS.md` §8.

Use `--python /venv/bin/python` instead of `--blender` with the PyPI `bpy`
module. The Phase 2 results in `docs/phase2/test-results/` were made that way
(4.4.0 and 4.5.17), with `--skip-world-probes`, because that environment has
no kraffiti or cmft, and with `--compile --headless --stand-in-tools`.
Pinned-Kha sources with their khamake, Haxe 4.2.5 and Node.js 10.13.0 were used
there.
