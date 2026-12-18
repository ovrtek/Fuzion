# D-12 evidence preservation, step W1: check the Stage 0b and Stage 0c evidence
# folders against their manifests, then make one zip of each.
# Reads only:  C:\Fuzion\D12Diag\stage0b (10 files) and C:\Fuzion\D12Diag\stage0c (17 files).
# Writes exactly two new files, outside both folders:
#   C:\Fuzion\D12Diag\d12-stage0b-evidence.zip
#   C:\Fuzion\D12Diag\d12-stage0c-evidence.zip
# Changes, moves and deletes nothing. Runs no Blender or Krom.
# Stops before writing anything if a check fails, if either zip path already
# exists, or if a Blender or Krom process is running. Each zip is opened with
# FileMode.CreateNew, so an existing file can never be overwritten.
& {
$ErrorActionPreference = 'Stop'

# ---------- reviewed constants (begin) ----------
$W1Base = 'C:\Fuzion\D12Diag'
# Each file: bytes, SHA-256. The SHA-256 values are the entries of the folder's
# own SHA256SUMS, as uploaded after each stage's step 5 and reviewed; for
# SHA256SUMS itself, the SHA-256 of that reviewed copy. Sizes: Stage 0c step 5's
# evidence-files.csv for the 23 files it checked on Windows; for Stage 0c's four
# step 5 outputs, the reviewed uploaded copies.
$W1Sets = @(
    [pscustomobject]@{
        Folder = 'stage0b'
        Zip    = 'd12-stage0b-evidence.zip'
        Files  = [ordered]@{
            'SHA256SUMS'             = 765, '114038572b2e2225dedb06ce6af43c71e4bfbe0cdd42202428f73958e25730e2'
            'after-fingerprint.csv'  = 202, '20db86cff55cf3482f9db50aa4a4066cbf87b8983bfc478c2318a0817b987563'
            'before-fingerprint.csv' = 159, '8910e82e858d1a7d7fa9ca16221b25664e39496e4dde533acc6603a11adc7548'
            'log-files-after.csv'    = 2136, 'a677f59dd37c37791e1811f620fad2bf094ffb5574c54f7c0377081cd71bbf1a'
            'log-files-before.csv'   = 2541, '0c2a647846373cc8f2265489fbca64ec32f4cc8affdcf7ce469a008cf6ecaf9e'
            'stage0-csvs.csv'        = 565, '388ad33b914eac88289b1cc4e8d8f411ef232b6dd14cfc4c3374674201b559a0'
            'step3-counts.csv'       = 2493, '25079d8046f94f1174bc14d2212df832cd7403ba0d51ec00133743f408a7c8be'
            'step3-lines.csv'        = 54679, '8a3c17dad27c42cb37464529921dd0d63439b62abf9350aa2053b5d243f96e6a'
            'step4-dumps.csv'        = 14389, '1765b0c0542114d60019ecbf8ec497977a40f8d33da073523e13ad77e6fb6348'
            'step4-landmarks.csv'    = 987, '21110549dca6a101ad53d9ca6c85ae0f84c296c2652d4b9e8460fda04d247cb4'
        }
    }
    [pscustomobject]@{
        Folder = 'stage0c'
        Zip    = 'd12-stage0c-evidence.zip'
        Files  = [ordered]@{
            'SHA256SUMS'              = 1376, 'f60a29b335e665c079576f5689949a668a5b2bfc1db8acb6c1a2322c15fdde69'
            'after-fingerprints.csv'  = 1021, 'cef8654e8fc050f51f4ff6d800ed00cd999e5106e7462f2ee229b8558317b679'
            'before-fingerprints.csv' = 958, '01c3708906f1785e13ab4980a208ba72718eed1a1a8ff3bbb8debe70430fdbb7'
            'evidence-files.csv'      = 6256, '38c1adf5fccc00cc830fb9ed843aa9b87f74ff70f1ea734c7e6d87ce50b02c27'
            'log-files-after.csv'     = 669217, '35625a84639639431a023cd1aa160e33abe0a8368cfa0b328bc4e404fa8f5c53'
            'log-files-before.csv'    = 646619, '3c63405dee458710c739cd3eb01050409857e79b19a8c602831a64e86234495c'
            'step3-anomalies.csv'     = 5373, '3959c4222f0d21f93d9f951a4849e562f36ac49f8d1cf49efe4cee8066bf7997'
            'step3-logs.csv'          = 767944, '266ec5434f017c7ed76f5e09188cf9f7fadc75892eac8f3a4a8f068d920cb046'
            'step3-types.csv'         = 451, '85e6ae36c687e6900a28c13050b5780de6e7732c780a2f199106159a188803e5'
            'step4-context.csv'       = 762632, 'eb205aec27d86910028b2ddc8bc2a85e3aef1c083ae8d3f99d9095358543e45b'
            'step4-materials.csv'     = 10571, 'a3517d92fc2127e0b8c25abec43854f4e85e4a5d83463189e2c90b19a172384a'
            'step4-pair-lines.csv'    = 689782, '7663ab015517b08ea5c7150685942c182bb263a207ddf4b47e666f48a3b7fca9'
            'step4-pair-shapes.csv'   = 175597, '35275c716b113484c2e093f4468fe59347b162c54dc4d731a29aae96b691a8a0'
            'step4-pairs.csv'         = 269404, 'ade83c96544dc1c8e83d1338961048b3e4070fbff5bb278dde05c498f5bc28fc'
            'step4-render-events.csv' = 127414, 'eda1360be2db35263fceafc88bb4d92475cec11abf83948e657b22faacf277fd'
            'step4-render-shapes.csv' = 142835, 'a7ec4b70b23eb274e6012c02efa60c92109c8cdc63edf0bbd49476df8e11c207'
            'step4-render.csv'        = 548244, 'd85bba056f8671c0fcbcbc2c9a463f810a1d6209479b1c9d3c3bc7f90dbbacb5'
        }
    }
)
# ---------- reviewed constants (end) ----------

$W1Problems = [System.Collections.Generic.List[string]]::new()
$W1Made = [System.Collections.Generic.List[string]]::new()

function W1Sha([string]$Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function W1Snap([string]$Dir) {
    foreach ($i in @(Get-ChildItem -LiteralPath $Dir -Force -Recurse)) {
        $link = [bool]($i.Attributes -band [System.IO.FileAttributes]::ReparsePoint)
        $kind = if ($link) { 'link' } elseif ($i.PSIsContainer) { 'folder' } else { 'file' }
        [pscustomobject]@{
            Name         = $i.FullName.Substring($Dir.Length).TrimStart('\', '/')
            Kind         = $kind
            Bytes        = if ($kind -eq 'file') { $i.Length } else { 0 }
            LastWriteUtc = $i.LastWriteTimeUtc.ToString('o')
            CreationUtc  = $i.CreationTimeUtc.ToString('o')
            Attributes   = [string]$i.Attributes
            SHA256       = if ($kind -eq 'file') { W1Sha $i.FullName } else { '' }
        }
    }
}
function W1Key($Row) {
    '{0}|{1}|{2}|{3}|{4}|{5}|{6}' -f $Row.Name, $Row.Kind, $Row.Bytes, $Row.LastWriteUtc, $Row.CreationUtc, $Row.Attributes, $Row.SHA256
}
function W1Fp($Snap) {
    $f = @($Snap | Where-Object Kind -eq 'file')
    $newest = if ($f.Count) { ($f | Sort-Object LastWriteUtc | Select-Object -Last 1).LastWriteUtc } else { '-' }
    '{0} files, {1} bytes, {2} other items, newest {3}' -f $f.Count, ($f | Measure-Object Bytes -Sum).Sum, (@($Snap).Count - $f.Count), $newest
}
function W1Running {
    @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
}
function W1Sorted($Names) {
    $a = [string[]]@($Names)
    [Array]::Sort($a, [System.StringComparer]::Ordinal)
    , $a
}

try {
    # ---- A. Preflight (reads only) ----
    ''
    'A. Preflight'
    $W1Ps = $PSVersionTable.PSVersion
    "  PowerShell: $W1Ps ($($PSVersionTable.PSEdition))"
    $W1Self = $MyInvocation.MyCommand.ScriptBlock.ToString().Replace("`r", '')
    $W1SelfSha = [System.BitConverter]::ToString([System.Security.Cryptography.SHA256]::Create().ComputeHash([System.Text.UTF8Encoding]::new($false).GetBytes($W1Self))).Replace('-', '').ToLowerInvariant()
    "  code inside the outer braces, CR removed: $($W1Self.Length) characters, SHA-256 $W1SelfSha"
    if ($W1Ps.Major -lt 7) { $W1Problems.Add("PowerShell $W1Ps is not version 7 or later") }
    $W1Proc = W1Running
    "  Blender/Krom processes: $W1Proc"
    if ($W1Proc -ne 0) { $W1Problems.Add("$W1Proc Blender/Krom process(es) running") }
    $W1BaseOk = Test-Path -LiteralPath $W1Base -PathType Container
    "  $W1Base exists: $W1BaseOk"
    if (-not $W1BaseOk) { $W1Problems.Add("$W1Base not found") }
    foreach ($set in $W1Sets) {
        $dir = Join-Path $W1Base $set.Folder
        $zip = Join-Path $W1Base $set.Zip
        $dirOk = Test-Path -LiteralPath $dir -PathType Container
        $zipThere = Test-Path -LiteralPath $zip
        "  $($set.Folder) folder exists: $dirOk; $($set.Zip) already exists: $zipThere"
        if (-not $dirOk) { $W1Problems.Add("$dir not found") }
        if ($zipThere) { $W1Problems.Add("$zip already exists; nothing will be overwritten") }
    }
    if ($W1BaseOk) {
        $W1Free = [System.IO.DriveInfo]::new([System.IO.Path]::GetPathRoot($W1Base)).AvailableFreeSpace
        "  free space on the drive: {0:N0} MB" -f ($W1Free / 1MB)
        if ($W1Free -lt 64MB) { $W1Problems.Add('less than 64 MB free on the drive') }
    }
    "  reviewed constants: " + (($W1Sets | ForEach-Object { "$($_.Folder) $($_.Files.Count) files, $(($_.Files.Values | ForEach-Object { $_[0] } | Measure-Object -Sum).Sum) bytes" }) -join '; ')
    if ($W1Problems.Count) { throw 'W1STOP' }
    $W1TopBefore = W1Sorted (Get-ChildItem -LiteralPath $W1Base -Force | ForEach-Object Name)
    "  items directly in ${W1Base}: $($W1TopBefore.Count)"

    # ---- B. Evidence folders against the reviewed constants and their SHA256SUMS ----
    ''
    'B. Evidence folders'
    $W1Before = @{}
    foreach ($set in $W1Sets) {
        $dir = Join-Path $W1Base $set.Folder
        $snap = @(W1Snap $dir)
        $W1Before[$set.Folder] = $snap
        "  $($set.Folder): $(W1Fp $snap)"
        foreach ($x in @($snap | Where-Object Kind -ne 'file')) {
            $W1Problems.Add("$($set.Folder): unexpected $($x.Kind) '$($x.Name)'")
        }
        $files = @($snap | Where-Object Kind -eq 'file')
        $names = @($files | ForEach-Object Name)
        foreach ($n in $set.Files.Keys) {
            if ($names -cnotcontains $n) { $W1Problems.Add("$($set.Folder): missing file '$n'") }
        }
        foreach ($n in $names) {
            if (@($set.Files.Keys) -cnotcontains $n) { $W1Problems.Add("$($set.Folder): unexpected file '$n'") }
        }
        # The folder's own manifest: LF lines "<sha256>  <name>", one per file except itself.
        $manifest = @{}
        $manPath = Join-Path $dir 'SHA256SUMS'
        if (Test-Path -LiteralPath $manPath -PathType Leaf) {
            $text = [System.IO.File]::ReadAllText($manPath, [System.Text.UTF8Encoding]::new($false, $true))
            if ($text.Contains("`r")) { $W1Problems.Add("$($set.Folder): SHA256SUMS contains CR characters") }
            if (-not $text.EndsWith("`n")) { $W1Problems.Add("$($set.Folder): SHA256SUMS does not end with LF") }
            foreach ($line in @($text.TrimEnd("`n").Split("`n"))) {
                if ($line -cmatch '^([0-9a-f]{64})  ([^\\/\s]+)$') {
                    if ($manifest.ContainsKey($Matches[2])) { $W1Problems.Add("$($set.Folder): SHA256SUMS lists '$($Matches[2])' twice") }
                    $manifest[$Matches[2]] = $Matches[1]
                } else { $W1Problems.Add("$($set.Folder): SHA256SUMS line not in the expected form: '$line'") }
            }
            foreach ($n in $manifest.Keys) {
                if (@($set.Files.Keys) -cnotcontains $n -or $n -ceq 'SHA256SUMS') { $W1Problems.Add("$($set.Folder): SHA256SUMS lists unexpected '$n'") }
            }
        }
        $rows = foreach ($n in (W1Sorted $set.Files.Keys)) {
            $want = $set.Files[$n]
            $f = @($files | Where-Object { $_.Name -ceq $n })
            $inMan = if ($n -ceq 'SHA256SUMS') { 'itself' } elseif ($manifest.ContainsKey($n)) { [string]($manifest[$n] -ceq $want[1]) } else { 'MISSING' }
            if ($inMan -notin 'itself', 'True') { $W1Problems.Add("$($set.Folder): SHA256SUMS entry for '$n': $inMan") }
            $sizeOk = $f.Count -eq 1 -and $f[0].Bytes -eq $want[0]
            $shaOk  = $f.Count -eq 1 -and $f[0].SHA256 -ceq $want[1]
            if ($f.Count -eq 1 -and -not $sizeOk) { $W1Problems.Add("$($set.Folder): '$n' is $($f[0].Bytes) bytes, expected $($want[0])") }
            if ($f.Count -eq 1 -and -not $shaOk) { $W1Problems.Add("$($set.Folder): '$n' SHA-256 $($f[0].SHA256), expected $($want[1])") }
            [pscustomobject]@{ File = $n; Bytes = if ($f.Count -eq 1) { $f[0].Bytes } else { '-' }; SizeOk = $sizeOk; ShaOk = $shaOk; ManifestEntryOk = $inMan; SHA256 = if ($f.Count -eq 1) { $f[0].SHA256 } else { '-' } }
        }
        $rows | Format-Table File, Bytes, SizeOk, ShaOk, ManifestEntryOk, SHA256 -AutoSize | Out-String -Width 220
        "  $($set.Folder): files with size and SHA-256 as expected: $(@($rows | Where-Object { $_.SizeOk -and $_.ShaOk }).Count) of $($set.Files.Count)"
    }
    if ($W1Problems.Count) { throw 'W1STOP' }

    # ---- C. Make the two zips (the only writes) ----
    ''
    'C. Making the zips'
    Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
    foreach ($set in $W1Sets) {
        $dir = Join-Path $W1Base $set.Folder
        $zip = Join-Path $W1Base $set.Zip
        if (Test-Path -LiteralPath $zip) { $W1Problems.Add("$zip appeared during the run; nothing will be overwritten"); throw 'W1STOP' }
        $fs = [System.IO.FileStream]::new($zip, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
        $W1Made.Add($zip)
        try {
            $za = [System.IO.Compression.ZipArchive]::new($fs, [System.IO.Compression.ZipArchiveMode]::Create, $false)
            try {
                foreach ($n in (W1Sorted $set.Files.Keys)) {
                    [void][System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($za, (Join-Path $dir $n), $n, [System.IO.Compression.CompressionLevel]::Optimal)
                }
            } finally { $za.Dispose() }
        } finally { $fs.Dispose() }
        "  written: $zip"
    }

    # ---- D. Check each zip's inventory against the reviewed constants ----
    ''
    'D. Zip inventories'
    $W1Zips = foreach ($set in $W1Sets) {
        $zip = Join-Path $W1Base $set.Zip
        $za = [System.IO.Compression.ZipFile]::OpenRead($zip)
        try {
            $entries = @($za.Entries)
            $seen = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::Ordinal)
            $good = 0
            foreach ($e in $entries) {
                $n = $e.FullName
                if (-not $seen.Add($n)) { $W1Problems.Add("$($set.Zip): entry '$n' appears twice"); continue }
                if (-not $set.Files.Contains($n)) { $W1Problems.Add("$($set.Zip): unexpected entry '$n'"); continue }
                $st = $e.Open()
                try { $sha = [System.Security.Cryptography.SHA256]::Create(); $h = [System.BitConverter]::ToString($sha.ComputeHash($st)).Replace('-', '').ToLowerInvariant() }
                finally { $st.Dispose() }
                $want = $set.Files[$n]
                if ($e.Length -ne $want[0]) { $W1Problems.Add("$($set.Zip): entry '$n' is $($e.Length) bytes, expected $($want[0])") }
                elseif ($h -cne $want[1]) { $W1Problems.Add("$($set.Zip): entry '$n' SHA-256 $h, expected $($want[1])") }
                else { $good++ }
            }
            foreach ($n in $set.Files.Keys) { if (-not $seen.Contains($n)) { $W1Problems.Add("$($set.Zip): missing entry '$n'") } }
            $za.Dispose(); $za = $null
            $zi = Get-Item -LiteralPath $zip
            [pscustomobject]@{ Zip = $set.Zip; Entries = $entries.Count; EntriesMatching = $good; Expected = $set.Files.Count; Bytes = $zi.Length; SHA256 = W1Sha $zip }
        } finally { if ($za) { $za.Dispose() } }
    }
    $W1Zips | Format-Table Zip, Entries, EntriesMatching, Expected, Bytes, SHA256 -AutoSize | Out-String -Width 220

    # ---- E. After-state: the evidence folders and C:\Fuzion\D12Diag ----
    ''
    'E. After-state'
    foreach ($set in $W1Sets) {
        $snap = @(W1Snap (Join-Path $W1Base $set.Folder))
        $before = @($W1Before[$set.Folder] | ForEach-Object { W1Key $_ })
        $after  = @($snap | ForEach-Object { W1Key $_ })
        $same = ($before.Count -eq $after.Count) -and (@(Compare-Object $before $after -CaseSensitive).Count -eq 0)
        "  $($set.Folder): $(W1Fp $snap); every item identical to before (name, size, times, attributes, SHA-256): $same"
        if (-not $same) {
            $W1Problems.Add("$($set.Folder) changed during the run")
            Compare-Object $before $after -CaseSensitive | ForEach-Object { "    $($_.SideIndicator) $($_.InputObject)" }
        }
    }
    $W1TopAfter = W1Sorted (Get-ChildItem -LiteralPath $W1Base -Force | ForEach-Object Name)
    $W1Added   = @($W1TopAfter | Where-Object { $W1TopBefore -cnotcontains $_ })
    $W1Removed = @($W1TopBefore | Where-Object { $W1TopAfter -cnotcontains $_ })
    "  new items directly in ${W1Base}: $($W1Added -join ', '); removed: $(if ($W1Removed.Count) { $W1Removed -join ', ' } else { 'none' })"
    $W1WantAdded = W1Sorted ($W1Sets | ForEach-Object Zip)
    if (((W1Sorted $W1Added) -join '|') -cne ($W1WantAdded -join '|') -or $W1Removed.Count) {
        $W1Problems.Add("${W1Base}: items added or removed other than the two zips")
    }
    $W1Proc = W1Running
    "  Blender/Krom processes: $W1Proc"
    if ($W1Proc -ne 0) { $W1Problems.Add("$W1Proc Blender/Krom process(es) running at the end") }
} catch {
    if ($_.Exception.Message -ne 'W1STOP') {
        $W1Problems.Add("unexpected error at line $($_.InvocationInfo.ScriptLineNumber): $($_.Exception.Message)")
    }
}

''
foreach ($p in $W1Problems) { "STOP: $p" }
if ($W1Problems.Count -eq 0) {
    'Step W1: PASS. Upload the two zips:'
    foreach ($set in $W1Sets) { '  ' + (Join-Path $W1Base $set.Zip) }
} else {
    "Step W1: STOP, $($W1Problems.Count) problem(s) above. Delete nothing; send the output."
    if ($W1Made.Count) { 'Zip files this run created (left in place): ' + ($W1Made -join ', ') }
    else { 'This run created no files.' }
}
}
