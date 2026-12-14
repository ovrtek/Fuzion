# Windows validation, Phase 3 M2 part 2: the C20 World background (D19, D20, SDK patch 0016)

PowerShell steps to:

- build a new Fuzion SDK with SDK patch 0016 (a full-screen World pass for
  orthographic scene cameras, behind a project setting that is off by
  default and takes effect only in projects with Goo-node materials);
- run the full suite with Goo Engine 4.4.3, including the new C20 scenes and
  a comparison against your validated `FuzionSDK-toon` (step 6);
- export AV TEST with the stock SDK and with the new SDK, **with the C20
  setting switched on** for the Fuzion export, and compare the two exports
  file by file (step 9);
- check the results.

**Do this only after the Toon BSDF run (`WINDOWS_M2P2_TOON.md`) has passed.**
This run reads the SDK that run built, `C:\Fuzion\FuzionSDK-toon`, as its
"previous" SDK. The Toon run itself uses the Toon commit `c310395`, not this
one.

This step passes when the suite reports **0 failures on the Fuzion SDK** and
the AV TEST comparison says **IDENTICAL** (apart from the differences it
explains). What the step covers is in `M2_STATUS.md` §15 and
`C20_PROPOSAL.md`. It is C20 only: it contains nothing of the Toon step,
which keeps its own SDK folder and its own run.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read. The suite checks
  this again (`sdk.original_unchanged`).
- A **new** SDK folder is created, `C:\Fuzion\FuzionSDK-c20`. The validated
  `FuzionSDK-m2` and `FuzionSDK-c18`, and `FuzionSDK-toon`, are not changed:
  the builder refuses to write into a folder that already exists.
- `FuzionSDK-toon` is **read** by this run (`--previous-fuzion-sdk`): the
  suite exports earlier scenes with it, only exporting, and compares them
  with the new SDK's exports. It fingerprints `FuzionSDK-toon` before and
  after and checks with git that none of its tracked files changed
  (`sdk.previous_fuzion_intact_before_run`, `sdk.previous_fuzion_unchanged`).
- AV TEST is only read: step 9 copies its folder into a new folder outside
  it and exports the copies. The C20 setting is switched on in the Fuzion
  copy's memory only; nothing is saved.
- Results go into new folders.
- No Windows setting and no Armory preference is changed by any command here.

Use Windows PowerShell 5.1 or PowerShell 7. A line ending in a backtick (`` ` ``)
continues on the next line.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**, GPU-heavy
  programs closed: this run measures the World pass's frame-time cost.

Set these variables in the PowerShell window you will use. Use the same
paths as in your Toon run for `$Original`, `$Goo`, `$Stock` and `$GooSrc`:

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-c20"            # NEW Fuzion SDK, created in step 2
$Previous = "C:\Fuzion\FuzionSDK-toon"           # the Toon run's SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-c20"          # NEW results folder
Set-Location $Repo
```

Run all the steps below in this same window.

## 1. Update the Fuzion checkout

The C20 commit is on the branch `claude/gifted-franklin-lva7e6`, on top of
the Toon commit. Merge the branch into `main` on GitHub as before (after
the Toon run has passed). Then:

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

Check that the C20 commit is there:

```powershell
Get-ChildItem "$Repo\sdk\patches" | Select-Object Name
```
```powershell
Test-Path "$Repo\engine\fuzion_armory\orthoworld.py"
```

There must be sixteen patches, `0001` to `0016`, and the second command must
print `True`. If not, `main` does not have the C20 commit yet: merge the
branch first. To test the branch without merging, run
`git -C $Repo checkout claude/gifted-franklin-lva7e6` and
`git -C $Repo pull --ff-only origin claude/gifted-franklin-lva7e6` instead.

## 2. Build the new Fuzion SDK

Patch 0016 changes Armory's world exporter (`make_world.py`, plus the
documentation in `node_meta.py`) and both render paths
(`RenderPathForward.hx`, `RenderPathDeferred.hx`), and the Fuzion extension
and run-time library changed, so the SDK must be rebuilt. The builder copies
your original SDK (only reading it), applies the sixteen patches as git
commits and installs the Fuzion extension and run-time library. It needs
about as much disk space as your original SDK.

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

This lists the base, the sixteen patches (the newest is
`Let extensions draw the World background for orthographic cameras (Fuzion C20)`)
and the extension install.

```powershell
Test-Path "$Sdk\armory\Sources\fuzion\OrthoWorld.hx"
```

This must print `True` (the run-time class of the World pass).

Check that the Toon SDK is intact before the run reads it:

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

No change. The suite records the adapter for every run (`runtime.gpu`), and
the frame-time scenes must name the RTX 5070 Laptop GPU.

## 6. Run the complete suite

```powershell
py tools\tests\run_tests.py --blender $Goo `
    --original-sdk $Original --stock-sdk $Stock --fuzion-sdk $Sdk `
    --previous-fuzion-sdk $Previous `
    --work $Work --compile --run --headless --goo-render --goo-source $GooSrc
```

This step adds these scenes, each forward and deferred, each exported with
both SDKs (`M2_STATUS.md` §15.3):

- `lit_s2r_orthofill*`: the C18 panel scenes with the World background and
  the C20 setting **on**, in the four on/off combinations of the C18 clip
  and lens-shift settings, and with Film > Transparent;
- `lit_s2r_orthoworld{shift,shiftonly,off}_*`: the same with the setting
  **off** (the negative controls: stock C20 as documented);
- `lit_s2r_orthosky_*`, `lit_s2r_orthoenv_*`, `lit_s2r_orthoenvoff_*`: open
  views of a Nishita sky and of an environment image, the camera moved,
  turned and switched to perspective at run time;
- `lit_s2r_orthofillpost_*`: `orthofill` with Armory's Vignette
  post-process;
- `lit_s2r_orthofillshadow_*`: the shadowed sphere scene with the setting on;
- `perf_world_*` (12 scenes): frame times with the setting off and on.

Expect the run to take noticeably longer than the Toon run: about 40 more
scenes, most of them run in Krom and rendered in Goo. Do not click into Krom
windows while it runs.

**Please watch the Krom windows once** and note what they show. All views
are from straight above unless stated; the world colour is a dark
blue-grey.

| Scene | What the window should show |
|---|---|
| Earlier scenes | As in the Toon run |
| `lit_s2r_orthofill*` | The C18 panels (grey ground with a hole, coloured panels) and, where nothing is drawn, a **flat dark blue-grey background** with no ring, disc or black area. A magenta panel shows through the hole where the C18 clip correction is on (`orthofill`, `orthofillshift`, `orthofilltransparent`, `orthofillpost`). In `orthofill` the view also slides sideways and turns by 30° |
| `lit_s2r_orthofillpost_*` | As `orthofill`, darker towards the corners (the vignette), the background included |
| `lit_s2r_orthoworld*` | Stock C20, as in C18b: a ring and a stale grey disc in forward, a dark area in deferred |
| `lit_s2r_orthoenv_*`, `lit_s2r_orthosky_*` | No objects: one flat colour that changes when the camera turns, then, in the last state, a perspective view of coloured cells (the environment) or a sky gradient |
| `lit_s2r_orthoenvoff_*` | No objects: stock C20, the background missing or not flat |
| `lit_s2r_orthofillshadow_*` | The same as `orthoshadow`: a ball casting shadows on a grey ground that fills the window |
| `perf_world_*` | Nine balls on a ground, background around it, for about 8 seconds each |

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

**The C20 checks:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "\| c20\.","\| parity\.c20\.","perf\.c20_cost","identical_output\.lit_s2r_ortho","identical_output\.perf_world"
```

- `c20.<scene>.setting_registered`, `.camera_flag`, `.world_pass`,
  `.export_notes`, `.runtime_flag_headless`, `.runtime_flag_krom`: the
  setting, the camera flag and the World pass context exactly where the
  setting takes effect, and nowhere else.
- `parity.c20.lit_s2r_orthofill*.background_krom` and `background_goo`: the
  world colour (±1 level) where nothing is drawn, on no drawn pixel, and
  never on the panel just inside Clip End (`far_panel_in_view`).
- `parity.c20.lit_s2r_orthofill*.glsl_vs_analytic`, `krom_vs_analytic`,
  `goo_vs_analytic`, `krom_vs_goo`: as in C18, with the background included
  for Krom and Goo.
- `c20.lit_s2r_orthoworld*.sky_dome_as_documented`: with the setting off,
  stock C20 exactly as before (the negative control).
- `c20.lit_s2r_orthoenv_<r>.open_view`, `c20.lit_s2r_orthosky_<r>.open_view`
  (and `parity.c20.*.krom_vs_goo` for the environment image): one colour
  along the camera's forward axis in the orthographic states, changed by
  turning; the stock dome in the perspective state.
  `c20.*.perspective_same_on_and_off`: the perspective state looks the same
  with the setting on and off.
- `parity.c20.lit_s2r_orthofillpost_<r>.vignette_krom`: each capture equals
  `orthofill`'s with the vignette applied, background included; its text
  also reports that the capture without the vignette fails.
- `c20.lit_s2r_orthofillshadow_<r>.same_as_setting_off_krom` (and `_glsl`):
  the shadowed scene with the setting on gives exactly `orthoshadow`'s
  images. The scene's own `parity.s2r.lit_s2r_orthofillshadow_<r>.*` checks
  are those of every shadowed scene.
- `c20.perf_world_*.camera_flag`: only the orthographic camera with the
  setting on is marked.
- `perf.c20_cost`: the frame-time cost, on minus off, per view (information).
- `identical_output.lit_s2r_ortho*` and `identical_output.perf_world_*`:
  with the setting in effect, only the camera flag, the World pass's context
  (in the world's data and in `shader_datas`), its vertex shader file and
  the `_FzOrthoWorld` define may differ from stock; each is named in the
  text. Every other file must be identical.

**Earlier milestones and Goo-free projects must still pass:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "previous_fuzion","identical_output\.identity","identical_output\.gameplay","lit_s2r_atlas_deferred\.state_","lit_s2r_rig_forward\.krom_vs_goo","d13\.","d15\.","\| c18\.","\| toon\."
```

All must be PASS (or INFO where they were INFO in the Toon run).
`regression.previous_fuzion_identical.<scene>` must report the scene's files
identical to `FuzionSDK-toon`'s export.

**The radiance-map generator:**

```powershell
Select-String -Path "$Results\RESULTS.md" -Pattern "envmap_generator_identical","envmap_cmft_jitter"
```

`sdk.envmap_generator_identical` (INFO) must begin with `identical:` and
say `make_world.py differs only by patch 0016`. Patch 0016 changes that
file outside its probe code (`M2_STATUS.md` §15.4). If it begins with
`NOT identical`, every radiance map must match byte for byte; send me the
line. Any `regression.envmap_cmft_jitter.*` line is INFO, as in M1c.

## 8. Confirm that no runtime exceptions remain

```powershell
Get-ChildItem "$Results\fuzion" -Recurse -Filter stderr.txt | ForEach-Object { $_.FullName; Get-Content $_.FullName -TotalCount 5 }
```

This must print nothing.

```powershell
Select-String -Path "$Results\fuzion\*\*.log" -Pattern "Could not load"
```

This must print nothing.

## 9. AV TEST: stock and Fuzion exports compared, with the C20 setting on

D20 requires Goo-free projects, AV TEST included, to export byte for byte as
stock **even with the setting on**. This step exports AV TEST with the stock
copy, and with the new SDK with `fz_ortho_world_fill` switched on in the
copy's memory, and compares every generated file. It **changes nothing in
AV TEST**, in the same ways as in the Toon run's step 9: it exports copies
in `$AvOut`, which must be outside AV TEST's folder; it fingerprints AV
TEST's folder before and after; Goo Engine starts with an isolated profile;
the setting is never saved.

```powershell
$AvTest = "D:\path\to\AV TEST\AVTest.blend"     # AV TEST's main .blend (only copied)
$AvOut  = "C:\Fuzion\avtest-identity-c20"       # NEW folder, outside AV TEST's folder
```
```powershell
py tools\investigations\project_identity.py --blender $Goo --blend $AvTest `
    --stock-sdk $Stock --fuzion-sdk $Sdk --out $AvOut --fuzion-setting fz_ortho_world_fill
```
```powershell
Get-Content "$AvOut\PROJECT_IDENTITY.md"
```

- The first lines must say the project folder is **unchanged**, and
  "Fuzion settings switched on for the Fuzion export: `fz_ortho_world_fill`
  (True)".
- **Verdict: IDENTICAL** (or *IDENTICAL apart from the explained differences
  below*: the inactive Standard-tonemap block of patch 0006, and, if AV TEST
  uses world probes, Blender's JPEG comment stamps and cmft's run-to-run
  jitter in radiance maps).
- The "Cameras" line lists AV TEST's cameras and their types, and the
  Armory background. With no Goo-node materials, the World pass is not
  exported whatever they are.
- **Goo-node materials** should be *none*. If AV TEST has Goo-node
  materials, differences are expected by design; tell me, because then the
  C20 setting would take effect in AV TEST if switched on (it stays off
  unless you switch it on).

The exit code is 0 for IDENTICAL with the folder unchanged, 1 otherwise. If
AV TEST has several `.blend` files with their own scenes, run the tool once
per file, each with its own `--out` folder.

If you have not yet run the read-only camera check of
`WINDOWS_C20_AVTEST_CHECK.md`, it can be run now with the same `$AvTest`; it
reports whether AV TEST's own cameras are exposed to stock C20.

## 10. Send the results back

Please send:

- `RESULTS.md`, `results.json`, `junit.xml` from `$Results`;
- `$AvOut\PROJECT_IDENTITY.md` and `$AvOut\project_identity.json` (do **not**
  send `$AvOut\stock\` or `$AvOut\fuzion\`: they contain copies of AV TEST);
- a zip of the C20 and C18 images:

```powershell
Compress-Archive -Path "$Results\parity\c20", "$Results\parity\c18" -DestinationPath "$Work\c20.zip"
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
- **What changes for a project on this SDK.** Nothing, unless you switch on
  *Fill the World Background for Orthographic Cameras (C20)* in Render
  Properties > Armory Project > Fuzion. With it on, in a project with
  Goo-node materials and the World background, orthographic scene cameras
  show the World behind everything: a plain colour, the environment image
  or Armory's sky along the camera's forward axis (one colour for the whole
  background, as Goo shows it). Perspective cameras, Play in viewport and
  Goo-free projects keep stock behaviour; **the perspective-camera cases of
  C20 stay open**.
- **Older SDK folders.** Keep `FuzionSDK-m2`, `FuzionSDK-c18` and
  `FuzionSDK-toon`. Rename rather than delete, and never run a delete command
  on `$Original`.
- **Licensing.** The World pass's vertex shader and `OrthoWorld.hx` are
  independent rewrites, not clean-room work, and are flagged for the legal
  review (`docs/PROVENANCE.md`); the GPL provenance review stays open as a
  release blocker.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
