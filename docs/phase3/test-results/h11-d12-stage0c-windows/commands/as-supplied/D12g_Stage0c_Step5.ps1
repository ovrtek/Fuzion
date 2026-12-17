# D-12g Stage 0c, step 5 (last step): final integrity check and evidence inventory.
# Reads only, then writes four new files to C:\Fuzion\D12Diag\stage0c:
#   log-files-after.csv     each of the 2,257 logs now: every column of step 2's record
#                           (size, last write time, SHA-256, lines, line endings,
#                           encoding) computed again and compared with step 2
#   evidence-files.csv      Stage 0's five CSVs, Stage 0b's ten files and the thirteen
#                           Stage 0c files from steps 2-4, against the reviewed copies
#                           (step 2's two files were not uploaded: sizes as reported)
#   after-fingerprints.csv  the seven results folders now, against step 2 and Stage 0
#   SHA256SUMS              SHA-256 of every other file in stage0c, in sha256sum format
# If stage0c does not hold exactly the thirteen files from steps 2-4, the step stops
# before writing anything. Any other failed check is printed as a STOP line; the four
# records are still written, so the state found is kept.
& {
$ErrorActionPreference = 'Stop'
$C0Base    = 'C:\Fuzion'
$C0Stage0  = Join-Path $C0Base 'D12Diag\stage0'
$C0Stage0b = Join-Path $C0Base 'D12Diag\stage0b'
$C0Out     = Join-Path $C0Base 'D12Diag\stage0c'
$C0Folders = 'TestResults-si-2b-r2', 'TestResults-si-2b', 'TestResults-si-2a-r2', 'TestResults-si-2a',
             'TestResults-c20-0016b', 'TestResults-c20-0016', 'TestResults-toon'
$C0Sdks    = 'fuzion', 'stock', 'previous'
$C0ExpectLogs = 2257
$C0New     = 'log-files-after.csv', 'evidence-files.csv', 'after-fingerprints.csv', 'SHA256SUMS'
# The thirteen files steps 2-4 wrote: SHA-256 of the copy reviewed, or for
# step 2's two files (not uploaded) the size you reported.
$C0Have = [ordered]@{
    'before-fingerprints.csv' = 'step 2, size reported', '', 958
    'log-files-before.csv'    = 'step 2, size reported', '', 646619
    'step3-anomalies.csv'     = 'step 3 review copy', '3959c4222f0d21f93d9f951a4849e562f36ac49f8d1cf49efe4cee8066bf7997', ''
    'step3-logs.csv'          = 'step 3 review copy', '266ec5434f017c7ed76f5e09188cf9f7fadc75892eac8f3a4a8f068d920cb046', ''
    'step3-types.csv'         = 'step 3 review copy', '85e6ae36c687e6900a28c13050b5780de6e7732c780a2f199106159a188803e5', ''
    'step4-context.csv'       = 'step 4 review copy', 'eb205aec27d86910028b2ddc8bc2a85e3aef1c083ae8d3f99d9095358543e45b', ''
    'step4-materials.csv'     = 'step 4 review copy', 'a3517d92fc2127e0b8c25abec43854f4e85e4a5d83463189e2c90b19a172384a', ''
    'step4-pair-lines.csv'    = 'step 4 review copy', '7663ab015517b08ea5c7150685942c182bb263a207ddf4b47e666f48a3b7fca9', ''
    'step4-pair-shapes.csv'   = 'step 4 review copy', '35275c716b113484c2e093f4468fe59347b162c54dc4d731a29aae96b691a8a0', ''
    'step4-pairs.csv'         = 'step 4 review copy', 'ade83c96544dc1c8e83d1338961048b3e4070fbff5bb278dde05c498f5bc28fc', ''
    'step4-render-events.csv' = 'step 4 review copy', 'eda1360be2db35263fceafc88bb4d92475cec11abf83948e657b22faacf277fd', ''
    'step4-render-shapes.csv' = 'step 4 review copy', 'a7ec4b70b23eb274e6012c02efa60c92109c8cdc63edf0bbd49476df8e11c207', ''
    'step4-render.csv'        = 'step 4 review copy', 'd85bba056f8671c0fcbcbc2c9a463f810a1d6209479b1c9d3c3bc7f90dbbacb5', ''
}
# Stage 0's five CSVs as archived in the repository
# (docs/phase3/test-results/h11-d12-stage0-windows/SHA256SUMS).
$C0Stage0Sums = [ordered]@{
    'before-fingerprints.csv' = 'a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6'
    'after-fingerprints.csv'  = 'a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6'
    'folder-summary.csv'      = 'f3b6726f2399245dbb1fbc27ccc440fdfae27bb25490619e86a0e9090dbcd298'
    'log-audit.csv'           = 'd2eb5f2da071721cc0b9d8e3eea035ee88a152fbf155aee453f67da82cc10a97'
    'post-report-lines.csv'   = '1e1f24d1acf547918a0df2069ba69d0328024c738317137359c6e4eb09aa6455'
}
# Stage 0b's SHA256SUMS, as uploaded after its step 5.
$C0Stage0bSums = '114038572b2e2225dedb06ce6af43c71e4bfbe0cdd42202428f73958e25730e2'
# Step 2's columns, in order.
$C0Cols = 'Folder', 'SDK', 'Phase', 'RelativePath', 'Bytes', 'Lines', 'CRLF', 'LoneLF', 'LoneCR',
          'ValidUTF8', 'BOM', 'EndsWithLF', 'LastWriteTimeUtc', 'SHA256'
function Get-D12Fingerprint($Path) {
    $files = @(Get-ChildItem -LiteralPath $Path -Recurse -File -Force -ErrorAction Stop)
    if ($files.Count -eq 0) { throw "No files found: $Path" }
    $newest = ($files | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $files.Count, ($files | Measure-Object Length -Sum).Sum, $newest
}
function Sha([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
function Names($a) { $x = [string[]]@($a); [Array]::Sort($x, [StringComparer]::Ordinal); $x -join ' | ' }
function CountOf([string]$t, [string]$s) { ($t.Length - $t.Replace($s, '').Length) / $s.Length }
function Rows([string]$p) { if ($p.EndsWith('.csv', [StringComparison]::Ordinal)) { @(Import-Csv -LiteralPath $p).Count } else { '' } }

# Preconditions. Nothing is written unless all hold.
foreach ($f in $C0New) {
    if (Test-Path -LiteralPath (Join-Path $C0Out $f)) { throw "STOP: $f already exists in stage0c. Do not delete it; report this." }
}
$C0Items = @(Get-ChildItem -LiteralPath $C0Out -Force)
if (@($C0Items | Where-Object PSIsContainer).Count -ne 0 -or (Names $C0Items.Name) -cne (Names $C0Have.Keys)) {
    throw "STOP: stage0c does not hold exactly the thirteen files from steps 2-4. Found: $(Names $C0Items.Name)"
}
$C0Before = @(Import-Csv -LiteralPath (Join-Path $C0Out 'log-files-before.csv'))
if ($C0Before.Count -ne $C0ExpectLogs) { throw "STOP: log-files-before.csv has $($C0Before.Count) rows, not $C0ExpectLogs." }
if (($C0Before[0].PSObject.Properties.Name -join '|') -cne ($C0Cols -join '|')) { throw "STOP: log-files-before.csv does not have step 2's columns." }
$C0FpBefore = @(Import-Csv -LiteralPath (Join-Path $C0Out 'before-fingerprints.csv'))
$C0Fp0 = @(Import-Csv -LiteralPath (Join-Path $C0Stage0 'after-fingerprints.csv'))

$C0Problems = [Collections.Generic.List[string]]::new()
$C0Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
if ($C0Running -ne 0) { $C0Problems.Add("Blender or Krom is running ($C0Running processes).") }
$C0Clock = [Diagnostics.Stopwatch]::StartNew()

# A. The logs, found and read as step 2 found and read them, against step 2's record.
$C0ByPath = [Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
foreach ($r in $C0Before) { $C0ByPath[$r.RelativePath] = $r }
$C0Seen = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$C0Strict = [Text.UTF8Encoding]::new($false, $true)
$C0After = [Collections.Generic.List[object]]::new()
foreach ($folder in $C0Folders) {
    foreach ($sdk in $C0Sdks) {
        $dir = Join-Path (Join-Path (Join-Path $C0Base $folder) 'goo-4.4.3-Goo-Engine') $sdk
        if (-not (Test-Path -LiteralPath $dir -PathType Container)) { $C0Problems.Add("Missing folder: $folder\goo-4.4.3-Goo-Engine\$sdk"); continue }
        $names = [string[]]@(Get-ChildItem -LiteralPath $dir -File -Filter '*.log' -Force | ForEach-Object Name)
        [Array]::Sort($names, [StringComparer]::Ordinal)
        foreach ($name in $names) {
            $logPath = Join-Path $dir $name
            $item  = Get-Item -LiteralPath $logPath -Force
            $bytes = [IO.File]::ReadAllBytes($logPath)
            $t     = [Text.Encoding]::Latin1.GetString($bytes)
            $crlf  = CountOf $t "`r`n"
            $lf    = CountOf $t "`n"
            $cr    = CountOf $t "`r"
            $utf8  = $true
            try { $null = $C0Strict.GetString($bytes) } catch { $utf8 = $false }
            $endsLF = ($bytes.Length -gt 0 -and $bytes[-1] -eq 10)
            $row = [ordered]@{
                Folder = $folder; SDK = $sdk; Phase = [IO.Path]::GetFileNameWithoutExtension($name)
                RelativePath = "$folder\goo-4.4.3-Goo-Engine\$sdk\$name"
                Bytes = $bytes.Length
                Lines = $lf + $(if ($bytes.Length -gt 0 -and -not $endsLF) { 1 } else { 0 })
                CRLF = $crlf; LoneLF = $lf - $crlf; LoneCR = $cr - $crlf
                ValidUTF8 = $utf8
                BOM = ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF)
                EndsWithLF = $endsLF
                LastWriteTimeUtc = $item.LastWriteTimeUtc.ToString('o')
                SHA256 = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes))
            }
            $null = $C0Seen.Add($row.RelativePath)
            $diff = [Collections.Generic.List[string]]::new()
            if (-not $C0ByPath.ContainsKey($row.RelativePath)) { $diff.Add('not in step 2') }
            else {
                $prev = $C0ByPath[$row.RelativePath]
                foreach ($c in $C0Cols) { if ("$($row[$c])" -cne $prev.$c) { $diff.Add($c) } }
            }
            $row['SameAsStep2'] = ($diff.Count -eq 0); $row['Differences'] = $diff -join ' '
            $C0After.Add([pscustomobject]$row)
        }
    }
}
foreach ($r in $C0Before) {
    if ($C0Seen.Contains($r.RelativePath)) { continue }
    $row = [ordered]@{}
    foreach ($c in $C0Cols) { $row[$c] = $(if ($c -cin 'Folder', 'SDK', 'Phase', 'RelativePath') { $r.$c } else { '' }) }
    $row['SameAsStep2'] = $false; $row['Differences'] = 'not found now'
    $C0After.Add([pscustomobject]$row)
}
$C0LogSame    = @($C0After | Where-Object SameAsStep2).Count
$C0LogNew     = @($C0After | Where-Object Differences -ceq 'not in step 2').Count
$C0LogGone    = @($C0After | Where-Object Differences -ceq 'not found now').Count
$C0LogChanged = $C0After.Count - $C0LogSame - $C0LogNew - $C0LogGone
if ($C0LogNew -ne 0)     { $C0Problems.Add("$C0LogNew logs found now are not in step 2's record.") }
if ($C0LogGone -ne 0)    { $C0Problems.Add("$C0LogGone logs in step 2's record were not found now.") }
if ($C0LogChanged -ne 0) { $C0Problems.Add("$C0LogChanged logs differ from step 2's record.") }
if ($C0Seen.Count -ne $C0ExpectLogs) { $C0Problems.Add("Found $($C0Seen.Count) logs, not $C0ExpectLogs.") }

# B. Evidence files: Stage 0, Stage 0b and the thirteen Stage 0c files.
$C0Evidence = [Collections.Generic.List[object]]::new()
function Ev([string]$loc, [string]$dir, [string]$name, [string]$from, [string]$want, $wantBytes) {
    $p = Join-Path $dir $name
    $row = [ordered]@{ Location = $loc; File = $name; Bytes = ''; Rows = ''; SHA256 = ''; ExpectedFrom = $from; ExpectedSHA256 = $want; ExpectedBytes = "$wantBytes"; Check = '' }
    if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { $row.Check = 'missing' }
    else {
        $row.Bytes = (Get-Item -LiteralPath $p -Force).Length; $row.SHA256 = Sha $p; $row.Rows = Rows $p
        $ok = $(if ($want) { $row.SHA256 -ceq $want } else { "$($row.Bytes)" -ceq "$wantBytes" })
        $row.Check = $(if ($want) { "SHA-256 same: $ok" } else { "size same: $ok" })
        $row['Ok'] = $ok
    }
    if (-not $row.Contains('Ok')) { $row['Ok'] = $false }
    $C0Evidence.Add([pscustomobject]$row)
    if (-not $row.Ok) { $C0Problems.Add("$loc\$name is missing or differs ($from).") }
}
foreach ($name in $C0Stage0Sums.Keys) { Ev 'stage0' $C0Stage0 $name 'repository archive' $C0Stage0Sums[$name] '' }
$C0S0Names = @(Get-ChildItem -LiteralPath $C0Stage0 -Force | ForEach-Object Name)
if ((Names $C0S0Names) -cne (Names $C0Stage0Sums.Keys)) { $C0Problems.Add("stage0 does not hold exactly its five CSVs. Found: $(Names $C0S0Names)") }
Ev 'stage0b' $C0Stage0b 'SHA256SUMS' 'Stage 0b review copy' $C0Stage0bSums ''
$C0BListed = [Collections.Generic.List[string]]::new(); $C0BListed.Add('SHA256SUMS')
$C0BSumPath = Join-Path $C0Stage0b 'SHA256SUMS'
if (Test-Path -LiteralPath $C0BSumPath -PathType Leaf) {
    foreach ($l in [IO.File]::ReadAllText($C0BSumPath).TrimEnd("`n").Split("`n")) {
        $h, $nm = $l -split '  ', 2
        $C0BListed.Add($nm)
        Ev 'stage0b' $C0Stage0b $nm 'stage0b SHA256SUMS' $h ''
    }
}
$C0S0bNames = @(Get-ChildItem -LiteralPath $C0Stage0b -Force | ForEach-Object Name)
if ($C0S0bNames.Count -ne 10 -or (Names $C0S0bNames) -cne (Names $C0BListed)) { $C0Problems.Add("stage0b does not hold exactly SHA256SUMS and the nine files it lists. Found: $(Names $C0S0bNames)") }
foreach ($name in $C0Have.Keys) {
    $from, $want, $size = $C0Have[$name]
    Ev 'stage0c' $C0Out $name $from $want $size
}
# Step 2's own records, read back: seven folders equal to Stage 0's, 2,257 logs.
$C0FpBeforeOk = ($C0FpBefore.Count -eq 7)
foreach ($folder in $C0Folders) {
    $b = @($C0FpBefore | Where-Object Folder -eq $folder); $z = @($C0Fp0 | Where-Object Folder -eq $folder)
    if ($b.Count -ne 1 -or $z.Count -ne 1 -or $b[0].Fingerprint -cne $z[0].Fingerprint) { $C0FpBeforeOk = $false }
}
if (-not $C0FpBeforeOk) { $C0Problems.Add("before-fingerprints.csv does not hold the seven folders with Stage 0's fingerprints.") }

# C. The seven results folders, fingerprinted last.
$C0TakenUtc = (Get-Date).ToUniversalTime().ToString('o')
$C0Fp = foreach ($folder in $C0Folders) {
    $now = Get-D12Fingerprint (Join-Path $C0Base $folder)
    $b = @($C0FpBefore | Where-Object Folder -eq $folder); $z = @($C0Fp0 | Where-Object Folder -eq $folder)
    $eq2 = ($b.Count -eq 1 -and $now -ceq $b[0].Fingerprint)
    $eq0 = ($z.Count -eq 1 -and $now -ceq $z[0].Fingerprint)
    if (-not $eq2) { $C0Problems.Add("$folder's fingerprint differs from step 2's.") }
    if (-not $eq0) { $C0Problems.Add("$folder's fingerprint differs from Stage 0's.") }
    [pscustomobject]@{ Folder = $folder; Fingerprint = $now; TakenUtc = $C0TakenUtc; SameAsStep2 = $eq2; SameAsStage0 = $eq0 }
}
$C0Seconds = [math]::Round($C0Clock.Elapsed.TotalSeconds)

# Write the four records.
$C0After | Export-Csv -LiteralPath (Join-Path $C0Out 'log-files-after.csv') -Encoding utf8NoBOM
$C0Evidence | Select-Object Location, File, Bytes, Rows, SHA256, ExpectedFrom, ExpectedSHA256, ExpectedBytes, Check |
    Export-Csv -LiteralPath (Join-Path $C0Out 'evidence-files.csv') -Encoding utf8NoBOM
$C0Fp | Export-Csv -LiteralPath (Join-Path $C0Out 'after-fingerprints.csv') -Encoding utf8NoBOM
$C0SumNames = [string[]]@(Get-ChildItem -LiteralPath $C0Out -File -Force | Where-Object Name -cne 'SHA256SUMS' | ForEach-Object Name)
[Array]::Sort($C0SumNames, [StringComparer]::Ordinal)
$C0SumText = (@($C0SumNames | ForEach-Object { '{0}  {1}' -f (Sha (Join-Path $C0Out $_)), $_ }) -join "`n") + "`n"
[IO.File]::WriteAllText((Join-Path $C0Out 'SHA256SUMS'), $C0SumText, [Text.UTF8Encoding]::new($false))

# Read SHA256SUMS back and check every line against the files.
$C0SumLines = @([IO.File]::ReadAllText((Join-Path $C0Out 'SHA256SUMS')).TrimEnd("`n").Split("`n"))
$C0SumOk = ($C0SumLines.Count -eq 16)
foreach ($l in $C0SumLines) {
    $h, $nm = $l -split '  ', 2
    if (-not (Test-Path -LiteralPath (Join-Path $C0Out $nm) -PathType Leaf) -or (Sha (Join-Path $C0Out $nm)) -cne $h) { $C0SumOk = $false }
}
if (-not $C0SumOk) { $C0Problems.Add("SHA256SUMS does not re-check, or does not have 16 lines.") }
$C0Final = @(Get-ChildItem -LiteralPath $C0Out -Force)
if ($C0Final.Count -ne 17) { $C0Problems.Add("stage0c holds $($C0Final.Count) entries, not 17.") }

# Privacy check on the four new files.
$C0Prof = $env:USERPROFILE; $C0User = $env:USERNAME; $C0Leak = $false
foreach ($f in $C0New) {
    $x = [IO.File]::ReadAllText((Join-Path $C0Out $f))
    if (($C0Prof -and $x.IndexOf($C0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
        ($C0User -and $x -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($C0User) + '(?![A-Za-z0-9])'))) { $C0Leak = $true }
}
if ($C0Leak) { $C0Problems.Add("A user profile path or user name is in a new file.") }

function SumOf($rows, $col) { [long](@($rows | Measure-Object $col -Sum).Sum) }
$C0Read = @($C0After | Where-Object Differences -cne 'not found now')
"PowerShell $($PSVersionTable.PSVersion); Blender or Krom running: $C0Running; seconds: $C0Seconds"
""
"A. Logs against step 2"
"  logs found now: $($C0Seen.Count); rows in log-files-before.csv: $($C0Before.Count); found but not in step 2: $C0LogNew; in step 2 but not found: $C0LogGone"
"  every column the same as step 2 (SHA-256, size, last write time, lines, line endings, encoding): $C0LogSame of $($C0After.Count)"
$C0After | Group-Object Folder | ForEach-Object {
    $g = $_.Group
    '    {0,-22} fuzion {1,3}  stock {2,3}  previous {3,3}  total {4,4}  same as step 2 {5,4}' -f $_.Name,
        @($g | Where-Object SDK -ceq 'fuzion').Count, @($g | Where-Object SDK -ceq 'stock').Count, @($g | Where-Object SDK -ceq 'previous').Count,
        $g.Count, @($g | Where-Object SameAsStep2).Count
}
"  totals now: bytes $(SumOf $C0Read Bytes); lines $(SumOf $C0Read Lines); CRLF lines $(SumOf $C0Read CRLF); lone LF lines $(SumOf $C0Read LoneLF); lone CR $(SumOf $C0Read LoneCR)"
"  not valid UTF-8 $(@($C0Read | Where-Object { -not $_.ValidUTF8 }).Count); with a BOM $(@($C0Read | Where-Object BOM).Count); not ending in LF $(@($C0Read | Where-Object { -not $_.EndsWithLF }).Count)"
foreach ($x in @($C0After | Where-Object { -not $_.SameAsStep2 } | Select-Object -First 10)) { "  differs: $($x.RelativePath): $($x.Differences)" }
""
"B. Evidence files"
$C0Evidence | Format-Table Location, File, Bytes, Rows, ExpectedFrom, Check -AutoSize | Out-String -Width 200
"  checks passed: $(@($C0Evidence | Where-Object Ok).Count) of $($C0Evidence.Count)"
"  entries in stage0: $($C0S0Names.Count); in stage0b: $($C0S0bNames.Count)"
"  before-fingerprints.csv holds the seven folders with Stage 0's fingerprints: $C0FpBeforeOk"
""
"C. Results folders, fingerprinted last"
$C0Fp | Format-Table Folder, SameAsStep2, SameAsStage0, Fingerprint -AutoSize | Out-String -Width 250
"D. Inventory: SHA256SUMS"
$C0SumText.TrimEnd("`n")
"SHA256SUMS lines: $($C0SumLines.Count); re-check: $C0SumOk; SHA-256 of SHA256SUMS: $(Sha (Join-Path $C0Out 'SHA256SUMS'))"
"User profile path or user name in the four new files: $C0Leak"
""
"Files now in stage0c: $($C0Final.Count)"
Get-ChildItem -LiteralPath $C0Out -File -Force | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
""
foreach ($p in $C0Problems) { "STOP: $p" }
if ($C0Problems.Count -eq 0) { "Stage 0c final check: PASS" }
else { "Stage 0c final check: STOP, $($C0Problems.Count) problem(s) above. Do not delete anything; send the output." }
}
