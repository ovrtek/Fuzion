# Step 7A: R2 example report fields and S0 structure; read-only.
$Samples = @("identity_transparent_forward", "identity_sun_forward")
foreach ($phase in $Samples) {
    $report = Join-Path (Join-Path (Join-Path $R2Root "fuzion") $phase) "report.json"
    if (-not (Test-Path -LiteralPath $report -PathType Leaf)) { throw "Missing report: $report" }
    $data = Get-Content -LiteralPath $report -Raw -ErrorAction Stop |
        ConvertFrom-Json -AsHashtable -ErrorAction Stop
    $exitKeys = @($data.Keys | Where-Object { $_ -match '(?i)exit|return.?code|process' })
    $nestedMatches = @(
        Select-String -LiteralPath $report `
            -Pattern '"[^"]*(?:exit|returncode|return_code|process)[^"]*"\s*:' `
            -AllMatches -ErrorAction Stop |
            ForEach-Object { $_.Matches.Value }
    )
    Write-Host "`n== $phase =="
    Write-Host "Top-level exit/process keys:" $exitKeys.Count
    Write-Host "Matching JSON property names:" $nestedMatches.Count
    if ($exitKeys.Count -gt 0) { $exitKeys }
    if ($nestedMatches.Count -gt 0) { $nestedMatches | Select-Object -Unique }
}
$S0Path = "C:\Fuzion\H11Diag\s0\TestResults-si-2b-r2.json"
$S0 = Get-Content -LiteralPath $S0Path -Raw -ErrorAction Stop |
    ConvertFrom-Json -AsHashtable -ErrorAction Stop
Write-Host "`n== S0 structure =="
foreach ($section in @("roots", "logs", "totals")) {
    $value = $S0[$section]
    Write-Host "`nSection:" $section
    Write-Host "Type:" $value.GetType().Name
    if ($value -is [System.Collections.IDictionary]) {
        Write-Host "Keys (first 12):"
        $value.Keys | Select-Object -First 12
    }
    elseif ($value -is [array]) {
        Write-Host "Entries:" $value.Count
        if ($value.Count -gt 0) {
            Write-Host "First entry type:" $value[0].GetType().Name
            if ($value[0] -is [System.Collections.IDictionary]) {
                Write-Host "First entry keys:"
                $value[0].Keys | Select-Object -First 12
            }
        }
    }
}
