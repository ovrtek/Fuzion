# Fuzion F3-A Windows validation, Step 1 = WINDOWS_M2P2_F3A.md section 0 ("Before you start").
# Read only: creates, changes and deletes nothing. Keep this PowerShell 7 window open for every later step.
# EDIT the two lines marked EDIT to the same values you used for gate 2b R2.
$Repo     = "C:\Fuzion\Project"
$Original = "D:\path\to\ArmorySDK-2026-2"        # EDIT: your installed SDK (only read)
$Goo      = "D:\path\to\goo-engine\blender.exe"  # EDIT: your Goo Engine 4.4.3
$Sdk      = "C:\Fuzion\FuzionSDK-f3a"            # NEW Fuzion SDK, created in a later step
$Previous = "C:\Fuzion\FuzionSDK-si-2b"          # the accepted gate 2b SDK (only read)
$Stock    = "C:\Fuzion\TestResults\stock-sdk"    # stock copy from the earlier runs, reused
$GooSrc   = "C:\Fuzion\goo-src"                  # the Goo source folder from M0
$Work     = "C:\Fuzion\TestResults-f3a"          # NEW results folder
$Zip      = "C:\Fuzion\f3a-validation.zip"       # NEW results package
Set-Location $Repo

& {
    $ErrorActionPreference = 'Stop'
    $Problems = [System.Collections.Generic.List[string]]::new()
    $Hide = {
        param([string]$s)
        if ($env:USERPROFILE) { $s = $s.Replace($env:USERPROFILE, '<USERPROFILE>') }
        if ($env:USERNAME -and $env:USERNAME.Length -ge 3) { $s = $s -ireplace [regex]::Escape($env:USERNAME), '<USER>' }
        $s
    }
    $Line = { param($label, $value) "{0,-48} {1}" -f $label, (& $Hide ([string]$value)) }
    $PrevCommit = 'c34180451758c8ba6effe52ec1536d7683a3b8fb'
    $Baseline   = 'b7584c2414b560efc45088c633f510880ce19a0f'

    'Fuzion F3-A Windows validation - Step 1 (procedure section 0): read-only preflight'
    & $Line 'PowerShell:' $PSVersionTable.PSVersion
    if ($PSVersionTable.PSVersion.Major -ne 7) { $Problems.Add('Not PowerShell 7: open PowerShell 7 (pwsh) and run this step again.') }

    $Running = @(Get-Process -Name blender, krom -ErrorAction SilentlyContinue).Count
    & $Line 'Blender or Krom processes running:' $Running
    if ($Running -ne 0) { $Problems.Add("Blender or Krom is running ($Running processes): close Goo Engine and every Krom window.") }

    $Placeholder = ($Original -like 'D:\path\to\*') -or ($Goo -like 'D:\path\to\*')
    & $Line 'Placeholders replaced ($Original, $Goo):' (-not $Placeholder)
    if ($Placeholder) { $Problems.Add('Edit the $Original and $Goo lines to your real paths, then run this step again.') }

    # Section 0 of the procedure: all three must be False.
    foreach ($v in @(@('$Sdk', $Sdk), @('$Work', $Work), @('$Zip', $Zip))) {
        $exists = Test-Path -LiteralPath $v[1]
        & $Line "Test-Path $($v[0]) (must be False):" $exists
        if ($exists) { $Problems.Add("$($v[1]) already exists. Choose another name for $($v[0]); do not delete it.") }
    }

    # Additional read-only checks (not in the committed procedure).
    $OrigOk = -not $Placeholder -and (Test-Path -LiteralPath (Join-Path $Original 'armory.py') -PathType Leaf)
    & $Line '$Original has armory.py:' $OrigOk
    if (-not $OrigOk -and -not $Placeholder) { $Problems.Add("`$Original does not look like ArmorySDK-2026-2 (no armory.py): $(& $Hide $Original)") }

    $GooOk = -not $Placeholder -and (Test-Path -LiteralPath $Goo -PathType Leaf)
    & $Line '$Goo is a file:' $GooOk
    if ($GooOk) { & $Line '$Goo file version (read, not run):' ((Get-Item -LiteralPath $Goo).VersionInfo.ProductVersion) }
    elseif (-not $Placeholder) { $Problems.Add("`$Goo is not a file: $(& $Hide $Goo)") }

    $Sdks = @(@('$Previous', $Previous, $false), @('$Stock', $Stock, $true))
    foreach ($v in $Sdks) {
        $info = Join-Path $v[1] 'FUZION_SDK.json'
        $ok = (Test-Path -LiteralPath (Join-Path $v[1] 'armory.py') -PathType Leaf) -and (Test-Path -LiteralPath $info -PathType Leaf)
        & $Line "$($v[0]) has armory.py and FUZION_SDK.json:" $ok
        if (-not $ok) { $Problems.Add("$($v[0]) is missing or incomplete: $($v[1])"); continue }
        $j = Get-Content -LiteralPath $info -Raw | ConvertFrom-Json
        & $Line "$($v[0]) stock copy (must be $($v[2])):" ([bool]$j.stock)
        if ([bool]$j.stock -ne $v[2]) { $Problems.Add("$($v[0]) has stock = $([bool]$j.stock); expected $($v[2]).") }
        if (-not $v[2]) {
            $n = @($j.patches).Count
            & $Line '$Previous built from Fuzion commit:' $j.fuzion_commit
            & $Line '$Previous patch count (must be 16):' $n
            if ($j.fuzion_commit -ne $PrevCommit) { $Problems.Add("`$Previous was built from $($j.fuzion_commit), not $PrevCommit (FuzionSDK-si-2b).") }
            if ($n -ne 16) { $Problems.Add("`$Previous lists $n patches, not 16.") }
        }
    }

    $GooSrcOk = Test-Path -LiteralPath (Join-Path $GooSrc '.git')
    & $Line '$GooSrc is a git checkout:' $GooSrcOk
    if (-not $GooSrcOk) { $Problems.Add("`$GooSrc is not a git checkout: $GooSrc") }

    foreach ($c in 'git', 'py') {
        $cmd = Get-Command $c -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        & $Line "$c on PATH:" ([bool]$cmd)
        if (-not $cmd) { $Problems.Add("$c is not on PATH.") }
    }
    if (Get-Command git -CommandType Application -ErrorAction SilentlyContinue) { & $Line 'git version:' ((git --version) -join ' ') }
    if (Get-Command py -CommandType Application -ErrorAction SilentlyContinue) { & $Line 'py version:' ((py --version 2>&1) -join ' ') }

    # The checkout: read only (no fetch, no index refresh).
    $IsRepo = Test-Path -LiteralPath (Join-Path $Repo '.git')
    & $Line '$Repo is a git checkout:' $IsRepo
    if ($IsRepo) {
        $status = @(git -C $Repo --no-optional-locks status --short)
        & $Line 'git status --short (lines; must be 0):' $status.Count
        if ($status.Count -ne 0) { $Problems.Add("The checkout has $($status.Count) changed or untracked paths. Do not stash or delete them; send me the list."); $status | Select-Object -First 20 | ForEach-Object { '    ' + (& $Hide $_) } }
        $branch = (git -C $Repo branch --show-current) -join ''
        & $Line 'Current branch:' $(if ($branch) { $branch } else { '(detached HEAD)' })
        & $Line 'Current HEAD:' ((git -C $Repo rev-parse HEAD) -join '')
        & $Line 'Local main:' ((git -C $Repo rev-parse --verify --quiet refs/heads/main) -join '')
        & $Line 'origin/main as last fetched:' ((git -C $Repo rev-parse --verify --quiet refs/remotes/origin/main) -join '')
        $Url = ((git -C $Repo remote get-url origin 2>$null) -join '') -replace '//[^/@]+@', '//<credentials>@'
        & $Line 'origin URL:' $Url
        if ($Url -notmatch 'github\.com[/:]ovrtek/Fuzion(\.git)?/?$') { $Problems.Add("origin is not github.com/ovrtek/Fuzion: $Url") }
        git -C $Repo cat-file -e "$Baseline^{commit}" 2>$null
        & $Line 'b7584c2 already in the checkout:' ($LASTEXITCODE -eq 0)
    } else { $Problems.Add("$Repo is not a git checkout.") }

    # Disk space (estimate): the new SDK is about the size of $Previous; the gate 2b R2
    # results folder took 7,135,341,781 bytes and this run adds 12 export phases.
    if (Test-Path -LiteralPath $Previous) {
        'Measuring $Previous (read only, may take a minute) ...'
        $PrevBytes = (Get-ChildItem -LiteralPath $Previous -Recurse -File -Force | Measure-Object Length -Sum).Sum
        $Free = [System.IO.DriveInfo]::new([System.IO.Path]::GetPathRoot($Sdk)).AvailableFreeSpace
        $Need = [int64]$PrevBytes + 12000000000
        & $Line '$Previous size (bytes):' ('{0:N0}' -f $PrevBytes)
        & $Line "Free on $([System.IO.Path]::GetPathRoot($Sdk)) (bytes):" ('{0:N0}' -f $Free)
        & $Line 'Estimated need (SDK + 12 GB) (bytes):' ('{0:N0}' -f $Need)
        if ($Free -lt $Need) { $Problems.Add('Free space is below the estimate. Do not delete anything to make room; send me this output.') }
    }

    ''
    if ($Problems.Count -eq 0) { 'Step 1 preflight: PASS' }
    else { "Step 1 preflight: STOP ($($Problems.Count) problem(s))"; $Problems | ForEach-Object { ' - ' + (& $Hide $_) } }
}
