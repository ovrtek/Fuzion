# Fuzion F3-A Windows validation, Step 5 = WINDOWS_M2P2_F3A.md section 5 ("Run the complete suite").
# Run it in the same PowerShell 7 window as Steps 1 to 4. The suite command and its arguments are exactly the
# committed ones, run straight to this console. This block adds read-only checks before and after the suite,
# and asks Windows to keep the PC and display awake while the suite runs (released at the end).
# It deletes, moves and overwrites nothing; the suite creates $Work and writes its results there.
& {
    $ErrorActionPreference = 'Stop'
    $PSNativeCommandUseErrorActionPreference = $false   # the suite's exit code is read, never turned into an error
    $unset = @('Repo', 'Original', 'Goo', 'Sdk', 'Previous', 'Stock', 'GooSrc', 'Work', 'Zip' |
        Where-Object { -not (Get-Variable -Name $_ -ValueOnly -ErrorAction SilentlyContinue) })
    if ($unset.Count) { throw ('Run Step 1 first in this window; not set: $' + ($unset -join ', $')) }
    $Baseline  = 'b7584c2414b560efc45088c633f510880ce19a0f'   # approved integration baseline
    $SdkBase   = 'c34180451758c8ba6effe52ec1536d7683a3b8fb'   # FuzionSDK-si-2b was built from this
    $GooCommit = '745be868b640f48373f3c165b5ed3761bdf7fc57'   # Goo source commit (Step 4)
    $MinFree   = 20000000000                                   # bytes; gate 2b R2's results folder was 7.1 GB

    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-58} {1}" -f $label, (& $Hide ([string]$value)) }
    $Q = { param([string]$dir, [string[]]$a)
        (@(& git -C $dir --no-optional-locks -c core.fsmonitor=false @a 2>$null) -join "`n").Trim() }
    $Json = { param([string]$dir)
        $p = Join-Path $dir 'FUZION_SDK.json'
        if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { return $null }
        Get-Content -LiteralPath $p -Raw -Encoding utf8 | ConvertFrom-Json -DateKind String }
    $Full = { param([string]$p) [IO.Path]::GetFullPath($p).TrimEnd('\', '/') }
    $Same = { param([string]$a, [string]$b) $a -ieq $b }
    # Fingerprint of a folder: every file's relative path, size and last-write time (sorted), plus totals.
    $Fp = { param([string]$root, [bool]$topFilesOnly)
        $items = if ($topFilesOnly) { @(Get-ChildItem -LiteralPath $root -File -Force) }
                 else { @(Get-ChildItem -LiteralPath $root -Recurse -File -Force) }
        $rows = [System.Collections.Generic.List[string]]::new($items.Count); $bytes = [long]0
        foreach ($f in $items) { $rows.Add($f.FullName.Substring($root.Length) + "`t" + $f.Length + "`t" + $f.LastWriteTimeUtc.Ticks); $bytes += $f.Length }
        $rows.Sort([StringComparer]::Ordinal)
        [pscustomobject]@{ Files = $items.Count; Bytes = $bytes; Rows = $rows } }
    $Review = [System.Collections.Generic.List[string]]::new()

    'Fuzion F3-A Windows validation - Step 5 (procedure section 5: run the complete suite)'
    '--- 1. Before the run (read only; any problem stops here, before the suite starts)'
    try {
        & $Line 'PowerShell (must be 7):' $PSVersionTable.PSVersion
        if ($PSVersionTable.PSVersion.Major -ne 7) { throw 'Not PowerShell 7.' }
        $running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
        & $Line 'Blender or Krom processes running (must be 0):' $running
        if ($running) { throw 'Close Goo Engine and every Krom window first.' }
        foreach ($p in @(@('$Work', $Work), @('$Zip', $Zip))) {
            $e = Test-Path -LiteralPath $p[1]
            & $Line "$($p[0]) exists (must be False):" $e
            if ($e) { throw "$($p[0]) already exists: $($p[1]). Nothing is overwritten; choose a new name only with approval." } }
        $WorkFull = & $Full $Work; $SdkFull = & $Full $Sdk; $RepoFull = & $Full $Repo
        $here = (Get-Location).ProviderPath
        & $Line 'current folder is $Repo (must be True):' (& $Same (& $Full $here) $RepoFull)
        if (-not (& $Same (& $Full $here) $RepoFull)) { throw "The current folder is $here; the suite command needs `$Repo. Run: Set-Location `$Repo" }
        $branch = & $Q $Repo 'branch', '--show-current'; $head = & $Q $Repo 'rev-parse', 'HEAD'
        $st = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null); $stCode = $LASTEXITCODE
        & $Line 'checkout (must be main, b7584c2..., 0 changed):' "$branch $head, $($st.Count) changed"
        if ($branch -ne 'main' -or $head -ne $Baseline -or $stCode -ne 0 -or $st.Count -ne 0) { throw 'The checkout is not clean main at b7584c2.' }
        $IgnBefore = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        $j = & $Json $Sdk
        $ok = $null -ne $j -and $j.fuzion_commit -ceq $Baseline -and $j.stock -eq $false -and @($j.patches).Count -eq 17
        & $Line '$Sdk = FuzionSDK-f3a (b7584c2, 17 patches):' $ok
        if (-not $ok) { throw "`$Sdk is not the FuzionSDK-f3a built in Step 3: $Sdk" }
        $j = & $Json $Previous
        $ok = $null -ne $j -and $j.fuzion_commit -ceq $SdkBase -and $j.stock -eq $false -and @($j.patches).Count -eq 16
        & $Line '$Previous = FuzionSDK-si-2b (c341804, 16 patches):' $ok
        if (-not $ok) { throw "`$Previous is not FuzionSDK-si-2b: $Previous" }
        $j = & $Json $Stock
        $ok = $null -ne $j -and $j.stock -eq $true -and @($j.patches).Count -eq 0
        & $Line '$Stock is the unpatched stock copy:' $ok
        if (-not $ok) { throw "`$Stock is not a stock copy: $Stock" }
        $ok = Test-Path -LiteralPath (Join-Path $Original 'armory.py') -PathType Leaf
        & $Line '$Original has armory.py:' $ok
        if (-not $ok) { throw "`$Original does not look like an Armory SDK: $Original" }
        $ok = Test-Path -LiteralPath $Goo -PathType Leaf
        & $Line '$Goo is a file:' $ok
        if (-not $ok) { throw "`$Goo is not a file: $Goo" }
        $old = $env:GIT_NO_LAZY_FETCH; $env:GIT_NO_LAZY_FETCH = '1'
        try { $gh = & $Q $GooSrc 'rev-parse', 'HEAD' } finally { $env:GIT_NO_LAZY_FETCH = $old }
        & $Line 'Goo source HEAD (must be 745be868...):' $gh
        if ($gh -cne $GooCommit) { throw "Goo source HEAD is '$gh', not $GooCommit." }
        $Free = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($WorkFull)).AvailableFreeSpace
        & $Line 'free bytes on the $Work drive (must be >= 20 GB):' ('{0:N0}' -f $Free)
        if ($Free -lt $MinFree) { throw 'Free space is below 20 GB. Do not delete anything to make room; send me this output.' }

        # Fingerprints of what the suite must not change: every folder next to $Work except $Repo (checked with git)
        # and $Work, the files directly there, and $Original, $Sdk, $Previous, $Stock, $GooSrc and Goo Engine's
        # folder if they are elsewhere.
        $Base = Split-Path -Parent $WorkFull
        $Skip = @($RepoFull, $WorkFull)
        $Roots = [System.Collections.Generic.List[object]]::new()
        foreach ($d in @(Get-ChildItem -LiteralPath $Base -Directory -Force | Sort-Object Name)) {
            $f = & $Full $d.FullName
            if (@($Skip | Where-Object { & $Same $_ $f }).Count -eq 0) { $Roots.Add(@($f, $false)) } }
        $Roots.Add(@($Base, $true))
        foreach ($x in @((& $Full $Original), $SdkFull, (& $Full $Previous), (& $Full $Stock), (& $Full $GooSrc), (& $Full (Split-Path -Parent $Goo)))) {
            $inside = $x.StartsWith($Base + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)
            $dup = @($Roots | Where-Object { -not $_[1] -and ((& $Same $_[0] $x) -or $x.StartsWith($_[0] + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) }).Count
            if (-not $inside -and -not $dup) { $Roots.Add(@($x, $false)) } }
        $TopBefore = @(Get-ChildItem -LiteralPath $Base -Force | ForEach-Object Name | Sort-Object)
        $clock = [Diagnostics.Stopwatch]::StartNew(); $Before = @{}; $tf = 0; $tb = [long]0
        'fingerprints before the run (files, bytes):'
        foreach ($r in $Roots) {
            $fpr = & $Fp $r[0] $r[1]; $Before[$r[0] + '|' + $r[1]] = $fpr; $tf += $fpr.Files; $tb += $fpr.Bytes
            '    {0,-60} {1,9:N0} {2,17:N0}' -f (& $Hide $(if ($r[1]) { '(files directly in ' + $r[0] + ')' } else { $r[0] })), $fpr.Files, $fpr.Bytes }
        & $Line 'total folders / files / bytes:' ('{0} / {1:N0} / {2:N0}' -f $Roots.Count, $tf, $tb)
        & $Line 'seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))
    } catch {
        ''
        'Step 5: STOP before the run (the suite was not started; nothing has changed)'
        ' - ' + (& $Hide $_.Exception.Message)
        return
    }

    '--- 2. procedure 5: the complete suite (its own output follows; about 1.5 to 2 hours)'
    $SuiteArgs = @('tools\tests\run_tests.py', '--blender', $Goo, '--original-sdk', $Original, '--stock-sdk', $Stock,
                   '--fuzion-sdk', $Sdk, '--previous-fuzion-sdk', $Previous, '--cmft-opencl-off', '--work', $Work,
                   '--compile', '--run', '--headless', '--goo-render', '--goo-source', $GooSrc)
    'command: py ' + (& $Hide (($SuiteArgs | ForEach-Object { if ($_ -match '\s') { '"' + $_ + '"' } else { $_ } }) -join ' '))
    $Awake = 'not requested (not Windows)'; $AwakeSet = $false
    if ($IsWindows) {
        try {
            if (-not ('FuzionStep5.Power' -as [type])) {
                Add-Type -Namespace FuzionStep5 -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);' }
            # ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED for this PowerShell thread, released after the suite
            if ([FuzionStep5.Power]::SetThreadExecutionState([uint32]2147483651) -ne 0) { $AwakeSet = $true; $Awake = 'yes, until the suite ends' }
            else { $Awake = 'NO (Windows refused; keep the PC awake yourself)' }
        } catch { $Awake = 'NO (' + $_.Exception.Message + '; keep the PC awake yourself)' } }
    & $Line 'keep the PC and display awake during the run:' $Awake
    $Start = [DateTime]::UtcNow
    & $Line 'suite started (UTC):' $Start.ToString('yyyy-MM-ddTHH:mm:ssZ')
    'Krom windows open and close by themselves. Do not click, type or select text in them or in this window.'
    ''
    $Code = $null; $Release = 'not needed'
    try {
        & py @SuiteArgs
        $Code = $LASTEXITCODE
    } finally {
        $End = [DateTime]::UtcNow
        if ($AwakeSet) {
            try { [void][FuzionStep5.Power]::SetThreadExecutionState([uint32]2147483648); $Release = 'released' }
            catch { $Release = 'NOT released: ' + $_.Exception.Message + ' (closing this window releases it)' } }
    }
    ''
    "exit code: $Code"
    '--- 3. After the run (read only)'
    & $Line 'meaning:' $(switch ($Code) { 0 { '0 = no failures' } 1 { '1 = failures, or the suite stopped early' } 2 { '2 = usage error' } default { "$Code = unexpected" } })
    & $Line 'suite ended (UTC):' $End.ToString('yyyy-MM-ddTHH:mm:ssZ')
    & $Line 'suite duration:' ('{0:hh\:mm\:ss}' -f ($End - $Start))
    & $Line 'keep-awake request:' $Release
    if ($Code -ne 0) { $Review.Add("The suite's exit code is $Code, not 0.") }

    try {
        $HaveWork = Test-Path -LiteralPath $WorkFull -PathType Container
        & $Line '$Work exists:' $HaveWork
        if (-not $HaveWork) { $Review.Add('The suite created no $Work folder.') }
        else {
            $found = @(Get-ChildItem -LiteralPath $WorkFull -Directory -Filter 'goo-*')
            & $Line 'goo-* results folders in $Work (procedure 6: exactly 1):' ("$($found.Count) " + ($found.Name -join ', '))
            if ($found.Count -ne 1) { $Review.Add("$($found.Count) goo-* results folders in `$Work, not 1.") }
            else {
                $Res = $found[0].FullName
                foreach ($n in 'RESULTS.md', 'results.json', 'junit.xml') {
                    $e = Test-Path -LiteralPath (Join-Path $Res $n) -PathType Leaf
                    & $Line "    $n written:" $e
                    if (-not $e) { $Review.Add("$n was not written (the suite writes it only at the very end).") } }
                $noReport = [System.Collections.Generic.List[string]]::new(); $tot = 0
                foreach ($sd in @(@('fuzion', 157), @('stock', 146), @('previous', 147))) {
                    $dir = Join-Path $Res $sd[0]
                    $logs = if (Test-Path -LiteralPath $dir -PathType Container) { @(Get-ChildItem -LiteralPath $dir -File -Filter '*.log') } else { @() }
                    $miss = @($logs | Where-Object { -not (Test-Path -LiteralPath (Join-Path (Join-Path $dir $_.BaseName) 'report.json') -PathType Leaf) })
                    $tot += $logs.Count
                    foreach ($m in $miss) { $noReport.Add("$($sd[0])/$($m.BaseName)") }
                    & $Line "    $($sd[0]) phase logs / without report.json (Linux: $($sd[1]) / 0):" "$($logs.Count) / $($miss.Count)"
                    if ($logs.Count -ne $sd[1]) { $Review.Add("$($logs.Count) $($sd[0]) phase logs; the Linux F3-A runs had $($sd[1]).") } }
                & $Line '    phase logs in all (Linux F3-A runs: 450):' $tot
                if ($noReport.Count) { $Review.Add("$($noReport.Count) phase(s) wrote no report.json: " + (($noReport | Select-Object -First 20) -join ', ') + $(if ($noReport.Count -gt 20) { ', ...' } else { '' })) }
                $fz = Join-Path $Res 'fuzion'
                $se = if (Test-Path -LiteralPath $fz -PathType Container) { @(Get-ChildItem -LiteralPath $fz -Recurse -File -Filter 'stderr.txt') } else { @() }
                $seAll = @(Get-ChildItem -LiteralPath $Res -Recurse -File -Filter 'stderr.txt')
                & $Line '    stderr.txt under fuzion (procedure 6: none):' $se.Count
                & $Line '    stderr.txt in the whole results folder (info):' $seAll.Count
                if ($se.Count) { $Review.Add("$($se.Count) stderr.txt file(s) under fuzion (Krom script errors): " + (($se | Select-Object -First 10 | ForEach-Object { [IO.Path]::GetRelativePath($Res, $_.FullName) }) -join ', ')) } }
            $w = & $Fp $WorkFull $false
            & $Line '$Work files / bytes (info):' ('{0:N0} / {1:N0}' -f $w.Files, $w.Bytes) }
    } catch { $Review.Add('Reading $Work failed: ' + $_.Exception.Message) }

    try {
        $branch = & $Q $Repo 'branch', '--show-current'; $head = & $Q $Repo 'rev-parse', 'HEAD'
        $st = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null)
        $ok = $branch -eq 'main' -and $head -eq $Baseline -and $st.Count -eq 0
        & $Line 'checkout still clean main at b7584c2:' $ok
        if (-not $ok) { $Review.Add("The checkout changed: $branch $head, $($st.Count) changed path(s).") }
        $IgnAfter = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        & $Line 'checkout ignored paths unchanged (info):' ($IgnAfter -ceq $IgnBefore)
    } catch { $Review.Add('Reading the checkout failed: ' + $_.Exception.Message) }

    try {
        $clock.Restart(); $moved = [System.Collections.Generic.List[string]]::new()
        foreach ($r in $Roots) {
            $b = $Before[$r[0] + '|' + $r[1]]
            $a = if (Test-Path -LiteralPath $r[0]) { & $Fp $r[0] $r[1] } else { [pscustomobject]@{ Files = 0; Bytes = 0; Rows = [System.Collections.Generic.List[string]]::new() } }
            if ($a.Files -ne $b.Files -or $a.Bytes -ne $b.Bytes -or (($a.Rows -join "`n") -cne ($b.Rows -join "`n"))) {
                $label = $(if ($r[1]) { '(files directly in ' + $r[0] + ')' } else { $r[0] })
                $setB = [System.Collections.Generic.HashSet[string]]::new([string[]]$b.Rows, [StringComparer]::Ordinal)
                $setA = [System.Collections.Generic.HashSet[string]]::new([string[]]$a.Rows, [StringComparer]::Ordinal)
                $now = @($a.Rows | Where-Object { -not $setB.Contains($_) }); $was = @($b.Rows | Where-Object { -not $setA.Contains($_) })
                $paths = @(@($now) + @($was) | ForEach-Object { ($_ -split "`t")[0] })
                if (@($paths | Where-Object { $_ -notmatch '[\\/]\.git[\\/]' }).Count -eq 0) {
                    $label += ' [only files inside .git folders changed; the suite runs git status in each SDK, which can rewrite .git\index]' }
                $moved.Add($label)
                '    changed: {0} ({1} new or changed, {2} gone or changed)' -f (& $Hide $label), $now.Count, $was.Count
                $now | Select-Object -First 5 | ForEach-Object { '      now:    ' + (& $Hide (($_ -split "`t")[0])) }
                $was | Select-Object -First 5 | ForEach-Object { '      before: ' + (& $Hide (($_ -split "`t")[0])) } } }
        & $Line 'fingerprinted folders unchanged:' "$($Roots.Count - $moved.Count) of $($Roots.Count)"
        if ($moved.Count) { $Review.Add('Changed outside $Work and $Repo: ' + ($moved -join '; ')) }
        $TopAfter = @(Get-ChildItem -LiteralPath $Base -Force | ForEach-Object Name | Sort-Object)
        $newTop = @($TopAfter | Where-Object { $TopBefore -notcontains $_ -and -not (& $Same (& $Full (Join-Path $Base $_)) $WorkFull) })
        $goneTop = @($TopBefore | Where-Object { $TopAfter -notcontains $_ })
        & $Line 'items next to $Work: new (other than $Work) / gone:' "$($newTop.Count) / $($goneTop.Count)"
        if ($newTop.Count) { $Review.Add('New next to $Work: ' + ($newTop -join ', ')) }
        if ($goneTop.Count) { $Review.Add('Gone from next to $Work: ' + ($goneTop -join ', ')) }
        & $Line 'seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))
    } catch { $Review.Add('The after-run fingerprints failed: ' + $_.Exception.Message) }

    ''
    if ($Review.Count -eq 0) { 'Step 5: FINISHED - exit code 0, results written, nothing outside $Work changed' }
    else {
        "Step 5: FINISHED WITH $($Review.Count) ITEM(S) FOR REVIEW"
        $Review | ForEach-Object { ' - ' + (& $Hide $_) }
        'Keep everything as it is: do not delete, move, repair or rerun anything. Send me this output.' }
}
