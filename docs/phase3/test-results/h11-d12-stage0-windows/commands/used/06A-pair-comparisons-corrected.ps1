# Correction for the superseded foreach | Out-Null ParserError.
$PairResults = @(
    foreach ($pair in $Pairs) {
        foreach ($phase in $pair) {
            $rows = @($D12All | Where-Object { $_.Phase -eq $phase })
            [pscustomobject]@{
                Phase = $phase
                Logs = $rows.Count
                EOFHeaders = @($rows | Where-Object EOF).Count
            }
        }
    }
)
$PairResults | Format-Table -AutoSize
