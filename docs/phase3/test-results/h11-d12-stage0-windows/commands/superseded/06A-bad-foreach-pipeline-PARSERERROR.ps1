# Superseded Step 6A paired-comparison display. User received ParserError.
# Corrected in ../used/06A-pair-comparisons-corrected.ps1
$Pairs = @(
    @("identity_transparent_forward", "identity_sun_forward")
    @("lit_s2r_orthoenv_forward", "lit_s2r_orthosky_forward")
)
foreach ($pair in $Pairs) {
    foreach ($phase in $pair) {
        $rows = @($D12All | Where-Object Phase -eq $phase)
        [pscustomobject]@{
            Phase = $phase
            Logs = $rows.Count
            EOFHeaders = @($rows | Where-Object EOF).Count
        }
    }
} | Out-Null
