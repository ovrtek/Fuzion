# D-12f Stage 0b, step 1. Read only: checks prerequisites, counts lines in the
# ten logs and fingerprints the results folder. Creates and writes nothing.
$B0Base   = 'C:\Fuzion'
$B0Source = Join-Path $B0Base 'TestResults-si-2b-r2'
$B0Root   = Join-Path $B0Source 'goo-4.4.3-Goo-Engine'
$B0Phases = 'identity_transparent_forward', 'lit_s2r_orthoenv_forward',
            'identity_sun_forward', 'lit_s2r_orthosky_forward', 'lit_s2r_sun_forward'
function Get-D12Fingerprint($Path) {
    $files = @(Get-ChildItem -LiteralPath $Path -Recurse -File -Force -ErrorAction Stop)
    if ($files.Count -eq 0) { throw "No files found: $Path" }
    $newest = ($files | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $files.Count, ($files | Measure-Object Length -Sum).Sum, $newest
}
"PowerShell $($PSVersionTable.PSVersion)"
"Blender or Krom running: " + @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
"D12Diag exists: " + (Test-Path -LiteralPath (Join-Path $B0Base 'D12Diag') -PathType Container)
"D12Diag\stage0b exists: " + (Test-Path -LiteralPath (Join-Path $B0Base 'D12Diag\stage0b'))
$B0Logs = foreach ($phase in $B0Phases) {
    foreach ($sdk in 'stock', 'fuzion') {
        $path = Join-Path (Join-Path $B0Root $sdk) "$phase.log"
        $exists = Test-Path -LiteralPath $path -PathType Leaf
        $lines = if ($exists) { [IO.File]::ReadAllLines($path) } else { @() }
        $report = 0
        for ($i = 0; $i -lt $lines.Count; $i++) {
            if ($lines[$i].StartsWith('[fuzion-baseline] report:')) { $report = $i + 1 }
        }
        [pscustomobject]@{ SDK = $sdk; Phase = $phase; Exists = $exists; Lines = $lines.Count; ReportLine = $report }
    }
}
$B0Logs | Format-Table -AutoSize | Out-String -Width 200
$B0Now = Get-D12Fingerprint $B0Source
$B0Stage0 = @(Import-Csv -LiteralPath (Join-Path $B0Base 'D12Diag\stage0\after-fingerprints.csv') -ErrorAction Stop |
    Where-Object Folder -eq 'TestResults-si-2b-r2')
"Fingerprint now: $B0Now"
"Stage 0 rows for this folder: $($B0Stage0.Count)"
"Equals Stage 0's after fingerprint: $($B0Stage0.Count -eq 1 -and $B0Now -ceq $B0Stage0[0].Fingerprint)"
