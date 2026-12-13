# Windows validation, Phase 3 milestone M1: lit-node materials and Shader to RGB

PowerShell steps to:

- build a new Fuzion SDK with SDK patches 0007–0009 (light data for
  extensions, extension lighting in forward shading, the `fz_forward` pass in
  deferred projects) and the Fuzion runtime library (`armory/Sources/fuzion`);
- run the full suite with Goo Engine 4.4.3, including the sixteen M1 scenes
  (`lit_s2r_*`, listed in step 6);
- check the results.

M1 is complete when this run reports **0 failures on the Fuzion SDK**. The
work it covers is in `M1_STATUS.md`.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder is created. `C:\Fuzion\FuzionSDK-m0` and the older SDK
  folders are not touched, and the builder refuses to write into a folder
  that already exists.
- Results go into a new folder.
- No Windows setting is changed by any command here.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes, as in M0: laptop on power, Windows power mode
  **Best performance**, GPU-heavy programs closed.

Set these variables in the PowerShell window you will use. Replace the two
placeholders with your real paths:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m1"             # NEW Fuzion SDK, created in step 2
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0 (step 4)
$Work     = "C:\Fuzion\TestResults-m1"           # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

M1 is pushed to the branch `claude/gifted-franklin-lva7e6` as one commit on
top of the current `main` (which already has the M0 closing commit, merged as
pull request 7). Merge the branch into `main` on GitHub as before. Then:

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

Check that M1 is there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\engine\Sources\fuzion\Lights.hx"
```

There must be nine patches, `0001` to `0009`, and the second command must
print `True`. If not, `main` does not have M1 yet: merge the branch first. To
test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

Patches 0007–0009 change Armory's exporter, Iron and the deferred render
path, so the SDK must be rebuilt. The builder copies your original SDK (only
reading it), applies the nine patches as git commits and installs the Fuzion
extension and runtime library. It needs about as much disk space as your
original SDK.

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

This lists the base, the nine patches (the newest is
`Draw extension forward contexts in deferred projects (Fuzion M1)`) and the
extension install.

```powershell
Test-Path "$Sdk\armory\Sources\fuzion\Lights.hx"
```

This must print `True`: the runtime half of the light data.

## 3. Python packages

The same as M0. Check that both are still installed in the Python that runs
the suite:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```

If moderngl is missing, `py -m pip install moderngl`. Without it, the M1
checks that draw the generated shaders (`parity.s2r.*.glsl_vs_analytic`) are
skipped, not failed; the Krom and Goo comparisons still run.

## 4. Goo source folder

Reuse the folder from M0 (`$GooSrc`). Check it is still there and at the same
commit:

```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

It should print `745be868b640f48373f3c165b5ed3761bdf7fc57`. If the folder is
gone, repeat step 4 of `WINDOWS_M0.md`, or leave `--goo-source $GooSrc` out
of step 6 (three unit tests are then skipped).

## 5. GPU

No change from M0: all six M0 frame-time runs rendered on the RTX 5070 Laptop
GPU. The suite records the adapter for every run again (`runtime.gpu`).

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

M1 adds sixteen scenes, each built and run on the Fuzion SDK (the stock copy
only exports them: stock Armory rejects Shader to RGB) and rendered by Goo in
four states. Expect the run to take noticeably longer than M0's. Do not click
into Krom windows while it runs.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| gameplay, Twirl, `lit_transfer`, `lit_states`, `perf_lights_*` | As in M0 |
| `lit_s2r_sun_*`, `_point_*`, `_spot_*`, `_lights_*` (forward and deferred) | A 512×512 view from straight above: a warm-coloured ball on a grey square, on a dark blue-grey background. The light changes a few frames at a time as the probe moves, turns or recolours a light. `_spot_*` shows a soft-edged spot of light |
| `lit_s2r_mix_*` | The same view; the ball has an orange-red glow mixed into its lighting |
| `lit_s2r_principled_forward` | The same view; the ball is lit by a sun and a point light with a highlight |
| `lit_s2r_shadows_forward`, `_atlas_deferred`, `_shadowspot_forward`, `_shadowpoint_deferred` | The ball casts shadows onto the square |
| `lit_s2r_rig_forward` | A 640×360 perspective view of the character on a ground plane, lit by a sun and a point light; after a moment the arm holds a fixed pose |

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
- **XFAIL** lines are the stock copy showing C10 and C12, as before. C10 now
  also shows on the stock exports of the forward `lit_s2r_*` scenes, whose
  scene data is JSON.
- **SKIP** is expected only for checks whose optional input is missing.

**The checks M1 adds:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "npr\.s2r","parity\.s2r","identical_output\.lit_s2r","goo_settings\.lit_s2r"
```

- `npr.s2r.<scene>.fuzion_translates`: Fuzion translated Shader to RGB with
  the Fuzion light library and exported the Goo light values.
- `npr.s2r.<scene>.stock_rejects`: stock Armory reports the node as not
  supported. This shows the stock copy is unpatched.
- `regression.identical_output.lit_s2r_*`: apart from the lit-node materials'
  shaders, the export is byte-identical to stock, except for the Fuzion
  light and world fields and context names (and C2, C9 and C12 where they
  apply).
- `parity.s2r.<scene>.glsl_vs_analytic`: the generated shaders, drawn with the
  light values the compiled game uploaded, match the analytic reference.
- `parity.s2r.<scene>.krom_vs_analytic`: the Krom captures match the analytic
  reference.
- `parity.s2r.<scene>.goo_vs_analytic`: Goo's renders match the same
  reference. Together with the line above, this shows which renderer drifted
  if Krom and Goo disagree.
- `parity.s2r.<scene>.krom_vs_goo`: **the M1 acceptance check**: Krom within
  the plan §6.4 tolerances of Goo (mean ΔE_OK × 100 ≤ 1, at most 1 % of
  pixels over 2), in every state. For the four shadowed scenes and the
  Principled scene this is **INFO** with the measured numbers: shadow edges
  get pass marks with `lit_shadows` in M2, and specular is approximate (D10).
- `parity.s2r.<scene>.goo_renders`: Goo rendered every state.
- `parity.goo_settings.lit_s2r_*`: each Goo render's pinned settings.

## 8. GPU and frame times

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "runtime\.gpu","perf\.perf_lights"
```

As in M0. **Correction to M0:** without the shadow-map atlas, Armory lights at
most 4 point and spot lights. The `perf_lights_16` scene has the atlas off, so
it measures 16 lights of which Armory lights 4 (`M1_STATUS.md` §6, decision
D13). Its numbers are still valid as a stock baseline for that scene, and the
exporter now warns about it.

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
- `parity\s2r\`: the analytic references and the comparison heat maps
  (`*.diff.png`) and metrics (`*.json`)
- `parity\lit_s2r_*_goo_render*.png` and `parity\*_goo_render.png.json`
- the Krom state captures `fuzion\lit_s2r_*\capture.ppm.*.ppm` and
  `fuzion\lit_s2r_*\capture.ppm.states.json`
- a note of what the Krom windows showed (step 6)

Or commit them:

```powershell
$Dest = "$Repo\docs\phase3\test-results\goo-4.4.3-windows-m1"
New-Item -ItemType Directory -Force "$Dest\s2r","$Dest\goo","$Dest\krom" | Out-Null
Copy-Item "$Results\RESULTS.md","$Results\results.json","$Results\junit.xml" $Dest
Copy-Item "$Results\parity\s2r\*" "$Dest\s2r"
Copy-Item "$Results\parity\*_goo_render*.png","$Results\parity\*_goo_render.png.json" "$Dest\goo"
Get-ChildItem "$Results\fuzion\lit_s2r_*\capture.ppm.*" | ForEach-Object { Copy-Item $_.FullName "$Dest\krom\$($_.Directory.Name).$($_.Name)" }
```
```powershell
git -C $Repo add docs/phase3/test-results/goo-4.4.3-windows-m1
```
```powershell
git -C $Repo commit -m "Windows results: Phase 3 M1"
```
```powershell
git -C $Repo push origin HEAD
```

The Krom captures are uncompressed (about 0.8 MB each at 512×512, 64 of
them); the folder is roughly 60 MB. If that is too large for the repository, send `RESULTS.md`,
`results.json`, `junit.xml` and the `s2r` folder only.

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json` and any
`krom-cwd\stderr.txt`.

## 11. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
  Patches 0007–0009 change nothing for projects without lit-node materials;
  the identity scenes check that on every run.
- **To try Shader to RGB in your own scenes**, point a Goo profile at `$Sdk`
  (`fuzion_profile.py`, as in Phase 2). Materials whose output depends on
  Shader to RGB are lit by Fuzion's light library in a forward pass, also in
  deferred projects.
- **Older SDK folders.** Keep `FuzionSDK-m0` until M1 passes. Rename rather
  than delete, and never run a delete command on `$Original`.
