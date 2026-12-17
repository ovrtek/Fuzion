# D-12g Stage 0c, step 3. Reads each of the 2,257 logs once, checks it
# against step 2's SHA-256 and line count, classifies every line, and tests
# the Stage 0b rules on it. Writes three files to C:\Fuzion\D12Diag\stage0c:
#   step3-logs.csv       one row per log: counts, end state, each rule's result
#   step3-anomalies.csv  every break of a rule and every unexpected line, sanitised
#                        (at most 50 rows a log; the rest are counted in step3-logs.csv)
#   step3-types.csv      exception types in object dumps and complete tracebacks
# Labels (they describe line order only; they assume no cause):
#   handler line  "Error in bpy.app.handlers.<name>[<n>]:"
#   fresh line    a CRLF handler line followed by a complete traceback (P)
#                 or by an object dump (F-CRLF, Stage 0b's H)
#   F-LF          an LF handler line followed by an object dump (Stage 0b's E pairs)
#   no-detail     a CRLF handler line followed by neither (Stage 0b's copies)
#   pending       after F-CRLF one incomplete header is expected later; after
#                 F-LF one no-detail copy of the same handler line. Each header or
#                 copy is matched to the oldest pending item of its kind; a match
#                 that skips an older pending item is recorded as out of order
# Rules tested:
#   last-event rule  last fresh or F-LF event before report: -> end state
#                    (none or P -> A, F-LF -> B, F-CRLF -> C)
#   pending rule     the lines after report: are exactly what was pending there
# The results folders are only read. Nothing is written unless every log
# matches step 2.
& {
$ErrorActionPreference = 'Stop'
$C0Base   = 'C:\Fuzion'
$C0Stage0 = Join-Path $C0Base 'D12Diag\stage0'
$C0Out    = Join-Path $C0Base 'D12Diag\stage0c'
$C0New    = 'step3-logs.csv', 'step3-anomalies.csv', 'step3-types.csv'
$C0Have   = 'before-fingerprints.csv', 'log-files-before.csv'
$C0ExpectLogs = 2257
$C0Cap    = 50
$C0MemMsg = 'MemoryError("couldn''t create BPy_rna object")'
$C0Seen0b = "0|CRLF|MemoryError|$C0MemMsg", '0|LF|RecursionError|', '1|LF|MemoryError|'
$C0HeRx   = [regex]'^Error in bpy\.app\.handlers\.(\w+)\[(\d+)\]:$'
$C0ErrRx  = [regex]'^(?i:error)\b'
$C0ExcRx  = [regex]'^(?:[A-Za-z_][A-Za-z0-9_]*\.)*[A-Za-z0-9_]*(?:Error|Exception|Exit|Interrupt)(?::.*)?$'
$C0WarnRx = [regex]'\b[A-Z][A-Za-z]*Warning: '
$C0MidRx  = [regex]'.(Error in bpy\.app\.handlers\.|Traceback \(most recent call last\):|object address|lost sys\.stderr|Error in sys\.excepthook|Exception ignored in|Exception in thread|\[fuzion-baseline\] report:)'
$C0Chain  = 'During handling of the above exception, another exception occurred:', 'The above exception was the direct cause of the following exception:'
$ord = [StringComparison]::Ordinal

foreach ($f in $C0New) {
    if (Test-Path -LiteralPath (Join-Path $C0Out $f)) { throw "STOP: $f already exists in stage0c. Do not delete it; report this." }
}
$C0Names = [string[]]@(Get-ChildItem -LiteralPath $C0Out -Force | ForEach-Object Name)
[Array]::Sort($C0Names, [StringComparer]::Ordinal)
if (($C0Names -join '|') -cne ($C0Have -join '|')) { throw "STOP: stage0c does not hold exactly step 2's two files. Found: $($C0Names -join ', ')" }
$C0Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
if ($C0Running -ne 0) { throw "STOP: Blender or Krom is running ($C0Running processes)." }
$C0Before = @(Import-Csv -LiteralPath (Join-Path $C0Out 'log-files-before.csv'))
if ($C0Before.Count -ne $C0ExpectLogs) { throw "STOP: log-files-before.csv has $($C0Before.Count) rows, not $C0ExpectLogs." }
$C0S0 = @{}
foreach ($r in Import-Csv -LiteralPath (Join-Path $C0Stage0 'log-audit.csv')) {
    $C0S0["$($r.Folder)|$($r.SDK)|$($r.Phase)"] =
        if ($r.EOFHeader -ceq 'False' -and $r.PostReportLines -ceq '0') { 'A' }
        elseif ($r.EOFHeader -ceq 'False' -and $r.PostReportLines -ceq '2') { 'B' }
        elseif ($r.EOFHeader -ceq 'True' -and $r.PostReportLines -ceq '1') { 'C' }
        else { 'other' }
}
if ($C0S0.Count -ne $C0ExpectLogs) { throw "STOP: log-audit.csv has $($C0S0.Count) distinct logs, not $C0ExpectLogs." }

$C0Prof = $env:USERPROFILE; $C0User = $env:USERNAME
function Hide([string]$s) {
    if ($C0Prof) { $s = $s -ireplace [regex]::Escape($C0Prof), '%USERPROFILE%' }
    if ($C0User) { $s = $s -ireplace ('(?<![A-Za-z0-9])' + [regex]::Escape($C0User) + '(?![A-Za-z0-9])'), '%USERNAME%' }
    if ($s.Length -gt 160) { $s = $s.Substring(0, 160) + '...' }
    $s
}
function Val([string]$s) { $y = $s.IndexOf(':'); if ($y -lt 0) { '' } else { $s.Substring($y + 1).Trim() } }
function Ending([int]$i) { if ($CR[$i]) { 'CRLF' } else { 'LF' } }
function Anom([int]$line, [string]$rule, [string]$detail) {
    $LA.Add([pscustomobject]@{
        Folder = $rec.Folder; SDK = $rec.SDK; Phase = $rec.Phase; Line = $line + 1; Rule = $rule; Detail = (Hide $detail)
        Prev = $(if ($line -ge 1 -and $line - 1 -lt $n) { Hide $Txt[$line - 1] } else { '' })
        Text = $(if ($line -ge 0 -and $line -lt $n) { Hide $Txt[$line] } else { '' })
        Next = $(if ($line -ge 0 -and $line + 1 -lt $n) { Hide $Txt[$line + 1] } else { '' })
        Seq  = $LA.Count
    })
}
$C0Types = [Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
function AddType([string]$src, [string]$after, [string]$type, [string]$detail) {
    $detail = Hide $detail
    $key = "$src|$after|$type|$detail"
    if (-not $C0Types.ContainsKey($key)) {
        $C0Types[$key] = [pscustomobject]@{ Source = $src; After = $after; Type = $type; Detail = $detail; Fuzion = 0; Stock = 0; Previous = 0; Total = 0 }
    }
    $v = $C0Types[$key]; $v.Total++
    switch ($rec.SDK) { 'fuzion' { $v.Fuzion++ } 'stock' { $v.Stock++ } default { $v.Previous++ } }
}

$C0Strict = [Text.UTF8Encoding]::new($false, $true)
$C0Rows = [Collections.Generic.List[object]]::new()
$C0Anom = [Collections.Generic.List[object]]::new()
$C0Clock = [Diagnostics.Stopwatch]::StartNew()

foreach ($rec in $C0Before) {
    $bytes = [IO.File]::ReadAllBytes((Join-Path $C0Base $rec.RelativePath))
    if ([Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes)) -cne $rec.SHA256) {
        throw "STOP: $($rec.RelativePath) differs from step 2's SHA-256."
    }
    $parts = $C0Strict.GetString($bytes).Split("`n")
    $n = $parts.Count
    if ($parts[$n - 1].Length -eq 0) { $n-- }
    if ($n -ne [int]$rec.Lines) { throw "STOP: $($rec.RelativePath) has $n lines, not $($rec.Lines) as in step 2." }
    $Txt = [string[]]::new($n); $CR = [bool[]]::new($n); $Kind = [string[]]::new($n); $HN = [string[]]::new($n)
    $Det = [string[]]::new($n); $Used = [bool[]]::new($n)
    $LA = [Collections.Generic.List[object]]::new()
    $cnt = [ordered]@{ HE0 = 0; HE0LF = 0; HE1 = 0; HE1LF = 0; HEOther = 0; Warnings = 0; EnvmapLines = 0; CMFTLines = 0 }
    $envFirst = -1; $cmftFirst = -1
    $reports = [Collections.Generic.List[int]]::new()

    # Pass 1: line kinds.
    for ($i = 0; $i -lt $n; $i++) {
        $p = $parts[$i]
        if ($p.Length -gt 0 -and [int]$p[$p.Length - 1] -eq 13) { $s = $p.Substring(0, $p.Length - 1); $CR[$i] = $true } else { $s = $p }
        $Txt[$i] = $s
        if ($s.StartsWith('Error in bpy.app.handlers.', $ord)) {
            $m = $C0HeRx.Match($s)
            if ($m.Success) {
                $Kind[$i] = 'HE'; $nm = $m.Groups[1].Value; $ix = $m.Groups[2].Value
                if ($nm -ceq 'depsgraph_update_post' -and ($ix -ceq '0' -or $ix -ceq '1')) {
                    $HN[$i] = $ix; $cnt["HE$ix"]++; if (-not $CR[$i]) { $cnt["HE${ix}LF"]++ }
                } else { $HN[$i] = "$nm[$ix]"; $cnt['HEOther']++; Anom $i 'OtherHandlerLine' '' }
            } else { $Kind[$i] = 'HV'; Anom $i 'HandlerLineVariant' '' }
        }
        elseif ($s -ceq 'Traceback (most recent call last):') { $Kind[$i] = 'TB' }
        elseif ($s.StartsWith('Traceback (most recent call last):', $ord)) { $Kind[$i] = 'TV'; Anom $i 'TracebackHeaderVariant' '' }
        elseif ($s.StartsWith('  File "', $ord)) { $Kind[$i] = 'FR' }
        elseif ($s.StartsWith('  ', $ord)) { $Kind[$i] = 'IN' }
        elseif ($s.StartsWith('object address', $ord)) { $Kind[$i] = 'DA' }
        elseif ($s.StartsWith('object refcount', $ord)) { $Kind[$i] = 'DR' }
        elseif ($s.StartsWith('object type name:', $ord)) { $Kind[$i] = 'DN' }
        elseif ($s.StartsWith('object type', $ord)) { $Kind[$i] = 'DT' }
        elseif ($s.StartsWith('object repr', $ord)) { $Kind[$i] = 'DP' }
        elseif ($s.StartsWith('lost sys.stderr', $ord)) { $Kind[$i] = 'LS' }
        elseif ($s.StartsWith('[fuzion-baseline] report:', $ord)) { $Kind[$i] = 'RP'; $reports.Add($i) }
        elseif ($s.StartsWith('Error in sys.excepthook', $ord)) { $Kind[$i] = 'XH'; Anom $i 'ExcepthookLine' '' }
        elseif ($s.StartsWith('Original exception was', $ord)) { $Kind[$i] = 'XO'; Anom $i 'OriginalExceptionLine' '' }
        elseif ($s.StartsWith('Exception ignored in', $ord)) { $Kind[$i] = 'XI'; Anom $i 'ExceptionIgnoredLine' '' }
        elseif ($s.StartsWith('Exception in thread', $ord)) { $Kind[$i] = 'XT'; Anom $i 'ExceptionInThreadLine' '' }
        elseif ($s.StartsWith('Fatal Python error', $ord)) { $Kind[$i] = 'XF'; Anom $i 'FatalErrorLine' '' }
        elseif ($C0ErrRx.IsMatch($s)) { $Kind[$i] = 'XE' }
        elseif ($C0ExcRx.IsMatch($s)) { $Kind[$i] = 'XB' }
        else { $Kind[$i] = 'O' }
        if ($C0WarnRx.IsMatch($s)) { $cnt['Warnings']++ }
        if ($s.IndexOf('_arm_envmap_render', $ord) -ge 0) { $cnt['EnvmapLines']++; if ($envFirst -lt 0) { $envFirst = $i } }
        if ($s.IndexOf('CMFT info:', $ord) -ge 0) { $cnt['CMFTLines']++; if ($cmftFirst -lt 0) { $cmftFirst = $i } }
        $m = $C0MidRx.Match($s)
        if ($m.Success) { Anom $i 'MidLineMarker' $m.Groups[1].Value }
    }
    $rp = if ($reports.Count -gt 0) { $reports[$reports.Count - 1] } else { $n }
    if ($reports.Count -ne 1) { Anom $(if ($reports.Count) { $reports[0] } else { -1 }) 'ReportCount' "$($reports.Count) report: lines" }
    if ($reports.Count -gt 0 -and -not $CR[$rp]) { Anom $rp 'ReportLF' '' }

    # Pass 2: tracebacks. Complete = the header is followed by a frame line.
    $tbComplete = 0; $tbIncomplete = 0; $tbChained = 0; $Complete = @{}
    for ($i = 0; $i -lt $n; $i++) {
        if ($Kind[$i] -cne 'TB') { continue }
        if ($i + 1 -lt $n -and $Kind[$i + 1] -ceq 'FR') {
            $tbComplete++; $Complete[$i] = $true
            $j = $i + 1
            while ($j -lt $n -and ($Kind[$j] -ceq 'FR' -or $Kind[$j] -ceq 'IN')) { $j++ }
            $last = $j
            if ($j -lt $n -and $Kind[$j] -cnotin 'HE', 'HV', 'TB', 'TV', 'RP', 'DA', 'LS') { $exc = $Txt[$j]; $Used[$j] = $true }
            else { $exc = '<missing>'; $last = $j - 1; Anom $i 'TracebackWithoutExceptionLine' '' }
            $lf = 0; for ($y = $i; $y -le $last; $y++) { if (-not $CR[$y]) { $lf++ } }
            if ($lf -gt 0) { Anom $i 'TracebackLF' "$lf of $($last - $i + 1) lines end in LF" }
            if ($i -gt 0 -and $Kind[$i - 1] -ceq 'HE') { $after = "HE$($HN[$i - 1]) $(Ending ($i - 1))" }
            elseif ($i -ge 2 -and $Txt[$i - 1] -ceq '' -and $C0Chain -ccontains $Txt[$i - 2]) { $after = 'chained'; $tbChained++ }
            else { $after = 'not after a handler line'; Anom $i 'TracebackOutsideHandler' $exc }
            $c = $exc.IndexOf(':')
            AddType 'traceback' $after $(if ($c -gt 0) { $exc.Substring(0, $c) } else { $exc }) $exc
        } else {
            $tbIncomplete++; $Complete[$i] = $false
            if (-not $CR[$i]) { Anom $i 'HeaderLF' '' }
        }
    }

    # Pass 3: object dumps and lost sys.stderr lines.
    $nDumps = 0; $nLost = 0; $Dump = @{}
    $dt = [ordered]@{ MemMsg = 0; MemEmpty = 0; RecEmpty = 0; Other = 0 }
    for ($i = 0; $i -lt $n; $i++) {
        if ($Kind[$i] -ceq 'LS') {
            $nLost++
            if ($CR[$i]) { Anom $i 'LostCRLF' '' }
            if ($i -lt 1 -or $Kind[$i - 1] -cne 'DP') { Anom $i 'LostWithoutDump' '' }
            continue
        }
        if ($Kind[$i] -cne 'DA') { continue }
        $nDumps++
        $shape = ($i + 5 -lt $n -and $Kind[$i + 1] -ceq 'DR' -and $Kind[$i + 2] -ceq 'DT' -and $Kind[$i + 3] -ceq 'DN' -and $Kind[$i + 4] -ceq 'DP' -and $Kind[$i + 5] -ceq 'LS')
        $lf = $true; for ($y = $i; $y -le $i + 4 -and $y -lt $n; $y++) { if ($CR[$y]) { $lf = $false } }
        if (-not $shape -or -not $lf) { Anom $i 'DumpShape' "five object lines then lost sys.stderr: $shape; object lines all LF: $lf" }
        $type = if ($i + 3 -lt $n -and $Kind[$i + 3] -ceq 'DN') { Val $Txt[$i + 3] } else { '?' }
        $repr = if ($i + 4 -lt $n -and $Kind[$i + 4] -ceq 'DP') { Val $Txt[$i + 4] } else { '?' }
        $Dump[$i] = @{ Type = $type; Repr = $repr; Lost = $(if ($shape) { $i + 5 } else { -1 }) }
        if ($type -ceq 'MemoryError' -and $repr -ceq $C0MemMsg) { $dt['MemMsg']++ }
        elseif ($type -ceq 'MemoryError' -and $repr -ceq '') { $dt['MemEmpty']++ }
        elseif ($type -ceq 'RecursionError' -and $repr -ceq '') { $dt['RecEmpty']++ }
        else { $dt['Other']++ }
        if ($i -gt 0 -and $Kind[$i - 1] -ceq 'HE') {
            $after = "HE$($HN[$i - 1]) $(Ending ($i - 1))"
            if ($C0Seen0b -cnotcontains "$($HN[$i - 1])|$(Ending ($i - 1))|$type|$repr") { Anom $i 'DumpTypeUnseen' "$after, $type, $repr" }
        } else { $after = 'not after a handler line'; Anom $i 'DumpOutsideHandler' '' }
        AddType 'dump' $after $type $repr
    }

    # Pass 4: other exception-like lines not part of a complete traceback.
    for ($i = 0; $i -lt $n; $i++) {
        if ($Used[$i]) { continue }
        if ($Kind[$i] -ceq 'XE') { Anom $i 'OtherErrorLine' '' }
        elseif ($Kind[$i] -ceq 'XB') { Anom $i 'BareExceptionLine' '' }
    }

    # Pass 5: handler events in order, and the pending queue.
    $ev = [ordered]@{ P = 0; FCRLF = 0; FLF = 0; NoDetail = 0; NoDetailBeforeHeader = 0; NoDetailBeforeOther = 0; LFOther = 0 }
    $hdr = [ordered]@{ LinkedMid = 0; LinkedMidAfterLost = 0; LinkedEnd = 0; OutOfOrder = 0; Unlinked = 0; LinkedNotMemMsg0 = 0; FallbackWithoutHeader = 0 }
    $cop = [ordered]@{ Matched = 0; OutOfOrder = 0; Unmatched = 0; LFWithoutCopy = 0 }
    $Queue = [Collections.Generic.List[object]]::new()
    $released = [Collections.Generic.List[int]]::new()
    $held = 0; $lastEv = 'none'; $lastEvLine = -1; $pendingAtReport = $null; $handlerAfterRender = 0
    $seq = [Collections.Generic.List[string]]::new()
    for ($i = 0; $i -le $n; $i++) {
        if ($i -eq $rp -and $null -eq $pendingAtReport) {
            $pendingAtReport = @(foreach ($qi in $Queue) { if ($qi.Tok -ceq 'H') { 'TB-' } else { "$($qi.Tok)c" } }) -join ','
        }
        if ($i -eq $n) { break }
        if ($Kind[$i] -ceq 'HE') {
            $idx = $HN[$i]
            if ($i -lt $rp -and $envFirst -ge 0 -and $i -gt $envFirst) { $handlerAfterRender++ }
            $nk = if ($i + 1 -lt $n) { $Kind[$i + 1] } else { 'EOF' }
            $d = if ($nk -ceq 'TB') { if ($Complete[$i + 1]) { 'P' } else { 'T' } }
                 elseif ($nk -ceq 'DA') { 'F' }
                 elseif ($nk -ceq 'HE' -or $nk -ceq 'HV' -or $nk -ceq 'RP' -or $nk -ceq 'EOF') { 'N' }
                 else { 'X' }
            $Det[$i] = $d
            if ($CR[$i] -and ($d -ceq 'P' -or $d -ceq 'F')) {
                if ($Queue.Count -gt 0) { $held++; Anom $i 'HeldAcrossFreshLine' "pending: $(@($Queue | ForEach-Object { $_.Tok }) -join ',')" }
                if ($d -ceq 'P') { $ev['P']++; $tok = "P$idx" }
                else {
                    $ev['FCRLF']++; $tok = "H$idx"; $x = $Dump[$i + 1]
                    $Queue.Add(@{ Tok = 'H'; Line = $i; Lost = $x.Lost; MemMsg0 = ($idx -ceq '0' -and $x.Type -ceq 'MemoryError' -and $x.Repr -ceq $C0MemMsg) })
                }
                if ($i -lt $rp) { $lastEv = if ($d -ceq 'P') { 'P' } else { 'F-CRLF' }; $lastEvLine = $i }
            }
            elseif ($CR[$i]) {
                $ev['NoDetail']++; $tok = "c$idx"
                if ($d -ceq 'T') { $ev['NoDetailBeforeHeader']++ }
                if ($d -ceq 'X') { $ev['NoDetailBeforeOther']++; Anom $i 'NoDetailBeforeOther' '' }
                $at = -1; for ($y = 0; $y -lt $Queue.Count; $y++) { if ($Queue[$y].Tok -ceq "E$idx") { $at = $y; break } }
                if ($at -ge 0) {
                    if ($at -gt 0) { $cop['OutOfOrder']++; Anom $i 'CopyOutOfOrder' "pending: $(@($Queue | ForEach-Object { $_.Tok }) -join ',')" }
                    $Queue.RemoveAt($at); $cop['Matched']++; $released.Add($i)
                }
                else { $cop['Unmatched']++; Anom $i 'UnmatchedCopy' "pending: $(@($Queue | ForEach-Object { $_.Tok }) -join ',')" }
            }
            elseif ($d -ceq 'F') {
                $ev['FLF']++; $tok = "L$idx"; $Queue.Add(@{ Tok = "E$idx"; Line = $i })
                if ($i -lt $rp) { $lastEv = 'F-LF'; $lastEvLine = $i }
            }
            else {
                $ev['LFOther']++; $tok = "l$idx"; Anom $i 'UnexpectedLFHandlerLine' "followed by $d"
                if ($i -lt $rp) { $lastEv = "LF-$d"; $lastEvLine = $i }
            }
            if ($i -lt $rp) { $seq.Add($tok) }
        }
        elseif ($Kind[$i] -ceq 'TB' -and -not $Complete[$i]) {
            if ($i -lt $rp) { $seq.Add('h') }
            $at = -1; for ($y = 0; $y -lt $Queue.Count; $y++) { if ($Queue[$y].Tok -ceq 'H') { $at = $y; break } }
            if ($at -ge 0) {
                if ($at -gt 0) { $hdr['OutOfOrder']++; Anom $i 'HeaderOutOfOrder' "pending: $(@($Queue | ForEach-Object { $_.Tok }) -join ',')" }
                $h = $Queue[$at]; $Queue.RemoveAt($at); $released.Add($i)
                if ($i -lt $rp) { $hdr['LinkedMid']++; if ($h.Lost -ge 0 -and $i -eq $h.Lost + 1) { $hdr['LinkedMidAfterLost']++ } }
                else { $hdr['LinkedEnd']++ }
                if (-not $h.MemMsg0) { $hdr['LinkedNotMemMsg0']++; Anom $i 'LinkedHeaderNotMemMsg0' "handler line $($h.Line + 1)" }
            } else { $hdr['Unlinked']++; Anom $i 'UnlinkedHeader' "pending: $(@($Queue | ForEach-Object { $_.Tok }) -join ',')" }
        }
    }
    foreach ($qi in $Queue) {
        if ($qi.Tok -ceq 'H') { $hdr['FallbackWithoutHeader']++; Anom $qi.Line 'FallbackWithoutHeader' '' }
        else { $cop['LFWithoutCopy']++; Anom $qi.Line 'LFLineWithoutCopy' '' }
    }
    # The line after each run of released lines.
    $rel = [ordered]@{ BeforeFreshLine = 0; AtEnd = 0; BeforeOther = 0 }
    $isRel = [Collections.Generic.HashSet[int]]::new()
    foreach ($r in $released) { $null = $isRel.Add($r) }
    foreach ($r in $released) {
        if ($isRel.Contains($r + 1)) { continue }
        if ($r + 1 -ge $n) { $rel['AtEnd']++ }
        elseif ($Kind[$r + 1] -ceq 'HE' -and $CR[$r + 1] -and ($Det[$r + 1] -ceq 'P' -or $Det[$r + 1] -ceq 'F')) { $rel['BeforeFreshLine']++ }
        else { $rel['BeforeOther']++; Anom ($r + 1) 'ReleaseBeforeOther' '' }
    }
    # End state: tokens for the lines after the last report: line.
    $tokens = [Collections.Generic.List[string]]::new()
    for ($i = $rp + 1; $i -lt $n; $i++) {
        $y = $Kind[$i]
        if ($y -ceq 'FR' -or $y -ceq 'IN' -or $Used[$i]) { continue }
        if ($y -ceq 'HE') {
            $tokens.Add("E$($HN[$i])" + $(if (-not $CR[$i]) { 'l' } elseif ($Det[$i] -ceq 'P' -or $Det[$i] -ceq 'F') { 'f' } else { 'c' }))
        }
        elseif ($y -ceq 'TB') { $tokens.Add($(if ($Complete[$i]) { 'TB+' } else { 'TB-' })) }
        else { $tokens.Add($y) }
    }
    $sig = $tokens -join ','
    $end = if ($reports.Count -eq 0) { 'NoReport' } else { switch -CaseSensitive ($sig) { '' { 'A' } 'E0c,E1c' { 'B' } 'TB-' { 'C' } default { 'Other' } } }
    $pred = switch -CaseSensitive ($lastEv) { 'none' { 'A' } 'P' { 'A' } 'F-LF' { 'B' } 'F-CRLF' { 'C' } default { '?' } }
    $s0 = $C0S0["$($rec.Folder)|$($rec.SDK)|$($rec.Phase)"]
    if ($null -eq $s0) { $s0 = 'missing' }
    $pendingRule = ($pendingAtReport -ceq $sig)
    if ($end -cne $s0) { Anom $rp 'EndDiffersFromStage0' "now $end ($sig), Stage 0 $s0" }
    if ($pred -cne $end) { Anom $lastEvLine 'LastEventRuleBreak' "last event $lastEv predicts $pred; end $end ($sig)" }
    if (-not $pendingRule) { Anom $rp 'PendingRuleBreak' "pending at report: '$pendingAtReport'; after report: '$sig'" }
    if ($sig.Length -gt 200) { $sig = $sig.Substring(0, 200) + '...' }

    foreach ($a in @($LA | Sort-Object Line, Seq | Select-Object -First $C0Cap)) {
        $C0Anom.Add([pscustomobject]@{ Folder = $a.Folder; SDK = $a.SDK; Phase = $a.Phase; Line = $a.Line; Rule = $a.Rule; Detail = $a.Detail
                                       Prev = $a.Prev; Text = $a.Text; Next = $a.Next })
    }
    $row = [ordered]@{
        Folder = $rec.Folder; SDK = $rec.SDK; Phase = $rec.Phase; Lines = $n
        ReportLine = $(if ($reports.Count) { $rp + 1 } else { 0 }); ReportCount = $reports.Count
        Stage0End = $s0; End = $end; EndSig = $sig; EndAsStage0 = ($end -ceq $s0)
        LastEvent = $lastEv; LastEventLine = $lastEvLine + 1; LastEventPredicts = $pred; LastEventRule = ($pred -ceq $end)
        PendingAtReport = $pendingAtReport; PendingRule = $pendingRule
    }
    foreach ($x in 'HE0', 'HE0LF', 'HE1', 'HE1LF', 'HEOther') { $row[$x] = $cnt[$x] }
    foreach ($x in $ev.Keys) { $row[$x] = $ev[$x] }
    $row['TBComplete'] = $tbComplete; $row['TBChained'] = $tbChained; $row['TBIncomplete'] = $tbIncomplete
    $row['Dumps'] = $nDumps; $row['Lost'] = $nLost
    foreach ($x in $dt.Keys) { $row["Dump$x"] = $dt[$x] }
    foreach ($x in $hdr.Keys) { $row["Headers$x"] = $hdr[$x] }
    foreach ($x in $cop.Keys) { $row["Copies$x"] = $cop[$x] }
    foreach ($x in $rel.Keys) { $row["Release$x"] = $rel[$x] }
    $row['HeldAcrossFreshLine'] = $held
    $row['EventsBeforeReport'] = $seq -join ','
    $row['EnvmapLines'] = $cnt['EnvmapLines']; $row['EnvmapFirst'] = $envFirst + 1
    $row['CMFTLines'] = $cnt['CMFTLines']; $row['CMFTFirst'] = $cmftFirst + 1
    $row['HandlerLinesAfterRenderStart'] = $handlerAfterRender
    $row['Warnings'] = $cnt['Warnings']
    $row['Anomalies'] = $LA.Count; $row['AnomaliesNotListed'] = [math]::Max(0, $LA.Count - $C0Cap)
    $C0Rows.Add([pscustomobject]$row)
}
$C0Seconds = [math]::Round($C0Clock.Elapsed.TotalSeconds)

# Write.
$C0Rows | Export-Csv -LiteralPath (Join-Path $C0Out 'step3-logs.csv') -Encoding utf8NoBOM
if ($C0Anom.Count -gt 0) { $C0Anom | Export-Csv -LiteralPath (Join-Path $C0Out 'step3-anomalies.csv') -Encoding utf8NoBOM }
else { [IO.File]::WriteAllText((Join-Path $C0Out 'step3-anomalies.csv'), '"Folder","SDK","Phase","Line","Rule","Detail","Prev","Text","Next"' + "`r`n") }
$C0TypeRows = @($C0Types.Values | Sort-Object Source, @{ Expression = 'Total'; Descending = $true }, After, Type, Detail)
$C0TypeRows | Export-Csv -LiteralPath (Join-Path $C0Out 'step3-types.csv') -Encoding utf8NoBOM
$C0Leak = $false
foreach ($f in $C0New) {
    $x = [IO.File]::ReadAllText((Join-Path $C0Out $f))
    if (($C0Prof -and $x.IndexOf($C0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
        ($C0User -and $x -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($C0User) + '(?![A-Za-z0-9])'))) { $C0Leak = $true }
}

# Console summary.
function Sum($col) { [int](($C0Rows | Measure-Object $col -Sum).Sum) }
function N($cond) { @($C0Rows | Where-Object $cond).Count }
function Ends($g) {
    'A {0,5}  B {1,5}  C {2,5}  Other {3,3}  NoReport {4,2}' -f @($g | Where-Object End -ceq 'A').Count, @($g | Where-Object End -ceq 'B').Count,
        @($g | Where-Object End -ceq 'C').Count, @($g | Where-Object End -ceq 'Other').Count, @($g | Where-Object End -ceq 'NoReport').Count
}
"PowerShell $($PSVersionTable.PSVersion); logs read: $($C0Rows.Count); all match step 2's SHA-256 and line counts: True; seconds: $C0Seconds"
""
"A. End states now, by Stage 0's end type"
foreach ($et in 'A', 'B', 'C', 'other') { $g = @($C0Rows | Where-Object Stage0End -ceq $et); '  Stage 0 {0,-5} {1,5} logs; now  {2}' -f $et, $g.Count, (Ends $g) }
'  All logs      {0,5};       now  {1}' -f $C0Rows.Count, (Ends $C0Rows)
"  End state equal to Stage 0's: $(N { $_.EndAsStage0 }) of $($C0Rows.Count)"
"  By folder:"
foreach ($fo in @($C0Rows | ForEach-Object Folder | Select-Object -Unique)) {
    $g = @($C0Rows | Where-Object Folder -ceq $fo); '    {0,-22} {1,4} logs  {2}  equal to Stage 0 {3,4}' -f $fo, $g.Count, (Ends $g), @($g | Where-Object EndAsStage0).Count
}
""
"B. Last fresh or F-LF event before report:, by end state now"
foreach ($e in @($C0Rows | ForEach-Object LastEvent | Sort-Object -Unique)) {
    $g = @($C0Rows | Where-Object LastEvent -ceq $e); '  {0,-8} {1,5} logs  {2}' -f $e, $g.Count, (Ends $g)
}
"  Last-event rule holds: $(N { $_.LastEventRule }) of $($C0Rows.Count)"
"  Pending rule holds:    $(N { $_.PendingRule }) of $($C0Rows.Count)"
"  Both hold:             $(N { $_.LastEventRule -and $_.PendingRule }) of $($C0Rows.Count)"
""
"C. Incomplete traceback headers: $(Sum TBIncomplete)"
"  Linked to an earlier F-CRLF fallback, before report: $(Sum HeadersLinkedMid) (directly after its lost sys.stderr: $(Sum HeadersLinkedMidAfterLost)); after report: $(Sum HeadersLinkedEnd); out of order: $(Sum HeadersOutOfOrder)"
"  Not linked to any fallback: $(Sum HeadersUnlinked); linked to a fallback that is not [0] with $C0MemMsg : $(Sum HeadersLinkedNotMemMsg0)"
"  F-CRLF fallbacks left without a header: $(Sum HeadersFallbackWithoutHeader)"
"  Logs whose only line after report: is an incomplete header (end C): $(N { $_.End -ceq 'C' })"
""
"D. LF handler lines with a dump (F-LF): $(Sum FLF); no-detail CRLF handler lines: $(Sum NoDetail)"
"  Matched to a pending F-LF line of the same handler: $(Sum CopiesMatched) (out of order: $(Sum CopiesOutOfOrder)); matching nothing: $(Sum CopiesUnmatched); F-LF lines never matched: $(Sum CopiesLFWithoutCopy)"
"  No-detail lines followed by an incomplete header: $(Sum NoDetailBeforeHeader); by another kind of line: $(Sum NoDetailBeforeOther)"
""
"E. The line after each run of linked headers and matched copies"
"  A fresh CRLF handler line: $(Sum ReleaseBeforeFreshLine); end of log: $(Sum ReleaseAtEnd); anything else: $(Sum ReleaseBeforeOther)"
"  Fresh CRLF handler lines written while something was pending: $(Sum HeldAcrossFreshLine)"
""
"F. Handler lines: [0] $(Sum HE0) (LF $(Sum HE0LF)), [1] $(Sum HE1) (LF $(Sum HE1LF)), other handlers $(Sum HEOther)"
"  Events: P $(Sum P), F-CRLF $(Sum FCRLF), F-LF $(Sum FLF), no-detail $(Sum NoDetail), LF without a dump $(Sum LFOther)"
"  Complete tracebacks $(Sum TBComplete) (chained $(Sum TBChained)); object dumps $(Sum Dumps); lost sys.stderr $(Sum Lost)"
"  Dumps: MemoryError with message $(Sum DumpMemMsg), MemoryError empty $(Sum DumpMemEmpty), RecursionError empty $(Sum DumpRecEmpty), other $(Sum DumpOther)"
""
"G. Exception types (step3-types.csv: $($C0TypeRows.Count) rows), most frequent first"
$C0TypeRows | Select-Object -First 20 | Format-Table Source, After, Type, Detail, Fuzion, Stock, Previous -AutoSize | Out-String -Width 250
"H. Anomalies by rule"
if ($C0Anom.Count -eq 0) { "  none" }
else {
    $C0Anom | Group-Object Rule | Sort-Object Name | ForEach-Object {
        '  {0,-30} {1,6} rows in {2,5} logs' -f $_.Name, $_.Count, @($_.Group | ForEach-Object { "$($_.Folder)|$($_.SDK)|$($_.Phase)" } | Sort-Object -Unique).Count
    }
}
"  Logs with any anomaly: $(N { $_.Anomalies -gt 0 }); anomalies in all: $(Sum Anomalies); not listed (over $C0Cap in a log): $(Sum AnomaliesNotListed)"
"  Lines with a Python warning (counted, not anomalies): $(Sum Warnings)"
""
"I. By SDK"
foreach ($sd in 'fuzion', 'stock', 'previous') {
    $g = @($C0Rows | Where-Object SDK -ceq $sd)
    '  {0,-9} {1,4} logs  {2}  both rules {3,4}  no anomaly {4,4}' -f $sd, $g.Count, (Ends $g),
        @($g | Where-Object { $_.LastEventRule -and $_.PendingRule }).Count, @($g | Where-Object Anomalies -eq 0).Count
}
$C0By = @{}; foreach ($r in $C0Rows) { $C0By["$($r.Folder)|$($r.SDK)|$($r.Phase)"] = $r }
foreach ($other in 'fuzion', 'previous') {
    $pairs = 0; $sameEnd = 0; $sameSeq = 0
    foreach ($r in $C0Rows) {
        if ($r.SDK -cne 'stock') { continue }
        $o = $C0By["$($r.Folder)|$other|$($r.Phase)"]
        if ($null -eq $o) { continue }
        $pairs++; if ($o.End -ceq $r.End) { $sameEnd++ }; if ($o.EventsBeforeReport -ceq $r.EventsBeforeReport) { $sameSeq++ }
    }
    "  stock and $other logs of the same folder and phase: $pairs pairs; same end state $sameEnd; same event order before report: $sameSeq"
}
""
"J. World render (_arm_envmap_render) and cmft (CMFT info:) lines, by end state now"
foreach ($e in 'A', 'B', 'C', 'Other', 'NoReport') {
    $g = @($C0Rows | Where-Object End -ceq $e)
    if ($g.Count -eq 0) { continue }
    '  {0,-8} {1,5} logs: with render lines {2,5}; with cmft lines {3,5}; with handler lines after the render starts {4,4}' -f $e, $g.Count,
        @($g | Where-Object EnvmapLines -gt 0).Count, @($g | Where-Object CMFTLines -gt 0).Count, @($g | Where-Object HandlerLinesAfterRenderStart -gt 0).Count
}
""
"User profile path or user name in the three new files: $C0Leak"
"Files now in stage0c:"
Get-ChildItem -LiteralPath $C0Out -File -Force | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
}
