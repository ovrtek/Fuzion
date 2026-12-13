# Fuzion automated tests

| Script | Needs | What it does |
|---|---|---|
| `run_tests.py` | Blender/Goo Engine (or a Python with `bpy`), a Fuzion SDK, and either the original SDK or a stock copy | The full regression and parity run. Details below. |
| `unit_tests.py` | Python 3 (numpy for some tests) | Extension contract, Twirl maths, patch scope and field table, ArmPack reader, Krom runner, env-map rule, image tools. No Blender, no SDK. |
| `iron_loader/iron_loader.py` | An SDK with Kha, its Haxe and Node.js (numpy for the ArmPack cases) | Compiles Iron's own `Probe` and `Data.getSceneRaw` from the SDK and runs them under Node.js with a stand-in for Krom's file loading. Checks irradiance (JSON and ArmPack, valid and invalid) and every exported scene file. `run_tests.py` runs it on both SDKs. |
| `glsl_exec_check.py` | `moderngl`, OpenGL 4.5 (Mesa llvmpipe on headless Linux) | Draws Armory-generated material shaders with the exported mesh and camera. Can substitute Goo Engine's node GLSL from a source checkout. |
| `../parity/compare_images.py` | numpy | Compares two images, or one image with an analytic reference. Reports OKLab ΔE, SSIM and a diff heat map. |
| `../parity/goo_reference_render.py` | Goo Engine binary | Renders the reference image of a parity scene with Goo's real-time engine |

## Full run

```bash
python3 tools/tests/run_tests.py --blender /path/to/goo-engine/blender \
    --original-sdk /path/to/ArmorySDK-2026-2 --fuzion-sdk /path/to/FuzionSDK \
    --work /path/to/fuzion-test-work [--compile --run] [--goo-render] [--goo-source /path/to/goo-src]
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
  failure), not FAIL. Today that is C10 on the JSON phases.
- Any other stock failure is FAIL, and so is any Fuzion failure.
- `RESULTS.md` counts Fuzion failures and stock failures separately.

| Group | Checks |
|---|---|
| `unit.*` | `unit_tests.py` |
| `sdk.*` | The Fuzion SDK was built from this checkout's patches and extension. Both copies are intact after the run. The original SDK is unchanged (paths, sizes, mtimes). With `--compile`, Haxe compiled Iron only from that SDK's `armory/Sources` (`sdk.iron_source_compiled.*`). |
| `export.*` | Armory's export succeeds for each phase on each SDK |
| `c1.*`, `c2.*` | The bug reproduces on stock (skipped where it does not apply) and is fixed in Fuzion |
| `c10.*` | Iron's loaders (`iron_loader/`) read JSON and ArmPack irradiance and every exported scene file into the expected typed arrays (Fuzion). The stock SDK shows the C10 crash (XFAIL). The patch's field table matches `SceneFormat.hx`. With `--compile/--run`: the fix is compiled into Fuzion's `krom.js`, the stock crash reproduces in Krom, and Fuzion's JSON builds start. |
| `regression.identical_output.*` | Every generated file is byte-identical between stock and Fuzion, except the files a fix is meant to change (C2's action file; files of newly supported nodes). One documented exception: rendered env-map JPEGs may differ only in Blender's per-run comment fields (`.blend` path, date, timings, memory). All other bytes must be identical. |
| `regression.material_coverage` | No shader node lost support |
| `npr.twirl.*` | Fuzion translates Twirl; stock rejects it |
| `parity.twirl.*` | Generated GLSL vs analytic reference. Goo node GLSL vs Fuzion (`--goo-source`). Krom capture vs reference (`--run`). Goo render vs reference and vs Krom (`--goo-render`). Plus a sensitivity check that stock output fails. |
| `runtime.*` | (`--compile/--run`) khamake, Krom start, no script exceptions (`stderr.txt` on Windows, `Trace:` lines elsewhere), every probe check, scene switch, world irradiance equal to the exported coefficients, frame capture |
| `perf.*` | (`--run`) frame times per side. Informational: Krom runs vsync-limited. |

Parity thresholds (`parity_lib.evaluate`):

- mean ΔE_OK×100 ≤ 1.0
- at most 1% of pixels with ΔE_OK×100 > 2

The Twirl scene is black and white, so any wrong pixel counts fully.

Options for the Iron loader test:

- `--kha`: default `<SDK>/Kha`
- `--haxe`: default `<Kha>/Tools/<platform>/haxe`
- `--node`: default `<SDK>/nodejs/node`

Use the SDK's own tools. Haxe 4.3.3 miscompiles `ArmPack.readMap`; see
`docs/phase2/RUNTIME_FAILURE_ANALYSIS.md` §8.

Use `--python /venv/bin/python` instead of `--blender` with the PyPI `bpy`
module. The Phase 2 results in `docs/phase2/test-results/` were made that way
(4.4.0 and 4.5.17), with `--skip-world-probes`, because that environment has
no kraffiti or cmft. Pinned-Kha sources and Haxe 4.2.5 were used for the Iron
loader test there.
