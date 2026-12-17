# Step 4B: fixes the default ConvertFrom-Json parser issue. No CSV output.
$R2Root = "C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine"
if ($Stage0Rows.Count -ne 425) { throw "Unexpected R2 log count. Stop." }
$Parsed = 0
$JsonProblems = @(
    foreach ($row in $Stage0Rows) {
        $dir = Join-Path $R2Root $row.SDK
        $report = Join-Path (Join-Path $dir $row.Phase) "report.json"
        try {
            $data = Get-Content -LiteralPath $report -Raw -ErrorAction Stop |
                ConvertFrom-Json -AsHashtable -ErrorAction Stop
            if ($null -eq $data) { throw "Empty JSON result" }
            $Parsed++
        }
        catch {
            [pscustomobject]@{
                SDK = $row.SDK
                Phase = $row.Phase
                Error = $_.Exception.Message
            }
        }
    }
)
Write-Host "Reports parsed:" $Parsed
Write-Host "JSON problems:" $JsonProblems.Count
if ($JsonProblems.Count -gt 0) { $JsonProblems | Format-Table -AutoSize }
