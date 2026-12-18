# D-12f Stage 0b, step 5 (last step): final integrity check and inventory.
# Reads only, then writes four new files to C:\Fuzion\D12Diag\stage0b:
#   after-fingerprint.csv  the results folder's fingerprint now, against step 2 and Stage 0
#   log-files-after.csv    each of the ten logs now: size, last write time, SHA-256, against step 2
#   stage0-csvs.csv        Stage 0's five CSVs in D12Diag\stage0, against the repository archive
#   SHA256SUMS             SHA-256 of every other file in stage0b, in sha256sum format
# If stage0b does not hold exactly the six files from steps 2-4, the step stops
# before writing anything. Any other failed check is printed as a STOP line; the
# four records are still written, so the state found is kept.
& {
$ErrorActionPreference = 'Stop'
$B0Base   = 'C:\Fuzion'
$B0Source = Join-Path $B0Base 'TestResults-si-2b-r2'
$B0Stage0 = Join-Path $B0Base 'D12Diag\stage0'
$B0Out    = Join-Path $B0Base 'D12Diag\stage0b'
$B0Phases = 'identity_transparent_forward', 'lit_s2r_orthoenv_forward',
            'identity_sun_forward', 'lit_s2r_orthosky_forward', 'lit_s2r_sun_forward'
$B0New    = 'after-fingerprint.csv', 'log-files-after.csv', 'stage0-csvs.csv', 'SHA256SUMS'
# The six files steps 2-4 wrote: the size you reported, and the SHA-256 of the
# copy you uploaded for review (step 2's two files were not uploaded).
$B0Have = [ordered]@{
    'before-fingerprint.csv' = 159,   ''
    'log-files-before.csv'   = 2541,  ''
    'step3-counts.csv'       = 2493,  '25079d8046f94f1174bc14d2212df832cd7403ba0d51ec00133743f408a7c8be'
    'step3-lines.csv'        = 54679, '8a3c17dad27c42cb37464529921dd0d63439b62abf9350aa2053b5d243f96e6a'
    'step4-dumps.csv'        = 14389, '1765b0c0542114d60019ecbf8ec497977a40f8d33da073523e13ad77e6fb6348'
    'step4-landmarks.csv'    = 987,   '21110549dca6a101ad53d9ca6c85ae0f84c296c2652d4b9e8460fda04d247cb4'
}
# Stage 0's five CSVs as archived in the repository
# (docs/phase3/test-results/h11-d12-stage0-windows/SHA256SUMS).
$B0Stage0Sums = [ordered]@{
    'before-fingerprints.csv' = 'a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6'
    'after-fingerprints.csv'  = 'a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6'
    'folder-summary.csv'      = 'f3b6726f2399245dbb1fbc27ccc440fdfae27bb25490619e86a0e9090dbcd298'
    'log-audit.csv'           = 'd2eb5f2da071721cc0b9d8e3eea035ee88a152fbf155aee453f67da82cc10a97'
    'post-report-lines.csv'   = '1e1f24d1acf547918a0df2069ba69d0328024c738317137359c6e4eb09aa6455'
}
function Get-D12Fingerprint($Path) {
    $files = @(Get-ChildItem -LiteralPath $Path -Recurse -File -Force -ErrorAction Stop)
    if ($files.Count -eq 0) { throw "No files found: $Path" }
    $newest = ($files | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $files.Count, ($files | Measure-Object Length -Sum).Sum, $newest
}
function Sha([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
function Names($a) { $n = [string[]]@($a); [Array]::Sort($n, [StringComparer]::Ordinal); $n -join ' | ' }

# Preconditions. Nothing is written unless all hold.
foreach ($f in $B0New) {
    if (Test-Path -LiteralPath (Join-Path $B0Out $f)) { throw "STOP: $f already exists in stage0b. Do not delete it; report this." }
}
$B0Items = @(Get-ChildItem -LiteralPath $B0Out -Force)
if (@($B0Items | Where-Object PSIsContainer).Count -ne 0 -or (Names $B0Items.Name) -cne (Names $B0Have.Keys)) {
    throw "STOP: stage0b does not hold exactly the six files from steps 2-4. Found: $(Names $B0Items.Name)"
}
$B0LogBefore = @(Import-Csv -LiteralPath (Join-Path $B0Out 'log-files-before.csv'))
if ($B0LogBefore.Count -ne 10) { throw "STOP: log-files-before.csv has $($B0LogBefore.Count) rows, not 10." }
$B0FpBefore = @(Import-Csv -LiteralPath (Join-Path $B0Out 'before-fingerprint.csv'))

$B0Problems = [Collections.Generic.List[string]]::new()
$B0Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
if ($B0Running -ne 0) { $B0Problems.Add("Blender or Krom is running ($B0Running processes).") }

# A. The six files from steps 2-4.
$B0Earlier = foreach ($name in $B0Have.Keys) {
    $item = Get-Item -LiteralPath (Join-Path $B0Out $name) -Force
    $size, $want = $B0Have[$name]
    $sizeOk = ($item.Length -eq $size)
    if (-not $sizeOk) { $B0Problems.Add("$name is $($item.Length) bytes, not $size.") }
    $same = 'not uploaded'
    if ($want) {
        $same = ((Sha $item.FullName) -ceq $want)
        if (-not $same) { $B0Problems.Add("$name differs from the copy uploaded for review.") }
    }
    [pscustomobject]@{ File = $name; Bytes = $item.Length; SizeAsReported = $sizeOk; SameAsReviewCopy = $same }
}

# B. The ten logs against step 2's record.
$B0Logs = foreach ($phase in $B0Phases) {
    foreach ($sdk in 'stock', 'fuzion') {
        $rel  = "goo-4.4.3-Goo-Engine\$sdk\$phase.log"
        $path = Join-Path $B0Source $rel
        $item = Get-Item -LiteralPath $path -Force
        $sha  = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
        $time = $item.LastWriteTimeUtc.ToString('o')
        $prev = @($B0LogBefore | Where-Object { $_.SDK -eq $sdk -and $_.Phase -eq $phase })
        $same = ($prev.Count -eq 1 -and $sha -ceq $prev[0].SHA256 -and
                 "$($item.Length)" -ceq $prev[0].Bytes -and $time -ceq $prev[0].LastWriteTimeUtc)
        if (-not $same) { $B0Problems.Add("$rel differs from step 2's record.") }
        [pscustomobject]@{ SDK = $sdk; Phase = $phase; RelativePath = $rel; Bytes = $item.Length
                           LastWriteTimeUtc = $time; SHA256 = $sha; SameAsStep2 = $same }
    }
}

# C. Stage 0's five CSVs against the repository archive.
$B0S0Check = foreach ($name in $B0Stage0Sums.Keys) {
    $p = Join-Path $B0Stage0 $name
    $bytes = ''; $sha = ''
    if (Test-Path -LiteralPath $p -PathType Leaf) { $bytes = (Get-Item -LiteralPath $p -Force).Length; $sha = Sha $p }
    $ok = ($sha -ceq $B0Stage0Sums[$name])
    if (-not $ok) { $B0Problems.Add("Stage 0's $name is missing or differs from the archived copy.") }
    [pscustomobject]@{ File = $name; Bytes = $bytes; SHA256 = $sha; SameAsArchived = $ok }
}
$B0Stage0Count = @(Get-ChildItem -LiteralPath $B0Stage0 -Recurse -Force).Count

# D. The results folder, fingerprinted last.
$B0S0Fp = @(Import-Csv -LiteralPath (Join-Path $B0Stage0 'after-fingerprints.csv') |
    Where-Object Folder -eq 'TestResults-si-2b-r2')
$B0After = Get-D12Fingerprint $B0Source
$B0TakenUtc = (Get-Date).ToUniversalTime().ToString('o')
$B0EqStep2  = ($B0FpBefore.Count -eq 1 -and $B0After -ceq $B0FpBefore[0].Fingerprint)
$B0EqStage0 = ($B0S0Fp.Count -eq 1 -and $B0After -ceq $B0S0Fp[0].Fingerprint)
if (-not $B0EqStep2)  { $B0Problems.Add("The results folder's fingerprint differs from step 2's.") }
if (-not $B0EqStage0) { $B0Problems.Add("The results folder's fingerprint differs from Stage 0's.") }

# Write the four records.
[pscustomobject]@{ Folder = 'TestResults-si-2b-r2'; Fingerprint = $B0After; TakenUtc = $B0TakenUtc
                   SameAsStep2 = $B0EqStep2; SameAsStage0 = $B0EqStage0 } |
    Export-Csv -LiteralPath (Join-Path $B0Out 'after-fingerprint.csv') -Encoding utf8NoBOM
$B0Logs    | Export-Csv -LiteralPath (Join-Path $B0Out 'log-files-after.csv') -Encoding utf8NoBOM
$B0S0Check | Export-Csv -LiteralPath (Join-Path $B0Out 'stage0-csvs.csv') -Encoding utf8NoBOM
$B0SumNames = [string[]]@(Get-ChildItem -LiteralPath $B0Out -File -Force | Where-Object Name -cne 'SHA256SUMS' |
    ForEach-Object Name)
[Array]::Sort($B0SumNames, [StringComparer]::Ordinal)
$B0SumText = (@($B0SumNames | ForEach-Object { '{0}  {1}' -f (Sha (Join-Path $B0Out $_)), $_ }) -join "`n") + "`n"
[IO.File]::WriteAllText((Join-Path $B0Out 'SHA256SUMS'), $B0SumText, [Text.UTF8Encoding]::new($false))

# Read SHA256SUMS back and check every line against the files.
$B0SumLines = @([IO.File]::ReadAllText((Join-Path $B0Out 'SHA256SUMS')).TrimEnd("`n").Split("`n"))
$B0SumOk = ($B0SumLines.Count -eq 9)
foreach ($l in $B0SumLines) {
    $h, $n = $l -split '  ', 2
    if (-not (Test-Path -LiteralPath (Join-Path $B0Out $n) -PathType Leaf) -or (Sha (Join-Path $B0Out $n)) -cne $h) { $B0SumOk = $false }
}
if (-not $B0SumOk) { $B0Problems.Add("SHA256SUMS does not re-check.") }

# Privacy check on the four new files.
$B0Prof = $env:USERPROFILE; $B0User = $env:USERNAME
$B0Leak = $false
foreach ($f in $B0New) {
    $t = [IO.File]::ReadAllText((Join-Path $B0Out $f))
    if (($B0Prof -and $t.IndexOf($B0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
        ($B0User -and $t -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($B0User) + '(?![A-Za-z0-9])'))) { $B0Leak = $true }
}
if ($B0Leak) { $B0Problems.Add("A user profile path or user name is in a new file.") }

"PowerShell $($PSVersionTable.PSVersion)"
"Blender or Krom running: $B0Running"
""
"A. The six files from steps 2-4"
$B0Earlier | Format-Table -AutoSize | Out-String -Width 200
"B. The ten logs against step 2"
$B0Logs | Format-Table SDK, Phase, Bytes, LastWriteTimeUtc, SameAsStep2 -AutoSize | Out-String -Width 200
"C. Stage 0's CSVs against the repository archive"
$B0S0Check | Format-Table File, Bytes, SameAsArchived -AutoSize | Out-String -Width 200
"Entries in D12Diag\stage0: $B0Stage0Count"
""
"D. Results folder"
"Fingerprint after:                    $B0After"
"Equals step 2's before fingerprint:   $B0EqStep2"
"Equals Stage 0's after fingerprint:   $B0EqStage0"
""
"E. Inventory: SHA256SUMS"
$B0SumText.TrimEnd("`n")
"SHA256SUMS lines: $($B0SumLines.Count); re-check: $B0SumOk"
"User profile path or user name in the four new files: $B0Leak"
""
"Files now in stage0b:"
Get-ChildItem -LiteralPath $B0Out -File -Force | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
""
foreach ($p in $B0Problems) { "STOP: $p" }
if ($B0Problems.Count -eq 0) { "Stage 0b final check: PASS" }
else { "Stage 0b final check: STOP, $($B0Problems.Count) problem(s) above. Do not delete anything; send the output." }
}
