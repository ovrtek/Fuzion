# Step 6D: in-memory cross-tabulation and phase CMFT split.
if ($D12MarkerRows.Count -ne 2257) { throw "Expected 2257 marker rows. Stop." }
$CrossCheck = @(
    foreach ($eof in @($true, $false)) {
        foreach ($cycles in @($true, $false)) {
            $rows = @($D12MarkerRows | Where-Object { $_.EOF -eq $eof -and $_.Cycles -eq $cycles })
            [pscustomobject]@{
                EOF = $eof
                Cycles = $cycles
                Logs = $rows.Count
                WithCMFT = @($rows | Where-Object CMFT).Count
            }
        }
    }
)
Write-Host "== Cross-check =="
$CrossCheck | Format-Table -AutoSize
Write-Host "`n== Affected phases =="
$D12MarkerRows | Where-Object EOF | Group-Object Phase | Sort-Object Name |
    ForEach-Object {
        [pscustomobject]@{
            Phase = $_.Name
            Headers = $_.Count
            WithCMFT = @($_.Group | Where-Object CMFT).Count
        }
    } | Format-Table -AutoSize
