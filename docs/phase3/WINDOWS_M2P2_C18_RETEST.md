# Windows retest, Phase 3 M2 part 2, step 1: the C18 correction (run 2)

PowerShell steps to rerun the full suite on the **same SDK** as your first
C18 run (`C:\Fuzion\FuzionSDK-c18`), after the test-harness fixes for its 14
failures (`M2_STATUS.md` §13.2–13.3):

- **H5:** the export-only Goo-free identity scenes no longer get run-time
  camera checks (2 failures).
- **C20, a stock Armory defect:** Armory's World background cannot fill an
  orthographic view, which caused the 12 image failures. The eight C18
  scenes now use Armory's **Clear** background, and a new pair of scenes
  (`lit_s2r_orthoworld_*`) keeps the World background to measure C20.

Nothing that goes into the SDK changed, so the SDK is **not** rebuilt. This
step passes when the run reports **0 failures on the Fuzion SDK**. Toon BSDF,
Shader Info, per-node light groups and Self Shadows wait for it.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations, `FuzionSDK-c18` and
  `FuzionSDK-m2` are only read. The suite checks the original SDK again
  (`sdk.original_unchanged`) and the Fuzion SDK copy
  (`sdk.fuzion_copy_intact_after_run`).
- Results go into a **new** folder, `C:\Fuzion\TestResults-c18b`. Your first
  C18 results stay where they are.
- No Windows setting and no Armory preference is changed.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed.

Set these variables in the PowerShell window you will use. Use the same
paths as in your first C18 run for `$Original`, `$Goo`, `$Stock` and
`$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-c18"            # the SDK of your first C18 run, reused
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-c18b"         # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

The fixes are pushed to the branch `claude/gifted-franklin-lva7e6` on top of
the current `main`. Merge the branch into `main` on GitHub as before. Then:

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
Test-Path "$Repo\tools\investigations\c20_sky_dome.py"
```

This must print `True`. If not, `main` does not have the fix yet: merge the
branch first, or test the branch itself with
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6`.

## 2. Confirm that `FuzionSDK-c18` can be reused

Nothing that goes into the SDK changed since your first C18 run (checkout
`35b97e6`):

```powershell
git -C $Repo diff --stat 35b97e6 HEAD -- sdk engine
```

This must print nothing. Then check the SDK folder itself:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

This must print `SDK copy intact: YES`. If either check fails, stop and send
me the output; do not rebuild or delete the SDK. The suite's own SDK checks
(`sdk.fuzion_built_from_these_patches`, `sdk.fuzion_extension_current`)
confirm the same again in step 4.

## 3. Python packages and Goo source

Unchanged:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

The command is the same as in your first C18 run. It has two more scenes,
`lit_s2r_orthoworld_forward` and `_deferred`, so it takes a little longer.
Do not click into Krom windows while it runs.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| Earlier scenes | As in your first C18 run |
| `lit_s2r_orthoclip_*`, `_orthoshift_*`, `_orthoshiftonly_*`, `_orthooff_*` | As before, but the background where nothing is drawn is now **one flat colour**: dark blue-grey (the world colour) in the forward scenes, black in the deferred ones. **No ring**, and in `camera_forward` no grey disc |
| `lit_s2r_orthoworld_forward` | Like `orthoclip_forward` in your first run, on purpose (stock defect C20): a dark blue-grey ring near the edges, and in `camera_forward` a grey disc left over from the previous view, with the ring crossing the yellow and blue panels |
| `lit_s2r_orthoworld_deferred` | Black background with the ring near the edges; the panels drawn over it |

Note if a window stays black, closes early, or shows an error dialog.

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
- **XFAIL** lines are the stock copy showing its known defects, as before.
- The one documented SKIP (the GLSL check's shadow-atlas limitation) stays.

**The fixed checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "c18\.identity_ortho","\.background \|","parity\.c18\..*\.(empty_krom|krom_vs_analytic|krom_vs_goo)"
```

- No `c18.identity_ortho_*.runtime_camera_*` lines (export-only scenes; H5).
  The identity scenes' export checks (`exported_camera`, `export_notes`,
  `identical_output.identity_ortho_*`) are still there and must pass.
- `c18.<scene>.background`: PASS, `'Clear'` for the eight C18 scenes and
  `'World'` for `orthoworld`.
- `empty_krom`, `krom_vs_analytic`, `krom_vs_goo`: PASS in all eight C18
  scenes, with the **unchanged** pass marks. `empty_krom` now reports the
  world colour as the empty colour in forward and black in deferred.

**C20, measured:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "c20\."
```

- `c20.lit_s2r_orthoworld_forward.sky_dome_as_documented` and `_deferred`:
  PASS means Krom drew Armory's sky ring exactly where Iron's dome mesh puts
  it (at most 1 % of its pixels may differ), and in forward every other empty
  pixel held the previous view. The line lists the pixel counts per state.
  This confirms the stock defect as documented; it does not mean C20 is
  fixed. If it fails, the line says what differs; please send it.

**Everything else must still pass**, as in your first C18 run:

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "identical_output","c18\..*\.(exported_camera|runtime_camera_krom|get_camera_scale_krom)","same_as_setting_off","lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo","d13\.","d15\."
```

All must be PASS.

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
- a zip of `$Results\parity\c18`:

```powershell
Compress-Archive -Path "$Results\parity\c18" -DestinationPath "$Work\c18.zip"
```

- a zip of `$Results\parity\c20` (each C20 capture next to the predicted
  sky ring, for the record of C20):

```powershell
Compress-Archive -Path "$Results\parity\c20" -DestinationPath "$Work\c20.zip"
```

- a note of what the Krom windows showed (step 4).

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json`, any
`krom-cwd\stderr.txt` and the `capture.ppm.*.ppm` files.

## 8. After the run passes

- C18 (step 1 of M2 part 2) is then complete, waiting for your approval.
  Toon BSDF (D18, patch 0015) and Shader Info with per-node light groups and
  Self Shadows follow, each with its own Windows run.
- **The stable AV TEST setup stays on the original SDK** (requirement 12).
  AV TEST's own render path is unchanged by this fix: only the generated
  test projects use the Clear background.
- **Older folders.** Keep `FuzionSDK-m2` and `FuzionSDK-c18`. Rename rather
  than delete, and never run a delete command on `$Original`.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
