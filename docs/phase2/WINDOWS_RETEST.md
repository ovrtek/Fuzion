# Windows retest, round 3: the Phase 2 runtime baseline

Exact PowerShell steps to:

- take this round's fixes: the harness's shader loss (H1), patch 0005 (C12),
  the Node.js 10 fix, and dither off in the Goo render
- build a new Fuzion SDK from your installed ArmorySDK-2026-2, because patch
  0005 changes the SDK
- run the full suite with Goo Engine 4.4.3: Krom runs, headless runs and the
  Goo render
- check the results

Background is in `RUNTIME_ANALYSIS_ROUND3.md`.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- Your existing Fuzion SDK folders are not modified or deleted. The new SDK
  goes into a new folder.
- Results go into a new folder, so the earlier results stay available for
  comparison.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

Close Goo Engine and any Krom window that uses one of the Fuzion SDK copies or
the stock test copy.

Set these variables once in the PowerShell window you will use. Replace the
two placeholders with your real paths:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$OldSdk   = "C:\Fuzion\FuzionSDK-c10-new"        # last round's SDK, kept as it is
$NewSdk   = "C:\Fuzion\FuzionSDK-c12"            # new Fuzion SDK (must not exist yet)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$Work     = "C:\Fuzion\TestResults-c12"          # new results folder
Set-Location $Repo
```

The steps below use these variables, so run them all in the same window.

## 1. Update the Fuzion checkout

```powershell
git -C $Repo status --short
```

This must print nothing. If it lists files you changed, keep them with
`git -C $Repo stash` before continuing. Then:

```powershell
git -C $Repo fetch origin claude/gifted-franklin-lva7e6
```
```powershell
git -C $Repo checkout claude/gifted-franklin-lva7e6
```
```powershell
git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6
```
```powershell
git -C $Repo log -3 --oneline
```

The newest commit's subject starts with "Phase 2 round 3". The new patch must
be there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```

This lists five patches, `0001` to `0005`. `0005` is
`0005-Restore-the-scene-frame-after-exporting-bone-actions-Fuzion-C12.patch`.

## 2. Python packages, in the Python that runs the suite

numpy was installed last time. Check it, and optionally add `moderngl`, which
enables the GLSL draw check:

```powershell
py -c "import numpy; print('numpy', numpy.__version__)"
```
```powershell
py -m pip install moderngl
```

If the `moderngl` install fails, continue without it; that check is then
skipped.

## 3. Build a new Fuzion SDK next to the old ones

**Why a new SDK.** Patch 0005 changes Armory's exporter. `make_fuzion_sdk.py`
builds a fresh copy from your original SDK and applies all five patches as git
commits. It refuses to write into an existing folder, so no SDK is ever
half-updated.

**Disk space.** Each SDK copy is as large as your installed SDK. Check the
free space first:

```powershell
"{0:N1} GB SDK" -f ((Get-ChildItem $Original -Recurse -File | Measure-Object Length -Sum).Sum / 1GB)
```
```powershell
Get-PSDrive C
```

If space is short, you may remove an older Fuzion SDK copy that nothing uses
any more, such as `C:\Fuzion\FuzionSDK`. Rename it first, check that Goo
Engine still opens your projects, and only then delete it. Never delete
`$Original` or `$Stock`.

**Build it** (this only reads `$Original`):

```powershell
py tools\sdk\make_fuzion_sdk.py --source $Original --dest $NewSdk
```

It reports any file the patches touch that differs from upstream 26.02. It
should report none. If it reports some, send me the output before continuing.

## 4. Check the new SDK

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $NewSdk --verify
```

Expected: `SDK copy intact: YES`.

```powershell
git -C $NewSdk log --oneline
```

Expected: seven commits:

- `Base: ArmorySDK-2026-2 as installed`
- the five patch commits, the newest being
  `Restore the scene frame after exporting bone actions (Fuzion C12)`
- `Install fuzion_armory extension (...)`

The C12 and C10 fixes must be in the files that are used:

```powershell
Select-String -Path "$NewSdk\armory\blender\arm\exporter.py" -Pattern "orig_frame"
```
```powershell
Select-String -Path "$NewSdk\armory\Sources\iron\data\Data.hx" -Pattern "public static function parseJsonSceneRaw"
```

Each command must print matching lines (the first one three).

## 5. Caches: nothing to clear

- The suite empties each test project's folder before exporting it, including
  `build_fuzion_baseline`, the old `krom.js` and the compiled shaders.
- There is no other build cache, and the new `$Work` folder starts empty.
- The stock copy `$Stock` is reused as it is: it is the unmodified reference,
  and the suite checks that it is still intact. To make a fresh one instead,
  leave out `--stock-sdk $Stock` in step 6.

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $NewSdk `
    --work $Work --compile --run --headless --goo-render
```

**What it does**

- It exports five test projects (`gameplay_forward`, `gameplay_deferred`,
  `gameplay_binary`, `materials`, `npr_twirl`) with your Goo Engine, once per
  SDK.
- After each export it checks that every file the scenes refer to was written
  (new).
- It compiles the four game projects with each SDK's khamake.
- It runs each build twice:
  - **headless** under the SDK's Node.js (new; no window, takes seconds)
  - **in the SDK's Krom** with the probe
- It compiles Iron's loaders with each SDK's Haxe and runs them with the SDK's
  Node.js.
- It renders the Goo reference image, now with dithering off.

Krom windows open and close by themselves. Do not click into them while the
suite runs: the probe injects its own input.

**Please watch the Krom windows once** and note what they show:

- The gameplay scenes should show a ground plane, a crate, a box and the
  character.
- The Twirl scene should show a black-and-white checker twisted around the
  centre.
- Note if a window stays black, or if any error dialog appears.

**Exit code** (shown by `$LASTEXITCODE`): 0 means no failures, 1 means
failures, 2 means a usage error.

## 7. Read the results

The results folder is named after the Blender build. For your Goo binary it
is `goo-4.4.3-Goo-Engine`.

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
  fixes. They are expected and do not count as failures:
  - C10 on the JSON phases (`gameplay_forward`, `gameplay_deferred`,
    `npr_twirl`), in the Krom runs, the headless runs and the Iron loader
    test;
  - C12 on the physics check (`physics_fall`) of stock `gameplay_binary`.
- A **FAIL** on the stock side (not XFAIL) is a stock problem nobody has
  documented yet. Send it to me; it is not a Fuzion failure.
- **SKIP** should only be the GLSL draw check, if moderngl is missing.

The results that decide this round:

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "references_complete","render_path_draws","game_started","frame_captured","c10\.fixed\.","c12\.","world_irradiance","krom_vs_analytic","goo_render_vs_analytic"
```

- `export.fuzion.*.references_complete`: every exported file present.
- `headless.fuzion.*` and `runtime.fuzion.*`: game started, render path drew,
  gameplay checks passed.
- `runtime.fuzion.*.frame_captured`: a captured frame that is not a single
  colour.
- `c10.fixed.*` and `c12.fixed.*` pass; `c12.reproduced_on_stock.*` pass.
- `parity.twirl.krom_vs_analytic` and `parity.twirl.goo_render_vs_analytic`:
  the two image comparisons. If either fails, the detail gives the numbers;
  please send the images listed in step 9.

## 8. Confirm that no runtime exceptions remain

On Windows, Krom writes script exceptions to `stderr.txt` in its working
folder. For Fuzion that is `fuzion\<phase>\krom-cwd`. There must be none:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

The probe's output files must exist for each game phase:

```powershell
Get-ChildItem "$Results\fuzion\*\probe.json", "$Results\fuzion\*\probe.json.log", "$Results\fuzion\*\probe.json.level2.json", "$Results\fuzion\*\capture.ppm", "$Results\fuzion\*\capture.ppm.diag.json" | Select-Object FullName, Length
```

- Each gameplay phase needs `probe.json`, `probe.json.log`,
  `probe.json.level2.json`, `capture.ppm` and `capture.ppm.diag.json`.
- `npr_twirl` needs `capture.ppm` and `capture.ppm.diag.json`.

The probe log now holds every line the game wrote. No asset may be missing:

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 9. Send the results back

Send me these files from `$Results`:

- `RESULTS.md`, `results.json` and `junit.xml`
- `fuzion\npr_twirl\capture.ppm` and `fuzion\npr_twirl\capture.ppm.diag.json`
- `parity\twirl_goo_render.png`, if it exists
- a note of what the Krom windows showed (step 6)

Alternatively, commit them to the branch:

```powershell
$Dest = "$Repo\docs\phase2\test-results\goo-4.4.3-windows-round3"
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item "$Results\RESULTS.md","$Results\results.json","$Results\junit.xml" $Dest
Copy-Item "$Results\fuzion\npr_twirl\capture.ppm","$Results\fuzion\npr_twirl\capture.ppm.diag.json" $Dest
if (Test-Path "$Results\parity\twirl_goo_render.png") { Copy-Item "$Results\parity\twirl_goo_render.png" $Dest }
```
```powershell
git -C $Repo add docs/phase2/test-results/goo-4.4.3-windows-round3
```
```powershell
git -C $Repo commit -m "Windows results: Phase 2 round 3 rerun"
```
```powershell
git -C $Repo push origin claude/gifted-franklin-lva7e6
```

If anything fails, also send for that phase:

- `$Results\fuzion\<phase>.log`
- `$Results\fuzion\<phase>\khamake.log`
- `$Results\fuzion\<phase>\krom.log` and `probe.json.log` (or `capture.ppm.log`)
- `$Results\fuzion\<phase>\headless\report.json`
- any `stderr.txt`

## 10. After the run passes

**Point your separate Fuzion Goo profile at the new SDK**, if you set one up
with `fuzion_profile.py`. `--force-setup` is needed, because the profile
otherwise keeps its first SDK path:

```powershell
py tools\sdk\fuzion_profile.py --blender $Goo --sdk $NewSdk --profile C:\Fuzion\GooProfile --force-setup
```

- Replace `C:\Fuzion\GooProfile` with the profile folder you used before.
  If you never set one up, skip this step.
- The command then starts Goo Engine with that profile. Add `--setup-only` to
  only update the profile.
- Your normal Goo Engine profile and the stable AV TEST setup are not touched
  by any of this.

**Retire the older Fuzion SDKs.** Rename them rather than deleting them, until
you are sure nothing refers to them:

```powershell
Rename-Item $OldSdk "FuzionSDK-c10-retired"
```

Never run a delete command on `$Original`.

**AV TEST and C12.** C12 is in stock Armory's exporter, so the AV TEST setup
on the original SDK has it: objects exported after an animated rig carry the
rig's last baked frame when they are animated, simulated or constrained. To
see whether AV TEST is affected, open a *copy* of the project in the Fuzion
profile (patch 0005) and compare the starting positions of its moving objects
with the original setup. The stable AV TEST branch stays on the original SDK
(requirement 12).
