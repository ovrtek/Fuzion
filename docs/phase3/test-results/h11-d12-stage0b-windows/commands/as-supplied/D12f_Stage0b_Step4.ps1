# D-12f Stage 0b, step 4. Reads the ten logs as raw bytes again and records:
#  - the full text of every object dump (all five "object ..." lines), the
#    handler-error line it follows and whether "lost sys.stderr" comes next;
#  - the line numbers of the World-render marker (_arm_envmap_render) and the
#    cmft marker (CMFT info:), as Stage 0 defined them, and of the last
#    handler-error line before report:, so their order can be compared.
# Dump text is sanitised. Nothing in the results folder is changed.
# Writes step4-dumps.csv and step4-landmarks.csv to C:\Fuzion\D12Diag\stage0b.
& {
$ErrorActionPreference = 'Stop'
$B0Base   = 'C:\Fuzion'
$B0Source = Join-Path $B0Base 'TestResults-si-2b-r2'
$B0Out    = Join-Path $B0Base 'D12Diag\stage0b'
$B0Phases = 'identity_transparent_forward', 'lit_s2r_orthoenv_forward',
            'identity_sun_forward', 'lit_s2r_orthosky_forward', 'lit_s2r_sun_forward'
foreach ($f in 'step4-dumps.csv', 'step4-landmarks.csv') {
    if (Test-Path -LiteralPath (Join-Path $B0Out $f)) { throw "STOP: $f already exists in stage0b. Do not delete it; report this." }
}
$B0Before = @(Import-Csv -LiteralPath (Join-Path $B0Out 'log-files-before.csv'))
if ($B0Before.Count -ne 10) { throw "STOP: log-files-before.csv has $($B0Before.Count) rows, not 10." }
$B0Prof = $env:USERPROFILE; $B0User = $env:USERNAME
function Hide([string]$s) {
    if ($B0Prof) { $s = $s -ireplace [regex]::Escape($B0Prof), '%USERPROFILE%' }
    if ($B0User) { $s = $s -ireplace ('(?<![A-Za-z0-9])' + [regex]::Escape($B0User) + '(?![A-Za-z0-9])'), '%USERNAME%' }
    $s
}
function SW([string]$s, [string]$p) { $s.StartsWith($p, [StringComparison]::Ordinal) }
function Val([string]$s) { $k = $s.IndexOf(':'); if ($k -lt 0) { $s } else { $s.Substring($k + 1).Trim() } }
$B0Dumps = [Collections.Generic.List[object]]::new()
$B0Marks = [Collections.Generic.List[object]]::new()
foreach ($phase in $B0Phases) {
    foreach ($sdk in 'stock', 'fuzion') {
        $rel   = "goo-4.4.3-Goo-Engine\$sdk\$phase.log"
        $bytes = [IO.File]::ReadAllBytes((Join-Path $B0Source $rel))
        $hash  = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes))
        $prev  = @($B0Before | Where-Object { $_.SDK -eq $sdk -and $_.Phase -eq $phase })
        if ($prev.Count -ne 1 -or $hash -cne $prev[0].SHA256) { throw "STOP: $rel differs from step 2's SHA-256." }
        $parts = [Text.UTF8Encoding]::new($false, $true).GetString($bytes).Split("`n")
        $T = [Collections.Generic.List[string]]::new(); $E = [Collections.Generic.List[string]]::new()
        for ($i = 0; $i -lt $parts.Count; $i++) {
            $p = $parts[$i]
            if ($i -eq $parts.Count - 1) { if ($p.Length -eq 0) { break }; $end = 'none' }
            elseif ($p.EndsWith("`r")) { $p = $p.Substring(0, $p.Length - 1); $end = 'CRLF' }
            else { $end = 'LF' }
            $T.Add($p); $E.Add($end)
        }
        if ($T.Count -ne [int]$prev[0].Lines) { throw "STOP: $rel splits into $($T.Count) lines, not $($prev[0].Lines)." }
        $handlers = @(); $report = 0; $envm = @(); $cmft = @()
        for ($i = 0; $i -lt $T.Count; $i++) {
            $s = $T[$i]
            if (SW $s 'Error in bpy.app.handlers.') { $handlers += $i + 1 }
            if (SW $s '[fuzion-baseline] report:')  { $report = $i + 1 }
            if ($s.Contains('_arm_envmap_render'))  { $envm += $i + 1 }
            if ($s.Contains('CMFT info:'))          { $cmft += $i + 1 }
            if (-not (SW $s 'object address')) { continue }
            $obj = @(); $ends = @(); $j = $i
            while ($j -lt $T.Count -and (SW $T[$j] 'object ')) { $obj += $T[$j]; $ends += $E[$j]; $j++ }
            $after = ''
            if ($i -gt 0 -and (SW $T[$i - 1] 'Error in bpy.app.handlers.')) {
                $h = $T[$i - 1].Substring('Error in bpy.app.handlers.'.Length).TrimEnd(':')
                if (SW $h 'depsgraph_update_post[') { $h = $h.Substring('depsgraph_update_post'.Length) }
                $after = '{0} {1} {2}' -f $i, $h, $E[$i - 1]
            }
            $get = { param($label) $hit = @($obj | Where-Object { SW $_ $label }); if ($hit.Count) { Hide (Val $hit[0]) } else { '' } }
            $B0Dumps.Add([pscustomobject]@{
                SDK = $sdk; Phase = $phase; Line = $i + 1; ObjectLines = $obj.Count
                AllLF = (@($ends | Where-Object { $_ -ne 'LF' }).Count -eq 0); After = $after
                TypeName = (& $get 'object type name'); Refcount = (& $get 'object refcount'); Repr = (& $get 'object repr')
                Address = (& $get 'object address'); TypeAddress = (& $get 'object type     ')
                LostNext = ($j -lt $T.Count -and $T[$j] -ceq 'lost sys.stderr'); FullText = (Hide ($obj -join ' | '))
            })
        }
        $B0Marks.Add([pscustomobject]@{
            SDK = $sdk; Phase = $phase; Report = $report; Lines = $T.Count
            LastHandlerBeforeReport = $(@($handlers | Where-Object { $_ -lt $report }) | Select-Object -Last 1)
            HandlersAfterReport = @($handlers | Where-Object { $_ -gt $report }).Count
            EnvmapCount = $envm.Count; EnvmapFirst = $(if ($envm.Count) { $envm[0] } else { '' }); EnvmapLast = $(if ($envm.Count) { $envm[-1] } else { '' })
            CMFTCount = $cmft.Count; CMFTFirst = $(if ($cmft.Count) { $cmft[0] } else { '' }); CMFTLast = $(if ($cmft.Count) { $cmft[-1] } else { '' })
        })
    }
}
$B0Dumps | Export-Csv -LiteralPath (Join-Path $B0Out 'step4-dumps.csv') -Encoding utf8NoBOM
$B0Marks | Export-Csv -LiteralPath (Join-Path $B0Out 'step4-landmarks.csv') -Encoding utf8NoBOM
"All ten logs hash as in step 2: True"
"A. Every object dump: the line it follows, its type, refcount and repr"
$B0Dumps | Format-Table SDK, Phase, Line, After, TypeName, Refcount, Repr, ObjectLines, AllLF, LostNext -AutoSize | Out-String -Width 250
"B. Dump types"
$B0Dumps | Group-Object TypeName, Repr | Sort-Object Name |
    ForEach-Object { '  {0,3}  {1}' -f $_.Count, $_.Name }
""
"C. Where the World-render and cmft markers fall"
$B0Marks | Format-Table SDK, Phase, LastHandlerBeforeReport, HandlersAfterReport, EnvmapCount, EnvmapFirst, EnvmapLast, CMFTCount, CMFTFirst, CMFTLast, Report, Lines -AutoSize |
    Out-String -Width 250
"Dumps found: $($B0Dumps.Count)"
"Dumps with five object lines, all LF, followed by lost sys.stderr: " +
    @($B0Dumps | Where-Object { $_.ObjectLines -eq 5 -and $_.AllLF -and $_.LostNext }).Count
$B0Csv = [IO.File]::ReadAllText((Join-Path $B0Out 'step4-dumps.csv'))
"User profile path or user name left in step4-dumps.csv: " + [bool](
    ($B0Prof -and $B0Csv.IndexOf($B0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
    ($B0User -and $B0Csv -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($B0User) + '(?![A-Za-z0-9])')))
"Files now in stage0b:"
Get-ChildItem -LiteralPath $B0Out -File | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
}
