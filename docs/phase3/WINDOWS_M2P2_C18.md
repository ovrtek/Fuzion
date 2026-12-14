# Windows validation, Phase 3 M2 part 2, step 1: the C18 correction (SDK patch 0014)

PowerShell steps to:

- build a new Fuzion SDK with SDK patch 0014 (the exporter hook for
  orthographic cameras, and the hooks that add Fuzion's project settings);
- run the full suite with Goo Engine 4.4.3, including the new C18 scenes
  (step 6);
- check the results.

This step passes when the run reports **0 failures on the Fuzion SDK**. It
is the first of M2 part 2; Shader Info, Toon BSDF, per-node light groups and
Self Shadows follow and are validated in later runs. What the step covers is
in `M2_STATUS.md` §13 and `C18_PROPOSAL.md` §10.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder is created. `C:\Fuzion\FuzionSDK-m2` and the older SDK
  folders are not touched, and the builder refuses to write into a folder
  that already exists.
- Results go into a new folder.
- No Windows setting and no Armory preference is changed by any command here.
  Both new settings are off by default; the test scenes turn them on in their
  own generated projects only.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the suite still measures frame times).

Set these variables in the PowerShell window you will use. Use the same
paths as in your M2 runs for `$Original`, `$Goo`, `$Stock` and `$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-c18"            # NEW Fuzion SDK, created in step 2
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-c18"          # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

The C18 commit is pushed to the branch `claude/gifted-franklin-lva7e6` on top
of the current `main`. Merge the branch into `main` on GitHub as before. Then:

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

Check that the C18 commit is there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\engine\fuzion_armory\cameras.py"
```

There must be fourteen patches, `0001` to `0014`, and the second command must
print `True`. If not, `main` does not have the C18 commit yet: merge the
branch first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

Patch 0014 changes Armory's exporter and add-on start-up, and the Fuzion
extension changed, so the SDK must be rebuilt. The builder copies your
original SDK (only reading it), applies the fourteen patches as git commits
and installs the Fuzion extension and runtime library. It needs about as much
disk space as your original SDK.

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

This lists the base, the fourteen patches (the newest is
`Let extensions correct orthographic camera planes (Fuzion C18)`) and the
extension install.

```powershell
Select-String -Path "$Sdk\armory\blender\arm\exporter.py" -Pattern "export_ortho_camera"
```

This must print exactly one line, the hook call after `extract_ortho`. The
suite checks the same in more detail (`sdk.c18_hook_only_for_scene_ortho_cameras`:
the call is in the orthographic branch of `export_camera` only, never on the
perspective branch or the viewport camera's path).

## 3. Python packages

Unchanged:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```

## 4. Goo source folder

Reuse `$GooSrc` from M0:

```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

It should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 5. GPU

No change. The suite records the adapter for every run (`runtime.gpu`).

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

This step adds fourteen scenes: `lit_s2r_orthoclip_*`, `_orthoshift_*`,
`_orthoshiftonly_*`, `_orthooff_*` (the four combinations of the two
settings), `_orthoshadow_*` and `_orthoshadowoff_*` (shadows with D16 on and
off), each forward and deferred, and `identity_ortho_forward`/`_deferred` (a
Goo-free project with both settings on, exported only). Expect the run to take somewhat
longer than M2b. Do not click into Krom windows while it runs.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| Earlier scenes | As in M2b |
| `lit_s2r_orthoclip_*`, `_orthoshift_*` (D16 on) | From straight above: a large grey ground lit by the sun, with a rectangular hole. Through the hole, a blue panel and a small white one. No red or green panel. In the last state (`camera_forward`) the grey ground disappears (it is now nearer than Clip Start): only blue, white and a yellow panel remain on the dark background. With `orthoshift` the whole view is shifted (different in the forward and deferred scenes) |
| `lit_s2r_orthoshiftonly_*`, `_orthooff_*` (D16 off) | Stock Armory's planes: a red and a green panel (behind and just in front of the camera) cover parts of the ground, and the hole shows only the dark background. In `camera_forward` the blue and white panels also appear in the hole. This is stock Armory's behaviour (C18), shown on purpose |
| `lit_s2r_orthoshadow_*`, `_orthoshadowoff_*` | The ball on the grey square with shadows, as in M2's shadowed scenes; on and off must look the same |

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
- **XFAIL** lines are the stock copy showing its known defects, as before.

**The C18 checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| c18\.","sdk\.c18_","unit\.C18"
```

- `c18.<scene>.exported_camera`: the exported near, far and view box, next to
  the authored Clip Start, Clip End and lens shift. With D16 on: near and far
  are Clip Start and Clip End (2 and 6); off: stock's −4 and +4. With D17 on:
  the shifted box; off: stock's centred box.
- `c18.<scene>.stock_export`: the stock copy exports the stock values (the
  defect is reproduced).
- `c18.<scene>.perspective_camera_unchanged`: a second, perspective camera
  in the same project exports exactly as stock.
- `c18.<scene>.export_notes`: a correction is logged when a setting applies;
  in `identity_ortho_*` the note that the settings were not applied (no
  Goo-node materials).
- `c18.<scene>.runtime_camera_headless` and `_krom`: Iron used the exported
  values at run time.
- `c18.<scene>.get_camera_scale_headless` and `_krom`: the stock Get Camera
  Scale node at run time. With D17 off it returns the authored 10; with D17
  on, 2 × the box's right edge: 14 for shift X +0.2 and 6 for −0.2 (the
  documented tradeoff).
- `c18.lit_s2r_orthoshadow_<r>.same_as_setting_off_glsl` and `_krom`: the
  shadowed scene with D16 on and off gives the same images.
- `unit.C18Blender`: the camera maths against your Goo Engine's own cameras.

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "parity\.c18\."
```

- `glsl_vs_analytic`, `krom_vs_analytic`, `goo_vs_analytic`: each image
  against the panels its camera should show, in every state.
- `empty_*`: where nothing should be drawn, nothing is; `stock_panel` lines
  check the stock-material panel is drawn or clipped as predicted.
- `krom_vs_goo`: with both settings on, Krom must match Goo. With a setting
  off, Krom must **differ** from Goo in the states where stock's planes or
  centred box show (the negative control), and match where they do not.
- `scene_detects_wrong_export`: a wrong export would change enough pixels to
  fail.

**Goo-free projects, AV TEST's scenes and the earlier milestones must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "identical_output","lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo","d13\.","d15\."
```

All must be PASS. `identical_output.identity_ortho_*` must report no
differences at all: the settings are on there, and the project has no
Goo-node materials.

## 8. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 9. Send the results back

Please send:

- `RESULTS.md`, `results.json`, `junit.xml` from `$Results`;
- a zip of `$Results\parity\c18` (references, captures and difference
  images of the C18 scenes):

```powershell
Compress-Archive -Path "$Results\parity\c18" -DestinationPath "$Work\c18.zip"
```

- a note of what the Krom windows showed (step 6).

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json`, any
`krom-cwd\stderr.txt` and the `capture.ppm.*.ppm` files.

## 10. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
  With the settings off (the default), or in a project without Goo-node
  materials such as AV TEST, patch 0014 changes nothing in the export; the
  identity scenes check that on every run.
- **Where the settings are.** In a project that uses the Fuzion SDK:
  Render Properties > Armory Project > Fuzion (closed by default). Turning
  on Correct Orthographic Clipping also makes the camera clip stock materials
  at its Clip Start and Clip End; Correct Orthographic Lens Shift changes
  what Get Camera Scale returns (above).
- **Older SDK folders.** Keep `FuzionSDK-m2` until you have approved this
  step. Rename rather than delete, and never run a delete command on
  `$Original`.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
