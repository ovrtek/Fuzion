# Step 6C: full 2257-log Cycles and CMFT observation, in-memory only.
if ($D12All.Count -ne 2257) { throw "Unexpected combined log count. Stop." }
if (@(Get-Process -Name blender,krom -ErrorAction SilentlyContinue).Count -gt 0) {
    throw "Blender or Krom is running. Stop."
}
$D12MarkerRows = @(
    foreach ($r in $D12All) {
        $path = "C:\Fuzion\$($r.Folder)\goo-4.4.3-Goo-Engine\$($r.SDK)\$($r.Phase).log"
        if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
            throw "Missing log: $path"
        }
        $lines = [IO.File]::ReadAllLines($path)
        $cycles = $false
        $cmft = $false
        foreach ($line in $lines) {
            if ($line.Contains("_arm_envmap_render")) { $cycles = $true }
            if ($line -match "CMFT info:") { $cmft = $true }
        }
        [pscustomobject]@{
            Folder = $r.Folder
            SDK = $r.SDK
            Phase = $r.Phase
            EOF = $r.EOF
            Cycles = $cycles
            CMFT = $cmft
        }
    }
)
$D12MarkerSummary = @(
    foreach ($folder in $D12Sources) {
        $rows = @($D12MarkerRows | Where-Object Folder -eq $folder)
        $headers = @($rows | Where-Object EOF)
        [pscustomobject]@{
            Folder = $folder
            Logs = $rows.Count
            EOFHeaders = $headers.Count
            EOFWithCycles = @($headers | Where-Object Cycles).Count
            EOFWithCMFT = @($headers | Where-Object CMFT).Count
            NonEOFWithCycles = @($rows | Where-Object { -not $_.EOF -and $_.Cycles }).Count
        }
    }
)
$D12MarkerSummary | Format-Table -AutoSize
Write-Host "Total scanned:" $D12MarkerRows.Count
Write-Host "Total EOF headers:" @($D12MarkerRows | Where-Object EOF).Count
Write-Host "EOF headers with Cycles markers:" @($D12MarkerRows | Where-Object { $_.EOF -and $_.Cycles }).Count
Write-Host "EOF headers with CMFT markers:" @($D12MarkerRows | Where-Object { $_.EOF -and $_.CMFT }).Count
