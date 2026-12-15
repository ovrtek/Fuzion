# Windows validation, Phase 3 M2 part 2: Shader Info gate 2a (four outputs, D25)

PowerShell steps to:

- build a new Fuzion SDK, `C:\Fuzion\FuzionSDK-si-2a`, from the gate 2a
  commit (the Shader Info node: Diffuse Shading, Cast Shadows, Ambient
  Lighting and Half-lambert factor, with the D25 fallbacks and warnings);
- run the full suite with Goo Engine 4.4.3, D21 on, with your validated
  `FuzionSDK-c20-0016` as the previous SDK: **every existing scene** (105 of
  them) must export byte for byte as it does on `FuzionSDK-c20-0016`;
- package the results.

What gate 2a covers, and what it does not, is in `M2_STATUS.md` §16 and
`SHADER_INFO_PLAN.md` §5.1 and §5.5. Self Shadows (gate 2c), light groups
(gate 2b, D26) and Shadow ID (step 4, D12) are **not** in it: in this SDK
they are the D25 fallbacks, each with an export warning.

**No SDK patch changed.** The 16 patches are those of `FuzionSDK-c20-0016`.
What changed is the Fuzion extension (`engine/fuzion_armory`), which the
builder installs into the SDK, so a new SDK folder is needed. Step 2 checks
this.

**Gate 2a is accepted only when all of these hold** (`SHADER_INFO_PLAN.md`
§7):

- "Failures on the Fuzion SDK" is **0**, with no unexpected stock failure;
- every `regression.previous_fuzion_identical.*` check passes (105 scenes
  identical to `FuzionSDK-c20-0016`'s export);
- the D21 checks pass (`sdk.cmft_mode`, `regression.radiance_maps_reproducible`);
- the SDK checks pass (`sdk.original_unchanged`,
  `sdk.fuzion_copy_intact_after_run`, `sdk.previous_fuzion_unchanged`);
- the frame-time scenes ran on the RTX 5070 Laptop GPU.

AV TEST's checks stay **deferred, not waived**, until AV TEST exists.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read
  (`sdk.original_unchanged` checks the ArmorySDK again).
- A **new** SDK folder is created, `C:\Fuzion\FuzionSDK-si-2a`. The builder
  refuses to write into a folder that already exists.
- `FuzionSDK-c20-0016` is only **read** (`--previous-fuzion-sdk`): the suite
  exports the earlier scenes with it, only exporting, and compares them with
  the new SDK's exports. It fingerprints it before and after and checks with
  git that none of its tracked files changed.
- `FuzionSDK-toon-0015`, `FuzionSDK-c18` and `FuzionSDK-m2` are not used or
  touched. Your earlier results folders are not touched.
- Results go into a new folder, `C:\Fuzion\TestResults-si-2a`, and one new
  zip file.
- The cmft OpenCL preference is set only in the isolated Blender profile the
  suite creates for each export inside the results folder (D21). Your own
  Goo Engine and Armory preferences are not read or changed.

Use Windows PowerShell 5.1 or PowerShell 7. A line that ends in a backtick
(`` ` ``) continues on the next line; copy each block whole.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the run measures Shader Info's frame-time cost).

Set these variables. `$Original`, `$Goo`, `$Stock` and `$GooSrc` are the same
as in your C20 runs:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-si-2a"          # NEW Fuzion SDK, created in step 2
$Previous = "C:\Fuzion\FuzionSDK-c20-0016"       # the validated C20 SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-si-2a"        # NEW results folder
$Zip      = "C:\Fuzion\si-2a-validation.zip"     # NEW results package (step 8)
Set-Location $Repo
```

```powershell
Test-Path $Sdk; Test-Path $Work; Test-Path $Zip
```

All three must print `False`. If one prints `True`, choose another name for
it. Do not delete an existing folder to make room.

## 1. Update the Fuzion checkout

The gate 2a commit is on the branch `claude/gifted-franklin-lva7e6`. Merge
the branch into `main` on GitHub as before. Then:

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
Test-Path "$Repo\engine\fuzion_armory\nodes\shader_info.py"
```

The last command must print `True`. If it prints `False`, `main` does not
have the gate 2a commit yet: merge the branch first. To test the branch
without merging, run `git -C $Repo checkout claude/gifted-franklin-lva7e6`
and `git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6`
instead.

## 2. Build the new Fuzion SDK

First confirm that no SDK patch changed since `FuzionSDK-c20-0016` was built
(commit `35a7a07`), and that the extension did:

```powershell
git -C $Repo diff --stat 35a7a07 HEAD -- sdk
```

This must print nothing.

```powershell
git -C $Repo diff --stat 35a7a07 HEAD -- engine
```

This lists `engine/fuzion_armory/lighting.py`, `litnodes.py`,
`nodes/__init__.py` and the new `nodes/shader_info.py`, and nothing under
`engine/Sources` or `engine/haxe`.

Then build. The builder copies your original SDK (only reading it), applies
the sixteen patches as git commits and installs the Fuzion extension and
run-time library. It needs about as much disk space as your original SDK.

```powershell
py tools\sdk\make_fuzion_sdk.py --source $Original --dest $Sdk
```
```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

The second command must print `SDK copy intact: YES`.

```powershell
Test-Path "$Sdk\armory\blender\fuzion_armory\nodes\shader_info.py"
```

This must print `True`. If the extension is installed under another folder
on your SDK, find it with
`Get-ChildItem $Sdk -Recurse -Filter shader_info.py | Select-Object FullName`
and send me the output instead.

Check that the previous SDK is intact before the run reads it:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

It must print `SDK copy intact: YES`. If it does not, stop and send me the
output; do not run step 5.

## 3. Python packages and Goo source

Unchanged:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. What this run adds

Scenes (`M2_STATUS.md` §16.3), each exported with both SDKs; stock reports
the Shader Info node as not supported (an expected failure):

- `lit_s2r_info_*`, `lit_s2r_infospot_*`, `lit_s2r_infowindow_*`,
  `lit_s2r_infodim_*`, `lit_s2r_infomany_*`, each forward and deferred (the
  deferred ones exported as binary ArmPack): six spheres over a ground,
  one material per Shader Info output, with toon ramps, Shader to RGB in the
  same material, and a plain Shader to RGB control; a uniform world of
  **Strength 2**. Lights: sun, two points and a spot with shadows (`info`);
  a spot whose cone covers part of the ground (`infospot`); a point with a
  Custom Distance and no shadows (`infowindow`); two dim points, total
  weight below 1 (`infodim`); 16 points (`infomany`);
- `lit_s2r_inforig_forward`: the skinned rig with a Shader Info toon
  material, pose held, lights moved;
- `lit_s2r_infoenv_forward`: an environment-image world (Ambient Lighting
  measured, information only);
- `info_fallback_forward`, `_deferred` (export only): the D25 fallbacks
  (Self Shadows linked, material and node light groups, Shadow ID), each
  next to a twin without the setting;
- `perf_info_*` (12 scenes): a Shader Info toon material against the same
  scene with a Shader to RGB toon material, at 1, 4 and 16 lights, forward
  and deferred.

The previous-SDK comparison now covers every scene that existed before gate
2a (105, up from 17), as gate 2a's requirement 5 asks. Those runs only
export, but with D21 cmft filters every world on the CPU, so **expect the
run to take noticeably longer than the C20 retest**. Do not click into Krom
windows while it runs.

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

**Please watch the Krom windows once** and note what they show. All Shader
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

- **"Failures on the Fuzion SDK"** must be **0**; the header line ends with
  `cmft OpenCL off (--cmft-opencl-off, D21 option a)`.
- The one documented skip (`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`)
  is as before.
- **XFAIL** lines are the stock copy's known defects (C10 and the others),
  as before, now also for the Shader Info scenes.

**The Shader Info checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| shaderinfo\.","parity\.s2r\.lit_s2r_info","perf\.info_cost","npr\.s2r\.lit_s2r_info"
```

- `parity.s2r.lit_s2r_info*.glsl_vs_analytic`, `krom_vs_analytic`,
  `goo_vs_analytic`, `krom_vs_goo`: within the plan's limits (mean ΔE_OK
  at most 1.0 and at most 1 % of pixels over 2, ΔE_OK being the OKLab
  distance × 100; shadowed scenes with the shadow-edge band). `infoenv`'s comparisons are INFO (measured).
- `shaderinfo.<scene>.fuzion_translates`: one `fz_shader_info` call per node
  that uses a light-loop output, none in the other materials.
- `shaderinfo.<scene>.stock_rejects`: stock names `SHADERINFO` as not
  supported.
- `shaderinfo.<scene>.no_fallback_warnings`: no D25 warning in the
  ordinary scenes.
- `shaderinfo.<scene>.toon_threshold`: under 0.5 % of a constant ramp's
  pixels on the wrong side, for each of glsl, krom and goo.
- `shaderinfo.<scene>.negative_controls` and
  `shaderinfo.negative_controls_cover_every_rule`: the reference with one of
  Goo's rules broken (or the World's Strength ignored) fails the comparison.
- `shaderinfo.info_fallback_<r>.d25_fallbacks`: each fallback warns once,
  naming the material and the node, and leaves the shaders as without the
  setting.
- `perf.info_cost`: Shader Info's cost per light count (information).

**Earlier milestones and Goo-free projects must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "previous_fuzion","identical_output\.identity","identical_output\.gameplay","sdk\.","d13\.","d15\.","\| c18\.","\| c20\.","\| toon\."
```

- `regression.previous_fuzion_identical.<scene>`: 105 PASS, each "N files
  identical to the previous Fuzion SDK's export". The only exception
  allowed is in `materials` (the node-coverage scene): its Shader Info
  coverage material, which `FuzionSDK-c20-0016` could not translate and
  this SDK can; the text then names that material's files and scene entry,
  and nothing else may differ.
- `sdk.cmft_mode`: PASS, "recorded off in all N exports";
  `regression.radiance_maps_reproducible`: PASS, "N of N radiance maps
  byte-identical"; no `regression.envmap_cmft_jitter` line.
- `sdk.envmap_generator_identical` (INFO) begins with `identical:` as in the
  C20 retest.

No script exception may remain:

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If it lists files, include them in the package.

## 7. If something failed

Keep everything; do not rerun into the same folder. Send the package of
step 8 with the extra files it lists for the failing checks.

## 8. Package the results

This copies what I need into one folder and zips it. It does not change
`$Work`.

```powershell
$Pack = Join-Path $env:TEMP "si-2a-validation"
if (Test-Path $Pack) { Remove-Item $Pack -Recurse -Force }
New-Item -ItemType Directory $Pack | Out-Null
Copy-Item "$Results\RESULTS.md", "$Results\results.json", "$Results\junit.xml" $Pack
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
scene's two export logs (example for one scene; repeat for each):

```powershell
$Scene = "lit_states"
Copy-Item "$Results\previous\$Scene.log" (Join-Path $Pack "$Scene-previous.log")
Copy-Item "$Results\fuzion\$Scene.log" (Join-Path $Pack "$Scene-fuzion.log")
```

Write your notes on the Krom windows (step 5) into the package, then zip it:

```powershell
notepad (Join-Path $Pack "krom-notes.txt")
```
```powershell
Compress-Archive -Path "$Pack\*" -DestinationPath $Zip
Get-Item $Zip | Select-Object FullName, Length
```

Send me `C:\Fuzion\si-2a-validation.zip`.

## 9. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **What changes for a project on this SDK.** Projects without Goo-specific
  nodes export exactly as before. In a project with Goo nodes, a material
  with a Shader Info node now gets Goo's Diffuse Shading, Cast Shadows,
  Ambient Lighting and Half-lambert factor. Until gates 2b and 2c: a linked
  Self Shadows output gives 1.0 (no shadow), light groups are not applied
  (every light counts), and Shadow ID is ignored, **each with an export
  warning naming the material and the Shader Info node** (D25). These are
  listed as *Not implemented* in the compatibility matrix, not as parity.
- **Older SDK folders.** Keep `FuzionSDK-m2`, `FuzionSDK-c18`,
  `FuzionSDK-toon-0015` and `FuzionSDK-c20-0016`. Rename rather than delete,
  and never run a delete command on `$Original`.
- **Licensing.** `fz_shader_info` and its parser are independent rewrites,
  not clean-room work, and are flagged for the legal review
  (`docs/PROVENANCE.md`); the GPL provenance review stays open as a release
  blocker.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
