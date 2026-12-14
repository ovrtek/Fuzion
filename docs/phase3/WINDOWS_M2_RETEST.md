# Windows rerun, Phase 3 milestone M2 part 1: GLSL shadow check

PowerShell steps to run the full suite again after the fix for the two
`glsl_vs_analytic` failures of your first M2 run, **reusing
`C:\Fuzion\FuzionSDK-m2`**.

M2 part 1 passes when this run reports **0 failures on the Fuzion SDK**. The
cause (harness defect H4) and the fix: `M2_STATUS.md` §7.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- `C:\Fuzion\FuzionSDK-m2` is reused and not changed. Only test tools and
  documents changed: no SDK patch, extension or runtime file (step 2 checks
  this).
- Your first run's folder `C:\Fuzion\TestResults-m2` is not touched.
- The suite writes into a new folder `C:\Fuzion\TestResults-m2b`.
- No Windows setting and no Armory preference is changed by any command here.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes, as before: laptop on power, Windows power mode
  **Best performance**, GPU-heavy programs closed.

Set these variables in the PowerShell window you will use. Use the same
paths as in your first M2 run for `$Original`, `$Goo`, `$Stock` and
`$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m2"             # REUSED Fuzion SDK from the first M2 run
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-m2b"          # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

The fix is pushed to the branch `claude/gifted-franklin-lva7e6` on top of the
current `main` (`713e3ef`, the code your first M2 run used). Merge the branch
into `main` on GitHub as before. Then:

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

Check that the fix is there:

```powershell
Test-Path "$Repo\tools\tests\shadow_bias_gl_check.py"
```

This must print `True`. If not, `main` does not have the fix yet: merge the
branch first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Confirm that `FuzionSDK-m2` can be reused

Nothing that goes into the SDK changed since your first M2 run:

```powershell
git -C $Repo diff --stat 713e3ef HEAD -- sdk engine
```

This must print nothing. Then check the SDK folder itself:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

This must print `SDK copy intact: YES`. If either check fails, stop and send
me the output; do not rebuild or delete the SDK. The suite's own SDK checks
(`sdk.fuzion_built_from_these_patches`, `sdk.fuzion_extension_current`)
confirm the same again in step 4.

## 3. Python packages

Unchanged: numpy and moderngl, in the Python that runs the suite.

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```

Without moderngl the GLSL checks would be skipped, and this rerun needs them
to run.

## 4. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

It takes about as long as your first M2 run. Do not click into Krom windows
while it runs. The Krom windows should look as they did then. Note if a
window stays black, closes early, or shows an error dialog.

**Exit code** (`$LASTEXITCODE`): 0 means no failures, 1 failures, 2 a usage error.

## 5. Read the results

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**.
- The only SKIP should be `lit_s2r_atlas_deferred.glsl_vs_analytic` (the
  GLSL check does not model the atlas), as in the first run.
- **XFAIL** lines are the stock copy showing its known defects, as before.

**The two checks that failed:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "glsl_vs_analytic"
```

- `lit_s2r_shadows_forward.glsl_vs_analytic` and
  `lit_s2r_shadowspot_forward.glsl_vs_analytic` must be PASS.
- Every shadowed scene's line must say **"shadow maps for the direct3d bias
  compiled into the game"**: Krom on Windows is a Direct3D 11 build. The spot
  scene's line should also say "confirmed by fzSpotShadowMatrix,
  fzSunShadowMatrix", and the four-light scene's "confirmed by
  LWVPSpotArray[…]". Scenes whose shadows come only from point lights and
  sun cascades say there was no single sun or spot matrix to confirm it
  with; that is expected. A "not confirmed: …" note is not a failure by
  itself, but please mention it.
- If a line says "opengl" instead, or the check fails with "was uploaded
  with the opengl bias, but the build was read as direct3d" (or the other
  way round), the fix's assumption is wrong for your build. Stop and send
  the results; do not rerun.

The same is recorded in each GLSL render's record:

```powershell
(Get-Content "$Results\parity\s2r\lit_s2r_shadowspot_forward.authored.glsl.ppm.json" -Raw | ConvertFrom-Json).shadows.bias
```

This should show `convention : direct3d` and the two matrices "matches the
compiled direct3d bias".

**Everything that passed in the first run must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "d13\.","d15\.","identical_output","parity\.s2r\.lit_s2r_(shadow|atlas|many|cull)","lit_s2r_rig_forward\.krom_vs_goo"
```

All must be PASS. The frame times (`perf.perf_cull_*`, `perf.d15_cost`, INFO)
should be close to the first run's: 1.770, 1.745 and 1.627 ms, and D15
costs of 0.025 ms (camera) and 0.118 ms (shadow maps).

## 6. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 7. Send the results back

Please send:

- `RESULTS.md`, `results.json`, `junit.xml` from `$Results`;
- the output of the `.shadows.bias` command in step 5;
- a note of anything unusual in the Krom windows.

No `s2r` zip is needed unless a `glsl_vs_analytic` check fails. Then zip it as
before:

```powershell
Compress-Archive -Path "$Results\parity\s2r" -DestinationPath "$Work\s2r-m2b.zip"
```

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json`, any
`krom-cwd\stderr.txt` and the `capture.ppm.*.ppm` files.

## 8. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **Older folders.** Keep `FuzionSDK-m1b` and `C:\Fuzion\TestResults-m2`
  until you have approved part 1. Rename rather than delete, and never run a
  delete command on `$Original`.
- M2 part 2, including the C18 correction (SDK patch 0014, D16 and D17),
  starts only after you approve part 1.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
