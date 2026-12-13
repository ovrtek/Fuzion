# Windows validation, Phase 3 milestone M0: lighting test foundation

PowerShell steps to:

- build a new Fuzion SDK with SDK patch 0006 (the Standard sRGB output, C9);
- run the full suite with Goo Engine 4.4.3, including the new M0 scenes:
  - `lit_transfer`, the grey ramp
  - `lit_states`, light animation and a held pose
  - `perf_lights_1`, `perf_lights_4` and `perf_lights_16`, frame times
  - ten `identity_*` scenes, which check that Goo-free scenes still export
    identically to stock
- record which GPU Krom renders on;
- check the results.

M0 is complete when this run reports **0 failures on the Fuzion SDK**. The
work it covers is in `M0_STATUS.md`.

> **After the first run:** use `WINDOWS_M0_RETEST.md` instead. It reuses the
> SDK built here; this file stays the full procedure for a fresh machine.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder is created. Your existing `C:\Fuzion\FuzionSDK-c12`
  is not touched, and the builder refuses to write into a folder that already
  exists.
- Results go into a new folder.
- No Windows setting is changed by any command here. Step 5 asks you to
  *look at* a graphics setting.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes:
  - plug the laptop into power;
  - set Windows' power mode to **Best performance** (Settings → System →
    Power & battery);
  - close games, video and other GPU-heavy programs.

Set these variables in the PowerShell window you will use. Replace the two
placeholders with your real paths:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m0"             # NEW Fuzion SDK, created in step 2
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # optional, step 4
$Work     = "C:\Fuzion\TestResults-m0"           # new results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

M0 is pushed to the branch `claude/gifted-franklin-lva7e6`. It is based on
the current `main`. Merge it into `main` on GitHub as before. Then:

```powershell
git -C $Repo status --short
```

This must print nothing. If it lists files you changed, keep them with
`git -C $Repo stash` first.

```powershell
git -C $Repo fetch origin
```
```powershell
git -C $Repo checkout main
```
```powershell
git -C $Repo pull --ff-only origin main
```

Check that M0 is there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\engine\fuzion_armory\glsl\fz_sphere_integral.glsl"
```

There must be six patches, `0001` to `0006`, and the second command must
print `True`. If not, `main` does not have M0 yet: merge the branch first. To
test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

Patch 0006 changes three Armory files, so the SDK must be rebuilt. The builder
copies your original SDK (only reading it), applies the six patches as git
commits and installs the Fuzion extension. It needs about as much disk space
as your original SDK.

```powershell
Test-Path $Sdk
```

This must print `False`. If it prints `True`, choose another name for `$Sdk`.
Do not delete an existing SDK folder to make room.

```powershell
py tools\sdk\make_fuzion_sdk.py --source $Original --dest $Sdk
```
```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

The second command must print `SDK copy intact: YES`.

```powershell
git -C $Sdk log --oneline
```

This lists the base, the six patches (the newest is
`Add a Standard (sRGB) output transform (Fuzion C9)`) and the extension
install.

## 3. Python packages, in the Python that runs the suite

```powershell
py -c "import numpy; print('numpy', numpy.__version__)"
```
```powershell
py -m pip install moderngl
```

`moderngl` is now more useful than before. Besides the existing GLSL draw
check, it runs Fuzion's new sphere-integral shader on your GPU
(`unit.SphereIntegralGLSL`). If the install fails, continue: those checks are
then skipped, not failed.

## 4. Goo source files for two comparisons (optional, recommended)

Three checks read files from Goo Engine's source code:

- the sphere-integral check compares Fuzion with Goo's own 64 × 64 table;
- the Twirl check compares with Goo's node GLSL;
- the motion-blur check confirms which setting Goo's legacy EEVEE reads.

Neither file is copied into Fuzion; they are only read while the tests run.
This fetches only the history tip and the files of the two folders needed,
not the whole Goo repository:

```powershell
git clone --filter=blob:none --no-checkout --depth 1 --branch goo-engine-v4.4-release https://github.com/dillongoostudios/goo-engine $GooSrc
```
```powershell
git -C $GooSrc sparse-checkout set source/blender/draw/engines/eevee_next source/blender/draw/engines/gooengine source/blender/gpu/shaders/material
```
```powershell
git -C $GooSrc checkout
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The commit should be `745be868b640f48373f3c165b5ed3761bdf7fc57`, the one
Fuzion was measured against. If it is newer, Goo has updated the branch since.
Continue anyway, and send the commit with the results.

If you skip this step, leave `--goo-source $GooSrc` out of the command in
step 6. The two comparisons are then skipped.

## 5. Which GPU will Krom use? (look only)

Krom asks the graphics driver for the high-performance GPU, and the suite
records which GPU each Krom run actually used. To see in advance what Windows
will pick:

```powershell
nvidia-smi -L
```

This should list the RTX 5070 Laptop GPU. If the command is not found, the
suite identifies the GPU without it.

Then open **Settings → System → Display → Graphics**. If `Krom.exe` is listed
there with the power-saving (Intel) setting, note it. Do not change it yet;
step 8 says what to do if the run used the Intel GPU.

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

This run has about twice as many scenes as the Phase 2 runs, so expect it to
take about twice as long. Do not click into Krom windows while it runs.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| gameplay (3) | As before: ground, crate, box and character, then Level2 and close |
| Twirl | The twisted black-and-white checker, about 4 s |
| `lit_transfer` | Two rows of 32 grey squares, black to white on top and black to dark grey below, about 4 s |
| `lit_states` | Ground, crate, the character and two lights. The view changes for a few frames at a time as a light moves, changes colour and turns, and the arm takes a fixed pose |
| `perf_lights_1`, `_4`, `_16` | A 1920×1080 window with 25 cubes on a ground plane, lit by a sun and 1, 4 or 16 point lights, for about 11 s each. On a high-DPI display the window can be larger than the screen; that is fine |

Note if a window stays black, closes early, or shows an error dialog.

**Exit code** (`$LASTEXITCODE`): 0 means no failures, 1 failures, 2 a usage error.

## 7. Read the results

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**.
- **XFAIL** lines are the stock copy showing C10 and C12, as before.
- **SKIP** is expected only for checks whose optional input is missing:
  moderngl (step 3) or the Goo source (step 4).

**The checks M0 adds:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "parity\.transfer","parity\.states","parity\.goo_settings","identical_output\.(lit|perf|identity)","lit_states\.state","SphereIntegral","LightModel"
```

- `parity.transfer.krom_vs_standard`: every grey square in Krom is within one
  8-bit step of Blender's Standard view transform.
- `parity.transfer.goo_render_vs_standard`: the same for Goo's render.
- `parity.transfer.krom_vs_goo_render`: Krom and Goo within one step of each
  other. This is the M0 acceptance test for colour transfer.
- `parity.transfer.sensitivity_stock_differs`: the stock build, which has no
  Standard option, must **not** pass. This shows the check can fail.
- `runtime.fuzion.lit_states.state_*`: each state was applied in the running
  game:
  - the light moved, changed colour and strength, and turned;
  - the arm holds exported frame 9;
  - the captured image changed.
- `parity.states.goo_renders`: Goo rendered every state. These images are the
  references for M1; they are not compared in M0.
- `parity.goo_settings.*`: lists every setting the reference render changed
  from Goo's default (see `REFERENCE_RENDER_SETTINGS.md`). It fails if this Goo
  build lacks one of them.
- `regression.identical_output.identity_*` and the `lit_*` and `perf_*`
  scenes: byte-identical to stock, apart from the documented C2, C12 and C9
  differences.
- `unit.SphereIntegralGLSL` and `unit.LightModel.test_goo_table`: the
  sphere-integral shader on your GPU, compared with Goo's table.

## 8. GPU and frame times

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "runtime\.gpu","perf\.perf_lights"
```

- `runtime.gpu` names the adapter each Krom run rendered on: the adapter that
  holds Krom's GPU memory, from Windows' per-process GPU counters, matched to
  the DXGI adapter list. On a laptop with two GPUs the integrated GPU also
  works for Krom (it shows the frames on the built-in display), so engine
  load alone does not decide. `nvidia-smi` is a second signal. Runs that end
  before the sample are listed as not sampled.
- `perf.perf_lights_1`, `_4` and `_16` give frame times with VSync off, stock
  vs Fuzion, and the GPU.

**If `runtime.gpu` names the Intel GPU by memory** (or says it could not identify one):

1. In **Settings → System → Display → Graphics**, add
   `$Sdk\Krom\Krom.exe` and `$Stock\Krom\Krom.exe` and set both to **High
   performance**. To print the two paths:

   ```powershell
   "$Sdk\Krom\Krom.exe"; "$Stock\Krom\Krom.exe"
   ```

2. Rerun only the frame-time scenes into a separate folder:

   ```powershell
   py tools\tests\run_tests.py --blender $Goo `
       --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
       --work "$Work-perf" --compile --run --phases perf_lights_1,perf_lights_4,perf_lights_16
   ```

   and send that folder's `RESULTS.md` and `results.json` as well.

## 9. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 10. Send the results back

From `$Results`:

- `RESULTS.md`, `results.json`, `junit.xml`
- `fuzion\lit_transfer\capture.ppm` and `stock\lit_transfer\capture.ppm`
- `parity\transfer_goo_render.png` and `parity\states_goo_render.*.png`
- `parity\*_goo_render.png.json`: the settings record of each Goo render
- `fuzion\lit_states\capture.ppm.states.json` and the state captures
  `fuzion\lit_states\capture.ppm.*.ppm`
- `fuzion\perf_lights_*\capture.ppm.perf.json` and
  `stock\perf_lights_*\capture.ppm.perf.json`
- the Goo source commit from step 4, if you used it
- a note of what the Krom windows showed (step 6)

Or commit them:

```powershell
$Dest = "$Repo\docs\phase3\test-results\goo-4.4.3-windows-m0"
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item "$Results\RESULTS.md","$Results\results.json","$Results\junit.xml" $Dest
Copy-Item "$Results\fuzion\lit_transfer\capture.ppm" "$Dest\lit_transfer.fuzion.capture.ppm"
Copy-Item "$Results\stock\lit_transfer\capture.ppm" "$Dest\lit_transfer.stock.capture.ppm"
Copy-Item "$Results\parity\*_goo_render*.png","$Results\parity\*_goo_render.png.json" $Dest
Copy-Item "$Results\fuzion\lit_states\capture.ppm.*" $Dest
Get-ChildItem "$Results\*\perf_lights_*\capture.ppm.perf.json" | ForEach-Object { Copy-Item $_.FullName "$Dest\$($_.Directory.Parent.Name).$($_.Directory.Name).perf.json" }
```
```powershell
git -C $Repo add docs/phase3/test-results/goo-4.4.3-windows-m0
```
```powershell
git -C $Repo commit -m "Windows results: Phase 3 M0"
```
```powershell
git -C $Repo push origin HEAD
```

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json` and any
`krom-cwd\stderr.txt`.

## 11. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
  Nothing in M0 changes how AV TEST looks: the Standard option only applies
  when a project selects it.
- **Your Fuzion Goo profile**, if you set one up with `fuzion_profile.py`,
  still points at `FuzionSDK-c12`. Point it at `$Sdk` when you want to try
  the Standard (sRGB) tonemap in your own scenes.
- **Older SDK folders.** Keep them until M1 passes. Rename rather than delete,
  and never run a delete command on `$Original`.
