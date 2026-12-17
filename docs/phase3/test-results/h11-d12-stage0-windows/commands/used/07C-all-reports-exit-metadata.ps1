# Step 7C: parsed all 2257 JSON reports; broad regex yielded 2331 property-name
# matches, not 2331 exit codes nor 777 distinct reports. Interpretation corrected in 7D/E.
if ($D12All.Count -ne 2257) { throw "Expected 2257 report records. Stop." }
$D12ReportsParsed = 0
$D12ExitFindings = @(
    foreach ($r in $D12All) {
        $report = Join-Path (Join-Path (Join-Path (
                    "C:\Fuzion\$($r.Folder)\goo-4.4.3-Goo-Engine"
                ) $r.SDK) $r.Phase) "report.json"
        if (-not (Test-Path -LiteralPath $report -PathType Leaf)) {
            throw "Missing report: $report"
        }
        $raw = [IO.File]::ReadAllText($report)
        try {
            $data = ConvertFrom-Json -InputObject $raw `
                -AsHashtable -ErrorAction Stop
        }
        catch {
            throw "JSON parsing failed: $report :: $($_.Exception.Message)"
        }
        if ($null -eq $data) { throw "Empty JSON result: $report" }
        $D12ReportsParsed++
        $matches = @(
            [regex]::Matches($raw, '"[^"]*(?:exit|return.?code|process)[^"]*"\s*:') |
                ForEach-Object Value | Sort-Object -Unique
        )
        foreach ($match in $matches) {
            [pscustomobject]@{
                Folder = $r.Folder
                SDK = $r.SDK
                Phase = $r.Phase
                Property = $match
            }
        }
    }
)
Write-Host "Reports parsed:" $D12ReportsParsed
Write-Host "Exit/process property matches:" $D12ExitFindings.Count
if ($D12ExitFindings.Count -gt 0) { $D12ExitFindings | Format-Table -AutoSize }
