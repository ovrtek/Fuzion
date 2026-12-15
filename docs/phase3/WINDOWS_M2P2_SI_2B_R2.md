# Windows validation, Phase 3 M2 part 2: Shader Info gate 2b, R2 (retest after run 1)

PowerShell steps to:

- **reuse** the gate 2b SDK of run 1, `C:\Fuzion\FuzionSDK-si-2b`, without
  rebuilding it (step 2 shows why that is safe);
- run the full suite again with Goo Engine 4.4.3, D21 on, with your accepted
  gate 2a SDK `FuzionSDK-si-2a-r2` as the previous SDK, into a **new**
  results folder;
- **view the light-group scenes in Krom and write your notes as part of
  this procedure** (step 6), not afterwards;
- package the results.

**Why a retest, and why the same SDK.** Run 1 (`C:\Fuzion\TestResults-si-2b`)
had 3 failures, all in the test code (`M2_STATUS.md` §17.9):

- `runtime.fuzion.lit_s2r_infogroups_{forward,deferred}.state_solo_grplost`
  required GrpLost's solo state to change the picture. GrpLost shares no
  light group with any Shader Info node, so by Goo's rule 1 it lights
  nothing in that scene: Krom's 0.000 % change was the correct result. The
  scene now declares that state as "same image as authored"; the check
  fails if the picture changes.
- `infogroups.sessions.identical_exports` compared the world's env map JPEG
  byte for byte, but Blender stamps that file with each session's own
  `.blend` path, the date and the render times. The check now allows only
  those stamp fields in that one kind of file, with the image data still
  byte for byte; radiance maps and every other file stay byte for byte.

The fix is commit `f3c9c1c`, in `tools/` only. Nothing under `engine/` or
`sdk/` changed since `c341804`, the `main` commit run 1 built
`FuzionSDK-si-2b` from, so that SDK is still the gate 2b candidate and is
reused as it is. The run checks this again (`sdk.fuzion_extension_current`,
`sdk.fuzion_built_from_these_patches`).

**What stays as it is:** run 1's results folder `C:\Fuzion\TestResults-si-2b`
(the diagnostic evidence; this procedure neither reads nor writes it), run 1's viewing folder `C:\Fuzion\KromView-si-2b` if
you created it, `FuzionSDK-si-2b` (used, not changed), `FuzionSDK-si-2a-r2`
(the accepted gate 2a SDK, only read here as the previous SDK),
`FuzionSDK-si-2a`, `FuzionSDK-c20-0016`, `FuzionSDK-toon-0015`,
`FuzionSDK-c18`, `FuzionSDK-m2`, every earlier results folder, your Goo Engine
and your original ArmorySDK. Nothing is deleted.

**Gate 2b is accepted only when all of these hold** (`SHADER_INFO_PLAN.md`
§14.5):

1. "Failures on the Fuzion SDK" is **0**, with no unexpected stock failure.
2. Every `parity.s2r.lit_s2r_infogroups_{forward,deferred}.*` comparison
   passes (forward is JSON scene data, deferred binary), with the gate 2a
   thresholds.
3. `infogroups.lit_s2r_infogroups_{forward,deferred}.contribution` passes
   with the sources `analytic`, `glsl`, `krom` and `goo`.
4. `infogroups.lit_s2r_infogroups_{forward,deferred}.goo_session_sets`
   passes: the bits Goo Engine stored for its own render share light and
   shadow groups exactly as the exported ones do.
5. `infogroups.sessions.identical_exports` and
   `infogroups.sessions.numberings_differ` pass, and the unit test
   `unit.LightGroups.test_exports_identical_across_session_numberings`
   passes (the controlled permutations, separate evidence).
6. `infogroups.<scene>.stale_bits_warning` passes in all four group scenes.
7. `shaderinfo.lit_s2r_infogroups_{forward,deferred}.negative_controls` and
   `shaderinfo.negative_controls_cover_every_rule` pass.
8. The identity corpus passes, and every
   `regression.previous_fuzion_identical.*` check passes: **135** scenes,
   the 131 that exist in `FuzionSDK-si-2a-r2` plus 4 new scenes that gate
   2b must not change either (`groups_s2r_*`, `identity_groups_*`). The
   only allowance is in `info_fallback_*`: scene files may differ only by
   the added `fz_groups_*` fields of the named-group light. The D21 checks
   pass.
9. `infogroups.<scene>.properties_unchanged` passes in all four group
   scenes (no group property written, `.blend` unchanged).
10. `shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks` passes (Self
    Shadows and Shadow ID still warned, the light-group warning gone) and
    `groups.<scene>.m3_warnings` passes (D27).
11. `sdk.original_unchanged`, `sdk.fuzion_copy_intact_after_run` and
    `sdk.previous_fuzion_unchanged` pass.
12. The frame-time scenes ran on the RTX 5070 Laptop GPU
    (`perf.info_groups_cost`, recorded, no pass mark).
13. Your Krom notes from step 6 are in the package.

AV TEST's checks stay **deferred, not waived**, until AV TEST exists.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read
  (`sdk.original_unchanged` checks the ArmorySDK again).
- **No SDK folder is created.** `C:\Fuzion\FuzionSDK-si-2b` from run 1 is
  used as it is; step 2 verifies it before the run, and the suite checks
  it is unchanged after (`sdk.fuzion_copy_intact_after_run`).
- `FuzionSDK-si-2a-r2` is only **read** (`--previous-fuzion-sdk`, and its
  `Krom.exe` is not started); the suite fingerprints it before and after
  and checks with git that none of its tracked files changed.
- The test scenes are new `.blend` files the suite creates inside the
  results folder. The light-group checks hash each one before and after its
  export (requirement 6 of D26); no project of yours is opened.
- Results go into a new folder, `C:\Fuzion\TestResults-si-2b-r2`; the Krom
  viewing copies into another new folder, `C:\Fuzion\KromView-si-2b-r2`;
  and one new zip file, `C:\Fuzion\si-2b-r2-validation.zip`. Run 1's
  folders are not touched.
- The cmft OpenCL preference is set only in the isolated Blender profile the
  suite creates for each export inside the results folder (D21). Your own
  Goo Engine and Armory preferences are not read or changed.

**Which PowerShell.** Use PowerShell 7 (`pwsh`). The viewing blocks of step
6 are adapted from `WINDOWS_M2P2_SI_2A_KROM_VIEW.md`, which you ran on
Windows; the new lines were tested here with PowerShell 7.4 against a mock
folder layout only. **Windows PowerShell 5.1 is untested**: if you use it
and a block fails or prints something other than what the step expects,
stop and send me the message; do not work around it. A line that ends in a
backtick (`` ` ``) continues on the next line; copy each block whole.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the run measures frame times).

Set these variables. `$Original`, `$Goo`, `$Stock` and `$GooSrc` are the same
as in gate 2a:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-si-2b"          # run 1's gate 2b SDK, reused (not rebuilt)
$Previous = "C:\Fuzion\FuzionSDK-si-2a-r2"       # the accepted gate 2a SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-si-2b-r2"     # NEW results folder (run 1's stays as it is)
$View     = "C:\Fuzion\KromView-si-2b-r2"        # NEW Krom viewing copies (step 6)
$Zip      = "C:\Fuzion\si-2b-r2-validation.zip"  # NEW results package (step 8)
$HoldFrames = 300                                # frames each light state is held in step 6
Set-Location $Repo
```

```powershell
Test-Path $Sdk; Test-Path $Work; Test-Path $View; Test-Path $Zip
```

The first must print `True` (run 1's SDK) and the other three `False`. If
one of the three prints `True`, choose another name for it. Do not delete
an existing folder to make room.

## 1. Update the Fuzion checkout

Merge the run 1 fix into `main` on GitHub as before (with your approval).
Then:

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

Check that the run 1 fix is in the checkout:

```powershell
git -C $Repo merge-base --is-ancestor f3c9c1c HEAD; "fix in checkout: $($LASTEXITCODE -eq 0)"
```
```powershell
Test-Path "$Repo\docs\phase3\WINDOWS_M2P2_SI_2B_R2.md"
```

They must print `fix in checkout: True` and `True`.

## 2. Check that run 1's SDK is still the right one

Run 1 built `FuzionSDK-si-2b` from `main` at `c341804`. Confirm that
nothing it installs has changed since: no SDK patch and no file of the
extension or its run-time library.

```powershell
git -C $Repo diff --stat c341804 HEAD -- engine sdk
```

This must print **nothing**. (The fix and these documents changed only
`tools/` and `docs/`; `git -C $Repo diff --stat c341804 HEAD` lists them.)
If it prints any file, stop and send me the output: the SDK would have to
be rebuilt into a new folder, not reused.

Check that the SDK folder itself is intact and holds gate 2b's group
module:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

```powershell
$Installed = "$Sdk\armory\blender\fuzion_armory\groups.py"
(Get-FileHash $Installed).Hash -eq (Get-FileHash "$Repo\engine\fuzion_armory\groups.py").Hash
```

This must print `True`. The suite compares the whole installed extension
with the checkout again (`sdk.fuzion_extension_current`).

Check that the previous SDK is intact before the run reads it:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

It must print `SDK copy intact: YES`. If either check does not, stop and
send me the output; do not run step 5.

## 3. Python packages and Goo source

Unchanged from gate 2a:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. What changed since run 1

Only the two checks run 1 failed on, and nothing else:

- **`runtime.fuzion.lit_s2r_infogroups_{forward,deferred}.state_solo_grplost`**
  must now find the picture **unchanged** ("the same image as authored, as
  expected (GrpLost shares no light group with any Shader Info node ...)").
  If Krom lit anything with GrpLost, it fails. Every other state of these
  scenes must still change the picture, as in run 1.
- **`infogroups.sessions.identical_exports`** passes only if every compiled
  file of `info_session_b` and `info_session_c` is byte for byte the forward
  scene's, except that the world's env map JPEG may differ in Blender's
  per-run comment fields (file name, date, render times) with its image
  data byte for byte. Its pass text names those fields per session.
  Radiance maps get no allowance (D21).
- Two more unit tests (`EnvmapMetadata.test_session_exports_allow_only_stamp_fields`,
  `ShaderInfoChecks.test_infogroups_solo_states_and_the_unseen_light`) and
  an extended `test_state_image_verdict`.

Everything else, scenes, thresholds, negative controls, the 135
previous-SDK comparisons and the D21 checks, is as in run 1 (step 4 of
`WINDOWS_M2P2_SI_2B.md` describes the gate 2b scenes). The run takes about
as long as run 1.

## 5. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --previous-fuzion-sdk $Previous --cmft-opencl-off `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```
```powershell
"exit code: $LASTEXITCODE"
```

0 means no failures, 1 failures, 2 a usage error. The windows that flash
past during this step are the automated captures; step 6 is where you
watch the scenes.

## 6. View the light-group scenes in Krom and write your notes

This is the manual record (acceptance item 13). It copies three games the
run built in step 5 into `$View` and runs the copies with this SDK's Krom,
each light state held for `$HoldFrames` **frames**. Nothing is rebuilt, and
the results folder is only read; the block at the end checks that.

The hold counts frames, not seconds: 300 frames are 5 seconds at 60 frames
per second and less on a faster display. Write down how long the states
actually stayed on screen. If they pass too quickly, set `$HoldFrames`
higher and `$View` to a new folder name (for example
`C:\Fuzion\KromView-si-2b-r2-b`), then repeat from 6.2.

**Please write only what you see in the live windows.** The automated
captures are already recorded; the notes are the one thing they cannot
provide.

### 6.1 Record the state before viewing

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
$Krom  = Join-Path $Sdk "Krom\Krom.exe"
$Notes = Join-Path $View "krom-notes-si-2b-r2.txt"
function Get-Fingerprint($Path) {
    $f = Get-ChildItem $Path -Recurse -File -Force
    $newest = ($f | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $f.Count, ($f | Measure-Object Length -Sum).Sum, $newest
}
$Before = Get-Fingerprint $Work
$Results; $Before; Test-Path $Krom
```

The first line should print `C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine`
and the last `True`. The fingerprint takes up to a minute; keep the
PowerShell window open until 6.5.

### 6.2 Copy the built games

```powershell
$Scenes = @("lit_s2r_infogroups_forward", "lit_s2r_infogroups_deferred", "lit_s2r_info_forward")
New-Item -ItemType Directory $View | Out-Null
foreach ($s in $Scenes) {
    $src = "$Results\fuzion\$s\project\build_fuzion_baseline\debug"
    $dst = Join-Path $View $s
    New-Item -ItemType Directory $dst, "$dst\cwd" | Out-Null
    Copy-Item "$src\krom" "$dst\krom" -Recurse
    Copy-Item "$src\krom-resources" "$dst\krom-resources" -Recurse
    $text = [IO.File]::ReadAllText("$dst\krom\fuzion_states.json")
    $text = $text -replace '"settle_frames":\s*\d+', "`"settle_frames`": $HoldFrames"
    [IO.File]::WriteAllText("$dst\krom\fuzion_states_view.json", $text)
}
(Select-String -Path "$View\*\krom\fuzion_states_view.json" -SimpleMatch -Pattern "`"settle_frames`": $HoldFrames,").Count
```

The last line must print `3`. If a `Copy-Item` reports a missing folder,
stop and send me the message (the scene did not build in step 5).

Create the notes file with one heading per scene, and open it:

```powershell
$Header = @("Krom viewing notes, Shader Info gate 2b R2 (FuzionSDK-si-2b)",
    "Only what was seen in the live Krom windows.", "Date:", "PowerShell version: $($PSVersionTable.PSVersion)",
    "Display refresh rate, if known:", "Hold: $HoldFrames frames; roughly how many seconds each state stayed on screen:", "")
$Header + ($Scenes | ForEach-Object { "$($_):"; "  closed by itself (yes/no), exit code:"; "" }) +
    @("Anything else (error dialogs, stderr.txt, windows that closed early, black screens, artifacts):", "",
      "Preservation checks (paste the outputs of 6.5):", "") |
    Set-Content -Path $Notes -Encoding UTF8
notepad $Notes
```

### 6.3 What each window should show

Every scene is seen from straight above. Each window starts with the scene
as authored, applies the listed states one after another, holding each for
`$HoldFrames` frames, and then **closes by itself**. A state always starts
again from the authored scene.

**`lit_s2r_infogroups_forward` and `lit_s2r_infogroups_deferred`** (should
look the same): seven columns, one per group case, left to right:
`Default`, `Named`, `NoDefault`, `IgnoreShadow`, `IgnoreDefaultShadow`,
`Own`, `Unknown`. Each column has three balls, top to bottom:

- a small **coloured** ball (Diffuse Shading);
- a **grey** ball (Half-lambert factor);
- a **white** ball (Cast Shadows),

over a ground strip that is also Cast Shadows: white where lit, black
where a ball's shadow falls, mid-grey where the column takes a light
without its shadows. The seven strips look different from each other
because each column has different groups: that is the point of the scene,
not an error. The coloured balls differ in tint and brightness for the
same reason.

States after `authored`: `point_moved`, `sun_turned` (shadows and lit areas
move), then one state per light, each recolouring **only that light**:
`solo_sun` (pale blue), `solo_grppoint` (pale green), `solo_grppoint2`
(orange), `solo_grpspot` (pale cyan), `solo_grplost` (magenta). In a solo
state, only the columns that share a group with that light change colour;
the others stay as they were. **In `solo_grplost` nothing should change at
all**: that light is in no group, so Goo's Shader Info ignores it.

**`lit_s2r_info_forward`** (gate 2a's main scene, as a control): it must look
as it did in your gate 2a viewing. States: `point_moved`, `spot_moved`,
`point2_recoloured`, `sun_turned`.

**What would be wrong:** a black or blank window; a window that closes
before its states have run; an error dialog; flickering, torn or missing
geometry; a column changing in a solo state of a light it does not share
a group with (the step 5 checks test this per pixel, but please note
anything you see); any change in `solo_grplost`; a `stderr.txt` after the
run (6.4 prints it).

### 6.4 View the scenes

This runs the three scenes one after another. After each window closes, it
prints Krom's exit code and any `stderr.txt`, then waits: write your notes
for that scene (including whether the window closed by itself and the exit
code), then press Enter for the next one.

```powershell
foreach ($s in $Scenes) {
    $dst = Join-Path $View $s
    $states = (Get-Content "$dst\krom\fuzion_states_view.json" -Raw | ConvertFrom-Json).states |
        ForEach-Object { $_.name }
    Write-Host ""
    Write-Host "Scene $s; states in order: $($states -join ', ')"
    $KromArgs = @("`"$dst\krom`"", "`"$dst\krom-resources`"",
                  "`"--fuzion-capture=$dst\view.ppm`"", "--fuzion-states=fuzion_states_view.json")
    $p = Start-Process -FilePath $Krom -ArgumentList $KromArgs -WorkingDirectory "$dst\cwd" -Wait -PassThru
    Write-Host "Krom exit code: $($p.ExitCode)"
    if (Test-Path "$dst\cwd\stderr.txt") { Write-Host "stderr.txt:"; Get-Content "$dst\cwd\stderr.txt" }
    Read-Host "Write your notes for $s, then press Enter for the next scene"
}
```

**To look at one scene for longer** (optional): this starts it without the
test probe's arguments, as Armory's Play button would. The window then
shows the authored scene only (no states) and stays open **until you close
it**.

```powershell
$s = "lit_s2r_infogroups_forward"
$dst = Join-Path $View $s
Start-Process -FilePath $Krom -ArgumentList "`"$dst\krom`"", "`"$dst\krom-resources`"" -WorkingDirectory "$dst\cwd" -Wait
```

### 6.5 Confirm nothing changed

```powershell
$After = Get-Fingerprint $Work
"before: $Before"; "after:  $After"; "unchanged: $($Before -eq $After)"
```

This must end with `unchanged: True`.

```powershell
py "$Repo\tools\sdk\make_fuzion_sdk.py" --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

```powershell
Get-ChildItem $View -Recurse -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If it lists files, paste their contents into
your notes.

Paste the three outputs of this step at the end of your notes and save the
file.

## 7. Read the results

```powershell
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**; the header names
  `FuzionSDK-si-2b` and ends with
  `cmft OpenCL off (--cmft-opencl-off, D21 option a)`.
- The one documented skip (`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`)
  is as before.

**The light-group checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| infogroups\.","\| groups\.","lit_s2r_infogroups","LightGroups","perf\.info_groups_cost"
```

- `infogroups.sessions.numberings_differ`: PASS, listing each session's
  numbering. If it says **INCONCLUSIVE**, every Goo session numbered the
  groups alike; send the package as it is and I will propose how to
  repeat only those sessions.
- `infogroups.sessions.identical_exports`: PASS. If its text names
  env map fields, they must be only `Blender:Date`, `Blender:File` and
  render-time fields.
- `runtime.fuzion.lit_s2r_infogroups_{forward,deferred}.state_solo_grplost`:
  PASS with "the same image as authored, as expected"; every other
  `state_*` of these scenes PASS with a share of changed pixels.
- `infogroups.<scene>.stale_bits_warning`: in Goo, Goo re-syncs the bits
  before an export, so "stored bits agree with the names; no stale-bits
  warning" is the expected text. A warning must name a material whose
  recorded bits really were stale.

**D28 and the earlier milestones:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "d25_fallbacks","no_fallback_warnings","previous_fuzion","identical_output\.identity","sdk\.","\| c18\.","\| c20\.","\| toon\."
```

- `regression.previous_fuzion_identical.<scene>`: 135 PASS; for
  `info_fallback_*`, the text names the group fields of the scene file.
- `sdk.cmft_mode`: PASS; `regression.radiance_maps_reproducible`: PASS; no
  `regression.envmap_cmft_jitter` line.

No script exception may remain:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If it lists files, they go into the package.

If something failed, keep everything; do not rerun into the same folder.

## 8. Package the results

This copies what I need into one folder and zips it. It does not change
`$Work` or `$View`.

```powershell
$Pack = Join-Path $env:TEMP "si-2b-r2-validation"
if (Test-Path $Pack) { Remove-Item $Pack -Recurse -Force }
New-Item -ItemType Directory $Pack | Out-Null
Copy-Item "$Results\RESULTS.md", "$Results\results.json", "$Results\junit.xml", $Notes $Pack
$Img = Join-Path $Pack "parity-s2r-info"
New-Item -ItemType Directory $Img | Out-Null
Get-ChildItem "$Results\parity\s2r" -File -Filter "lit_s2r_info*" |
    Where-Object { $_.Extension -ne ".ppm" } | Copy-Item -Destination $Img
$Logs = Join-Path $Pack "group-export-logs"
New-Item -ItemType Directory $Logs | Out-Null
foreach ($p in "lit_s2r_infogroups_forward", "lit_s2r_infogroups_deferred", "info_session_b", "info_session_c",
               "groups_s2r_forward", "groups_s2r_deferred", "identity_groups_forward", "identity_groups_deferred",
               "info_fallback_forward", "info_fallback_deferred") {
    if (Test-Path "$Results\fuzion\$p.log") { Copy-Item "$Results\fuzion\$p.log" (Join-Path $Logs "$p.log") }
}
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object {
    Copy-Item $_.FullName (Join-Path $Pack ("stderr-" + $_.Directory.Name + ".txt"))
}
Get-ChildItem $Pack -Recurse -File | Measure-Object | Select-Object Count
```

The export logs hold the stored bits each Goo session wrote (the lines
"stored light-group bits read") and the D27 warnings.

If a `shaderinfo.*.negative_controls` check failed, add its images:

```powershell
Copy-Item "$Results\parity\s2r\negative" (Join-Path $Pack "parity-s2r-negative") -Recurse
```

If a `regression.previous_fuzion_identical.*` check failed, add that
scene's previous-SDK export log (example for `materials`; repeat for each):

```powershell
$Scene = "materials"
Copy-Item "$Results\previous\$Scene.log" (Join-Path $Pack "$Scene-previous.log")
```

Check the package and zip it:

```powershell
Get-ChildItem $Pack -File | Select-Object Name, Length
```

The list must include `krom-notes-si-2b-r2.txt`, `RESULTS.md`, `results.json`
and `junit.xml`.

```powershell
Compress-Archive -Path "$Pack\*" -DestinationPath $Zip
Get-Item $Zip | Select-Object FullName, Length
```

Send me `C:\Fuzion\si-2b-r2-validation.zip`.

## 9. After the run

- **Keep run 1's folders** (`C:\Fuzion\TestResults-si-2b` and, if you
  made it, `C:\Fuzion\KromView-si-2b`): they are run 1's evidence.
- **Keep every SDK folder.** `FuzionSDK-si-2b` is the gate 2b candidate;
  `FuzionSDK-si-2a-r2` stays the accepted gate 2a baseline until gate 2b is
  accepted. Rename rather than delete, and never run a delete command on
  `$Original`.
- Keep `C:\Fuzion\KromView-si-2b-r2` until I have read your notes. It holds
  only the copies and Krom's output from step 6. When you no longer need
  it, remove that folder only: check the path printed by `$View` first,
  then run `Remove-Item $View -Recurse`. Never point a delete command at
  `$Work` or an SDK folder.
- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **What changes for a project on this SDK:**
  - Shader Info nodes follow Goo's light groups (rules 1 to 6 of
    `SHADER_INFO_PLAN.md` §14.1): a light that shares no light group with
    the node's set gives it no light; one that shares a light group but no
    shadow group lights Diffuse Shading and Half-lambert factor and is left
    out of Cast Shadows' sums. Ambient Lighting ignores groups.
  - A material's own BSDF lighting does **not** follow its groups yet
    (Phase 3 M3). Where Goo would light such a material differently, the
    export log says so (D27), in every project, Goo-free ones included;
    nothing exported changes.
  - The D25 light-group warning is gone (D28). The Self Shadows and Shadow
    ID warnings stay.
  - Exported group bits are Fuzion's own numbering (names sorted by
    Unicode code point, default group at bit 127), so the same file always
    exports the same bits whatever order Goo numbered the groups in. Where
    the stored bits disagree with the named groups, the export log warns
    and names the material and light.
- **Gate 2b is not validated until I have reviewed this run** and you have
  accepted it. Until then the compatibility matrix keeps light groups as
  *Not implemented*. Gate 2c stays on hold.
- **Licensing.** The group test, the group-aware `fz_shader_info_g` and the
  canonical mapping are independent rewrites, not clean-room work, and are
  flagged for the legal review (`docs/PROVENANCE.md`); the GPL provenance
  review stays open as a release blocker.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
