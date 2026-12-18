# D-12g Stage 0c, step 1. Read only: preflight. Creates and writes nothing.
# Checks that the seven results folders, Stage 0's evidence and Stage 0b's
# outputs are as they were, and that the logs found are the 2,257 Stage 0 read.
& {
$ErrorActionPreference = 'Stop'
$C0Base    = 'C:\Fuzion'
$C0Stage0  = Join-Path $C0Base 'D12Diag\stage0'
$C0Stage0b = Join-Path $C0Base 'D12Diag\stage0b'
$C0Out     = Join-Path $C0Base 'D12Diag\stage0c'
$C0Folders = 'TestResults-si-2b-r2', 'TestResults-si-2b', 'TestResults-si-2a-r2', 'TestResults-si-2a',
             'TestResults-c20-0016b', 'TestResults-c20-0016', 'TestResults-toon'
$C0Sdks    = 'fuzion', 'stock', 'previous'
# Stage 0's five CSVs, as archived in the repository.
$C0Stage0Sums = [ordered]@{
    'before-fingerprints.csv' = 'a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6'
    'after-fingerprints.csv'  = 'a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6'
    'folder-summary.csv'      = 'f3b6726f2399245dbb1fbc27ccc440fdfae27bb25490619e86a0e9090dbcd298'
    'log-audit.csv'           = 'd2eb5f2da071721cc0b9d8e3eea035ee88a152fbf155aee453f67da82cc10a97'
    'post-report-lines.csv'   = '1e1f24d1acf547918a0df2069ba69d0328024c738317137359c6e4eb09aa6455'
}
# Stage 0b's inventory, as uploaded for review.
$C0Stage0bSums = '114038572b2e2225dedb06ce6af43c71e4bfbe0cdd42202428f73958e25730e2'
# Stage 0's totals.
$C0ExpectLogs = 2257; $C0ExpectA = 1151; $C0ExpectB = 957; $C0ExpectC = 149
function Get-D12Fingerprint($Path) {
    $files = @(Get-ChildItem -LiteralPath $Path -Recurse -File -Force -ErrorAction Stop)
    if ($files.Count -eq 0) { throw "No files found: $Path" }
    $newest = ($files | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $files.Count, ($files | Measure-Object Length -Sum).Sum, $newest
}
function Sha([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
$C0Problems = [Collections.Generic.List[string]]::new()

$C0Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
if ($C0Running -ne 0) { $C0Problems.Add("Blender or Krom is running ($C0Running processes).") }
$C0OutExists = Test-Path -LiteralPath $C0Out
if ($C0OutExists) { $C0Problems.Add("D12Diag\stage0c already exists. Do not delete it.") }

# A. Stage 0's five CSVs against the repository archive.
$C0S0 = foreach ($name in $C0Stage0Sums.Keys) {
    $p = Join-Path $C0Stage0 $name
    $ok = (Test-Path -LiteralPath $p -PathType Leaf) -and ((Sha $p) -ceq $C0Stage0Sums[$name])
    if (-not $ok) { $C0Problems.Add("Stage 0's $name is missing or differs from the archived copy.") }
    [pscustomobject]@{ File = $name; SameAsArchived = $ok }
}

# B. Stage 0b's ten files against its own SHA256SUMS.
$C0BFiles = @(Get-ChildItem -LiteralPath $C0Stage0b -File -Force)
$C0BSumsOk = (Sha (Join-Path $C0Stage0b 'SHA256SUMS')) -ceq $C0Stage0bSums
$C0BLinesOk = $true
foreach ($l in [IO.File]::ReadAllText((Join-Path $C0Stage0b 'SHA256SUMS')).TrimEnd("`n").Split("`n")) {
    $h, $n = $l -split '  ', 2
    $p = Join-Path $C0Stage0b $n
    if (-not (Test-Path -LiteralPath $p -PathType Leaf) -or (Sha $p) -cne $h) { $C0BLinesOk = $false }
}
if ($C0BFiles.Count -ne 10) { $C0Problems.Add("stage0b holds $($C0BFiles.Count) files, not 10.") }
if (-not $C0BSumsOk)  { $C0Problems.Add("stage0b's SHA256SUMS differs from the reviewed copy.") }
if (-not $C0BLinesOk) { $C0Problems.Add("A stage0b file no longer matches its SHA256SUMS line.") }

# C. The logs, found as Stage 0 found them, against Stage 0's log-audit.csv.
$C0Audit = @(Import-Csv -LiteralPath (Join-Path $C0Stage0 'log-audit.csv'))
$C0AuditKeys = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach ($r in $C0Audit) { $null = $C0AuditKeys.Add("$($r.Folder)|$($r.SDK)|$($r.Phase)") }
$C0FoundKeys = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$C0NoReport = 0; $C0Bytes = [long]0; $C0Largest = [long]0
$C0Table = foreach ($folder in $C0Folders) {
    $row = [ordered]@{ Folder = $folder }
    foreach ($sdk in $C0Sdks) {
        $dir = Join-Path (Join-Path (Join-Path $C0Base $folder) 'goo-4.4.3-Goo-Engine') $sdk
        if (-not (Test-Path -LiteralPath $dir -PathType Container)) {
            $C0Problems.Add("Missing folder: $folder\goo-4.4.3-Goo-Engine\$sdk"); $row[$sdk] = 0; continue
        }
        $logs = @(Get-ChildItem -LiteralPath $dir -File -Filter '*.log' -Force)
        foreach ($log in $logs) {
            $null = $C0FoundKeys.Add("$folder|$sdk|$($log.BaseName)")
            $C0Bytes += $log.Length
            if ($log.Length -gt $C0Largest) { $C0Largest = $log.Length }
            if (-not (Test-Path -LiteralPath (Join-Path (Join-Path $dir $log.BaseName) 'report.json') -PathType Leaf)) { $C0NoReport++ }
        }
        $row[$sdk] = $logs.Count
    }
    $row['Total'] = $row['fuzion'] + $row['stock'] + $row['previous']
    [pscustomobject]$row
}
$C0Missing = @($C0AuditKeys | Where-Object { -not $C0FoundKeys.Contains($_) })
$C0Extra   = @($C0FoundKeys | Where-Object { -not $C0AuditKeys.Contains($_) })
if ($C0FoundKeys.Count -ne $C0ExpectLogs) { $C0Problems.Add("Found $($C0FoundKeys.Count) logs, not $C0ExpectLogs.") }
if ($C0Audit.Count -ne $C0ExpectLogs) { $C0Problems.Add("log-audit.csv has $($C0Audit.Count) rows, not $C0ExpectLogs.") }
if ($C0Missing.Count -ne 0) { $C0Problems.Add("$($C0Missing.Count) logs in log-audit.csv were not found.") }
if ($C0Extra.Count -ne 0)   { $C0Problems.Add("$($C0Extra.Count) logs found are not in log-audit.csv.") }
if ($C0NoReport -ne 0)      { $C0Problems.Add("$C0NoReport logs have no report.json.") }

# D. Stage 0's end types, from log-audit.csv.
$C0A = @($C0Audit | Where-Object { $_.EOFHeader -eq 'False' -and $_.PostReportLines -eq '0' }).Count
$C0B = @($C0Audit | Where-Object { $_.EOFHeader -eq 'False' -and $_.PostReportLines -eq '2' }).Count
$C0C = @($C0Audit | Where-Object { $_.EOFHeader -eq 'True'  -and $_.PostReportLines -eq '1' }).Count
$C0Other = $C0Audit.Count - $C0A - $C0B - $C0C
if ($C0A -ne $C0ExpectA -or $C0B -ne $C0ExpectB -or $C0C -ne $C0ExpectC -or $C0Other -ne 0) {
    $C0Problems.Add("Stage 0's end types in log-audit.csv are not $C0ExpectA / $C0ExpectB / $C0ExpectC / 0.")
}

# E. The seven folders' fingerprints against Stage 0's after-fingerprints.csv.
$C0Fp0 = @(Import-Csv -LiteralPath (Join-Path $C0Stage0 'after-fingerprints.csv'))
$C0Fp = foreach ($folder in $C0Folders) {
    $now = Get-D12Fingerprint (Join-Path $C0Base $folder)
    $was = @($C0Fp0 | Where-Object Folder -eq $folder)
    $same = ($was.Count -eq 1 -and $now -ceq $was[0].Fingerprint)
    if (-not $same) { $C0Problems.Add("$folder's fingerprint differs from Stage 0's.") }
    [pscustomobject]@{ Folder = $folder; SameAsStage0 = $same; Fingerprint = $now }
}

"PowerShell $($PSVersionTable.PSVersion)"
"Blender or Krom running: $C0Running"
"D12Diag\stage0c exists: $C0OutExists"
""
"A. Stage 0's CSVs against the repository archive"
$C0S0 | Format-Table -AutoSize | Out-String -Width 200
"B. Stage 0b: files $($C0BFiles.Count); SHA256SUMS as reviewed: $C0BSumsOk; every file matches it: $C0BLinesOk"
""
"C. Logs found (as Stage 0 found them)"
$C0Table | Format-Table -AutoSize | Out-String -Width 200
"Logs found: $($C0FoundKeys.Count); rows in log-audit.csv: $($C0Audit.Count)"
"In log-audit.csv but not found: $($C0Missing.Count); found but not in log-audit.csv: $($C0Extra.Count)"
"Logs without report.json: $C0NoReport"
"Log bytes in all: $C0Bytes; largest log: $C0Largest bytes"
""
"D. Stage 0's end types (log-audit.csv): A $C0A, B $C0B, C $C0C, other $C0Other"
""
"E. Results folders against Stage 0"
$C0Fp | Format-Table -AutoSize | Out-String -Width 250
foreach ($p in $C0Problems) { "STOP: $p" }
if ($C0Problems.Count -eq 0) { "Stage 0c preflight: PASS" }
else { "Stage 0c preflight: STOP, $($C0Problems.Count) problem(s) above. Do not delete or change anything; send the output." }
}
