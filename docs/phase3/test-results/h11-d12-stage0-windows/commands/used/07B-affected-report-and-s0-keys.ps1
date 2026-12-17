# Step 7B: missing sample and all top-level S0 keys; no outputs to disk.
$phase = "identity_transparent_forward"
$report = Join-Path (Join-Path (Join-Path $R2Root "fuzion") $phase) "report.json"
if (-not (Test-Path -LiteralPath $report -PathType Leaf)) { throw "Missing report: $report" }
$raw = Get-Content -LiteralPath $report -Raw -ErrorAction Stop
$data = $raw | ConvertFrom-Json -AsHashtable -ErrorAction Stop
$exitKeys = @($data.Keys | Where-Object { $_ -match '(?i)exit|return.?code|process' })
$jsonMatches = @(
    [regex]::Matches($raw, '"[^"]*(?:exit|return.?code|process)[^"]*"\s*:') |
        ForEach-Object Value | Sort-Object -Unique
)
Write-Host "== Affected report =="
Write-Host "Phase:" $phase
Write-Host "Top-level exit/process keys:" $exitKeys.Count
Write-Host "Matching JSON property names:" $jsonMatches.Count
$exitKeys
$jsonMatches
Write-Host "`n== S0 record inspection =="
$S0ExitKeys = @(
    foreach ($entry in $S0["logs"]) {
        if ($entry -is [System.Collections.IDictionary]) {
            foreach ($key in $entry.Keys) {
                if ($key -match '(?i)exit|return.?code|process') { $key }
            }
        }
    }
) | Sort-Object -Unique
Write-Host "S0 log records:" @($S0["logs"]).Count
Write-Host "Distinct exit/process keys:" @($S0ExitKeys).Count
$S0ExitKeys
