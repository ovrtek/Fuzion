# Step 5: 1832 earlier logs / 122 EOF headers, in-memory only.
$EarlierNames = @($D12Sources | Where-Object { $_ -ne "TestResults-si-2b-r2" })
if ($EarlierNames.Count -ne 6) { throw "Expected six earlier result folders. Stop." }
$EarlierRows = @(
    foreach ($folder in $EarlierNames) {
        $base = Join-Path (Join-Path "C:\Fuzion" $folder) "goo-4.4.3-Goo-Engine"
        foreach ($sdk in @("fuzion", "stock", "previous")) {
            $dir = Join-Path $base $sdk
            if (-not (Test-Path -LiteralPath $dir -PathType Container)) {
                throw "Missing SDK results: $dir"
            }
            foreach ($log in Get-ChildItem -LiteralPath $dir -File -Filter "*.log" -ErrorAction Stop) {
                $lines = [IO.File]::ReadAllLines($log.FullName)
                $phase = $log.BaseName
                $report = Join-Path (Join-Path $dir $phase) "report.json"
                if (-not (Test-Path -LiteralPath $report -PathType Leaf)) {
                    throw "Missing report: $report"
                }
                $atEOF = ($lines.Count -gt 0 -and
                    $lines[-1].Trim() -eq "Traceback (most recent call last):")
                $afterReport = ($lines.Count -ge 2 -and
                    $lines[-2].StartsWith("[fuzion-baseline] report:"))
                [pscustomobject]@{
                    Folder = $folder
                    SDK = $sdk
                    Phase = $phase
                    EOF = $atEOF
                    PreviousReport = $afterReport
                }
            }
        }
    }
)
$EarlierSummary = @(
    foreach ($folder in $EarlierNames) {
        $r = @($EarlierRows | Where-Object Folder -eq $folder)
        [pscustomobject]@{
            Folder = $folder
            Logs = $r.Count
            EOFHeaders = @($r | Where-Object EOF).Count
            AfterReport = @($r | Where-Object { $_.EOF -and $_.PreviousReport }).Count
            Unexpected = @($r | Where-Object { $_.EOF -and -not $_.PreviousReport }).Count
        }
    }
)
$EarlierSummary | Format-Table -AutoSize
Write-Host "Total earlier logs:" $EarlierRows.Count
Write-Host "Total earlier EOF headers:" (($EarlierSummary | Measure-Object EOFHeaders -Sum).Sum)
