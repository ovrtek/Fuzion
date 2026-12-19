# Fuzion F3-A Windows validation, Step 2 = WINDOWS_M2P2_F3A.md section 1 ("Update the Fuzion checkout"),
# adapted to this checkout's restricted fetch refspec, plus section 2's first (read-only) check.
# What it may change: creates refs/remotes/origin/main, creates a local branch main at b7584c2 with
# no upstream, then switches to it (two separate commands). It changes no configuration, and leaves the claude/gifted-franklin-lva7e6
# branch, its remote-tracking ref, the stash list and ignored files as they are. Run it in Step 1's window.
& {
    $ErrorActionPreference = 'Stop'
    if (-not $Repo) { throw 'Run Step 1 first in this window: $Repo is not set.' }
    $Baseline    = 'b7584c2414b560efc45088c633f510880ce19a0f'   # approved integration baseline
    $Expected    = '58f8bbe5dc6356028c0aac6b4b1777aa46276939'   # detached HEAD (Steps 1 and 1b)
    $Tree        = '2d276bddf7c86b5cd50a102946d285a10602344b'   # tree of b7584c2 (= approved 45b0913 tree)
    $SdkBase     = 'c34180451758c8ba6effe52ec1536d7683a3b8fb'   # FuzionSDK-si-2b was built from this
    $ClaudeRef   = 'refs/heads/claude/gifted-franklin-lva7e6'
    $ClaudeTip   = '35a7a07824701e32fd98321b1c2e2877b3b96aa5'
    $ClaudeRt    = 'refs/remotes/origin/claude/gifted-franklin-lva7e6'
    $ClaudeRtTip = '97a69e5c01a89a46102ca1242afb3da4840710ac'
    $Refspec     = '+refs/heads/claude/gifted-franklin-lva7e6:refs/remotes/origin/claude/gifted-franklin-lva7e6'
    $Sdk4 = @('engine/fuzion_armory/hooks.py', 'engine/fuzion_armory/nodes/shader_info.py', 'sdk/README.md',
              'sdk/patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch')
    $F3a9 = $Sdk4 + @('tools/baseline/c27_compare.py', 'tools/baseline/f3_checks.py', 'tools/baseline/fuzion_baseline.py',
                      'tools/tests/run_tests.py', 'tools/tests/unit_tests.py')
    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-52} {1}" -f $label, (& $Hide ([string]$value)) }
    # Runs git; returns exit code and all output lines (stdout and stderr) as text.
    $Git = { param([string[]]$a) $o = @(& git -C $Repo @a 2>&1 | ForEach-Object { [string]$_ }); [pscustomobject]@{ Code = $LASTEXITCODE; Out = $o } }
    # Read-only query: stdout only, no optional locks.
    $Q = { param([string[]]$a) (@(& git -C $Repo --no-optional-locks @a 2>$null) -join "`n").Trim() }
    $State = {
        [ordered]@{
            Fetch    = (& $Q 'config', '--get-all', 'remote.origin.fetch')
            Branches = (& $Q 'config', '--get-regexp', '^branch\.')
            Claude   = (& $Q 'rev-parse', '--verify', '--quiet', $ClaudeRef)
            ClaudeRt = (& $Q 'rev-parse', '--verify', '--quiet', $ClaudeRt)
            Stash    = @(& git -C $Repo --no-optional-locks stash list 2>$null).Count
            Ignored  = ((@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n")
        }
    }
    $GitHubMain = {
        $r = & $Git 'ls-remote', 'origin', 'refs/heads/main'
        if ($r.Code -ne 0) { throw ('git ls-remote failed: ' + ($r.Out -join ' ')) }
        $m = @($r.Out | Where-Object { $_ -match '\trefs/heads/main$' } | ForEach-Object { ($_ -split "`t")[0] })
        if ($m.Count -ne 1) { throw "GitHub returned $($m.Count) main refs." }
        $m[0]
    }

    'Fuzion F3-A Windows validation - Step 2 (procedure section 1, adapted; section 2 first check)'
    & $Line 'git version:' ((git --version) -join ' ')
    $Phase = 'pre-checks (nothing has been changed)'
    try {
        '--- 1. Pre-checks (read only)'
        $st = & $Git '--no-optional-locks', 'status', '--porcelain'
        if ($st.Code -ne 0) { throw ('git status failed: ' + ($st.Out -join ' ')) }
        & $Line 'changed or untracked paths (must be 0):' $st.Out.Count
        if ($st.Out.Count -ne 0) { throw "The checkout has $($st.Out.Count) changed or untracked paths." }
        $sym = & $Git 'symbolic-ref', '-q', 'HEAD'
        & $Line 'HEAD detached (must be True):' ($sym.Code -ne 0)
        if ($sym.Code -eq 0) { throw "HEAD is on a branch ($($sym.Out -join '')), not detached." }
        $head = & $Q 'rev-parse', 'HEAD'
        & $Line 'HEAD (must be 58f8bbe...):' $head
        if ($head -ne $Expected) { throw "HEAD is $head, not $Expected." }
        $lm = & $Q 'rev-parse', '--verify', '--quiet', 'refs/heads/main'
        & $Line 'local main (must be absent):' $(if ($lm) { $lm } else { '(absent)' })
        if ($lm) { throw "A local branch main already exists ($lm). It is not replaced." }
        $om = & $Q 'rev-parse', '--verify', '--quiet', 'refs/remotes/origin/main'
        & $Line 'origin/main (must be absent):' $(if ($om) { $om } else { '(absent)' })
        if ($om) { throw "refs/remotes/origin/main already exists ($om)." }
        $df = & $Q 'for-each-ref', '--format=%(refname)', 'refs/heads/main/', 'refs/remotes/origin/main/'
        & $Line 'refs named main/... (must be none):' $(if ($df) { $df -replace "`n", ', ' } else { '(none)' })
        if ($df) { throw "Refs under main/ exist and would block creating main: $df" }
        $Before = & $State
        & $Line 'fetch refspec (kept as it is):' $Before.Fetch
        if ($Before.Fetch -ne $Refspec) { throw 'The fetch refspec is not the one Step 1b reported.' }
        & $Line 'local claude/gifted-franklin-lva7e6:' $Before.Claude
        & $Line 'origin/claude/gifted-franklin-lva7e6:' $Before.ClaudeRt
        if ($Before.Claude -ne $ClaudeTip) { throw "Local claude/gifted-franklin-lva7e6 is $($Before.Claude), not $ClaudeTip." }
        if ($Before.ClaudeRt -ne $ClaudeRtTip) { throw "origin/claude/gifted-franklin-lva7e6 is $($Before.ClaudeRt), not $ClaudeRtTip." }
        & $Line 'stash entries:' $Before.Stash
        & $Line 'ignored paths:' @($Before.Ignored -split "`n" | Where-Object { $_ }).Count
        $gm = & $GitHubMain
        & $Line 'GitHub main (must be b7584c2...):' $gm
        if ($gm -ne $Baseline) { throw "GitHub main is $gm, not $Baseline." }

        $Phase = 'fetch (at most refs/remotes/origin/main has been created; HEAD has not moved)'
        '--- 2. Fetch main explicitly into origin/main (the configured refspec is not used or changed)'
        $f = & $Git 'fetch', '--no-tags', '--no-prune', '--no-write-fetch-head', 'origin', 'refs/heads/main:refs/remotes/origin/main'
        $f.Out | ForEach-Object { '    ' + (& $Hide $_) }
        if ($f.Code -ne 0) { throw "git fetch failed (exit $($f.Code))." }
        $om = & $Q 'rev-parse', '--verify', '--quiet', 'refs/remotes/origin/main'
        & $Line 'origin/main after fetch (must be b7584c2...):' $om
        if ($om -ne $Baseline) { throw "origin/main is $om, not $Baseline." }
        $tr = & $Q 'rev-parse', "$Baseline^{tree}"
        & $Line 'b7584c2 tree (must be 2d276bdd...):' $tr
        if ($tr -ne $Tree) { throw "The tree of b7584c2 is $tr, not $Tree." }
        foreach ($c in @(@('58f8bbe (detached HEAD)', $Expected, $true), @('c341804 (si-2b SDK source)', $SdkBase, $true),
                         @('35a7a07 (local claude branch)', $ClaudeTip, $false), @('97a69e5 (its remote-tracking ref)', $ClaudeRtTip, $false))) {
            & git -C $Repo merge-base --is-ancestor $c[1] $Baseline 2>$null
            $code = $LASTEXITCODE
            & $Line "$($c[0]) is an ancestor of b7584c2:" ($code -eq 0)
            if ($c[2] -and $code -ne 0) { throw "$($c[0]) is not an ancestor of b7584c2 (exit $code)." }
        }
        # Git overwrites ignored files without asking, so no ignored path may be a file main adds.
        $IgnPaths = @($Before.Ignored -split "`n" | Where-Object { $_ } | ForEach-Object { $_.Substring(3).Trim('"') })
        $MainFiles = @(& git -C $Repo ls-tree -r --name-only $Baseline)
        if ($LASTEXITCODE -ne 0 -or $MainFiles.Count -eq 0) { throw 'Could not list the files of b7584c2.' }
        $Clash = @(foreach ($i in $IgnPaths) {
            if ($i.EndsWith('/')) { $MainFiles | Where-Object { $_.StartsWith($i, [StringComparison]::OrdinalIgnoreCase) } }
            else { $MainFiles | Where-Object { $_ -ieq $i } } })
        & $Line 'files in b7584c2:' $MainFiles.Count
        & $Line 'ignored paths main would overwrite (must be 0):' $Clash.Count
        if ($Clash.Count -ne 0) { throw ('Ignored files would be overwritten by main: ' + (($Clash | Select-Object -First 10) -join ', ')) }

        $Phase = 'branch creation (origin/main exists at b7584c2; HEAD has not moved; no files changed)'
        '--- 3. Create local branch main at b7584c2 with no upstream (refuses if main exists; no files change)'
        $cb = & $Git 'branch', '--no-track', 'main', $Baseline
        $cb.Out | ForEach-Object { '    ' + (& $Hide $_) }
        if ($cb.Code -ne 0) { throw "git branch failed (exit $($cb.Code))." }
        $lm = & $Q 'rev-parse', '--verify', '--quiet', 'refs/heads/main'
        & $Line 'local main created at (must be b7584c2...):' $lm
        if ($lm -ne $Baseline) { throw "Local main is $lm, not $Baseline." }

        $Phase = 'switch (origin/main and main exist at b7584c2; HEAD may still be at 58f8bbe)'
        '--- 4. Switch to main (git refuses before changing files if anything would be overwritten)'
        $sw = & $Git 'switch', '--no-guess', 'main'
        $sw.Out | Select-Object -Last 5 | ForEach-Object { '    ' + (& $Hide $_) }
        if ($sw.Code -ne 0) { throw "git switch failed (exit $($sw.Code))." }
    } catch {
        ''
        "Step 2: STOP during $Phase"
        ' - ' + (& $Hide $_.Exception.Message)
        & $Line 'HEAD now:' (& $Q 'rev-parse', 'HEAD')
        & $Line 'branch now:' $(if ($b = & $Q 'branch', '--show-current') { $b } else { '(detached)' })
        & $Line 'origin/main now:' $(if ($o = & $Q 'rev-parse', '--verify', '--quiet', 'refs/remotes/origin/main') { $o } else { '(absent)' })
        & $Line 'local main now:' $(if ($o = & $Q 'rev-parse', '--verify', '--quiet', 'refs/heads/main') { $o } else { '(absent)' })
        & $Line 'changed or untracked paths now:' @(& git -C $Repo --no-optional-locks status --porcelain 2>$null).Count
        'Do not repair anything; send me this output.'
        return
    }

    '--- 5. Checks after the switch'
    $Problems = [System.Collections.Generic.List[string]]::new()
    $Check = { param($label, $value, [bool]$ok, $why) & $Line $label $value; if (-not $ok) { $Problems.Add($why) } }
    $branch = & $Q 'branch', '--show-current'
    & $Check 'current branch (must be main):' $branch ($branch -eq 'main') "The current branch is '$branch'."
    $head = & $Q 'rev-parse', 'HEAD'
    & $Check 'HEAD (must be b7584c2...):' $head ($head -eq $Baseline) "HEAD is $head."
    $lm = & $Q 'rev-parse', '--verify', '--quiet', 'refs/heads/main'
    & $Check 'local main (must be b7584c2...):' $lm ($lm -eq $Baseline) "Local main is $lm."
    $tr = & $Q 'rev-parse', 'HEAD^{tree}'
    & $Check 'HEAD tree (must be 2d276bdd...):' $tr ($tr -eq $Tree) "The HEAD tree is $tr."
    $st = & $Git '--no-optional-locks', 'status', '--porcelain'
    & $Check 'changed or untracked paths (must be 0):' $st.Out.Count (($st.Code -eq 0) -and ($st.Out.Count -eq 0)) "git status: exit $($st.Code), $($st.Out.Count) lines."
    $up = (& $Q 'config', '--get', 'branch.main.remote') + (& $Q 'config', '--get', 'branch.main.merge')
    & $Check 'main has no upstream (must be True):' (-not $up) (-not $up) 'An upstream was configured for main.'
    $After = & $State
    & $Check 'fetch refspec unchanged:' ($After.Fetch -eq $Before.Fetch) ($After.Fetch -eq $Before.Fetch) 'The fetch refspec changed.'
    & $Check 'branch.* configuration unchanged:' ($After.Branches -eq $Before.Branches) ($After.Branches -eq $Before.Branches) 'branch.* configuration changed.'
    & $Check 'claude/gifted-franklin-lva7e6 unchanged:' ($After.Claude -eq $ClaudeTip) ($After.Claude -eq $ClaudeTip) "Local claude branch is $($After.Claude)."
    & $Check 'its remote-tracking ref unchanged:' ($After.ClaudeRt -eq $ClaudeRtTip) ($After.ClaudeRt -eq $ClaudeRtTip) "Remote-tracking claude ref is $($After.ClaudeRt)."
    & $Check 'stash list unchanged:' ($After.Stash -eq $Before.Stash) ($After.Stash -eq $Before.Stash) 'The stash list changed.'
    & $Check 'ignored paths unchanged:' ($After.Ignored -eq $Before.Ignored) ($After.Ignored -eq $Before.Ignored) 'The ignored paths changed.'
    # Section 1 of the procedure: both must print True.
    $t1 = Test-Path "$Repo\sdk\patches\0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch"
    $t2 = Test-Path "$Repo\tools\baseline\f3_checks.py"
    & $Check 'procedure 1: patch 0018 present:' $t1 $t1 'Patch 0018 is missing.'
    & $Check 'procedure 1: tools\baseline\f3_checks.py present:' $t2 $t2 'f3_checks.py is missing.'
    # Section 2's first command (read only): exactly four files under sdk and engine since c341804.
    'procedure 2: git diff --stat c341804 HEAD -- sdk engine'
    & git -C $Repo --no-optional-locks diff --stat $SdkBase HEAD -- sdk engine | ForEach-Object { '    ' + $_ }
    $d4 = @(& git -C $Repo --no-optional-locks diff --name-only $SdkBase HEAD -- sdk engine)
    $ok4 = (($d4 | Sort-Object) -join '|') -eq (($Sdk4 | Sort-Object) -join '|')
    & $Check 'procedure 2: exactly the four expected files:' "$($d4.Count) files" $ok4 ('sdk/engine changes since c341804: ' + ($d4 -join ', '))
    $d9 = @(& git -C $Repo --no-optional-locks diff --name-only $Expected HEAD -- sdk engine tools)
    $ok9 = (($d9 | Sort-Object) -join '|') -eq (($F3a9 | Sort-Object) -join '|')
    & $Check 'since 58f8bbe, sdk/engine/tools = the 9 F3-A files:' "$($d9.Count) files" $ok9 ('sdk/engine/tools changes since 58f8bbe: ' + ($d9 -join ', '))
    try { $gm = & $GitHubMain } catch { $gm = "(error: $($_.Exception.Message))" }
    & $Check 'GitHub main still b7584c2 (= local main):' $gm ($gm -eq $Baseline) "GitHub main is now $gm."

    ''
    if ($Problems.Count -eq 0) { 'Step 2: PASS' }
    else { "Step 2: STOP ($($Problems.Count) problem(s) after the switch)"; $Problems | ForEach-Object { ' - ' + (& $Hide $_) }; 'Do not repair anything; send me this output.' }
}
