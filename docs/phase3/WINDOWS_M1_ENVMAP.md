# Windows rerun, Phase 3 milestone M1: radiance-map comparison

PowerShell steps to:

- check, with a small tool, where the radiance-map differences of your M1
  retest come from (about 2 minutes);
- run the full suite again with the corrected comparison, **reusing
  `C:\Fuzion\FuzionSDK-m1b`**.

M1 is complete when this run reports **0 failures on the Fuzion SDK**. What
changed and why: `M1_RETEST_ANALYSIS.md` §9.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- `C:\Fuzion\FuzionSDK-m1b` is reused and not changed. Only test tools
  changed: no SDK patch, extension or runtime file (step 2 checks this).
- Your retest's results folder `C:\Fuzion\TestResults-m1b` is only read.
- The tool writes into a new folder `C:\Fuzion\envmap-repeat-m1b`, and the
  suite into a new folder `C:\Fuzion\TestResults-m1c`.
- No Windows setting and no Armory preference is changed by any command here.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes, as before: laptop on power, Windows power mode
  **Best performance**, GPU-heavy programs closed.

Set these variables in the PowerShell window you will use. Use the same
paths as in your M1 retest for `$Original`, `$Goo`, `$Stock` and `$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m1b"            # REUSED Fuzion SDK from the retest
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Prev     = "C:\Fuzion\TestResults-m1b"          # your retest's results (only read)
$Repeat   = "C:\Fuzion\envmap-repeat-m1b"        # NEW folder for step 3
$Work     = "C:\Fuzion\TestResults-m1c"          # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

The change is pushed to the branch `claude/gifted-franklin-lva7e6` on top of
the current `main` (`fe65b64`, the code your retest ran). Merge the branch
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

Check that the change is there:

```powershell
Test-Path "$Repo\tools\baseline\envmap_repeat.py"
```

This must print `True`. If not, `main` does not have the change yet: merge
the branch first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Confirm that `FuzionSDK-m1b` can be reused

Nothing that goes into the SDK changed since your retest:

```powershell
git -C $Repo diff --stat fe65b64 HEAD -- sdk engine
```

This must print nothing. Then check the SDK folder itself:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

This must print `SDK copy intact: YES`. If either check fails, stop and send
me the output; do not rebuild or delete the SDK.

## 3. Check where the radiance-map differences come from

`tools\baseline\envmap_repeat.py` repeats the part of Armory's export that
makes the radiance maps. It runs the SDK's own cmft and kraffiti with
Armory's exact arguments on the input map your retest exported:

- 6 times with OpenCL on (Armory's default);
- 6 times with OpenCL off;
- then it converts one result to JPEG 5 more times with kraffiti.

It writes only into `$Repeat`. It takes about 1–2 minutes.

```powershell
Test-Path $Repeat
```

This must print `False`. If it prints `True`, choose another name for `$Repeat`.

```powershell
py tools\baseline\envmap_repeat.py --sdk $Sdk `
    --results "$Prev\goo-4.4.3-Goo-Engine" --phase gameplay_forward --out $Repeat
```

It prints one line per run (how many mip-0 faces the GPU and the CPU threads
filtered, and short hashes of the results), then a verdict. The full report
is `$Repeat\ENVMAP_REPEAT.md`. What the verdict means is in
`M1_RETEST_ANALYSIS.md` §9.6. In short:

- **Expected:** with OpenCL on, the `.hdr` results vary between runs and the
  GPU/CPU face counts vary with them; with OpenCL off, every run is
  identical; kraffiti's repeated conversions are identical.
- **If nothing varies in 6 runs**, run it again with `--runs 20` into
  another new folder.
- **If a run stops after 300 s** ("cmft did not finish"), cmft hung on
  OpenCL. Armory warns about this (Armory issue 2760). Send me the output.

Your retest's results folder may have another name than
`goo-4.4.3-Goo-Engine`. Check with `Get-ChildItem $Prev -Directory`.

## 4. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

It takes about as long as your retest. Do not click into Krom windows while
it runs. The Krom windows should look as they did in the retest. Note if a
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
- **XFAIL** lines are the stock copy showing C10 and C12, as before.

**The radiance-map comparison:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "envmap_generator_identical","envmap_cmft_jitter","identical_output"
```

- `sdk.envmap_generator_identical` (INFO) must begin with `identical:`. It
  lists the 3 Armory probe scripts, the cmft files and the kraffiti binaries
  found in both SDKs. If it says `NOT identical`, every radiance map must
  still match byte for byte, so a jitter difference would fail.
- `regression.envmap_cmft_jitter.<scene>` (INFO) appears only for scenes
  whose radiance maps differed this time. It gives the pixel count, the
  largest and mean difference and the region. There may be none: the effect
  is intermittent.
- Every `regression.identical_output.<scene>` must be PASS.

**The retest's fixes must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo"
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
- `ENVMAP_REPEAT.md` and `envmap_repeat.json` from `$Repeat`;
- a note of anything unusual in the Krom windows.

No `s2r` zip is needed this time. The retest's zip is enough for the M2
shadow work.

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json` and any
`krom-cwd\stderr.txt`, and the `capture.ppm.*.ppm` files.

## 8. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12),
  as before.
- **Older SDK and results folders.** `FuzionSDK-m1` and the older results
  folders are no longer needed for M1, but keep them until you have approved
  M1. Rename rather than delete, and never run a delete command on
  `$Original`.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
