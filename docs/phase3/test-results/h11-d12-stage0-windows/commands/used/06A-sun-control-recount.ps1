# Step 6A.1: 18 sun controls, not the 38 originally expected in this 7-folder population.
$SunBreakdown = @(
    foreach ($folder in $D12Sources) {
        $rows = @($D12All | Where-Object {
            $_.Folder -eq $folder -and $_.Phase -eq "identity_sun_forward"
        })
        [pscustomobject]@{
            Folder = $folder
            Logs = $rows.Count
            SDKs = ($rows.SDK | Sort-Object -Unique) -join ", "
            EOFHeaders = @($rows | Where-Object EOF).Count
        }
    }
)
$SunBreakdown | Format-Table -AutoSize
Write-Host "Total sun-control logs:" (($SunBreakdown | Measure-Object Logs -Sum).Sum)
