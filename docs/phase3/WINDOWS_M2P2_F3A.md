# Windows validation, Phase 3: F3-A (light-group key in the material signature, SDK patch 0018)

**Status: run on 19 December 2026 and accepted; F3 is CLOSED** under
F3A-7, within its approved scope (decision D-F3W-1). Goo Engine 4.4.3,
`FuzionSDK-f3a` built from `b7584c2`: 5,845 passed, 0 failed, 0 failures
on the Fuzion SDK; every structured check in §6 passed. Results and
evidence: `docs/phase3/test-results/goo-4.4.3-windows-f3a/`;
`F3_A_DESIGN.md` §15; `M2_STATUS.md` §17.27. The procedure is kept as
the record of how the run was made; corrections P1–P4 (decision D-F3W-3)
are marked where they apply. *(Updated 19 December 2026, after the run.
This read: "**Status: proposed, not yet to be run.** The corrected Linux
functional validation was accepted on 18 December 2026, and the
controlled A15 timing (informational) on 19 December 2026
(`F3_A_DESIGN.md` §14). Run this procedure only after you authorise the
Windows run.")*
Decision **F3A-10** was approved on 18 December 2026 with conditions,
option (a): A4 and A6 keep their strict byte-for-byte comparison as a
visible record, and pass only when every difference from the fresh
export is one of the three recognised kinds of candidate stock defect
C27 and everything else is byte-identical (`F3_A_DESIGN.md` §12). This
procedure includes those checks, as corrected after your review of
F3A-10 (`F3_A_DESIGN.md` §13): every A4 and A6 cached comparison must be
present, complete and equivalent; every A4 and A6 step must be recorded
exactly once; the A4 fixtures must record what each case needs; and the
duplicates must be the same in all three no-edit cached exports.

PowerShell steps to:

- build a new Fuzion SDK, `C:\Fuzion\FuzionSDK-f3a`, with SDK patch 0018
  and the F3-A engine changes;
- run the full suite with Goo Engine 4.4.3, D21 on, with your accepted gate
  2b SDK `FuzionSDK-si-2b` as the previous SDK (F3A-6);
- package the results.

**No Krom viewing step.** F3A-4: manual Krom viewing is not required for
F3-A's byte-identical cases, provided the automated runtime checks pass. The
optional live-patch observation stays deferred, and the running game's
reload behaviour stays untested (F3A-5).

**Why a new SDK.** F3-A adds SDK patch **0018** (`node_meta.py`,
`exporter.py` and `mat_batch.py` of the exporter) and changes the Fuzion
extension (`engine/fuzion_armory/hooks.py` and
`engine/fuzion_armory/nodes/shader_info.py`). The builder applies patches
0001–0016 and 0018 (17 patches; 0017 stays reserved for D29(b1)) and
installs the extension, so F3-A needs its own SDK folder.

**What stays as it is:** `FuzionSDK-si-2b` (the accepted gate 2b SDK, only
read here as the previous SDK), `FuzionSDK-si-2a-r2`, `FuzionSDK-si-2a`,
`FuzionSDK-c20-0016`, `FuzionSDK-toon-0015`, `FuzionSDK-c18`,
`FuzionSDK-m2`, every earlier results folder, your Goo Engine and your
original ArmorySDK. Nothing is deleted.

## Acceptance (F3_A_DESIGN.md §6.3)

F3-A's Windows run (A13) is accepted only when all of these hold, and you
have reviewed and accepted the results (F3A-7):

1. "Failures on the Fuzion SDK" is **0**, with no unexpected stock failure.
2. **A1, A3, A10b, A10b-ctl, A10c reproductions:** on Goo the stale counts
   are recorded. A count of **0** stops the run for review, because the
   test could not fail there (the check text says "STOP FOR REVIEW").
3. **A2, A4, A5, A10a, A10b, A10c:** 21 of 21 (24 of 24 in the change
   scenes, 2 of 2 in A10a) correct by the independent oracle and equal to
   the fresh export's constants in every step.
4. **A5:** each live-patch case says "retained-cache behaviour exercised".
   A case that says "not exercised" does not count as evidence for Windows.
5. **A8, A11b:** every material signature is `FuzionSDK-si-2b`'s, with the
   key appended only for grouped Shader Info materials; every emitted
   Shader Info instance matches the key, the oracle and the decoded
   constants.
6. **A9:** every `regression.previous_fuzion_identical.*` check passes,
   with no new allowance.
7. **A14:** `sdk.original_unchanged`, `sdk.fuzion_copy_intact_after_run`
   and `sdk.previous_fuzion_unchanged` pass.
8. **A15** is recorded (INFO). A total export time above 1.10 times
   `FuzionSDK-si-2b`'s is flagged for review, not failed. These records
   time the new SDK first and `FuzionSDK-si-2b` minutes later, with 1
   warm-up and 5 timed exports, so they cannot separate an SDK effect
   from order or conditions; the controlled timing was run on Linux only
   (`F3_A_DESIGN.md` §14). A15 measures export time, not game
   performance.
9. **F3A-10 (C27), A4 and A6:**
   - A4 runs 19 steps in each scene-data format (JSON and binary):
     `fresh` and 18 cached steps, 38 A4 steps in all. Every cached step
     is compared with the fresh export: 18 comparisons per format, 36 in
     all;
   - each `f3.a4.<format>.<step>.raw_byte_identity` is recorded (INFO),
     one per cached step: 18 per format, 36 in all. It says
     `byte-identical` or `NOT byte-identical`; a cached step with C27
     says `NOT byte-identical`, and that is expected;
   - each `f3.a4.<format>.<step>.c27_recognised` is recorded (INFO), one
     per cached step (36 in all), with the C27 kinds and one example of
     each;
   - `f3.a4.json.steps` and `f3.a4.binary.steps` must PASS: all 19 steps
     recorded exactly once, in order, in each format;
   - each `f3.a4.<format>.<step>.comparison`, `.shader_content` and
     `.no_unexpected_difference` must PASS, 36 of each
     (`comparison`: the step's comparison is present, complete and
     equivalent);
   - each `f3.a4.<format>.<step>.fixture` must PASS, 36 in all: the four
     no-change cases record **0** changed oracle entries, every other case
     at least one;
   - `f3.a6.steps` must PASS (all 8 steps, each once, in order), and
     `f3.a6.<step>.comparison` in all 7 cached steps (7 records);
   - `f3.a6.<step>.no_shader_rewrite` must PASS in all 6 steps (6
     records);
     `again_cached` may write only new vertex shaders that the step's
     complete, equivalent comparison recognised as C27-A duplicates;
   - `f3.a6.c27_stability` must PASS: one complete, equivalent comparison
     per no-edit cached export, the same duplicates (file and kind) in
     all three, none added, none gone, none written again. If it says
     "STOP FOR REVIEW", that goes into your report;
   - every `f3.c27.controls.*` check, `f3.c27.controls.coverage` and
     `f3.c27.previous_stale_detected` must PASS. The `f3.c27.*` records
     marked INFO are the C27 evidence.

   On Goo, C27 may take a form the Linux runs did not show. Any
   difference that is not one of the three recognised kinds fails
   `no_unexpected_difference`. That failure is reported for review, not
   worked around.

   Step 6 checks these groups in `results.json`, by exact count where
   the test design fixes the number. A missing check is reported as
   missing, never counted as a pass.

AV TEST's checks stay **deferred, not waived**, until AV TEST exists.

**What is read and what is written**

- Your Goo Engine and ArmorySDK installations are only read.
- A **new** SDK folder is created, `C:\Fuzion\FuzionSDK-f3a`. The builder
  refuses to write into a folder that already exists.
- `FuzionSDK-si-2b` is only **read** (`--previous-fuzion-sdk`); the suite
  fingerprints it before and after.
- The F3 scenes, their projects and one linked library `.blend` are created
  inside the results folder; no project of yours is opened.
- Results go into a new folder, `C:\Fuzion\TestResults-f3a`, and one new
  zip file, `C:\Fuzion\f3a-validation.zip`. Step 7 also creates one new
  staging folder next to the zip, `C:\Fuzion\f3a-validation-staging-`
  followed by the time and a random suffix, and keeps it.
- The cmft OpenCL preference is set only in the isolated Blender profile the
  suite creates for each export (D21).

**Which PowerShell.** PowerShell 7 (`pwsh`). A line that ends in a backtick
(`` ` ``) continues on the next line; copy each block whole. If a block
fails or prints something other than what the step expects, stop and send
me the message; do not work around it.

## 0. Before you start

- Close Goo Engine and any Krom window.
- Laptop on power, Windows power mode **Best performance**.

```powershell
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-f3a"            # NEW Fuzion SDK, created in step 2
$Previous = "C:\Fuzion\FuzionSDK-si-2b"          # the accepted gate 2b SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-f3a"          # NEW results folder
$Zip      = "C:\Fuzion\f3a-validation.zip"       # NEW results package (step 7)
Set-Location $Repo
```

```powershell
Test-Path $Sdk; Test-Path $Work; Test-Path $Zip
```

All three must print `False`. If one prints `True`, choose another name for
it. Do not delete an existing folder to make room.

## 1. Update the Fuzion checkout

After the F3-A commits are merged into `main` (with your approval):

```powershell
git -C $Repo status --short
```

This must print nothing.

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
Test-Path "$Repo\sdk\patches\0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch"; Test-Path "$Repo\tools\baseline\f3_checks.py"
```

Both must print `True`.

## 2. Build the new Fuzion SDK

What changed under `sdk` and `engine` since `c341804`, the commit
`FuzionSDK-si-2b` was built from:

```powershell
git -C $Repo diff --stat c341804 HEAD -- sdk engine
```

This must list exactly four files:
`engine/fuzion_armory/hooks.py`, `engine/fuzion_armory/nodes/shader_info.py`,
`sdk/README.md` (documentation only; the builder does not read it) and
`sdk/patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch`.

Build and verify:

```powershell
py tools\sdk\make_fuzion_sdk.py --source $Original --dest $Sdk
```
```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

The second command must print `SDK copy intact: YES`.

```powershell
git -C $Sdk log --oneline -3
```

The newest commit installs the extension ("Install fuzion_armory
extension"); the one before it must be patch 0018 ("Let extensions add to a
material's signature (Fuzion F3)") and the one before that patch 0016 (C20).

```powershell
$Installed = "$Sdk\armory\blender\fuzion_armory\nodes\shader_info.py"
(Get-FileHash $Installed).Hash -eq (Get-FileHash "$Repo\engine\fuzion_armory\nodes\shader_info.py").Hash
```

This must print `True`. The suite checks the whole extension and the patch
list again (`sdk.fuzion_extension_current`,
`sdk.fuzion_built_from_these_patches`: "17 patches").

Check that the previous SDK is intact before the run reads it:

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify
```

It must print `SDK copy intact: YES`. If it does not, stop and send me the
output.

## 3. Python packages and Goo source

Unchanged from gate 2b:

```powershell
py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)"
```
```powershell
git -C $GooSrc log -1 --format="%H %cd"
```

The second command should print `745be868b640f48373f3c165b5ed3761bdf7fc57`.

## 4. What is new in this run

Twelve export-only F3 phases (no Krom run, no Goo render):

| Phase | Criterion | What it does |
|---|---|---|
| `f3_cache` | A1, A2, A6, A7 | Cache steps on the light-group scene: `fresh`, `again_cached`, `shift_cached` (a light gains a name that sorts first, moving 18 materials' bits), `shift_cleared`, `unshift_cached`, `reshift_cached`, Clean. A6's sub-run adds two more no-edit cached exports, `again_cached_2` and `again_cached_3` (F3A-10) |
| `f3_control` | A3 | This SDK with both hooks unregistered before the first export: the defect must reappear |
| `f3_changes_json`, `f3_changes_binary` | A4 | `again_cached` and 17 change cases, each compared with a fresh export, in both scene-data formats |
| `f3_live` | A5 | Live-patch emulation (`export_scene` called directly, flags not forced) |
| `f3_batch_fresh` | A10a | B-1: two materials, same layout, different groups, Batch Materials on |
| `f3_batch_cached` | A10b | B-2: cached Batch Materials |
| `f3_batch_control` | A10b-ctl | Key on, pre-batch recheck off: the defect must reappear |
| `f3_batch_clean` | A10c | Clean after the B-2 stale state on `FuzionSDK-si-2b`; the same steps on this SDK |
| `f3_nested` | A8, C27 record | A Goo-free material with 72 nested and 12 repeated node groups; C27's Goo-free record on all three SDKs |
| `f3_perf_groups`, `f3_perf_goofree` | A15 | Export and hook times, 5 runs each |

Every phase also runs on `FuzionSDK-si-2b`, which reproduces the defects.
In Goo, Goo's own Shader Info nodes and named light groups are used.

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

## 6. Read the results

Step 6 only reads; it writes nothing.

Find the results folder. There must be exactly one `goo-*` folder in
`$Work`:

```powershell
$Results = $null
$Found = @(Get-ChildItem -LiteralPath $Work -Directory -Filter "goo-*")
if ($Found.Count -ne 1) {
    throw "Expected exactly one goo-* results folder in $Work, found $($Found.Count): $($Found.Name -join ', ')"
}
$Results = $Found[0].FullName
"Results folder: $Results"
```

It prints one folder. If it stops with "Expected exactly one", send me the
message; do not choose a folder yourself.

```powershell
Get-Content -LiteralPath (Join-Path $Results "RESULTS.md") -TotalCount 12
```
```powershell
Select-String -LiteralPath (Join-Path $Results "RESULTS.md") -Pattern '\| FAIL \|', '\| SKIP \|'
```

- **"Failures on the Fuzion SDK"**: see acceptance item 1 and F3A-10. The
  header names `FuzionSDK-f3a` and ends with
  `cmft OpenCL off (--cmft-opencl-off, D21 option a)`.
- The one documented skip (`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`)
  is as before.

**The structured checks.** This block reads `results.json` (its `cases`
list). It checks the run's header against step 0, and lists every FAIL.
Then it checks each required group of checks: the group must be present,
have exactly the expected number of checks, and every check in it must
have the required status. Where the number is not fixed by the test
design, the group needs at least one check. A group that is missing, or
has the wrong number of checks, is reported as a problem. It is never
counted as passed because no failure was found. The A4 step names must
also match one to one between the groups. It does not compare the total
number of F3 checks with the Linux runs' 476. It prints that total for
information and checks that `RESULTS.md` has one row for each F3 check:

```powershell
& {
    $ErrorActionPreference = 'Stop'
    if (-not $Results) { throw 'Run the first block of step 6 first: $Results is not set.' }
    $R = Get-Content -LiteralPath (Join-Path $Results 'results.json') -Raw | ConvertFrom-Json
    $Cases = @($R.cases)
    $Problems = [System.Collections.Generic.List[string]]::new()
    $Review = [System.Collections.Generic.List[string]]::new()
    $Leaf = { param($p) [IO.Path]::GetFileName(([string]$p).TrimEnd('\', '/')) }

    # The run: SDKs, Goo, D21, totals
    $c = $R.counts
    "Totals: $($c.pass) passed, $($c.fail) failed, $($c.skip) skipped, $($c.xfail) expected stock failures, $($c.info) informational"
    if ($null -eq $R.fuzion_failures -or $R.fuzion_failures -ne 0) { $Problems.Add("Failures on the Fuzion SDK: $($R.fuzion_failures) (must be 0)") }
    if ($null -eq $R.stock_failures -or $R.stock_failures -ne 0) { $Problems.Add("Unexpected stock failures: $($R.stock_failures) (must be 0)") }
    foreach ($pair in @(@('Fuzion SDK', $R.fuzion_sdk, $Sdk), @('previous SDK', $R.previous_fuzion_sdk, $Previous))) {
        $what, $inRun, $inStep0 = $pair
        if (-not $inRun -or -not $inStep0 -or (& $Leaf $inRun) -ne (& $Leaf $inStep0)) {
            $Problems.Add("results.json names the $what '$(& $Leaf $inRun)', step 0 names '$(& $Leaf $inStep0)'")
        }
    }
    if ($R.blender.goo -ne $true) { $Problems.Add('results.json does not record a Goo Engine run (blender.goo is not true)') }
    if ($R.cmft_opencl_off -ne $true) { $Problems.Add('results.json does not record --cmft-opencl-off (D21)') }
    if ($Cases.Count -eq 0) { $Problems.Add('results.json has no cases') }

    # Every FAIL, every duplicate id, every unknown status
    $Seen = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    foreach ($x in $Cases) {
        if ($x.status -ceq 'fail') { $Problems.Add("FAIL: $($x.id)") }
        if ('pass', 'fail', 'skip', 'info', 'xfail' -cnotcontains $x.status) { $Problems.Add("Unknown status '$($x.status)': $($x.id)") }
        if (-not $Seen.Add([string]$x.id)) { $Problems.Add("Duplicate check id: $($x.id)") }
    }

    # Required groups: name, pattern, expected count (0 = at least one), allowed statuses
    $Groups = @(
        @('F3 sub-runs, this SDK',              '^f3\.fuzion\.[^.]+\.subruns$',            12, 'pass'),
        @('F3 sub-runs, previous SDK',          '^f3\.previous\.[^.]+\.subruns$',          12, 'pass'),
        @('F3 sub-run, stock (f3_nested)',      '^f3\.stock\.f3_nested\.subruns$',          1, 'pass'),
        @('Patch 0018 hooks, this SDK',         '^f3\.fuzion\.[^.]+\.hooks$',              10, 'pass'),
        @('A1 reproduction, previous SDK',      '^f3\.a1\.previous\.shift_cached_stale$',   1, 'pass'),
        @('A3 reproduction, hooks off',         '^f3\.a3\.shift_cached_stale$',             1, 'pass'),
        @('A10a sharing, previous SDK',         '^f3\.a10a\.previous_sharing$',             1, 'pass'),
        @('A10b reproduction, previous SDK',    '^f3\.a10b\.previous\.shift_cached_stale$', 1, 'pass'),
        @('A10b-ctl reproduction',              '^f3\.a10b_ctl\.shift_cached_stale$',       1, 'pass'),
        @('A10c reproduction, previous SDK',    '^f3\.a10c\.previous\.shift_cached_stale$', 1, 'pass'))
    foreach ($a in 'a2', 'a7', 'a8', 'a10a', 'a10b', 'a10b_ctl', 'a10c', 'a11b', 'oracle') {
        $Groups += , @("F3 $a checks", "^f3\.$a\.", 0, 'pass,info')
    }
    $Groups += , @('A5 live-patch, retained cache',     '^f3\.a5\.[^.]+\.retained_cache$', 3, 'pass')
    $Groups += , @('A15 timing records',                '^f3\.a15\.',                      3, 'info')
    foreach ($fmt in 'json', 'binary') {
        $Groups += , @("A4 $fmt steps",                 "^f3\.a4\.$fmt\.steps$",           1, 'pass')
        $Groups += , @("A4 $fmt correct",               "^f3\.a4\.$fmt\.[^.]+\.correct$", 19, 'pass')
        foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file') {
            $Groups += , @("A4 $fmt $k",                "^f3\.a4\.$fmt\.[^.]+\.$k$",      18, 'pass')
        }
        foreach ($k in 'raw_byte_identity', 'c27_recognised') {
            $Groups += , @("A4 $fmt $k",                "^f3\.a4\.$fmt\.[^.]+\.$k$",      18, 'info')
        }
    }
    $Groups += , @('A6 steps',                          '^f3\.a6\.steps$',                 1, 'pass')
    $Groups += , @('A6 comparison',                     '^f3\.a6\.[^.]+\.comparison$',     7, 'pass')
    $Groups += , @('A6 no_shader_rewrite',              '^f3\.a6\.[^.]+\.no_shader_rewrite$', 6, 'pass')
    $Groups += , @('A6 c27_stability',                  '^f3\.a6\.c27_stability$',         1, 'pass')
    $Groups += , @('C27 negative controls, per step',   '^f3\.c27\.controls\.(fuzion|previous|stock)\.', 0, 'pass')
    $Groups += , @('C27 controls coverage',             '^f3\.c27\.controls\.coverage$',   1, 'pass')
    $Groups += , @('C27 previous_stale_detected',       '^f3\.c27\.previous_stale_detected$', 1, 'pass')
    $Groups += , @('A9 previous-SDK identity',          '^regression\.previous_fuzion_identical\.', 0, 'pass')
    foreach ($k in 'original_unchanged', 'fuzion_copy_intact_after_run', 'previous_fuzion_intact_before_run',
                   'previous_fuzion_unchanged', 'cmft_mode', 'fuzion_extension_current', 'fuzion_built_from_these_patches') {
        $Groups += , @("sdk.$k",                        "^sdk\.$k$",                       1, 'pass')
    }

    $Ids = @{}
    ''
    '{0,-40} {1,5}  {2,-11} {3,-10} {4}' -f 'Required group', 'found', 'expected', 'status', 'result'
    foreach ($g in $Groups) {
        $name, $rx, $want, $allowed = $g
        $ok = $allowed -split ','
        $m = @($Cases.Where({ ([string]$_.id) -cmatch $rx }))
        $wrong = @($m.Where({ $ok -cnotcontains $_.status }))
        $countOk = if ($want -gt 0) { $m.Count -eq $want } else { $m.Count -ge 1 }
        $expect = if ($want -gt 0) { "$want" } else { 'at least 1' }
        if ($m.Count -eq 0) { $Problems.Add("MISSING: $name - no check matches $rx") }
        elseif (-not $countOk) { $Problems.Add("COUNT: $name - $($m.Count) checks, expected $expect") }
        foreach ($x in $wrong) { $Problems.Add("STATUS: $name - $($x.id) is $($x.status), expected $allowed") }
        $res = if ($m.Count -gt 0 -and $countOk -and $wrong.Count -eq 0) { 'OK' } else { 'NOT OK' }
        '{0,-40} {1,5}  {2,-11} {3,-10} {4}' -f $name, $m.Count, $expect, $allowed, $res
        $Ids[$name] = @($m.ForEach({ [string]$_.id }))
    }
    $p = @($Cases.Where({ $_.id -ceq 'sdk.fuzion_built_from_these_patches' }))
    if ($p.Count -eq 1 -and -not ([string]$p[0].detail).Contains('17 patches')) {
        $Problems.Add("sdk.fuzion_built_from_these_patches does not say '17 patches': $($p[0].detail)")
    }

    # The A4 and A6 step names, one to one
    $StepsOf = { param($ids, $at) @($ids | ForEach-Object { ($_ -split '\.')[$at] }) }
    foreach ($fmt in 'json', 'binary') {
        $all = & $StepsOf $Ids["A4 $fmt correct"] 3
        if ($all -cnotcontains 'fresh') { $Problems.Add("A4 ${fmt}: no fresh step among the correct checks") }
        $cached = @($all | Where-Object { $_ -cne 'fresh' })
        foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file',
                       'raw_byte_identity', 'c27_recognised') {
            $have = & $StepsOf $Ids["A4 $fmt $k"] 3
            $miss = @($cached | Where-Object { $have -cnotcontains $_ })
            $extra = @($have | Where-Object { $cached -cnotcontains $_ })
            if ($miss.Count -or $extra.Count) {
                $Problems.Add("A4 $fmt ${k}: steps differ from the cached steps (missing: $($miss -join ', '); extra: $($extra -join ', '))")
            }
        }
    }
    $cmp = & $StepsOf $Ids['A6 comparison'] 2
    $nsr = & $StepsOf $Ids['A6 no_shader_rewrite'] 2
    $extra = @($nsr | Where-Object { $cmp -cnotcontains $_ })
    if ($extra.Count) { $Problems.Add("A6 no_shader_rewrite steps without a comparison: $($extra -join ', ')") }
    if ($cmp -ccontains 'fresh') { $Problems.Add('A6 comparison includes the fresh step') }

    # Review markers, skips, totals (for information)
    foreach ($x in $Cases) {
        foreach ($k in 'STOP FOR REVIEW', 'not exercised', 'TARGET MISSED', 'ABOVE 1.10') {
            if (([string]$x.detail).Contains($k)) { $Review.Add("$k - $($x.id) ($($x.status))") }
        }
    }
    foreach ($x in $Cases.Where({ $_.status -ceq 'skip' })) {
        if ($x.id -cne 'parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic') {
            $d = [string]$x.detail
            $Review.Add("SKIP - $($x.id): $($d.Substring(0, [Math]::Min(120, $d.Length)))")
        }
    }
    $F3 = @($Cases.Where({ ([string]$_.id).StartsWith('f3.') }))
    $Rows = @(Select-String -LiteralPath (Join-Path $Results 'RESULTS.md') -Pattern '^\| `f3\.' -CaseSensitive).Count
    ''
    "F3 checks: $($F3.Count) in results.json, $Rows rows in RESULTS.md (for information; the Linux runs had 476)"
    if ($F3.Count -ne $Rows) { $Problems.Add("RESULTS.md has $Rows F3 rows, results.json has $($F3.Count) F3 checks") }
    "A9 previous-SDK identity checks: $($Ids['A9 previous-SDK identity'].Count) (the Linux runs had 147)"
    "C27 negative-control checks, per step: $($Ids['C27 negative controls, per step'].Count) (the Linux runs had 11)"
    ''
    if ($Problems.Count -eq 0) { 'REQUIRED CHECKS: ALL PRESENT, COMPLETE AND PASSED' }
    else { "REQUIRED CHECKS: NOT PASSED - $($Problems.Count) problem(s):"; $Problems | ForEach-Object { "  $_" } }
    if ($Review.Count -eq 0) { 'REVIEW ITEMS: none' }
    else {
        "REVIEW ITEMS: $($Review.Count) (for your report):"
        $Review | Select-Object -First 60 | ForEach-Object { "  $_" }
        if ($Review.Count -gt 60) { "  ... and $($Review.Count - 60) more" }
    }
}
```

What to expect:

- The group table shows `OK` on every line, and the block ends with
  `REQUIRED CHECKS: ALL PRESENT, COMPLETE AND PASSED`.
- The A4 groups: each format has 19 steps, `fresh` and 18 cached steps
  (38 A4 steps in all). `correct` covers all 19 steps of each format. The
  comparison and its records cover the 18 cached steps of each format,
  so both formats together have 36 `comparison`, 36 `fixture`, 36
  `raw_byte_identity` and 36 `c27_recognised` records. A6 has 7 cached
  `comparison` records and 6 `no_shader_rewrite` records.
- `raw_byte_identity` and `c27_recognised` are INFO records. They keep
  the strict byte-for-byte result visible; they are not failures. A cached
  step with C27 says `NOT byte-identical`, and that is expected.
- `REVIEW ITEMS` lists every check whose text contains "STOP FOR REVIEW",
  "not exercised", "TARGET MISSED" or "ABOVE 1.10" (A15's flag reads
  `ABOVE 1.10 TIMES: flagged for review`), and every skip other than the
  documented one. A review item is not a failure, but every one goes into
  your report: the run is reviewed before anything else is decided.
- If the block stops with an error (for example `results.json` is missing
  or cannot be read), send me the message.

No script exception may remain:

```powershell
Get-ChildItem -LiteralPath (Join-Path $Results "fuzion") -Recurse -File -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If something failed, keep everything; do not
rerun into the same folder.

## 7. Package the results

This block copies the results I need into a **new** staging folder and
zips it. It does not change `$Work`, and it deletes and overwrites
nothing:

- It stops before writing anything if `$Zip` already exists.
- The staging folder gets a new, unique name next to `$Zip`, for example
  `C:\Fuzion\f3a-validation-staging-20261220T101500Z-1a2b3c4d`. It is kept
  afterwards, and it is not under your user profile, so the name of your
  Windows account does not appear in the output.
- No file is ever copied over another. Every copy refuses an existing
  destination, and any error stops the block.
- It checks the **53 required files** by path: `RESULTS.md`,
  `results.json` and `junit.xml`; for each of the 12 F3 phases, the
  phase's log and its `report.json` in `fuzion` and in `previous` (24 and
  24); and `stock\f3_nested.log` with `stock\f3_nested\report.json`.
  Each file keeps its path relative to the results folder.
- It adds, under their own relative paths so that no two names can
  collide: every `stderr.txt` in the results folder, any other F3 phase
  log or report it finds, and the `fuzion` and `previous` export logs of
  every scene whose `regression.previous_fuzion_identical` check did not
  pass.
- A file that is missing is listed by path in `PACKAGE-STATUS.txt`, and
  the package is marked `INCOMPLETE`. Everything that exists is still
  packaged.
- It writes `SHA256SUMS` for every file. The zip is first written under a
  temporary name. It is then reopened and compared with the staging
  folder and with `SHA256SUMS`, entry by entry and hash by hash, and only
  then renamed to `$Zip`. If the comparison fails, the block stops and
  `$Zip` is not created.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    if (-not $Results -or -not (Test-Path -LiteralPath $Results -PathType Container)) {
        throw 'Run the first block of step 6 first: $Results does not name a results folder.'
    }
    $ZipFull = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Zip)
    if (Test-Path -LiteralPath $ZipFull) { throw "$ZipFull already exists. Choose a new name for `$Zip; do not overwrite or delete the existing file." }
    $Sep = [IO.Path]::DirectorySeparatorChar
    $Utf8 = [Text.UTF8Encoding]::new($false)

    # The 53 required files, by path relative to the results folder
    $Phases = 'f3_batch_cached', 'f3_batch_clean', 'f3_batch_control', 'f3_batch_fresh', 'f3_cache', 'f3_changes_binary',
              'f3_changes_json', 'f3_control', 'f3_live', 'f3_nested', 'f3_perf_goofree', 'f3_perf_groups'
    $Required = [System.Collections.Generic.List[string]]::new()
    foreach ($f in 'RESULTS.md', 'results.json', 'junit.xml') { $Required.Add($f) }
    foreach ($side in 'fuzion', 'previous') {
        foreach ($p in $Phases) { $Required.Add("$side/$p.log"); $Required.Add("$side/$p/report.json") }
    }
    $Required.Add('stock/f3_nested.log'); $Required.Add('stock/f3_nested/report.json')
    if ($Required.Count -ne 53) { throw "internal error: $($Required.Count) required paths, not 53" }

    # A new staging folder with a unique name; New-Item refuses an existing one
    $Stamp = [DateTime]::UtcNow.ToString('yyyyMMddTHHmmssZ')
    $Pack = Join-Path (Split-Path -Parent $ZipFull) ("f3a-validation-staging-$Stamp-" + [guid]::NewGuid().ToString('N').Substring(0, 8))
    New-Item -ItemType Directory -Path $Pack | Out-Null

    $Added = [System.Collections.Generic.List[string]]::new()
    $Taken = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
    $AddFile = {
        param([string] $Rel, [string] $Why)
        if (-not $Taken.Add($Rel)) { return }
        $src = Join-Path $Results $Rel.Replace('/', $Sep)
        $dst = Join-Path $Pack $Rel.Replace('/', $Sep)
        $dir = Split-Path -Parent $dst
        if (-not (Test-Path -LiteralPath $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
        [IO.File]::Copy($src, $dst, $false)
        if ($Why) { $Added.Add("$Rel  ($Why)") }
    }

    # Required files
    $Missing = [System.Collections.Generic.List[string]]::new()
    foreach ($rel in $Required) {
        if (Test-Path -LiteralPath (Join-Path $Results $rel.Replace('/', $Sep)) -PathType Leaf) { & $AddFile $rel '' }
        else { $Missing.Add($rel) }
    }

    # Additional records: other F3 phase files, every stderr.txt, failed A9 scene logs
    $Notes = [System.Collections.Generic.List[string]]::new()
    foreach ($side in 'fuzion', 'previous', 'stock') {
        $dir = Join-Path $Results $side
        if (-not (Test-Path -LiteralPath $dir -PathType Container)) { $Notes.Add("no $side folder"); continue }
        foreach ($f in Get-ChildItem -LiteralPath $dir -File -Filter 'f3_*.log') { & $AddFile "$side/$($f.Name)" 'other F3 phase log' }
        foreach ($d in Get-ChildItem -LiteralPath $dir -Directory -Filter 'f3_*') {
            if (Test-Path -LiteralPath (Join-Path $d.FullName 'report.json') -PathType Leaf) { & $AddFile "$side/$($d.Name)/report.json" 'other F3 phase report' }
        }
    }
    foreach ($f in Get-ChildItem -LiteralPath $Results -Recurse -File -Filter 'stderr.txt') {
        & $AddFile ([IO.Path]::GetRelativePath($Results, $f.FullName).Replace('\', '/')) 'stderr'
    }
    $Json = Join-Path $Results 'results.json'
    if (Test-Path -LiteralPath $Json -PathType Leaf) {
        try { $Cases = @((Get-Content -LiteralPath $Json -Raw | ConvertFrom-Json).cases) }
        catch { $Cases = @(); $Notes.Add("results.json could not be read: $($_.Exception.Message)") }
        foreach ($x in $Cases) {
            if (([string]$x.id).StartsWith('regression.previous_fuzion_identical.') -and $x.status -cne 'pass') {
                $scene = ([string]$x.id).Substring('regression.previous_fuzion_identical.'.Length)
                foreach ($side in 'previous', 'fuzion') {
                    if (Test-Path -LiteralPath (Join-Path (Join-Path $Results $side) "$scene.log") -PathType Leaf) {
                        & $AddFile "$side/$scene.log" "export log, $($x.id) is $($x.status)"
                    }
                }
            }
        }
    }

    # PACKAGE-STATUS.txt and SHA256SUMS (new files only)
    $Status = if ($Missing.Count -eq 0) { 'COMPLETE' } else { 'INCOMPLETE' }
    $Lines = @(
        'F3-A Windows validation package', "Created (UTC): $Stamp", "Results folder: $(Split-Path -Leaf $Results)",
        "PowerShell: $($PSVersionTable.PSVersion)", "Status: $Status",
        "Required files: 53 expected, $(53 - $Missing.Count) present, $($Missing.Count) missing", '',
        'Missing required files:') + $(if ($Missing.Count) { $Missing | ForEach-Object { "  $_" } } else { '  none' }) + @(
        '', 'Additional files:') + $(if ($Added.Count) { $Added | ForEach-Object { "  $_" } } else { '  none' }) + @(
        '', 'Notes:') + $(if ($Notes.Count) { $Notes | ForEach-Object { "  $_" } } else { '  none' })
    $New = { param([string] $Path, [string] $Text)
        $fs = [IO.File]::Open($Path, [IO.FileMode]::CreateNew)
        try { $b = $Utf8.GetBytes($Text); $fs.Write($b, 0, $b.Length) } finally { $fs.Dispose() } }
    & $New (Join-Path $Pack 'PACKAGE-STATUS.txt') (($Lines -join "`n") + "`n")
    $Files = Get-ChildItem -LiteralPath $Pack -Recurse -File | ForEach-Object {
        [pscustomobject]@{ Rel = [IO.Path]::GetRelativePath($Pack, $_.FullName).Replace('\', '/')
                           Hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() } } |
        Sort-Object Rel -CaseSensitive
    & $New (Join-Path $Pack 'SHA256SUMS') ((($Files | ForEach-Object { "$($_.Hash)  $($_.Rel)" }) -join "`n") + "`n")

    # The zip: written under a temporary name, verified, then renamed to $Zip
    Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
    $Partial = "$ZipFull.partial-" + [guid]::NewGuid().ToString('N').Substring(0, 8)
    [IO.Compression.ZipFile]::CreateFromDirectory($Pack, $Partial, [IO.Compression.CompressionLevel]::Optimal, $false)
    $InZip = [System.Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
    $Sha = [Security.Cryptography.SHA256]::Create()
    $Archive = [IO.Compression.ZipFile]::OpenRead($Partial)
    try {
        foreach ($e in $Archive.Entries) {
            $name = $e.FullName.Replace('\', '/')
            if ($name.EndsWith('/')) { continue }
            if ($InZip.ContainsKey($name)) { throw "zip check failed: $name appears twice; $Partial is kept" }
            $s = $e.Open()
            try { $InZip[$name] = [BitConverter]::ToString($Sha.ComputeHash($s)).Replace('-', '').ToLowerInvariant() }
            finally { $s.Dispose() }
        }
    } finally { $Archive.Dispose(); $Sha.Dispose() }
    $OnDisk = [System.Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
    foreach ($f in Get-ChildItem -LiteralPath $Pack -Recurse -File) {
        $OnDisk[[IO.Path]::GetRelativePath($Pack, $f.FullName).Replace('\', '/')] = (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    if ($InZip.Count -ne $OnDisk.Count) { throw "zip check failed: $($InZip.Count) entries, $($OnDisk.Count) staged files; $Partial is kept" }
    foreach ($k in $OnDisk.Keys) {
        if (-not $InZip.ContainsKey($k) -or $InZip[$k] -ne $OnDisk[$k]) { throw "zip check failed at $k; $Partial is kept" }
    }
    $Sums = @(($Utf8.GetString([IO.File]::ReadAllBytes((Join-Path $Pack 'SHA256SUMS')))).TrimEnd("`n") -split "`n")
    if ($Sums.Count -ne $InZip.Count - 1) { throw "zip check failed: SHA256SUMS lists $($Sums.Count) files, the zip has $($InZip.Count - 1) others; $Partial is kept" }
    foreach ($line in $Sums) {
        $h, $n = $line -split '  ', 2
        if (-not $InZip.ContainsKey($n) -or $InZip[$n] -ne $h) { throw "zip check failed: SHA256SUMS line '$line'; $Partial is kept" }
    }
    [IO.File]::Move($Partial, $ZipFull)

    ''
    "Package status: $Status ($(53 - $Missing.Count) of 53 required files)"
    if ($Missing.Count) { 'Missing required files:'; $Missing | ForEach-Object { "  $_" } }
    "Additional files: $($Added.Count)"
    if ($Notes.Count) { 'Notes:'; $Notes | ForEach-Object { "  $_" } }
    "Staging folder (kept): $Pack"
    "Zip verified: $($InZip.Count) entries match the staging folder and SHA256SUMS"
    "Zip: $ZipFull ($((Get-Item -LiteralPath $ZipFull).Length) bytes)"
    "SHA-256: $((Get-FileHash -LiteralPath $ZipFull -Algorithm SHA256).Hash.ToLowerInvariant())"
}
```

What to expect:

- `Package status: COMPLETE (53 of 53 required files)`. If it says
  `INCOMPLETE`, the missing paths are printed and are listed in
  `PACKAGE-STATUS.txt` inside the zip; send the zip anyway.
- `Additional files` is 0 for a clean run.
- The last line is the zip's SHA-256. Send me `C:\Fuzion\f3a-validation.zip`
  and that line.
- If the block stops with an error, nothing is overwritten or deleted.
  `$Zip` exists only after its check passed. Send me the message; keep the
  staging folder and any `f3a-validation.zip.partial-*` file it names.

## 8. After the run

- **Keep every SDK folder.** `FuzionSDK-f3a` is the accepted SDK
  baseline since F3's closure (19 December 2026), and `FuzionSDK-si-2b`
  the previous accepted baseline. *(Updated 19 December 2026. This read:
  "`FuzionSDK-f3a` is the F3-A candidate; `FuzionSDK-si-2b` stays the
  accepted baseline until F3-A is accepted.")*
  Never run a delete command on `$Original`, `$Work` or an SDK folder.
  Keep the step 7 staging folder too until the run is reviewed.
- **The stable AV TEST setup stays on the original SDK** (requirement 12).
- **What changes for a project on this SDK** (only if it has grouped Shader
  Info nodes): such materials' signatures end with `|fzgroups:` and a
  SHA-256 of their nodes' light and shadow sets. A change that moves the
  canonical bits rewrites exactly those materials' shaders in the next
  incremental export, Batch Materials included. Materials without a grouped
  Shader Info node keep `FuzionSDK-si-2b`'s signature and shaders byte for
  byte. A Shader Info output linked to a node the Material Output does not
  reach still counts (F3A-9): its material may be rewritten with identical
  content.
- **F3 is closed** (19 December 2026): you accepted this run (F3A-7,
  decision D-F3W-1). Gate 2c is eligible for separate authorisation and
  not yet authorised (`F3_A_DESIGN.md` §15.7). *(Updated 19 December
  2026. This read: "**F3 stays open until you accept this run** (F3A-7).
  Gate 2c stays blocked until then.")*
- **Licensing.** Patch 0018 modifies the GPL-2.0 exporter; the engine
  changes are exporter code and do not ship in games (`docs/PROVENANCE.md`).
  The GPL provenance review stays open as a release blocker.

Provenance: original Fuzion documentation; see docs/PROVENANCE.md.
