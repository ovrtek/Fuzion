# Step 6A: phase distribution; the initial command included a bad foreach pipeline,
# archived separately in commands/superseded. These in-memory tables passed.
$D12All = @(
    foreach ($r in $Stage0Rows) {
        [pscustomobject]@{
            Folder = "TestResults-si-2b-r2"
            SDK = $r.SDK
            Phase = $r.Phase
            EOF = $r.EOF
            PreviousReport = $r.PreviousReport
        }
    }
    foreach ($r in $EarlierRows) { $r }
)
$ReviewedPhases = @(
    "identity_transparent_deferred", "identity_transparent_forward",
    "lit_s2r_infoenv_forward", "lit_s2r_orthoenv_deferred",
    "lit_s2r_orthoenv_forward", "lit_s2r_orthoenvoff_deferred",
    "lit_s2r_orthoenvoff_forward", "lit_s2r_orthofilltransparent_deferred",
    "lit_s2r_orthofilltransparent_forward"
)
$AllEOF = @($D12All | Where-Object EOF)
$Unreviewed = @($AllEOF | Where-Object { $_.Phase -notin $ReviewedPhases })
Write-Host "Combined logs:" $D12All.Count
Write-Host "Combined EOF headers:" $AllEOF.Count
Write-Host "Unreviewed phases with headers:" $Unreviewed.Count
Write-Host "`nHeaders by phase:"
$AllEOF | Group-Object Phase | Sort-Object Name | Select-Object Name, Count | Format-Table -AutoSize
$Pairs = @(
    @("identity_transparent_forward", "identity_sun_forward")
    @("lit_s2r_orthoenv_forward", "lit_s2r_orthosky_forward")
)
