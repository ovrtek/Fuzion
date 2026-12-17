# D-12g Stage 0c, step 2. Records the "before" state, then creates
# C:\Fuzion\D12Diag\stage0c and writes two files there:
#   before-fingerprints.csv  the seven results folders' fingerprints, against Stage 0
#   log-files-before.csv     each of the 2,257 logs: size, last write time,
#                            SHA-256, line count, line endings and encoding
# Lines are counted as Stage 0b counted them: one per LF, plus one if the
# file does not end in LF. The results folders are only read. Everything is
# computed first; if a check fails, the step stops before creating anything.
& {
$ErrorActionPreference = 'Stop'
$C0Base    = 'C:\Fuzion'
$C0Stage0  = Join-Path $C0Base 'D12Diag\stage0'
$C0Out     = Join-Path $C0Base 'D12Diag\stage0c'
$C0Folders = 'TestResults-si-2b-r2', 'TestResults-si-2b', 'TestResults-si-2a-r2', 'TestResults-si-2a',
             'TestResults-c20-0016b', 'TestResults-c20-0016', 'TestResults-toon'
$C0Sdks    = 'fuzion', 'stock', 'previous'
$C0ExpectLogs = 2257; $C0ExpectBytes = 28545296
function Get-D12Fingerprint($Path) {
    $files = @(Get-ChildItem -LiteralPath $Path -Recurse -File -Force -ErrorAction Stop)
    if ($files.Count -eq 0) { throw "No files found: $Path" }
    $newest = ($files | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $files.Count, ($files | Measure-Object Length -Sum).Sum, $newest
}
function CountOf([string]$t, [string]$s) { ($t.Length - $t.Replace($s, '').Length) / $s.Length }

if (Test-Path -LiteralPath $C0Out) { throw "STOP: $C0Out already exists. Do not delete it; report this." }
$C0Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
if ($C0Running -ne 0) { throw "STOP: Blender or Krom is running ($C0Running processes)." }

# Fingerprints first, against Stage 0.
$C0Fp0 = @(Import-Csv -LiteralPath (Join-Path $C0Stage0 'after-fingerprints.csv'))
$C0TakenUtc = (Get-Date).ToUniversalTime().ToString('o')
$C0Fp = foreach ($folder in $C0Folders) {
    $now = Get-D12Fingerprint (Join-Path $C0Base $folder)
    $was = @($C0Fp0 | Where-Object Folder -eq $folder)
    if ($was.Count -ne 1 -or $now -cne $was[0].Fingerprint) { throw "STOP: $folder's fingerprint differs from Stage 0's. Now: $now" }
    [pscustomobject]@{ Folder = $folder; Fingerprint = $now; TakenUtc = $C0TakenUtc; SameAsStage0 = $true }
}

# Each log, in a fixed order: folder, then SDK, then file name (ordinal).
$C0Strict = [Text.UTF8Encoding]::new($false, $true)
$C0Logs = [Collections.Generic.List[object]]::new()
foreach ($folder in $C0Folders) {
    foreach ($sdk in $C0Sdks) {
        $dir = Join-Path (Join-Path (Join-Path $C0Base $folder) 'goo-4.4.3-Goo-Engine') $sdk
        $names = [string[]]@(Get-ChildItem -LiteralPath $dir -File -Filter '*.log' -Force | ForEach-Object Name)
        [Array]::Sort($names, [StringComparer]::Ordinal)
        foreach ($name in $names) {
            $path  = Join-Path $dir $name
            $item  = Get-Item -LiteralPath $path -Force
            $bytes = [IO.File]::ReadAllBytes($path)
            $t     = [Text.Encoding]::Latin1.GetString($bytes)
            $crlf  = CountOf $t "`r`n"
            $lf    = CountOf $t "`n"
            $cr    = CountOf $t "`r"
            $utf8  = $true
            try { $null = $C0Strict.GetString($bytes) } catch { $utf8 = $false }
            $endsLF = ($bytes.Length -gt 0 -and $bytes[-1] -eq 10)
            $C0Logs.Add([pscustomobject]@{
                Folder = $folder; SDK = $sdk; Phase = [IO.Path]::GetFileNameWithoutExtension($name)
                RelativePath = "$folder\goo-4.4.3-Goo-Engine\$sdk\$name"
                Bytes = $bytes.Length
                Lines = $lf + $(if ($bytes.Length -gt 0 -and -not $endsLF) { 1 } else { 0 })
                CRLF = $crlf; LoneLF = $lf - $crlf; LoneCR = $cr - $crlf
                ValidUTF8 = $utf8
                BOM = ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF)
                EndsWithLF = $endsLF
                LastWriteTimeUtc = $item.LastWriteTimeUtc.ToString('o')
                SHA256 = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes))
            })
        }
    }
}
$C0Bytes = ($C0Logs | Measure-Object Bytes -Sum).Sum
if ($C0Logs.Count -ne $C0ExpectLogs) { throw "STOP: found $($C0Logs.Count) logs, not $C0ExpectLogs." }
if ($C0Bytes -ne $C0ExpectBytes) { throw "STOP: the logs hold $C0Bytes bytes, not $C0ExpectBytes as in step 1." }

# Write.
$null = New-Item -ItemType Directory -Path $C0Out
$C0Fp   | Export-Csv -LiteralPath (Join-Path $C0Out 'before-fingerprints.csv') -Encoding utf8NoBOM
$C0Logs | Export-Csv -LiteralPath (Join-Path $C0Out 'log-files-before.csv') -Encoding utf8NoBOM

# Privacy check on the two files.
$C0Prof = $env:USERPROFILE; $C0User = $env:USERNAME; $C0Leak = $false
foreach ($f in 'before-fingerprints.csv', 'log-files-before.csv') {
    $x = [IO.File]::ReadAllText((Join-Path $C0Out $f))
    if (($C0Prof -and $x.IndexOf($C0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
        ($C0User -and $x -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($C0User) + '(?![A-Za-z0-9])'))) { $C0Leak = $true }
}

function N($cond) { @($C0Logs | Where-Object $cond).Count }
"PowerShell $($PSVersionTable.PSVersion)"
"A. Results folders: all seven equal Stage 0's fingerprints: True"
$C0Fp | Format-Table Folder, Fingerprint -AutoSize | Out-String -Width 200
"B. Logs recorded: $($C0Logs.Count); bytes: $C0Bytes; lines: $(($C0Logs | Measure-Object Lines -Sum).Sum)"
$C0Logs | Group-Object Folder | ForEach-Object { '  {0,-22} {1}' -f $_.Name, $_.Count }
"  Smallest log: $(($C0Logs | Measure-Object Bytes -Minimum).Minimum) bytes; fewest lines: $(($C0Logs | Measure-Object Lines -Minimum).Minimum); most lines: $(($C0Logs | Measure-Object Lines -Maximum).Maximum)"
""
"C. Encoding and line endings"
"  Not valid UTF-8:          $(N { -not $_.ValidUTF8 })"
"  With a BOM:               $(N { $_.BOM })"
"  With a lone CR:           $(N { $_.LoneCR -gt 0 })"
"  Not ending in LF:         $(N { -not $_.EndsWithLF })"
"  CRLF only:                $(N { $_.CRLF -gt 0 -and $_.LoneLF -eq 0 })"
"  Mixed CRLF and lone LF:   $(N { $_.CRLF -gt 0 -and $_.LoneLF -gt 0 })"
"  Lone LF only:             $(N { $_.CRLF -eq 0 -and $_.LoneLF -gt 0 })"
"  Empty:                    $(N { $_.Bytes -eq 0 })"
"  Lone-LF lines in all:     $(($C0Logs | Measure-Object LoneLF -Sum).Sum)"
""
"User profile path or user name in the two files: $C0Leak"
"Files now in stage0c:"
Get-ChildItem -LiteralPath $C0Out -File -Force | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
}
