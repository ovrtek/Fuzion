# Step 3: samples only; no CSV output.
$SampleRoot = "C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\fuzion"
foreach ($phase in @("identity_transparent_forward", "identity_sun_forward")) {
    $log = Join-Path $SampleRoot "$phase.log"
    $report = Join-Path (Join-Path $SampleRoot $phase) "report.json"
    if (-not (Test-Path -LiteralPath $log)) { throw "Missing log: $log" }
    if (-not (Test-Path -LiteralPath $report)) { throw "Missing report: $report" }
    $lines = [IO.File]::ReadAllLines($log)
    $data = Get-Content -LiteralPath $report -Raw |
        ConvertFrom-Json -ErrorAction Stop
    Write-Host "`n== $phase =="
    Write-Host "Log lines:" $lines.Count
    Write-Host "Header at EOF:" ($lines[-1] -eq "Traceback (most recent call last):")
    Write-Host "Report keys:" (@($data.PSObject.Properties.Name) -join ", ")
    Write-Host "Last four log lines:"
    $lines | Select-Object -Last 4
}
$S0Path = "C:\Fuzion\H11Diag\s0\TestResults-si-2b-r2.json"
if (-not (Test-Path -LiteralPath $S0Path)) { throw "Missing S0 cross-check: $S0Path" }
$S0Data = Get-Content -LiteralPath $S0Path -Raw |
    ConvertFrom-Json -ErrorAction Stop
Write-Host "`nS0 top-level keys:" (@($S0Data.PSObject.Properties.Name) -join ", ")
