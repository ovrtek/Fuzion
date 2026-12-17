# Step 9A. Only command in this stage writing log-audit.csv, post-report-lines.csv,
# and folder-summary.csv. User output confirmed rows 2257 / 2063 / 7.
$Stage0Out = "C:\Fuzion\D12Diag\stage0"
if (-not (Test-Path -LiteralPath $Stage0Out -PathType Container)) {
    throw "Stage 0 output directory missing. Stop."
}
if (-not (Test-Path -LiteralPath (Join-Path $Stage0Out "before-fingerprints.csv"))) {
    throw "Original fingerprint manifest missing. Stop."
}
if (@(Get-Process -Name blender,krom -ErrorAction SilentlyContinue).Count -gt 0) {
    throw "Blender or Krom is running. Stop."
}
if ($D12All.Count -ne 2257 -or $D12MarkerRows.Count -ne 2257 -or
    $D12TailAudit.Count -ne 2257 -or $D12PostLines.Count -ne 2063 -or
    $D12MarkerSummary.Count -ne 7) {
    throw "In-memory evidence counts differ. Stop."
}
$D12LogAudit = @(
    for ($i = 0; $i -lt $D12All.Count; $i++) {
        $r = $D12All[$i]
        $m = $D12MarkerRows[$i]
        $t = $D12TailAudit[$i]
        if ($r.Folder -ne $m.Folder -or $r.SDK -ne $m.SDK -or
            $r.Phase -ne $m.Phase -or $r.Folder -ne $t.Folder -or
            $r.SDK -ne $t.SDK -or $r.Phase -ne $t.Phase) {
            throw "Evidence row alignment failed at index $i"
        }
        if ($r.EOF -ne $m.EOF -or $r.EOF -ne $t.EOF -or
            -not $t.ReportMarkerFound) {
            throw "Evidence classification differs at index $i"
        }
        if ($r.EOF -and (-not $r.PreviousReport -or $t.PostReportLines -ne 1)) {
            throw "Unexpected EOF-header placement at index $i"
        }
        [pscustomobject]@{
            Folder = $r.Folder
            SDK = $r.SDK
            Phase = $r.Phase
            EOFHeader = $r.EOF
            EOFHeaderLine = if ($r.EOF) { $t.ReportMarkerLine + 1 } else { $null }
            ReportMarkerLine = $t.ReportMarkerLine
            PostReportLines = $t.PostReportLines
            CyclesMarker = $m.Cycles
            CMFTMarker = $m.CMFT
            FatalFieldPresent = $t.HasFatal
            ExpectedHarnessExitCode = if ($t.HasFatal) { 1 } else { 0 }
            ObservedBlenderExitCode = "not recorded"
        }
    }
)
$D12LogPath = Join-Path $Stage0Out "log-audit.csv"
$D12PostPath = Join-Path $Stage0Out "post-report-lines.csv"
$D12SummaryPath = Join-Path $Stage0Out "folder-summary.csv"
foreach ($path in @($D12LogPath, $D12PostPath, $D12SummaryPath)) {
    if (Test-Path -LiteralPath $path) {
        throw "Output already exists; refusing to overwrite: $path"
    }
}
$D12LogAudit | Export-Csv -LiteralPath $D12LogPath -Encoding utf8 -ErrorAction Stop
$D12PostLines | Export-Csv -LiteralPath $D12PostPath -Encoding utf8 -ErrorAction Stop
$D12MarkerSummary | Export-Csv -LiteralPath $D12SummaryPath -Encoding utf8 -ErrorAction Stop
Write-Host "Log audit rows:" $D12LogAudit.Count
Write-Host "EOF header rows:" @($D12LogAudit | Where-Object EOFHeader).Count
Write-Host "Post-report line rows:" $D12PostLines.Count
Write-Host "Folder summary rows:" $D12MarkerSummary.Count
Write-Host "`nSaved files:"
Get-Item -LiteralPath @($D12LogPath, $D12PostPath, $D12SummaryPath) |
    Select-Object Name, Length | Format-Table -AutoSize
