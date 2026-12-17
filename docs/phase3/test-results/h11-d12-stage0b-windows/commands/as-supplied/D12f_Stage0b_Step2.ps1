# D-12f Stage 0b, step 2. Checks the results folder against Stage 0 again,
# then creates C:\Fuzion\D12Diag\stage0b and writes the "before" record there:
# the folder's fingerprint and, for each of the ten logs, its size, line count,
# line endings, encoding check, last write time and SHA-256.
# The results folder is only read. The whole step is one block, so a STOP
# ends it before anything is created.
& {
$ErrorActionPreference = 'Stop'
$B0Base   = 'C:\Fuzion'
$B0Source = Join-Path $B0Base 'TestResults-si-2b-r2'
$B0Out    = Join-Path $B0Base 'D12Diag\stage0b'
$B0Phases = 'identity_transparent_forward', 'lit_s2r_orthoenv_forward',
            'identity_sun_forward', 'lit_s2r_orthosky_forward', 'lit_s2r_sun_forward'
$B0ExpectedLines = @{
    'stock/identity_transparent_forward' = 56;  'fuzion/identity_transparent_forward' = 56
    'stock/lit_s2r_orthoenv_forward'     = 128; 'fuzion/lit_s2r_orthoenv_forward'     = 151
    'stock/identity_sun_forward'         = 113; 'fuzion/identity_sun_forward'         = 113
    'stock/lit_s2r_orthosky_forward'     = 179; 'fuzion/lit_s2r_orthosky_forward'     = 202
    'stock/lit_s2r_sun_forward'          = 129; 'fuzion/lit_s2r_sun_forward'          = 150
}
function Get-D12Fingerprint($Path) {
    $files = @(Get-ChildItem -LiteralPath $Path -Recurse -File -Force -ErrorAction Stop)
    if ($files.Count -eq 0) { throw "No files found: $Path" }
    $newest = ($files | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $files.Count, ($files | Measure-Object Length -Sum).Sum, $newest
}
if (Test-Path -LiteralPath $B0Out) { throw "STOP: $B0Out already exists. Do not delete it; report this." }
$B0Stage0 = @(Import-Csv -LiteralPath (Join-Path $B0Base 'D12Diag\stage0\after-fingerprints.csv') -ErrorAction Stop |
    Where-Object Folder -eq 'TestResults-si-2b-r2')
$B0Before = Get-D12Fingerprint $B0Source
$B0TakenUtc = (Get-Date).ToUniversalTime().ToString('o')
if ($B0Stage0.Count -ne 1 -or $B0Before -cne $B0Stage0[0].Fingerprint) {
    throw "STOP: source fingerprint differs from Stage 0. Now: $B0Before"
}
$B0Files = foreach ($phase in $B0Phases) {
    foreach ($sdk in 'stock', 'fuzion') {
        $rel   = "goo-4.4.3-Goo-Engine\$sdk\$phase.log"
        $path  = Join-Path $B0Source $rel
        $item  = Get-Item -LiteralPath $path -Force -ErrorAction Stop
        $bytes = [IO.File]::ReadAllBytes($path)
        $crlf = 0; $lf = 0; $cr = 0
        for ($i = 0; $i -lt $bytes.Length; $i++) {
            if ($bytes[$i] -eq 13) {
                if ($i + 1 -lt $bytes.Length -and $bytes[$i + 1] -eq 10) { $crlf++; $i++ } else { $cr++ }
            } elseif ($bytes[$i] -eq 10) { $lf++ }
        }
        $utf8 = $true
        try { $null = [Text.UTF8Encoding]::new($false, $true).GetString($bytes) } catch { $utf8 = $false }
        $bom = $bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF
        $lines = [IO.File]::ReadAllLines($path).Count
        [pscustomobject]@{
            SDK = $sdk; Phase = $phase; RelativePath = $rel; Bytes = $item.Length; Lines = $lines
            LinesAsExpected = ($lines -eq $B0ExpectedLines["$sdk/$phase"])
            CRLF = $crlf; LoneLF = $lf; LoneCR = $cr; ValidUTF8 = $utf8; BOM = $bom
            LastWriteTimeUtc = $item.LastWriteTimeUtc.ToString('o')
            SHA256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
        }
    }
}
$null = New-Item -ItemType Directory -Path $B0Out -ErrorAction Stop
[pscustomobject]@{ Folder = 'TestResults-si-2b-r2'; Fingerprint = $B0Before; TakenUtc = $B0TakenUtc } |
    Export-Csv -LiteralPath (Join-Path $B0Out 'before-fingerprint.csv') -NoTypeInformation -Encoding utf8NoBOM
$B0Files | Export-Csv -LiteralPath (Join-Path $B0Out 'log-files-before.csv') -NoTypeInformation -Encoding utf8NoBOM
"Before fingerprint: $B0Before"
"Equals Stage 0's after fingerprint: True"
$B0Files | Format-Table SDK, Phase, Bytes, Lines, LinesAsExpected, CRLF, LoneLF, LoneCR, ValidUTF8, BOM -AutoSize |
    Out-String -Width 200
$B0Files | ForEach-Object { '{0,-6} {1,-28} {2}' -f $_.SDK, $_.Phase, $_.SHA256 }
""
"All line counts as expected: " + (@($B0Files | Where-Object { -not $_.LinesAsExpected }).Count -eq 0)
"Files now in stage0b:"
Get-ChildItem -LiteralPath $B0Out -File | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
}
