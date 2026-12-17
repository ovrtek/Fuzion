# Superseded Step 4 — user output confirms ConvertFrom-Json parser errors,
# 425 logs, 425 incorrectly classified affected logs, 2111 ALL traceback headers,
# 0 with exactly one header immediately at EOF. Do not use this classification.
$Stage0Rows = @(
    foreach ($sdkKind in @("fuzion", "stock", "previous")) {
        $dir = Join-Path ("C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine") $sdkKind
        foreach ($log in Get-ChildItem -LiteralPath $dir -File -Filter "*.log") {
            $phase = $log.BaseName
            $report = Join-Path (Join-Path $dir $phase) "report.json"
            if (-not (Test-Path -LiteralPath $report)) { throw "Missing report: $report" }
            $lines = [IO.File]::ReadAllLines($log.FullName)
            $data = Get-Content -LiteralPath $report -Raw |
                ConvertFrom-Json -ErrorAction Stop
            $headers = @(
                $lines | Where-Object { $_.Trim() -eq "Traceback (most recent call last):" }
            ).Count
            $atEOF = ($lines.Count -gt 0 -and
                $lines[-1] -eq "Traceback (most recent call last):")
            $afterReport = ($lines.Count -ge 2 -and
                $lines[-2].StartsWith("[fuzion-baseline] report:"))
            [pscustomobject]@{
                SDK = $sdkKind
                Phase = $phase
                Headers = $headers
                EOF = $atEOF
                PreviousReport = $afterReport
                CyclesLines = @($lines | Where-Object { $_.Contains("_arm_envmap_render") }).Count
                CmftLines = @($lines | Where-Object { $_ -match "CMFT info" }).Count
                FatalRecorded = ($data.PSObject.Properties.Name -contains "fatal")
            }
        }
    }
)
$Affected = @($Stage0Rows | Where-Object { $_.Headers -gt 0 })
Write-Host "Logs scanned:" $Stage0Rows.Count
Write-Host "Logs containing headers:" $Affected.Count
Write-Host "Total traceback headers:" (($Stage0Rows | Measure-Object Headers -Sum).Sum)
Write-Host "Affected logs with one header at EOF:" @(
    $Affected | Where-Object { $_.Headers -eq 1 -and $_.EOF -and $_.PreviousReport }
).Count
$Affected | Group-Object Phase | Sort-Object Name |
    Select-Object Name, Count | Format-Table -AutoSize
