# Stage 0 Step 2. User console confirmed 7 fingerprints and before-fingerprints.csv.
# Requires $D12Sources defined earlier in same PowerShell session (Step 1 not preserved here).
$D12Root = "C:\Fuzion\D12Diag"
$D12Out = Join-Path $D12Root "stage0"

if (Test-Path -LiteralPath $D12Root) {
    throw "D12Diag already exists. Stop."
}
if (@(Get-Process -Name blender,krom -ErrorAction SilentlyContinue).Count -gt 0) {
    throw "Blender or Krom is running. Stop."
}
New-Item -ItemType Directory -Path $D12Out -ErrorAction Stop | Out-Null

function Get-D12Fingerprint($Path) {
    $files = @(
        Get-ChildItem -LiteralPath $Path -Recurse -File -Force `
            -ErrorAction Stop
    )
    if ($files.Count -eq 0) {
        throw "No files found: $Path"
    }
    $newest = (
        $files | Sort-Object LastWriteTimeUtc |
            Select-Object -Last 1
    ).LastWriteTimeUtc

    "{0} files, {1} bytes, newest {2:o}" -f `
        $files.Count, `
        ($files | Measure-Object Length -Sum).Sum, `
        $newest
}
$D12Before = @(
    foreach ($name in $D12Sources) {
        $source = Join-Path "C:\Fuzion" $name
        [pscustomobject]@{
            Folder = $name
            Fingerprint = Get-D12Fingerprint $source
        }
    }
)
$D12Before | Export-Csv `
    -LiteralPath (Join-Path $D12Out "before-fingerprints.csv") `
    -NoTypeInformation -Encoding utf8 -ErrorAction Stop
$D12Before | Format-Table -AutoSize |
    Out-String -Width 220
Write-Host "Fingerprint rows:" $D12Before.Count
Write-Host "Before manifest exists:" (
    Test-Path (Join-Path $D12Out "before-fingerprints.csv")
)
