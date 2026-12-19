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

*Corrected 19 December 2026 (P4, decision D-F3W-3).* This section first
gave four separate commands: `git -C $Repo status --short`,
`git -C $Repo fetch origin`, `git -C $Repo checkout main` and
`git -C $Repo pull --ff-only origin main`. They assume that
`git fetch origin` updates `origin/main` and that a local `main` can be
checked out and pulled. On the Windows checkout used on 19 December 2026
none of that held: the fetch setting named one other branch, HEAD was
detached and there was no local `main`. So the run used an adapted script
instead (`docs/phase3/test-results/goo-4.4.3-windows-f3a/procedure-scripts/step2.ps1`).
The block below replaces the four commands. It was tested offline only
(`F3_A_DESIGN.md` §15.5); it has not yet run on Windows.

The block is one piece, because each command depends on the one before.
It checks the exit code of every Git command and stops at the first
unexpected one. In order, it:

1. Stops unless the index and working tree are clean, with no untracked
   file and no merge, rebase, cherry-pick, revert or bisect in progress.
   It also stops if any ref differs from `refs/heads/main` or
   `refs/remotes/origin/main` only in letter case, for example
   `refs/heads/Main`. On Windows two such refs can be one file, so it
   would not be certain which commit `main` names.
2. Fetches `main` by name into `origin/main`. `--refmap=` stops the
   configured fetch mappings from updating any other ref in the same
   fetch. The configured fetch setting is neither used nor changed.
3. Stops unless `origin/main` is exactly the approved commit, `b7584c2…`.
   Until then nothing in the checkout has changed.
4. Finds out whether a local `main` exists. An absent `main` (exit 1) is
   told apart from a Git failure (any other code). If `main` exists, the
   block works out whether it is equal to, behind, ahead of or diverged
   from the approved commit. It stops on ahead or diverged, before
   switching or merging.
5. Stops if an ignored file is in the way of a tree the checkout passes
   through: the approved commit's tree, and also local `main`'s tree when
   the block switches to an existing `main` that is behind. An ignored
   file is in the way when a tracked file has its path, when the tree has
   a folder at its path, or when it lies inside a folder whose path is a
   tracked file in the tree. Paths are compared without regard to letter
   case, as on Windows. Git overwrites or removes such files without
   asking.
6. Switches to `main`. If `main` is absent, the block creates it at the
   approved commit with no upstream. Immediately afterwards it checks that
   HEAD is really on `main`, at the expected commit, before any merge.
7. Fast-forwards `main` to the approved commit, and only if it was behind.
8. Checks the final state: the branch is `main`, and HEAD, `main` and
   `origin/main` are all the approved commit. The tree must still be
   clean. All other refs, the stash list, the repository's configuration
   and the ignored files (by path, size and modification time) must be
   unchanged. A symbolic ref such as `origin/HEAD` is compared by the ref
   it names, so `origin/main` moving does not count as a change to it.

Ref names, branch names and commit hashes are compared case-sensitively
throughout.

What it may change: `refs/remotes/origin/main`, `refs/heads/main` (only
created at, or fast-forwarded to, the approved commit), which branch is
checked out, and the files of the checkout. It never resets, forces,
cleans, deletes or rewrites history, and it changes no configuration.
Git's automatic maintenance is turned off for its commands, on the
command line only.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $PSNativeCommandUseErrorActionPreference = $false   # every exit code is checked below
    $Target = 'b7584c2414b560efc45088c633f510880ce19a0f'  # the approved main commit for this run
    if (-not $Repo) { throw 'Run step 0 first: $Repo is not set.' }
    $MainRef = 'refs/heads/main'; $OriginRef = 'refs/remotes/origin/main'   # compared case-sensitively throughout
    # Hides the profile path and account name in messages; the repository owner's name is kept.
    $Hide = {
        param([string] $s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '%USERPROFILE%') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        $s.Replace([string][char]1, 'ovrtek')
    }
    # Runs one Git command in $Repo and stops unless its exit code is one of $Ok.
    # Returns the exit code and the standard output lines.
    function Invoke-Git([int[]] $Ok, [string[]] $GitArgs) {
        $all = @(& git -C $Repo --no-optional-locks -c gc.auto=0 -c maintenance.auto=false -c core.quotePath=false @GitArgs 2>&1)
        $code = $LASTEXITCODE
        $out = @($all | Where-Object { $_ -isnot [System.Management.Automation.ErrorRecord] } | ForEach-Object { [string]$_ })
        if ($Ok -notcontains $code) {
            $msg = @($all | ForEach-Object { [string]$_ }) -join ' | '
            throw "git $($GitArgs -join ' ') stopped with exit code ${code}: $msg"
        }
        [pscustomobject]@{ Code = $code; Out = $out }
    }
    function Get-Ref([string] $Ref) {   # a ref's commit, or $null if the ref is absent (exit 1); other codes stop
        $r = Invoke-Git @(0, 1) @('rev-parse', '--verify', '--quiet', "$Ref^{commit}")
        if ($r.Code -eq 1) { $null } else { $r.Out -join '' }
    }
    function Get-Paths([string[]] $GitArgs) {   # the paths a Git command lists with -z (NUL-separated, never quoted)
        @(((Invoke-Git @(0) $GitArgs).Out -join "`n") -split "`0" | Where-Object { $_ })
    }
    function Get-Ignored {   # every ignored file, by path from the top of the work tree
        Get-Paths @('ls-files', '-z', '--others', '--ignored', '--exclude-standard', '--full-name', '--', ':/')
    }
    function Get-State {   # what must not change: other refs, stashes, configuration, ignored files (path, size, time)
        [ordered]@{
            Refs    = (@((Invoke-Git @(0) @('for-each-ref', '--format=%(if)%(symref)%(then)-> %(symref)%(else)%(objectname)%(end) %(refname)')).Out |
                         Where-Object { $_ -cnotmatch ' refs/(heads/main|remotes/origin/main)$' }) -join "`n")
            Stash   = ((Invoke-Git @(0) @('stash', 'list', '--format=%H %gd')).Out -join "`n")
            Config  = ((Invoke-Git @(0) @('config', '--local', '--list')).Out -join "`n")
            Ignored = (@(Get-Ignored | Sort-Object -CaseSensitive | ForEach-Object {
                           $i = Get-Item -LiteralPath (Join-Path $Repo $_) -Force
                           '{0} {1} {2}' -f $_, $i.Length, $i.LastWriteTimeUtc.Ticks }) -join "`n")
        }
    }
    function Get-Branch {   # the checked-out branch's ref, or '(detached)'
        $r = Invoke-Git @(0, 1) @('symbolic-ref', '--quiet', 'HEAD')
        if ($r.Code -eq 1) { '(detached)' } else { $r.Out -join '' }
    }
    # The tracked paths of a commit, and every folder above them. Letter case is ignored, as on Windows.
    function Get-Tree([string] $Commit) {
        $files = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
        $dirs = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
        foreach ($f in (Get-Paths @('ls-tree', '-r', '-z', '--full-tree', '--name-only', $Commit))) {
            $null = $files.Add($f)
            for ($i = $f.LastIndexOf('/'); $i -gt 0; $i = $f.LastIndexOf('/', $i - 1)) { $null = $dirs.Add($f.Substring(0, $i)) }
        }
        [pscustomobject]@{ Files = $files; Dirs = $dirs }
    }
    # Ignored files in the way of a tree: the same path as a tracked file, a path where the tree has a folder,
    # or a path inside a folder that is a tracked file in the tree. Git would overwrite or remove such a file.
    function Find-Clash($Tree, [string] $Label, [string[]] $Ignored) {
        foreach ($p in $Ignored) {
            $q = $p.TrimEnd('/')
            if ($Tree.Files.Contains($q)) { "'$p' is a tracked file in $Label"; continue }
            if ($Tree.Dirs.Contains($q)) { "'$p' is where $Label has a folder of tracked files"; continue }
            for ($i = $q.LastIndexOf('/'); $i -gt 0; $i = $q.LastIndexOf('/', $i - 1)) {
                if ($Tree.Files.Contains($q.Substring(0, $i))) { "'$p' is inside '$($q.Substring(0, $i))', a tracked file in $Label"; break }
            }
        }
    }

    $Phase = 'checks before any change (nothing has been changed)'
    try {
        # 1. A Git work tree; index and working tree clean; no operation in progress; no ref that differs
        #    from main or origin/main only in letter case
        if (((Invoke-Git @(0) @('rev-parse', '--is-inside-work-tree')).Out -join '') -cne 'true') { throw "$Repo is not a Git work tree." }
        $st = Invoke-Git @(0) @('status', '--porcelain=v1', '--untracked-files=all')
        if ($st.Out.Count -ne 0) { throw "The checkout has $($st.Out.Count) changed, staged or untracked paths. Nothing was changed." }
        if ((Invoke-Git @(0, 1) @('diff', '--quiet')).Code -ne 0) { throw 'The working tree differs from the index. Nothing was changed.' }
        if ((Invoke-Git @(0, 1) @('diff', '--cached', '--quiet')).Code -ne 0) { throw 'The index differs from HEAD. Nothing was changed.' }
        foreach ($p in 'MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'BISECT_LOG', 'rebase-merge', 'rebase-apply') {
            $gp = (Invoke-Git @(0) @('rev-parse', '--git-path', $p)).Out -join ''
            if (-not [IO.Path]::IsPathRooted($gp)) { $gp = Join-Path $Repo $gp }
            if (Test-Path -LiteralPath $gp) { throw "A Git operation is in progress ($p). Nothing was changed." }
        }
        $Variant = @((Invoke-Git @(0) @('for-each-ref', '--format=%(refname)')).Out |
                     Where-Object { ($_ -ieq $MainRef -or $_ -ieq $OriginRef) -and $_ -cne $MainRef -and $_ -cne $OriginRef })
        if ($Variant.Count -ne 0) { throw "These refs differ from main or origin/main only in letter case: $($Variant -join ', '). Nothing was changed." }
        $Before = Get-State
        $HeadBefore = Get-Ref 'HEAD'
        $BranchBefore = Get-Branch

        # 2. Fetch main by name. --refmap= keeps the configured fetch mappings from updating any other ref;
        #    the configured fetch setting is neither used nor changed.
        $Phase = 'fetch (at most origin/main has changed; the checkout has not)'
        $null = Invoke-Git @(0) @('fetch', '--no-tags', '--no-prune', '--no-recurse-submodules', '--no-write-fetch-head', '--refmap=',
                                  'origin', "refs/heads/main:$OriginRef")

        # 3. origin/main must be the approved commit before the checkout changes
        $Phase = 'checks after the fetch (at most origin/main has changed; the checkout has not)'
        $OriginMain = Get-Ref $OriginRef
        "origin/main:   $OriginMain"
        if ($OriginMain -cne $Target) { throw "origin/main is '$OriginMain', not the approved $Target. The checkout was not changed." }

        # 4. Local main: absent, equal, behind, ahead or diverged
        $Main = Get-Ref $MainRef
        if ($null -eq $Main) { $Relation = 'absent' }
        elseif ($Main -ceq $Target) { $Relation = 'equal' }
        else {
            $Behind = (Invoke-Git @(0, 1) @('merge-base', '--is-ancestor', $Main, $Target)).Code -eq 0
            $Ahead  = (Invoke-Git @(0, 1) @('merge-base', '--is-ancestor', $Target, $Main)).Code -eq 0
            $Relation = if ($Behind) { 'behind' } elseif ($Ahead) { 'ahead' } else { 'diverged' }
        }
        "local main:    $(if ($Main) { $Main } else { '(absent)' }) ($Relation)"
        "checked out:   $BranchBefore at $HeadBefore"
        if ($Relation -ceq 'ahead' -or $Relation -ceq 'diverged') {
            throw "Local main is $(if ($Relation -ceq 'ahead') { 'ahead of' } else { 'diverged from' }) the approved commit. It was not switched to, merged, reset or replaced."
        }

        # 5. No ignored file may be in the way of the trees the checkout passes through: local main's
        #    (when the block switches to an existing main) and the approved commit's
        $Ignored = @(Get-Ignored)
        $Clash = @(if ($null -ne $Main -and $Main -cne $Target) { Find-Clash (Get-Tree $Main) 'local main' $Ignored }
                   Find-Clash (Get-Tree $Target) 'the approved commit' $Ignored)
        if ($Clash.Count -ne 0) {
            throw ("Ignored files are in the way; Git would overwrite or remove them: " + (($Clash | Select-Object -First 10) -join '; ') +
                   $(if ($Clash.Count -gt 10) { "; and $($Clash.Count - 10) more" }) + '. The checkout was not changed.')
        }

        # 6. Switch to main (created at the approved commit with no upstream if absent), then confirm it
        $Phase = "switch (origin/main is the approved commit; local main was $Relation)"
        if ($Relation -ceq 'absent') { $null = Invoke-Git @(0) @('switch', '--no-track', '-c', 'main', $Target) }
        elseif ($BranchBefore -cne $MainRef) { $null = Invoke-Git @(0) @('switch', '--no-guess', 'main') }
        $Expected = if ($Relation -ceq 'absent') { $Target } else { $Main }
        if ((Get-Branch) -cne $MainRef) { throw "After the switch HEAD is on '$(Get-Branch)', not main. No merge was made." }
        if ((Get-Ref 'HEAD') -cne $Expected) { throw "After the switch HEAD is $(Get-Ref 'HEAD'), not $Expected. No merge was made." }

        # 7. Fast-forward only, and only if main was behind
        if ($Relation -ceq 'behind') {
            $Phase = 'fast-forward (HEAD is on main)'
            $null = Invoke-Git @(0) @('merge', '--ff-only', '--no-stat', $Target)
        }
        $Phase = 'final checks'
    } catch {
        ''
        "Update the Fuzion checkout: STOP during $Phase"
        ' - ' + (& $Hide $_.Exception.Message)
        foreach ($q in @(@('branch now', { Get-Branch }), @('HEAD now', { Get-Ref 'HEAD' }), @('main now', { Get-Ref $MainRef }),
                         @('origin/main now', { Get-Ref $OriginRef }))) {
            $v = try { & $q[1] } catch { '(could not be read)' }
            '{0,-16} {1}' -f ($q[0] + ':'), $(if ($v) { $v } else { '(absent)' })
        }
        'Nothing was reset, forced, cleaned or deleted. Do not repair anything; send me this output.'
        return
    }

    # 8. Final state
    $Problems = [System.Collections.Generic.List[string]]::new()
    $After = Get-State
    $Final = [ordered]@{
        'branch is main'                     = ((Get-Branch) -ceq $MainRef)
        'HEAD is the approved commit'        = ((Get-Ref 'HEAD') -ceq $Target)
        'main is the approved commit'        = ((Get-Ref $MainRef) -ceq $Target)
        'origin/main is the approved commit' = ((Get-Ref $OriginRef) -ceq $Target)
        'working tree and index clean'       = ((Invoke-Git @(0) @('status', '--porcelain=v1', '--untracked-files=all')).Out.Count -eq 0)
        'other refs unchanged'               = ($After.Refs -ceq $Before.Refs)
        'stash list unchanged'               = ($After.Stash -ceq $Before.Stash)
        'configuration unchanged'            = ($After.Config -ceq $Before.Config)
        'ignored files unchanged'            = ($After.Ignored -ceq $Before.Ignored)
    }
    foreach ($k in $Final.Keys) { '{0,-36} {1}' -f ($k + ':'), $Final[$k]; if (-not $Final[$k]) { $Problems.Add($k) } }
    ''
    if ($Problems.Count -eq 0) { "Update the Fuzion checkout: PASS (main at $Target; local main was $Relation)" }
    else { "Update the Fuzion checkout: STOP ($($Problems.Count) final check(s) failed: $($Problems -join '; '))"; 'Do not repair anything; send me this output.' }
}
```

It must end with `Update the Fuzion checkout: PASS`. On `STOP`, it names
the phase and the reason, and prints where the branch, HEAD, `main` and
`origin/main` are; send me that output and change nothing.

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

*Corrected 19 December 2026 (P1, decision D-F3W-3):* `results.json`
from a Goo Engine run contains empty-string keys. Each comes from a GPU
engine with no type name, under `perf.*.gpu_per_adapter[].other_pct`;
the F3-A run's file has 78. PowerShell 7's `ConvertFrom-Json` reads such
a file only with `-AsHashtable`, so the block below now parses it that
way. That is its only change. Member access (`$R.cases`, `$x.id`) reads
hashtable keys in the same way, so no check, count or permitted status
changes. On 19 December 2026 the block as first written stopped at this
parse and checked nothing. A copy with this one change gave the accepted
result, as you reported from Windows. That copy is the block below,
verbatim: it is the supplied Step 6 script's fallback
(`docs/phase3/test-results/goo-4.4.3-windows-f3a/README.md`). The
executed bytes themselves were not returned.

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
    $R = Get-Content -LiteralPath (Join-Path $Results 'results.json') -Raw | ConvertFrom-Json -AsHashtable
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

It looks under `fuzion` only (acceptance item 1). The stock side writes
three `stderr.txt` files by design: the C10 reproductions in
`gameplay_forward`, `gameplay_deferred` and `npr_twirl`. Step 7 packages
and lists them (P3, 19 December 2026).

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
- `results.json` is parsed with `-AsHashtable` (P1). *Corrected 19
  December 2026 (P2, decision D-F3W-3):* the parse keeps the file's
  top-level JSON type (`-NoEnumerate`), so an array is not read as the
  object inside it. The package is also marked `INCOMPLETE` in these
  cases, each listed in `PACKAGE-STATUS.txt` and on the console:
  - `results.json` is unusable: missing, unreadable or empty, not a JSON
    object, or with a `cases` list that is missing, null, not a list or
    empty. The export logs of failed A9 checks then cannot be looked for,
    and the status says so.
  - A case is unusable: it is not a JSON object, its `id` is not a
    non-empty string, or its `status` is not one of `pass`, `fail`,
    `skip`, `info` and `xfail` (letter case included). The first 20 are
    listed, then a count. Such a case is skipped, and the status says
    that any export logs it would need could not be looked for. The other
    cases are still read, so the logs of valid failed A9 checks are still
    packaged.
  - Two cases have the same `id`.
  - A failed A9 check's scene name is not a simple file name. It must be
    1 to 100 ASCII letters, digits, `_` or `-`, must not start with `-`,
    and must not be a reserved Windows device name such as `CON`. That
    check's logs are not looked for.
  - A failed A9 check's export log is missing.

  Every file is copied from inside the results folder to inside the
  staging folder; a path that would lead outside either stops the block.
  The block as first written caught a parse error, recorded a note and
  carried on with no cases. That silently skipped the search for failed
  A9 checks' logs, and the package could still be `COMPLETE`.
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
    # Every copy is confined to the results folder (source) and the staging folder (destination)
    $ResultsRoot = [IO.Path]::GetFullPath($ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Results)).TrimEnd($Sep) + $Sep
    $PackRoot = [IO.Path]::GetFullPath($Pack).TrimEnd($Sep) + $Sep
    $AddFile = {
        param([string] $Rel, [string] $Why)
        $src = [IO.Path]::GetFullPath($ResultsRoot + $Rel.Replace('/', $Sep))
        $dst = [IO.Path]::GetFullPath($PackRoot + $Rel.Replace('/', $Sep))
        if (-not $src.StartsWith($ResultsRoot, [StringComparison]::OrdinalIgnoreCase) -or
            -not $dst.StartsWith($PackRoot, [StringComparison]::OrdinalIgnoreCase)) { throw "internal error: '$Rel' leads outside the results or staging folder" }
        if (-not $Taken.Add($Rel)) { return }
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
        & $AddFile ([IO.Path]::GetRelativePath($ResultsRoot, $f.FullName).Replace('\', '/')) 'stderr'
    }
    # results.json (P1, P2). Parsed with its top-level JSON type kept (-NoEnumerate). It is unusable if it is
    # missing, unreadable or empty, not a JSON object, or without a non-empty cases list. Each case must be a JSON
    # object with a non-empty string id and a known string status; a case that is not is listed and skipped, and
    # the export logs of the valid failed A9 checks are still collected.
    $Unusable = [System.Collections.Generic.List[string]]::new()
    $A9Missing = [System.Collections.Generic.List[string]]::new()
    $Show = { param($v) $s = ([string]$v) -replace '[\x00-\x1f\x7f]', '?'; if ($s.Length -gt 120) { $s.Substring(0, 120) + '...' } else { $s } }
    $Json = Join-Path $Results 'results.json'
    $Doc = $null
    if (-not (Test-Path -LiteralPath $Json -PathType Leaf)) { $Unusable.Add('results.json is missing') }
    else {
        $Parsed = $false
        try { $Doc = ConvertFrom-Json -InputObject (Get-Content -LiteralPath $Json -Raw) -AsHashtable -NoEnumerate; $Parsed = $true }
        catch { $Unusable.Add("results.json could not be read: $($_.Exception.Message)") }
        if ($Parsed) {
            if ($Doc -isnot [System.Collections.IDictionary]) {
                $Unusable.Add("results.json is not a JSON object (its top level is $(if ($null -eq $Doc) { 'null' } elseif ($Doc -is [array]) { 'an array' } else { 'a single value' }))")
            }
            elseif (-not $Doc.Contains('cases')) { $Unusable.Add('results.json has no cases list') }
            elseif ($null -eq $Doc['cases']) { $Unusable.Add('results.json: cases is null') }
            elseif ($Doc['cases'] -isnot [System.Collections.IList]) { $Unusable.Add('results.json: cases is not a list') }
            elseif ($Doc['cases'].Count -eq 0) { $Unusable.Add('results.json: cases is empty') }
        }
    }
    if ($Unusable.Count) { $Unusable.Add('the export logs of failed A9 checks could not be looked for') }
    else {
        $Statuses = 'pass', 'fail', 'skip', 'info', 'xfail'
        $A9 = 'regression.previous_fuzion_identical.'
        $Seen = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
        $Bad = 0; $Index = -1
        foreach ($x in $Doc['cases']) {
            $Index++
            $Why = if ($x -isnot [System.Collections.IDictionary]) { 'is not a JSON object' }
                   elseif ($x['id'] -isnot [string] -or $x['id'].Length -eq 0) { 'has a missing, null, empty or non-string id' }
                   elseif ($x['status'] -isnot [string] -or $Statuses -cnotcontains $x['status']) { "has a missing, null, non-string or unknown status (id '$(& $Show $x['id'])')" }
            if ($Why) {
                $Bad++
                if ($Bad -le 20) { $Unusable.Add("results.json: case $Index $Why") }
                continue
            }
            $Id = $x['id']; $St = $x['status']
            if (-not $Seen.Add($Id)) { $Unusable.Add("results.json: case $Index repeats the id '$(& $Show $Id)'") }
            if ($Id.StartsWith($A9, [StringComparison]::Ordinal) -and $St -cne 'pass') {
                $scene = $Id.Substring($A9.Length)
                if ($scene -cnotmatch '^[A-Za-z0-9_][A-Za-z0-9_-]{0,99}$' -or $scene -imatch '^(CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9])$') {
                    $Unusable.Add("results.json: '$(& $Show $Id)' is $St, but its scene name is not a simple file name; its export logs were not looked for")
                    continue
                }
                foreach ($side in 'previous', 'fuzion') {
                    if (Test-Path -LiteralPath (Join-Path (Join-Path $Results $side) "$scene.log") -PathType Leaf) {
                        & $AddFile "$side/$scene.log" "export log, $Id is $St"
                    } else { $A9Missing.Add("$side/$scene.log  ($Id is $St)") }
                }
            }
        }
        if ($Bad -gt 20) { $Unusable.Add("results.json: $($Bad - 20) more unusable cases") }
        if ($Bad) { $Unusable.Add("$Bad unusable case(s) skipped; any export logs they would need could not be looked for") }
    }

    # PACKAGE-STATUS.txt and SHA256SUMS (new files only)
    $Status = if ($Missing.Count -eq 0 -and $Unusable.Count -eq 0 -and $A9Missing.Count -eq 0) { 'COMPLETE' } else { 'INCOMPLETE' }
    $Lines = @(
        'F3-A Windows validation package', "Created (UTC): $Stamp", "Results folder: $(Split-Path -Leaf $Results)",
        "PowerShell: $($PSVersionTable.PSVersion)", "Status: $Status",
        "Required files: 53 expected, $(53 - $Missing.Count) present, $($Missing.Count) missing", '',
        'Missing required files:') + $(if ($Missing.Count) { $Missing | ForEach-Object { "  $_" } } else { '  none' }) + @(
        '', 'results.json problems:') + $(if ($Unusable.Count) { $Unusable | ForEach-Object { "  $_" } } else { '  none' }) + @(
        '', 'Missing export logs of failed A9 checks:') + $(if ($A9Missing.Count) { $A9Missing | ForEach-Object { "  $_" } } else { '  none' }) + @(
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
    if ($Unusable.Count) { 'results.json problems:'; $Unusable | ForEach-Object { "  $_" } }
    if ($A9Missing.Count) { 'Missing export logs of failed A9 checks:'; $A9Missing | ForEach-Object { "  $_" } }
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
  `INCOMPLETE`, the reasons are printed and are listed in
  `PACKAGE-STATUS.txt` inside the zip: missing required files, problems
  with `results.json`, or missing export logs of failed A9 checks. Send
  the zip anyway.
- `Additional files` counts every additional record the block packaged.
  These are every `stderr.txt`, any other F3 phase log or report, and the
  export logs of failed A9 checks. Each is listed with its reason in
  `PACKAGE-STATUS.txt`. For this validated configuration the expected
  result is **3**: the stock side's C10 reproductions,
  `stock\gameplay_forward\krom-cwd\stderr.txt`,
  `stock\gameplay_deferred\krom-cwd\stderr.txt` and
  `stock\npr_twirl\krom-cwd\stderr.txt`. Any other `stderr.txt`, or any
  other additional file, needs review against its actual contents and
  location before the run is accepted. *(Corrected 19 December 2026, P3.
  This read: "`Additional files` is 0 for a clean run.")*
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
