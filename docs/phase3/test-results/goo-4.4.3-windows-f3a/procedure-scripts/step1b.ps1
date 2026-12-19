# Fuzion F3-A Windows validation, Step 1b: read-only diagnostic of the checkout before Step 2.
# Reads the local repository and asks GitHub which commit main is at (git ls-remote).
# No fetch, no checkout, no config change: creates, changes and deletes nothing.
# Run it in the same PowerShell 7 window as Step 1 (it uses $Repo).
& {
    $ErrorActionPreference = 'Stop'
    if (-not $Repo) { throw 'Run Step 1 first in this window: $Repo is not set.' }
    $Expected = '58f8bbe5dc6356028c0aac6b4b1777aa46276939'   # HEAD reported by Step 1
    $Baseline = 'b7584c2414b560efc45088c633f510880ce19a0f'   # approved integration baseline
    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-50} {1}" -f $label, (& $Hide ([string]$value)) }
    $G = { param([string[]]$a) & git -C $Repo --no-optional-locks @a 2>$null }
    $Stops = [System.Collections.Generic.List[string]]::new()
    $Notes = [System.Collections.Generic.List[string]]::new()

    'Fuzion F3-A Windows validation - Step 1b: read-only checkout diagnostic'
    & $Line 'git version:' ((git --version) -join ' ')

    '--- A. Repository shape'
    $GitDir = (& $G 'rev-parse', '--git-dir') -join ''
    $GitDirFull = if ([IO.Path]::IsPathRooted($GitDir)) { $GitDir } else { Join-Path $Repo $GitDir }
    & $Line '.git is a folder (not a gitfile/worktree link):' (Test-Path -LiteralPath (Join-Path $Repo '.git') -PathType Container)
    & $Line 'bare repository:' ((& $G 'rev-parse', '--is-bare-repository') -join '')
    $Shallow = (& $G 'rev-parse', '--is-shallow-repository') -join ''
    & $Line 'shallow repository:' $Shallow
    $ShallowFile = Join-Path $GitDirFull 'shallow'
    $ShallowLines = if (Test-Path -LiteralPath $ShallowFile) { @(Get-Content -LiteralPath $ShallowFile).Count } else { 0 }
    & $Line 'shallow boundary commits (.git\shallow lines):' $ShallowLines
    if ($Shallow -eq 'true') { $Notes.Add('The checkout is shallow.') }
    $Wt = @((& $G 'worktree', 'list', '--porcelain') | Where-Object { $_ -like 'worktree *' }).Count
    & $Line 'worktrees (1 = only this one):' $Wt
    if ($Wt -ne 1) { $Notes.Add("There are $Wt worktrees.") }
    foreach ($k in 'core.sparseCheckout', 'extensions.partialClone', 'remote.origin.promisor', 'remote.origin.partialclonefilter', 'core.bare') {
        $v = (& $G 'config', '--get', $k) -join ' '
        & $Line "config ${k}:" $(if ($v) { $v } else { '(not set)' })
        if ($v -and $k -ne 'core.bare' -and $v -ne 'false') { $Notes.Add("$k is set ($v).") }
    }

    '--- B. Remotes and fetch configuration'
    $Remotes = @(& $G 'remote')
    & $Line 'remotes:' ($Remotes -join ', ')
    if (@($Remotes).Count -ne 1 -or $Remotes[0] -ne 'origin') { $Notes.Add("Remotes are: $($Remotes -join ', ').") }
    & $Line 'origin URL:' ((& $G 'remote', 'get-url', 'origin') -join '')
    $Fetch = @(& $G 'config', '--get-all', 'remote.origin.fetch')
    & $Line 'remote.origin.fetch entries:' @($Fetch).Count
    $Fetch | ForEach-Object { '    ' + (& $Hide $_) }
    if (@($Fetch).Count -ne 1 -or $Fetch[0] -ne '+refs/heads/*:refs/remotes/origin/*') { $Notes.Add('The fetch refspec is not the default +refs/heads/*:refs/remotes/origin/*.') }
    foreach ($k in 'remote.origin.tagOpt', 'remote.origin.mirror', 'remote.origin.prune', 'fetch.prune', 'checkout.defaultRemote', 'pull.ff', 'pull.rebase', 'branch.autoSetupMerge', 'clone.defaultRemoteName') {
        $v = (& $G 'config', '--get', $k) -join ' '
        & $Line "config ${k}:" $(if ($v) { $v } else { '(not set)' })
    }
    $Bcfg = @(& $G 'config', '--get-regexp', '^branch\.')
    & $Line 'branch.* config entries:' @($Bcfg).Count
    $Bcfg | ForEach-Object { '    ' + (& $Hide $_) }

    '--- C. Refs'
    $Sym = (& $G 'symbolic-ref', '-q', 'HEAD') -join ''
    & $Line 'HEAD:' $(if ($Sym) { $Sym } else { '(detached)' })
    $Head = (& $G 'rev-parse', 'HEAD') -join ''
    & $Line 'HEAD commit:' $Head
    & $Line 'HEAD parents:' ((& $G 'log', '-1', '--format=%P', 'HEAD') -join '')
    & $Line 'HEAD subject:' ((& $G 'log', '-1', '--format=%s', 'HEAD') -join '')
    if ($Head -ne $Expected) { $Stops.Add("HEAD is $Head, not $Expected as in Step 1.") }
    foreach ($ns in 'refs/heads', 'refs/remotes', 'refs/tags', 'refs/stash', 'refs/replace', 'refs/notes', 'refs/original') {
        $r = @(& $G 'for-each-ref', '--format=%(objectname) %(refname)', $ns)
        & $Line "$ns count:" @($r).Count
        if ($ns -in 'refs/heads', 'refs/remotes', 'refs/stash') { $r | Select-Object -First 30 | ForEach-Object { '    ' + (& $Hide $_) } }
        if ($ns -eq 'refs/replace' -and @($r).Count -gt 0) { $Notes.Add('Replace refs exist (they change how history is read).') }
    }
    $StashN = @(& $G 'stash', 'list').Count
    & $Line 'stash entries:' $StashN

    '--- D. Commits that only this checkout has (no network)'
    $Branches = @(& $G 'for-each-ref', '--format=%(refname:short)', 'refs/heads')
    foreach ($b in $Branches) {
        $n = (& $G 'rev-list', '--count', $b, '--not', $Expected) -join ''
        if (-not $n) { $n = '(could not count)' }
        & $Line "branch $b, commits not in $($Expected.Substring(0,7)):" $n
    }
    if ($Branches.Count -eq 0) { '    (no local branches)' }
    $OnlyReflog = (& $G 'rev-list', '--count', '--reflog', '--not', 'HEAD', '--branches', '--tags', '--remotes') -join ''
    & $Line 'commits reachable only from reflogs:' $OnlyReflog
    foreach ($c in @(
        @('58f8bbe (S2b, HEAD)', $Expected),
        @('7a79f34', '7a79f34'), @('2b2cd56', '2b2cd56'), @('5922849', '5922849'),
        @('2abc274', '2abc274'), @('b3ab454', 'b3ab454'), @('b7584c2 (baseline)', $Baseline))) {
        & git -C $Repo cat-file -e "$($c[1])^{commit}" 2>$null
        & $Line "main commit $($c[0]) present locally:" ($LASTEXITCODE -eq 0)
    }

    '--- E. How HEAD got here (HEAD reflog, newest first, up to 15)'
    & $G 'reflog', '-n', '15', '--format=%h %gd %gs' | ForEach-Object { '    ' + (& $Hide $_) }

    '--- F. Working tree'
    $St = @(& $G 'status', '--porcelain')
    & $Line 'changed or untracked paths (must be 0):' @($St).Count
    if (@($St).Count -ne 0) { $Stops.Add("The checkout has $(@($St).Count) changed or untracked paths.") }
    $Ign = @(& $G 'status', '--porcelain', '--ignored') | Where-Object { $_ -like '!! *' }
    & $Line 'ignored paths (folders collapsed):' @($Ign).Count
    $Ign | Select-Object -First 15 | ForEach-Object { '    ' + (& $Hide $_) }

    '--- G. GitHub (read only: git ls-remote, nothing is fetched or written)'
    $Remote = @(& git -C $Repo ls-remote origin 'refs/heads/*' 2>&1)
    if ($LASTEXITCODE -ne 0) { $Stops.Add('git ls-remote failed: ' + ($Remote -join ' ')); $Remote | ForEach-Object { '    ' + (& $Hide ([string]$_)) } }
    else {
        & $Line 'branches on GitHub:' @($Remote).Count
        $Remote | ForEach-Object { '    ' + (& $Hide $_) }
        $Main = @($Remote | Where-Object { $_ -match '\trefs/heads/main$' } | ForEach-Object { ($_ -split "`t")[0] })
        & $Line 'GitHub main:' ($Main -join ',')
        if ($Main.Count -ne 1 -or $Main[0] -ne $Baseline) { $Stops.Add("GitHub main is '$($Main -join ',')', not $Baseline.") }
    }

    ''
    if ($Notes.Count) { "Notes for Step 2 ($($Notes.Count)):"; $Notes | ForEach-Object { ' - ' + (& $Hide $_) } }
    if ($Stops.Count -eq 0) { 'Step 1b diagnostic: COMPLETE' }
    else { "Step 1b diagnostic: STOP ($($Stops.Count) problem(s))"; $Stops | ForEach-Object { ' - ' + (& $Hide $_) } }
}
