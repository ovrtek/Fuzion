# Fuzion F3-A Windows validation, Step 4 = WINDOWS_M2P2_F3A.md section 3 ("Python packages and Goo source"),
# with added read-only checks. Run it in the same PowerShell 7 window as Steps 1 to 3.
# Writes nothing, installs nothing, starts no Blender or Krom. It runs Python twice (the procedure's import line,
# then a detail check that also opens one OpenGL 4.5 context the way the suite's GLSL checks do) and read-only
# git queries in the checkout and the Goo source folder (lazy fetching of missing Goo objects is switched off).
& {
    $ErrorActionPreference = 'Stop'
    $unset = @('Repo', 'Original', 'Goo', 'Sdk', 'Previous', 'Stock', 'GooSrc', 'Work', 'Zip' |
        Where-Object { -not (Get-Variable -Name $_ -ValueOnly -ErrorAction SilentlyContinue) })
    if ($unset.Count) { throw ('Run Step 1 first in this window; not set: $' + ($unset -join ', $')) }
    $Baseline  = 'b7584c2414b560efc45088c633f510880ce19a0f'   # approved integration baseline
    $SdkBase   = 'c34180451758c8ba6effe52ec1536d7683a3b8fb'   # FuzionSDK-si-2b was built from this
    $GooCommit = '745be868b640f48373f3c165b5ed3761bdf7fc57'   # Goo source commit Fuzion is measured against
    # Goo source files the suite reads at test time (never copied into Fuzion): path, git blob id at 745be868, used by.
    $GooFiles = @(
        @('source/blender/gpu/shaders/material/gpu_shader_material_twirl.glsl', '5550d3c053c9603854a25a58d83e8d6f2ceb6e1e', 'Twirl GLSL cross-check'),
        @('source/blender/gpu/shaders/material/gpu_shader_material_tex_checker.glsl', '4cd5d2a23e316d8dbb127df98a299510e68bab25', 'Twirl GLSL cross-check'),
        @('source/blender/draw/engines/eevee_next/eevee_lut.cc', '222c5f8e772d8cf9938069fdad6501abaaac88c5', 'sphere-integral table'),
        @('source/blender/draw/engines/gooengine/eevee_motion_blur.cc', '776e8f37eb6d31697fc950cd0481e8a27f72ef9f', 'motion-blur setting check'),
        @('source/blender/draw/engines/gooengine/eevee_engine.cc', 'd25a9eb0febf33e1dfb6497ca3be3c3e6d29d29f', 'motion-blur setting check'))
    $Sparse = 'source/blender/draw/engines/eevee_next|source/blender/draw/engines/gooengine|source/blender/gpu/shaders/material'

    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-58} {1}" -f $label, (& $Hide ([string]$value)) }
    $Problems = [System.Collections.Generic.List[string]]::new()
    $Check = { param($label, $value, [bool]$ok, $why) & $Line $label $value; if (-not $ok) { $Problems.Add($why) } }
    # Read-only git query: stdout joined, '' on failure. No fsmonitor daemon, no optional index writes.
    $Q = { param([string]$dir, [string[]]$a)
        (@(& git -C $dir --no-optional-locks -c core.fsmonitor=false @a 2>$null) -join "`n").Trim() }
    $Json = { param([string]$dir)
        $p = Join-Path $dir 'FUZION_SDK.json'
        if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { return $null }
        Get-Content -LiteralPath $p -Raw -Encoding utf8 | ConvertFrom-Json -DateKind String }
    $Full = { param([string]$p) [IO.Path]::GetFullPath($p).TrimEnd('\', '/') }
    # Fingerprint of a folder: every file's relative path, size and last-write time (sorted), plus totals.
    $Fp = { param([string]$root)
        $items = @(Get-ChildItem -LiteralPath $root -Recurse -File -Force)
        $rows = [System.Collections.Generic.List[string]]::new($items.Count); $bytes = [long]0
        foreach ($f in $items) { $rows.Add($f.FullName.Substring($root.Length) + "`t" + $f.Length + "`t" + $f.LastWriteTimeUtc.Ticks); $bytes += $f.Length }
        $rows.Sort([StringComparer]::Ordinal)
        [pscustomobject]@{ Files = $items.Count; Bytes = $bytes; Rows = ($rows -join "`n") } }
    $GooState = { param([string]$dir)
        [pscustomobject]@{ Head = (& $Q $dir 'rev-parse', 'HEAD')
                           Status = (& $Q $dir 'status', '--porcelain', '--untracked-files=all') } }
    $OldLazy = $env:GIT_NO_LAZY_FETCH
    $env:GIT_NO_LAZY_FETCH = '1'   # a missing Goo object makes git fail instead of downloading it

    try {
        'Fuzion F3-A Windows validation - Step 4 (procedure section 3: Python packages and Goo source)'
        '--- 1. Session and folders (read only)'
        & $Check 'PowerShell (must be 7):' $PSVersionTable.PSVersion ($PSVersionTable.PSVersion.Major -eq 7) 'Not PowerShell 7.'
        & $Line 'Blender or Krom processes running (info; 0 before Step 5):' @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
        foreach ($p in @(@('$Work', $Work), @('$Zip', $Zip))) {
            $e = Test-Path -LiteralPath $p[1]
            & $Check "$($p[0]) exists (must be False):" $e (-not $e) "$($p[0]) already exists: $($p[1])." }
        $g = Test-Path -LiteralPath $Goo -PathType Leaf
        & $Check '$Goo is a file (must be True; not started):' $g $g "`$Goo is not a file: $Goo"
        if ($g) { & $Line '$Goo file version (info):' ((Get-Item -LiteralPath $Goo).VersionInfo.ProductVersion) }
        $j = & $Json $Sdk
        $ok = $null -ne $j -and $j.fuzion_commit -ceq $Baseline -and $j.stock -eq $false -and @($j.patches).Count -eq 17
        & $Check '$Sdk = the Step 3 SDK (b7584c2, 17 patches):' $ok $ok "`$Sdk is not the FuzionSDK-f3a built in Step 3: $Sdk"
        $j = & $Json $Previous
        $ok = $null -ne $j -and $j.fuzion_commit -ceq $SdkBase -and $j.stock -eq $false -and @($j.patches).Count -eq 16
        & $Check '$Previous = FuzionSDK-si-2b (c341804, 16 patches):' $ok $ok "`$Previous is not FuzionSDK-si-2b: $Previous"
        $j = & $Json $Stock
        $ok = $null -ne $j -and $j.stock -eq $true -and @($j.patches).Count -eq 0
        & $Check '$Stock is an unpatched stock copy (must be True):' $ok $ok "`$Stock is not a stock copy: $Stock"
        $branch = & $Q $Repo 'branch', '--show-current'; $head = & $Q $Repo 'rev-parse', 'HEAD'
        & $Check 'checkout on main at b7584c2 (must be True):' "$branch $head" ($branch -eq 'main' -and $head -eq $Baseline) "Checkout: $branch $head."
        $st = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null); $stCode = $LASTEXITCODE
        & $Check 'checkout changed or untracked paths (must be 0):' $st.Count ($stCode -eq 0 -and $st.Count -eq 0) "git status in the checkout: exit $stCode, $($st.Count) lines."
        $RepoBefore = "$branch $head`n" + ($st -join "`n")
        $IgnBefore = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        $GooHere = Test-Path -LiteralPath $GooSrc -PathType Container
        if ($GooHere) { $GooFull = & $Full $GooSrc; $FpBefore = & $Fp $GooFull; $StBefore = & $GooState $GooSrc }

        '--- 2. procedure 3: py -c "import numpy, moderngl; print(...)"'
        & $Line 'py launcher (info):' ((Get-Command py -ErrorAction SilentlyContinue).Source)
        $o = @(& py -c "import numpy, moderngl; print('numpy', numpy.__version__, 'moderngl', moderngl.__version__)" 2>&1 | ForEach-Object { [string]$_ })
        $code = $LASTEXITCODE
        $o | ForEach-Object { '    ' + (& $Hide $_) }
        $ok = $code -eq 0 -and @($o | Where-Object { $_ -match '^numpy \S+ moderngl \S+$' }).Count -eq 1
        & $Check 'import line exit code 0, versions printed (must be True):' "exit $code" $ok "The procedure's import line failed (exit $code)."
        # Details, read from stdin so nothing is written; the OpenGL call is the one the suite's GLSL checks make.
        $PyCode = @'
import json, platform, sys
r = {'executable': sys.executable, 'version': sys.version.split()[0], 'bits': platform.architecture()[0]}
for name in ('numpy', 'moderngl'):
    try:
        m = __import__(name)
        r[name] = {'ok': True, 'version': getattr(m, '__version__', None), 'file': getattr(m, '__file__', None)}
    except Exception as e:
        r[name] = {'ok': False, 'error': type(e).__name__ + ': ' + str(e)}
try:
    import importlib.metadata as md
    r['glcontext'] = md.version('glcontext')
except Exception as e:
    r['glcontext'] = 'not found (' + type(e).__name__ + ')'
try:
    import PIL
    r['pillow'] = PIL.__version__
except Exception:
    r['pillow'] = 'not installed (optional; the suite has its own PNG reader)'
if r['moderngl']['ok']:
    try:
        import moderngl
        if sys.platform.startswith('linux'):
            ctx = moderngl.create_standalone_context(require=450, backend='egl')
        else:
            ctx = moderngl.create_standalone_context(require=450)
        r['gl'] = {k: ctx.info.get(k) for k in ('GL_RENDERER', 'GL_VERSION', 'GL_VENDOR')}
        ctx.release()
    except Exception as e:
        r['gl_error'] = type(e).__name__ + ': ' + str(e)
print('FZ4JSON ' + json.dumps(r))
'@
        $d = @($PyCode | & py - 2>&1 | ForEach-Object { [string]$_ }); $dCode = $LASTEXITCODE
        $jl = @($d | Where-Object { $_.StartsWith('FZ4JSON ') })
        if ($dCode -ne 0 -or $jl.Count -ne 1) {
            $d | Select-Object -Last 8 | ForEach-Object { '    ' + (& $Hide $_) }
            $Problems.Add("The Python detail check failed (exit $dCode).")
        } else {
            $r = $jl[0].Substring(8) | ConvertFrom-Json
            & $Line 'Python executable (info):' $r.executable
            & $Line 'Python version (info; Step 1 saw 3.14.11):' "$($r.version) $($r.bits)"
            foreach ($n in 'numpy', 'moderngl') {
                $m = $r.$n
                & $Check "$n imports (must be True):" $(if ($m.ok) { "True, $($m.version)" } else { "False, $($m.error)" }) ([bool]$m.ok) "$n does not import: $($m.error)"
                if ($m.ok) { & $Line "    $n location (info):" (Split-Path -Parent $m.file) } }
            & $Line 'glcontext (moderngl''s context library, info):' $r.glcontext
            & $Line 'Pillow (info):' $r.pillow
            $gl = $null -ne $r.gl
            if (-not $r.moderngl.ok) { & $Line 'OpenGL 4.5 context for the GLSL checks:' 'not tried (moderngl does not import)' }
            else { & $Check 'OpenGL 4.5 context for the GLSL checks (must be True):' $(if ($gl) { 'True' } else { "False, $($r.gl_error)" }) $gl ('moderngl could not open an OpenGL 4.5 context: ' + $r.gl_error) }
            if ($gl) {
                & $Line '    GL_RENDERER (info; gate 2b R2: Intel(R) Graphics):' $r.gl.GL_RENDERER
                & $Line '    GL_VERSION (info):' $r.gl.GL_VERSION
                & $Line '    GL_VENDOR (info):' $r.gl.GL_VENDOR } }

        '--- 3. procedure 3: git -C $GooSrc log -1 --format="%H %cd"'
        & $Check '$GooSrc is a folder (must be True):' $GooHere $GooHere "`$GooSrc is not a folder: $GooSrc"
        if ($GooHere) {
            $lg = @(& git -C $GooSrc --no-optional-locks -c core.fsmonitor=false log -1 --format="%H %cd" 2>&1 | ForEach-Object { [string]$_ }); $lgCode = $LASTEXITCODE
            $lg | ForEach-Object { '    ' + (& $Hide $_) }
            & $Check 'log exit code (must be 0):' $lgCode ($lgCode -eq 0) "git log in `$GooSrc failed (exit $lgCode)."
            $top = & $Q $GooSrc 'rev-parse', '--show-toplevel'
            $topOk = $top -and ((& $Full $top) -ieq $GooFull)
            & $Check '$GooSrc is the top of its own git checkout (must be True):' $topOk $topOk "`$GooSrc is not the top folder of a git checkout (top: '$top')."
            $gh = & $Q $GooSrc 'rev-parse', 'HEAD'
            & $Check 'Goo source HEAD (must be 745be868...):' $gh ($gh -ceq $GooCommit) "Goo source HEAD is '$gh', not $GooCommit."
            & $Line 'commit date (info):' (& $Q $GooSrc 'log', '-1', '--format=%cd')
            & $Line 'commit subject (info):' (& $Q $GooSrc 'log', '-1', '--format=%s')
            & $Line 'branch (info):' (& $Q $GooSrc 'branch', '--show-current')
            & $Line 'shallow (info):' (& $Q $GooSrc 'rev-parse', '--is-shallow-repository')
            & $Line 'partial-clone filter (info):' (& $Q $GooSrc 'config', '--get', 'remote.origin.partialclonefilter')
            $sp = @((& $Q $GooSrc 'sparse-checkout', 'list') -split "`n" | Where-Object { $_ })
            & $Line 'sparse-checkout folders (info):' "$($sp.Count), the 3 from M0: $(($sp -join '|') -ceq $Sparse)"
            $sp | ForEach-Object { '    ' + $_ }
            & $Line 'remote (info):' (& $Q $GooSrc 'config', '--get', 'remote.origin.url')
            $gst = @(& git -C $GooSrc --no-optional-locks -c core.fsmonitor=false status --porcelain --untracked-files=all 2>$null); $gstCode = $LASTEXITCODE
            $tracked = @($gst | Where-Object { -not $_.StartsWith('??') })
            & $Check 'tracked files changed (must be 0):' $tracked.Count ($gstCode -eq 0 -and $tracked.Count -eq 0) "git status in `$GooSrc: exit $gstCode, $($tracked.Count) tracked files changed."
            $tracked | Select-Object -First 10 | ForEach-Object { '    ' + (& $Hide $_) }
            & $Line 'untracked files (info):' ($gst.Count - $tracked.Count)
            'files the suite reads (blob id compared with 745be868''s):'
            $same = 0
            foreach ($f in $GooFiles) {
                $p = Join-Path $GooSrc $f[0]
                if (Test-Path -LiteralPath $p -PathType Leaf) {
                    $b = (@(& git -C $GooSrc --no-optional-locks -c core.fsmonitor=false hash-object -- $f[0] 2>$null) -join '').Trim()
                    if ($b -ceq $f[1]) { $same++ }
                    '    {0,-8} {1,10:N0} bytes  {2}  ({3})' -f $(if ($b -ceq $f[1]) { 'same' } else { 'DIFFERS' }), (Get-Item -LiteralPath $p).Length, $f[0], $f[2]
                } else { '    {0,-8} {1,16}  {2}  ({3})' -f 'MISSING', '', $f[0], $f[2] } }
            & $Check 'present and identical to 745be868 (must be 5 of 5):' "$same of 5" ($same -eq 5) "Only $same of the 5 Goo source files the suite reads are present and identical to $GooCommit."
        }

        '--- 4. Checks that nothing changed'
        if ($GooHere) {
            $a = & $GooState $GooSrc
            & $Check 'Goo source HEAD and status unchanged:' ($a.Head -eq $StBefore.Head -and $a.Status -eq $StBefore.Status) ($a.Head -eq $StBefore.Head -and $a.Status -eq $StBefore.Status) 'Goo source HEAD or status changed during this step.'
            $fa = & $Fp $GooFull
            $same = $fa.Files -eq $FpBefore.Files -and $fa.Bytes -eq $FpBefore.Bytes -and $fa.Rows -ceq $FpBefore.Rows
            & $Check 'Goo source folder unchanged (files, sizes, times):' ('{0:N0} files, {1:N0} bytes, same: {2}' -f $fa.Files, $fa.Bytes, $same) $same 'Files in the Goo source folder changed during this step.' }
        $branch = & $Q $Repo 'branch', '--show-current'; $head = & $Q $Repo 'rev-parse', 'HEAD'
        $st = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null)
        $IgnAfter = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        $ok = ("$branch $head`n" + ($st -join "`n")) -ceq $RepoBefore -and $IgnAfter -ceq $IgnBefore
        & $Check 'checkout branch, HEAD, status, ignored unchanged:' $ok $ok 'The checkout changed during this step.'
    } catch {
        $Problems.Add('A check could not run: ' + $_.Exception.Message)
    } finally {
        $env:GIT_NO_LAZY_FETCH = $OldLazy
    }

    ''
    if ($Problems.Count -eq 0) { 'Step 4: PASS' }
    else { "Step 4: STOP ($($Problems.Count) problem(s))"; $Problems | ForEach-Object { ' - ' + (& $Hide $_) }; 'Do not install, update or repair anything; send me this output.' }
}
