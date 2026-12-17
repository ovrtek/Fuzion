# Step 9B. Writes after-fingerprints.csv once 7/7 inventory fingerprints match.
# Requires original Get-D12Fingerprint function from Step 2.
$Stage0Out = "C:\Fuzion\D12Diag\stage0"
$BeforePath = Join-Path $Stage0Out "before-fingerprints.csv"
$AfterPath = Join-Path $Stage0Out "after-fingerprints.csv"
if (-not (Test-Path -LiteralPath $BeforePath -PathType Leaf)) {
    throw "Baseline fingerprint manifest missing. Stop."
}
if (Test-Path -LiteralPath $AfterPath) {
    throw "After-fingerprint manifest already exists. Stop."
}
if (@(Get-Process -Name blender,krom -ErrorAction SilentlyContinue).Count -gt 0) {
    throw "Blender or Krom is running. Stop."
}
$Before = @(Import-Csv -LiteralPath $BeforePath)
if ($Before.Count -ne 7) { throw "Expected seven baseline fingerprints. Stop." }
$After = @(
    foreach ($name in $D12Sources) {
        $source = Join-Path "C:\Fuzion" $name
        [pscustomobject]@{
            Folder = $name
            Fingerprint = Get-D12Fingerprint $source
        }
    }
)
$Comparison = @(
    foreach ($row in $After) {
        $original = @($Before | Where-Object Folder -eq $row.Folder)
        if ($original.Count -ne 1) { throw "Missing or duplicate baseline: $($row.Folder)" }
        [pscustomobject]@{
            Folder = $row.Folder
            Match = ($original[0].Fingerprint -ceq $row.Fingerprint)
            Before = $original[0].Fingerprint
            After = $row.Fingerprint
        }
    }
)
Write-Host "== Source integrity comparison =="
$Comparison | Select-Object Folder, Match | Format-Table -AutoSize
$Mismatches = @($Comparison | Where-Object { -not $_.Match })
Write-Host "Folders compared:" $Comparison.Count
Write-Host "Matching fingerprints:" ($Comparison.Count - $Mismatches.Count)
Write-Host "Mismatches:" $Mismatches.Count
if ($Mismatches.Count -gt 0) {
    $Mismatches | Format-List
    throw "Source fingerprints differ. Stop."
}
$After | Export-Csv -LiteralPath $AfterPath -Encoding utf8 -ErrorAction Stop
Write-Host "After manifest exists:" (Test-Path -LiteralPath $AfterPath -PathType Leaf)
