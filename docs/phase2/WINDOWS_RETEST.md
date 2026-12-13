# Windows retest, round 4: the Phase 2 runtime baseline

> **Passed on 13 December 2026:** 265 passed, 0 failed, 0 failures on the
> Fuzion SDK (`test-results/goo-4.4.3-windows-round4/`). Kept as the
> procedure for reproducing the Phase 2 validation.

Exact PowerShell steps to:

- take this round's fixes, all in the test harness and its probe:
  - the probe no longer reads render targets through Kha's `getPixels()`
    (C13); that call corrupted Krom's memory on Direct3D 11
  - every run reports how it ended and how far the probe got
- run the full suite again with Goo Engine 4.4.3: Krom runs, headless runs
  and the Goo render
- check the results, including the measurement that confirms or refutes the
  diagnosis

Background is in `RUNTIME_ANALYSIS_ROUND4.md`.

**No new SDK this round.** The SDK patch series is unchanged: still five
patches, and no Armory, Iron or Kha file changed. Your
`C:\Fuzion\FuzionSDK-c12` is reused as it is. The suite checks that it still
matches the patches (`sdk.fuzion_built_from_these_patches`).

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- No SDK folder is modified or deleted.
- Results go into a new folder, so last round's results stay available for
  comparison.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

Close Goo Engine and any Krom window that uses one of the SDK copies.

Set these variables once in the PowerShell window you will use. Replace the
two placeholders with your real paths:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-c12"            # last round's Fuzion SDK, reused unchanged
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$Work     = "C:\Fuzion\TestResults-r4"           # new results folder
Set-Location $Repo
```

The steps below use these variables, so run them all in the same window.

## 1. Update the Fuzion checkout to `main`

Round 4 is pushed to the branch `claude/gifted-franklin-lva7e6`. It is based
on the current `main`, so it merges as a fast-forward. Merge it into `main` on
GitHub as in the earlier rounds. Then:

```powershell
git -C $Repo status --short
```

This must print nothing. If it lists files you changed, keep them with
`git -C $Repo stash` before continuing.

```powershell
git -C $Repo fetch origin
```
```powershell
git -C $Repo checkout main
```
```powershell
git -C $Repo pull --ff-only origin main
```
```powershell
git -C $Repo log -3 --oneline
```

Check that the round-4 probe is there:

```powershell
Select-String -Path "$Repo\engine\haxe\FuzionProbe.hx" -Pattern "function measureRow"
```

This must print one line. If it prints nothing, `main` does not have round 4
yet: merge the branch first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Check the reused Fuzion SDK

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

Expected: `SDK copy intact: YES`.

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```

This lists the same five patches as last round, `0001` to `0005`.

## 3. Python packages, in the Python that runs the suite

```powershell
py -c "import numpy; print('numpy', numpy.__version__)"
```

`moderngl` is optional. It enables the GLSL draw check:

```powershell
py -m pip install moderngl
```

If that install fails, continue without it; that check is then skipped.

The Node.js unit tests now use the Fuzion SDK's own Node.js, so they no
longer skip with "no node on PATH".

## 4. Caches: nothing to clear

- The suite empties each test project's folder before exporting it, including
  `build_fuzion_baseline`, the old `krom.js` and the compiled shaders.
- The probe is copied into each test project fresh. Nothing from last round's
  builds is reused.
- The new `$Work` folder starts empty.

## 5. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render
```

Krom windows open and close by themselves. Each run should now last roughly 5
to 15 seconds. Do not click into the windows while the suite runs: the probe
injects its own input.

**Please watch the Krom windows once** and note what they show:

- The gameplay scenes should show a ground plane, a crate, a box and the
  character. After about 3.5 seconds the scene switches to Level2 (a single
  cube) and the window closes.
- The Twirl scene should show a black-and-white checker twisted around the
  centre for about 4 seconds.
- Note if a window stays black, closes early, or if an error dialog appears.

**Exit code** (shown by `$LASTEXITCODE`): 0 means no failures, 1 means
failures, 2 means a usage error.

## 6. Read the results

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
$Results
```
```powershell
Get-Content "$Results\RESULTS.md" -TotalCount 10
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| XFAIL \|","\| SKIP \|"
```

**How to read them**

- **"Failures on the Fuzion SDK"** must be **0**.
- **XFAIL** lines are the stock copy showing a documented defect that Fuzion
  fixes. They are expected:
  - C10 on the JSON phases (`gameplay_forward`, `gameplay_deferred`,
    `npr_twirl`), in Krom, headless and the Iron loader test;
  - C12 on `physics_fall` of stock `gameplay_binary`.
- Stock `gameplay_binary` should now pass everything else. Its four failures
  last round had the same cause as Fuzion's.
- **SKIP** should only be the GLSL draw check, if moderngl is missing.

**New this round.** Every Krom run lists each probe check. A check whose
assertion never ran fails with `not reached:`, followed by how Krom ended (exit
code and time) and the probe's last progress report.

**The results that decide this round:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "runtime\.fuzion\.","krom_vs_analytic","goo_render_vs_analytic","_c13"
```

- `runtime.fuzion.<phase>.krom_quit_by_itself_exit_code_0` passes in all
  four Krom phases.
- Each gameplay check passes in the three gameplay phases:
  - `character_movement`, `traits_keyboard`, `object_animation`,
    `skeletal_animation`
  - `logic_keyboard_spawn`, `physics_fall`, `logic_gamepad_impulse`
  - `mouse_logic_node`, `scene_transition_to_level2`
  - `world_irradiance_equals_the_exported_sh_coefficients`
- `runtime.fuzion.npr_twirl.frame_captured` passes, and its detail shows a
  frame that is not one colour.
- `parity.twirl.krom_vs_analytic` and `parity.twirl.goo_render_vs_analytic`:
  the two image comparisons. If either fails, the detail gives the numbers;
  please send the images listed in step 9.

## 7. Confirm or refute the diagnosis (C13)

The probe now measures how many bytes Krom copies per row of a render target:

```powershell
Get-Content "$Results\fuzion\npr_twirl\capture.ppm.diag.json"
```

Look at `row_bytes_4px`:

- **`copied` greater than 16** means your driver pads rows. Last round's 4×4
  self-test then wrote `getpixels_overrun_4x4` bytes past its buffer, which
  confirms the diagnosis.
- **`copied` equal to 16** means there was no overrun on your GPU. The
  diagnosis is then wrong, and the early ends need another explanation. The
  new details in `RESULTS.md` will show where and how each run ended.

`row_bytes` shows the same for the capture's width. When `copied` is larger
than `tight` there, the probe has de-strided the capture correctly.

## 8. Confirm that no runtime exceptions remain

Krom writes script exceptions to `stderr.txt` in its working folder. For
Fuzion that is `fuzion\<phase>\krom-cwd`. There must be none:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

The probe's output files must exist for each Krom phase:

```powershell
Get-ChildItem "$Results\fuzion\*\probe.json*", "$Results\fuzion\*\capture.ppm*" | Select-Object FullName, Length
```

- **Each gameplay phase needs:**
  - `probe.json`, `probe.json.log`, `probe.json.progress.json`,
    `probe.json.level2.json`
  - `capture.ppm`, `capture.ppm.diag.json`
- **`npr_twirl` needs:**
  - `capture.ppm`, `capture.ppm.diag.json`, `capture.ppm.json` (frame
    timings)
  - `capture.ppm.log`, `capture.ppm.progress.json`

No asset may be missing:

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 9. Send the results back

Send me these files from `$Results`:

- `RESULTS.md`, `results.json` and `junit.xml`. Please include
  `results.json` this time: it holds each run's exit code and progress.
- `fuzion\npr_twirl\capture.ppm` and `fuzion\npr_twirl\capture.ppm.diag.json`
- `fuzion\gameplay_forward\capture.ppm.diag.json`
- `parity\twirl_goo_render.png`, if it exists
- a note of what the Krom windows showed (step 5)

Alternatively, commit them:

```powershell
$Dest = "$Repo\docs\phase2\test-results\goo-4.4.3-windows-round4"
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item "$Results\RESULTS.md","$Results\results.json","$Results\junit.xml" $Dest
Copy-Item "$Results\fuzion\npr_twirl\capture.ppm","$Results\fuzion\npr_twirl\capture.ppm.diag.json" $Dest
Copy-Item "$Results\fuzion\gameplay_forward\capture.ppm.diag.json" "$Dest\gameplay_forward.capture.ppm.diag.json"
if (Test-Path "$Results\parity\twirl_goo_render.png") { Copy-Item "$Results\parity\twirl_goo_render.png" $Dest }
```
```powershell
git -C $Repo add docs/phase2/test-results/goo-4.4.3-windows-round4
```
```powershell
git -C $Repo commit -m "Windows results: Phase 2 round 4 rerun"
```
```powershell
git -C $Repo push origin HEAD
```

**If any Krom run fails**, also send these for that phase, from
`$Results\fuzion\<phase>\`:

- `krom.log`
- `probe.json.log` and `probe.json.progress.json`, or for `npr_twirl`
  `capture.ppm.log` and `capture.ppm.progress.json`
- `headless\report.json`
- any `krom-cwd\stderr.txt`

## 10. Does AV TEST use the affected code? (C13, optional)

C13 is a stock defect. It matters to AV TEST only if the game reads
render-target pixels: through the logic nodes **Get Image Color**, **Write
Image** or **Draw To Image**, or through its own Haxe code.

Search AV TEST's Haxe sources. Armory writes each logic tree as a Haxe file
under the project's `Sources\arm\node` folder when it builds, so build AV
TEST once (Play) before this search. Replace the placeholder with the folder
that holds AV TEST's `.blend` file:

```powershell
$AvTest = "D:\path\to\AV_TEST"
Get-ChildItem "$AvTest\Sources" -Recurse -Filter *.hx | Select-String -Pattern "GetImageColorNode","WriteImageNode","DrawToImageNode","getPixels" | Select-Object -First 20
```

- **No output** means AV TEST does not read render-target pixels, and C13
  cannot affect it.
- **Any line** means it might: send the lines to me.

This search only reads AV TEST's files; it changes nothing.

Searching the compiled `krom.js` would not answer this: debug builds keep
Kha's `getPixels` even when nothing calls it, and with Live Patch on they
include every logic node.

## 11. After the run passes

- **Your Fuzion Goo profile**, if you set one up with `fuzion_profile.py`,
  already points at `$Sdk` from last round. Nothing to change.
- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **Older SDK folders.** Rename them rather than deleting them until you are
  sure nothing refers to them. Never run a delete command on `$Original`.
