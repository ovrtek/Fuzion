# Step 7D: identify nesting and values of three report fields.
function Get-D12ProcessFields {
    param($Node, [string]$Location)
    if ($Node -is [System.Collections.IDictionary]) {
        foreach ($key in $Node.Keys) {
            $value = $Node[$key]
            $childPath = "{0}.{1}" -f $Location, $key
            if ($key -in @("lists_process", "process_alive", "returncode")) {
                [pscustomobject]@{
                    Path = $childPath
                    Value = if ($null -eq $value) {
                        "<null>"
                    } elseif ($value -is [System.ValueType] -or $value -is [string]) {
                        [string]$value
                    } else { "<complex value>" }
                }
            }
            Get-D12ProcessFields -Node $value -Location $childPath
        }
    }
    elseif ($Node -is [array]) {
        for ($i = 0; $i -lt $Node.Count; $i++) {
            Get-D12ProcessFields -Node $Node[$i] -Location "$Location[$i]"
        }
    }
}
$Cases = @(
    @{ SDK = "fuzion"; Phase = "identity_transparent_forward" }
    @{ SDK = "fuzion"; Phase = "lit_s2r_orthoenv_forward" }
    @{ SDK = "fuzion"; Phase = "lit_s2r_orthosky_forward" }
    @{ SDK = "stock"; Phase = "gameplay_forward" }
)
foreach ($case in $Cases) {
    $report = Join-Path (Join-Path (Join-Path $R2Root $case.SDK) $case.Phase) "report.json"
    if (-not (Test-Path -LiteralPath $report -PathType Leaf)) {
        throw "Missing report: $report"
    }
    $data = Get-Content -LiteralPath $report -Raw -ErrorAction Stop |
        ConvertFrom-Json -AsHashtable -ErrorAction Stop
    $fields = @(Get-D12ProcessFields -Node $data -Location '$')
    Write-Host "`n== $($case.SDK) / $($case.Phase) =="
    Write-Host "Process-related fields:" $fields.Count
    $fields | Format-Table -AutoSize -Wrap
}
