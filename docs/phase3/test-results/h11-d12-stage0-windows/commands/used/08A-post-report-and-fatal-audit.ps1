# Step 8A: source data for post-report-lines.csv and two columns in log-audit.csv.
if ($D12All.Count -ne 2257) { throw "Unexpected combined log count. Stop." }
$D12PostLines = [System.Collections.Generic.List[object]]::new()
$D12TailAudit = @(
    foreach ($r in $D12All) {
        $dir = "C:\Fuzion\$($r.Folder)\goo-4.4.3-Goo-Engine\$($r.SDK)"
        $log = Join-Path $dir "$($r.Phase).log"
        $report = Join-Path (Join-Path $dir $r.Phase) "report.json"
        if (-not (Test-Path -LiteralPath $log -PathType Leaf)) { throw "Missing log: $log" }
        if (-not (Test-Path -LiteralPath $report -PathType Leaf)) { throw "Missing report: $report" }
        $lines = [IO.File]::ReadAllLines($log)
        $data = [IO.File]::ReadAllText($report) |
            ConvertFrom-Json -AsHashtable -ErrorAction Stop
        if ($data -isnot [System.Collections.IDictionary]) {
            throw "Unexpected report structure: $report"
        }
        $reportIndex = -1
        for ($i = 0; $i -lt $lines.Length; $i++) {
            if ($lines[$i].StartsWith("[fuzion-baseline] report:")) { $reportIndex = $i }
        }
        if ($reportIndex -ge 0) {
            for ($i = $reportIndex + 1; $i -lt $lines.Length; $i++) {
                $line = $lines[$i]
                $category = if ($line.Trim() -eq "Traceback (most recent call last):") {
                    "TracebackHeader"
                }
                elseif ($line -match '^Error in bpy\.app\.handlers\..+\[\d+\]:$') {
                    "HandlerErrorHeader"
                }
                elseif ([string]::IsNullOrWhiteSpace($line)) { "Blank" }
                else { "Other" }
                $D12PostLines.Add([pscustomobject]@{
                    Folder = $r.Folder
                    SDK = $r.SDK
                    Phase = $r.Phase
                    Line = $i + 1
                    Category = $category
                    Text = $line
                })
            }
        }
        [pscustomobject]@{
            Folder = $r.Folder
            SDK = $r.SDK
            Phase = $r.Phase
            EOF = $r.EOF
            ReportMarkerFound = ($reportIndex -ge 0)
            ReportMarkerLine = $reportIndex + 1
            HasFatal = $data.Contains("fatal")
            PostReportLines = if ($reportIndex -ge 0) { $lines.Length - $reportIndex - 1 } else { 0 }
        }
    }
)
Write-Host "Logs audited:" $D12TailAudit.Count
Write-Host "Missing report markers:" @($D12TailAudit | Where-Object { -not $_.ReportMarkerFound }).Count
Write-Host "Reports containing fatal:" @($D12TailAudit | Where-Object HasFatal).Count
Write-Host "Total post-report lines:" $D12PostLines.Count
Write-Host "`n== Post-report line categories =="
$D12PostLines | Group-Object Category | Select-Object Name, Count | Format-Table -AutoSize
Write-Host "`n== Other post-report lines (first 10 distinct) =="
$D12PostLines | Where-Object Category -eq "Other" | Group-Object Text |
    Select-Object -First 10 Name, Count | Format-Table -Wrap
