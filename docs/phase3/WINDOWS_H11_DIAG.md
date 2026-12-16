# H11 diagnostics on Windows (S0, S2, optional S3)

**What this is:** the Windows part of the H11 investigation
(`H11_DIAGNOSTIC_PLAN.md`; S0 and S1 results in `H11_RESULTS.md`). It
fixes nothing and builds nothing.

- **S0 (§2):** a read-only scan of the logs in your existing results
  folders. You can run it whenever you like.
- **S2 (§3):** runs your Goo Engine 4.4.3 with Armory's handler on a
  disposable in-memory scene. You accepted S1 and authorised S2 on
  16 December 2026. Run it one step at a time, and only with a checkout
  that has the S2 safeguards (§1 says how to check).
- **S3:** interactive, and optional. Its steps will follow only if S2
  leaves a question open (§4).
- **Status, 16 December 2026:**
  - S0 and S2 are done; `H11_RESULTS.md` §10 reviews them.
  - **S0b (§2.1)** is new and read only: excerpts of the tracebacks S0
    found outside handlers.
  - S2b, which closes S2's gaps, is proposed in `D29_DESIGN.md` §5. It is
    not authorised, and its steps are not in this file yet.

**What it writes:** only `C:\Fuzion\H11Diag` and the package
`C:\Fuzion\h11-diag.zip`. In particular:

- **Results folders:** S0 opens log files for reading only. Each folder's
  fingerprint is taken before and after, and compared.
- **SDKs:** S2 reads `FuzionSDK-si-2b` and the stock SDK copy, and writes
  nothing inside them. The tool fingerprints each SDK (every file and
  folder: path, size, time, attributes) before and after, and reports
  `SDK unchanged: yes` or `NO`. It refuses an output folder inside the
  SDK, and it switches off Python's `__pycache__` writing before Armory
  is imported.
- **Blender profile:** S2 starts Goo Engine the way the test suite does:
  `-b --factory-startup`, with a new Blender profile inside each case's
  folder. Your own Goo Engine and Armory preferences are not read or
  changed.
- **Projects:** no `.blend` file is opened or saved; the scene exists only
  in memory.
- **Goo Engine's folder:** the procedure writes nothing there. Goo Engine
  itself behaves as on every start, as in the test suite's runs.
- **Temporary files:** each S2 case gives Goo Engine its own `TEMP`
  folder inside the case's folder. Blender's temporary files, and its
  crash log if it crashes, stay in `C:\Fuzion\H11Diag`.

**Resources and stopping (S2):**

- **One process at a time:** each case is one Goo Engine process, started
  only after the previous one has ended.
- **Memory cap:** Windows has no address-space limit like Linux's, so the
  tool puts each case's process in a Windows *Job Object* that caps its
  committed memory at 8 GB (`--mem-gb`). The same Job Object ends the
  process at the time limit and suppresses Windows' crash dialog, so a
  crash ends the case instead of waiting for a click. The tool records
  each case's peak memory. On Linux, the S1 cases peaked at 238–263 MB.
- **Time limit:** 300 s per case (120 s in the sweep).
- **The tool stops by itself** after the first case that crashes, reaches
  the time limit, comes within 10 % of the memory cap, cannot run, or
  changes the SDK. It then prints `STOPPED after <case>: <reason>` and
  writes what it has so far.
- **Not tested on Windows:** the Job Object code was checked here only
  for its data layout; it cannot run on Linux. §3.2 runs two cases first
  to prove it works on your machine.

**Which PowerShell:** use PowerShell 7 (`pwsh`); you use 7.7.1. The
blocks were tested here with PowerShell 7.4 against a mock folder layout
only, with a stand-in for Goo Engine that has no Goo script. **Windows PowerShell 5.1
is untested.** If a block fails or prints something other than what the
step says, stop and send me the message; do not work around it.

A line that ends in a backtick (`` ` ``) continues on the next line; copy
each block whole.

## 0. Before you start

- Close Goo Engine and any Krom window.
- For S2, close other programs that use a lot of memory.
- No power or GPU settings matter here: nothing is timed against a
  threshold.

Set these variables. `$Goo` and `$Stock` are the ones you used in the
gate 2b R2 run:

```powershell
$Repo  = "C:\Fuzion\Project"
$Goo   = "D:\path\to\goo-engine\blender.exe"   # your Goo Engine 4.4.3
$Sdk   = "C:\Fuzion\FuzionSDK-si-2b"           # the accepted gate 2b SDK (only read)
$Stock = "C:\Fuzion\TestResults\stock-sdk"     # the stock SDK copy from earlier runs (only read)
$Diag  = "C:\Fuzion\H11Diag"                   # NEW: everything this procedure writes
$Zip   = "C:\Fuzion\h11-diag.zip"              # NEW: the package you send back
Set-Location $Repo
```

```powershell
Test-Path $Goo; Test-Path "$Sdk\armory.py"; Test-Path "$Stock\armory.py"; Test-Path $Diag; Test-Path $Zip
```

This must print `True`, `True`, `True`, `False`, `False`. If one of the
last two prints `True`, choose another name for it. Do not delete an
existing folder to make room.

## 1. Update the Fuzion checkout

I give you the `main` commit to use in the chat: one for S0, and a later
one with the S2 safeguards. Then:

```powershell
git -C $Repo status --short
```

This must print nothing. If it lists files you changed, keep them with
`git -C $Repo stash` first.

```powershell
git -C $Repo fetch origin
```
```powershell
git -C $Repo checkout main
```
```powershell
git -C $Repo pull --ff-only origin main
```
```powershell
git -C $Repo log -1 --format=%H
```

This must print the commit I gave you.

```powershell
Test-Path "$Repo\tools\investigations\h11_log_scan.py"; Test-Path "$Repo\tools\investigations\h11_handler_loop.py"
```

Both must print `True`.

```powershell
py tools\investigations\h11_log_scan.py --self-test
```

This must print eight lines, each starting with `ok`.

## 2. S0: scan your existing results (read only)

This scans every `C:\Fuzion\TestResults*` folder: gate 2a's, gate 2b's,
C20's, Toon's and the earlier ones.

```powershell
New-Item -ItemType Directory "$Diag\s0" | Out-Null
$Folders = Get-ChildItem C:\Fuzion -Directory -Filter "TestResults*" | Sort-Object Name
$Folders.Name
```

It lists the folders that will be scanned. If one you expected is
missing, tell me its name with the results.

```powershell
function Get-Fingerprint($Path) {
    $f = Get-ChildItem $Path -Recurse -File -Force
    $newest = ($f | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $f.Count, ($f | Measure-Object Length -Sum).Sum, $newest
}
$Rows = foreach ($f in $Folders) {
    $before = Get-Fingerprint $f.FullName
    py tools\investigations\h11_log_scan.py --root $f.FullName --out "$Diag\s0\$($f.Name).json" |
        Out-File -Encoding utf8 "$Diag\s0\$($f.Name).md"
    $after = Get-Fingerprint $f.FullName
    [pscustomobject]@{ Folder = $f.Name; Unchanged = ($before -eq $after); Fingerprint = $after }
}
$Rows | Export-Csv -NoTypeInformation "$Diag\s0\fingerprints.csv"
$Rows | Format-Table -AutoSize | Out-String -Width 200
```

- **Time:** each fingerprint can take a minute on a large results folder.
- **Check:** every row must show `Unchanged` as `True`. If one shows
  `False`, stop and send me `$Diag\s0\fingerprints.csv`.

```powershell
foreach ($f in $Folders) { "== $($f.Name)"; Get-Content "$Diag\s0\$($f.Name).md" }
```

It prints one table per folder. Each row is a kind of log:

- `fuzion_sdk`, `stock_sdk` and `previous_sdk` export logs, and
  `goo_render` logs;
- split by whether the phase is a light-group scene.

**What the columns would show if H11 is what `H11_RESULTS.md` suggests:**

- **Stock and group-free logs:** `Logs with H11` above 0 in `stock_sdk`
  rows and in rows with `Light-group scene: no` as well (P1).
- **Goo renders:** `Logs with H11` 0 in `goo_render` rows (P2). Those
  processes run Goo without Armory and change lights.
- **Other errors:** `Unknown`, `Unattributed` and
  `Tracebacks outside handlers` 0 everywhere. Any other number is a
  Python error that is not H11, and I will look at it first.

Send the results as in §5. You can do S0 now and S2 later; the package
step takes whatever exists.

### 2.1 S0b: the tracebacks outside handlers (read only)

Your S0 found tracebacks outside handler blocks in 9 phases, under all
three SDKs (`H11_RESULTS.md` §10.6). Their exception lines were cut off,
so they are not classified yet. This block prints the 46 lines around
each of them from your gate 2b R2 results (27 logs). It uses the line
numbers that S0 recorded in `$Diag\s0\TestResults-si-2b-r2.json`.

- **Read only:** it only reads files, and it fingerprints the results
  folder before and after.
- **When:** run it whenever convenient; it does not depend on S2b.
- **Tested:** with PowerShell 7.4 on a mock folder here, not on Windows.

```powershell
function Get-Fingerprint($Path) {
    $f = Get-ChildItem $Path -Recurse -File -Force
    $newest = ($f | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $f.Count, ($f | Measure-Object Length -Sum).Sum, $newest
}
New-Item -ItemType Directory -Force "$Diag\s0b" | Out-Null
$Source = "C:\Fuzion\TestResults-si-2b-r2"
$Report = Get-Content -Raw "$Diag\s0\TestResults-si-2b-r2.json" | ConvertFrom-Json
$Hits = @($Report.logs | Where-Object { $_.tracebacks_outside_handlers })
$Before = Get-Fingerprint $Source
$Out = foreach ($h in $Hits) {
    $text = @(Get-Content -LiteralPath $h.path)
    foreach ($t in $h.tracebacks_outside_handlers) {
        $first = [Math]::Max(1, $t.line - 5)
        $last = [Math]::Min($text.Count, $t.line + 40)
        "== $($h.path.Substring($Source.Length + 1)), lines $first-$last"
        for ($i = $first; $i -le $last; $i++) { '{0,6}: {1}' -f $i, $text[$i - 1] }
    }
}
$Out | ForEach-Object { ([string]$_).Replace($env:USERPROFILE, '%USERPROFILE%').Replace($env:USERNAME, '%USERNAME%') } |
    Out-File -Encoding utf8 "$Diag\s0b\excerpts.txt"
$After = Get-Fingerprint $Source
"Logs with tracebacks outside handlers: $($Hits.Count)   Results folder unchanged: $($Before -eq $After)"
```

- **Expected output:** `Logs with tracebacks outside handlers: 27   Results folder unchanged: True`.
  If the folder is not unchanged, stop and tell me.
- **Before you send it:** open `$Diag\s0b\excerpts.txt` and check it
  for anything private. Your user name and profile folder are already
  replaced. Then attach the file as it is; it does not need a package.

## 3. S2: your Goo Engine with Armory's handler

Run one block at a time and compare what it prints with what the step
says. If anything differs, stop and send me the output; do not work
around it. To interrupt a run, press Ctrl+C once: the Job Object ends the
Goo Engine process with it.

Each run ends with its exit code: `0` complete, `2` stopped by a safeguard
(`STOPPED after …`), `1` the SDK changed.

### 3.1 Before

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

```powershell
$os = Get-CimInstance Win32_OperatingSystem
"{0:N1} GB free of {1:N1} GB" -f ($os.FreePhysicalMemory / 1MB), ($os.TotalVisibleMemorySize / 1MB)
```

- **Free memory:** it should show at least 8 GB free, one case's cap. If
  it shows less, close programs and run it again.
- **Expected use:** a case should need far less. The S1 cases peaked at
  about 250 MB on Linux; Goo Engine's own figure is measured in §3.2.

### 3.2 First, two cases (checks the safeguards on your machine)

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Sdk --out "$Diag\s2-check" --cases G0_armory_alone G1_goo_alone; "exit code: $LASTEXITCODE"
```

It must print, for each of the two cases:

- `exit 0`;
- `peak memory <number> MB`, not `peak memory not measured`.

Then a table, `SDK unchanged: yes` and `exit code: 0`, with no `STOPPED`
line.

- **Goo's handler:** `G1_goo_alone` ending with `exit 0` also shows that
  the tool found Goo's handler; otherwise it stops with
  `case names Goo Engine's handler, but this Blender has none`.
- **If the memory cap fails:** it shows as `STOPPED after …: the case
  could not be started` with a Windows error. Send me the output. Do not
  run again with `--mem-gb 0`.

### 3.3 All cases, with the gate 2b SDK

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Sdk --out "$Diag\s2-si2b"; "exit code: $LASTEXITCODE"
```

- **What it runs:** 16 cases, G0 to G6, listed in the tool. Expect a few
  seconds per case.
- **What it prints:** two lines per case, then a table,
  `SDK unchanged: yes` and `exit code: 0`.

### 3.4 The same cases with the stock SDK

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Stock --out "$Diag\s2-stock"; "exit code: $LASTEXITCODE"
```

This is the test of P1: stock Armory, no Fuzion code and no test suite.
It prints the same kind of output as §3.3.

### 3.5 Where the deepest failure lands (stock SDK)

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Stock --out "$Diag\s2-sweep" `
    --cases G2_goo_armory_raw G2_goo_armory_groups --recursion-limits 990:1009 --timeout 120; "exit code: $LASTEXITCODE"
```

- **What it runs:** 40 short processes. Each sets Python's recursion
  limit to one value between 990 and 1009.
- **Why:** that moves where the innermost failure lands, the way a change
  made from a different place in a program would.
- **Stopping:** a crash at one of these limits is a result in itself.
  The tool stops there and keeps the crash log, if Blender wrote one.

### 3.6 After

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

It must print `SDK copy intact: YES`. The stock copy has no such tool:
the S2 tool fingerprints it before and after every case.

```powershell
foreach ($set in "s2-check", "s2-si2b", "s2-stock", "s2-sweep") { "== $set"; Get-Content "$Diag\$set\summary.md" }
```

Each table ends with `SDK unchanged: yes` and has no `STOPPED` line.

**What I will read from S2** (you need not interpret it):

| Case | If the hypothesis holds |
|---|---|
| `G0_armory_alone`, `G0_armory_alone_groups` | Max nesting 1, no errors: Armory's handler alone does not loop |
| `G1_goo_alone`, `G1_goo_alone_groups` | Max nesting 1, no errors (P2) |
| `G2_goo_armory*` | Max nesting in the hundreds. The errors in stderr resemble your export logs. With both SDKs, and also in the scene without groups (P1). `G2` is the order a normal session has: the tool records that Armory's registration appends its handler after the ones present at start, Goo's included. |
| `G3_armory_then_goo` | Max nesting 1 (P3) |
| `G4_goo_armory_dg` | Max nesting 1, Armory cache reset (P5a) |
| `G5_goo_armory_guard` | Max nesting 2, no errors, Armory cache **not** reset (P5b) |
| `G6_*_observe` | Which updates each level still lists |
| All | The *Stored values wrong* column (E4), the same after one small render (`after render`), `arm_cached reset` (E5), `Later error printed` (E2), the time (E6) and the peak memory |

### 3.7 The stand-in variants on Goo

The `standin` cases of S1 are not run here. S2 uses Goo's own handler,
which is what S1 stood in for.

## 4. S3: interactive check (optional; not now)

This step exists only if S2 leaves a question open: for example, whether
an ordinary editing session hits H11.

- **What it would be:** start Goo Engine (not in background) from a
  PowerShell window that sets an isolated profile for that window only.
  Enable Armory from `FuzionSDK-si-2b` in that profile, change a
  material's colour with the system console open, and repeat with Armory
  disabled.
- **What it would record:** only what the console shows.
- **When you get the steps:** I will send them only if needed, after S2.

## 5. Package and send

```powershell
$Pack = Join-Path $env:TEMP "h11-diag"
Test-Path $Pack
```

This must print `False`. If it prints `True`, use another name, for
example `"h11-diag-2"`.

```powershell
New-Item -ItemType Directory $Pack | Out-Null
if (Test-Path "$Diag\s0") { Copy-Item "$Diag\s0" $Pack -Recurse }
foreach ($set in "s2-check", "s2-si2b", "s2-stock", "s2-sweep") {
    $src = Join-Path $Diag $set
    if (-not (Test-Path $src)) { continue }
    $dst = Join-Path $Pack $set
    New-Item -ItemType Directory $dst | Out-Null
    Copy-Item (Join-Path $src "summary.json"), (Join-Path $src "summary.md") $dst
    Get-ChildItem $src -Directory | ForEach-Object {
        $c = Join-Path $dst $_.Name
        New-Item -ItemType Directory $c | Out-Null
        Get-ChildItem $_.FullName -File | Where-Object { $_.Extension -in ".json", ".txt" } |
            Copy-Item -Destination $c
    }
}
$Tools = "$Repo\tools\investigations\h11_handler_loop.py", "$Repo\tools\investigations\h11_log_scan.py"
@(
    "commit: $(git -C $Repo log -1 --format=%H)"
    "tools changed since the commit: $(git -C $Repo status --porcelain -- tools/investigations)"
    "powershell: $($PSVersionTable.PSVersion)"
    "goo engine: $Goo"
    Get-FileHash $Tools -Algorithm SHA256 | ForEach-Object { "sha256 $($_.Hash.ToLower()) $(Split-Path $_.Path -Leaf)" }
) | Out-File -Encoding utf8 "$Pack\manifest.txt"
Compress-Archive -Path "$Pack\*" -DestinationPath $Zip
"{0:N0} bytes" -f (Get-Item $Zip).Length
```

**What the package holds:**

- **S0:** the scan reports and the fingerprints.
- **S2, for each case:** its `result.json`, `stdout.txt` and `stderr.txt`
  unchanged, and Blender's crash log as `crash_*.txt` if it wrote one.
- **Each set:** its `summary.json` (with the tool's commit and SHA-256)
  and `summary.md`.
- **`manifest.txt`:** the commit, whether the tools differ from it, the
  PowerShell version, and the SHA-256 of both tools.
- **Left out:** the cases' throw-away Blender profiles and `TEMP` folders,
  and the copy of `armory.py` that Armory's registration needs. They stay
  in `C:\Fuzion\H11Diag`.

**Paths:** the JSON files contain the paths of your Goo Engine, SDK and
results folders. When I archive anything, a user name in a path is
replaced with `%USERPROFILE%`.

Upload `C:\Fuzion\h11-diag.zip`, and say which steps you ran.

**Keeping things:** keep `C:\Fuzion\H11Diag` until I have read the
package. It may be removed afterwards; nothing else depends on it.

## 6. Regenerating S1 here

For reference only, not for your machine. These are the Linux commands
that produced `H11_RESULTS.md` §3. The isolated-mode runs used the same
commands with `--blender` and a small launcher that runs the `bpy` Python
with `-I`, as Blender runs its own Python:

```bash
python3 tools/investigations/h11_handler_loop.py --python <bpy python> --sdk <stock SDK copy> --out <new folder>
```
```bash
python3 tools/investigations/h11_handler_loop.py --python <bpy python> --sdk <stock SDK copy> --out <new folder> --cases A_standin_armory A_standin_armory_mesh_material A_standin_armory_raw --recursion-limits 990:1009 --timeout 120
```
