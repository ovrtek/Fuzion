# Windows retest, Phase 3 M2 part 2: the C20 World background (run 2, reusing `FuzionSDK-c20-0016`)

PowerShell steps to rerun the C20 validation after your first C20 run
(`C:\Fuzion\TestResults-c20-0016`, 76 failures on the Fuzion SDK and 2 on
the stock copy). What caused each failure and what changed is in
`M2_STATUS.md` §15.8–15.10.

**Only the test code changed.** Nothing in `sdk/` or `engine/` changed
since the commit your SDK was built from (`35a7a07`), so you can reuse
`C:\Fuzion\FuzionSDK-c20-0016` as it is. Step 2 checks this. Do not rebuild
or delete it.

This step passes when the suite reports **0 failures on the Fuzion SDK**.
AV TEST's comparison (step 9 of `WINDOWS_M2P2_C20.md`) stays deferred until
AV TEST exists.

**One decision changes the run command (step 5): D21.** cmft, the tool
Armory uses to blur the world into its radiance maps, gave slightly
different maps for identical input in your run (`M2_STATUS.md` §15.9). Two
of them were outside the allowance the M1 decision set, so two identity
checks failed. D21 proposes (option a) to run cmft with Armory's own
preference **CMFT: Use OpenCL** switched off, in the test's own Blender
profile only, and then to require every radiance map to be byte-identical.

- If you approve D21 option (a), use the command in step 5a.
- If you do not, use 5b. Then the run may again fail on a radiance map that
  cmft happened to make differently, in any scene with world probes. I will
  not widen the allowance without your approval.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read
  (`sdk.original_unchanged` checks this again).
- `FuzionSDK-c20-0016` and `FuzionSDK-toon-0015` are only read and checked
  (`sdk.fuzion_copy_intact_after_run`, `sdk.previous_fuzion_unchanged`).
- Your first results folder, `C:\Fuzion\TestResults-c20-0016`, is not
  touched. This run writes to a new folder.
- The OpenCL preference of step 5a is set only in the isolated Blender
  profile the suite creates for each export inside the results folder. Your
  own Goo Engine preferences are not read or changed.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the run measures frame times).

Set these variables. `$Original`, `$Goo`, `$Stock` and `$GooSrc` are the
same as in your first C20 run:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-c20-0016"       # REUSED, not rebuilt
$Previous = "C:\Fuzion\FuzionSDK-toon-0015"      # the Toon run's SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-c20-0016b"    # NEW results folder
Set-Location $Repo
```

```powershell
Test-Path $Work
```

This must print `False`. If it prints `True`, choose another name for
`$Work`.

## 1. Update the Fuzion checkout

Merge the branch `claude/gifted-franklin-lva7e6` into `main` on GitHub as
before. Then:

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

Check that the new test code is there:

```powershell
Test-Path "$Repo\tools\baseline\rgbe.py"
```

This must print `True`.

## 2. Confirm that `FuzionSDK-c20-0016` can be reused

Nothing that goes into the SDK changed since the commit it was built from:

```powershell
git -C $Repo diff --stat 35a7a07 HEAD -- sdk engine
```

This must print nothing. Then check the SDK folders themselves:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```
```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

Both must print `SDK copy intact: YES`. If any check fails, stop and send me
the output; do not rebuild or delete an SDK. The suite confirms the same
again (`sdk.fuzion_built_from_these_patches`, `sdk.fuzion_extension_current`,
`sdk.fuzion_runtime_sources_current`).

## 3. Python packages, Goo source, GPU

Unchanged from the first run:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. What this run checks differently

- **The transparent scenes** (`lit_s2r_orthofilltransparent_*`) now turn
  Radiance off, because of the stock defect C23: with Film > Transparent,
  Armory names a radiance map it never writes, and the game never finishes
  loading the world. In such a world no shader samples a radiance map, so
  nothing drawn changes. They must now start in Krom and pass their image
  checks.
- **New export-only scenes** `identity_transparent_forward` and
  `_deferred` keep Radiance on and record C23 as it is, on both SDKs
  (`c23.*.as_documented`). Their missing radiance map is accepted only as
  exactly that one file (`export.*.identity_transparent_*.references_complete`).
- **The environment image** of `lit_s2r_orthoenv*` is now written by the
  test code itself, so that it holds the intended linear colours (H7). In
  run 1 Blender had saved it sRGB-encoded, so the image was brighter than
  the test assumed; Krom and Goo both drew the file correctly. New check:
  `c20.lit_s2r_orthoenv*.env_fixture`.
- **Declared expectations of the open views** (`orthosky`, `orthoenv`,
  `orthoenvoff`): a one-colour authored frame passes `frame_captured` only
  when the probe's read-back self-test returns its colour; `camera_moved`
  must show the same image as `authored`, because moving an orthographic
  camera sideways does not change its viewing direction. Goo's settings
  check accepts the Sky or Environment Texture world only in the scene that
  declares it.
- **compiled.inc** is now read with Windows line endings (CRLF). The 22
  identity failures of run 1 came from this alone.

## 5. Run the complete suite

### 5a. If you approved D21 option (a)

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --previous-fuzion-sdk $Previous --cmft-opencl-off `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

Exports take somewhat longer, because cmft filters every face on the CPU.

### 5b. If you did not

The same command without `--cmft-opencl-off`.

**Exit code** (`$LASTEXITCODE`): 0 means no failures, 1 failures, 2 a usage error.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| `lit_s2r_orthofilltransparent_*` | Now starts: the C18 panels on a flat dark blue-grey background, as `orthofill` (in run 1 it stayed black until the timeout) |
| `lit_s2r_orthoenv_*` | No objects: one flat colour, a light grey-green at first, then a darker blue-green after the camera turns; then a perspective view of coloured cells. The colours are deeper than in run 1 |
| `lit_s2r_orthoenvoff_*` | No objects: stock C20 in the orthographic states (black, or in forward an earlier frame left on screen), then the perspective view of cells |
| Everything else | As in run 1 |

## 6. Read the results

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**. The header line also says
  which cmft setting the run used.
- The one documented skip (`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`)
  is as before.

The checks that failed in run 1:

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "orthofilltransparent","identity_transparent","\| c23\.","env_fixture","orthoenv","orthosky","goo_settings\.lit_s2r_ortho","envmap_cmft_jitter","envmap_generator_identical"
```

- `c23.*`: as documented on both SDKs, and the workaround in the two
  transparent scenes.
- `c20.lit_s2r_orthoenv*.env_fixture`: all 32 cells exact, as Krom and as
  Blender read them.
- `c20.lit_s2r_orthoenv_*.open_view`: the colour along the forward axis
  within 1 level.
- `runtime.fuzion.lit_s2r_ortho{sky,env,envoff}_*.frame_captured`:
  "a uniform frame, as this scene expects ... the read-back self-test
  returned its colour".
- `runtime.fuzion.lit_s2r_ortho{sky,env,envoff}_*.state_camera_moved`:
  "the same image as authored, as expected".
- `regression.envmap_cmft_jitter.*` (INFO): with 5a there should be none;
  any radiance-map difference fails its identity check. With 5b, these list
  the accepted differences, as in run 1.

## 7. What to send

- `RESULTS.md`, `results.json` and `junit.xml` from `$Results`.
- If any `parity.c20.*` or `c20.*.open_view` check fails, a zip of
  `$Results\parity\c20`.
- If an identity check fails on a radiance map, the two files it names,
  from `$Results\stock\<scene>\project\...` and `$Results\fuzion\<scene>\project\...`.
- A note of what the Krom windows showed (step 5).

C20 is validated only by a run with 0 failures on the Fuzion SDK. AV TEST's
project check stays deferred until AV TEST exists.
