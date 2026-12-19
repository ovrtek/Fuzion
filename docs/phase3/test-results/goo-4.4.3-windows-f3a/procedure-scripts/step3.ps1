# Fuzion F3-A Windows validation, Step 3 = WINDOWS_M2P2_F3A.md section 2 ("Build the new Fuzion SDK"),
# with added read-only integrity checks. Run it in the same PowerShell 7 window as Steps 1 and 2.
# Writes: only the new folder $Sdk, created by tools\sdk\make_fuzion_sdk.py. Git in $Repo and $Previous may
# refresh its own index file (git status does that); nothing else is written. No Blender, Krom or tests.
& {
    $ErrorActionPreference = 'Stop'
    if (-not ($Repo -and $Original -and $Sdk -and $Previous -and $Work -and $Zip)) {
        throw 'Run Step 1 first in this window: $Repo, $Original, $Sdk, $Previous, $Work or $Zip is not set.' }
    $Baseline = 'b7584c2414b560efc45088c633f510880ce19a0f'   # approved integration baseline (Step 2)
    $Tree     = '2d276bddf7c86b5cd50a102946d285a10602344b'   # its tree
    $SdkBase  = 'c34180451758c8ba6effe52ec1536d7683a3b8fb'   # FuzionSDK-si-2b was built from this
    $BaseName = 'ArmorySDK-2026-2'; $BaseTag = '26.02'; $BaseCommit = '36cb9e3e0d18448a55f76e4473ccc398811a6839'
    # The 17 patches in build order: file, SHA-256 of the committed (LF) bytes, patch-id --stable, commit subject.
    $Patches = @(
        @('0001-Fix-Armory-stop-button-icon-on-Blender-4.4-Fuzion-C1.patch',
          'ed4eee78886baa61131583590a84be4be87690191e0a0f1fc8f28515522b6145', 'ff28b8100b1c4163fe2bb41d791867c37409582f',
          'Fix Armory stop button icon on Blender 4.4 (Fuzion C1)'),
        @('0002-Select-an-action-slot-when-exporting-actions-Fuzion-.patch',
          '54feb6597e7cf6f03458b1ae2a82b59923ff10967e0f540521caffd70fa0b801', 'c1e97f64cbb10ca55a6f3bb893673861638e2850',
          'Select an action slot when exporting actions (Fuzion C2)'),
        @('0003-Add-a-material-node-extension-point-Fuzion-hook.patch',
          '7704d5165f02a429ca86ad5355088b76876fa372d59686af7d67aebe8032a0eb', 'c25fd196c5271f8f7d80b64c3c3c7e27f27b508a',
          'Add a material node extension point (Fuzion hook)'),
        @('0004-Load-JSON-scene-data-into-typed-arrays-Fuzion-C10.patch',
          '19ebd1fc1348860434b36e1da6badc8039d9876ce6aec01e33743a2a7276eb95', 'f705380b88bd899ce7f6190a0bbec848408d0a30',
          'Load JSON scene data into typed arrays (Fuzion C10)'),
        @('0005-Restore-the-scene-frame-after-exporting-bone-actions-Fuzion-C12.patch',
          'f2f34363b588990f418c7642ba4dcda11264acb269f25b5d67f4e5e65b256373', 'adbe5c6d5f24e1f3f116630eb6d7536ed919e6f0',
          'Restore the scene frame after exporting bone actions (Fuzion C12)'),
        @('0006-Add-a-Standard-sRGB-output-transform-Fuzion-C9.patch',
          'fce2f5e0969648dc8286698a0ee0a044852963a1e9ea3031802d0266c6ccbbec', '7d8743a5f958a7fcfb2d68511f3014fbd26a5c8d',
          'Add a Standard (sRGB) output transform (Fuzion C9)'),
        @('0007-Export-and-upload-extra-light-data-for-extensions-Fuzion-M1.patch',
          '2980a5da5cbb6c84d718c1141ef1c77fa39d2b186909864fa1679e82a5961f8b', '797bfcffa658cdf3112686eeb87e7e4b048c2b62',
          'Export and upload extra light data for extensions (Fuzion M1)'),
        @('0008-Let-extensions-light-materials-in-forward-shading-Fuzion-M1.patch',
          '4e217858c38d36195353473bb97ca8005917bb2b14ed8512a04f9689140bda64', 'd9d1fbd94e9034211609ba75b24f137941c7f5cc',
          'Let extensions light materials in forward shading (Fuzion M1)'),
        @('0009-Draw-extension-forward-contexts-in-deferred-projects-Fuzion-M1.patch',
          'f330716fc1e99274cda06f50ab3dce6208da468d66c1615b3bf0e86c78e6eb25', '43bf4b6c8bb6ced1ef371675909158a7bcae07a2',
          'Draw extension forward contexts in deferred projects (Fuzion M1)'),
        @('0010-Cull-clustered-lights-for-orthographic-cameras-Fuzion-C14.patch',
          'fc3c2c087ee4a1eb3e6f3a7a694e9559592096a48c4e7941dbd75781e498bf74', 'c3a1854f8afb2b8fabb1bf563c7d17c6efd862ef',
          'Cull clustered lights correctly for orthographic cameras (Fuzion C14)'),
        @('0011-Declare-Goo-shadow-values-for-extension-lights-Fuzio.patch',
          '4dadd13dfd546505149695a14d77ecaabaa1db52ddd2d380804d175fd67e11d8', '8c08cfd036579ced9810e8e1c70b127c67816496',
          'Declare Goo shadow values for extension lights (Fuzion M2)'),
        @('0012-Honour-Max-Lights-without-the-shadow-map-atlas-for-e.patch',
          '9ef850d680dcd4acf04003ef7f1a1eaed11e2aa9d1c98af037df749ba5a8bdcf', 'c4a3a32b20c2a3b4087b1ef13ebe3a61367fda62',
          'Honour Max Lights without the shadow-map atlas for extensions (Fuzion D13)'),
        @('0013-Let-extensions-choose-a-material-s-cull-modes-per-pa.patch',
          '72e9c3450b8e794198d6e9fad4b00d2f6df3baa30c43a72fb4fc4ea04b9fc767', 'ed4e072a8e8d0d6249891425d6e5f41ad6b75eef',
          'Let extensions choose a material''s cull modes per pass (Fuzion D15)'),
        @('0014-Let-extensions-correct-orthographic-camera-planes-Fuzion-C18.patch',
          '314da11ea48121ef0336d58d4574b73b655492067ed9174b4c6c191694952b6e', 'dcd4d1adb9564b7e08ee29e460c5151f9758e7f9',
          'Let extensions correct orthographic camera planes (Fuzion C18)'),
        @('0015-Let-extensions-handle-a-node-type-only-where-a-condition-holds-Fuzion-D18.patch',
          '17281692918838f790749cea31435697a4dcad51e1230631f45ac93de8878c83', '3eebf9b59510a203da8b43e901a6203dd366c6a6',
          'Let extensions handle a node type only where a condition holds (Fuzion D18)'),
        @('0016-Let-extensions-draw-the-World-background-for-orthographic-cameras-Fuzion-C20.patch',
          '63add4582cfd629058b200b2c3b5eb8ed8b4be5f7c280d34379a8d47529a8ce4', '4323ce872a07aa2d73348aacdc775535b7cc0b5f',
          'Let extensions draw the World background for orthographic cameras (Fuzion C20)'),
        @('0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch',
          '8f583846af03501a8b65928568fef644e4feebf3c78bc7531e589306b4d66203', 'c90b76ae75114c3ecacec75157b3cbeaeb27b7f8',
          'Let extensions add to a material''s signature (Fuzion F3)')
    )
    $Names = @($Patches | ForEach-Object { $_[0] })
    $Files0018 = @('armory/blender/arm/exporter.py', 'armory/blender/arm/material/mat_batch.py',
                   'armory/blender/arm/material/node_meta.py')
    # Paths whose content may differ between FuzionSDK-si-2b and the new SDK; every other path must be identical.
    $Changed6 = @('FUZION_SDK.json') + $Files0018 + @('armory/blender/fuzion_armory/hooks.py',
                  'armory/blender/fuzion_armory/nodes/shader_info.py')
    # Information only: git blob ids of the three patched files in the Linux F3-A build (upstream 26.02, LF).
    $LinuxBlob = @{ 'armory/blender/arm/exporter.py' = 'a940327dbba6c7ff86ee94cbcda247472be40a3f'
                    'armory/blender/arm/material/mat_batch.py' = 'bb9c250dba7cf9f82c253a9c7c1e4aee3a7ffd33'
                    'armory/blender/arm/material/node_meta.py' = '7cea86139d19525a75919c24edea50ad9c04bfab' }
    $Builder = Join-Path $Repo 'tools\sdk\make_fuzion_sdk.py'

    $Hide = {
        param([string]$s)
        $s = $s.Replace('ovrtek', [string][char]1)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        ($s -replace '//[^/@\s]+@', '//<credentials>@').Replace([string][char]1, 'ovrtek')
    }
    $Line = { param($label, $value) "{0,-58} {1}" -f $label, (& $Hide ([string]$value)) }
    # Read-only git query: stdout joined, '' on failure.
    $Q = { param([string]$dir, [string[]]$a) (@(& git -C $dir --no-optional-locks @a 2>$null) -join "`n").Trim() }
    # Read-only git query: stdout lines; throws on failure.
    $L = { param([string]$dir, [string[]]$a)
        $o = @(& git -C $dir --no-optional-locks @a 2>$null)
        if ($LASTEXITCODE -ne 0) { throw "git $($a -join ' ') failed (exit $LASTEXITCODE) in $dir" }
        $o }
    $Json = { param([string]$dir) Get-Content -LiteralPath (Join-Path $dir 'FUZION_SDK.json') -Raw -Encoding utf8 | ConvertFrom-Json -DateKind String }
    $Sha = { param([string]$p) (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
    $Full = { param([string]$p) [IO.Path]::GetFullPath($p).TrimEnd('\', '/') }
    $OSort = { param([string[]]$x) $y = [string[]]@($x | Where-Object { $null -ne $_ }); [Array]::Sort($y, [StringComparer]::Ordinal); , $y }
    # make_fuzion_sdk.py --verify (the procedure's command; -u only makes Python print without buffering).
    $Verify = { param([string]$dir)
        $o = @(& py -u $Builder --dest $dir --verify 2>&1 | ForEach-Object { [string]$_ })
        [pscustomobject]@{ Code = $LASTEXITCODE; Out = $o; Yes = ($o.Count -gt 0 -and $o[-1] -eq 'SDK copy intact: YES') } }
    # Fingerprint of a folder: every file's relative path, size and last-write time (sorted), plus totals.
    $Fp = { param([string]$root, [bool]$topFilesOnly)
        $items = if ($topFilesOnly) { @(Get-ChildItem -LiteralPath $root -File -Force) }
                 else { @(Get-ChildItem -LiteralPath $root -Recurse -File -Force) }
        $rows = [System.Collections.Generic.List[string]]::new($items.Count); $bytes = [long]0
        foreach ($f in $items) {
            $rows.Add($f.FullName.Substring($root.Length) + "`t" + $f.Length + "`t" + $f.LastWriteTimeUtc.Ticks)
            $bytes += $f.Length }
        $rows.Sort([StringComparer]::Ordinal)
        [pscustomobject]@{ Files = $items.Count; Bytes = $bytes; Rows = $rows } }
    # Relative path -> SHA-256 for every file of a folder, without __pycache__ and *.pyc (as the builder copies).
    $TreeMap = { param([string]$root)
        $base = (Get-Item -LiteralPath $root).FullName.TrimEnd('\', '/'); $m = @{}
        foreach ($f in @(Get-ChildItem -LiteralPath $base -Recurse -File -Force)) {
            $rel = $f.FullName.Substring($base.Length + 1).Replace('\', '/')
            if ($rel -match '(^|/)__pycache__/' -or $rel.EndsWith('.pyc')) { continue }
            $m[$rel] = & $Sha $f.FullName }
        $m }
    # Path -> blob id of a commit's whole tree (exact, case-sensitive paths).
    $LsTree = { param([string]$dir, [string]$rev)
        $m = [System.Collections.Generic.Dictionary[string, string]]::new([StringComparer]::Ordinal)
        foreach ($ln in @(& $L $dir @('ls-tree', '-r', '--full-tree', $rev))) {
            $t = $ln.IndexOf("`t"); $m[$ln.Substring($t + 1)] = ($ln.Substring(0, $t) -split ' ')[2] }
        $m }

    'Fuzion F3-A Windows validation - Step 3 (procedure section 2: build and verify the new Fuzion SDK)'
    $Phase = 'pre-checks (nothing has been changed)'
    try {
        '--- 1. Pre-checks (read only)'
        & $Line 'PowerShell:' $PSVersionTable.PSVersion
        if ($PSVersionTable.PSVersion.Major -ne 7) { throw 'Not PowerShell 7.' }
        & $Line 'git version:' ((git --version) -join ' ')
        & $Line 'Python (py):' ((& py -c "import sys; print(sys.version.split()[0])") -join ' ')
        $running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
        & $Line 'Blender or Krom processes running (must be 0):' $running
        if ($running -ne 0) { throw 'Close Goo Engine and every Krom window first.' }
        foreach ($p in @(@('$Sdk', $Sdk), @('$Work', $Work), @('$Zip', $Zip))) {
            $e = Test-Path -LiteralPath $p[1]
            & $Line "$($p[0]) exists (must be False):" $e
            if ($e) { throw "$($p[0]) already exists: $($p[1]). Nothing is deleted or overwritten." } }

        $branch = & $Q $Repo 'branch', '--show-current'
        & $Line 'checkout branch (must be main):' $branch
        if ($branch -ne 'main') { throw "The checkout is on '$branch', not main." }
        $head = & $Q $Repo 'rev-parse', 'HEAD'
        & $Line 'checkout HEAD (must be b7584c2...):' $head
        if ($head -ne $Baseline) { throw "HEAD is $head, not $Baseline." }
        $tr = & $Q $Repo 'rev-parse', 'HEAD^{tree}'
        & $Line 'checkout tree (must be 2d276bdd...):' $tr
        if ($tr -ne $Tree) { throw "The HEAD tree is $tr, not $Tree." }
        $st = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null); $stCode = $LASTEXITCODE
        & $Line 'changed or untracked paths (must be 0):' $st.Count
        if ($stCode -ne 0 -or $st.Count -ne 0) { throw "git status: exit $stCode, $($st.Count) changed or untracked paths." }
        $IgnBefore = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        & $Line 'ignored paths:' @($IgnBefore -split "`n" | Where-Object { $_ }).Count
        $d4 = & $OSort @(& $L $Repo @('diff', '--name-only', $SdkBase, 'HEAD', '--', 'sdk', 'engine'))
        $w4 = & $OSort @('engine/fuzion_armory/hooks.py', 'engine/fuzion_armory/nodes/shader_info.py', 'sdk/README.md',
                         'sdk/patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch')
        & $Line 'sdk/engine files changed since c341804 (must be the 4):' $d4.Count
        if (($d4 -join '|') -cne ($w4 -join '|')) { throw ('sdk/engine changes since c341804: ' + ($d4 -join ', ')) }

        $pdir = Join-Path $Repo 'sdk\patches'
        $found = & $OSort @(Get-ChildItem -LiteralPath $pdir -File -Force | Where-Object { $_.Name.EndsWith('.patch') } | ForEach-Object Name)
        & $Line 'patch files in sdk\patches (must be 17):' $found.Count
        if (($found -join '|') -cne ($Names -join '|')) { throw ('The patch files are not the expected 17: ' + ($found -join ', ')) }
        $p17 = @(Get-ChildItem -LiteralPath $pdir -Force | Where-Object { $_.Name.StartsWith('0017') })
        & $Line 'patch 0017 reserved: no 0017 file (must be True):' ($p17.Count -eq 0)
        if ($p17.Count -ne 0) { throw ('A 0017 file exists in sdk\patches: ' + ($p17.Name -join ', ')) }
        $Raw = @{}; foreach ($p in $Patches) { $Raw[$p[0]] = & $Sha (Join-Path $pdir $p[0]) }
        $lfSame = @($Patches | Where-Object { $Raw[$_[0]] -eq $_[1] }).Count
        & $Line 'patch files byte-identical to committed LF bytes (info):' "$lfSame of 17"
        & $Line 'core.autocrlf (info):' $(if ($v = & $Q $Repo 'config', '--get', 'core.autocrlf') { $v } else { '(not set)' })

        $OrigFull = & $Full $Original
        $o = Test-Path -LiteralPath (Join-Path $Original 'armory.py')
        & $Line '$Original has armory.py (must be True):' $o
        if (-not $o) { throw '$Original does not look like an Armory SDK.' }
        $Prev = & $Json $Previous
        & $Line '$Previous stock copy (must be False):' $Prev.stock
        & $Line '$Previous built from Fuzion commit (must be c341804...):' $Prev.fuzion_commit
        & $Line '$Previous patches (must be 16):' @($Prev.patches).Count
        if ($Prev.stock -ne $false -or $Prev.fuzion_commit -ne $SdkBase -or @($Prev.patches).Count -ne 16) { throw '$Previous is not the expected FuzionSDK-si-2b.' }
        $pm = 0; for ($i = 0; $i -lt 16; $i++) { if ($Prev.patches[$i].file -ceq $Names[$i] -and $Prev.patches[$i].sha256 -eq $Raw[$Names[$i]]) { $pm++ } }
        & $Line '$Previous patches = these 16 files, same bytes (must be 16):' $pm
        if ($pm -ne 16) { throw 'Patches 0001-0016 in sdk\patches differ from the ones FuzionSDK-si-2b was built from.' }
        $srcSame = (& $Full ([string]$Prev.source)) -ieq $OrigFull
        & $Line '$Previous was built from $Original (must be True):' $srcSame
        if (-not $srcSame) { throw "FuzionSDK-si-2b was built from $($Prev.source), not from `$Original ($OrigFull)." }
        & $Line '$Previous source notes (info):' @($Prev.source_notes).Count
        $pc = @(& $L $Previous @('rev-list', '--reverse', 'HEAD'))
        $pmg = & $Q $Previous 'rev-list', '--merges', '--count', 'HEAD'
        & $Line '$Previous commits (must be 18, no merges):' "$($pc.Count), merges $pmg"
        if ($pc.Count -ne 18 -or $pmg -ne '0') { throw '$Previous does not have the expected 18 commits.' }
        'procedure 2: py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify (before the build)'
        $v = & $Verify $Previous; $v.Out | Select-Object -Last 5 | ForEach-Object { '    ' + (& $Hide $_) }
        if ($v.Code -ne 0 -or -not $v.Yes) { throw "`$Previous --verify did not print 'SDK copy intact: YES' (exit $($v.Code))." }

        '--- 2. Fingerprints before the build (read only)'
        $Base = Split-Path -Parent (& $Full $Sdk)
        $skip = @((& $Full $Repo), (& $Full $Sdk))
        $Roots = [System.Collections.Generic.List[object]]::new()
        foreach ($d in @(Get-ChildItem -LiteralPath $Base -Directory -Force | Sort-Object Name)) {
            $f = & $Full $d.FullName
            if (@($skip | Where-Object { $_ -ieq $f }).Count -eq 0) { $Roots.Add(@($f, $false)) } }
        $Roots.Add(@($Base, $true))   # files directly in the base folder (zip packages, notes)
        foreach ($x in @($OrigFull, (& $Full $Previous))) {   # also covered when they live elsewhere
            if (-not $x.StartsWith($Base + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { $Roots.Add(@($x, $false)) } }
        $clock = [Diagnostics.Stopwatch]::StartNew(); $Before = @{}; $tf = 0; $tb = [long]0
        'folders fingerprinted (files, bytes): every folder next to $Sdk except $Repo, the files directly there, and $Original'
        foreach ($r in $Roots) {
            $fpr = & $Fp $r[0] $r[1]; $Before[$r[0] + '|' + $r[1]] = $fpr; $tf += $fpr.Files; $tb += $fpr.Bytes
            '    {0,-60} {1,9:N0} {2,17:N0}' -f (& $Hide $(if ($r[1]) { '(files directly in ' + $r[0] + ')' } else { $r[0] })), $fpr.Files, $fpr.Bytes }
        & $Line 'total folders / files / bytes:' ('{0} / {1:N0} / {2:N0}' -f $Roots.Count, $tf, $tb)
        & $Line 'seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))
        $PrevBytes = $Before[(& $Full $Previous) + '|False'].Bytes
        $Free = [IO.DriveInfo]::new([IO.Path]::GetPathRoot((& $Full $Sdk))).AvailableFreeSpace
        $Need = $PrevBytes + 12000000000
        & $Line 'free bytes / needed (size of $Previous + 12 GB):' ('{0:N0} / {1:N0}' -f $Free, $Need)
        if ($Free -lt $Need) { throw 'Free space is below the estimate. Do not delete anything to make room.' }

        $Phase = 'build (the new SDK folder may exist, partly built; nothing else has changed)'
        '--- 3. procedure 2: py tools\sdk\make_fuzion_sdk.py --source $Original --dest $Sdk'
        $clock.Restart()
        $BuildOut = [System.Collections.Generic.List[string]]::new()
        & py -u $Builder --source $Original --dest $Sdk 2>&1 | ForEach-Object { $s = [string]$_; $BuildOut.Add($s); '    ' + (& $Hide $s) }
        $BuildCode = $LASTEXITCODE
        & $Line 'builder exit code (must be 0):' $BuildCode
        & $Line 'build seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))
        if ($BuildCode -ne 0) { throw "make_fuzion_sdk.py failed (exit $BuildCode)." }
    } catch {
        ''
        "Step 3: STOP during $Phase"
        ' - ' + (& $Hide $_.Exception.Message)
        & $Line '$Sdk exists now:' (Test-Path -LiteralPath $Sdk)
        & $Line 'checkout HEAD now:' (& $Q $Repo 'rev-parse', 'HEAD')
        'Do not delete or repair anything; send me this output.'
        return
    }

    $Problems = [System.Collections.Generic.List[string]]::new()
    $Check = { param($label, $value, [bool]$ok, $why) & $Line $label $value; if (-not $ok) { $Problems.Add($why) } }
    try {
        '--- 4. Checks of the new SDK'
        $applied = @($BuildOut | Where-Object { $_ -like 'applied *' } | ForEach-Object { $_.Substring(8) })
        & $Check 'builder applied the 17 patches in order:' "$($applied.Count) applied" (($applied -join '|') -ceq ($Names -join '|')) ('applied: ' + ($applied -join ', '))
        $su = @($BuildOut | Where-Object { $_ -eq 'Source unchanged by the copy: verified (paths, sizes, mtimes).' }).Count -eq 1
        & $Check 'builder: source unchanged by the copy (must be True):' $su $su 'The builder did not report the source unchanged by the copy.'

        'procedure 2: py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify'
        $v = & $Verify $Sdk; $v.Out | Select-Object -Last 5 | ForEach-Object { '    ' + (& $Hide $_) }
        & $Check 'new SDK: SDK copy intact: YES (must be True):' $v.Yes ($v.Code -eq 0 -and $v.Yes) "--verify on `$Sdk: exit $($v.Code)."

        'procedure 2: git -C $Sdk log --oneline -3'
        @(& $L $Sdk @('log', '--oneline', '-3')) | ForEach-Object { '    ' + $_ }
        $c = @(& $L $Sdk @('rev-list', '--reverse', 'HEAD'))
        $subj = @(& $L $Sdk @('log', '--reverse', '--format=%s', 'HEAD'))
        $mg = & $Q $Sdk 'rev-list', '--merges', '--count', 'HEAD'
        $wantSubj = @('Base: ArmorySDK-2026-2 as installed') + @($Patches | ForEach-Object { $_[3] }) + @("Install fuzion_armory extension (Fuzion $Baseline)")
        & $Check 'new SDK commits (must be 19, no merges):' "$($c.Count), merges $mg" ($c.Count -eq 19 -and $mg -eq '0') "The new SDK has $($c.Count) commits, $mg merges."
        & $Check 'commit subjects: base, the 17 patches, extension:' (($subj -join '|') -ceq ($wantSubj -join '|')) (($subj -join '|') -ceq ($wantSubj -join '|')) ('subjects: ' + ($subj -join ' / '))
        & $Check 'newest: extension at b7584c2 (no -dirty):' $subj[-1] ($subj[-1] -ceq $wantSubj[-1]) "Newest subject: $($subj[-1])"

        if ($c.Count -eq 19) {
            $pidOk = 0; $pidBad = @()
            for ($i = 1; $i -le 17; $i++) {
                $from = $c[$i - 1]; $to = $c[$i]
                $id = ((& git -C $Sdk --no-optional-locks diff-tree -p --diff-algorithm=default -U3 $from $to | & git -C $Sdk patch-id --stable) -join ' ')
                if ($id.Length -ge 40 -and $id.Substring(0, 40) -eq $Patches[$i - 1][2]) { $pidOk++ } else { $pidBad += $Names[$i - 1].Substring(0, 4) } }
            & $Check 'each patch commit = its patch file (patch-id):' "$pidOk of 17" ($pidOk -eq 17) ('patch-id differs for: ' + ($pidBad -join ', '))
            $f18 = @(& $L $Sdk @('diff-tree', '-r', '--name-only', '--no-commit-id', $c[16], $c[17]))
            & $Check 'patch 0018 commit changes exactly its 3 files:' ($f18 -join ', ') (($f18 -join '|') -ceq ($Files0018 -join '|')) ('patch 0018 changed: ' + ($f18 -join ', '))
            $same = 0; $diffAt = @()
            for ($i = 0; $i -le 16; $i++) {
                if ((& $Q $Sdk 'rev-parse', "$($c[$i])^{tree}") -eq (& $Q $Previous 'rev-parse', "$($pc[$i])^{tree}")) { $same++ }
                else { $diffAt += $(if ($i -eq 0) { 'base' } else { $Names[$i - 1].Substring(0, 4) }) } }
            & $Check 'base + patches 0001-0016: trees = FuzionSDK-si-2b''s:' "$same of 17" ($same -eq 17) ('trees differ from FuzionSDK-si-2b after: ' + ($diffAt -join ', '))
        }
        $mn = & $LsTree $Sdk 'HEAD'; $mp = & $LsTree $Previous 'HEAD'
        $added = @($mn.Keys | Where-Object { -not $mp.ContainsKey($_) } | Sort-Object)
        $removed = @($mp.Keys | Where-Object { -not $mn.ContainsKey($_) } | Sort-Object)
        $changed = & $OSort @($mn.Keys | Where-Object { $mp.ContainsKey($_) -and $mp[$_] -ne $mn[$_] })
        & $Line 'tracked files in the new SDK (info):' $mn.Count
        & $Check 'paths added / removed vs FuzionSDK-si-2b (must be 0 / 0):' "$($added.Count) / $($removed.Count)" ($added.Count -eq 0 -and $removed.Count -eq 0) ('added: ' + ($added -join ', ') + '; removed: ' + ($removed -join ', '))
        & $Check 'paths changed vs FuzionSDK-si-2b (must be these 6):' "$($changed.Count)" (($changed -join '|') -ceq ((& $OSort $Changed6) -join '|')) ('changed: ' + ($changed -join ', '))
        $changed | ForEach-Object { '    ' + $_ }

        $J = & $Json $Sdk
        & $Line 'FUZION_SDK.json created (info):' $J.created
        & $Line 'FUZION_SDK.json source (info):' $J.source
        & $Check 'FUZION_SDK.json fuzion_commit (must be b7584c2...):' $J.fuzion_commit ($J.fuzion_commit -ceq $Baseline) "fuzion_commit is $($J.fuzion_commit)."
        & $Check 'FUZION_SDK.json stock (must be False):' $J.stock ($J.stock -eq $false) 'stock is not False.'
        $bOk = $J.base.name -ceq $BaseName -and $J.base.tag -ceq $BaseTag -and $J.base.commit -ceq $BaseCommit
        & $Check 'FUZION_SDK.json base = ArmorySDK-2026-2 26.02 36cb9e3e:' $bOk $bOk 'base differs.'
        $sOk = ([string]$J.source -ceq [string]$Prev.source) -and ((& $Full ([string]$J.source)) -ieq $OrigFull)
        & $Check 'source = $Original = FuzionSDK-si-2b''s source:' $sOk $sOk 'source differs.'
        $nOk = (@($J.source_notes) -join "`n") -ceq (@($Prev.source_notes) -join "`n")
        & $Check 'source notes = FuzionSDK-si-2b''s:' "$(@($J.source_notes).Count) notes, same: $nOk" $nOk 'source notes differ.'
        @($J.source_notes) | ForEach-Object { '    note: ' + (& $Hide $_) }
        $eOk = $J.extension -ceq 'armory/blender/fuzion_armory' -and $J.runtime_sources -ceq 'armory/Sources/fuzion'
        & $Check 'extension and runtime_sources folders:' $eOk $eOk 'extension or runtime_sources differs.'
        $jp = @($J.patches)
        $jn = @($jp | ForEach-Object { $_.file })
        & $Check 'patches recorded (must be 17):' $jp.Count ($jp.Count -eq 17) "FUZION_SDK.json lists $($jp.Count) patches."
        & $Check 'recorded names = 0001-0016 and 0018, in order:' (($jn -join '|') -ceq ($Names -join '|')) (($jn -join '|') -ceq ($Names -join '|')) ('recorded: ' + ($jn -join ', '))
        $n17 = @($jn | Where-Object { $_ -like '0017*' }).Count
        & $Check 'patch 0017 reserved: not recorded (must be True):' ($n17 -eq 0) ($n17 -eq 0) 'A 0017 patch is recorded.'
        $hOk = @($jp | Where-Object { $Raw.ContainsKey($_.file) -and $_.sha256 -eq $Raw[$_.file] }).Count
        & $Check 'recorded SHA-256 = the files in sdk\patches:' "$hOk of 17" ($hOk -eq 17) 'Recorded patch hashes differ from sdk\patches.'
        $p16 = 0; for ($i = 0; $i -lt 16 -and $i -lt $jp.Count; $i++) { if ($jp[$i].file -ceq $Prev.patches[$i].file -and $jp[$i].sha256 -eq $Prev.patches[$i].sha256) { $p16++ } }
        & $Check '0001-0016 records = FuzionSDK-si-2b''s:' "$p16 of 16" ($p16 -eq 16) 'Records 0001-0016 differ from FuzionSDK-si-2b.'
        foreach ($p in $jp) { '    ' + $p.sha256 + '  ' + $p.file }

        $ext = & $TreeMap (Join-Path $Sdk 'armory\blender\fuzion_armory'); $src = & $TreeMap (Join-Path $Repo 'engine\fuzion_armory')
        $d1 = @($src.Keys | Where-Object { $ext[$_] -ne $src[$_] }) + @($ext.Keys | Where-Object { -not $src.ContainsKey($_) })
        & $Check 'installed fuzion_armory = engine\fuzion_armory:' "$($ext.Count) files, $($d1.Count) differ" ($d1.Count -eq 0 -and $ext.Count -gt 0) ('fuzion_armory differs: ' + ($d1 -join ', '))
        $hx = & $TreeMap (Join-Path $Sdk 'armory\Sources\fuzion'); $hs = & $TreeMap (Join-Path $Repo 'engine\Sources\fuzion')
        $d2 = @($hs.Keys | Where-Object { $hx[$_] -ne $hs[$_] }) + @($hx.Keys | Where-Object { -not $hs.ContainsKey($_) })
        & $Check 'installed Sources\fuzion = engine\Sources\fuzion:' "$($hx.Count) files, $($d2.Count) differ" ($d2.Count -eq 0 -and $hx.Count -gt 0) ('Sources\fuzion differs: ' + ($d2 -join ', '))
        $Installed = "$Sdk\armory\blender\fuzion_armory\nodes\shader_info.py"
        $si = (Get-FileHash $Installed).Hash -eq (Get-FileHash "$Repo\engine\fuzion_armory\nodes\shader_info.py").Hash
        & $Check 'procedure 2: shader_info.py hash equal (must be True):' $si $si 'Installed shader_info.py differs.'
        $eb = @('hooks.py', 'nodes/shader_info.py' | Where-Object {
            $mn.ContainsKey("armory/blender/fuzion_armory/$_") -and
            $mn["armory/blender/fuzion_armory/$_"] -eq (& $Q $Repo 'rev-parse', "HEAD:engine/fuzion_armory/$_") }).Count
        & $Line 'hooks.py, shader_info.py = committed bytes (info):' "$eb of 2"
        $lb = @($Files0018 | Where-Object { $mn.ContainsKey($_) -and $mn[$_] -eq $LinuxBlob[$_] }).Count
        & $Line 'patched files = Linux F3-A build''s bytes (info):' "$lb of 3"

        '--- 5. Checks that nothing else changed'
        $branch = & $Q $Repo 'branch', '--show-current'; $head = & $Q $Repo 'rev-parse', 'HEAD'
        & $Check 'checkout still on main at b7584c2:' "$branch $head" ($branch -eq 'main' -and $head -eq $Baseline) "Checkout: $branch $head."
        $st = @(& git -C $Repo --no-optional-locks status --porcelain 2>$null); $stCode = $LASTEXITCODE
        & $Check 'checkout changed or untracked paths (must be 0):' $st.Count ($stCode -eq 0 -and $st.Count -eq 0) "git status: exit $stCode, $($st.Count) lines."
        $IgnAfter = (@(& git -C $Repo --no-optional-locks status --porcelain --ignored 2>$null) | Where-Object { $_ -like '!! *' } | Sort-Object) -join "`n"
        & $Check 'checkout ignored paths unchanged:' ($IgnAfter -eq $IgnBefore) ($IgnAfter -eq $IgnBefore) 'Ignored paths in the checkout changed.'
        $clock.Restart(); $moved = @()
        foreach ($r in $Roots) {
            $k = $r[0] + '|' + $r[1]; $a = & $Fp $r[0] $r[1]; $b = $Before[$k]
            if ($a.Files -ne $b.Files -or $a.Bytes -ne $b.Bytes -or (($a.Rows -join "`n") -cne ($b.Rows -join "`n"))) {
                $label = $(if ($r[1]) { '(files directly in ' + $r[0] + ')' } else { $r[0] })
                $moved += $label
                $setB = [System.Collections.Generic.HashSet[string]]::new([string[]]$b.Rows, [StringComparer]::Ordinal)
                $setA = [System.Collections.Generic.HashSet[string]]::new([string[]]$a.Rows, [StringComparer]::Ordinal)
                '    changed: ' + (& $Hide $label)
                @($a.Rows | Where-Object { -not $setB.Contains($_) } | Select-Object -First 5) | ForEach-Object { '      now:    ' + (& $Hide (($_ -split "`t")[0])) }
                @($b.Rows | Where-Object { -not $setA.Contains($_) } | Select-Object -First 5) | ForEach-Object { '      before: ' + (& $Hide (($_ -split "`t")[0])) } } }
        & $Check 'fingerprinted folders unchanged (must be all):' "$($Roots.Count - $moved.Count) of $($Roots.Count)" ($moved.Count -eq 0) ('Changed: ' + ($moved -join ', '))
        & $Line 'seconds:' ([math]::Round($clock.Elapsed.TotalSeconds, 1))
        'procedure 2: py tools\sdk\make_fuzion_sdk.py --dest $Previous --verify'
        $v = & $Verify $Previous; $v.Out | Select-Object -Last 5 | ForEach-Object { '    ' + (& $Hide $_) }
        & $Check '$Previous: SDK copy intact: YES (must be True):' $v.Yes ($v.Code -eq 0 -and $v.Yes) "--verify on `$Previous: exit $($v.Code)."
        $sz = & $Fp (& $Full $Sdk) $false
        & $Line 'new SDK files / bytes (info):' ('{0:N0} / {1:N0}' -f $sz.Files, $sz.Bytes)
    } catch {
        $Problems.Add('A check could not run: ' + $_.Exception.Message)
    }

    ''
    if ($Problems.Count -eq 0) { 'Step 3: PASS' }
    else { "Step 3: STOP ($($Problems.Count) problem(s) after the build)"; $Problems | ForEach-Object { ' - ' + (& $Hide $_) }; 'Do not delete or repair anything; the new SDK stays for inspection. Send me this output.' }
}
