# D-12f Stage 0b, step 3. Reads the ten logs as raw bytes and, for each, counts
# the [0] and [1] handler-error lines, traceback headers (complete or not),
# object dumps, "lost sys.stderr" and the other three messages, and what line
# follows each handler-error line. It also notes how each of those lines ends
# (CRLF or LF). Lines are split at each LF; a CR just before the LF is noted,
# not removed from the file. Nothing in the results folder is changed.
# Writes step3-counts.csv and step3-lines.csv to C:\Fuzion\D12Diag\stage0b.
& {
$ErrorActionPreference = 'Stop'
$B0Base   = 'C:\Fuzion'
$B0Source = Join-Path $B0Base 'TestResults-si-2b-r2'
$B0Out    = Join-Path $B0Base 'D12Diag\stage0b'
$B0Phases = 'identity_transparent_forward', 'lit_s2r_orthoenv_forward',
            'identity_sun_forward', 'lit_s2r_orthosky_forward', 'lit_s2r_sun_forward'
# [0] and [1] handler-error lines per phase, as the S0 scan counted them in these same logs
$B0S0 = @{ 'identity_transparent_forward' = 5, 2; 'lit_s2r_orthoenv_forward' = 11, 2
           'identity_sun_forward' = 6, 4; 'lit_s2r_orthosky_forward' = 12, 4; 'lit_s2r_sun_forward' = 7, 0 }
$B0Report = @{ 'stock/identity_transparent_forward' = 55;  'fuzion/identity_transparent_forward' = 55
               'stock/lit_s2r_orthoenv_forward'     = 127; 'fuzion/lit_s2r_orthoenv_forward'     = 150
               'stock/identity_sun_forward'         = 111; 'fuzion/identity_sun_forward'         = 111
               'stock/lit_s2r_orthosky_forward'     = 177; 'fuzion/lit_s2r_orthosky_forward'     = 200
               'stock/lit_s2r_sun_forward'          = 129; 'fuzion/lit_s2r_sun_forward'          = 150 }
foreach ($f in 'step3-counts.csv', 'step3-lines.csv') {
    if (Test-Path -LiteralPath (Join-Path $B0Out $f)) { throw "STOP: $f already exists in stage0b. Do not delete it; report this." }
}
$B0Before = @(Import-Csv -LiteralPath (Join-Path $B0Out 'log-files-before.csv'))
if ($B0Before.Count -ne 10) { throw "STOP: log-files-before.csv has $($B0Before.Count) rows, not 10." }
$B0Prof = $env:USERPROFILE; $B0User = $env:USERNAME
function Hide([string]$s) {
    if ($B0Prof) { $s = $s -ireplace [regex]::Escape($B0Prof), '%USERPROFILE%' }
    if ($B0User) { $s = $s -ireplace ('(?<![A-Za-z0-9])' + [regex]::Escape($B0User) + '(?![A-Za-z0-9])'), '%USERNAME%' }
    if ($s.Length -gt 160) { $s = $s.Substring(0, 160) + '...' }
    $s
}
function SW([string]$s, [string]$p) { $s.StartsWith($p, [StringComparison]::Ordinal) }
function Kind([string]$s) {
    if     (SW $s 'Error in bpy.app.handlers.')          { 'HandlerErr' }
    elseif (SW $s 'Traceback (most recent call last):')  { 'Traceback' }
    elseif (SW $s 'object address')                      { 'Dump' }
    elseif (SW $s 'lost sys.stderr')                     { 'LostStderr' }
    elseif (SW $s '  File "')                            { 'Frame' }
    elseif (SW $s '[fuzion-baseline] report:')           { 'Report' }
    else                                                 { 'Other' }
}
$B0Markers = 'Error in bpy.app.handlers.', 'Traceback (most recent call last):', 'object address',
             'object type name:', 'lost sys.stderr', 'Error in sys.excepthook', 'Exception ignored in', 'Exception in thread'
$B0Counts = [Collections.Generic.List[object]]::new()
$B0Lines  = [Collections.Generic.List[object]]::new()
foreach ($phase in $B0Phases) {
    foreach ($sdk in 'stock', 'fuzion') {
        $rel   = "goo-4.4.3-Goo-Engine\$sdk\$phase.log"
        $bytes = [IO.File]::ReadAllBytes((Join-Path $B0Source $rel))
        $hash  = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes))
        $prev  = @($B0Before | Where-Object { $_.SDK -eq $sdk -and $_.Phase -eq $phase })
        if ($prev.Count -ne 1 -or $hash -cne $prev[0].SHA256) { throw "STOP: $rel differs from step 2's SHA-256." }
        $parts = [Text.UTF8Encoding]::new($false, $true).GetString($bytes).Split("`n")
        $L = [Collections.Generic.List[object]]::new()
        for ($i = 0; $i -lt $parts.Count; $i++) {
            $p = $parts[$i]
            if ($i -eq $parts.Count - 1) { if ($p.Length -eq 0) { break }; $end = 'none' }
            elseif ($p.EndsWith("`r")) { $p = $p.Substring(0, $p.Length - 1); $end = 'CRLF' }
            else { $end = 'LF' }
            $L.Add([pscustomobject]@{ Text = $p; End = $end; Kind = (Kind $p) })
        }
        if ($L.Count -ne [int]$prev[0].Lines) { throw "STOP: $rel splits into $($L.Count) lines, not $($prev[0].Lines)." }
        $n = [ordered]@{}
        foreach ($k in 'Err0', 'Err0LF', 'Err1', 'Err1LF', 'ErrOther', 'TB', 'TBComplete', 'TBIncomplete', 'Dumps', 'DumpsLF',
                       'TypeNames', 'Lost', 'LostLF', 'TBorFrame', 'TBorFrameCRLF', 'Excepthook', 'Ignored', 'Thread', 'MidLine',
                       'ToDump', 'ToTraceback', 'ToHandlerErr', 'ToOther', 'ToEOF', 'CRLFToDump', 'LFToDump', 'CRLFNoDetail') { $n[$k] = 0 }
        $incomplete = @(); $report = 0; $reportEnd = ''
        for ($i = 0; $i -lt $L.Count; $i++) {
            $s = $L[$i].Text; $e = $L[$i].End; $k = $L[$i].Kind
            $next = if ($i + 1 -lt $L.Count) { $L[$i + 1] } else { $null }
            $nk = if ($next) { $next.Kind } else { 'EOF' }
            $mark = $null
            switch ($k) {
                'HandlerErr' {
                    $mark = $k
                    if     (SW $s 'Error in bpy.app.handlers.depsgraph_update_post[0]:') { $n['Err0']++; if ($e -eq 'LF') { $n['Err0LF']++ } }
                    elseif (SW $s 'Error in bpy.app.handlers.depsgraph_update_post[1]:') { $n['Err1']++; if ($e -eq 'LF') { $n['Err1LF']++ } }
                    else   { $n['ErrOther']++ }
                    switch ($nk) { 'Dump' { $n['ToDump']++ } 'Traceback' { $n['ToTraceback']++ } 'HandlerErr' { $n['ToHandlerErr']++ }
                                   'EOF' { $n['ToEOF']++ } default { $n['ToOther']++ } }
                    if ($nk -eq 'Dump') { if ($e -eq 'CRLF') { $n['CRLFToDump']++ } elseif ($e -eq 'LF') { $n['LFToDump']++ } }
                    elseif ($nk -ne 'Traceback' -and $e -eq 'CRLF') { $n['CRLFNoDetail']++ }
                }
                'Traceback' {
                    $mark = $k; $n['TB']++
                    if ($nk -eq 'Frame') { $n['TBComplete']++ } else { $n['TBIncomplete']++; $incomplete += "$($i + 1):$e" }
                }
                'Dump'       { $mark = $k; $n['Dumps']++; if ($e -eq 'LF') { $n['DumpsLF']++ } }
                'LostStderr' { $mark = $k; $n['Lost']++;  if ($e -eq 'LF') { $n['LostLF']++ } }
                'Report'     { $mark = $k; $report = $i + 1; $reportEnd = $e }
            }
            if ($k -eq 'Traceback' -or $k -eq 'Frame') { $n['TBorFrame']++; if ($e -eq 'CRLF') { $n['TBorFrameCRLF']++ } }
            if (SW $s 'object type name:')       { $mark = 'TypeName';   $n['TypeNames']++ }
            if (SW $s 'Error in sys.excepthook') { $mark = 'Excepthook'; $n['Excepthook']++ }
            if (SW $s 'Exception ignored in')    { $mark = 'Ignored';    $n['Ignored']++ }
            if (SW $s 'Exception in thread')     { $mark = 'Thread';     $n['Thread']++ }
            foreach ($m in $B0Markers) { if ($s.IndexOf($m, [StringComparison]::Ordinal) -gt 0) { $n['MidLine']++; $mark = 'MidLine' } }
            $last = ($i -eq $L.Count - 1)
            if ($mark -or $last) {
                $B0Lines.Add([pscustomobject]@{ SDK = $sdk; Phase = $phase; Line = $i + 1; Mark = $(if ($mark) { $mark } else { 'Other' })
                    End = $e; IsLast = $last; NextKind = $nk; NextEnd = $(if ($next) { $next.End } else { '' }); Text = (Hide $s) })
            }
        }
        $row = [ordered]@{ SDK = $sdk; Phase = $phase }
        foreach ($k in $n.Keys) { $row[$k] = $n[$k] }
        $row['AsS0'] = ($n['Err0'] -eq $B0S0[$phase][0] -and $n['Err1'] -eq $B0S0[$phase][1])
        $row['IncompleteAt'] = $incomplete -join ' '
        $row['ReportLine'] = $report; $row['ReportEnd'] = $reportEnd
        $row['ReportAsStep1'] = ($report -eq $B0Report["$sdk/$phase"])
        $row['LastLine'] = '{0} {1} {2}' -f $L.Count, $L[$L.Count - 1].Kind, $L[$L.Count - 1].End
        $B0Counts.Add([pscustomobject]$row)
    }
}
$B0Counts | Export-Csv -LiteralPath (Join-Path $B0Out 'step3-counts.csv') -Encoding utf8NoBOM
$B0Lines  | Export-Csv -LiteralPath (Join-Path $B0Out 'step3-lines.csv')  -Encoding utf8NoBOM
"All ten logs hash as in step 2: True"
"A. Handler-error lines, dumps and messages"
$B0Counts | Format-Table SDK, Phase, Err0, Err1, AsS0, Err0LF, Err1LF, ErrOther, Dumps, DumpsLF, TypeNames, Lost, LostLF,
    Excepthook, Ignored, Thread, MidLine -AutoSize | Out-String -Width 250
"B. Traceback headers and the end of each log"
$B0Counts | Format-Table SDK, Phase, TB, TBComplete, TBIncomplete, IncompleteAt, TBorFrame, TBorFrameCRLF,
    ReportLine, ReportEnd, ReportAsStep1, LastLine -AutoSize | Out-String -Width 250
"C. The line after each handler-error line"
$B0Counts | Format-Table SDK, Phase, ToDump, ToTraceback, ToHandlerErr, ToOther, ToEOF, CRLFToDump, LFToDump, CRLFNoDetail -AutoSize |
    Out-String -Width 250
"Handler counts equal the S0 scan in all ten logs: " + (@($B0Counts | Where-Object { -not $_.AsS0 }).Count -eq 0)
"report: lines where step 1 found them in all ten logs: " + (@($B0Counts | Where-Object { -not $_.ReportAsStep1 }).Count -eq 0)
"Rows written to step3-lines.csv: $($B0Lines.Count)"
$B0Csv = [IO.File]::ReadAllText((Join-Path $B0Out 'step3-lines.csv'))
"User profile path or user name left in step3-lines.csv: " + [bool](
    ($B0Prof -and $B0Csv.IndexOf($B0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
    ($B0User -and $B0Csv -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($B0User) + '(?![A-Za-z0-9])')))
"Files now in stage0b:"
Get-ChildItem -LiteralPath $B0Out -File | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
}
