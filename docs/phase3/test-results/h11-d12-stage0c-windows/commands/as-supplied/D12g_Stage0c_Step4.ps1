# D-12g Stage 0c, step 4. A read-only look at the three things flagged in step 3:
#   1. the "Error: Node type ... undefined" lines in the materials logs, checked
#      against the node_types section of each materials report.json
#   2. where every handler line falls relative to the World-render lines
#      (_arm_envmap_render) and the cmft lines (CMFT info:), with the nearest
#      ordinary output line before and after each handler line that comes after
#      the render starts
#   3. stock/fuzion and stock/previous logs of the same folder and phase: event
#      order, line counts, and the ordinary output lines found in only one of the two
# Ordinary output line: any line that is not a handler line, part of a traceback,
# an object dump line, lost sys.stderr or a report: line. Blank lines are counted
# apart. Comparisons use a normalised copy of each line: user profile and user name
# hidden, Windows paths -> <path>, long hex -> #, digit runs -> #.
# Positions are line order only. They say nothing about cause.
# The results folders are only read. Nothing is written unless every log matches
# step 2 and step 3's three files match the copies reviewed.
& {
$ErrorActionPreference = 'Stop'
$C0Base   = 'C:\Fuzion'
$C0Out    = Join-Path $C0Base 'D12Diag\stage0c'
$C0New    = 'step4-materials.csv', 'step4-render.csv', 'step4-render-events.csv', 'step4-render-shapes.csv',
            'step4-context.csv', 'step4-pairs.csv', 'step4-pair-lines.csv', 'step4-pair-shapes.csv'
$C0Have   = 'before-fingerprints.csv', 'log-files-before.csv', 'step3-anomalies.csv', 'step3-logs.csv', 'step3-types.csv'
$C0Step3  = [ordered]@{
    'step3-anomalies.csv' = '3959C4222F0D21F93D9F951A4849E562F36AC49F8D1CF49EFE4CEE8066BF7997'
    'step3-logs.csv'      = '266EC5434F017C7ED76F5E09188CF9F7FADC75892EAC8F3A4A8F068D920CB046'
    'step3-types.csv'     = '85E6AE36C687E6900A28C13050B5780DE6E7732C780A2F199106159A188803E5'
}
$C0ExpectLogs  = 2257
$C0CtxFolder   = 'TestResults-si-2b-r2'
$C0CtxControls = 'lit_s2r_sun_forward', 'identity_sun_forward'
$C0PairCap     = 200
$C0LcsCap      = 250000
$C0HeRx   = [regex]'^Error in bpy\.app\.handlers\.(\w+)\[(\d+)\]:$'
$C0NodeRx = [regex]'^Error: Node type (.+) undefined$'
$C0NtRx   = [regex]'(?m)^  "node_types": \{\r?$'
$C0PathRx = [regex]'(?i)(?<![A-Za-z0-9])[A-Z]:[\\/][^\s''"<>|,;()\[\]]*'
$C0HexRx  = [regex]'0x[0-9A-Fa-f]+|[0-9A-Fa-f]{12,}'
$C0DigRx  = [regex]'[0-9]+'
$ord = [StringComparison]::Ordinal

foreach ($f in $C0New) {
    if (Test-Path -LiteralPath (Join-Path $C0Out $f)) { throw "STOP: $f already exists in stage0c. Do not delete it; report this." }
}
$C0Names = [string[]]@(Get-ChildItem -LiteralPath $C0Out -Force | ForEach-Object Name)
[Array]::Sort($C0Names, [StringComparer]::Ordinal)
if (($C0Names -join '|') -cne ($C0Have -join '|')) { throw "STOP: stage0c does not hold exactly the five files of steps 2 and 3. Found: $($C0Names -join ', ')" }
foreach ($f in $C0Step3.Keys) {
    $h = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes((Join-Path $C0Out $f))))
    if ($h -cne $C0Step3[$f]) { throw "STOP: $f differs from the copy reviewed after step 3." }
}
$C0Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
if ($C0Running -ne 0) { throw "STOP: Blender or Krom is running ($C0Running processes)." }
$C0Before = @(Import-Csv -LiteralPath (Join-Path $C0Out 'log-files-before.csv'))
if ($C0Before.Count -ne $C0ExpectLogs) { throw "STOP: log-files-before.csv has $($C0Before.Count) rows, not $C0ExpectLogs." }
$C0S3 = @{}
foreach ($r in Import-Csv -LiteralPath (Join-Path $C0Out 'step3-logs.csv')) { $C0S3["$($r.Folder)|$($r.SDK)|$($r.Phase)"] = $r }
if ($C0S3.Count -ne $C0ExpectLogs) { throw "STOP: step3-logs.csv has $($C0S3.Count) distinct logs, not $C0ExpectLogs." }
foreach ($rec in $C0Before) {
    if (-not $C0S3.ContainsKey("$($rec.Folder)|$($rec.SDK)|$($rec.Phase)")) { throw "STOP: $($rec.RelativePath) has no row in step3-logs.csv." }
}

# What step 3 already tells: phases with handler lines after the render starts, and
# the stock/other pairs whose event order or end state differ (their lines are listed).
$C0PostPhases = @($C0S3.Values | Where-Object { [int]$_.HandlerLinesAfterRenderStart -gt 0 } | ForEach-Object Phase | Sort-Object -Unique)
$C0CtxPhases  = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach ($x in @($C0PostPhases) + @($C0CtxControls)) { $null = $C0CtxPhases.Add($x) }
$C0Listed   = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$C0NeedText = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
foreach ($r in $C0S3.Values) {
    if ($r.SDK -cne 'stock') { continue }
    foreach ($other in 'fuzion', 'previous') {
        $o = $C0S3["$($r.Folder)|$other|$($r.Phase)"]
        if ($null -eq $o) { continue }
        if ($o.EventsBeforeReport -cne $r.EventsBeforeReport -or $o.End -cne $r.End) {
            $null = $C0Listed.Add("$($r.Folder)|$other|$($r.Phase)")
            $null = $C0NeedText.Add("$($r.Folder)|stock|$($r.Phase)"); $null = $C0NeedText.Add("$($r.Folder)|$other|$($r.Phase)")
        }
    }
}

$C0Prof = $env:USERPROFILE; $C0User = $env:USERNAME
$C0ProfRx = if ($C0Prof) { [regex]::new([regex]::Escape($C0Prof), 'IgnoreCase') } else { $null }
$C0UserRx = if ($C0User) { [regex]::new('(?<![A-Za-z0-9])' + [regex]::Escape($C0User) + '(?![A-Za-z0-9])', 'IgnoreCase') } else { $null }
function HideFull([string]$s) {
    if ($C0ProfRx) { $s = $C0ProfRx.Replace($s, '%USERPROFILE%') }
    if ($C0UserRx) { $s = $C0UserRx.Replace($s, '%USERNAME%') }
    $s
}
function Cut([string]$s) { if ($s.Length -gt 160) { $s.Substring(0, 160) + '...' } else { $s } }
function Ending([int]$i) { if ($CR[$i]) { 'CRLF' } else { 'LF' } }
function KindName([int]$i) {
    switch -CaseSensitive ($Kind[$i]) {
        'HE' { 'handler' } 'HV' { 'handler variant' } 'TV' { 'traceback variant' } 'RP' { 'report' } 'LS' { 'lost sys.stderr' }
        'TB' { if ($Complete[$i]) { 'traceback' } else { 'incomplete header' } }
        { $_ -cin 'DA', 'DR', 'DT', 'DN', 'DP' } { 'dump' }
        default { if ($InTB[$i]) { 'traceback body' } elseif ($Txt[$i].Length -eq 0) { 'blank' } else { 'output' } }
    }
}
function JStr($el, [string]$name) {
    if ($el.ValueKind -ne [Text.Json.JsonValueKind]::Object) { return $null }
    foreach ($jp in $el.EnumerateObject()) {
        if ($jp.Name -ceq $name) {
            if ($jp.Value.ValueKind -eq [Text.Json.JsonValueKind]::String) { return $jp.Value.GetString() }
            return $jp.Value.GetRawText()
        }
    }
    $null
}
# Index of the brace that closes the JSON object opened at $start (strings and escapes respected).
function ObjEnd([string]$t, [int]$start) {
    $depth = 0; $inStr = $false; $chars = [char[]]('"', '\', '{', '}'); $z = $start
    while ($z -lt $t.Length) {
        $z = $t.IndexOfAny($chars, $z)
        if ($z -lt 0) { return -1 }
        $ch = $t[$z]
        if ($inStr) {
            if ($ch -ceq [char]'\') { $z += 2; continue }
            if ($ch -ceq [char]'"') { $inStr = $false }
        }
        elseif ($ch -ceq [char]'"') { $inStr = $true }
        elseif ($ch -ceq [char]'{') { $depth++ }
        elseif ($ch -ceq [char]'}') { $depth--; if ($depth -eq 0) { return $z } }
        $z++
    }
    -1
}
# Longest common subsequence of two lists of normalised lines, after trimming the
# common start and end. Returns which lines of each list are matched.
function DiffLines([string[]]$da, [string[]]$db) {
    $ma = [bool[]]::new($da.Length); $mb = [bool[]]::new($db.Length)
    $pre = 0
    while ($pre -lt $da.Length -and $pre -lt $db.Length -and [string]::Equals($da[$pre], $db[$pre])) { $ma[$pre] = $true; $mb[$pre] = $true; $pre++ }
    $suf = 0
    while ($suf -lt $da.Length - $pre -and $suf -lt $db.Length - $pre -and [string]::Equals($da[$da.Length - 1 - $suf], $db[$db.Length - 1 - $suf])) {
        $ma[$da.Length - 1 - $suf] = $true; $mb[$db.Length - 1 - $suf] = $true; $suf++
    }
    $nm = $da.Length - $pre - $suf; $nk = $db.Length - $pre - $suf; $capped = $false
    if ($nm -gt 0 -and $nk -gt 0) {
        if ([long]$nm * $nk -gt $C0LcsCap) { $capped = $true }
        else {
            $wd = $nk + 1; $tab = [int[]]::new(($nm + 1) * $wd)
            for ($x = $nm - 1; $x -ge 0; $x--) {
                for ($y = $nk - 1; $y -ge 0; $y--) {
                    if ([string]::Equals($da[$pre + $x], $db[$pre + $y])) { $tab[$x * $wd + $y] = $tab[($x + 1) * $wd + $y + 1] + 1 }
                    else {
                        $u = $tab[($x + 1) * $wd + $y]; $v = $tab[$x * $wd + $y + 1]
                        if ($u -ge $v) { $tab[$x * $wd + $y] = $u } else { $tab[$x * $wd + $y] = $v }
                    }
                }
            }
            $x = 0; $y = 0
            while ($x -lt $nm -and $y -lt $nk) {
                if ([string]::Equals($da[$pre + $x], $db[$pre + $y])) { $ma[$pre + $x] = $true; $mb[$pre + $y] = $true; $x++; $y++ }
                elseif ($tab[($x + 1) * $wd + $y] -ge $tab[$x * $wd + $y + 1]) { $x++ }
                else { $y++ }
            }
        }
    }
    @{ A = $ma; B = $mb; Capped = $capped }
}

$C0Strict = [Text.UTF8Encoding]::new($false, $true)
$C0Sha = [Security.Cryptography.SHA256]
$C0Logs = [Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
$C0Render = [Collections.Generic.List[object]]::new()
$C0Events = [Collections.Generic.List[object]]::new()
$C0Ctx = [Collections.Generic.List[object]]::new()
$C0Mat = [Collections.Generic.List[object]]::new()
$C0MatFiles = [Collections.Generic.List[object]]::new()
$C0Shapes = [Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
$C0NodeElsewhere = 0
$C0Clock = [Diagnostics.Stopwatch]::StartNew()
$li = 0

foreach ($rec in $C0Before) {
    $li++
    $key = "$($rec.Folder)|$($rec.SDK)|$($rec.Phase)"
    $s3 = $C0S3[$key]
    $bytes = [IO.File]::ReadAllBytes((Join-Path $C0Base $rec.RelativePath))
    if ([Convert]::ToHexString($C0Sha::HashData($bytes)) -cne $rec.SHA256) { throw "STOP: $($rec.RelativePath) differs from step 2's SHA-256." }
    $parts = $C0Strict.GetString($bytes).Split("`n")
    $n = $parts.Count
    if ($parts[$n - 1].Length -eq 0) { $n-- }
    if ($n -ne [int]$rec.Lines) { throw "STOP: $($rec.RelativePath) has $n lines, not $($rec.Lines) as in step 2." }
    $Txt = [string[]]::new($n); $CR = [bool[]]::new($n); $Kind = [string[]]::new($n); $HN = [string[]]::new($n)
    $Hid = [string[]]::new($n); $Nrm = [string[]]::new($n); $InTB = [bool[]]::new($n); $Complete = @{}
    $envFirst = -1; $envLast = -1; $envLines = 0; $cmftFirst = -1; $cmftLast = -1; $cmftLines = 0
    $reports = [Collections.Generic.List[int]]::new()

    # Line kinds (as in step 3), hidden and normalised text, markers.
    for ($i = 0; $i -lt $n; $i++) {
        $p = $parts[$i]
        if ($p.Length -gt 0 -and [int]$p[$p.Length - 1] -eq 13) { $s = $p.Substring(0, $p.Length - 1); $CR[$i] = $true } else { $s = $p }
        $Txt[$i] = $s
        if ($s.StartsWith('Error in bpy.app.handlers.', $ord)) {
            $m = $C0HeRx.Match($s)
            if ($m.Success) {
                $Kind[$i] = 'HE'; $nm = $m.Groups[1].Value; $ix = $m.Groups[2].Value
                $HN[$i] = if ($nm -ceq 'depsgraph_update_post' -and ($ix -ceq '0' -or $ix -ceq '1')) { $ix } else { "$nm[$ix]" }
            } else { $Kind[$i] = 'HV' }
        }
        elseif ($s -ceq 'Traceback (most recent call last):') { $Kind[$i] = 'TB' }
        elseif ($s.StartsWith('Traceback (most recent call last):', $ord)) { $Kind[$i] = 'TV' }
        elseif ($s.StartsWith('  File "', $ord)) { $Kind[$i] = 'FR' }
        elseif ($s.StartsWith('  ', $ord)) { $Kind[$i] = 'IN' }
        elseif ($s.StartsWith('object address', $ord)) { $Kind[$i] = 'DA' }
        elseif ($s.StartsWith('object refcount', $ord)) { $Kind[$i] = 'DR' }
        elseif ($s.StartsWith('object type name:', $ord)) { $Kind[$i] = 'DN' }
        elseif ($s.StartsWith('object type', $ord)) { $Kind[$i] = 'DT' }
        elseif ($s.StartsWith('object repr', $ord)) { $Kind[$i] = 'DP' }
        elseif ($s.StartsWith('lost sys.stderr', $ord)) { $Kind[$i] = 'LS' }
        elseif ($s.StartsWith('[fuzion-baseline] report:', $ord)) { $Kind[$i] = 'RP'; $reports.Add($i) }
        else { $Kind[$i] = 'O' }
        $hs = $s
        if ($C0ProfRx) { $hs = $C0ProfRx.Replace($hs, '%USERPROFILE%') }
        if ($C0UserRx) { $hs = $C0UserRx.Replace($hs, '%USERNAME%') }
        $Hid[$i] = $hs
        $Nrm[$i] = $C0DigRx.Replace($C0HexRx.Replace($C0PathRx.Replace($hs, '<path>'), '#'), '#').TrimEnd()
        if ($s.IndexOf('_arm_envmap_render', $ord) -ge 0) { $envLines++; if ($envFirst -lt 0) { $envFirst = $i }; $envLast = $i }
        if ($s.IndexOf('CMFT info:', $ord) -ge 0) { $cmftLines++; if ($cmftFirst -lt 0) { $cmftFirst = $i }; $cmftLast = $i }
    }
    $rp = if ($reports.Count -gt 0) { $reports[$reports.Count - 1] } else { $n }

    # Tracebacks: complete = header followed by a frame line; body and exception line marked.
    for ($i = 0; $i -lt $n; $i++) {
        if ($Kind[$i] -cne 'TB') { continue }
        if ($i + 1 -lt $n -and $Kind[$i + 1] -ceq 'FR') {
            $Complete[$i] = $true; $InTB[$i] = $true
            $j = $i + 1
            while ($j -lt $n -and ($Kind[$j] -ceq 'FR' -or $Kind[$j] -ceq 'IN')) { $InTB[$j] = $true; $j++ }
            if ($j -lt $n -and $Kind[$j] -cnotin 'HE', 'HV', 'TB', 'TV', 'RP', 'DA', 'LS') { $InTB[$j] = $true }
        } else { $Complete[$i] = $false }
    }
    # Line classes, nearest ordinary output lines.
    $isOut = [bool[]]::new($n); $nOut = 0; $nBlank = 0; $nExc = 0
    for ($i = 0; $i -lt $n; $i++) {
        if ($Kind[$i] -ceq 'RP') { continue }
        if ($InTB[$i] -or $Kind[$i] -cin 'HE', 'HV', 'TB', 'TV', 'DA', 'DR', 'DT', 'DN', 'DP', 'LS') { $nExc++ }
        elseif ($Txt[$i].Length -eq 0) { $nBlank++ }
        else { $isOut[$i] = $true; $nOut++ }
    }
    $prevOut = [int[]]::new($n); $nextOut = [int[]]::new($n)
    $last = -1; for ($i = 0; $i -lt $n; $i++) { $prevOut[$i] = $last; if ($isOut[$i]) { $last = $i } }
    $last = -1; for ($i = $n - 1; $i -ge 0; $i--) { $nextOut[$i] = $last; if ($isOut[$i]) { $last = $i } }

    # Events before report: (same tokens as step 3).
    $tok = [Collections.Generic.List[string]]::new(); $tokLine = [Collections.Generic.List[int]]::new()
    $Tk = [string[]]::new($n); $lastEvLine = -1
    for ($i = 0; $i -lt $rp; $i++) {
        if ($Kind[$i] -ceq 'HE') {
            $nk = if ($i + 1 -lt $n) { $Kind[$i + 1] } else { 'EOF' }
            $d = if ($nk -ceq 'TB') { if ($Complete[$i + 1]) { 'P' } else { 'T' } }
                 elseif ($nk -ceq 'DA') { 'F' }
                 elseif ($nk -cin 'HE', 'HV', 'RP', 'EOF') { 'N' }
                 else { 'X' }
            if ($CR[$i] -and $d -ceq 'P') { $t = 'P' } elseif ($CR[$i] -and $d -ceq 'F') { $t = 'H' } elseif ($CR[$i]) { $t = 'c' }
            elseif ($d -ceq 'F') { $t = 'L' } else { $t = 'l' }
            $Tk[$i] = "$t$($HN[$i])"; $tok.Add($Tk[$i]); $tokLine.Add($i)
            if ($t -cne 'c') { $lastEvLine = $i }
        }
        elseif ($Kind[$i] -ceq 'TB' -and -not $Complete[$i]) { $Tk[$i] = 'h'; $tok.Add('h'); $tokLine.Add($i) }
    }

    # Handler lines (all of them, as in step 3's count) relative to the render and cmft lines.
    $pos = [ordered]@{ HandlerBeforeReport = 0; HandlerBeforeRender = 0; HandlerInRenderSpan = 0; HandlerAfterRender = 0
                       HandlerBeforeCMFT = 0; HandlerInCMFTSpan = 0; HandlerAfterCMFT = 0; HandlerAfterReport = 0 }
    $afterRenderStart = 0
    for ($i = 0; $i -lt $n; $i++) {
        if ($Kind[$i] -cne 'HE') { continue }
        if ($i -gt $rp) { $pos.HandlerAfterReport++; continue }
        $pos.HandlerBeforeReport++
        $vr = ''; $vc = ''
        if ($envFirst -ge 0) {
            if ($i -lt $envFirst) { $pos.HandlerBeforeRender++; $vr = 'before render' }
            elseif ($i -le $envLast) { $pos.HandlerInRenderSpan++; $vr = 'inside render span' }
            else { $pos.HandlerAfterRender++; $vr = 'after render' }
        }
        if ($cmftFirst -ge 0) {
            if ($i -lt $cmftFirst) { $pos.HandlerBeforeCMFT++; $vc = 'before cmft' }
            elseif ($i -le $cmftLast) { $pos.HandlerInCMFTSpan++; $vc = 'inside cmft span' }
            else { $pos.HandlerAfterCMFT++; $vc = 'after cmft' }
        } else { $vc = 'no cmft lines' }
        if ($envFirst -ge 0 -and $i -gt $envFirst) {
            $afterRenderStart++
            $C0Events.Add([pscustomobject]@{
                Folder = $rec.Folder; SDK = $rec.SDK; Phase = $rec.Phase; End = $s3.End; Line = $i + 1; Handler = $HN[$i]; Ending = (Ending $i)
                Event = $Tk[$i]; IsLastEvent = ($i -eq $lastEvLine); VsRender = $vr; VsCMFT = $vc; LinesAfterLastRenderLine = $i - $envLast
                PrevOutputLine = $prevOut[$i] + 1; PrevOutput = $(if ($prevOut[$i] -ge 0) { Cut $Hid[$prevOut[$i]] } else { '' })
                PrevOutputShape = $(if ($prevOut[$i] -ge 0) { Cut $Nrm[$prevOut[$i]] } else { '' })
                NextOutputLine = $nextOut[$i] + 1; NextOutput = $(if ($nextOut[$i] -ge 0) { Cut $Hid[$nextOut[$i]] } else { '' })
            })
        }
    }
    $otherInRender = 0; if ($envFirst -ge 0) { for ($i = $envFirst; $i -le $envLast; $i++) { if ($Txt[$i].IndexOf('_arm_envmap_render', $ord) -lt 0) { $otherInRender++ } } }
    $otherInCMFT = 0; if ($cmftFirst -ge 0) { for ($i = $cmftFirst; $i -le $cmftLast; $i++) { if ($Txt[$i].IndexOf('CMFT info:', $ord) -lt 0) { $otherInCMFT++ } } }

    # Output-line shapes around the render and cmft blocks.
    $tail = [math]::Max($envLast, $cmftLast)
    for ($i = 0; $i -lt $rp; $i++) {
        if (-not $isOut[$i]) { continue }
        $cat = $null
        if ($Txt[$i].IndexOf('_arm_envmap_render', $ord) -ge 0) { $cat = '1 render line' }
        elseif ($Txt[$i].IndexOf('CMFT info:', $ord) -ge 0) { $cat = '4 cmft line' }
        elseif ($envFirst -ge 0 -and $i -gt $envFirst -and $i -lt $envLast) { $cat = '2 other line inside render span' }
        elseif ($cmftFirst -ge 0 -and $i -gt $cmftFirst -and $i -lt $cmftLast) { $cat = '5 other line inside cmft span' }
        elseif ($envFirst -ge 0 -and $i -gt $envLast -and ($cmftFirst -lt 0 -or $cmftFirst -lt $envLast -or $i -lt $cmftFirst)) { $cat = '3 after render, before cmft' }
        elseif ($envFirst -ge 0 -and $i -gt $tail) { $cat = '6 after render and cmft, before report' }
        if ($null -eq $cat) { continue }
        $sk = "$cat|$($Nrm[$i])"
        if (-not $C0Shapes.ContainsKey($sk)) {
            $C0Shapes[$sk] = [pscustomobject]@{ Category = $cat; Shape = (Cut $Nrm[$i]); Logs = 0; Lines = 0; FuzionLogs = 0; StockLogs = 0; PreviousLogs = 0
                                                Example = "$($rec.Folder)|$($rec.SDK)|$($rec.Phase)|$($i + 1)"; LastLog = 0 }
        }
        $v = $C0Shapes[$sk]; $v.Lines++
        if ($v.LastLog -ne $li) {
            $v.LastLog = $li; $v.Logs++
            switch ($rec.SDK) { 'fuzion' { $v.FuzionLogs++ } 'stock' { $v.StockLogs++ } default { $v.PreviousLogs++ } }
        }
    }

    # Normalised signatures: the whole log, and the lines from the first render line on.
    $sb = [Text.StringBuilder]::new(); $wsig = ''
    for ($i = 0; $i -lt $n; $i++) {
        if ($i -eq $envFirst) { $wstart = $sb.Length }
        $null = $sb.Append((KindName $i)).Append('|').Append((Ending $i)).Append('|').Append($Nrm[$i]).Append("`n")
    }
    $all = $sb.ToString()
    $lsig = [Convert]::ToHexString($C0Sha::HashData([Text.Encoding]::UTF8.GetBytes($all))).Substring(0, 16)
    if ($envFirst -ge 0) { $wsig = [Convert]::ToHexString($C0Sha::HashData([Text.Encoding]::UTF8.GetBytes($all.Substring($wstart)))).Substring(0, 16) }

    # Agreement with step 3.
    $diff = [Collections.Generic.List[string]]::new()
    if ($n -ne [int]$s3.Lines) { $diff.Add('Lines') }
    if ($(if ($reports.Count) { $rp + 1 } else { 0 }) -ne [int]$s3.ReportLine) { $diff.Add('ReportLine') }
    if ($envFirst + 1 -ne [int]$s3.EnvmapFirst) { $diff.Add('EnvmapFirst') }
    if ($envLines -ne [int]$s3.EnvmapLines) { $diff.Add('EnvmapLines') }
    if ($cmftFirst + 1 -ne [int]$s3.CMFTFirst) { $diff.Add('CMFTFirst') }
    if ($cmftLines -ne [int]$s3.CMFTLines) { $diff.Add('CMFTLines') }
    if ($afterRenderStart -ne [int]$s3.HandlerLinesAfterRenderStart) { $diff.Add('HandlerLinesAfterRenderStart') }
    if (-not [string]::Equals(($tok -join ','), $s3.EventsBeforeReport)) { $diff.Add('EventsBeforeReport') }
    if ($lastEvLine + 1 -ne [int]$s3.LastEventLine) { $diff.Add('LastEventLine') }

    $C0Render.Add([pscustomobject]@{
        Folder = $rec.Folder; SDK = $rec.SDK; Phase = $rec.Phase; End = $s3.End; Lines = $n; ReportLine = $(if ($reports.Count) { $rp + 1 } else { 0 })
        EnvmapLines = $envLines; EnvmapFirst = $envFirst + 1; EnvmapLast = $envLast + 1; OtherLinesInRenderSpan = $otherInRender
        CMFTLines = $cmftLines; CMFTFirst = $cmftFirst + 1; CMFTLast = $cmftLast + 1; OtherLinesInCMFTSpan = $otherInCMFT
        CMFTAfterRender = $(if ($envFirst -ge 0 -and $cmftFirst -ge 0) { $cmftFirst -gt $envLast } else { '' })
        HandlerBeforeReport = $pos.HandlerBeforeReport; HandlerBeforeRender = $pos.HandlerBeforeRender; HandlerInRenderSpan = $pos.HandlerInRenderSpan
        HandlerAfterRender = $pos.HandlerAfterRender; HandlerBeforeCMFT = $pos.HandlerBeforeCMFT; HandlerInCMFTSpan = $pos.HandlerInCMFTSpan
        HandlerAfterCMFT = $pos.HandlerAfterCMFT; HandlerAfterReport = $pos.HandlerAfterReport; HandlerAfterRenderStart = $afterRenderStart
        LastEventLine = $lastEvLine + 1
        LastEventVsRender = $(if ($envFirst -lt 0) { 'no render lines' } elseif ($lastEvLine -lt 0) { 'no event' } elseif ($lastEvLine -lt $envFirst) { 'before render' } elseif ($lastEvLine -le $envLast) { 'inside render span' } else { 'after render' })
        OutputLines = $nOut; BlankLines = $nBlank; ExceptionLines = $nExc; ReportLines = $reports.Count
        LogSig = $lsig; WindowSig = $wsig; AgreesWithStep3 = ($diff.Count -eq 0); Step3Differences = ($diff -join ' ')
    })

    # Context: every line of the chosen logs in one folder.
    if ($rec.Folder -ceq $C0CtxFolder -and $C0CtxPhases.Contains($rec.Phase)) {
        for ($i = 0; $i -lt $n; $i++) {
            $C0Ctx.Add([pscustomobject]@{
                Folder = $rec.Folder; SDK = $rec.SDK; Phase = $rec.Phase; Line = $i + 1; Kind = (KindName $i); Ending = (Ending $i)
                Event = $(if ($null -ne $Tk[$i]) { $Tk[$i] } else { '' })
                Marker = $(if ($Txt[$i].IndexOf('_arm_envmap_render', $ord) -ge 0) { 'render' } elseif ($Txt[$i].IndexOf('CMFT info:', $ord) -ge 0) { 'cmft' } else { '' })
                Text = (Cut $Hid[$i])
            })
        }
    }

    # "Node type ... undefined" lines; materials report.json.
    $nodeHits = [Collections.Generic.List[int]]::new()
    for ($i = 0; $i -lt $n; $i++) { if ($Kind[$i] -ceq 'O' -and $C0NodeRx.IsMatch($Txt[$i])) { $nodeHits.Add($i) } }
    if ($rec.Phase -cne 'materials') { $C0NodeElsewhere += $nodeHits.Count }
    else {
        if (-not $rec.RelativePath.EndsWith('materials.log', $ord)) { throw "STOP: unexpected path for a materials log: $($rec.RelativePath)" }
        $rj = Join-Path (Join-Path $C0Base $rec.RelativePath.Substring(0, $rec.RelativePath.Length - 4)) 'report.json'
        $ri = [ordered]@{ Found = $false; Bytes = 0; Ticks = 0; SHA256 = ''; Section = 'not read'; Total = 0; Statuses = ''; Cannot = ''; ById = [Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal) }
        if (Test-Path -LiteralPath $rj -PathType Leaf) {
            $fi = Get-Item -LiteralPath $rj -Force
            $ri.Found = $true; $ri.Bytes = $fi.Length; $ri.Ticks = $fi.LastWriteTimeUtc.Ticks
            $rb = [IO.File]::ReadAllBytes($rj)
            $ri.SHA256 = [Convert]::ToHexString($C0Sha::HashData($rb))
            $C0MatFiles.Add([pscustomobject]@{ Path = $rj; Bytes = $fi.Length; Ticks = $fi.LastWriteTimeUtc.Ticks })
            try { $jt = $C0Strict.GetString($rb) } catch { $jt = $null; $ri.Section = 'not valid UTF-8' }
            if ($null -ne $jt) {
                $mm = $C0NtRx.Matches($jt)
                if ($mm.Count -ne 1) { $ri.Section = "found $($mm.Count) times" }
                else {
                    $st = $mm[0].Index + 16; $en = ObjEnd $jt $st
                    if ($en -lt 0) { $ri.Section = 'no closing brace' }
                    else {
                        try {
                            $doc = [Text.Json.JsonDocument]::Parse($jt.Substring($st, $en - $st + 1), [Text.Json.JsonDocumentOptions]::new())
                            $ri.Section = 'parsed'
                            $sc = [Collections.Generic.SortedDictionary[string, int]]::new([StringComparer]::Ordinal); $cn = [Collections.Generic.List[string]]::new()
                            foreach ($jp in $doc.RootElement.EnumerateObject()) {
                                $ri.Total++
                                $stt = JStr $jp.Value 'status'; if ($null -eq $stt) { $stt = '<none>' }
                                if ($sc.ContainsKey($stt)) { $sc[$stt]++ } else { $sc[$stt] = 1 }
                                if ($stt -ceq 'cannot_instantiate') { $cn.Add($jp.Name) }
                                $ri.ById[$jp.Name] = @{ Status = $stt; Detail = (JStr $jp.Value 'detail') }
                            }
                            $ri.Statuses = @(foreach ($kv in $sc.GetEnumerator()) { "$($kv.Key)=$($kv.Value)" }) -join '; '
                            $ri.Cannot = $cn -join '; '
                            $doc.Dispose()
                        } catch { $ri.Section = 'parse failed: ' + $_.Exception.GetType().Name }
                    }
                }
            }
        }
        $hits = if ($nodeHits.Count -gt 0) { @($nodeHits) } else { @(-1) }
        foreach ($i in $hits) {
            $nt = if ($i -ge 0) { $C0NodeRx.Match($Txt[$i]).Groups[1].Value } else { '' }
            $ent = if ($nt -and $ri.ById.ContainsKey($nt)) { $ri.ById[$nt] } else { $null }
            $det = if ($null -ne $ent -and $null -ne $ent.Detail) { $ent.Detail } else { '' }
            $C0Mat.Add([pscustomobject]@{
                Folder = $rec.Folder; SDK = $rec.SDK; LinesInLog = $nodeHits.Count; Line = $i + 1
                Ending = $(if ($i -ge 0) { Ending $i } else { '' }); NodeType = $nt
                Prev = $(if ($i -ge 1) { Cut $Hid[$i - 1] } else { '' }); Text = $(if ($i -ge 0) { Cut $Hid[$i] } else { '' })
                Next = $(if ($i -ge 0 -and $i + 1 -lt $n) { Cut $Hid[$i + 1] } else { '' })
                NextKind = $(if ($i -ge 0 -and $i + 1 -lt $n) { KindName ($i + 1) } else { '' }); NextEvent = $(if ($i -ge 0 -and $i + 1 -lt $n -and $null -ne $Tk[$i + 1]) { $Tk[$i + 1] } else { '' })
                ReportFound = $ri.Found; ReportBytes = $ri.Bytes; ReportSHA256 = $ri.SHA256; NodeTypesSection = $ri.Section; NodeTypesListed = $ri.Total
                EntryStatus = $(if ($null -ne $ent) { $ent.Status } else { '<no entry>' })
                EntryDetail = (Cut (HideFull ($det -replace "`r", '\r' -replace "`n", '\n')))
                DetailHasMessage = ($nt.Length -gt 0 -and $det.Contains("Node type $nt undefined"))
                StatusCounts = $ri.Statuses; CannotInstantiate = $ri.Cannot
            })
        }
    }

    # Kept for the pair comparison.
    $on = [Collections.Generic.List[string]]::new(); $ol = [Collections.Generic.List[int]]::new(); $ot = [Collections.Generic.List[string]]::new()
    $keep = $C0NeedText.Contains($key)
    for ($i = 0; $i -lt $n; $i++) { if ($isOut[$i]) { $on.Add($Nrm[$i]); $ol.Add($i); if ($keep) { $ot.Add((Cut $Hid[$i])) } } }
    $ev = $null
    if ($keep) {
        $ev = @(for ($y = 0; $y -lt $tokLine.Count; $y++) {
            $i = $tokLine[$y]
            @{ Text = (Cut $Hid[$i]); Prev = $prevOut[$i]; PrevText = $(if ($prevOut[$i] -ge 0) { Cut $Hid[$prevOut[$i]] } else { '' })
               Next = $nextOut[$i]; NextText = $(if ($nextOut[$i] -ge 0) { Cut $Hid[$nextOut[$i]] } else { '' }) }
        })
    }
    $C0Logs[$key] = [pscustomobject]@{
        Rec = $rec; End = $s3.End; Lines = $n; ReportLine = $(if ($reports.Count) { $rp + 1 } else { 0 })
        Tok = $tok.ToArray(); TokLine = $tokLine.ToArray(); Ev = $ev
        OutNorm = $on.ToArray(); OutLine = $ol.ToArray(); OutText = $ot.ToArray(); Out = $nOut; Blank = $nBlank; Exc = $nExc
    }
}

# Pairs.
$C0Pairs = [Collections.Generic.List[object]]::new()
$C0PairLines = [Collections.Generic.List[object]]::new()
$C0PShapes = [Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
foreach ($rec in $C0Before) {
    if ($rec.SDK -cne 'stock') { continue }
    $sa = $C0Logs["$($rec.Folder)|stock|$($rec.Phase)"]
    foreach ($other in 'fuzion', 'previous') {
        $pk = "$($rec.Folder)|$other|$($rec.Phase)"
        if (-not $C0Logs.ContainsKey($pk)) { continue }
        $sb2 = $C0Logs[$pk]
        $A = $sa.Tok; $B = $sb2.Tok; $cp = 0
        while ($cp -lt $A.Length -and $cp -lt $B.Length -and [string]::Equals($A[$cp], $B[$cp])) { $cp++ }
        $rel = if ($A.Length -eq $B.Length -and $cp -eq $A.Length) { 'same' }
               elseif ($cp -eq $A.Length) { "stock events are a prefix (+$($B.Length - $A.Length))" }
               elseif ($cp -eq $B.Length) { "$other events are a prefix (-$($A.Length - $B.Length))" }
               else { "differ from event $($cp + 1)" }
        $dl = DiffLines $sa.OutNorm $sb2.OutNorm
        $onlyA = @(for ($y = 0; $y -lt $dl.A.Length; $y++) { if (-not $dl.A[$y]) { $y } })
        $onlyB = @(for ($y = 0; $y -lt $dl.B.Length; $y++) { if (-not $dl.B[$y]) { $y } })
        $ms = [Collections.Generic.Dictionary[string, int]]::new([StringComparer]::Ordinal)
        foreach ($x in $sa.OutNorm) { if ($ms.ContainsKey($x)) { $ms[$x]++ } else { $ms[$x] = 1 } }
        $msB = 0; foreach ($x in $sb2.OutNorm) { if ($ms.ContainsKey($x) -and $ms[$x] -gt 0) { $ms[$x]-- } else { $msB++ } }
        $msA = 0; foreach ($x in $ms.Values) { $msA += $x }
        $same = ($rel -ceq 'same')
        foreach ($side in 'stock', 'other') {
            $idx = if ($side -ceq 'stock') { $onlyA } else { $onlyB }
            $src = if ($side -ceq 'stock') { $sa } else { $sb2 }
            $seenHere = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
            foreach ($y in $idx) {
                $sk = "$other|only in $(if ($side -ceq 'stock') { 'stock' } else { $other })|$($src.OutNorm[$y])"
                if (-not $C0PShapes.ContainsKey($sk)) {
                    $C0PShapes[$sk] = [pscustomobject]@{ Other = $other; Side = $(if ($side -ceq 'stock') { 'only in stock' } else { "only in $other" })
                                                         Shape = (Cut $src.OutNorm[$y]); Pairs = 0; PairsSameEvents = 0; PairsDifferentEvents = 0; Lines = 0
                                                         Example = "$($rec.Folder)|$($rec.Phase)|$($src.OutLine[$y] + 1)" }
                }
                $v = $C0PShapes[$sk]; $v.Lines++
                if ($seenHere.Add($sk)) { $v.Pairs++; if ($same) { $v.PairsSameEvents++ } else { $v.PairsDifferentEvents++ } }
            }
        }
        $listed = $C0Listed.Contains($pk); $dropped = 0
        if ($listed) {
            $rows = [Collections.Generic.List[object]]::new()
            foreach ($side in 'stock', 'other') {
                $src = if ($side -ceq 'stock') { $sa } else { $sb2 }
                for ($y = $cp; $y -lt $src.Tok.Length; $y++) {
                    $e = $src.Ev[$y]
                    $rows.Add([pscustomobject]@{ Folder = $rec.Folder; Other = $other; Phase = $rec.Phase; Kind = 'event after the common start'
                        Side = $(if ($side -ceq 'stock') { 'stock' } else { $other }); Line = $src.TokLine[$y] + 1; Event = $src.Tok[$y]; Text = $e.Text; Shape = ''
                        PrevOutputLine = $e.Prev + 1; PrevOutput = $e.PrevText; NextOutputLine = $e.Next + 1; NextOutput = $e.NextText })
                }
            }
            foreach ($side in 'stock', 'other') {
                $idx = if ($side -ceq 'stock') { $onlyA } else { $onlyB }
                $src = if ($side -ceq 'stock') { $sa } else { $sb2 }
                foreach ($y in $idx) {
                    $rows.Add([pscustomobject]@{ Folder = $rec.Folder; Other = $other; Phase = $rec.Phase; Kind = 'output line in only one log'
                        Side = $(if ($side -ceq 'stock') { 'stock' } else { $other }); Line = $src.OutLine[$y] + 1; Event = ''; Text = $src.OutText[$y]
                        Shape = (Cut $src.OutNorm[$y]); PrevOutputLine = ''; PrevOutput = ''; NextOutputLine = ''; NextOutput = '' })
                }
            }
            $dropped = [math]::Max(0, $rows.Count - $C0PairCap)
            foreach ($x in @($rows | Select-Object -First $C0PairCap)) { $C0PairLines.Add($x) }
        }
        $C0Pairs.Add([pscustomobject]@{
            Folder = $rec.Folder; Other = $other; Phase = $rec.Phase; StockEnd = $sa.End; OtherEnd = $sb2.End
            StockLines = $sa.Lines; OtherLines = $sb2.Lines; LineDifference = $sb2.Lines - $sa.Lines
            StockReportLine = $sa.ReportLine; OtherReportLine = $sb2.ReportLine; StockEvents = $A.Length; OtherEvents = $B.Length
            EventRelation = $rel
            StockFirstDifferentEventLine = $(if ($cp -lt $A.Length) { $sa.TokLine[$cp] + 1 } else { 0 })
            OtherFirstDifferentEventLine = $(if ($cp -lt $B.Length) { $sb2.TokLine[$cp] + 1 } else { 0 })
            StockEventsAfterCommonStart = $(if ($cp -lt $A.Length) { Cut ($A[$cp..($A.Length - 1)] -join ',') } else { '' })
            OtherEventsAfterCommonStart = $(if ($cp -lt $B.Length) { Cut ($B[$cp..($B.Length - 1)] -join ',') } else { '' })
            StockOutput = $sa.Out; OtherOutput = $sb2.Out; StockBlank = $sa.Blank; OtherBlank = $sb2.Blank
            StockException = $sa.Exc; OtherException = $sb2.Exc
            OutputOnlyInStock = $onlyA.Count; OutputOnlyInOther = $onlyB.Count; MultisetOnlyInStock = $msA; MultisetOnlyInOther = $msB
            DiffCapped = $dl.Capped; Listed = $listed; ListedRowsDropped = $dropped
        })
    }
}
# report.json files must be as they were.
$C0MatSame = 0
foreach ($x in $C0MatFiles) { $fi = Get-Item -LiteralPath $x.Path -Force; if ($fi.Length -eq $x.Bytes -and $fi.LastWriteTimeUtc.Ticks -eq $x.Ticks) { $C0MatSame++ } }
$C0Seconds = [math]::Round($C0Clock.Elapsed.TotalSeconds)

# Write.
function Put($rows, [string]$file, [string]$header) {
    $path = Join-Path $C0Out $file
    if (@($rows).Count -gt 0) { $rows | Export-Csv -LiteralPath $path -Encoding utf8NoBOM }
    else { [IO.File]::WriteAllText($path, $header + "`r`n") }
}
Put $C0Mat 'step4-materials.csv' '"Folder","SDK","LinesInLog","Line"'
Put $C0Render 'step4-render.csv' '"Folder","SDK","Phase"'
Put $C0Events 'step4-render-events.csv' '"Folder","SDK","Phase","End","Line","Handler","Ending","Event","IsLastEvent","VsRender","VsCMFT","LinesAfterLastRenderLine","PrevOutputLine","PrevOutput","PrevOutputShape","NextOutputLine","NextOutput"'
$C0ShapeRows = @($C0Shapes.Values | Sort-Object Category, @{ Expression = 'Logs'; Descending = $true }, @{ Expression = 'Lines'; Descending = $true }, Shape |
    Select-Object Category, Shape, Logs, Lines, FuzionLogs, StockLogs, PreviousLogs, Example)
Put $C0ShapeRows 'step4-render-shapes.csv' '"Category","Shape","Logs","Lines","FuzionLogs","StockLogs","PreviousLogs","Example"'
Put $C0Ctx 'step4-context.csv' '"Folder","SDK","Phase","Line","Kind","Ending","Event","Marker","Text"'
Put $C0Pairs 'step4-pairs.csv' '"Folder","Other","Phase"'
Put $C0PairLines 'step4-pair-lines.csv' '"Folder","Other","Phase","Kind","Side","Line","Event","Text","Shape","PrevOutputLine","PrevOutput","NextOutputLine","NextOutput"'
$C0PShapeRows = @($C0PShapes.Values | Sort-Object Other, Side, @{ Expression = 'Pairs'; Descending = $true }, @{ Expression = 'Lines'; Descending = $true }, Shape)
Put $C0PShapeRows 'step4-pair-shapes.csv' '"Other","Side","Shape","Pairs","PairsSameEvents","PairsDifferentEvents","Lines","Example"'
$C0Leak = $false
foreach ($f in $C0New) {
    $x = [IO.File]::ReadAllText((Join-Path $C0Out $f))
    if (($C0Prof -and $x.IndexOf($C0Prof, [StringComparison]::OrdinalIgnoreCase) -ge 0) -or
        ($C0User -and $x -imatch ('(?<![A-Za-z0-9])' + [regex]::Escape($C0User) + '(?![A-Za-z0-9])'))) { $C0Leak = $true }
}

# Console summary.
function Cnt($rows, $cond) { @($rows | Where-Object $cond).Count }
function SumOf($rows, $col) { [int](@($rows | Measure-Object $col -Sum).Sum) }
function Top($items, [int]$k) {
    $items | Group-Object -CaseSensitive | Sort-Object @{ Expression = 'Count'; Descending = $true }, Name | Select-Object -First $k |
        ForEach-Object { '      {0,5}  {1}' -f $_.Count, $(if ($_.Name.Length) { $_.Name } else { '<none>' }) }
}
"PowerShell $($PSVersionTable.PSVersion); logs read: $($C0Render.Count); all match step 2's SHA-256 and line counts: True; step 3's three files match the reviewed copies: True; seconds: $C0Seconds"
"Recount agrees with step 3 (lines, report line, render and cmft lines, handler lines after the render starts, event order, last event): $(Cnt $C0Render { $_.AgreesWithStep3 }) of $($C0Render.Count)"
foreach ($x in @($C0Render | Where-Object { -not $_.AgreesWithStep3 } | Select-Object -First 5)) { "  differs: $($x.Folder)|$($x.SDK)|$($x.Phase): $($x.Step3Differences)" }
""
"1. ""Error: Node type ... undefined"" lines"
$C0MatLogs = @($C0Render | Where-Object Phase -ceq 'materials')
"  materials logs: $($C0MatLogs.Count) (fuzion $(Cnt $C0MatLogs { $_.SDK -ceq 'fuzion' }), stock $(Cnt $C0MatLogs { $_.SDK -ceq 'stock' }), previous $(Cnt $C0MatLogs { $_.SDK -ceq 'previous' }))"
"  materials logs with exactly one such line: $(Cnt $C0Mat { $_.LinesInLog -eq 1 }); with none: $(Cnt $C0Mat { $_.LinesInLog -eq 0 }); such lines in all other logs: $C0NodeElsewhere"
$C0MatHit = @($C0Mat | Where-Object Line -gt 0)
"  at line:  $(@($C0MatHit | Group-Object Line | ForEach-Object { "$($_.Name) ($($_.Count))" }) -join ', ');  ending: $(@($C0MatHit | Group-Object Ending | ForEach-Object { "$($_.Name) ($($_.Count))" }) -join ', ')"
"  node type named: $(@($C0MatHit | Group-Object NodeType | ForEach-Object { "$($_.Name) ($($_.Count))" }) -join ', ')"
"  line before:"; Top @($C0MatHit | ForEach-Object Prev) 3
"  line after (kind, event):"; Top @($C0MatHit | ForEach-Object { "$($_.NextKind), $($_.NextEvent): $($_.Next)" }) 3
"  report.json found: $(Cnt $C0Mat { $_.ReportFound }); node_types section: $(@($C0Mat | Group-Object NodeTypesSection | ForEach-Object { "$($_.Name) ($($_.Count))" }) -join ', ')"
"  node types listed per report: $(@($C0Mat | Group-Object NodeTypesListed | ForEach-Object { "$($_.Name) ($($_.Count))" }) -join ', ')"
"  entry for the named node type, status: $(@($C0MatHit | Group-Object EntryStatus | ForEach-Object { "$($_.Name) ($($_.Count))" }) -join ', '); detail holds the same message: $(Cnt $C0MatHit { $_.DetailHasMessage })"
"  entries with status cannot_instantiate, per report: $(@($C0Mat | Group-Object CannotInstantiate | ForEach-Object { "'$($_.Name)' ($($_.Count))" }) -join ', ')"
"  status counts per report (distinct sets: $(@($C0Mat | ForEach-Object StatusCounts | Sort-Object -Unique).Count)):"; Top @($C0Mat | ForEach-Object StatusCounts) 3
"  report.json files unchanged (size and write time) after reading: $C0MatSame of $($C0MatFiles.Count)"
""
"2. Handler lines and the World-render and cmft lines"
$C0WithRender = @($C0Render | Where-Object EnvmapLines -gt 0)
"  logs with render lines: $($C0WithRender.Count); render lines with no other line between the first and the last: $(Cnt $C0WithRender { $_.OtherLinesInRenderSpan -eq 0 })"
"  of those, with cmft lines: $(Cnt $C0WithRender { $_.CMFTLines -gt 0 }); first cmft line after the last render line: $(Cnt $C0WithRender { $_.CMFTAfterRender -eq $true })"
"  cmft lines with no other line between the first and the last: $(Cnt $C0Render { $_.CMFTLines -gt 0 -and $_.OtherLinesInCMFTSpan -eq 0 }) of $(Cnt $C0Render { $_.CMFTLines -gt 0 }) logs with cmft lines"
"  handler lines before report: $(SumOf $C0Render HandlerBeforeReport)"
foreach ($e in 'A', 'B', 'C') {
    $g = @($C0Render | Where-Object End -ceq $e)
    '    end {0}: {1,4} logs; render lines in {2,4}: handler lines before render {3,5}, inside render span {4,3}, after render {5,4}; cmft lines in {6,4}: before cmft {7,5}, inside cmft span {8,3}, after cmft {9,4}' -f $e, $g.Count,
        (Cnt $g { $_.EnvmapLines -gt 0 }), (SumOf $g HandlerBeforeRender), (SumOf $g HandlerInRenderSpan), (SumOf $g HandlerAfterRender),
        (Cnt $g { $_.CMFTLines -gt 0 }), (SumOf $g HandlerBeforeCMFT), (SumOf $g HandlerInCMFTSpan), (SumOf $g HandlerAfterCMFT)
}
$C0Post = @($C0Render | Where-Object HandlerAfterRenderStart -gt 0)
"  logs with handler lines after the render starts: $($C0Post.Count) (A $(Cnt $C0Post { $_.End -ceq 'A' }), B $(Cnt $C0Post { $_.End -ceq 'B' }), C $(Cnt $C0Post { $_.End -ceq 'C' }))"
"  their handler lines after the render starts: $($C0Events.Count); inside render span $(Cnt $C0Events { $_.VsRender -ceq 'inside render span' }); after the last render line $(Cnt $C0Events { $_.VsRender -ceq 'after render' })"
"    relative to cmft: $(@($C0Events | Group-Object VsCMFT | ForEach-Object { "$($_.Name) $($_.Count)" }) -join '; ')"
"    by event: $(@($C0Events | ForEach-Object { $_.Event.Substring(0, 1) } | Group-Object -CaseSensitive | Sort-Object Name | ForEach-Object { "$($_.Name) $($_.Count)" }) -join '; ') (P traceback, H CRLF line + dump, L LF line + dump, c no-detail copy, l LF other)"
"    lines after the last render line: min $(($C0Events | Measure-Object LinesAfterLastRenderLine -Minimum).Minimum), max $(($C0Events | Measure-Object LinesAfterLastRenderLine -Maximum).Maximum)"
"    last event of the log after the render: $(Cnt $C0Render { $_.LastEventVsRender -ceq 'after render' }) logs (A $(Cnt $C0Render { $_.LastEventVsRender -ceq 'after render' -and $_.End -ceq 'A' }), B $(Cnt $C0Render { $_.LastEventVsRender -ceq 'after render' -and $_.End -ceq 'B' }), C $(Cnt $C0Render { $_.LastEventVsRender -ceq 'after render' -and $_.End -ceq 'C' }))"
"  output line just before each handler line after the render (normalised, most common):"
Top @($C0Events | ForEach-Object PrevOutputShape) 8
"  by phase and SDK:"
$C0Post | Group-Object Phase, SDK | Sort-Object Name | ForEach-Object {
    $g = $_.Group
    '    {0,-26} {1,-8} logs {2,2}  ends {3,-8} handler lines after render {4,4}  last event after render in {5,2}' -f $g[0].Phase, $g[0].SDK, $g.Count,
        (@($g | Group-Object End | ForEach-Object { "$($_.Name)$($_.Count)" }) -join ' '), (SumOf $g HandlerAfterRenderStart), (Cnt $g { $_.LastEventVsRender -ceq 'after render' })
}
"  output lines between the last render line and the first cmft line, most common shapes (step4-render-shapes.csv category 3):"
$C0ShapeRows | Where-Object Category -ceq '3 after render, before cmft' | Select-Object -First 6 | ForEach-Object { '      {0,5} logs  {1}' -f $_.Logs, $_.Shape }
$C0Grp = @($C0Render | Where-Object { $C0PostPhases -ccontains $_.Phase } | Group-Object SDK, Phase)
"  same SDK and phase across folders, lines from the first render line on identical after normalising: $(@($C0Grp | Where-Object { @($_.Group | ForEach-Object WindowSig | Sort-Object -Unique).Count -eq 1 }).Count) of $($C0Grp.Count) groups (phases: $($C0PostPhases -join ', '))"
$C0GrpAll = @($C0Render | Group-Object SDK, Phase)
"  same SDK and phase across folders, whole logs identical after normalising: $(@($C0GrpAll | Where-Object { @($_.Group | ForEach-Object LogSig | Sort-Object -Unique).Count -eq 1 }).Count) of $($C0GrpAll.Count) groups"
""
"3. Stock and fuzion or previous logs of the same folder and phase"
foreach ($other in 'fuzion', 'previous') {
    $g = @($C0Pairs | Where-Object Other -ceq $other)
    "  stock/${other}: $($g.Count) pairs; events same $(Cnt $g { $_.EventRelation -ceq 'same' }); stock events a prefix $(Cnt $g { $_.EventRelation.StartsWith('stock events are a prefix', $ord) }); $other events a prefix $(Cnt $g { $_.EventRelation.StartsWith("$other events", $ord) }); differ part way $(Cnt $g { $_.EventRelation.StartsWith('differ', $ord) }); same end state $(Cnt $g { $_.StockEnd -ceq $_.OtherEnd })"
    $gs = @($g | Where-Object EventRelation -ceq 'same')
    "    pairs with the same events: output lines identical after normalising $(Cnt $gs { $_.OutputOnlyInStock -eq 0 -and $_.OutputOnlyInOther -eq 0 }) of $($gs.Count); line counts equal $(Cnt $gs { $_.LineDifference -eq 0 })"
    "    differences capped (not compared line by line): $(Cnt $g { $_.DiffCapped })"
    $g | Where-Object EventRelation -cne 'same' | Group-Object Phase, EventRelation, StockEnd, OtherEnd | Sort-Object Name | ForEach-Object {
        $h = $_.Group
        '    {0,-24} {1,-36} {2}>{3} pairs {4,2}  extra events {5,-12} lines {6}  output only in stock {7}  only in {8} {9}  exception lines {10}' -f $h[0].Phase, $h[0].EventRelation, $h[0].StockEnd, $h[0].OtherEnd, $h.Count,
            (@($h | ForEach-Object { $x = if ($_.OtherEventsAfterCommonStart) { $_.OtherEventsAfterCommonStart } else { '-' + $_.StockEventsAfterCommonStart }; if ($x.Length -gt 40) { $x.Substring(0, 40) + '...' } else { $x } } | Sort-Object -Unique) -join ' / '),
            (@($h | ForEach-Object { "$($_.StockLines)>$($_.OtherLines)" } | Sort-Object -Unique) -join ' '),
            (@($h | ForEach-Object OutputOnlyInStock | Sort-Object -Unique) -join ','), $other, (@($h | ForEach-Object OutputOnlyInOther | Sort-Object -Unique) -join ','),
            (@($h | ForEach-Object { "$($_.StockException)>$($_.OtherException)" } | Sort-Object -Unique) -join ' ')
    }
    "    output lines in only one log of a pair, most common (Pairs / with the same events / with different events):"
    $C0PShapeRows | Where-Object Other -ceq $other | Sort-Object @{ Expression = 'Pairs'; Descending = $true }, Side, Shape | Select-Object -First 8 | ForEach-Object {
        '      {0,4} / {1,4} / {2,3}  {3,-16} {4}' -f $_.Pairs, $_.PairsSameEvents, $_.PairsDifferentEvents, $_.Side, $_.Shape
    }
}
"  rows in step4-pair-lines.csv: $($C0PairLines.Count) for $(Cnt $C0Pairs { $_.Listed }) listed pairs; rows left out (over $C0PairCap a pair): $(SumOf $C0Pairs ListedRowsDropped)"
""
"Rows: materials $($C0Mat.Count), render $($C0Render.Count), render-events $($C0Events.Count), render-shapes $($C0ShapeRows.Count), context $($C0Ctx.Count) ($(@($C0Ctx | ForEach-Object { "$($_.SDK)|$($_.Phase)" } | Sort-Object -Unique).Count) logs), pairs $($C0Pairs.Count), pair-lines $($C0PairLines.Count), pair-shapes $($C0PShapeRows.Count)"
"User profile path or user name in the eight new files: $C0Leak"
"Files now in stage0c:"
Get-ChildItem -LiteralPath $C0Out -File -Force | ForEach-Object { '  {0}  {1} bytes' -f $_.Name, $_.Length }
}
