# Windows retest: C10 fix and the Phase 2 runtime baseline

Exact PowerShell steps to:

- take the C10 fix
- build a new Fuzion SDK from your installed ArmorySDK-2026-2
- run the full suite with Goo Engine 4.4.3, including the Krom runs
- check the results

Background is in `RUNTIME_FAILURE_ANALYSIS.md`.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- Your existing `C:\Fuzion\FuzionSDK` is not modified or deleted. The new SDK
  goes into a new folder.
- Results go into a new folder, so the 13 December results stay available for
  comparison.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

Close Goo Engine and any Krom window that uses `C:\Fuzion\FuzionSDK` or the
stock test copy.

Set these variables once in the PowerShell window you will use. Replace the
two placeholders with your real paths:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$OldSdk   = "C:\Fuzion\FuzionSDK"                # kept as it is
$NewSdk   = "C:\Fuzion\FuzionSDK-c10"            # new Fuzion SDK (must not exist yet)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the last run, reused
$Work     = "C:\Fuzion\TestResults-c10"          # new results folder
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

The newest commit's subject starts with "Phase 2: fix C10". The patch must be
there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```

This lists four patches, `0001` to `0004`. `0004` is
`0004-Load-JSON-scene-data-into-typed-arrays-Fuzion-C10.patch`.

## 2. Python packages, in the Python that runs the suite

The suite runs with the `py` launcher's default Python. Install numpy into
that same Python:

```powershell
py -c "import sys; print(sys.executable)"
```
```powershell
py -m pip install --upgrade numpy
```
```powershell
py -m pip install moderngl
```
```powershell
py -c "import numpy; print('numpy', numpy.__version__)"
```

`moderngl` is optional; it enables the GLSL draw check. If its install fails,
continue without it.

## 3. Build a new Fuzion SDK next to the old one

**Why a new folder, not an update in place**

- `make_fuzion_sdk.py` builds a copy from your original SDK and applies all
  four patches as git commits. It records what it applied, so the suite can
  prove which patches a build used.
- It refuses to write into an existing folder. That way an earlier SDK is
  never half-updated.
- Keep `C:\Fuzion\FuzionSDK` until the new SDK has passed (step 9).

**Disk space.** The new folder is as large as your installed SDK. Check the
free space first:

```powershell
"{0:N1} GB SDK" -f ((Get-ChildItem $Original -Recurse -File | Measure-Object Length -Sum).Sum / 1GB)
```
```powershell
Get-PSDrive C
```

**Build it** (this only reads `$Original`):

```powershell
py tools\sdk\make_fuzion_sdk.py --source $Original --dest $NewSdk
```

It reports any file the patches touch that differs from upstream 26.02. It
should report none. If it reports some, send me the output before continuing.

## 4. Check that the new SDK contains the fix

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $NewSdk --verify
```

Expected: `SDK copy intact: YES`.

```powershell
git -C $NewSdk log --oneline
```

Expected: six commits:

- `Base: ArmorySDK-2026-2 as installed`
- the four patch commits, including `Load JSON scene data into typed arrays (Fuzion C10)`
- `Install fuzion_armory extension (...)`

The Iron source that will be compiled is `armory\Sources\iron` inside this
SDK. `class Probe` is in `WorldData.hx`; there is no `Probe.hx`.

```powershell
Select-String -Path "$NewSdk\armory\Sources\iron\data\WorldData.hx" -Pattern "class Probe","parseJsonSceneRaw"
```
```powershell
Select-String -Path "$NewSdk\armory\Sources\iron\data\Data.hx" -Pattern "public static function parseJsonSceneRaw"
```

Each command must print matching lines.

Check the toolchain (read-only):

```powershell
py tools\sdk\check_toolchain.py --sdk $NewSdk --run-versions
```

## 5. Caches: what to clear, and what not

**Nothing in the SDKs needs clearing.**

- The suite empties each test project's folder before exporting it:
  `<work>\<label>\<side>\<phase>`, including `build_fuzion_baseline`, the old
  `krom.js` and the compiled shaders.
- There is no other build cache.
- The new `$Work` folder starts empty anyway.

**Old `stderr.txt` files.** The previous harness ran Krom inside the SDK
copies' `Krom` folders, so it left `stderr.txt` there. The new harness never
reads those files; it runs Krom in a fresh `krom-cwd` folder per test. Move
them next to the old results so nothing stale is left inside the SDK copies:

```powershell
if (Test-Path "$Stock\Krom\stderr.txt") { Move-Item "$Stock\Krom\stderr.txt" "C:\Fuzion\TestResults\stderr-stock-2026-12-13.txt" }
```
```powershell
if (Test-Path "$OldSdk\Krom\stderr.txt") { Move-Item "$OldSdk\Krom\stderr.txt" "C:\Fuzion\TestResults\stderr-fuzion-2026-12-13.txt" }
```

**The stock copy is reused as it is.**
- `$Stock` is an unmodified copy of your SDK. Reusing it saves another full
  copy.
- To make a fresh one instead, leave out `--stock-sdk $Stock` in step 6. The
  suite then makes `$Work\stock-sdk` from `$Original`.

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $NewSdk `
    --work $Work --compile --run --goo-render
```

**What it does**

- It exports five test projects (`gameplay_forward`, `gameplay_deferred`,
  `gameplay_binary`, `materials`, `npr_twirl`) with your Goo Engine, once per
  SDK.
- It compiles the four game projects with each SDK's khamake and runs them in
  each SDK's Krom with the probe.
- It compiles Iron's loaders with each SDK's Haxe and runs them with the
  SDK's Node.js.
- It renders the Goo reference image.

The first compile is the slowest step. Expect roughly the time of your last
run plus the new `gameplay_binary` phase.

Krom windows open and close by themselves. Do not click into them while the
suite runs: the probe injects its own input.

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
- **XFAIL** lines are the stock copy showing the documented C10 crash on the
  JSON phases. They are expected. They prove the test can detect the defect,
  and do not count as failures.
- A **FAIL** on the stock side (not XFAIL) is a stock problem nobody has
  documented yet. Send it to me; it is not a Fuzion failure.
- **SKIP** should now be only C1 items that do not apply, or the GLSL draw
  check if moderngl is missing.

The C10 results that must pass:

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "c10\.fixed\.","c10\.krom_js_has_fix\.fuzion","sdk\.iron_source_compiled","no_script_exceptions","world_irradiance"
```

## 8. Confirm that no runtime exceptions remain

On Windows, Krom writes script exceptions to `stderr.txt` in its working
folder. For Fuzion that is now `fuzion\<phase>\krom-cwd`. There must be none:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

The probe's output files must exist for each game phase:

```powershell
Get-ChildItem "$Results\fuzion\*\probe.json", "$Results\fuzion\*\probe.json.log", "$Results\fuzion\*\probe.json.level2.json", "$Results\fuzion\*\capture.ppm" | Select-Object FullName, Length
```

Each gameplay phase needs `probe.json`, `probe.json.log`,
`probe.json.level2.json` and `capture.ppm`. `npr_twirl` needs `capture.ppm`.

Check which Iron the game was compiled from:

```powershell
py tools\sdk\which_iron.py --build "$Results\fuzion\gameplay_forward\project\build_fuzion_baseline" --sdk $NewSdk
```

Expected:

- both Iron modules come from `...\FuzionSDK-c10\armory\Sources`
- Kha comes from `...\FuzionSDK-c10\Kha\Sources`
- the Fuzion C10 loader is present
- it prints `OK`

For comparison, the stock build of the same scene shows the original crash:

```powershell
Get-Content "$Results\stock\gameplay_forward\krom-cwd\stderr.txt" -TotalCount 3
```

## 9. Send the results back

Send me these three files from `$Results`: `RESULTS.md`, `results.json` and
`junit.xml`. Alternatively, commit them to the branch:

```powershell
$Dest = "$Repo\docs\phase2\test-results\goo-4.4.3-windows"
New-Item -ItemType Directory -Force $Dest | Out-Null
Copy-Item "$Results\RESULTS.md","$Results\results.json","$Results\junit.xml" $Dest
```
```powershell
git -C $Repo add docs/phase2/test-results/goo-4.4.3-windows
```
```powershell
git -C $Repo commit -m "Windows results: Phase 2 rerun with the C10 fix"
```
```powershell
git -C $Repo push origin claude/gifted-franklin-lva7e6
```

If anything fails, also send:

- `$Results\fuzion\<phase>.log`
- `$Results\fuzion\<phase>\khamake.log`
- `$Results\fuzion\<phase>\krom.log`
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

**Retire the old Fuzion SDK.** Rename it rather than deleting it, until you
are sure nothing refers to it:

```powershell
Rename-Item $OldSdk "FuzionSDK-pre-c10"
```

Never run a delete command on `$Original`.

**AV TEST.** With Armory's default "Binary Scene Data" on (Render Properties
→ Armory Exporter → Data), AV TEST was not affected by C10.
- To check which Iron one of its builds used:

  ```powershell
  py tools\sdk\which_iron.py --build <AV TEST folder>\build_<project name> --sdk <the SDK it uses>
  ```

- A `Libraries\iron` or `Libraries\armory` folder in a project replaces the
  SDK's Iron. `which_iron.py` shows that case as two sources, or as a source
  outside the SDK.
- A `Kha` folder in a project replaces the SDK's Kha. `which_iron.py` notes
  that case.
