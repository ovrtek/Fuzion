# Windows retest, Phase 3 M2 part 2: the C20 World background (run 2, reusing `FuzionSDK-c20-0016`, D21 on)

PowerShell steps to rerun the C20 validation after your first C20 run
(`C:\Fuzion\TestResults-c20-0016`: 76 failures on the Fuzion SDK, 2 on the
stock copy). What caused each failure and what changed is in
`M2_STATUS.md` §15.8–15.12.

**Only the test code changed.** Nothing in `sdk/` or `engine/` changed since
the commit your SDK was built from (`35a7a07`), so `C:\Fuzion\FuzionSDK-c20-0016`
is reused as it is. Step 2 checks this. Do not rebuild or delete it.

**D21 is on (approved 14 December 2026).** The suite runs with
`--cmft-opencl-off`: every export runs cmft, the tool Armory uses to blur the
world into its radiance maps, with Armory's own preference *CMFT: Use OpenCL*
switched off, and every radiance map must then be byte-identical between the
exports it compares. There is no tolerance. The run records the cmft mode in
`RESULTS.md` and checks that every export really ran that way. A pass
establishes compatibility with cmft on the CPU; **it does not validate
Armory's default OpenCL path**, which step 9 can test separately, for
information.

**C20 is accepted only when all of these hold:**

- "Failures on the Fuzion SDK" is **0**;
- `sdk.cmft_mode` passes (OpenCL off in every export);
- `regression.radiance_maps_reproducible` passes (every compared radiance map
  byte-identical) and the CPU repeat runs of step 6 give one result each;
- the SDK checks pass (`sdk.original_unchanged`,
  `sdk.fuzion_copy_intact_after_run`, `sdk.previous_fuzion_unchanged`).

If a radiance map still differs with OpenCL off, that is a finding to
investigate, not a reason for a new exception: send the files step 8 lists.

AV TEST's checks stay **deferred, not waived**, until AV TEST exists.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read
  (`sdk.original_unchanged` checks the ArmorySDK again).
- `FuzionSDK-c20-0016` and `FuzionSDK-toon-0015` are only read and checked.
  `FuzionSDK-c18` and `FuzionSDK-m2` are not used or touched by this run.
- Your first results folder, `C:\Fuzion\TestResults-c20-0016`, is not
  touched. This run writes only to `C:\Fuzion\TestResults-c20-0016b` and to
  one new zip file.
- The OpenCL preference is set only in the isolated Blender profile the suite
  creates for each export inside the results folder. Your own Goo Engine and
  Armory preferences are not read or changed.

Use Windows PowerShell 5.1 or PowerShell 7. A line that ends in a backtick
(`` ` ``) continues on the next line; copy each block whole.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the run measures frame times).

Set these variables. `$Original`, `$Goo`, `$Stock` and `$GooSrc` are the same
as in your first C20 run:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-c20-0016"       # REUSED, not rebuilt
$Previous = "C:\Fuzion\FuzionSDK-toon-0015"      # the Toon SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-c20-0016b"    # NEW results folder
$Zip      = "C:\Fuzion\c20-validation-0016b.zip" # NEW results package (step 8)
Set-Location $Repo
```

```powershell
Test-Path $Work; Test-Path $Zip
```

Both must print `False`. If one prints `True`, choose another name for it.

## 1. Update the Fuzion checkout

`main` must contain the test fixes and the D21 check (commit `9bd7cad`).
Merge the branch `claude/gifted-franklin-lva7e6` into `main` on GitHub
unless that is already done. Then:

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
```powershell
git -C $Repo merge-base --is-ancestor 9bd7cad HEAD; "contains the D21 check: $($LASTEXITCODE -eq 0)"
```

The last command must print `contains the D21 check: True`.

## 2. Confirm that `FuzionSDK-c20-0016` can be reused

Nothing that goes into the SDK changed since the commit it was built from:

```powershell
git -C $Repo diff --stat 35a7a07 HEAD -- sdk engine
```

This must print nothing. Then check the two SDK folders this run uses:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```
```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

Both must print `SDK copy intact: YES`. If anything else appears, stop and
send me the output; do not rebuild or delete an SDK. The suite checks the
same again (`sdk.fuzion_built_from_these_patches`,
`sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`).

## 3. Python packages and Goo source

Unchanged from the first run:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. What this run checks differently from run 1

- **cmft without OpenCL (D21).** `sdk.cmft_mode` fails unless every export
  recorded *CMFT: Use OpenCL* off. Every stock/Fuzion and previous/Fuzion
  comparison then requires byte-identical radiance maps (JPEG and HDR, base
  map and every mip). `regression.radiance_maps_reproducible` counts them.
- **The transparent scenes** (`lit_s2r_orthofilltransparent_*`) turn
  Radiance off because of stock defect C23 and must now start in Krom.
  `c23.*.workaround` checks that nothing drawn depends on it.
- **The C23 controls** `identity_transparent_forward` and `_deferred`
  (Goo-free, export-only) keep Radiance on: `c23.*.as_documented` passes, on
  both SDKs, only while the defect is as documented, and the one missing
  reference is accepted only if it is that radiance map.
- **The environment image** of `lit_s2r_orthoenv*` is written by the test
  as linear Radiance RGBE (H7); `c20.*.env_fixture` checks all 32 cells
  exactly.
- **The open views** (`orthosky`, `orthoenv`, `orthoenvoff`, H9): a
  one-colour authored frame passes only with a passing read-back self-test;
  `camera_moved` must show the same image as `authored`; Goo's settings
  check accepts the Sky or Environment world only there, as declared.
- **compiled.inc** is read with Windows line endings (H8).

Every other scene keeps the rules of run 1.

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

0 means no failures, 1 failures, 2 a usage error. Exports take somewhat
longer than in run 1, because cmft filters every cube face on the CPU.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| `lit_s2r_orthofilltransparent_*` | Now starts: the C18 panels on a flat dark blue-grey background, as `orthofill` (in run 1 it stayed black until the timeout) |
| `lit_s2r_orthoenv_*` | No objects: one flat colour, a light grey-green at first, then a darker blue-green after the camera turns; then a perspective view of coloured cells. The colours are deeper than in run 1 |
| `lit_s2r_orthoenvoff_*` | No objects: stock C20 in the orthographic states (black, or in forward an earlier frame left on screen), then the perspective view of cells |
| Everything else | As in run 1 |

## 6. Repeat cmft on the CPU (D21: reproducible radiance maps)

The suite compares radiance maps between independent exports. These two
commands also run Armory's radiance-map step six times in a row on the CPU,
outside Blender, with the SDK's own cmft and kraffiti, and report whether
any run differs. The first uses the world that varied in M1 and in run 1
(`gameplay_forward`), the second the Nishita sky world whose map differed by
4 levels in run 1. Each takes a few minutes.

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
$Results
```
```powershell
py tools\baseline\envmap_repeat.py --sdk $Sdk --results $Results --phase gameplay_forward `
    --modes cpu --runs 6 --out "$Work\envmap-repeat-cpu"
```
```powershell
$SkyInput = "$Results\fuzion\perf_world_ortho_sky_forward_on\project\build_fuzion_baseline\compiled\Assets\envmaps\env_C20_Sky_World_radiance.jpg"
Test-Path $SkyInput
```

If this prints `True`:

```powershell
py tools\baseline\envmap_repeat.py --sdk $Sdk --input $SkyInput `
    --modes cpu --runs 6 --out "$Work\envmap-repeat-cpu-sky"
```

If it prints `False`, list the folder with
`Get-ChildItem (Split-Path $SkyInput)` and send me the list instead.

Each run's verdict is printed at the end and written to `ENVMAP_REPEAT.md`.
**Wanted:** `cpu: cmft output (.hdr) identical in all 6 runs` and kraffiti
deterministic. The tool only reads the SDK's programs; it writes only under
`$Work`.

## 7. Read the results

```powershell
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**; the header line ends with
  `cmft OpenCL off (--cmft-opencl-off, D21 option a)`.
- The one documented skip (`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`)
  is as before.

The D21 checks and the checks that failed in run 1:

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "sdk.cmft_mode","radiance_maps_reproducible","envmap_generator_identical","envmap_cmft_jitter"
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "orthofilltransparent","identity_transparent","\| c23\.","env_fixture","orthoenv","orthosky","goo_settings\.lit_s2r_ortho"
```

- `sdk.cmft_mode`: PASS, "recorded off in all N exports".
- `regression.radiance_maps_reproducible`: PASS, "N of N radiance maps
  byte-identical". There must be no `regression.envmap_cmft_jitter` lines:
  with D21 nothing is accepted as cmft jitter.
- `c23.*`: as documented on both SDKs; the workaround in the two transparent
  scenes.
- `c20.lit_s2r_orthoenv*.env_fixture`: all 32 cells exact.
- `runtime.fuzion.lit_s2r_ortho{sky,env,envoff}_*.frame_captured` and
  `.state_camera_moved`: PASS, with "as this scene expects" and "the same
  image as authored, as expected".

No script exception may remain. Krom writes `stderr.txt` only when a script
fails:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If it lists files, include them in the package.

## 8. Package the results

This copies what I need into one folder and zips it. It does not change
`$Work`.

```powershell
$Pack = Join-Path $env:TEMP "c20-validation-0016b"
if (Test-Path $Pack) { Remove-Item $Pack -Recurse -Force }
New-Item -ItemType Directory $Pack | Out-Null
Copy-Item "$Results\RESULTS.md", "$Results\results.json", "$Results\junit.xml" $Pack
foreach ($d in "envmap-repeat-cpu", "envmap-repeat-cpu-sky") {
    $src = Join-Path $Work $d
    if (Test-Path $src) {
        New-Item -ItemType Directory (Join-Path $Pack $d) | Out-Null
        Copy-Item "$src\ENVMAP_REPEAT.md", "$src\envmap_repeat.json" (Join-Path $Pack $d) -ErrorAction SilentlyContinue
    }
}
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object {
    Copy-Item $_.FullName (Join-Path $Pack ("stderr-" + $_.Directory.Name + ".txt"))
}
```

If any `parity.c20.*` or `c20.*.open_view` check failed, add the C20 images:

```powershell
Copy-Item "$Results\parity\c20" (Join-Path $Pack "parity-c20") -Recurse
```

If an identity check failed on a radiance map, add both copies of each map
it names (example for one scene and one file; repeat for each):

```powershell
$Scene = "lit_states"; $File = "env_World_radiance_0.jpg"
foreach ($side in "stock", "fuzion") {
    Copy-Item "$Results\$side\$Scene\project\build_fuzion_baseline\compiled\Assets\envmaps\$File" `
        (Join-Path $Pack "$Scene-$side-$File")
}
```

Write your notes on the Krom windows (step 5) into the package, then zip it:

```powershell
notepad (Join-Path $Pack "krom-notes.txt")
```
```powershell
Compress-Archive -Path "$Pack\*" -DestinationPath $Zip
Get-Item $Zip | Select-Object FullName, Length
```

Send me `C:\Fuzion\c20-validation-0016b.zip`.

## 9. Optional, later: Armory's default OpenCL path (information only)

D21 does not validate cmft with OpenCL, Armory's default. To measure it
separately, run the same suite **without** `--cmft-opencl-off` into another
new folder. Its radiance-map differences are then reported, and the M1
allowance applies as before; the run is not part of C20's acceptance, and
identity failures on radiance maps there are expected evidence, not
regressions.

```powershell
$WorkOcl = "C:\Fuzion\TestResults-c20-0016b-opencl"
Test-Path $WorkOcl
```
```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --previous-fuzion-sdk $Previous `
    --work $WorkOcl --compile --run --headless --goo-render --goo-source $GooSrc
```

Not needed for this retest.
