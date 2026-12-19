# Fuzion F3-A Windows validation, Step 7 = WINDOWS_M2P2_F3A.md section 7 ("Package the results").
# Run it in the same PowerShell 7 window as Steps 1 to 6 (it needs Step 6's $Results).
# Part 0 only reads. It stops before anything is written if a check fails.
# Part A is the committed section 7 block, verbatim, inside try/catch so that part B still runs if it stops.
# It writes only a new staging folder and $Zip next to $Zip, and it deletes and overwrites nothing.
# Part B only reads: it checks the zip, the staging folder and the results, and that nothing else changed.
# This block sets one variable in this window, $Step7State, holding what part B needs.
$Step7State = $null
& {
    $ErrorActionPreference = 'Stop'
    $Baseline  = 'b7584c2414b560efc45088c633f510880ce19a0f'   # approved integration baseline (main)
    $WorkFiles = 62150                                         # $Work after Step 5: files (your Step 5 output)
    $WorkBytes = 10661651270                                   # $Work after Step 5: bytes (your Step 5 output)
    $MinSpare  = 268435456                                     # bytes kept free beyond twice the files to package

    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-62} {1}" -f $label, (& $Hide ([string]$value)) }
    $Full = { param([string]$p) [IO.Path]::GetFullPath($p).TrimEnd('\', '/') }
    $Same = { param([string]$a, [string]$b) $a -ieq $b }
    $Sha = { param([string]$p) (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
    # Fingerprint of a folder: every file's relative path, size and last-write time (sorted), plus totals.
    $Fp = { param([string]$root, [bool]$topFilesOnly)
        $items = if ($topFilesOnly) { @(Get-ChildItem -LiteralPath $root -File -Force) }
                 else { @(Get-ChildItem -LiteralPath $root -Recurse -File -Force) }
        $rows = [System.Collections.Generic.List[string]]::new($items.Count); $bytes = [long]0
        foreach ($f in $items) { $rows.Add($f.FullName.Substring($root.Length) + "`t" + $f.Length + "`t" + $f.LastWriteTimeUtc.Ticks); $bytes += $f.Length }
        $rows.Sort([StringComparer]::Ordinal)
        [pscustomobject]@{ Files = $items.Count; Bytes = $bytes; Rows = $rows } }
    $St = @{ Ready = $false; Hide = $Hide; Line = $Line; Full = $Full; Same = $Same; Sha = $Sha; Fp = $Fp; Baseline = $Baseline }

    'Fuzion F3-A Windows validation - Step 7 (procedure section 7: package the results)'
    '--- 1. Before packaging (read only; any problem stops here, before anything is written)'
    try {
        & $Line 'PowerShell (must be 7):' $PSVersionTable.PSVersion
        if ($PSVersionTable.PSVersion.Major -ne 7) { throw 'Not PowerShell 7.' }
        $unset = @('Repo', 'Original', 'Goo', 'Sdk', 'Previous', 'Stock', 'GooSrc', 'Work', 'Zip', 'Results' |
            Where-Object { -not (Get-Variable -Name $_ -ValueOnly -ErrorAction SilentlyContinue) })
        if ($unset.Count) { throw ('Not set in this window: $' + ($unset -join ', $') + '. Use the window of Steps 1 to 6 (Step 6 part A sets $Results).') }
        $running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
        & $Line 'Blender or Krom processes running (must be 0):' $running
        if ($running) { throw 'Close Goo Engine and every Krom window first.' }

        # Where section 7 writes: the same path resolution as the committed block
        $ZipFull = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Zip)
        $ZipDir = & $Full (Split-Path -Parent $ZipFull); $ZipLeaf = Split-Path -Leaf $ZipFull
        $WorkFull = & $Full $Work; $Base = & $Full (Split-Path -Parent $WorkFull); $RepoFull = & $Full $Repo
        $e = Test-Path -LiteralPath $ZipFull
        & $Line '$Zip exists (must be False):' $e
        if ($e) { throw "$ZipFull already exists. Nothing is overwritten; do not delete or rename it." }
        & $Line '$Zip is next to $Work (must be True):' (& $Same $ZipDir $Base)
        if (-not (& $Same $ZipDir $Base)) { throw "The checks expect `$Zip in $Base, next to `$Work, as set in Step 1." }
        $left = @(Get-ChildItem -LiteralPath $ZipDir -Force | Where-Object {
            $_.Name -like 'f3a-validation-staging-*' -or $_.Name -like "$ZipLeaf.partial-*" } | ForEach-Object Name)
        & $Line 'earlier staging folders or partial zips (must be 0):' $left.Count
        if ($left.Count) { throw ('Found from an earlier attempt: ' + ($left -join ', ') + '. Keep them; send me this output.') }

        # The results folder (Step 6 part A set $Results)
        $found = @(Get-ChildItem -LiteralPath $WorkFull -Directory -Filter 'goo-*')
        & $Line 'goo-* results folders in $Work (must be 1):' $found.Count
        if ($found.Count -ne 1) { throw "$($found.Count) goo-* folders in `$Work, not 1." }
        $ResFull = & $Full $found[0].FullName
        & $Line '$Results names that folder (must be True):' (& $Same (& $Full $Results) $ResFull)
        if (-not (& $Same (& $Full $Results) $ResFull)) { throw "`$Results is $Results, not $ResFull. Run Step 6 part A's first block again." }

        # The checkout (git with --no-optional-locks: git status does not rewrite .git\index)
        $branch = (@(& git -C $Repo --no-optional-locks branch --show-current 2>$null) -join '').Trim()
        $head = (@(& git -C $Repo --no-optional-locks rev-parse HEAD 2>$null) -join '').Trim()
        $stl = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null); $stCode = $LASTEXITCODE
        $ok = $branch -eq 'main' -and $head -eq $Baseline -and $stCode -eq 0 -and $stl.Count -eq 0
        & $Line 'checkout clean, on main at b7584c2 (must be True):' $ok
        if (-not $ok) { throw "The checkout is not clean main at b7584c2: branch '$branch', HEAD $head, $($stl.Count) changed path(s)." }
        $St.IgnBefore = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        $St.RepoIndex = Join-Path $RepoFull '.git/index'; $St.RepoIndexHash = & $Sha $St.RepoIndex
        $St.SdkIndex = Join-Path (& $Full $Sdk) '.git/index'
        $St.SdkIndexHash = if (Test-Path -LiteralPath $St.SdkIndex -PathType Leaf) { & $Sha $St.SdkIndex } else { '' }
        & $Line 'checkout .git\index SHA-256 (info):' $St.RepoIndexHash
        & $Line 'new SDK .git\index SHA-256 (info; read, not refreshed):' $St.SdkIndexHash

        # $Work must be exactly as Step 5 left it (Step 6 only read it)
        $clock = [Diagnostics.Stopwatch]::StartNew()
        $WorkFp = & $Fp $WorkFull $false
        & $Line '$Work files / bytes (must be 62,150 / 10,661,651,270):' ('{0:N0} / {1:N0}' -f $WorkFp.Files, $WorkFp.Bytes)
        if ($WorkFp.Files -ne $WorkFiles -or $WorkFp.Bytes -ne $WorkBytes) { throw '$Work differs from what Step 5 reported. Change nothing; send me this output.' }

        # What section 7 should package, worked out here independently: the 53 required files; every other
        # f3_* log and report; every stderr.txt (hidden ones included); the export logs of any A9 check that did
        # not pass, from results.json read with -AsHashtable (section 7's own read does not use it).
        $Phases = 'f3_batch_cached', 'f3_batch_clean', 'f3_batch_control', 'f3_batch_fresh', 'f3_cache', 'f3_changes_binary',
                  'f3_changes_json', 'f3_control', 'f3_live', 'f3_nested', 'f3_perf_goofree', 'f3_perf_groups'
        $Req = [System.Collections.Generic.List[string]]::new()
        foreach ($f in 'RESULTS.md', 'results.json', 'junit.xml') { $Req.Add($f) }
        foreach ($side in 'fuzion', 'previous') { foreach ($p in $Phases) { $Req.Add("$side/$p.log"); $Req.Add("$side/$p/report.json") } }
        $Req.Add('stock/f3_nested.log'); $Req.Add('stock/f3_nested/report.json')
        $ReqMissing = @($Req | Where-Object { -not (Test-Path -LiteralPath (Join-Path $ResFull $_) -PathType Leaf) })
        & $Line 'required files present (must be 53 of 53):' "$($Req.Count - $ReqMissing.Count) of $($Req.Count)"
        $ReqSet = [System.Collections.Generic.HashSet[string]]::new([string[]]$Req, [StringComparer]::OrdinalIgnoreCase)
        $Extra = [System.Collections.Generic.SortedSet[string]]::new([StringComparer]::Ordinal)
        foreach ($side in 'fuzion', 'previous', 'stock') {
            $sd = Join-Path $ResFull $side
            if (-not (Test-Path -LiteralPath $sd -PathType Container)) { continue }
            foreach ($f in [IO.Directory]::EnumerateFiles($sd)) {
                $n = [IO.Path]::GetFileName($f)
                if ($n -match '^f3_.*\.log$' -and -not $ReqSet.Contains("$side/$n")) { [void]$Extra.Add("$side/$n") } }
            foreach ($d in [IO.Directory]::EnumerateDirectories($sd)) {
                $n = [IO.Path]::GetFileName($d)
                if ($n -match '^f3_' -and (Test-Path -LiteralPath (Join-Path $d 'report.json') -PathType Leaf) -and -not $ReqSet.Contains("$side/$n/report.json")) {
                    [void]$Extra.Add("$side/$n/report.json") } } }
        $Stderr = @([IO.Directory]::EnumerateFiles($ResFull, '*', [IO.SearchOption]::AllDirectories) |
            Where-Object { [IO.Path]::GetFileName($_) -ieq 'stderr.txt' } |
            ForEach-Object { [IO.Path]::GetRelativePath($ResFull, $_).Replace('\', '/') })
        $Stderr = [string[]]$Stderr; [Array]::Sort($Stderr, [StringComparer]::Ordinal)
        foreach ($s in $Stderr) { [void]$Extra.Add($s) }
        $J = Get-Content -LiteralPath (Join-Path $ResFull 'results.json') -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable -DateKind String
        $A9 = @($J['cases'] | Where-Object { ([string]$_['id']).StartsWith('regression.previous_fuzion_identical.') })
        $A9Bad = @($A9 | Where-Object { $_['status'] -cne 'pass' })
        foreach ($x in $A9Bad) {
            $scene = ([string]$x['id']).Substring('regression.previous_fuzion_identical.'.Length)
            foreach ($side in 'previous', 'fuzion') {
                if (Test-Path -LiteralPath (Join-Path (Join-Path $ResFull $side) "$scene.log") -PathType Leaf) { [void]$Extra.Add("$side/$scene.log") } } }
        # Empty-string object keys in results.json: if there are any, section 7's own read of results.json fails
        $nEmpty = 0; $todo = [System.Collections.Generic.Stack[object]]::new(); $todo.Push($J)
        while ($todo.Count) {
            $o = $todo.Pop()
            if ($o -is [System.Collections.IDictionary]) { foreach ($k in @($o.Keys)) { if ([string]$k -ceq '') { $nEmpty++ }; $todo.Push($o[$k]) } }
            elseif ($o -is [array]) { foreach ($v in $o) { $todo.Push($v) } } }
        $J = $null
        & $Line 'A9 identity checks / not passing (info: 147 / 0 in Step 6):' "$($A9.Count) / $($A9Bad.Count)"
        & $Line 'stderr.txt files in the results folder (info: 3 in Step 5):' $Stderr.Count
        & $Line 'empty-string keys in results.json (info):' $nEmpty
        'files section 7 should add besides the 53 (worked out here):'
        if ($Extra.Count) { foreach ($x in $Extra) { '    ' + (& $Hide $x) } } else { '    none' }
        & $Line 'zip entries expected (53 + those + 2):' ($Req.Count - $ReqMissing.Count + $Extra.Count + 2)
        $PackBytes = [long]0
        foreach ($x in @($Req | Where-Object { $ReqMissing -notcontains $_ }) + @($Extra)) { $PackBytes += (Get-Item -LiteralPath (Join-Path $ResFull $x) -Force).Length }
        $Free = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($ZipDir)).AvailableFreeSpace
        & $Line 'bytes to package (staging copy) (info):' ('{0:N0}' -f $PackBytes)
        & $Line 'free bytes on the $Zip drive (must be >= 2 x that + 256 MiB):' ('{0:N0}' -f $Free)
        if ($Free -lt 2 * $PackBytes + $MinSpare) { throw 'Not enough free disk space for the staging folder and the zip.' }

        # Fingerprints of what must not change: $Work (above); every other folder next to $Work except $Repo
        # (checked with git); the files directly there; $Original, $Sdk, $Previous, $Stock, $GooSrc and Goo
        # Engine's folder if they are elsewhere. The same set as Step 5, plus $Work itself.
        $Roots = [System.Collections.Generic.List[object]]::new()
        foreach ($d in @(Get-ChildItem -LiteralPath $Base -Directory -Force | Sort-Object Name)) {
            $f = & $Full $d.FullName
            if (-not (& $Same $f $RepoFull) -and -not (& $Same $f $WorkFull)) { $Roots.Add(@($f, $false)) } }
        $Roots.Add(@($Base, $true))
        foreach ($x in @((& $Full $Original), (& $Full $Sdk), (& $Full $Previous), (& $Full $Stock), (& $Full $GooSrc), (& $Full (Split-Path -Parent $Goo)))) {
            $inside = $x.StartsWith($Base + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)
            $dup = @($Roots | Where-Object { -not $_[1] -and ((& $Same $_[0] $x) -or $x.StartsWith($_[0] + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) }).Count
            if (-not $inside -and -not $dup -and (Test-Path -LiteralPath $x -PathType Container)) { $Roots.Add(@($x, $false)) } }
        $Before = @{}; $tf = 0; $tb = [long]0
        'fingerprints before packaging (files, bytes):'
        '    {0,-60} {1,9:N0} {2,17:N0}' -f '$Work', $WorkFp.Files, $WorkFp.Bytes
        foreach ($r in $Roots) {
            $fpr = & $Fp $r[0] $r[1]; $Before[$r[0] + '|' + $r[1]] = $fpr; $tf += $fpr.Files; $tb += $fpr.Bytes
            '    {0,-60} {1,9:N0} {2,17:N0}' -f (& $Hide $(if ($r[1]) { '(files directly in ' + $r[0] + ')' } else { $r[0] })), $fpr.Files, $fpr.Bytes }
        & $Line 'other folders / files / bytes:' ('{0} / {1:N0} / {2:N0}' -f $Roots.Count, $tf, $tb)
        & $Line 'seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))

        $St.ZipFull = $ZipFull; $St.ZipDir = $ZipDir; $St.ZipLeaf = $ZipLeaf; $St.ResFull = $ResFull; $St.WorkFull = $WorkFull
        $St.WorkFp = $WorkFp; $St.Roots = $Roots; $St.Before = $Before; $St.Repo = $Repo
        $St.TopBefore = @(Get-ChildItem -LiteralPath $ZipDir -Force | ForEach-Object Name | Sort-Object)
        $St.Req = $Req; $St.ReqMissing = $ReqMissing; $St.Extra = @($Extra); $St.Stderr = $Stderr
        $St.A9Count = $A9.Count; $St.A9Bad = $A9Bad.Count; $St.EmptyKeys = $nEmpty
        $St.Ready = $true
        'Checks before packaging: PASS'
    } catch {
        $St.Stop = $_.Exception.Message
        ''
        'Step 7: STOP before packaging - ' + (& $Hide $_.Exception.Message)
        'Nothing was written. Change nothing; send me this output.'
    }
    Set-Variable -Name Step7State -Scope 1 -Value $St
}
if ($Step7State -and $Step7State.Ready) {
    ''
    '===== Step 7, part A: the committed section 7 block, verbatim (inside try/catch) ====='
    try {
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
    } catch {
        $Step7State.PartAError = $_.Exception.Message
        ''
        'The committed section 7 block STOPPED: ' + (& $Step7State.Hide $_.Exception.Message)
    }
}
& {
    $ErrorActionPreference = 'Stop'
    $St = $Step7State
    if (-not $St -or -not $St.Ready) { ''; '===== Step 7, part B was not run: the checks before packaging stopped (see above) ====='; return }
    $Hide = $St.Hide; $Line = $St.Line; $Full = $St.Full; $Same = $St.Same; $Sha = $St.Sha; $Fp = $St.Fp
    $P = [System.Collections.Generic.List[string]]::new()   # problems: any one means "send me the output"
    $Hex = { param([byte[]]$b) [Convert]::ToHexString($b).ToLowerInvariant() }

    ''
    '===== Step 7, part B: read-only checks after the committed block ====='
    if ($St.PartAError) { & $Line 'the committed block stopped with:' $St.PartAError; $P.Add('The committed section 7 block stopped with an error.') }
    else { & $Line 'the committed block finished without an error:' 'True' }

    # 1. What is new next to $Zip: exactly the zip and one staging folder
    '--- 1. New and gone items next to $Zip'
    $TopAfter = @(Get-ChildItem -LiteralPath $St.ZipDir -Force | ForEach-Object Name | Sort-Object)
    $new = @($TopAfter | Where-Object { $St.TopBefore -notcontains $_ })
    $gone = @($St.TopBefore | Where-Object { $TopAfter -notcontains $_ })
    $newStage = @($new | Where-Object { $_ -cmatch '^f3a-validation-staging-\d{8}T\d{6}Z-[0-9a-f]{8}$' -and (Test-Path -LiteralPath (Join-Path $St.ZipDir $_) -PathType Container) })
    $zipNew = @($new | Where-Object { $_ -ceq $St.ZipLeaf -and (Test-Path -LiteralPath (Join-Path $St.ZipDir $_) -PathType Leaf) })
    $other = @($new | Where-Object { $newStage -notcontains $_ -and $zipNew -notcontains $_ })
    & $Line 'new staging folder (must be 1):' ("$($newStage.Count) " + ($newStage -join ', '))
    & $Line 'new zip (must be 1):' ("$($zipNew.Count) " + ($zipNew -join ', '))
    & $Line 'other new items, e.g. a partial zip (must be 0):' ("$($other.Count) " + ($other -join ', '))
    & $Line 'items gone (must be 0):' ("$($gone.Count) " + ($gone -join ', '))
    if ($newStage.Count -ne 1) { $P.Add("$($newStage.Count) new staging folders, not 1.") }
    if ($zipNew.Count -ne 1) { $P.Add('The zip was not created.') }
    if ($other.Count) { $P.Add('Other new items next to $Zip: ' + ($other -join ', ') + '. Keep them.') }
    if ($gone.Count) { $P.Add('Gone from next to $Zip: ' + ($gone -join ', ')) }

    # 2. The zip, read back entry by entry
    $Z = [System.Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
    $ZipSha = ''
    if ($zipNew.Count -eq 1) {
        '--- 2. The zip, read back here (independently of the committed block)'
        try {
            Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
            $nDir = 0; $nBack = 0; $nBad = 0; $dupCi = 0
            $ci = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
            $sha256 = [Security.Cryptography.SHA256]::Create()
            $a = [IO.Compression.ZipFile]::OpenRead($St.ZipFull)
            try {
                foreach ($e in $a.Entries) {
                    if ($e.FullName.Contains('\')) { $nBack++ }
                    $n = $e.FullName.Replace('\', '/')
                    if ($n.EndsWith('/')) { $nDir++; continue }
                    if ($n.StartsWith('/') -or $n -match '(^|/)\.\.(/|$)' -or $n -match '^[A-Za-z]:') { $nBad++ }
                    if ($Z.ContainsKey($n)) { $P.Add("Zip entry twice: $n") ; continue }
                    if (-not $ci.Add($n)) { $dupCi++ }
                    $s = $e.Open()
                    try { $Z[$n] = & $Hex ($sha256.ComputeHash($s)) } finally { $s.Dispose() } }
            } finally { $a.Dispose(); $sha256.Dispose() }
            $ZipSha = & $Sha $St.ZipFull
            & $Line 'file entries:' $Z.Count
            & $Line 'folder entries (info):' $nDir
            & $Line 'entry names written with \ (info):' $nBack
            & $Line 'absolute or .. entry names (must be 0):' $nBad
            & $Line 'names differing only in case (must be 0):' $dupCi
            if ($nBad) { $P.Add("$nBad zip entries have absolute or .. names.") }
            if ($dupCi) { $P.Add("$dupCi zip entries differ only in case.") }
            # SHA256SUMS inside the zip: one line per other entry, each hash matching
            if (-not $Z.ContainsKey('SHA256SUMS')) { $P.Add('The zip has no SHA256SUMS.') }
            else {
                $a = [IO.Compression.ZipFile]::OpenRead($St.ZipFull)
                try { $s = $a.GetEntry('SHA256SUMS').Open(); try { $ms = [IO.MemoryStream]::new(); $s.CopyTo($ms) } finally { $s.Dispose() } } finally { $a.Dispose() }
                $text = [Text.UTF8Encoding]::new($false, $true).GetString($ms.ToArray())
                $lines = @($text.TrimEnd("`n") -split "`n")
                $listed = [System.Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal); $badLine = 0
                foreach ($l in $lines) {
                    if ($l -cmatch '^([0-9a-f]{64})  (.+)$' -and -not $listed.ContainsKey($Matches[2])) { $listed[$Matches[2]] = $Matches[1] } else { $badLine++ } }
                $unlisted = @($Z.Keys | Where-Object { $_ -cne 'SHA256SUMS' -and -not $listed.ContainsKey($_) })
                $extraL = @($listed.Keys | Where-Object { -not $Z.ContainsKey($_) })
                $wrong = @($listed.Keys | Where-Object { $Z.ContainsKey($_) -and $Z[$_] -cne $listed[$_] })
                & $Line 'SHA256SUMS lines (must be file entries - 1):' $lines.Count
                & $Line 'SHA256SUMS: malformed or repeated lines (must be 0):' $badLine
                & $Line 'SHA256SUMS: entries not listed / listed, not in zip (0 / 0):' "$($unlisted.Count) / $($extraL.Count)"
                & $Line 'SHA256SUMS: hashes that differ from the entry (must be 0):' $wrong.Count
                if ($text.Contains("`r")) { $P.Add('SHA256SUMS contains carriage returns.') }
                if ($badLine -or $unlisted.Count -or $extraL.Count -or $wrong.Count -or $lines.Count -ne $Z.Count - 1) { $P.Add('The zip does not match its SHA256SUMS: ' + ((@($unlisted) + @($extraL) + @($wrong) | Select-Object -First 5) -join ', ')) } }
        } catch { $P.Add('Reading the zip failed: ' + $_.Exception.Message) }
    }

    # 3. The staging folder: the same files as the zip, byte for byte
    $StageDir = $null
    if ($newStage.Count -eq 1) {
        '--- 3. The staging folder against the zip'
        try {
            $StageDir = Join-Path $St.ZipDir $newStage[0]
            $Staged = [System.Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
            foreach ($f in [IO.Directory]::EnumerateFiles($StageDir, '*', [IO.SearchOption]::AllDirectories)) {
                $Staged[[IO.Path]::GetRelativePath($StageDir, $f).Replace('\', '/')] = & $Sha $f }
            $onlyS = @($Staged.Keys | Where-Object { -not $Z.ContainsKey($_) }); $onlyZ = @($Z.Keys | Where-Object { -not $Staged.ContainsKey($_) })
            $diff = @($Staged.Keys | Where-Object { $Z.ContainsKey($_) -and $Z[$_] -cne $Staged[$_] })
            & $Line 'staged files:' $Staged.Count
            & $Line 'only staged / only in zip / different (0 / 0 / 0):' "$($onlyS.Count) / $($onlyZ.Count) / $($diff.Count)"
            if ($zipNew.Count -eq 1 -and ($onlyS.Count -or $onlyZ.Count -or $diff.Count)) { $P.Add('The staging folder and the zip differ: ' + ((@($onlyS) + @($onlyZ) + @($diff) | Select-Object -First 5) -join ', ')) }
            if ($zipNew.Count -ne 1) { foreach ($k in $Staged.Keys) { $Z[$k] = $Staged[$k] } }   # no zip: check what was staged
        } catch { $P.Add('Reading the staging folder failed: ' + $_.Exception.Message) }
    }

    # 4. Against the results folder: every packaged file an exact copy; contents as worked out before packaging
    if ($Z.Count) {
        '--- 4. Contents against the results folder'
        try {
            $own = @('PACKAGE-STATUS.txt', 'SHA256SUMS')
            $copies = @($Z.Keys | Where-Object { $own -cnotcontains $_ } | Sort-Object -CaseSensitive)
            $noSrc = [System.Collections.Generic.List[string]]::new(); $differ = [System.Collections.Generic.List[string]]::new()
            foreach ($k in $copies) {
                $src = Join-Path $St.ResFull $k.Replace('/', [IO.Path]::DirectorySeparatorChar)
                if (-not (Test-Path -LiteralPath $src -PathType Leaf)) { $noSrc.Add($k) } elseif ((& $Sha $src) -cne $Z[$k]) { $differ.Add($k) } }
            & $Line 'packaged copies of results files:' $copies.Count
            & $Line 'copies with no source / differing from the source (0 / 0):' "$($noSrc.Count) / $($differ.Count)"
            if ($noSrc.Count -or $differ.Count) { $P.Add('Packaged files that are not exact copies of the results: ' + ((@($noSrc) + @($differ) | Select-Object -First 5) -join ', ')) }
            $missReq = @($St.Req | Where-Object { -not $Z.ContainsKey($_) })
            & $Line 'required files in the package (must be 53 of 53):' "$($St.Req.Count - $missReq.Count) of $($St.Req.Count)"
            if ($missReq.Count) { $P.Add("$($missReq.Count) required file(s) not packaged: " + (($missReq | Select-Object -First 5) -join ', ')) }
            $got = @($copies | Where-Object { $St.Req -notcontains $_ })
            $exp = @($St.Extra)
            $notGot = @($exp | Where-Object { $got -cnotcontains $_ }); $notExp = @($got | Where-Object { $exp -cnotcontains $_ })
            & $Line 'additional files packaged / worked out before packaging:' "$($got.Count) / $($exp.Count)"
            & $Line 'worked out, not packaged / packaged, not worked out (0 / 0):' "$($notGot.Count) / $($notExp.Count)"
            if ($notGot.Count) { $P.Add('Files that should have been packaged but were not: ' + (($notGot | Select-Object -First 5) -join ', ')) }
            if ($notExp.Count) { $P.Add('Unexpected files packaged: ' + (($notExp | Select-Object -First 5) -join ', ')) }
            'stderr.txt files packaged (relative path, bytes, identical to the source):'
            foreach ($k in $St.Stderr) {
                $src = Join-Path $St.ResFull $k.Replace('/', [IO.Path]::DirectorySeparatorChar)
                '    {0}  {1:N0}  {2}' -f (& $Hide $k), (Get-Item -LiteralPath $src -Force).Length, ($Z.ContainsKey($k) -and $Z[$k] -ceq (& $Sha $src)) }
            if (-not $St.Stderr.Count) { '    none' }
            & $Line 'A9 checks not passing, so export logs to add (info: 0):' $St.A9Bad
        } catch { $P.Add('Comparing with the results folder failed: ' + $_.Exception.Message) }

        # PACKAGE-STATUS.txt, as written by the committed block
        '--- 5. PACKAGE-STATUS.txt'
        try {
            $ps = if ($StageDir -and (Test-Path -LiteralPath (Join-Path $StageDir 'PACKAGE-STATUS.txt'))) { Join-Path $StageDir 'PACKAGE-STATUS.txt' } else { $null }
            if (-not $ps) { $P.Add('No PACKAGE-STATUS.txt.') }
            else {
                $pt = [IO.File]::ReadAllText($ps, [Text.UTF8Encoding]::new($false, $true))
                $pl = @($pt.TrimEnd("`n") -split "`n")
                foreach ($l in $pl) { '    | ' + (& $Hide $l) }
                if (-not ($pl -ccontains 'Status: COMPLETE')) { $P.Add('PACKAGE-STATUS.txt does not say Status: COMPLETE.') }
                if (-not ($pl -ccontains 'Required files: 53 expected, 53 present, 0 missing')) { $P.Add('PACKAGE-STATUS.txt does not list 53 of 53 required files.') }
                $i = [array]::IndexOf($pl, 'Notes:')
                $notes = if ($i -ge 0) { @($pl[($i + 1)..($pl.Count - 1)] | Where-Object { $_ -cne '  none' } | ForEach-Object { $_.Trim() }) } else { @() }
                $emptyNote = 'results.json could not be read: The provided JSON includes a property whose name is an empty string, this is only supported using the -AsHashTable switch.'
                $known = @($notes | Where-Object { $_ -ceq $emptyNote })
                $unknown = @($notes | Where-Object { $_ -cne $emptyNote })
                & $Line 'notes: the known empty-string-key note / other notes:' "$($known.Count) / $($unknown.Count)"
                if ($unknown.Count) { $P.Add('Unexpected notes in PACKAGE-STATUS.txt: ' + ($unknown -join ' | ')) }
                if ($St.EmptyKeys -gt 0 -and $known.Count -ne 1) { $P.Add('results.json has empty-string keys but the expected note is missing.') }
                if ($St.EmptyKeys -eq 0 -and $known.Count) { $P.Add('The empty-string-key note appeared, but results.json has no empty-string keys.') }
                if ($known.Count) {
                    '    The known note: section 7 reads results.json without -AsHashtable, which fails on the empty-string key'
                    '    (as in Step 6). Its search for A9 export logs was skipped. The -AsHashtable read above found ' + $St.A9Bad
                    '    A9 checks not passing, so ' + $(if ($St.A9Bad) { 'export logs ARE missing from the package.' } else { 'no export log was left out.' })
                    if ($St.A9Bad) { $P.Add("$($St.A9Bad) A9 checks did not pass and their export logs were not packaged.") } } }
        } catch { $P.Add('Reading PACKAGE-STATUS.txt failed: ' + $_.Exception.Message) }

        # Information only: whether packaged files contain your Windows profile path or account name (counts only)
        if ($StageDir) {
            try {
                $prof = @(); if ($env:USERPROFILE) { $prof = @($env:USERPROFILE, $env:USERPROFILE.Replace('\', '\\'), $env:USERPROFILE.Replace('\', '/')) | Select-Object -Unique }
                $uname = if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $env:USERNAME } else { '' }
                $hitP = 0; $hitU = 0
                foreach ($f in [IO.Directory]::EnumerateFiles($StageDir, '*', [IO.SearchOption]::AllDirectories)) {
                    $t = [Text.Encoding]::UTF8.GetString([IO.File]::ReadAllBytes($f)) -ireplace 'ovrtek', ''
                    if (@($prof | Where-Object { $t.IndexOf($_, [StringComparison]::OrdinalIgnoreCase) -ge 0 }).Count) { $hitP++ }
                    if ($uname -and $t.IndexOf($uname, [StringComparison]::OrdinalIgnoreCase) -ge 0) { $hitU++ } }
                & $Line 'packaged files containing your profile path (info):' $hitP
                & $Line 'packaged files containing your account name (info):' $hitU
            } catch { & $Line 'profile-path count (info) failed:' $_.Exception.Message }
        }
    }

    # 6. Nothing else changed
    '--- 6. Nothing else changed'
    try {
        $clock = [Diagnostics.Stopwatch]::StartNew(); $moved = [System.Collections.Generic.List[string]]::new()
        $wa = & $Fp $St.WorkFull $false
        $wsame = $wa.Files -eq $St.WorkFp.Files -and $wa.Bytes -eq $St.WorkFp.Bytes -and (($wa.Rows -join "`n") -ceq ($St.WorkFp.Rows -join "`n"))
        & $Line '$Work unchanged (files, sizes, times):' $wsame
        if (-not $wsame) { $moved.Add('$Work') }
        foreach ($r in $St.Roots) {
            $b = $St.Before[$r[0] + '|' + $r[1]]
            $a = if (Test-Path -LiteralPath $r[0]) { & $Fp $r[0] $r[1] } else { [pscustomobject]@{ Files = 0; Bytes = 0; Rows = [System.Collections.Generic.List[string]]::new() } }
            $aRows = @($a.Rows)
            if ($r[1]) { $aRows = @($aRows | Where-Object { $St.TopBefore -contains (($_ -split "`t")[0].TrimStart('\', '/')) }) }   # new files there: section 1
            if ((($aRows -join "`n") -cne ($b.Rows -join "`n"))) {
                $label = $(if ($r[1]) { '(files directly in ' + $r[0] + ')' } else { $r[0] })
                $setB = [System.Collections.Generic.HashSet[string]]::new([string[]]$b.Rows, [StringComparer]::Ordinal)
                $setA = [System.Collections.Generic.HashSet[string]]::new([string[]]$aRows, [StringComparer]::Ordinal)
                $now = @($aRows | Where-Object { -not $setB.Contains($_) }); $was = @($b.Rows | Where-Object { -not $setA.Contains($_) })
                $moved.Add($label)
                '    changed: {0} ({1} new or changed, {2} gone or changed)' -f (& $Hide $label), $now.Count, $was.Count
                $now | Select-Object -First 5 | ForEach-Object { '      now:    ' + (& $Hide (($_ -split "`t")[0])) }
                $was | Select-Object -First 5 | ForEach-Object { '      before: ' + (& $Hide (($_ -split "`t")[0])) } } }
        & $Line 'other fingerprinted folders unchanged:' "$($St.Roots.Count - @($moved | Where-Object { $_ -ne '$Work' }).Count) of $($St.Roots.Count)"
        if ($moved.Count) { $P.Add('Changed: ' + ($moved -join '; ')) }
        $branch = (@(& git -C $St.Repo --no-optional-locks branch --show-current 2>$null) -join '').Trim()
        $head = (@(& git -C $St.Repo --no-optional-locks rev-parse HEAD 2>$null) -join '').Trim()
        $stl = @(& git -C $St.Repo --no-optional-locks status --porcelain 2>$null)
        $ok = $branch -eq 'main' -and $head -eq $St.Baseline -and $stl.Count -eq 0
        & $Line 'checkout still clean, on main at b7584c2:' $ok
        if (-not $ok) { $P.Add("The checkout changed: '$branch' $head, $($stl.Count) changed path(s).") }
        $ign = (@(& git -C $St.Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        & $Line 'checkout ignored paths unchanged:' ($ign -ceq $St.IgnBefore)
        if ($ign -cne $St.IgnBefore) { $P.Add('The checkout''s ignored paths changed.') }
        $ri = & $Sha $St.RepoIndex
        & $Line 'checkout .git\index unchanged:' ($ri -ceq $St.RepoIndexHash)
        if ($ri -cne $St.RepoIndexHash) { $P.Add('The checkout''s .git\index changed.') }
        $si = if (Test-Path -LiteralPath $St.SdkIndex -PathType Leaf) { & $Sha $St.SdkIndex } else { '' }
        & $Line 'new SDK .git\index unchanged:' ($si -ceq $St.SdkIndexHash)
        if ($si -cne $St.SdkIndexHash) { $P.Add('The new SDK''s .git\index changed.') }
        & $Line 'seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))
    } catch { $P.Add('The after-packaging fingerprints failed: ' + $_.Exception.Message) }

    ''
    if ($P.Count -eq 0) {
        'Step 7: PACKAGED - the zip matches its SHA256SUMS, the staging folder and the results; nothing else changed'
        & $Line 'Zip:' $St.ZipFull
        & $Line 'Bytes:' ('{0:N0}' -f (Get-Item -LiteralPath $St.ZipFull).Length)
        & $Line 'SHA-256:' $ZipSha
        & $Line 'Staging folder (kept):' $StageDir
    } else {
        "Step 7: $($P.Count) PROBLEM(S) FOUND"
        $P | ForEach-Object { ' - ' + (& $Hide $_) }
        'Keep everything as it is: do not delete, move, rename, repair or rerun anything. Send me this output.' }
}
