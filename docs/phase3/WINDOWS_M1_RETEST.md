# Windows retest, Phase 3 milestone M1

PowerShell steps to:

- build a new Fuzion SDK with SDK patch **0010** (C14: clustered lights with an
  orthographic camera) and the updated Fuzion extension;
- run the full suite again with Goo Engine 4.4.3;
- check the four failures of the first M1 run and the new checks.

M1 is complete when this run reports **0 failures on the Fuzion SDK**. What
changed and why: `M1_RETEST_ANALYSIS.md`.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder, `C:\Fuzion\FuzionSDK-m1b`, is created.
  `C:\Fuzion\FuzionSDK-m1` and the older SDK folders are not touched, and the
  builder refuses to write into a folder that already exists.
- Results go into a new folder, `C:\Fuzion\TestResults-m1b`.
- No Windows setting is changed by any command here.

**Why a new SDK.** Patch 0010 changes Iron's runtime code
(`LightObject.hx`), and the extension inside the SDK changed. Reusing
`FuzionSDK-m1` would test the old code, and the suite would fail
`sdk.fuzion_built_from_these_patches`.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes, as before: laptop on power, Windows power mode
  **Best performance**, GPU-heavy programs closed.

Set these variables in the PowerShell window you will use. Use the same
paths as in your M1 run for `$Original`, `$Goo` and `$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m1b"            # NEW Fuzion SDK, created in step 2
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-m1b"          # NEW results folder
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

Check that the retest is there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\docs\phase3\M1_RETEST_ANALYSIS.md"
```

There must be ten patches, `0001` to `0010`, and the second command must
print `True`. If not, `main` does not have the retest yet: merge the branch
first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

The builder copies your original SDK (only reading it), applies the ten
patches as git commits and installs the Fuzion extension and runtime
library. It needs about as much disk space as your original SDK.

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

This lists the base, the ten patches (the newest is
`Cull clustered lights correctly for orthographic cameras (Fuzion C14)`) and
the extension install.

```powershell
Select-String -Path "$Sdk\armory\Sources\iron\object\LightObject.hx" -Pattern "Fuzion C14"
```

This must print one line: the patched Iron source.

## 3. Python packages and the Goo source

Unchanged since M1. Check both packages are still installed in the Python
that runs the suite, and the Goo source folder is at the same commit:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

It takes about as long as your M1 run. Do not click into Krom windows while
it runs.

**Please watch the Krom windows of these scenes** and note what they show:

| Scene | What changed | What the window should show |
|---|---|---|
| `lit_s2r_atlas_deferred` | C14 fixed | A ball casting shadows onto a square, lit by a sun, **two point lights and a spot light**. The lighting should visibly change three times (a point light moves, the spot moves, a point light changes colour). In the first M1 run it did not change |
| `lit_s2r_rig_forward` | Normals, Two-Sided | The character on a ground plane. The body's flat faces show crisp facets, as in Goo, and the open top of the column shows its **inside** instead of the background |
| every other scene | — | As in M1 (`WINDOWS_M1.md` step 6) |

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
- **XFAIL** lines are the stock copy showing C10 and C12, as before.

**The four failures of the first M1 run:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo"
```

All four must be PASS. The rig's `krom_vs_goo` keeps its threshold (at most
1 % of pixels over ΔE_OK 2, in every state).

**The new checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "uploaded_light_uniforms","\.view_vector","skinned_face_normals","\| .c15\."
```

- `headless.fuzion.<scene>.uploaded_light_uniforms_match_every_state_c14`:
  in every state, the game uploaded every point and spot light with the
  authored position and colour. The atlas scene must show 3 lights per state.
- `npr.s2r.<scene>.view_vector`: lit-node shaders compute the view vector per
  fragment (C15 avoided).
- `npr.s2r.lit_s2r_rig_forward.skinned_face_normals`: the skinned shader uses
  the deformed face normals.
- `c15.<side>.<scene>` (INFO): the stock forward shaders that read
  `wposition` before writing it. Expect 3 in `gameplay_forward` on both
  sides, 0 in `gameplay_deferred`.

**The atlas scene against Goo** (it was INFO with 20.6 mean ΔE_OK):

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "parity\.s2r\.lit_s2r_(atlas|shadows|shadowspot|shadowpoint)"
```

These stay INFO until M2's shadow checks. The atlas numbers should now be
close to the other shadowed scenes'. `lit_s2r_shadows_forward` (63 % in the
first run) is not explained yet; the images in step 7 are for that.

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
- a zip of `$Results\parity\s2r`. It now also holds a side-by-side image for
  every Krom-versus-Goo comparison (`*.sbs.png`: Goo | Krom | difference),
  which I need to diagnose the shadowed scenes;
- a note of what the Krom windows showed (step 4).

To make the zip:

```powershell
Compress-Archive -Path "$Results\parity\s2r" -DestinationPath "$Work\s2r.zip"
```

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json` and any
`krom-cwd\stderr.txt`, and the `capture.ppm.*.ppm` files.

## 8. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
  Patches 0007–0009 change nothing for projects without lit-node materials,
  as the identity scenes check on every run. Patch 0010 is a stock-defect fix
  in Iron that is compiled into every game, like patch 0004. It changes
  behaviour only while a camera is set to Orthographic in a scene with
  clustered point or spot lights; the gameplay test scenes use perspective
  cameras and are unchanged. If AV TEST uses an orthographic camera, point
  and spot lights that stock Armory dropped may start to appear.
- **Older SDK folders.** Keep `FuzionSDK-m1` until this run passes. Rename
  rather than delete, and never run a delete command on `$Original`.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
