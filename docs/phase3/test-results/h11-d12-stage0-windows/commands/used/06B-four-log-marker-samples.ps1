# Step 6B: real wording of environment, Cycles and cmft markers.
$SampleDir = Join-Path $R2Root "fuzion"
$SamplePhases = @(
    "identity_transparent_forward", "identity_sun_forward",
    "lit_s2r_orthoenv_forward", "lit_s2r_orthosky_forward"
)
$Pattern = '(?i)cycles|cmft|_arm_envmap_render|envmap|radiance|nishita|world render'
foreach ($phase in $SamplePhases) {
    $log = Join-Path $SampleDir "$phase.log"
    if (-not (Test-Path -LiteralPath $log -PathType Leaf)) {
        throw "Missing log: $log"
    }
    $lines = [IO.File]::ReadAllLines($log)
    $hits = @(
        for ($i = 0; $i -lt $lines.Length; $i++) {
            if ($lines[$i] -match $Pattern) {
                [pscustomobject]@{ Line = $i + 1; Text = $lines[$i] }
            }
        }
    )
    Write-Host "`n== $phase =="
    Write-Host "Matching lines:" $hits.Count
    $hits | Select-Object -First 15 | Format-Table -Wrap
}
