# H11 diagnostics on Windows (S0, S2, optional S3)

**What this is:** the Windows part of the H11 investigation
(`H11_DIAGNOSTIC_PLAN.md`; S0 and S1 results in `H11_RESULTS.md`). It
fixes nothing and builds nothing.

- **S0 (§2):** a read-only scan of the logs in your existing results
  folders. You can run it whenever you like.
- **S2 (§3):** runs your Goo Engine 4.4.3 with Armory's handler on a
  disposable in-memory scene. **Run it only after you have reviewed S1
  and told me to go ahead.**
- **S3:** interactive, and optional. Its steps will follow only if S2
  leaves a question open (§4).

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

**Which PowerShell:** use PowerShell 7 (`pwsh`). The blocks were tested
here with PowerShell 7.4 against a mock folder layout only, with a
stand-in for Goo Engine that has no Goo script. **Windows PowerShell 5.1
is untested.** If a block fails or prints something other than what the
step says, stop and send me the message; do not work around it.

A line that ends in a backtick (`` ` ``) continues on the next line; copy
each block whole.

## 0. Before you start

- Close Goo Engine and any Krom window.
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

Merge the H11 commit into `main` on GitHub as before (with your approval).
Then:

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

## 3. S2: your Goo Engine with Armory's handler (only after the S1 review)

### 3.1 Before

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

### 3.2 The cases, with the gate 2b SDK

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Sdk --out "$Diag\s2-si2b"
```

- **What it runs:** 14 cases, each in its own Goo Engine process (cases
  G1 to G6, listed in the tool). Expect a few seconds per case.
- **What it prints:** one line per case, then a table, then
  `SDK unchanged: yes`.
- **Time limit:** a case that runs over 300 s is stopped and shows
  `timeout`.
- **If it fails:** if it ends with `SDK unchanged: NO` or with a Python
  error, stop and send me the output.

### 3.3 The same cases with the stock SDK

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Stock --out "$Diag\s2-stock"
```

This is the test of P1: stock Armory, and no Fuzion code at all.

### 3.4 Where the deepest failure lands (stock SDK)

```powershell
py tools\investigations\h11_handler_loop.py --blender $Goo --sdk $Stock --out "$Diag\s2-sweep" `
    --cases G2_goo_armory_raw G2_goo_armory_groups --recursion-limits 990:1009 --timeout 120
```

This runs 40 short processes. Each sets Python's recursion limit to one
value between 990 and 1009. That moves where the innermost failure lands,
the way a change made from a different place in a program would.

### 3.5 After

```powershell
py tools\sdk\make_fuzion_sdk.py --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

```powershell
Get-Content "$Diag\s2-si2b\summary.md"; Get-Content "$Diag\s2-stock\summary.md"
```

Each table ends with `SDK unchanged: yes`.

**What I will read from S2** (you need not interpret it):

| Case | If the hypothesis holds |
|---|---|
| `G1_goo_alone`, `G1_goo_alone_groups` | Max nesting 1, no errors (P2) |
| `G2_goo_armory*` | Max nesting in the hundreds. The errors in stderr resemble your export logs. With both SDKs, and also in the scene without groups (P1). |
| `G3_armory_then_goo` | Max nesting 1 (P3) |
| `G4_goo_armory_dg` | Max nesting 1, Armory cache reset (P5a) |
| `G5_goo_armory_guard` | Max nesting 2, no errors, Armory cache **not** reset (P5b) |
| `G6_*_observe` | Which updates each level still lists |
| All | The *Stored values wrong* column (E4), the same after one small render (`after render`), `arm_cached reset` (E5), `Later error printed` (E2), and the time (E6) |

### 3.6 The stand-in variants on Goo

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
foreach ($set in "s2-si2b", "s2-stock", "s2-sweep") {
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
Compress-Archive -Path "$Pack\*" -DestinationPath $Zip
"{0:N0} bytes" -f (Get-Item $Zip).Length
```

**What the package holds:** for each case, its `result.json`, `stdout.txt`
and `stderr.txt`. It leaves out the cases' throw-away Blender profiles,
and the copy of `armory.py` that Armory's registration needs.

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
