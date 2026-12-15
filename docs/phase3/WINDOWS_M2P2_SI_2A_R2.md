# Windows validation, Phase 3 M2 part 2: Shader Info gate 2a, run 2 (after the run 1 fixes)

PowerShell steps to:

- build a new Fuzion SDK, `C:\Fuzion\FuzionSDK-si-2a-r2`, with the
  corrected D25 light-group warning;
- record which light-group bit encoding your Goo Engine 4.4.3 uses;
- run the full suite with Goo Engine 4.4.3, D21 on, with your validated
  `FuzionSDK-c20-0016` as the previous SDK;
- package the results.

**Why a new SDK.** Run 1 (`FuzionSDK-si-2a`) was not accepted: 15 failures
on the Fuzion SDK (`M2_STATUS.md` §16.9). 14 came from the exporter's D25
light-group warning, which is fixed in the Fuzion extension
(`engine/fuzion_armory/nodes/shader_info.py`, commit `7094a92`); the
builder installs the extension into the SDK, so the fix needs a new SDK
folder. 1 came from a gap in the test harness (H10, commit `6d0a772`),
which needs no SDK change. **No SDK patch changed:** the 16 patches are
still those of `FuzionSDK-c20-0016`. Step 2 checks both.

**What stays as it is:** `FuzionSDK-si-2a` and `C:\Fuzion\TestResults-si-2a`
(run 1, kept as the failure baseline), `FuzionSDK-c20-0016` (only read, as
the previous SDK), `FuzionSDK-toon-0015`, `FuzionSDK-c18`, `FuzionSDK-m2`,
your Goo Engine and your original ArmorySDK. Nothing is deleted.

**Gate 2a is accepted only when all of these hold:**

- "Failures on the Fuzion SDK" is **0**, with no unexpected stock failure;
- the 15 checks that failed in run 1 pass: `shaderinfo.<scene>.no_fallback_warnings`
  (12), `shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks` (2) and
  `regression.previous_fuzion_identical.materials`;
- every `regression.previous_fuzion_identical.*` check passes (105 scenes);
- the D21 checks pass (`sdk.cmft_mode`, `regression.radiance_maps_reproducible`);
- the SDK checks pass (`sdk.original_unchanged`,
  `sdk.fuzion_copy_intact_after_run`, `sdk.previous_fuzion_unchanged`);
- every Shader Info rendering comparison passes again (they passed in
  run 1; the fix does not change any shader, so they must not change);
- the frame-time scenes ran on the RTX 5070 Laptop GPU.

AV TEST's checks stay **deferred, not waived**, until AV TEST exists.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read
  (`sdk.original_unchanged` checks the ArmorySDK again). Step 3 only reads
  one script file in your Goo Engine folder.
- A **new** SDK folder is created, `C:\Fuzion\FuzionSDK-si-2a-r2`. The
  builder refuses to write into a folder that already exists.
- `FuzionSDK-c20-0016` is only **read** (`--previous-fuzion-sdk`); the suite
  fingerprints it before and after and checks with git that none of its
  tracked files changed.
- Results go into a new folder, `C:\Fuzion\TestResults-si-2a-r2`, and one
  new zip file, `C:\Fuzion\si-2a-r2-validation.zip`.
- The cmft OpenCL preference is set only in the isolated Blender profile the
  suite creates for each export inside the results folder (D21). Your own
  Goo Engine and Armory preferences are not read or changed.

Use Windows PowerShell 5.1 or PowerShell 7. A line that ends in a backtick
(`` ` ``) continues on the next line; copy each block whole.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the run measures frame times).

Set these variables. `$Original`, `$Goo`, `$Stock` and `$GooSrc` are the same
as in run 1:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-si-2a-r2"       # NEW Fuzion SDK, created in step 2
$Previous = "C:\Fuzion\FuzionSDK-c20-0016"       # the validated C20 SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-si-2a-r2"     # NEW results folder
$Zip      = "C:\Fuzion\si-2a-r2-validation.zip"  # NEW results package (step 8)
$LgOut    = Join-Path $env:TEMP "goo-light-groups-script.txt"  # step 3's record
Set-Location $Repo
```

```powershell
Test-Path $Sdk; Test-Path $Work; Test-Path $Zip
```

All three must print `False`. If one prints `True`, choose another name for
it. Do not delete an existing folder to make room.

## 1. Update the Fuzion checkout

The fixes are on the branch `claude/gifted-franklin-lva7e6`. Merge the
branch into `main` on GitHub as before. Then:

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

Check that both fixes are in the checkout:

```powershell
git -C $Repo merge-base --is-ancestor 7094a92 HEAD; "engine fix: $LASTEXITCODE"
git -C $Repo merge-base --is-ancestor 6d0a772 HEAD; "harness fix: $LASTEXITCODE"
```

Both lines must end in `0`. If one ends in `1`, `main` does not have that
commit yet: merge the branch first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

Confirm that no SDK patch changed since `FuzionSDK-c20-0016` was built
(commit `35a7a07`):

```powershell
git -C $Repo diff --stat 35a7a07 HEAD -- sdk
```

This must print nothing. Then confirm that, since run 1's SDK
(`e4b8e89`), only the Shader Info parser changed in the extension:

```powershell
git -C $Repo diff --stat e4b8e89 HEAD -- engine
```

This must list only `engine/fuzion_armory/nodes/shader_info.py`.

Build. The builder copies your original SDK (only reading it), applies the
sixteen patches as git commits and installs the Fuzion extension and
run-time library. It needs about as much disk space as your original SDK.

```powershell
py tools\sdk\make_fuzion_sdk.py --source $Original --dest $Sdk
```
```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

The second command must print `SDK copy intact: YES`. Check that the new
SDK has the corrected parser:

```powershell
$Installed = "$Sdk\armory\blender\fuzion_armory\nodes\shader_info.py"
(Get-FileHash $Installed).Hash -eq (Get-FileHash "$Repo\engine\fuzion_armory\nodes\shader_info.py").Hash
```

This must print `True`. (If `$Installed` is not found, locate it with
`Get-ChildItem $Sdk -Recurse -Filter shader_info.py | Select-Object FullName`
and send me the output instead.) The suite checks the whole extension
again (`sdk.fuzion_extension_current`).

Check that the previous SDK is intact before the run reads it:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

It must print `SDK copy intact: YES`. If it does not, stop and send me the
output; do not run step 5.

## 3. Record your Goo Engine's light-group bit encoding

Run 1 showed that your Goo Engine stores Goo's default light group as
`(0, 0, 0, -2147483648)`, while Goo's source writes `(0, 0, 0, 1)`. The
likely reason is a one-line difference in Goo's light-group script
(`M2_STATUS.md` §16.9). This step reads that script in your Goo Engine
folder, so the explanation rests on your build rather than on an
assumption. It only reads.

```powershell
$GooDir = Split-Path $Goo
$LgScript = Get-ChildItem $GooDir -Recurse -Filter goo_engine_light_groups.py -ErrorAction SilentlyContinue
$LgScript | Select-Object FullName, Length, LastWriteTime
```

This should list one file (under `...\4.4\scripts\startup\`). Then:

```powershell
& {
    $LgScript | ForEach-Object {
        "file: $($_.FullName)"
        "sha256: $((Get-FileHash $_.FullName).Hash)"
        Select-String -Path $_.FullName -Pattern "SIZEOF_INT =", "MAX_LIGHT_GROUP_BIT =", "mask ="
    }
} | Tee-Object -FilePath $LgOut
```

Goo's source has `mask = 1 << ((bit + 1) % SIZEOF_INT)`. If your build shows
`mask = 1 << (bit % SIZEOF_INT)`, that confirms the explanation. Either way
the corrected exporter reads Goo's named groups, not the bits, so this step
does not decide the result; the file goes into the package (step 8). If no
file is listed, write that in your notes.

Python packages and Goo source, unchanged from run 1:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. What changed since run 1

- **The D25 light-group warning** decides from Goo's named groups and the
  Use Default / Ignore Default Shadows settings, not from the stored bits.
  Materials, nodes and lights in the default group only give no warning.
  Genuine named groups (the light `Key` in `Fuzion Rim`, the material and
  node groups of the fallback scene) still give it, naming the material
  and the node. The warning names groups, not bits.
- **The previous-SDK check of `materials`** also explains
  `cov_ShaderNodeShaderToRGB_mesh.vert.glsl` being absent, but only because
  Armory now reuses the identical vertex shader of the newly translated
  Shader Info coverage material; nothing else about Shader to RGB.
- No scene, threshold or shader changed. The run takes about as long as
  run 1.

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

0 means no failures, 1 failures, 2 a usage error.

**Please watch the Krom windows once and write down what they show** (run 1's
package had no notes, so the visual check is still unconfirmed). All Shader
Info views are from straight above, on a ground that fills the window:

| Scene | What the window should show |
|---|---|
| Earlier scenes | As in the C20 retest |
| `lit_s2r_info_*`, `_infospot_*`, `_infowindow_*`, `_infodim_*` | Two rows of three balls and a smaller ball between them, over a ground split in two: one half black and white (Cast Shadows: white where lit, dark in shadow), the other half shaded in colour. Some balls are smooth grey or coloured gradients, two show a hard two-tone toon step, one is a flat colour (Ambient Lighting). Lights move or change colour every few seconds. Large areas of pure white would be wrong |
| `lit_s2r_infomany_*` | One large grey ball and a ground lit by a ring of coloured lights; the ring moves, then changes colour |
| `lit_s2r_inforig_forward` | The test rig from M1, two-tone toon shading, holding a pose while the lights move |
| `lit_s2r_infoenv_forward` | The same layout lit by a sun and a point light, with an image world (the flat ball takes its colour from it) |
| `perf_info_*` | Balls on a ground, for about 8 seconds each |

Note if a window stays black, closes early, or shows an error dialog.

**Correction (after R2, `M2_STATUS.md` §16.11):** two statements in the
table above are wrong. The Shader Info windows do not change "every few
seconds": the probe applies each light state 3 frames after the previous one,
so each window shows all its states and closes after about 1.5 seconds. And
large white areas are correct on the Cast Shadows half of the ground, which
is white wherever it is lit. To watch the scenes with each state held for
about 5 seconds, use `WINDOWS_M2P2_SI_2A_KROM_VIEW.md`.

## 6. Read the results

```powershell
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
Get-Content "$Results\RESULTS.md" -TotalCount 12
```
```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| FAIL \|","\| SKIP \|"
```

- **"Failures on the Fuzion SDK"** must be **0**; the header names
  `FuzionSDK-si-2a-r2` and ends with
  `cmft OpenCL off (--cmft-opencl-off, D21 option a)`.
- The one documented skip (`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`)
  is as before.

**The checks that failed in run 1:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "no_fallback_warnings","d25_fallbacks","previous_fuzion_identical\.materials"
```

- `shaderinfo.<scene>.no_fallback_warnings`: 12 PASS, "no D25 warning: every
  light and material in Goo's default group".
- `shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks`: PASS, each
  material "warned as expected", ending with "stored light-group bits
  (information): Key (...), Sun (...)": your build's stored bits, recorded,
  not used.
- `regression.previous_fuzion_identical.materials`: PASS, naming the Shader
  Info coverage material's files and "shader files no longer written
  because Armory reuses the identical file of a newly translated material
  {...cov_ShaderNodeShaderToRGB_mesh.vert.glsl: ...cov_ShaderNodeShaderInfo_mesh.vert.glsl}".
  Any other file in its failure text would be a real difference.

**The other Shader Info checks** (all passed in run 1 and must pass again):

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| shaderinfo\.","parity\.s2r\.lit_s2r_info","perf\.info_cost"
```

**Earlier milestones and Goo-free projects:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "previous_fuzion","identical_output\.identity","identical_output\.gameplay","sdk\.","d13\.","d15\.","\| c18\.","\| c20\.","\| toon\."
```

- `regression.previous_fuzion_identical.<scene>`: 105 PASS.
- `sdk.cmft_mode`: PASS; `regression.radiance_maps_reproducible`: PASS; no
  `regression.envmap_cmft_jitter` line.
- `sdk.fuzion_extension_current`: PASS (the new SDK has this checkout's
  extension).

No script exception may remain:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If it lists files, they go into the package.

## 7. If something failed

Keep everything; do not rerun into the same folder. Send the package of
step 8 with the extra files it lists for the failing checks.

## 8. Package the results

This copies what I need into one folder and zips it. It does not change
`$Work`.

```powershell
$Pack = Join-Path $env:TEMP "si-2a-r2-validation"
if (Test-Path $Pack) { Remove-Item $Pack -Recurse -Force }
New-Item -ItemType Directory $Pack | Out-Null
Copy-Item "$Results\RESULTS.md", "$Results\results.json", "$Results\junit.xml" $Pack
if (Test-Path $LgOut) { Copy-Item $LgOut $Pack }
$Img = Join-Path $Pack "parity-s2r-info"
New-Item -ItemType Directory $Img | Out-Null
Get-ChildItem "$Results\parity\s2r" -File -Filter "lit_s2r_info*" |
    Where-Object { $_.Extension -ne ".ppm" } | Copy-Item -Destination $Img
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object {
    Copy-Item $_.FullName (Join-Path $Pack ("stderr-" + $_.Directory.Name + ".txt"))
}
```

If a `shaderinfo.*.negative_controls` check failed, add its images:

```powershell
Copy-Item "$Results\parity\s2r\negative" (Join-Path $Pack "parity-s2r-negative") -Recurse
```

If a `regression.previous_fuzion_identical.*` check failed, add that
scene's two export logs (example for `materials`; repeat for each):

```powershell
$Scene = "materials"
Copy-Item "$Results\previous\$Scene.log" (Join-Path $Pack "$Scene-previous.log")
Copy-Item "$Results\fuzion\$Scene.log" (Join-Path $Pack "$Scene-fuzion.log")
```

Write your notes on the Krom windows (step 5) into the package; please do
not skip this file this time:

```powershell
notepad (Join-Path $Pack "krom-notes.txt")
```
```powershell
Get-ChildItem $Pack -File | Select-Object Name, Length
```

The list must include `krom-notes.txt` and `goo-light-groups-script.txt`.
Then zip it:

```powershell
Compress-Archive -Path "$Pack\*" -DestinationPath $Zip
Get-Item $Zip | Select-Object FullName, Length
```

Send me `C:\Fuzion\si-2a-r2-validation.zip`.

## 9. After the run

- **Keep both gate 2a SDK folders.** `FuzionSDK-si-2a` is run 1's failure
  baseline; `FuzionSDK-si-2a-r2` is the candidate. Keep `FuzionSDK-m2`,
  `FuzionSDK-c18`, `FuzionSDK-toon-0015` and `FuzionSDK-c20-0016` as well.
  Rename rather than delete, and never run a delete command on `$Original`.
- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **What changes for a project on this SDK** is as in run 1's procedure
  (`WINDOWS_M2P2_SI_2A.md` §9), except that the light-group warning now
  appears only where a material, a Shader Info node or a light is really
  outside Goo's default group.
- **Gate 2a is not validated until I have reviewed this run** and you have
  accepted it. Gates 2b (D26) and 2c wait for that.
- **Licensing.** `fz_shader_info` and its parser are independent rewrites,
  not clean-room work, and are flagged for the legal review
  (`docs/PROVENANCE.md`); the GPL provenance review stays open as a release
  blocker.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
