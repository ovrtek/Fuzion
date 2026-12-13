# Windows retest, Phase 3 milestone M0

The first M0 run had 3 failures on the Fuzion SDK: `parity.goo_settings.*`
asked for `eevee.use_motion_blur`, a setting that Blender 4.2 removed. Its GPU
attribution was also wrong. Both were test-harness faults
(`M0_STATUS.md` §4). This retest checks the fixes and completes M0.

**Only test-harness files changed** (`tools/`), so you can **reuse
`C:\Fuzion\FuzionSDK-m0`**. Step 2 confirms it. Nothing in `sdk/` (the patch
series) or `engine/` (the extension installed into the SDK, and the probe
compiled into the test games) changed since `f506d8f`, the commit that SDK
was built from.

M0 is complete when this run reports **0 failures on the Fuzion SDK**.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read
  (`sdk.original_unchanged` checks this again).
- `C:\Fuzion\FuzionSDK-m0` is only read; no new SDK is built.
- Results go into a new folder. Your first M0 results are kept.
- No Windows setting is changed. In particular, leave Krom's graphics
  preference as it is: this run should show what Windows picks by default.

Use the same PowerShell as before. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes: laptop plugged in, power mode **Best
  performance**, GPU-heavy programs closed, as in the first run.

Set the variables. Use the same paths as in the first M0 run, except
`$Work`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m0"             # reused
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # reused
$GooSrc   = "C:\Fuzion\goo-src"                  # from the first run's step 4
$Work     = "C:\Fuzion\TestResults-m0-retest"    # NEW results folder
Set-Location $Repo
```

```powershell
Test-Path $Work
```

This must print `False`. If it prints `True`, choose another name.

## 1. Update the checkout

The fixes are on the branch `claude/gifted-franklin-lva7e6`, based on the
current `main`. Merge it into `main` on GitHub as before. Then:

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

Check that the fixes are there:

```powershell
Select-String -Path "$Repo\tools\baseline\gpu_info.py" -Pattern "MEMORY_RATIO" -Quiet
```
```powershell
Test-Path "$Repo\docs\phase3\WINDOWS_M0_RETEST.md"
```

Both must print `True`.

## 2. Confirm that `FuzionSDK-m0` can be reused

```powershell
git -C $Repo diff --stat f506d8f49fddd06e48c8f32c9ca68910d5d2f628 HEAD -- sdk engine
```

This must print **nothing**: the patch series and the extension are the same
as when the SDK was built. If it prints any file, stop and tell me; the SDK
would then need rebuilding.

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

This must print `SDK copy intact: YES`. The suite checks the same again
(`sdk.fuzion_built_from_these_patches`, `sdk.fuzion_extension_current`).

## 3. Install `moderngl` in the Python that runs the suite

The first run skipped the sphere-integral check on your GPU because
`moderngl` was missing. That check is one of M0's acceptance criteria.

```powershell
py -c "import sys; print(sys.executable); print(sys.version)"
```
```powershell
py -m pip install moderngl
```
```powershell
py -c "import moderngl, numpy; print('moderngl', moderngl.__version__, 'numpy', numpy.__version__)"
```

The last command must print both versions. If the install fails, send me
its output and continue: the check is then skipped and I record the
llvmpipe measurement as the result, as a documented limitation.

The check runs in `python.exe`, not in Krom, so Windows gives it the
default GPU for Python, normally the Intel GPU on this laptop. That is
fine: the shader must give the same result on either GPU.

## 4. Add Goo's legacy-EEVEE folder to the Goo source checkout

A new unit test reads Goo's motion-blur code to confirm which setting
controls it. This adds that one folder (about 1.5 MB) to the sparse
checkout from the first run:

```powershell
git -C $GooSrc sparse-checkout add source/blender/draw/engines/gooengine
```
```powershell
Test-Path "$GooSrc\source\blender\draw\engines\gooengine\eevee_motion_blur.cc"
```

The second command must print `True`. If you skipped the Goo source in the
first run, leave `--goo-source $GooSrc` out of step 5; the Goo-source tests
are then skipped.

## 5. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

It takes about as long as the first M0 run, plus about half a minute: each
frame-time scene now times 8 s instead of 4 s, so the GPU sample fits inside
the timed window. Do not click into Krom windows while it runs. The windows
should look as in the first run (`WINDOWS_M0.md` step 6); the frame-time
windows stay open about 11 s each.

`$LASTEXITCODE`: 0 means no failures.

## 6. Read the results

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**.
- `parity.goo_settings.transfer`, `.states` and `.twirl` must pass. Their
  detail lists the settings that differ from Goo's defaults and ends with a
  note on motion blur.
- `unit.SphereIntegralGLSL.test_glsl_matches_model` must pass (needs step 3).
- `unit.GooSettings.test_goo_source_reads_r_mblur` must pass (needs step 4).
- **SKIP** is acceptable only for checks whose optional input is missing.

## 7. GPU and frame times

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "runtime\.gpu","perf\.perf_lights"
```

`runtime.gpu` now groups the runs by the adapter that holds Krom's GPU
memory. It should say that Krom rendered on the RTX 5070 Laptop GPU in every
sampled run, with frames shown through the Intel GPU. Short runs that end
before the sample are listed as "not sampled (Krom ended first)"; that is
expected and is not a failure.

This prints, for each frame-time run, the adapter, whether the sample fell
inside the timed window, Krom's CPU load, and each adapter's share:

```powershell
$R = Get-Content "$Results\results.json" -Raw | ConvertFrom-Json
foreach ($p in 'perf_lights_1','perf_lights_4','perf_lights_16') {
  foreach ($side in 'fuzion','stock') {
    $t = $R.perf.$p.$side
    "$p $side : mean $([math]::Round($t.mean_ms,3)) ms; GPU $($t.gpu_adapter); in window $($t.gpu_sampled_in_window); Krom CPU $($t.krom_cpu_percent_of_one_core) % of one core"
    $t.gpu_per_adapter | Format-Table adapter, outputs, '3d_pct', dedicated_mb, shared_mb -AutoSize | Out-String
  }
}
```

What I expect, to be confirmed by your numbers:

- The **RTX 5070** holds hundreds of MB of Krom's memory and has 0
  `outputs`.
- The **Intel GPU** has 1 output (the built-in display) and holds only a
  few frame-sized buffers.
- Intel's `3d_pct` can still be higher than the RTX's in `perf_lights_4` and
  `_16`.
- Krom's CPU load is near 100 % of one core in `perf_lights_4` and `_16`,
  which would confirm that those frames are limited by Armory's per-frame
  light clustering on the CPU.

If `runtime.gpu` names the Intel GPU **by memory**, Krom really rendered on
it. Then follow `WINDOWS_M0.md` step 8 (set both `Krom.exe` files to High
performance and rerun only the frame-time scenes into `"$Work-perf"`).

## 8. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```
```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

Both must print nothing.

## 9. Send the results back

From `$Results`: `RESULTS.md`, `results.json` and `junit.xml`, plus a short
note of anything unusual in the Krom windows. `results.json` now holds the
per-adapter GPU data, so the separate `perf.json` files are not needed.

Or commit them:

```powershell
$Dest = "$Repo\docs\phase3\test-results\goo-4.4.3-windows-m0-retest"
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item "$Results\RESULTS.md","$Results\results.json","$Results\junit.xml" $Dest
```
```powershell
git -C $Repo add docs/phase3/test-results/goo-4.4.3-windows-m0-retest
```
```powershell
git -C $Repo commit -m "Windows results: Phase 3 M0 retest"
```
```powershell
git -C $Repo push origin HEAD
```

## 10. Afterwards

- Keep `C:\Fuzion\FuzionSDK-m0`; M1 builds a new SDK beside it.
- The AV TEST setup stays on your original SDK (requirement 12).

Provenance: original Fuzion documentation.
