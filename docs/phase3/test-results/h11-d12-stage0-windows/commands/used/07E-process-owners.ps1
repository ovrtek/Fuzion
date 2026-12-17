# Step 7E: operation keys and scalar metadata identify downstream exit codes.
$InspectCases = @(
    @{ SDK = "fuzion"; Phase = "lit_s2r_orthoenv_forward" }
    @{ SDK = "fuzion"; Phase = "lit_s2r_orthosky_forward" }
)
foreach ($case in $InspectCases) {
    $report = Join-Path (Join-Path (Join-Path $R2Root $case.SDK) $case.Phase) "report.json"
    if (-not (Test-Path -LiteralPath $report -PathType Leaf)) {
        throw "Missing report: $report"
    }
    $data = Get-Content -LiteralPath $report -Raw -ErrorAction Stop |
        ConvertFrom-Json -AsHashtable -ErrorAction Stop
    Write-Host "`n== $($case.SDK) / $($case.Phase) =="
    foreach ($section in @("compile", "headless", "run")) {
        Write-Host "`nSection: $section"
        if (-not $data.Contains($section)) { Write-Host "Absent"; continue }
        $node = $data[$section]
        if ($node -isnot [System.Collections.IDictionary]) {
            Write-Host "Not a dictionary"
            continue
        }
        Write-Host "Keys:" ($node.Keys -join ", ")
        foreach ($key in $node.Keys) {
            $value = $node[$key]
            if ($null -eq $value -or $value -is [string] -or
                $value -is [System.ValueType]) {
                $display = if ($null -eq $value) { "<null>" } else { [string]$value }
                if ($display.Length -gt 180) { $display = $display.Substring(0, 180) + "..." }
                Write-Host ("  {0}: {1}" -f $key, $display)
            }
        }
    }
}
