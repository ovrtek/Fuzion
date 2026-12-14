# Windows validation, Phase 3 M2 part 2: Toon BSDF (D18, SDK patch 0015)

PowerShell steps to:

- build a new Fuzion SDK with SDK patch 0015 (Fuzion may draw a Toon BSDF,
  but only in projects that already contain Goo-specific material nodes);
- run the full suite with Goo Engine 4.4.3, including the new Toon scenes and
  a comparison against your validated `FuzionSDK-c18` (step 6);
- export AV TEST with the stock SDK and with the new SDK and compare the two
  exports file by file (step 9);
- check the results.

This step passes when the suite reports **0 failures on the Fuzion SDK** and
the AV TEST comparison says **IDENTICAL**. What the step covers is in
`M2_STATUS.md` §14 and `PHASE3_PLAN.md` §9.7. It is Toon BSDF only: the C20
World-background fix (patch 0016) is a later, separate step with its own SDK
folder and its own run.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder is created, `C:\Fuzion\FuzionSDK-toon`. The validated
  `C:\Fuzion\FuzionSDK-m2` and `C:\Fuzion\FuzionSDK-c18` are not changed: the
  builder refuses to write into a folder that already exists.
- `FuzionSDK-c18` is **read** by this run (`--previous-fuzion-sdk`): the
  suite exports fourteen earlier scenes with it, only exporting (no Krom, no
  Goo render, no compile), and compares them with the new SDK's exports. It
  fingerprints `FuzionSDK-c18` before and after (every file's path, size and
  modification time) and checks with git that none of its tracked files
  changed; either check failing is a failure of the run (`sdk.previous_fuzion_intact_before_run`,
  `sdk.previous_fuzion_unchanged`). Python writes no bytecode into it.
- AV TEST is only read: step 9 copies its folder into a new folder outside
  it and exports the copies (details there).
- Results go into new folders.
- No Windows setting and no Armory preference is changed by any command here.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed (the suite still measures frame times).

Set these variables in the PowerShell window you will use. Use the same
paths as in your C18 runs for `$Original`, `$Goo`, `$Stock` and `$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-toon"           # NEW Fuzion SDK, created in step 2
$Previous = "C:\Fuzion\FuzionSDK-c18"            # validated C18 SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-toon"         # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Check out the Toon commit

The Toon commit is `c310395` on the branch `claude/gifted-franklin-lva7e6`.
The branch now also carries the next step's commit (C20, SDK patch 0016),
which has its own run afterwards (`WINDOWS_M2P2_C20.md`). So this run checks
out the Toon commit itself, whether or not you have merged the branch:

```powershell
git -C $Repo status --short
```

This must print nothing. If it lists files you changed, keep them with
`git -C $Repo stash` first.

```powershell
git -C $Repo fetch origin
```
```powershell
git -C $Repo checkout c310395
```

Git reports a "detached HEAD": that is expected, and no branch is changed.
Check that this is the Toon commit:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\engine\fuzion_armory\nodes\toon.py"
```

There must be fifteen patches, `0001` to `0015`, and the second command must
print `True`. If `git checkout c310395` says the commit is unknown, run
`git -C $Repo fetch origin claude/gifted-franklin-lva7e6` and try again.
After the run, `git -C $Repo checkout main` returns to `main`.

## 2. Build the new Fuzion SDK

Patch 0015 changes two files of Armory's exporter (`node_meta.py` and the
material-signature line of `exporter.py`), and the Fuzion extension changed, so the SDK must be rebuilt. The builder copies your
original SDK (only reading it), applies the fifteen patches as git commits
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

This lists the base, the fifteen patches (the newest is
`Let extensions handle a node type only where a condition holds (Fuzion D18)`)
and the extension install.

Check that the validated C18 SDK is still intact before the run reads it:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

It must print `SDK copy intact: YES`. If it does not, stop and send me the
output; do not run step 6 with `--previous-fuzion-sdk`.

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
    --previous-fuzion-sdk $Previous `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

This step adds four scenes, each exported with both SDKs:

- `identity_toon_forward` and `_deferred`: a **Toon-only project** (two Toon
  BSDF materials and no other Goo node). It must export byte for byte as
  stock Armory, and stock's own "BSDF_TOON not supported" warning must
  appear on both SDKs.
- `lit_s2r_toon_forward` and `_deferred`: a **project with Toon and other
  Goo nodes**: the sphere and the ground of `lit_s2r_lights_*` with a Toon
  BSDF inside their Shader to RGB, plus, out of view, a Toon BSDF material
  drawn by Armory's own path and its Diffuse BSDF twin. Compiled, run in
  Krom, rendered in Goo and compared, in every light state.

The **Goo project without Toon** is every earlier lit-node scene: fourteen of
them are also exported with `$Previous` and must be byte-identical to the
new SDK's exports (`regression.previous_fuzion_identical.*`).

Expect the run to take a little longer than C18b. Do not click into Krom
windows while it runs.

**Please watch the Krom windows once** and note what they show:

| Scene | What the window should show |
|---|---|
| Earlier scenes | As in C18b |
| `lit_s2r_toon_*` | The same picture as `lit_s2r_lights_*`: from straight above, a ball on a grey square, lit by four coloured lights, changing between the light states. Nothing else (the two Toon cubes are out of view) |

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

**The Toon checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| toon\.","identical_output\.identity_toon","identical_output\.lit_s2r_toon","parity\.s2r\.lit_s2r_toon","Toon"
```

- `toon.identity_toon_<r>.left_to_stock`: in the Toon-only project, Fuzion
  leaves every Toon BSDF to stock Armory.
- `toon.identity_toon_<r>.stock_warns`: stock Armory's own warning is
  logged, on both SDKs.
- `identical_output.identity_toon_<r>`: the Toon-only project exports byte
  for byte as stock (the inactive Standard-tonemap block of patch 0006 in
  the compositor shader is the only accepted difference, as in every
  Goo-free scene).
- `toon.identity_toon_forward.cache_follows_eligibility`: with Armory's
  build cache on and the Toon material untouched, its shader switches to
  Fuzion's when a Shader to RGB material is added and back to stock's when it
  is removed. Its text lists six steps; the `control` step must say
  "stock shader, kept" (it disables patch 0015's signature term on purpose,
  to show the check can fail).
- `toon.lit_s2r_toon_<r>.parsed_in_goo_project`: in the Goo-node project,
  Fuzion draws every Toon BSDF.
- `toon.lit_s2r_toon_<r>.armory_path_shaders_equal_diffuse`: the out-of-view
  Toon material draws with exactly the shaders of its Diffuse BSDF twin,
  apart from the colour clamp Goo applies.
- `toon.lit_s2r_toon_<r>.lit_node_shaders_equal_diffuse`: the same inside
  Shader to RGB, against the `lit_s2r_lights_<r>` build.
- `identical_output.lit_s2r_toon_<r>`: everything else in that project
  exports as stock. It may report that one material's shader data names a
  different, identical vertex shader file: Armory reuses an identical vertex
  shader under the name of the first material that wrote it, so the Toon
  material now gives its name to a shader the stock export named after
  another material. Accepted only when the data are otherwise equal and the
  texts identical.
- `parity.s2r.lit_s2r_toon_<r>.*`: `glsl_vs_analytic`, `krom_vs_analytic`,
  `goo_vs_analytic` and `krom_vs_goo`, every light state, against the exact
  Diffuse reference (the same pass marks as `lit_s2r_lights_*`).
- `regression.material_coverage`: `ShaderNodeBsdfToon` now reported as
  accepted in the materials scene (a Goo-node project).

**Earlier milestones and Goo-free projects must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "previous_fuzion","identical_output","lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo","d13\.","d15\.","\| c18\.","\| c20\."
```

All must be PASS (or INFO where they were INFO in C18b).
`regression.previous_fuzion_identical.<scene>` must report the scene's files
identical to `FuzionSDK-c18`'s export.

## 8. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 9. AV TEST: stock and Fuzion exports compared

Requirement 3 of D18 is that AV TEST keeps its existing behaviour whether or
not it contains a Toon BSDF. This step exports AV TEST with the stock copy
and with the new SDK and compares every generated file. It **changes nothing
in AV TEST**:

- it copies AV TEST's whole folder (without its `build_*` folders and
  `.git`) into `$AvOut\stock\project` and `$AvOut\fuzion\project`, and
  exports only those copies; `$AvOut` must be outside AV TEST's folder (the
  tool refuses otherwise). It needs about twice AV TEST's folder size on
  disk;
- linked libraries and images whose relative paths leave AV TEST's folder
  are pointed at the originals in memory only; nothing is saved;
- it fingerprints AV TEST's folder (every file's path, size and modification
  time) before and after, and fails if anything changed;
- Goo Engine starts with `--factory-startup` and an isolated profile inside
  `$AvOut`, so your preferences and add-ons are not loaded or changed; the
  SDK copies are only read.

```powershell
$AvTest = "D:\path\to\AV TEST\AVTest.blend"     # AV TEST's main .blend (only copied)
$AvOut  = "C:\Fuzion\avtest-identity-toon"      # NEW folder, outside AV TEST's folder
```
```powershell
py tools\investigations\project_identity.py --blender $Goo --blend $AvTest `
    --stock-sdk $Stock --fuzion-sdk $Sdk --out $AvOut
```

It exports for Krom, as Armory's Play button does (no compile, no Krom
window). It takes about as long as two exports of AV TEST.

```powershell
Get-Content "$AvOut\PROJECT_IDENTITY.md"
```

- The first lines must say the project folder is **unchanged**.
- **Verdict: IDENTICAL** (or *IDENTICAL apart from the explained differences
  below*: the inactive Standard-tonemap block of patch 0006, and, if AV TEST
  uses world probes, Blender's JPEG comment stamps and cmft's run-to-run
  jitter in radiance maps, the same exceptions the suite accepts).
- **Goo-node materials** should be *none*. If AV TEST has Goo-node materials,
  the report says so; then D13, D15, D16–D18 apply to it by design and the
  differences are expected. Tell me, because that would also mean a Toon
  BSDF in AV TEST is drawn by Fuzion (requirement 3 would then need your
  decision).
- **Toon BSDFs Fuzion shades (D18)** must be *none* for a Goo-free AV TEST.
- **Export warnings:** the same on both SDKs.

The exit code is 0 for IDENTICAL with the folder unchanged, 1 otherwise.
If AV TEST has several `.blend` files with their own scenes, run the tool once
per file, each with its own `--out` folder.

## 10. Send the results back

Please send:

- `RESULTS.md`, `results.json`, `junit.xml` from `$Results`;
- `$AvOut\PROJECT_IDENTITY.md` and `$AvOut\project_identity.json` (do **not**
  send `$AvOut\stock\` or `$AvOut\fuzion\`: they contain copies of AV TEST);
- a zip of the Toon scenes' images:

```powershell
Compress-Archive -Path "$Results\parity\s2r\lit_s2r_toon_*" -DestinationPath "$Work\toon.zip"
```

- a note of what the Krom windows showed (step 6).

**If any Krom run fails**, also send for that phase, from
`$Results\fuzion\<phase>\`: `krom.log`, `capture.ppm.log`,
`capture.ppm.progress.json`, `headless\report.json`, any
`krom-cwd\stderr.txt` and the `capture.ppm.*.ppm` files.

When you no longer need them, the AV TEST copies can be removed:

```powershell
Remove-Item -Recurse "$AvOut\stock", "$AvOut\fuzion"
```

## 11. After the run passes

- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **What changes for a project on this SDK.** Only in a project that already
  contains Goo-specific material nodes is a Toon BSDF drawn, as Goo draws
  it: as a Diffuse BSDF with the node's colour (clamped to non-negative
  values) and normal; Size, Smooth and the Diffuse/Glossy component are
  ignored, as in Goo. **Toon materials in such projects can look different
  from stock Armory**, which ignores the node and keeps the surface at its
  default values. A Toon BSDF alone does not make a project eligible.
- **Older SDK folders.** Keep `FuzionSDK-m2` and `FuzionSDK-c18` as the
  validated baselines. Rename rather than delete, and never run a delete
  command on `$Original`.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
