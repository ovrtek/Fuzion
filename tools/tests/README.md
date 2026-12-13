# Fuzion automated tests

| Script | Needs | What it does |
|---|---|---|
| `run_tests.py` | Blender/Goo Engine (or a Python with `bpy`), a Fuzion SDK, and either the original SDK or a stock copy | The full regression and parity run. Details below. |
| `unit_tests.py` | Python 3 (numpy for some tests) | Extension contract, Twirl maths, patch scope, image tools. No Blender, no SDK. |
| `glsl_exec_check.py` | `moderngl`, OpenGL 4.5 (Mesa llvmpipe on headless Linux) | Draws Armory-generated material shaders with the exported mesh and camera. Can substitute Goo Engine's node GLSL from a source checkout. |
| `../parity/compare_images.py` | numpy | Compares two images, or one image with an analytic reference. Reports OKLab ΔE, SSIM and a diff heat map. |
| `../parity/goo_reference_render.py` | Goo Engine binary | Renders the reference image of a parity scene with Goo's real-time engine |

## Full run

```bash
python3 tools/tests/run_tests.py --blender /path/to/goo-engine/blender \
    --original-sdk /path/to/ArmorySDK-2026-2 --fuzion-sdk /path/to/FuzionSDK \
    --work /path/to/fuzion-test-work [--compile --run] [--goo-render] [--goo-source /path/to/goo-src]
```

The runner:

1. Runs the unit tests.
2. Makes a stock copy of the original SDK once, at `<work>/stock-sdk`, and
   reuses it afterwards. You can pass an existing copy with `--stock-sdk`.
3. Runs the harness phases on both the stock and the Fuzion SDK, each with an
   isolated Blender profile.
4. Checks the results.

Results go to `<work>/<label>/`, where `<label>` names the build, for example
`goo-4.4.3`:

- `RESULTS.md`
- `results.json`
- `junit.xml`
- `parity/` images and metrics
- per-phase logs

Exit code 1 if any test failed.

| Group | Checks |
|---|---|
| `unit.*` | `unit_tests.py` |
| `sdk.*` | The Fuzion SDK was built from this checkout's patches and extension. Both copies are intact after the run. The original SDK is unchanged (paths, sizes, mtimes). |
| `export.*` | Armory's export succeeds for each phase on each SDK |
| `c1.*`, `c2.*` | The bug reproduces on stock (skipped where it does not apply) and is fixed in Fuzion |
| `regression.identical_output.*` | Every generated file is byte-identical between stock and Fuzion, except the files a fix is meant to change (C2's action file; files of newly supported nodes) |
| `regression.material_coverage` | No shader node lost support |
| `npr.twirl.*` | Fuzion translates Twirl; stock rejects it |
| `parity.twirl.*` | Generated GLSL vs analytic reference. Goo node GLSL vs Fuzion (`--goo-source`). Krom capture vs reference (`--run`). Goo render vs reference and vs Krom (`--goo-render`). Plus a sensitivity check that stock output fails. |
| `runtime.*` | (`--compile/--run`) khamake, Krom start, every probe check, scene switch, frame capture |
| `perf.*` | (`--run`) frame times per side. Informational: Krom runs vsync-limited. |

Parity thresholds (`parity_lib.evaluate`):

- mean ΔE_OK×100 ≤ 1.0
- at most 1% of pixels with ΔE_OK×100 > 2

The Twirl scene is black and white, so any wrong pixel counts fully.

Use `--python /venv/bin/python` instead of `--blender` with the PyPI `bpy`
module. The Phase 2 results in `docs/phase2/test-results/` were made that way
(4.4.0 and 4.5.17), with `--skip-world-probes`, because that environment has
no kraffiti or cmft.
