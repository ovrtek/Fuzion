# Fuzion F3-A Windows validation, Step 6 = WINDOWS_M2P2_F3A.md section 6 ("Read the results").
# Run it in the same PowerShell 7 window as Steps 1 to 5. It only reads: it writes, deletes and moves nothing,
# and it refreshes no Git index.
# Part A is the committed section 6: its five blocks, verbatim and in order, with a label line printed before
# each. The first block sets $Results in this window; Step 7 needs it. The fourth block (the structured checks)
# runs inside try/catch, so that if it stops, the stop is printed and the rest still runs. Only if it stops on
# results.json's empty-string key does part A run it a second time with ONE change, -AsHashtable added to
# ConvertFrom-Json; that copy is not the committed text and is labelled as such.
# Part B, one block after them, is added for your items 2 to 10.
'===== Step 6, part A: the committed section 6, verbatim ====='
'--- section 6: the results folder'
$Results = $null
$Found = @(Get-ChildItem -LiteralPath $Work -Directory -Filter "goo-*")
if ($Found.Count -ne 1) {
    throw "Expected exactly one goo-* results folder in $Work, found $($Found.Count): $($Found.Name -join ', ')"
}
$Results = $Found[0].FullName
"Results folder: $Results"
'--- section 6: RESULTS.md, first 12 lines'
Get-Content -LiteralPath (Join-Path $Results "RESULTS.md") -TotalCount 12
'--- section 6: FAIL and SKIP rows in RESULTS.md'
Select-String -LiteralPath (Join-Path $Results "RESULTS.md") -Pattern '\| FAIL \|', '\| SKIP \|'
'--- section 6: the structured checks (committed block, verbatim, inside try/catch)'
$Step6A4Stop = $null
try {
& {
    $ErrorActionPreference = 'Stop'
    if (-not $Results) { throw 'Run the first block of step 6 first: $Results is not set.' }
    $R = Get-Content -LiteralPath (Join-Path $Results 'results.json') -Raw | ConvertFrom-Json
    $Cases = @($R.cases)
    $Problems = [System.Collections.Generic.List[string]]::new()
    $Review = [System.Collections.Generic.List[string]]::new()
    $Leaf = { param($p) [IO.Path]::GetFileName(([string]$p).TrimEnd('\', '/')) }

    # The run: SDKs, Goo, D21, totals
    $c = $R.counts
    "Totals: $($c.pass) passed, $($c.fail) failed, $($c.skip) skipped, $($c.xfail) expected stock failures, $($c.info) informational"
    if ($null -eq $R.fuzion_failures -or $R.fuzion_failures -ne 0) { $Problems.Add("Failures on the Fuzion SDK: $($R.fuzion_failures) (must be 0)") }
    if ($null -eq $R.stock_failures -or $R.stock_failures -ne 0) { $Problems.Add("Unexpected stock failures: $($R.stock_failures) (must be 0)") }
    foreach ($pair in @(@('Fuzion SDK', $R.fuzion_sdk, $Sdk), @('previous SDK', $R.previous_fuzion_sdk, $Previous))) {
        $what, $inRun, $inStep0 = $pair
        if (-not $inRun -or -not $inStep0 -or (& $Leaf $inRun) -ne (& $Leaf $inStep0)) {
            $Problems.Add("results.json names the $what '$(& $Leaf $inRun)', step 0 names '$(& $Leaf $inStep0)'")
        }
    }
    if ($R.blender.goo -ne $true) { $Problems.Add('results.json does not record a Goo Engine run (blender.goo is not true)') }
    if ($R.cmft_opencl_off -ne $true) { $Problems.Add('results.json does not record --cmft-opencl-off (D21)') }
    if ($Cases.Count -eq 0) { $Problems.Add('results.json has no cases') }

    # Every FAIL, every duplicate id, every unknown status
    $Seen = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    foreach ($x in $Cases) {
        if ($x.status -ceq 'fail') { $Problems.Add("FAIL: $($x.id)") }
        if ('pass', 'fail', 'skip', 'info', 'xfail' -cnotcontains $x.status) { $Problems.Add("Unknown status '$($x.status)': $($x.id)") }
        if (-not $Seen.Add([string]$x.id)) { $Problems.Add("Duplicate check id: $($x.id)") }
    }

    # Required groups: name, pattern, expected count (0 = at least one), allowed statuses
    $Groups = @(
        @('F3 sub-runs, this SDK',              '^f3\.fuzion\.[^.]+\.subruns$',            12, 'pass'),
        @('F3 sub-runs, previous SDK',          '^f3\.previous\.[^.]+\.subruns$',          12, 'pass'),
        @('F3 sub-run, stock (f3_nested)',      '^f3\.stock\.f3_nested\.subruns$',          1, 'pass'),
        @('Patch 0018 hooks, this SDK',         '^f3\.fuzion\.[^.]+\.hooks$',              10, 'pass'),
        @('A1 reproduction, previous SDK',      '^f3\.a1\.previous\.shift_cached_stale$',   1, 'pass'),
        @('A3 reproduction, hooks off',         '^f3\.a3\.shift_cached_stale$',             1, 'pass'),
        @('A10a sharing, previous SDK',         '^f3\.a10a\.previous_sharing$',             1, 'pass'),
        @('A10b reproduction, previous SDK',    '^f3\.a10b\.previous\.shift_cached_stale$', 1, 'pass'),
        @('A10b-ctl reproduction',              '^f3\.a10b_ctl\.shift_cached_stale$',       1, 'pass'),
        @('A10c reproduction, previous SDK',    '^f3\.a10c\.previous\.shift_cached_stale$', 1, 'pass'))
    foreach ($a in 'a2', 'a7', 'a8', 'a10a', 'a10b', 'a10b_ctl', 'a10c', 'a11b', 'oracle') {
        $Groups += , @("F3 $a checks", "^f3\.$a\.", 0, 'pass,info')
    }
    $Groups += , @('A5 live-patch, retained cache',     '^f3\.a5\.[^.]+\.retained_cache$', 3, 'pass')
    $Groups += , @('A15 timing records',                '^f3\.a15\.',                      3, 'info')
    foreach ($fmt in 'json', 'binary') {
        $Groups += , @("A4 $fmt steps",                 "^f3\.a4\.$fmt\.steps$",           1, 'pass')
        $Groups += , @("A4 $fmt correct",               "^f3\.a4\.$fmt\.[^.]+\.correct$", 19, 'pass')
        foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file') {
            $Groups += , @("A4 $fmt $k",                "^f3\.a4\.$fmt\.[^.]+\.$k$",      18, 'pass')
        }
        foreach ($k in 'raw_byte_identity', 'c27_recognised') {
            $Groups += , @("A4 $fmt $k",                "^f3\.a4\.$fmt\.[^.]+\.$k$",      18, 'info')
        }
    }
    $Groups += , @('A6 steps',                          '^f3\.a6\.steps$',                 1, 'pass')
    $Groups += , @('A6 comparison',                     '^f3\.a6\.[^.]+\.comparison$',     7, 'pass')
    $Groups += , @('A6 no_shader_rewrite',              '^f3\.a6\.[^.]+\.no_shader_rewrite$', 6, 'pass')
    $Groups += , @('A6 c27_stability',                  '^f3\.a6\.c27_stability$',         1, 'pass')
    $Groups += , @('C27 negative controls, per step',   '^f3\.c27\.controls\.(fuzion|previous|stock)\.', 0, 'pass')
    $Groups += , @('C27 controls coverage',             '^f3\.c27\.controls\.coverage$',   1, 'pass')
    $Groups += , @('C27 previous_stale_detected',       '^f3\.c27\.previous_stale_detected$', 1, 'pass')
    $Groups += , @('A9 previous-SDK identity',          '^regression\.previous_fuzion_identical\.', 0, 'pass')
    foreach ($k in 'original_unchanged', 'fuzion_copy_intact_after_run', 'previous_fuzion_intact_before_run',
                   'previous_fuzion_unchanged', 'cmft_mode', 'fuzion_extension_current', 'fuzion_built_from_these_patches') {
        $Groups += , @("sdk.$k",                        "^sdk\.$k$",                       1, 'pass')
    }

    $Ids = @{}
    ''
    '{0,-40} {1,5}  {2,-11} {3,-10} {4}' -f 'Required group', 'found', 'expected', 'status', 'result'
    foreach ($g in $Groups) {
        $name, $rx, $want, $allowed = $g
        $ok = $allowed -split ','
        $m = @($Cases.Where({ ([string]$_.id) -cmatch $rx }))
        $wrong = @($m.Where({ $ok -cnotcontains $_.status }))
        $countOk = if ($want -gt 0) { $m.Count -eq $want } else { $m.Count -ge 1 }
        $expect = if ($want -gt 0) { "$want" } else { 'at least 1' }
        if ($m.Count -eq 0) { $Problems.Add("MISSING: $name - no check matches $rx") }
        elseif (-not $countOk) { $Problems.Add("COUNT: $name - $($m.Count) checks, expected $expect") }
        foreach ($x in $wrong) { $Problems.Add("STATUS: $name - $($x.id) is $($x.status), expected $allowed") }
        $res = if ($m.Count -gt 0 -and $countOk -and $wrong.Count -eq 0) { 'OK' } else { 'NOT OK' }
        '{0,-40} {1,5}  {2,-11} {3,-10} {4}' -f $name, $m.Count, $expect, $allowed, $res
        $Ids[$name] = @($m.ForEach({ [string]$_.id }))
    }
    $p = @($Cases.Where({ $_.id -ceq 'sdk.fuzion_built_from_these_patches' }))
    if ($p.Count -eq 1 -and -not ([string]$p[0].detail).Contains('17 patches')) {
        $Problems.Add("sdk.fuzion_built_from_these_patches does not say '17 patches': $($p[0].detail)")
    }

    # The A4 and A6 step names, one to one
    $StepsOf = { param($ids, $at) @($ids | ForEach-Object { ($_ -split '\.')[$at] }) }
    foreach ($fmt in 'json', 'binary') {
        $all = & $StepsOf $Ids["A4 $fmt correct"] 3
        if ($all -cnotcontains 'fresh') { $Problems.Add("A4 ${fmt}: no fresh step among the correct checks") }
        $cached = @($all | Where-Object { $_ -cne 'fresh' })
        foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file',
                       'raw_byte_identity', 'c27_recognised') {
            $have = & $StepsOf $Ids["A4 $fmt $k"] 3
            $miss = @($cached | Where-Object { $have -cnotcontains $_ })
            $extra = @($have | Where-Object { $cached -cnotcontains $_ })
            if ($miss.Count -or $extra.Count) {
                $Problems.Add("A4 $fmt ${k}: steps differ from the cached steps (missing: $($miss -join ', '); extra: $($extra -join ', '))")
            }
        }
    }
    $cmp = & $StepsOf $Ids['A6 comparison'] 2
    $nsr = & $StepsOf $Ids['A6 no_shader_rewrite'] 2
    $extra = @($nsr | Where-Object { $cmp -cnotcontains $_ })
    if ($extra.Count) { $Problems.Add("A6 no_shader_rewrite steps without a comparison: $($extra -join ', ')") }
    if ($cmp -ccontains 'fresh') { $Problems.Add('A6 comparison includes the fresh step') }

    # Review markers, skips, totals (for information)
    foreach ($x in $Cases) {
        foreach ($k in 'STOP FOR REVIEW', 'not exercised', 'TARGET MISSED', 'ABOVE 1.10') {
            if (([string]$x.detail).Contains($k)) { $Review.Add("$k - $($x.id) ($($x.status))") }
        }
    }
    foreach ($x in $Cases.Where({ $_.status -ceq 'skip' })) {
        if ($x.id -cne 'parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic') {
            $d = [string]$x.detail
            $Review.Add("SKIP - $($x.id): $($d.Substring(0, [Math]::Min(120, $d.Length)))")
        }
    }
    $F3 = @($Cases.Where({ ([string]$_.id).StartsWith('f3.') }))
    $Rows = @(Select-String -LiteralPath (Join-Path $Results 'RESULTS.md') -Pattern '^\| `f3\.' -CaseSensitive).Count
    ''
    "F3 checks: $($F3.Count) in results.json, $Rows rows in RESULTS.md (for information; the Linux runs had 476)"
    if ($F3.Count -ne $Rows) { $Problems.Add("RESULTS.md has $Rows F3 rows, results.json has $($F3.Count) F3 checks") }
    "A9 previous-SDK identity checks: $($Ids['A9 previous-SDK identity'].Count) (the Linux runs had 147)"
    "C27 negative-control checks, per step: $($Ids['C27 negative controls, per step'].Count) (the Linux runs had 11)"
    ''
    if ($Problems.Count -eq 0) { 'REQUIRED CHECKS: ALL PRESENT, COMPLETE AND PASSED' }
    else { "REQUIRED CHECKS: NOT PASSED - $($Problems.Count) problem(s):"; $Problems | ForEach-Object { "  $_" } }
    if ($Review.Count -eq 0) { 'REVIEW ITEMS: none' }
    else {
        "REVIEW ITEMS: $($Review.Count) (for your report):"
        $Review | Select-Object -First 60 | ForEach-Object { "  $_" }
        if ($Review.Count -gt 60) { "  ... and $($Review.Count - 60) more" }
    }
}
} catch {
    $Step6A4Stop = $_.Exception.Message
    'The committed structured-checks block STOPPED: ' + $Step6A4Stop
}
if ($null -eq $Step6A4Stop) {
    '(the committed block ran to its end; the -AsHashtable copy below is not needed and does not run)'
} elseif ($Step6A4Stop.Contains('property whose name is an empty string')) {
    ''
    '--- section 6: the structured checks again, with ONE change that is NOT the committed text:'
    '--- ConvertFrom-Json -AsHashtable, so the empty-string key in results.json can be read. Every check is unchanged.'
& {
    $ErrorActionPreference = 'Stop'
    if (-not $Results) { throw 'Run the first block of step 6 first: $Results is not set.' }
    $R = Get-Content -LiteralPath (Join-Path $Results 'results.json') -Raw | ConvertFrom-Json -AsHashtable
    $Cases = @($R.cases)
    $Problems = [System.Collections.Generic.List[string]]::new()
    $Review = [System.Collections.Generic.List[string]]::new()
    $Leaf = { param($p) [IO.Path]::GetFileName(([string]$p).TrimEnd('\', '/')) }

    # The run: SDKs, Goo, D21, totals
    $c = $R.counts
    "Totals: $($c.pass) passed, $($c.fail) failed, $($c.skip) skipped, $($c.xfail) expected stock failures, $($c.info) informational"
    if ($null -eq $R.fuzion_failures -or $R.fuzion_failures -ne 0) { $Problems.Add("Failures on the Fuzion SDK: $($R.fuzion_failures) (must be 0)") }
    if ($null -eq $R.stock_failures -or $R.stock_failures -ne 0) { $Problems.Add("Unexpected stock failures: $($R.stock_failures) (must be 0)") }
    foreach ($pair in @(@('Fuzion SDK', $R.fuzion_sdk, $Sdk), @('previous SDK', $R.previous_fuzion_sdk, $Previous))) {
        $what, $inRun, $inStep0 = $pair
        if (-not $inRun -or -not $inStep0 -or (& $Leaf $inRun) -ne (& $Leaf $inStep0)) {
            $Problems.Add("results.json names the $what '$(& $Leaf $inRun)', step 0 names '$(& $Leaf $inStep0)'")
        }
    }
    if ($R.blender.goo -ne $true) { $Problems.Add('results.json does not record a Goo Engine run (blender.goo is not true)') }
    if ($R.cmft_opencl_off -ne $true) { $Problems.Add('results.json does not record --cmft-opencl-off (D21)') }
    if ($Cases.Count -eq 0) { $Problems.Add('results.json has no cases') }

    # Every FAIL, every duplicate id, every unknown status
    $Seen = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    foreach ($x in $Cases) {
        if ($x.status -ceq 'fail') { $Problems.Add("FAIL: $($x.id)") }
        if ('pass', 'fail', 'skip', 'info', 'xfail' -cnotcontains $x.status) { $Problems.Add("Unknown status '$($x.status)': $($x.id)") }
        if (-not $Seen.Add([string]$x.id)) { $Problems.Add("Duplicate check id: $($x.id)") }
    }

    # Required groups: name, pattern, expected count (0 = at least one), allowed statuses
    $Groups = @(
        @('F3 sub-runs, this SDK',              '^f3\.fuzion\.[^.]+\.subruns$',            12, 'pass'),
        @('F3 sub-runs, previous SDK',          '^f3\.previous\.[^.]+\.subruns$',          12, 'pass'),
        @('F3 sub-run, stock (f3_nested)',      '^f3\.stock\.f3_nested\.subruns$',          1, 'pass'),
        @('Patch 0018 hooks, this SDK',         '^f3\.fuzion\.[^.]+\.hooks$',              10, 'pass'),
        @('A1 reproduction, previous SDK',      '^f3\.a1\.previous\.shift_cached_stale$',   1, 'pass'),
        @('A3 reproduction, hooks off',         '^f3\.a3\.shift_cached_stale$',             1, 'pass'),
        @('A10a sharing, previous SDK',         '^f3\.a10a\.previous_sharing$',             1, 'pass'),
        @('A10b reproduction, previous SDK',    '^f3\.a10b\.previous\.shift_cached_stale$', 1, 'pass'),
        @('A10b-ctl reproduction',              '^f3\.a10b_ctl\.shift_cached_stale$',       1, 'pass'),
        @('A10c reproduction, previous SDK',    '^f3\.a10c\.previous\.shift_cached_stale$', 1, 'pass'))
    foreach ($a in 'a2', 'a7', 'a8', 'a10a', 'a10b', 'a10b_ctl', 'a10c', 'a11b', 'oracle') {
        $Groups += , @("F3 $a checks", "^f3\.$a\.", 0, 'pass,info')
    }
    $Groups += , @('A5 live-patch, retained cache',     '^f3\.a5\.[^.]+\.retained_cache$', 3, 'pass')
    $Groups += , @('A15 timing records',                '^f3\.a15\.',                      3, 'info')
    foreach ($fmt in 'json', 'binary') {
        $Groups += , @("A4 $fmt steps",                 "^f3\.a4\.$fmt\.steps$",           1, 'pass')
        $Groups += , @("A4 $fmt correct",               "^f3\.a4\.$fmt\.[^.]+\.correct$", 19, 'pass')
        foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file') {
            $Groups += , @("A4 $fmt $k",                "^f3\.a4\.$fmt\.[^.]+\.$k$",      18, 'pass')
        }
        foreach ($k in 'raw_byte_identity', 'c27_recognised') {
            $Groups += , @("A4 $fmt $k",                "^f3\.a4\.$fmt\.[^.]+\.$k$",      18, 'info')
        }
    }
    $Groups += , @('A6 steps',                          '^f3\.a6\.steps$',                 1, 'pass')
    $Groups += , @('A6 comparison',                     '^f3\.a6\.[^.]+\.comparison$',     7, 'pass')
    $Groups += , @('A6 no_shader_rewrite',              '^f3\.a6\.[^.]+\.no_shader_rewrite$', 6, 'pass')
    $Groups += , @('A6 c27_stability',                  '^f3\.a6\.c27_stability$',         1, 'pass')
    $Groups += , @('C27 negative controls, per step',   '^f3\.c27\.controls\.(fuzion|previous|stock)\.', 0, 'pass')
    $Groups += , @('C27 controls coverage',             '^f3\.c27\.controls\.coverage$',   1, 'pass')
    $Groups += , @('C27 previous_stale_detected',       '^f3\.c27\.previous_stale_detected$', 1, 'pass')
    $Groups += , @('A9 previous-SDK identity',          '^regression\.previous_fuzion_identical\.', 0, 'pass')
    foreach ($k in 'original_unchanged', 'fuzion_copy_intact_after_run', 'previous_fuzion_intact_before_run',
                   'previous_fuzion_unchanged', 'cmft_mode', 'fuzion_extension_current', 'fuzion_built_from_these_patches') {
        $Groups += , @("sdk.$k",                        "^sdk\.$k$",                       1, 'pass')
    }

    $Ids = @{}
    ''
    '{0,-40} {1,5}  {2,-11} {3,-10} {4}' -f 'Required group', 'found', 'expected', 'status', 'result'
    foreach ($g in $Groups) {
        $name, $rx, $want, $allowed = $g
        $ok = $allowed -split ','
        $m = @($Cases.Where({ ([string]$_.id) -cmatch $rx }))
        $wrong = @($m.Where({ $ok -cnotcontains $_.status }))
        $countOk = if ($want -gt 0) { $m.Count -eq $want } else { $m.Count -ge 1 }
        $expect = if ($want -gt 0) { "$want" } else { 'at least 1' }
        if ($m.Count -eq 0) { $Problems.Add("MISSING: $name - no check matches $rx") }
        elseif (-not $countOk) { $Problems.Add("COUNT: $name - $($m.Count) checks, expected $expect") }
        foreach ($x in $wrong) { $Problems.Add("STATUS: $name - $($x.id) is $($x.status), expected $allowed") }
        $res = if ($m.Count -gt 0 -and $countOk -and $wrong.Count -eq 0) { 'OK' } else { 'NOT OK' }
        '{0,-40} {1,5}  {2,-11} {3,-10} {4}' -f $name, $m.Count, $expect, $allowed, $res
        $Ids[$name] = @($m.ForEach({ [string]$_.id }))
    }
    $p = @($Cases.Where({ $_.id -ceq 'sdk.fuzion_built_from_these_patches' }))
    if ($p.Count -eq 1 -and -not ([string]$p[0].detail).Contains('17 patches')) {
        $Problems.Add("sdk.fuzion_built_from_these_patches does not say '17 patches': $($p[0].detail)")
    }

    # The A4 and A6 step names, one to one
    $StepsOf = { param($ids, $at) @($ids | ForEach-Object { ($_ -split '\.')[$at] }) }
    foreach ($fmt in 'json', 'binary') {
        $all = & $StepsOf $Ids["A4 $fmt correct"] 3
        if ($all -cnotcontains 'fresh') { $Problems.Add("A4 ${fmt}: no fresh step among the correct checks") }
        $cached = @($all | Where-Object { $_ -cne 'fresh' })
        foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file',
                       'raw_byte_identity', 'c27_recognised') {
            $have = & $StepsOf $Ids["A4 $fmt $k"] 3
            $miss = @($cached | Where-Object { $have -cnotcontains $_ })
            $extra = @($have | Where-Object { $cached -cnotcontains $_ })
            if ($miss.Count -or $extra.Count) {
                $Problems.Add("A4 $fmt ${k}: steps differ from the cached steps (missing: $($miss -join ', '); extra: $($extra -join ', '))")
            }
        }
    }
    $cmp = & $StepsOf $Ids['A6 comparison'] 2
    $nsr = & $StepsOf $Ids['A6 no_shader_rewrite'] 2
    $extra = @($nsr | Where-Object { $cmp -cnotcontains $_ })
    if ($extra.Count) { $Problems.Add("A6 no_shader_rewrite steps without a comparison: $($extra -join ', ')") }
    if ($cmp -ccontains 'fresh') { $Problems.Add('A6 comparison includes the fresh step') }

    # Review markers, skips, totals (for information)
    foreach ($x in $Cases) {
        foreach ($k in 'STOP FOR REVIEW', 'not exercised', 'TARGET MISSED', 'ABOVE 1.10') {
            if (([string]$x.detail).Contains($k)) { $Review.Add("$k - $($x.id) ($($x.status))") }
        }
    }
    foreach ($x in $Cases.Where({ $_.status -ceq 'skip' })) {
        if ($x.id -cne 'parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic') {
            $d = [string]$x.detail
            $Review.Add("SKIP - $($x.id): $($d.Substring(0, [Math]::Min(120, $d.Length)))")
        }
    }
    $F3 = @($Cases.Where({ ([string]$_.id).StartsWith('f3.') }))
    $Rows = @(Select-String -LiteralPath (Join-Path $Results 'RESULTS.md') -Pattern '^\| `f3\.' -CaseSensitive).Count
    ''
    "F3 checks: $($F3.Count) in results.json, $Rows rows in RESULTS.md (for information; the Linux runs had 476)"
    if ($F3.Count -ne $Rows) { $Problems.Add("RESULTS.md has $Rows F3 rows, results.json has $($F3.Count) F3 checks") }
    "A9 previous-SDK identity checks: $($Ids['A9 previous-SDK identity'].Count) (the Linux runs had 147)"
    "C27 negative-control checks, per step: $($Ids['C27 negative controls, per step'].Count) (the Linux runs had 11)"
    ''
    if ($Problems.Count -eq 0) { 'REQUIRED CHECKS: ALL PRESENT, COMPLETE AND PASSED' }
    else { "REQUIRED CHECKS: NOT PASSED - $($Problems.Count) problem(s):"; $Problems | ForEach-Object { "  $_" } }
    if ($Review.Count -eq 0) { 'REVIEW ITEMS: none' }
    else {
        "REVIEW ITEMS: $($Review.Count) (for your report):"
        $Review | Select-Object -First 60 | ForEach-Object { "  $_" }
        if ($Review.Count -gt 60) { "  ... and $($Review.Count - 60) more" }
    }
}
} else {
    '(the stop above is not the empty-string key; the -AsHashtable copy does not run)'
}
'--- section 6: stderr.txt under fuzion (nothing should print between this line and part B)'
Get-ChildItem -LiteralPath (Join-Path $Results "fuzion") -Recurse -File -Filter stderr.txt | Select-Object FullName, Length
'===== Step 6, part B ====='
# ===== Step 6, part B: read-only investigation for your items 2 to 10 (added to the committed section 6) =====
# It reads results.json, RESULTS.md, the phase report.json files, the stderr.txt files, the archived gate 2b R2
# results in the checkout, and the new SDK through read-only Git commands. It writes, deletes and moves nothing,
# and no Git index is refreshed: every git command runs with --no-optional-locks, and none of them writes the index.
& {
    $ErrorActionPreference = 'Stop'
    $PSNativeCommandUseErrorActionPreference = $false
    $unset = @('Repo', 'Sdk', 'Previous', 'Work' | Where-Object { -not (Get-Variable -Name $_ -ValueOnly -ErrorAction SilentlyContinue) })
    if ($unset.Count) { throw ('Run Step 1 first in this window; not set: $' + ($unset -join ', $')) }
    if (-not (Get-Variable -Name Results -ValueOnly -ErrorAction SilentlyContinue)) {
        throw 'The first block of section 6 did not set $Results; send me its message. Part B read nothing.' }

    # What Steps 3 and 5 reported, and what the test design fixes
    $Baseline    = 'b7584c2414b560efc45088c633f510880ce19a0f'
    $SdkHead     = 'ca34cb1'          # Step 3: the extension commit, the SDK's HEAD
    $SdkPatch18  = 'dec2ff7'          # Step 3: patch 0018's commit, HEAD~1
    $SdkCommits  = 19                 # Step 3
    $WorkFiles   = 62150              # Step 5: files in $Work
    $WorkBytes   = 10661651270        # Step 5: bytes in $Work
    $PhaseCount  = [ordered]@{ fuzion = 157; stock = 146; previous = 147 }   # Step 5: report.json per side
    $DocSkip     = 'parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic'
    $DocSkipText = 'the shadow-map atlas is not modelled by lit_scene_check (this scene is checked in Krom)'
    $JsonPhases  = @('gameplay_forward', 'gameplay_deferred', 'npr_twirl')       # run_tests.py JSON_RUNTIME_PHASES
    $C10Rx       = '\b(getFloat32|getUint32|getInt16) is not a function'          # run_tests.py C10_SIGNATURE
    $ErrRx       = '\b[A-Za-z]*(Error|Exception)\b'                               # krom_runner.py ERROR_LINE
    $NoChange    = @('again_cached', 'group_renamed_order_kept', 'light_deleted', 'light_moved_between_scenes')  # F3_NO_CHANGE_CASES
    $Markers     = @('STOP FOR REVIEW', 'not exercised', 'TARGET MISSED', 'ABOVE 1.10')
    $G2bJson     = [IO.Path]::Combine($Repo, 'docs', 'phase3', 'test-results', 'goo-4.4.3-windows-si-2b-r2', 'results.json')

    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-66} {1}" -f $label, (& $Hide ([string]$value)) }
    $Cut = { param([string]$s, [int]$n = 150)
        $s = ($s -replace '\s+', ' ').Trim()
        if ($s.Length -gt $n) { $s.Substring(0, $n) + ' ...' } else { $s } }
    $Problems = [System.Collections.Generic.List[string]]::new()   # disagreements with the acceptance criteria
    $Review = [System.Collections.Generic.List[string]]::new()     # for your report; not failures
    $Acc = [ordered]@{}                                            # acceptance items 1-9: established or not
    $Full = { param([string]$p) [IO.Path]::GetFullPath($p).TrimEnd('\', '/') }
    $Fp = { param([string]$root)
        $items = @(Get-ChildItem -LiteralPath $root -Recurse -File -Force)
        $rows = [System.Collections.Generic.List[string]]::new($items.Count); $bytes = [long]0
        foreach ($f in $items) { $rows.Add($f.FullName.Substring($root.Length) + "`t" + $f.Length + "`t" + $f.LastWriteTimeUtc.Ticks); $bytes += $f.Length }
        $rows.Sort([StringComparer]::Ordinal)
        [pscustomobject]@{ Files = $items.Count; Bytes = $bytes; Text = $rows -join "`n" } }
    $IxFp = { param([string]$p)
        $i = Get-Item -LiteralPath $p -Force
        [pscustomobject]@{ Hash = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant(); Length = $i.Length
                           Time = $i.LastWriteTimeUtc.ToString('yyyy-MM-ddTHH:mm:ss.fffffffZ') } }
    $ReadJsonDoc = { param([string]$p)
        $fs = [IO.File]::OpenRead($p)
        try { [System.Text.Json.JsonDocument]::Parse($fs, [System.Text.Json.JsonDocumentOptions]::new()) } finally { $fs.Dispose() } }
    $Prop = { param($el, [string]$name)
        $v = [System.Text.Json.JsonElement]::new()
        if ($el.ValueKind -eq [System.Text.Json.JsonValueKind]::Object -and $el.TryGetProperty($name, [ref]$v)) { $v } else { $null } }
    $FirstError = { param([string]$text)
        $ls = @(($text -split "`r?`n") | ForEach-Object { $_.Trim() } | Where-Object { $_ })
        $hit = @($ls | Where-Object { $_ -cmatch $ErrRx -and -not $_.StartsWith('at ') } | Select-Object -First 1)
        if ($hit.Count) { $hit[0] } elseif ($ls.Count) { $ls[0] } else { '' } }
    # results.json is read with -AsHashtable (see section 0), so objects are dictionaries: count their keys.
    $Props = { param($o) if ($null -eq $o) { 0 } elseif ($o -is [System.Collections.IDictionary]) { $o.get_Count() }
               elseif ($o -is [array]) { $o.Count } else { 1 } }
    $EmptyKeys = { param($root)   # every object key that is the empty string: how many, and where
        $n = 0; $where = [System.Collections.Generic.List[string]]::new()
        $todo = [System.Collections.Generic.Stack[object]]::new(); $todo.Push(@('', $root))
        while ($todo.Count) {
            $path, $o = $todo.Pop()
            if ($o -is [System.Collections.IDictionary]) {
                foreach ($k in @($o.Keys)) {
                    if ([string]$k -ceq '') { $n++; if ($where.Count -lt 3) { $where.Add($path + '.""') } }
                    $todo.Push(@(($path + '.' + $k), $o[$k])) } }
            elseif ($o -is [array]) { for ($i = 0; $i -lt $o.Count; $i++) { $todo.Push(@(($path + "[$i]"), $o[$i])) } } }
        [pscustomobject]@{ Count = $n; At = @($where) } }

    'Step 6, part B: read-only investigation of the results (your items 2 to 10)'
    '--- 0. Before reading'
    try {
        & $Line 'PowerShell (must be 7):' $PSVersionTable.PSVersion
        if ($PSVersionTable.PSVersion.Major -ne 7) { throw 'Not PowerShell 7.' }
        $running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
        & $Line 'Blender or Krom processes running (must be 0):' $running
        if ($running) { throw 'Close Goo Engine and every Krom window, then run part B again.' }
        $WorkFull = & $Full $Work; $ResFull = & $Full $Results; $sep = [IO.Path]::DirectorySeparatorChar
        $inside = $ResFull.StartsWith($WorkFull + $sep, [StringComparison]::OrdinalIgnoreCase)
        & $Line '$Results (set by the first block of section 6) is inside $Work:' "$inside ($([IO.Path]::GetFileName($ResFull)))"
        if (-not $inside) { throw "`$Results is not inside `$Work: $Results" }
        $branch = (@(& git -C $Repo --no-optional-locks branch --show-current) -join '').Trim()
        $head = (@(& git -C $Repo --no-optional-locks rev-parse HEAD) -join '').Trim()
        $st = @(& git -C $Repo --no-optional-locks status --porcelain)
        & $Line 'checkout (must be main, b7584c2..., 0 changed):' "$branch $head, $($st.Count) changed"
        if ($branch -ne 'main' -or $head -ne $Baseline -or $st.Count) { $Problems.Add('The checkout is not clean main at b7584c2.') }
        $W0 = & $Fp $WorkFull
        & $Line '$Work files / bytes (must equal Step 5: 62,150 / 10,661,651,270):' ('{0:N0} / {1:N0}' -f $W0.Files, $W0.Bytes)
        if ($W0.Files -ne $WorkFiles -or $W0.Bytes -ne $WorkBytes) { $Problems.Add("`$Work holds $($W0.Files) files, $($W0.Bytes) bytes; Step 5 counted $WorkFiles, $WorkBytes.") }
        $IndexPath = [IO.Path]::Combine($Sdk, '.git', 'index')
        $Ix0 = & $IxFp $IndexPath
        & $Line '$Sdk .git index, before part B: bytes / last write (UTC):' "$($Ix0.Length) / $($Ix0.Time)"
        & $Line '    SHA-256:' $Ix0.Hash
        $RepoIxPath = [IO.Path]::Combine($Repo, '.git', 'index')
        $RIx0 = if ([IO.File]::Exists($RepoIxPath)) { & $IxFp $RepoIxPath } else { $null }
        & $Line 'checkout .git index, before part B: bytes / SHA-256:' $(if ($RIx0) { "$($RIx0.Length) / $($RIx0.Hash)" } else { 'not found' })
        # -AsHashtable: Windows runs record a GPU engine with no type name as an object key that is the empty
        # string (perf.<phase>.<side>.gpu_per_adapter[].other_pct), which ConvertFrom-Json refuses without it.
        $R = Get-Content -LiteralPath (Join-Path $ResFull 'results.json') -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable -DateKind String
        $Cases = @($R.cases)
        $C = [System.Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
        foreach ($x in $Cases) { $C[[string]$x.id] = $x }
        $G2 = Get-Content -LiteralPath $G2bJson -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable -DateKind String
        $G2C = [System.Collections.Generic.Dictionary[string, object]]::new([StringComparer]::Ordinal)
        foreach ($x in @($G2.cases)) { $G2C[[string]$x.id] = $x }
        & $Line 'results.json cases / gate 2b R2 archived cases (5,606):' "$($Cases.Count) / $($G2C.Count)"
        $EK = & $EmptyKeys $R; $EKg = & $EmptyKeys $G2
        & $Line 'object keys that are the empty string, results.json / gate 2b R2 (78):' "$($EK.Count) / $($EKg.Count)"
        if ($EK.Count) { & $Line '    for example:' (& $Cut ($EK.At -join '; ') 200) }
    } catch { ''; 'Step 6: STOP - ' + (& $Hide $_.Exception.Message); 'Part B stopped before its checks. Send me this output.'; return }

    # Write-Output -NoEnumerate: a group of one check stays an array of one (a lone dictionary would report its key count).
    $Match = { param([string]$rx) Write-Output -NoEnumerate @($Cases.Where({ ([string]$_.id) -cmatch $rx })) }
    $Show = { param([string]$id, [string[]]$ok = @('pass'), [int]$n = 150)
        if (-not $C.ContainsKey($id)) { '    {0,-5} {1}: MISSING' -f '-', $id; $Problems.Add("MISSING: $id"); return }
        $x = $C[$id]
        '    {0,-5} {1}: {2}' -f $x.status, $id, (& $Hide (& $Cut ([string]$x.detail) $n))
        if ($ok -cnotcontains [string]$x.status) { $Problems.Add("$id is $($x.status), expected $($ok -join ' or ')") } }
    $DetailOf = { param([string]$id) if ($C.ContainsKey($id)) { [string]$C[$id].detail } else { '' } }
    $Status = { param([object[]]$m) (@($m | Group-Object -Property status -CaseSensitive | Sort-Object Name | ForEach-Object { "$($_.Name) $($_.Count)" }) -join ', ') }

    # ---------------------------------------------------------------- 1
    '--- 1. The run, and the 56 required groups with the statuses actually found'
    try {
        $b = $R.blender
        & $Line 'label / Blender:' "$($R.label) / $($b.version_string), goo=$($b.goo)"
        & $Line 'test checkout / SDK built from (both must be b7584c2...):' "$($R.checkout_commit) / $($R.fuzion_commit)"
        if ($R.checkout_commit -cne $Baseline -or $R.fuzion_commit -cne $Baseline) { $Problems.Add('results.json does not name b7584c2 as both the test checkout and the SDK source.') }
        $mode = "target=$($R.target) compile=$($R.compile) run=$($R.run) headless=$($R.headless) world_probes_skipped=$($R.skip_world_probes) stand_in_tools=$($R.stand_in_tools)"
        & $Line 'run mode (must be krom, True, True, True, False, False):' $mode
        if ($R.target -cne 'krom' -or $R.compile -ne $true -or $R.run -ne $true -or $R.headless -ne $true -or $R.skip_world_probes -ne $false -or $R.stand_in_tools -ne $false) {
            $Problems.Add("The run is not a full Krom run: $mode") }
        $n = $R.counts
        $tally = @{}; foreach ($x in $Cases) { $tally[[string]$x.status] = 1 + [int]$tally[[string]$x.status] }
        $agree = ([int]$tally['pass'] -eq $n.pass) -and ([int]$tally['fail'] -eq $n.fail) -and ([int]$tally['skip'] -eq $n.skip) -and ([int]$tally['info'] -eq $n.info) -and ([int]$tally['xfail'] -eq $n.xfail)
        & $Line 'counts (pass/fail/skip/xfail/info) agree with the cases:' "$agree ($($n.pass)/$($n.fail)/$($n.skip)/$($n.xfail)/$($n.info))"
        if (-not $agree) { $Problems.Add('The counts in results.json do not match its cases.') }
        $Acc['1'] = ($R.fuzion_failures -eq 0 -and $R.stock_failures -eq 0 -and $n.fail -eq 0)

        $Groups = @(
            @('F3 sub-runs, this SDK',              '^f3\.fuzion\.[^.]+\.subruns$',            12, 'pass'),
            @('F3 sub-runs, previous SDK',          '^f3\.previous\.[^.]+\.subruns$',          12, 'pass'),
            @('F3 sub-run, stock (f3_nested)',      '^f3\.stock\.f3_nested\.subruns$',          1, 'pass'),
            @('Patch 0018 hooks, this SDK',         '^f3\.fuzion\.[^.]+\.hooks$',              10, 'pass'),
            @('A1 reproduction, previous SDK',      '^f3\.a1\.previous\.shift_cached_stale$',   1, 'pass'),
            @('A3 reproduction, hooks off',         '^f3\.a3\.shift_cached_stale$',             1, 'pass'),
            @('A10a sharing, previous SDK',         '^f3\.a10a\.previous_sharing$',             1, 'pass'),
            @('A10b reproduction, previous SDK',    '^f3\.a10b\.previous\.shift_cached_stale$', 1, 'pass'),
            @('A10b-ctl reproduction',              '^f3\.a10b_ctl\.shift_cached_stale$',       1, 'pass'),
            @('A10c reproduction, previous SDK',    '^f3\.a10c\.previous\.shift_cached_stale$', 1, 'pass'))
        foreach ($a in 'a2', 'a7', 'a8', 'a10a', 'a10b', 'a10b_ctl', 'a10c', 'a11b', 'oracle') { $Groups += , @("F3 $a checks", "^f3\.$a\.", 0, 'pass,info') }
        $Groups += , @('A5 live-patch, retained cache', '^f3\.a5\.[^.]+\.retained_cache$', 3, 'pass')
        $Groups += , @('A15 timing records', '^f3\.a15\.', 3, 'info')
        foreach ($fmt in 'json', 'binary') {
            $Groups += , @("A4 $fmt steps", "^f3\.a4\.$fmt\.steps$", 1, 'pass')
            $Groups += , @("A4 $fmt correct", "^f3\.a4\.$fmt\.[^.]+\.correct$", 19, 'pass')
            foreach ($k in 'comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file') { $Groups += , @("A4 $fmt $k", "^f3\.a4\.$fmt\.[^.]+\.$k$", 18, 'pass') }
            foreach ($k in 'raw_byte_identity', 'c27_recognised') { $Groups += , @("A4 $fmt $k", "^f3\.a4\.$fmt\.[^.]+\.$k$", 18, 'info') } }
        $Groups += , @('A6 steps', '^f3\.a6\.steps$', 1, 'pass')
        $Groups += , @('A6 comparison', '^f3\.a6\.[^.]+\.comparison$', 7, 'pass')
        $Groups += , @('A6 no_shader_rewrite', '^f3\.a6\.[^.]+\.no_shader_rewrite$', 6, 'pass')
        $Groups += , @('A6 c27_stability', '^f3\.a6\.c27_stability$', 1, 'pass')
        $Groups += , @('C27 negative controls, per step', '^f3\.c27\.controls\.(fuzion|previous|stock)\.', 0, 'pass')
        $Groups += , @('C27 controls coverage', '^f3\.c27\.controls\.coverage$', 1, 'pass')
        $Groups += , @('C27 previous_stale_detected', '^f3\.c27\.previous_stale_detected$', 1, 'pass')
        $Groups += , @('A9 previous-SDK identity', '^regression\.previous_fuzion_identical\.', 0, 'pass')
        foreach ($k in 'original_unchanged', 'fuzion_copy_intact_after_run', 'previous_fuzion_intact_before_run',
                       'previous_fuzion_unchanged', 'cmft_mode', 'fuzion_extension_current', 'fuzion_built_from_these_patches') { $Groups += , @("sdk.$k", "^sdk\.$k$", 1, 'pass') }
        '{0,-40} {1,5}  {2,-11} {3}' -f 'Required group', 'found', 'expected', 'statuses found'
        $GroupsOk = $true; $inGroups = 0
        foreach ($g in $Groups) {
            $name, $rx, $want, $allowed = $g
            $m = & $Match $rx; $inGroups += $m.Count
            $ok = ($(if ($want -gt 0) { $m.Count -eq $want } else { $m.Count -ge 1 })) -and @($m.Where({ ($allowed -split ',') -cnotcontains $_.status })).Count -eq 0
            if (-not $ok) { $GroupsOk = $false; $Problems.Add("Required group not as designed: $name ($($m.Count) found; $(& $Status $m))") }
            '{0,-40} {1,5}  {2,-11} {3}{4}' -f $name, $m.Count, $(if ($want -gt 0) { "$want" } else { 'at least 1' }), (& $Status $m), $(if ($ok) { '' } else { '   <- NOT AS DESIGNED' }) }
        & $Line 'required groups (procedure: 56) / checks in them:' "$($Groups.Count) / $inGroups"
        if ($Groups.Count -ne 56) { $Problems.Add("Part B defines $($Groups.Count) required groups, not 56.") }
        foreach ($x in $Cases) { foreach ($k in $Markers) { if (([string]$x.detail).Contains($k)) { $Review.Add("Review marker '$k': $($x.id) ($($x.status))") } } }

        '  1b. Compared with the accepted gate 2b R2 Windows run (archived in the checkout; for information)'
        $common = @($C.Keys | Where-Object { $G2C.ContainsKey($_) })
        $changed = @($common | Where-Object { [string]$C[$_].status -cne [string]$G2C[$_].status } | Sort-Object)
        $gone = @($G2C.Keys | Where-Object { -not $C.ContainsKey($_) } | Sort-Object)
        & $Line '    checks in both runs / same status / changed status:' "$($common.Count) / $($common.Count - $changed.Count) / $($changed.Count)"
        & $Line '    checks only in this run / only in gate 2b R2:' "$($C.Count - $common.Count) / $($gone.Count)"
        foreach ($id in ($changed | Select-Object -First 25)) { "      changed: $id  $($G2C[$id].status) -> $($C[$id].status)" }
        foreach ($id in ($gone | Select-Object -First 25)) { "      only in gate 2b R2: $id ($($G2C[$id].status))" }
        $worse = @($changed | Where-Object { [string]$G2C[$_].status -ceq 'pass' })
        if ($worse.Count) { $Review.Add("$($worse.Count) check(s) passed in gate 2b R2 and do not pass now: " + (($worse | Select-Object -First 10) -join ', ')) }
        if ($gone.Count) { $Review.Add("$($gone.Count) check(s) of gate 2b R2 are absent now: " + (($gone | Select-Object -First 10) -join ', ')) }
    } catch { $Problems.Add('Section 1 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 2
    '--- 2. The skipped check'
    try {
        $Skips = @($Cases.Where({ $_.status -ceq 'skip' }))
        & $Line 'skipped checks (Step 5: 1):' $Skips.Count
        foreach ($x in $Skips) { "    skip  $($x.id): $(& $Hide (& $Cut ([string]$x.detail) 200))" }
        $docOk = $Skips.Count -eq 1 -and [string]$Skips[0].id -ceq $DocSkip -and [string]$Skips[0].detail -ceq $DocSkipText
        & $Line 'it is the documented skip (same id, same text):' $docOk
        if (-not $docOk) { $Problems.Add('The skipped checks are not exactly the one documented skip.') }
        $g2s = @($G2.cases | Where-Object { $_.status -ceq 'skip' })
        $same = $g2s.Count -eq 1 -and [string]$g2s[0].id -ceq $DocSkip -and [string]$g2s[0].detail -ceq $DocSkipText
        & $Line 'gate 2b R2 skipped the same check with the same text:' $same
        '  The scene is checked in Krom instead:'
        foreach ($id in 'parity.s2r.lit_s2r_atlas_deferred.krom_vs_analytic', 'parity.s2r.lit_s2r_atlas_deferred.krom_vs_goo') { & $Show $id @('pass') 170 }
    } catch { $Problems.Add('Section 2 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 3
    '--- 3. stderr.txt files (Krom script exceptions)'
    try {
        $Se = @(Get-ChildItem -LiteralPath $ResFull -Recurse -File -Force -Filter 'stderr.txt' | Sort-Object FullName)
        & $Line 'stderr.txt files in the results folder (Step 5: 3):' $Se.Count
        $c10Phases = [System.Collections.Generic.List[string]]::new()
        foreach ($f in $Se) {
            $rel = [IO.Path]::GetRelativePath($ResFull, $f.FullName); $parts = @($rel -split '[\\/]')
            $side = $parts[0]; $phase = if ($parts.Count -gt 1) { $parts[1] } else { '' }
            $shape = $parts.Count -eq 4 -and $parts[2] -ceq 'krom-cwd'
            $text = [IO.File]::ReadAllText($f.FullName)
            $first = & $FirstError $text
            $nLines = @(($text -split "`r?`n") | Where-Object { $_.Trim() }).Count
            $hit = $text -cmatch $C10Rx
            "  $(& $Hide $rel)"
            & $Line '    side / phase / Krom working folder (krom-cwd):' "$side / $phase / $shape"
            & $Line '    bytes / lines / SHA-256:' "$($f.Length) / $nLines / $((Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant())"
            & $Line '    error line:' (& $Cut $first 200)
            & $Line '    C10 signature (getFloat32/getUint32/getInt16 is not a function):' $hit
            $cwdSame = $false; $sig = $null; $repFirst = $null
            $rp = [IO.Path]::Combine($ResFull, $side, $phase, 'report.json')
            if ($phase -and (Test-Path -LiteralPath $rp -PathType Leaf)) {
                $d = & $ReadJsonDoc $rp
                try {
                    $run = & $Prop $d.RootElement 'run'
                    $cw = & $Prop $run 'cwd'; $cs = & $Prop $run 'c10_signature'; $se2 = & $Prop $run 'script_errors'
                    if ($null -ne $cw -and $cw.ValueKind -eq [System.Text.Json.JsonValueKind]::String) { $cwdSame = (& $Full $cw.GetString()) -ieq (& $Full $f.DirectoryName) }
                    if ($null -ne $cs) { $sig = $cs.ValueKind -eq [System.Text.Json.JsonValueKind]::True }
                    if ($null -ne $se2 -and $se2.ValueKind -eq [System.Text.Json.JsonValueKind]::String) { $repFirst = & $FirstError $se2.GetString() }
                } finally { $d.Dispose() } }
            & $Line '    report.json: Krom ran there / c10_signature / same error line:' "$cwdSame / $sig / $($repFirst -ceq $first)"
            $rt = @($Cases.Where({ ([string]$_.id).StartsWith("runtime.$side.$phase.", [StringComparison]::Ordinal) }))
            $rtC10 = @($rt.Where({ $_.status -ceq 'xfail' -and ([string]$_.detail).StartsWith('known stock defect C10') }))
            $rtBad = @($rt.Where({ $_.status -ceq 'fail' }))
            & $Line '    runtime checks of this phase: statuses / C10 xfail:' "$(& $Status $rt) / $($rtC10.Count)"
            $hd = @($Cases.Where({ ([string]$_.id).StartsWith("headless.$side.$phase.", [StringComparison]::Ordinal) }))
            & $Line '    headless checks of this phase (information):' (& $Status $hd)
            $rep = if ($C.ContainsKey("c10.reproduced_on_stock.$phase")) { $C["c10.reproduced_on_stock.$phase"] } else { $null }
            $fix = if ($C.ContainsKey("c10.fixed.$phase")) { $C["c10.fixed.$phase"] } else { $null }
            & $Show "c10.reproduced_on_stock.$phase" @('pass') 160
            & $Show "c10.fixed.$phase" @('pass') 160
            $fzSe = Test-Path -LiteralPath ([IO.Path]::Combine($ResFull, 'fuzion', $phase, 'krom-cwd', 'stderr.txt'))
            & $Line '    the Fuzion SDK''s run of this phase left no stderr.txt:' (-not $fzSe)
            $doc = $side -ceq 'stock' -and $JsonPhases -ccontains $phase -and $shape -and $hit -and $cwdSame -and $sig -eq $true -and
                   $null -ne $rep -and $rep.status -ceq 'pass' -and ([string]$rep.detail) -ceq $first.Substring(0, [Math]::Min(300, $first.Length)) -and $rtC10.Count -ge 1 -and $rtBad.Count -eq 0 -and
                   $null -ne $fix -and $fix.status -ceq 'pass' -and -not $fzSe
            & $Line '    classification:' $(if ($doc) { 'documented stock defect C10 (JSON scene data; fixed by SDK patch 0004)' } else { 'NOT shown to be a documented stock defect' })
            if ($doc) { $c10Phases.Add($phase) } else { $Problems.Add("stderr.txt not shown to be the documented stock C10 defect: $rel") } }
        & $Line 'stock JSON runtime phases with the C10 crash (gameplay_forward, gameplay_deferred, npr_twirl):' "$($c10Phases.Count) of 3"
        foreach ($p in $JsonPhases) {
            $a = if ($C.ContainsKey("c10.reproduced_on_stock.$p")) { [string]$C["c10.reproduced_on_stock.$p"].detail } else { '' }
            $g = if ($G2C.ContainsKey("c10.reproduced_on_stock.$p")) { [string]$G2C["c10.reproduced_on_stock.$p"].detail } else { '' }
            & $Line "    gate 2b R2 recorded the same C10 error for ${p}:" ($a -ceq $g -and $a.Length -gt 0) }
        $xf = @($Cases.Where({ $_.status -ceq 'xfail' }))
        $xfKinds = @($xf | ForEach-Object { $m = [regex]::Match([string]$_.detail, '^known stock defect (C\d+)'); if ($m.Success) { $m.Groups[1].Value } else { 'other' } } | Group-Object -CaseSensitive | Sort-Object Name | ForEach-Object { "$($_.Name) $($_.Count)" })
        & $Line 'expected stock failures (xfail) by documented defect:' "$($xf.Count): $($xfKinds -join ', ')"
        $other = @($xf | Where-Object { -not ([string]$_.detail).StartsWith('known stock defect C') })
        if ($other.Count) { $Problems.Add("$($other.Count) xfail check(s) do not name a documented stock defect: " + (($other | Select-Object -First 5 | ForEach-Object id) -join ', ')) }
        $g2Xfail = @($G2.cases | Where-Object { $_.status -ceq 'xfail' } | ForEach-Object { [string]$_.id })
        $nx = @($xf | ForEach-Object { [string]$_.id })
        $onlyNow = @($nx | Where-Object { $g2Xfail -cnotcontains $_ }); $onlyThen = @($g2Xfail | Where-Object { $nx -cnotcontains $_ })
        & $Line 'xfail checks: only in this run / only in gate 2b R2 (110 in both = same set):' "$($onlyNow.Count) / $($onlyThen.Count)"
        foreach ($id in ($onlyNow + $onlyThen | Select-Object -First 10)) { "      differs: $id" }
        if ($onlyNow.Count -or $onlyThen.Count) { $Review.Add("The xfail set differs from gate 2b R2: $($onlyNow.Count) new, $($onlyThen.Count) gone.") }
    } catch { $Problems.Add('Section 3 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 4
    '--- 4. A14, and the new SDK checked without refreshing its Git index'
    try {
        '  A14 (acceptance item 7):'
        $a14 = $true
        foreach ($id in 'sdk.original_unchanged', 'sdk.fuzion_copy_intact_after_run', 'sdk.previous_fuzion_unchanged') {
            & $Show $id; if (-not ($C.ContainsKey($id) -and $C[$id].status -ceq 'pass')) { $a14 = $false } }
        '  Related SDK checks:'
        foreach ($id in 'sdk.previous_fuzion_intact_before_run', 'sdk.stock_copy_intact_after_run', 'sdk.fuzion_built_from_these_patches',
                        'sdk.fuzion_extension_current', 'sdk.fuzion_runtime_sources_current') { & $Show $id }
        "  The new SDK's Git repository (read-only commands; none writes the index):"
        $Gx = @('-C', $Sdk, '--no-optional-locks', '-c', 'core.autocrlf=false', '-c', 'core.fsmonitor=false', '-c', 'core.quotepath=true')
        $h0 = (@(& git @Gx rev-parse HEAD) -join '').Trim(); $h1 = (@(& git @Gx rev-parse 'HEAD~1') -join '').Trim()
        $cnt = (@(& git @Gx rev-list --count HEAD) -join '').Trim(); $subj = (@(& git @Gx log -1 --format=%s) -join '').Trim()
        & $Line '    HEAD (Step 3: ca34cb1, the extension commit):' $h0
        & $Line '    HEAD~1 (Step 3: dec2ff7, patch 0018):' $h1
        & $Line '    commits (Step 3: 19) / HEAD names b7584c2:' "$cnt / $($subj.Contains($Baseline))"
        $sdkOk = $h0.StartsWith($SdkHead) -and $h1.StartsWith($SdkPatch18) -and $cnt -eq "$SdkCommits" -and $subj.Contains($Baseline)
        if (-not $sdkOk) { $Problems.Add("The SDK's commits are not the ones Step 3 built: HEAD $h0, HEAD~1 $h1, $cnt commits.") }
        $st = @(& git @Gx status --porcelain=v1 --untracked-files=normal); $stCode = $LASTEXITCODE
        & $Line '    git status --porcelain, without writing the index (must be empty):' "$($st.Count) line(s), exit $stCode"
        if ($st.Count -or $stCode -ne 0) { $sdkOk = $false; $Problems.Add("git status in the SDK is not clean: " + (($st | Select-Object -First 5) -join '; ')) }
        $stage = @(& git @Gx ls-files --stage); $tree = @(& git @Gx ls-tree -r --full-tree HEAD)
        $ixRows = @($stage | ForEach-Object { $m = [regex]::Match($_, '^(\d{6}) ([0-9a-f]{40}) (\d)\t(.+)$'); "$($m.Groups[1].Value) $($m.Groups[2].Value) $($m.Groups[3].Value) $($m.Groups[4].Value)" })
        $trRows = @($tree | ForEach-Object { $m = [regex]::Match($_, '^(\d{6}) \w+ ([0-9a-f]{40})\t(.+)$'); "$($m.Groups[1].Value) $($m.Groups[2].Value) 0 $($m.Groups[3].Value)" })
        $sameIx = $stage.Count -gt 0 -and (($ixRows | Sort-Object -CaseSensitive) -join "`n") -ceq (($trRows | Sort-Object -CaseSensitive) -join "`n")
        & $Line '    index entries / HEAD files / identical (mode, blob, path; stage 0):' "$($stage.Count) / $($tree.Count) / $sameIx"
        if (-not $sameIx) { $sdkOk = $false; $Problems.Add('The SDK index differs from its HEAD commit.') }
        $paths = @($stage | ForEach-Object { ($_ -split "`t", 2)[1] }); $oids = @($stage | ForEach-Object { ($_ -split ' ')[1] })
        $missing = @($paths | Where-Object { -not $_.StartsWith('"') -and -not (Test-Path -LiteralPath ([IO.Path]::Combine($Sdk, $_)) -PathType Leaf) })
        $diff = [System.Collections.Generic.List[string]]::new(); $hashed = 0; $hCode = 0
        if ($missing.Count -eq 0 -and $paths.Count) {
            $hs = @($paths | & git @Gx hash-object --no-filters --stdin-paths); $hCode = $LASTEXITCODE; $hashed = $hs.Count
            for ($i = 0; $i -lt $paths.Count; $i++) { if ($i -ge $hs.Count -or $hs[$i] -cne $oids[$i]) { $diff.Add($paths[$i]) } } }
        & $Line '    tracked files missing / hashed / bytes differ from the index blob:' "$($missing.Count) / $hashed (exit $hCode) / $($diff.Count)"
        foreach ($p in ($missing + $diff | Select-Object -First 10)) { "      $p" }
        if ($missing.Count -or $diff.Count -or $hCode -ne 0 -or $hashed -ne $paths.Count) { $sdkOk = $false; $Problems.Add("SDK tracked files: $($missing.Count) missing, $($diff.Count) differ from the index.") }
        $unt = @(& git @Gx ls-files --others --exclude-standard)
        $ign = @(& git @Gx ls-files --others --ignored --exclude-standard)
        $man = [IO.Path]::Combine($Sdk, 'FUZION_SDK_MANIFEST.tsv')
        $rows = @([IO.File]::ReadAllLines($man) | Where-Object { $_ -and -not $_.StartsWith('#') })
        $manSet = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
        foreach ($row in $rows) { [void]$manSet.Add(($row -split "`t")[0]) }
        $manTops = [System.Collections.Generic.HashSet[string]]::new([string[]]@($manSet | ForEach-Object { ($_ -split '/')[0] }), [StringComparer]::Ordinal)
        # files Git ignores outside the toolchain folders (for example __pycache__ under armory): must be none
        $ignOut = @($ign | Where-Object { -not $manSet.Contains($_) -and -not $manTops.Contains(($_ -split '/')[0]) })
        # every file now on disk outside armory, armory.py, .git and the SDK's own records, against the manifest
        $own = @('.git', '.gitignore', 'armory', 'armory.py', 'FUZION_SDK.json', 'FUZION_SDK_MANIFEST.tsv')
        $disk = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
        foreach ($e in [IO.Directory]::EnumerateFileSystemEntries($Sdk)) {
            $name = [IO.Path]::GetFileName($e); if ($own -ccontains $name) { continue }
            if ([IO.File]::Exists($e)) { [void]$disk.Add($name) }
            else { foreach ($f in [IO.Directory]::EnumerateFiles($e, '*', [IO.SearchOption]::AllDirectories)) { [void]$disk.Add([IO.Path]::GetRelativePath($Sdk, $f).Replace('\', '/')) } } }
        $extra = @($disk | Where-Object { -not $manSet.Contains($_) } | Sort-Object); $absent = @($manSet | Where-Object { -not $disk.Contains($_) } | Sort-Object)
        & $Line '    untracked files not ignored (must be 0):' $unt.Count
        & $Line '    files Git ignores outside the toolchain folders (must be 0):' $ignOut.Count
        & $Line '    toolchain files on disk / in FUZION_SDK_MANIFEST.tsv / extra / absent:' "$($disk.Count) / $($manSet.Count) / $($extra.Count) / $($absent.Count)"
        foreach ($p in (@($unt) + @($ignOut) + @($extra) + @($absent) | Select-Object -First 10)) { "      $p" }
        if ($unt.Count -or $ignOut.Count -or $extra.Count -or $absent.Count) { $sdkOk = $false; $Problems.Add("SDK files outside Git's tracking differ from the build: $($unt.Count) untracked, $($ignOut.Count) ignored outside the toolchain, $($extra.Count) extra, $($absent.Count) absent.") }
        "    hashing $($rows.Count) toolchain files against FUZION_SDK_MANIFEST.tsv (this can take a minute) ..."
        $clock = [Diagnostics.Stopwatch]::StartNew(); $tb = [long]0; $tBad = [System.Collections.Generic.List[string]]::new()
        foreach ($row in $rows) {
            $rel, $size, $sha = $row -split "`t"; $p = [IO.Path]::Combine($Sdk, $rel)
            if (-not [IO.File]::Exists($p)) { $tBad.Add("$rel (absent)"); continue }
            $len = ([IO.FileInfo]::new($p)).Length; $tb += $len
            if ($len -ne [long]$size) { $tBad.Add("$rel (size)"); continue }
            $fs = [IO.File]::OpenRead($p)
            try { $hx = [Convert]::ToHexString([System.Security.Cryptography.SHA256]::HashData($fs)).ToLowerInvariant() } finally { $fs.Dispose() }
            if ($hx -cne $sha) { $tBad.Add("$rel (SHA-256)") } }
        & $Line '    toolchain files hashed against FUZION_SDK_MANIFEST.tsv / differ:' ('{0:N0} files, {1:N0} bytes, {2:N1} s / {3}' -f $rows.Count, $tb, $clock.Elapsed.TotalSeconds, $tBad.Count)
        foreach ($p in ($tBad | Select-Object -First 10)) { "      $p" }
        if ($tBad.Count) { $sdkOk = $false; $Problems.Add("$($tBad.Count) SDK toolchain file(s) differ from FUZION_SDK_MANIFEST.tsv.") }
        $Ix1 = & $IxFp $IndexPath
        $ixSame = $Ix1.Hash -ceq $Ix0.Hash -and $Ix1.Length -eq $Ix0.Length -and $Ix1.Time -ceq $Ix0.Time
        & $Line '    .git index unchanged by these commands (SHA-256, bytes, time):' $ixSame
        if (-not $ixSame) { $Problems.Add('The SDK .git index changed while part B ran.') }
        & $Line '    the SDK content is the content Step 3 built:' $sdkOk
        $Acc['7'] = $a14 -and $sdkOk -and $ixSame
    } catch { $Problems.Add('Section 4 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 5
    '--- 5. F3 reproductions and negative controls (Goo: each needs at least 1 stale material; 0 = STOP FOR REVIEW)'
    try {
        $Repro = @(@('A1, previous SDK', 'f3.a1.previous.shift_cached_stale'),
                   @('A3, this SDK, both hooks unregistered (control)', 'f3.a3.shift_cached_stale'),
                   @('A10b, previous SDK, Batch Materials', 'f3.a10b.previous.shift_cached_stale'),
                   @('A10b-ctl, key on, recheck off (control)', 'f3.a10b_ctl.shift_cached_stale'),
                   @('A10c, previous SDK, Batch Materials', 'f3.a10c.previous.shift_cached_stale'))
        '{0,-50} {1,-6} {2}' -f 'Reproduction', 'status', 'stale materials (the Linux stand-ins: 18 of 21)'
        $reproOk = $true; $sets = [ordered]@{}
        foreach ($row in $Repro) {
            $x = if ($C.ContainsKey($row[1])) { $C[$row[1]] } else { $null }
            if ($null -eq $x) { '{0,-50} {1,-6} {2}' -f $row[0], '-', 'MISSING'; $reproOk = $false; $Problems.Add("MISSING: $($row[1])"); continue }
            $m = [regex]::Match([string]$x.detail, '(\d+) of (\d+) stale'); $k = if ($m.Success) { [int]$m.Groups[1].Value } else { -1 }
            $stale = @($x.data.stale | ForEach-Object { [string]$_ }); $sets[$row[0]] = (($stale | Sort-Object -CaseSensitive) -join '|')
            '{0,-50} {1,-6} {2}' -f $row[0], $x.status, $(if ($m.Success) { "$($m.Value) (data: $($stale.Count))" } else { 'count not found' })
            if ($x.status -cne 'pass' -or $k -lt 1 -or $stale.Count -ne $k -or ([string]$x.detail).Contains('STOP FOR REVIEW')) { $reproOk = $false; $Problems.Add("Reproduction not shown: $($row[1]) ($($x.status), $k stale)") } }
        $distinct = @($sets.Values | Select-Object -Unique)
        & $Line 'the same stale materials in all five reproductions:' "$($distinct.Count -eq 1) ($($distinct.Count) distinct set(s))"
        '  Related checks (pre-edit isolation, hooks, Clean as a workaround):'
        foreach ($id in 'f3.a1.previous.clean_correct', 'f3.a3.hooks_unregistered', 'f3.a3.no_stored_key', 'f3.a3.clean_correct',
                        'f3.a10b.pre_edit', 'f3.a10b.previous.pre_edit', 'f3.a10b_ctl.pre_edit', 'f3.a10b_ctl.hooks', 'f3.a10b_ctl.previous.pre_edit',
                        'f3.a10c.pre_edit', 'f3.a10c.previous.pre_edit', 'f3.a10c.previous.clean_correct') { & $Show $id @('pass') 130 }
        foreach ($id in 'f3.a10b_ctl.live_light_group_change', 'f3.a10b_ctl.previous.shift_cached') { & $Show $id @('info') 130 }
        $Acc['2'] = $reproOk
    } catch { $Problems.Add('Section 5 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 6
    '--- 6. Correctness by the oracle, retained cache, both scene-data formats, F3A-10 comparisons'
    try {
        $CorrectOk = $true
        $Correct = { param([string]$label, [string]$rx, [int]$want)
            $m = & $Match $rx
            $good = @($m.Where({ $mm = [regex]::Match([string]$_.detail, '(\d+) of (\d+) correct by the oracle \(want (\d+)\)')
                $_.status -ceq 'pass' -and $mm.Success -and [int]$mm.Groups[1].Value -eq $want -and [int]$mm.Groups[2].Value -eq $want -and [int]$mm.Groups[3].Value -eq $want }))
            $fresh = @($m.Where({ ([string]$_.detail).Contains("every material's constants equal the fresh export's") })).Count
            & $Line "${label}:" ("{0} step(s), {1} with {2} of {2} correct; {3} equal to the fresh export's constants" -f $m.Count, $good.Count, $want, $fresh)
            foreach ($x in @($m.Where({ $good -notcontains $_ }))) { $Problems.Add("${label}: $($x.id) $($x.status): $(& $Cut ([string]$x.detail) 120)") }
            if ($m.Count -eq 0 -or $good.Count -ne $m.Count) { Set-Variable -Name CorrectOk -Value $false -Scope 1 } }
        & $Correct 'A1 previous SDK (fresh, again_cached)' '^f3\.a1\.previous\.[^.]+\.correct$' 21
        & $Correct 'A2' '^f3\.a2\.[^.]+\.correct$' 21
        & $Correct 'A4 json' '^f3\.a4\.json\.[^.]+\.correct$' 24
        & $Correct 'A4 binary' '^f3\.a4\.binary\.[^.]+\.correct$' 24
        & $Correct 'A5' '^f3\.a5\.[^.]+\.correct$' 21
        & $Correct 'A10a' '^f3\.a10a\.correct$' 2
        & $Correct 'A10b' '^f3\.a10b\.[^.]+\.correct$' 21
        & $Correct 'A10c' '^f3\.a10c\.[^.]+\.correct$' 21
        & $Show 'f3.a2.rewrite_targets' @('info') 170
        $Acc['3'] = $CorrectOk

        '  A4, both scene-data formats (19 steps each: fresh and 18 cached):'
        $A4Ok = $true
        foreach ($fmt in 'json', 'binary') {
            $scene = if ($fmt -ceq 'json') { 'LitS2R.json' } else { 'LitS2R.arm' }
            $k = { param($what) & $Match "^f3\.a4\.$fmt\.[^.]+\.$what$" }
            $count = { param($m, [scriptblock]$ok) @($m.Where($ok)).Count }
            $sc = & $k 'scene_file'; $dm = & $k 'dimensions'; $cp = & $k 'comparison'; $sh = & $k 'shader_content'; $fx = & $k 'fixture'; $rb = & $k 'raw_byte_identity'
            $scN = & $count $sc { $_.status -ceq 'pass' -and ([string]$_.detail).StartsWith("$scene present and non-empty") }
            $dmN = & $count $dm { $_.status -ceq 'pass' -and ([string]$_.detail).StartsWith('no object dimension differs') }
            $cpN = & $count $cp { $_.status -ceq 'pass' -and ([string]$_.detail).StartsWith('complete and equivalent') }
            $shN = & $count $sh { $_.status -ceq 'pass' -and ([string]$_.detail).Contains('resolve in both exports and name files with the same bytes') }
            $nc = @($fx.Where({ ([string]$_.detail).EndsWith(': 0 changed oracle entries') }) | ForEach-Object { ([string]$_.id -split '\.')[3] } | Sort-Object)
            $ch = @($fx.Where({ $_.status -ceq 'pass' -and [regex]::IsMatch([string]$_.detail, 'changes the expected sets of [1-9]\d* material') })).Count
            $ncOk = (($nc -join ',') -ceq (($NoChange | Sort-Object) -join ',')) -and @($fx.Where({ $_.status -cne 'pass' })).Count -eq 0
            $rbN = & $count $rb { ([string]$_.detail).StartsWith('byte-identical') }
            & $Show "f3.a4.$fmt.steps"
            & $Line "    $fmt scene file $scene present and non-empty:" "$scN of $($sc.Count)"
            & $Line "    $fmt no object dimension differs:" "$dmN of $($dm.Count)"
            & $Line "    $fmt comparison complete and equivalent:" "$cpN of $($cp.Count)"
            & $Line "    $fmt shader references resolve to the same bytes:" "$shN of $($sh.Count)"
            & $Line "    $fmt fixture: no-change steps (design: 4) / changed steps (14):" "$($nc.Count) [$($nc -join ', ')] / $ch"
            & $Line "    $fmt raw byte-identical (INFO; C27 makes NOT byte-identical expected):" "$rbN of $($rb.Count)"
            if ($scN -ne 18 -or $dmN -ne 18 -or $cpN -ne 18 -or $shN -ne 18 -or -not $ncOk -or $ch -ne 14) { $A4Ok = $false; $Problems.Add("A4 $fmt records are not all as designed (scene $scN, dimensions $dmN, comparison $cpN, shader $shN, no-change [$($nc -join ',')], changed $ch).") }
            & $Show "f3.a4.$fmt.previous" @('info') 170 }

        '  A5 live-patch emulation (each case must say "retained-cache behaviour exercised"):'
        $A5Ok = $true
        $a5cases = @((& $Match '^f3\.a5\.[^.]+\.retained_cache$') | ForEach-Object { ([string]$_.id -split '\.')[2] })
        foreach ($case in $a5cases) {
            $st4 = @('correct', 'identical_to_fresh', 'dimensions', 'retained_cache' | ForEach-Object { $id = "f3.a5.$case.$_"; if ($C.ContainsKey($id)) { "$_ $($C[$id].status)" } else { "$_ MISSING" } })
            $rc = & $DetailOf "f3.a5.$case.retained_cache"
            $m = [regex]::Match($rc, "entry for (\d+) and at the signature check for (\d+) of the (\d+)")
            "    {0}: {1}" -f $case, ($st4 -join ', ')
            "      {0}" -f (& $Cut $rc 170)
            if (($st4 -join ' ') -match 'MISSING| (fail|skip|info|xfail)\b' -or -not $rc.StartsWith('retained-cache behaviour exercised')) { $A5Ok = $false; $Problems.Add("A5 $case not as required: $($st4 -join ', ')") } }
        if ($a5cases.Count -ne 3) { $A5Ok = $false }
        foreach ($id in @((& $Match '^f3\.a5\.previous\.') | ForEach-Object id)) { & $Show $id @('info') 150 }
        & $Show 'f3.a10b.live_light_group_change.retained_cache' @('info') 150
        $Acc['4'] = $A5Ok

        '  A6 (unnecessary rewrites, C27 stability):'
        & $Show 'f3.a6.steps'
        $cp6 = & $Match '^f3\.a6\.[^.]+\.comparison$'
        $cp6N = @($cp6.Where({ $_.status -ceq 'pass' -and ([string]$_.detail).StartsWith('complete and equivalent') })).Count
        & $Line '    A6 comparisons complete and equivalent (7):' "$cp6N of $($cp6.Count) [$((@($cp6 | ForEach-Object { ([string]$_.id -split '\.')[2] })) -join ', ')]"
        if ($cp6N -ne 7) { $Problems.Add("A6: $cp6N of $($cp6.Count) comparisons complete and equivalent.") }
        foreach ($id in @((& $Match '^f3\.a6\.[^.]+\.no_shader_rewrite$') | ForEach-Object id)) { & $Show $id @('pass') 150 }
        & $Show 'f3.a6.c27_stability' @('pass') 420
        foreach ($id in 'f3.a6.conservative', 'f3.a6.ambient_only') { & $Show $id @('pass') 150 }
        & $Show 'f3.a6.c27_repeat_writes' @('info') 150

        '  A7, A8, A11b and the oracle:'
        & $Show 'f3.a7.measurements' @('pass') 120
        & $Show 'f3.a8.signature_identity' @('pass') 300
        $m = [regex]::Match((& $DetailOf 'f3.a8.signature_identity'), '^(\d+) material signatures in (\d+) phases: (\d+) equal .*?, (\d+) \(grouped Shader Info\)')
        $a8Sum = $m.Success -and ([int]$m.Groups[1].Value -eq [int]$m.Groups[3].Value + [int]$m.Groups[4].Value)
        & $Line '    A8 signatures add up / phases compared (previous SDK phases: 147):' "$a8Sum / $(if ($m.Success) { $m.Groups[2].Value } else { '?' })"
        & $Show 'f3.a8.deep_goo_free' @('pass') 150
        & $Show 'f3.a11b.main_exports' @('pass') 300
        $m2 = [regex]::Match((& $DetailOf 'f3.a11b.main_exports'), '^(\d+) Shader Info materials in (\d+) phases')
        & $Line '    A11b phases checked (this SDK''s phases: 157):' $(if ($m2.Success) { $m2.Groups[2].Value } else { '?' })
        & $Show 'f3.a11b.subruns' @('pass') 220
        & $Show 'f3.oracle.main_exports' @('pass') 150
        $a811 = $a8Sum -and $m.Success -and [int]$m.Groups[2].Value -eq $PhaseCount.previous -and $m2.Success -and [int]$m2.Groups[2].Value -eq $PhaseCount.fuzion
        foreach ($id in 'f3.a8.signature_identity', 'f3.a8.deep_goo_free', 'f3.a11b.main_exports', 'f3.a11b.subruns', 'f3.oracle.main_exports') { if (-not ($C.ContainsKey($id) -and $C[$id].status -ceq 'pass')) { $a811 = $false } }
        if (-not $a811) { $Problems.Add('A8/A11b records are not all as designed (counts or statuses).') }
        $Acc['5'] = $a811

        '  A9, previous-SDK identity (FuzionSDK-si-2b against FuzionSDK-f3a, phase by phase):'
        $a9 = & $Match '^regression\.previous_fuzion_identical\.'
        $zero = 0; $meta = 0; $jit = 0; $grp = 0; $nodes = 0; $a9bad = 0
        foreach ($x in $a9) {
            $nd = & $Props $x.data.differences; $nm = & $Props $x.data.envmap_metadata_only
            if ($x.status -cne 'pass') { $a9bad++ }
            if ($nd -eq 0) { $zero++ } elseif ($nm -gt 0 -and $nm -eq $nd) { $meta++ }
            if ((& $Props $x.data.envmap_cmft_jitter) -gt 0) { $jit++ }
            if ((& $Props $x.data.group_fields_only) -gt 0) { $grp++ }
            if (([string]$x.detail).Contains('newly translated nodes')) { $nodes++ } }
        $g2meta = @($G2.cases | Where-Object { ([string]$_.id).StartsWith('regression.previous_fuzion_identical.') -and ([string]$_.detail).Contains('JPEG comment metadata only') }).Count
        & $Line '    checks (one per previous-SDK phase, 147) / not passed:' "$($a9.Count) / $a9bad"
        & $Line '    exports byte-identical, no difference at all:' $zero
        & $Line '    identical except env-map JPEG comment metadata (existing allowance):' "$meta (gate 2b R2: $g2meta)"
        & $Line '    radiance maps accepted as cmft jitter (D21: must be 0):' $jit
        & $Line '    gate 2b light-group scene-field allowance used (expected 0):' $grp
        & $Line '    gate 2a newly-translated-node allowance used (expected 0):' $nodes
        $other9 = $a9.Count - $zero - $meta
        & $Line '    any other kind of difference (must be 0):' $other9
        $a9Ok = $a9bad -eq 0 -and $a9.Count -eq $PhaseCount.previous -and $jit -eq 0 -and $other9 -eq 0
        if (-not $a9Ok) { $Problems.Add("A9: $a9bad not passed, $($a9.Count) checks, $jit cmft jitter, $other9 other differences.") }
        if ($grp -or $nodes) { $Review.Add("A9 used an allowance F3-A does not need: light-group fields $grp, newly translated nodes $nodes.") }
        $Acc['6'] = $a9Ok -and $grp -eq 0 -and $nodes -eq 0

        '  A10a, A10b, A10c (Batch Materials):'
        foreach ($id in 'f3.a10a.previous_sharing', 'f3.a10a.sdk_differences') { & $Show $id @('pass') 170 }
    } catch { $Problems.Add('Section 6 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 7
    '--- 7. C27 (F3A-10): what the comparisons recognised, and that nothing else was accepted'
    try {
        $Kinds = @('C27-A', 'C27-B', 'C27-C'); $unexpTotal = 0; $kindBad = 0; $c27Ok = $true
        foreach ($fmt in 'json', 'binary') {
            $sig = [ordered]@{}
            foreach ($x in (& $Match "^f3\.a4\.$fmt\.[^.]+\.c27_recognised$")) {
                $step = ([string]$x.id -split '\.')[3]
                $counts = $x.data.counts; $names = @(if ($counts -is [System.Collections.IDictionary]) { $counts.Keys } else { $counts.PSObject.Properties.Name })
                $rk = @($x.data.recognised | ForEach-Object { [string]$_.kind } | Select-Object -Unique)
                $odd = @(@($names) + @($rk) | Where-Object { $Kinds -cnotcontains $_ } | Select-Object -Unique)
                if ($odd.Count) { $kindBad++ }
                $nu = "f3.a4.$fmt.$step.no_unexpected_difference"
                $un = if ($C.ContainsKey($nu)) { & $Props $C[$nu].data.unexpected } else { -1 }
                if ($un -ne 0 -or -not $C.ContainsKey($nu) -or $C[$nu].status -cne 'pass') { $c27Ok = $false }
                if ($un -gt 0) { $unexpTotal += $un }
                $rbId = "f3.a4.$fmt.$step.raw_byte_identity"
                $raw = if ($C.ContainsKey($rbId) -and ([string]$C[$rbId].detail).StartsWith('byte-identical')) { 'byte-identical' } else { 'NOT byte-identical' }
                $key = "{0}; C27-A {1}, C27-B {2}, C27-C {3}; other kinds: {4}; unexpected: {5}" -f $raw, $counts.'C27-A', $counts.'C27-B', $counts.'C27-C', $(if ($odd.Count) { $odd -join ' ' } else { 'none' }), $un
                if (-not $sig.Contains($key)) { $sig[$key] = [System.Collections.Generic.List[string]]::new() }
                $sig[$key].Add($step) }
            foreach ($key in $sig.Keys) {
                $steps = $sig[$key]
                "    {0,-6} {1,2} step(s): {2}" -f $fmt, $steps.Count, $key
                if ($sig.Count -gt 1) { "             [{0}]" -f ($steps -join ', ') } } }
        & $Line 'kinds other than C27-A/B/C (must be 0) / unexpected differences in 36 steps (must be 0):' "$kindBad / $unexpTotal"
        if ($kindBad -or $unexpTotal -or -not $c27Ok) { $Problems.Add("C27: $kindBad step(s) with an unknown kind, $unexpTotal unexpected difference(s), or a no_unexpected_difference check not passed.") }
        '  C27 evidence (INFO records):'
        foreach ($id in @((& $Match '^f3\.c27\.(stock|previous|fuzion)\.') | ForEach-Object id)) { & $Show $id @('info') 190 }
        '  Negative controls (each comparison must reject every mutation and accept the unmutated pair):'
        foreach ($id in @((& $Match '^f3\.c27\.controls\.') | ForEach-Object id)) { & $Show $id @('pass') 140 }
        & $Show 'f3.c27.previous_stale_detected' @('pass') 230
        $ctl = & $Match '^f3\.c27\.controls\.'
        $noneAccepted = $c27Ok -and $kindBad -eq 0 -and $unexpTotal -eq 0 -and $ctl.Count -ge 2 -and @($ctl.Where({ $_.status -cne 'pass' })).Count -eq 0 -and
                        $C.ContainsKey('f3.c27.previous_stale_detected') -and $C['f3.c27.previous_stale_detected'].status -ceq 'pass'
        & $Line 'no difference outside the three recognised C27 kinds was accepted:' $noneAccepted
        $Acc['9'] = $GroupsOk -and $noneAccepted -and $A4Ok
    } catch { $Problems.Add('Section 7 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 8
    '--- 8. D21 (cmft on the CPU only) and identity'
    try {
        & $Line 'results.json cmft_opencl_off (must be True):' $R.cmft_opencl_off
        $hdr = [bool](Select-String -LiteralPath (Join-Path $ResFull 'RESULTS.md') -SimpleMatch -Pattern 'cmft OpenCL off (--cmft-opencl-off, D21 option a)' -List)
        & $Line 'RESULTS.md header says cmft OpenCL off (D21 option a):' $hdr
        & $Show 'sdk.cmft_mode' @('pass') 170
        $nm = [regex]::Match((& $DetailOf 'sdk.cmft_mode'), 'recorded off in all (\d+) exports')
        $off = 0; $on = 0; $none = 0; $nrep = 0
        foreach ($side in $PhaseCount.Keys) {
            $dir = [IO.Path]::Combine($ResFull, $side)
            if (-not [IO.Directory]::Exists($dir)) { continue }
            foreach ($d in [IO.Directory]::EnumerateDirectories($dir)) {
                $p = [IO.Path]::Combine($d, 'report.json'); if (-not [IO.File]::Exists($p)) { continue }
                $nrep++; $doc = & $ReadJsonDoc $p
                try { $v = & $Prop $doc.RootElement 'cmft_opencl'
                      if ($null -eq $v) { $none++ } elseif ($v.ValueKind -eq [System.Text.Json.JsonValueKind]::False) { $off++ } elseif ($v.ValueKind -eq [System.Text.Json.JsonValueKind]::True) { $on++ } else { $none++ } }
                finally { $doc.Dispose() } } }
        & $Line 'report.json files read (Step 5: 450) / OpenCL off / on / not recorded:' "$nrep / $off / $on / $none"
        $d21 = $R.cmft_opencl_off -eq $true -and $hdr -and $nm.Success -and [int]$nm.Groups[1].Value -eq $nrep -and $nrep -eq 450 -and $off -eq $nrep -and $on -eq 0 -and $none -eq 0
        & $Show 'regression.radiance_maps_reproducible' @('pass') 190
        $g2r = if ($G2C.ContainsKey('regression.radiance_maps_reproducible')) { [string]$G2C['regression.radiance_maps_reproducible'].detail } else { '' }
        & $Line '    gate 2b R2, for comparison:' (& $Cut $g2r 110)
        & $Show 'sdk.envmap_generator_identical' @('info') 190
        & $Line 'D21: CPU-only cmft in every export, radiance maps reproducible:' ($d21 -and $C.ContainsKey('regression.radiance_maps_reproducible') -and $C['regression.radiance_maps_reproducible'].status -ceq 'pass')
        if (-not $d21) { $Problems.Add("D21 not shown in every export: $nrep reports, $off off, $on on, $none not recorded.") }
        $io = & $Match '^regression\.identical_output\.'
        & $Line 'stock against this SDK, byte-identical exports (regression.identical_output):' "$($io.Count) checks: $(& $Status $io)"
        if (@($io.Where({ $_.status -cne 'pass' })).Count) { $Problems.Add('A regression.identical_output check did not pass.') }
        & $Line 'previous SDK against this SDK (A9; detail in section 6):' "$($a9.Count) checks: $(& $Status $a9)"
        & $Show 'regression.material_coverage' @('pass') 170
    } catch { $Problems.Add('Section 8 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 9
    '--- 9. A15 export timing (INFO; a ratio above 1.10 is flagged for review, never failed)'
    try {
        $a15 = & $Match '^f3\.a15\.'
        foreach ($x in $a15) {
            $d = [string]$x.detail
            $m = [regex]::Match($d, 'this SDK ([\d.]+) s, FuzionSDK-si-2b ([\d.]+) s, ratio ([\d.]+)')
            $flag = $d.Contains('ABOVE 1.10') -or ($m.Success -and [double]::Parse($m.Groups[3].Value, [Globalization.CultureInfo]::InvariantCulture) -gt 1.10)
            '    {0,-5} {1}: {2}{3}' -f $x.status, $x.id, $(if ($m.Success) { "this SDK $($m.Groups[1].Value) s, FuzionSDK-si-2b $($m.Groups[2].Value) s, ratio $($m.Groups[3].Value)" } else { 'ratio not found' }), $(if ($flag) { '  <- ABOVE 1.10: for review, not a failure' } else { '' })
            '          ' + (& $Cut ($d -replace '^total export \(median of 5\): [^;]*; ', '') 300)
            if ($flag) { $Review.Add("A15 ratio above 1.10: $($x.id)") } }
        $Acc['8'] = $a15.Count -eq 3 -and @($a15.Where({ $_.status -cne 'info' })).Count -eq 0
        '  Limitations (procedure, acceptance item 8): these records time this SDK first and FuzionSDK-si-2b minutes later,'
        '  with 1 warm-up and 5 timed exports, so they cannot separate an SDK effect from order or conditions; the controlled'
        '  timing was run on Linux only (F3_A_DESIGN.md section 14). A15 measures export time, not game performance.'
    } catch { $Problems.Add('Section 9 failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- after
    '--- After reading'
    try {
        $W1 = & $Fp $WorkFull
        $wSame = $W1.Files -eq $W0.Files -and $W1.Bytes -eq $W0.Bytes -and $W1.Text -ceq $W0.Text
        & $Line '$Work unchanged while part B ran (paths, sizes, times):' $wSame
        if (-not $wSame) { $Problems.Add('$Work changed while part B ran.') }
        $Ix2 = & $IxFp $IndexPath
        & $Line '$Sdk .git index unchanged (SHA-256, bytes, time):' ($Ix2.Hash -ceq $Ix0.Hash -and $Ix2.Length -eq $Ix0.Length -and $Ix2.Time -ceq $Ix0.Time)
        if ($Ix2.Hash -cne $Ix0.Hash -or $Ix2.Time -cne $Ix0.Time) { $Problems.Add('The SDK .git index changed while part B ran.') }
        if ($RIx0) {
            $RIx2 = & $IxFp $RepoIxPath
            $rSame = $RIx2.Hash -ceq $RIx0.Hash -and $RIx2.Length -eq $RIx0.Length -and $RIx2.Time -ceq $RIx0.Time
            & $Line 'checkout .git index unchanged (SHA-256, bytes, time):' $rSame
            if (-not $rSame) { $Problems.Add('The checkout .git index changed while part B ran.') } }
        $st = @(& git -C $Repo --no-optional-locks status --porcelain)
        & $Line 'checkout still clean:' ($st.Count -eq 0)
        if ($st.Count) { $Problems.Add('The checkout changed while part B ran.') }
    } catch { $Problems.Add('The after-reading checks failed: ' + $_.Exception.Message) }

    # ---------------------------------------------------------------- 10
    '--- 10. Acceptance items (procedure, F3_A_DESIGN.md 6.3): what these results establish'
    $AccItems = [ordered]@{
        '1' = 'Fuzion SDK failures 0, no unexpected stock failure'
        '2' = 'A1, A3, A10b, A10b-ctl, A10c reproductions recorded, none 0'
        '3' = 'A2, A4, A5, A10a, A10b, A10c correct by the oracle, equal to fresh'
        '4' = 'A5: every live-patch case exercised the retained cache'
        '5' = 'A8, A11b: signatures and emitted instances as designed'
        '6' = 'A9: every previous-SDK identity check passes, no new allowance'
        '7' = 'A14: original, new SDK and previous SDK unchanged (plus part B''s SDK check)'
        '8' = 'A15 recorded as INFO (ratios above 1.10 are review items)'
        '9' = 'F3A-10 (C27), A4 and A6 groups and comparisons as designed' }
    foreach ($k in $AccItems.Keys) { '  {0}. {1,-74} {2}' -f $k, $AccItems[$k], $(if ($Acc[$k] -eq $true) { 'established' } else { 'NOT established (see problems)' }) }
    '  Not established by these results:'
    '  - Your review of the evidence and your explicit acceptance (F3A-7). Step 7 packages the evidence for that review.'
    '  - Running-game behaviour after a live patch: A5 emulates the live-patch export in Blender; a running Krom game'
    '    reloading the patch is untested (F3A-5), and this procedure has no Krom viewing step (F3A-4).'
    '  - A15 on Windows cannot separate an SDK effect from order (see section 9); controlled timing exists for Linux only.'
    '  - Windows covered Goo Engine 4.4.3 only; Blender 4.4.0 and 4.5.17 were run on Linux.'
    '  - Why $Sdk\.git\index changed during the run: likely the suite''s own git status refreshing its cached file data,'
    '    but not proven. Section 4 shows only whether its entries and the files still match what Step 3 built.'
    '  - C27 and C28 stay open candidate stock defects (F3A-10 handles C27 in the test only); H11, C25 stay open, C26 tracked.'
    '  - AV TEST checks stay deferred, not waived; the GPL provenance review stays a release blocker.'

    ''
    if ($Problems.Count -eq 0) { "Step 6: PASS - part B found no disagreement with the acceptance criteria ($($Review.Count) item(s) for your report)" }
    else {
        "Step 6: $($Problems.Count) PROBLEM(S) FOUND - for review"
        $Problems | Select-Object -First 40 | ForEach-Object { ' - ' + (& $Hide $_) }
        if ($Problems.Count -gt 40) { " - ... and $($Problems.Count - 40) more" } }
    if ($Review.Count) {
        'Items for your report (not failures):'
        $Review | Select-Object -First 40 | ForEach-Object { ' * ' + (& $Hide $_) }
        if ($Review.Count -gt 40) { " * ... and $($Review.Count - 40) more" } }
    'Part B wrote, deleted and moved nothing. Send me the whole output, parts A and B.'
}
