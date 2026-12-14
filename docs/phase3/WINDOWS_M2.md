# Windows validation, Phase 3 milestone M2 part 1: shadows, D13 and D15

PowerShell steps to:

- build a new Fuzion SDK with SDK patches 0011–0013 (Goo's shadow values for
  extension lights, Max Lights without the atlas for lit-node projects (D13),
  per-pass cull modes for lit-node materials (D15));
- run the full suite with Goo Engine 4.4.3, including the M2 scenes (step 6);
- check the results.

M2 part 1 passes when this run reports **0 failures on the Fuzion SDK**.
What it covers is in `M2_STATUS.md`. M2 as a whole is complete only after
part 2 (Shader Info, Toon BSDF) also passes.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder is created. `C:\Fuzion\FuzionSDK-m1b` and the older SDK
  folders are not touched, and the builder refuses to write into a folder
  that already exists.
- Results go into a new folder.
- No Windows setting and no Armory preference is changed by any command here.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For the frame-time scenes, as before: laptop on power, Windows power mode
  **Best performance**, GPU-heavy programs closed.

Set these variables in the PowerShell window you will use. Use the same
paths as in your M1 runs for `$Original`, `$Goo`, `$Stock` and `$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-m2"             # NEW Fuzion SDK, created in step 2
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-m2"           # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout to `main`

M2 part 1 is pushed to the branch `claude/gifted-franklin-lva7e6` on top of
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

Check that M2 part 1 is there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\engine\fuzion_armory\glsl\fz_shadows.glsl"
```

There must be thirteen patches, `0001` to `0013`, and the second command must
print `True`. If not, `main` does not have M2 part 1 yet: merge the branch
first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

Patches 0011–0013 change Iron's scene format and Armory's exporter, and the
Fuzion extension and runtime library changed, so the SDK must be rebuilt.
The builder copies your original SDK (only reading it), applies the thirteen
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

This lists the base, the thirteen patches (the newest is
`Let extensions choose a material's cull modes per pass`) and the extension
install.

```powershell
Test-Path "$Sdk\armory\blender\fuzion_armory\glsl\fz_shadows.glsl"
```

This must print `True`.

## 3. Python packages

Unchanged. Check that both are still installed in the Python that runs the
suite:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```

Without moderngl the checks that draw the generated shaders
(`parity.s2r.*.glsl_vs_analytic`) are skipped, not failed.

## 4. Goo source folder

Reuse `$GooSrc` from M0:

```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

It should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 5. GPU

No change: your M0 and M1 frame-time runs rendered on the RTX 5070 Laptop
GPU. The suite records the adapter for every run again (`runtime.gpu`).

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

Part 1 adds seven scenes (`lit_s2r_many_*`, `lit_s2r_cull_*`, `perf_cull_*`)
and changes the four shadowed ones. Expect the run to take somewhat longer
than M1c. The Goo render of `lit_s2r_shadowspot_forward` uses a 4096 shadow
cascade and is slower than the others. Do not click into Krom windows while
it runs.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| Earlier scenes | As in M1c |
| `lit_s2r_shadows_forward`, `_atlas_deferred`, `_shadowspot_forward`, `_shadowpoint_deferred` | The ball on the grey square from straight above, with sharp-edged shadows from each light (no speckled shadow acne on the ball or the square) |
| `lit_s2r_many_forward`, `_deferred` | The ball lit by a ring of 16 coloured lights around it; the colours shift as the probe moves and recolours the lights |
| `lit_s2r_cull_forward`, `_deferred` | A wider view from straight above: two bowls at the top, two balls at the bottom, a small reddish ball in the middle. The left bowl shows its inside. The right bowl (Backface Culling on) is invisible from above, but its shadow is still on the square |
| `perf_cull_off`, `_on`, `_stockshadow` | A 1920×1080 view at an angle over a grid of 36 bowls and balls on a ground, for about 10 s each. In `_on` and `_stockshadow` the bowls' insides are missing; in `_stockshadow` the bowls' shadows may be partly missing |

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

**The checks part 1 adds or changes:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "d13\.","d15\.","perf\.d15_cost","perf\.perf_cull"
```

- `d13.fuzion.<scene>.max_lights`: 16 lights in lit-node projects, Armory's
  4 in Goo-free ones (D13).
- `d15.fuzion.<scene>.cull_modes`: every material's camera and shadow cull
  modes and the back-face normal (D15).
- `perf.perf_cull_*` and `perf.d15_cost` (INFO): the frame times and D15's
  cost, camera pass (off − on) and shadow maps (on − stockshadow).

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "parity\.s2r\.lit_s2r_(shadow|atlas|many|cull)"
```

- `krom_vs_goo`, `krom_vs_analytic` and `goo_vs_analytic` of the shadowed
  scenes now have pass marks (M1: INFO). Outside a ±3 px band around the
  shadow edges of Goo's shadow model the usual tolerances apply; inside it,
  at most 10 % of pixels may be over ΔE_OK × 100 = 10.
- `goo_vs_analytic` is the first measurement of Goo's sun shadows with the
  new scene conditions (`M2_STATUS.md` §2.4).
- `every_light_visible`: each light changes enough pixels that a missing
  light would fail.
- `lit_s2r_principled_forward.krom_vs_goo` stays INFO (D10).

**M1's fixes must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo","identical_output"
```

All must be PASS.

## 8. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Fuzion: " -CaseSensitive
```

This should print nothing. It looks for the Fuzion runtime warnings (a light
without Fuzion values, a fifth shadowed light of a kind, more lights than Max
Lights), which the probe copies into its log; none of them applies to these
scenes.

## 9. Send the results back

Please send:

- `RESULTS.md`, `results.json`, `junit.xml` from `$Results`;
- a zip of `$Results\parity\s2r` (the side-by-side Goo | Krom | difference
  images and the metrics):

```powershell
Compress-Archive -Path "$Results\parity\s2r" -DestinationPath "$Work\s2r-m2.zip"
```

- a note of what the Krom windows showed (step 6).

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json`, any
`krom-cwd\stderr.txt` and the `capture.ppm.*.ppm` files.

## 10. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
  Patches 0011–0013 change nothing for projects without lit-node materials;
  the identity scenes check that on every run.
- **Older SDK folders.** Keep `FuzionSDK-m1b` until you have approved part 1.
  Rename rather than delete, and never run a delete command on `$Original`.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
