# Windows: view the Shader Info gate 2a R2 scenes in Krom (manual record for gate 2a closure)

Gate 2a's automated Windows validation (R2) is accepted; its formal closure
waits for a record of what the live Krom windows show (`M2_STATUS.md`
§16.12). These steps let you look at the Shader Info scenes that R2 already
built, and write down what you see.

**Nothing is rebuilt and no test result is changed:**

- No export, no compile, no test run. The only program started is
  `Krom.exe` from `C:\Fuzion\FuzionSDK-si-2a-r2`.
- The built games in `C:\Fuzion\TestResults-si-2a-r2` are only **read**:
  each one is copied into a new folder, `C:\Fuzion\KromView-si-2a-r2`, and
  Krom runs the copy. Everything Krom writes (`stderr.txt`, the probe's
  captures and logs) goes into that new folder.
- Your notes go into one new file, `C:\Fuzion\krom-notes-si-2a-r2.txt`.
- Steps 1 and 5 fingerprint the results folder and check the SDK before and
  after, so you can see that nothing there changed.
- Your Goo Engine, your original ArmorySDK and the other SDK folders are not
  touched.

**Why the R2 run itself was hard to watch.** In the automated run, each
Shader Info window applies its light states a few frames apart and closes
after about 1.5 seconds. My R2 procedure wrongly said the lights change
"every few seconds". Here, each copy gets an extra states file that holds
every state for a number of **frames** (`$HoldFrames`, 300 by default). The
hold counts frames, not seconds, so how long you see each state depends on
the frame rate Krom runs at: 300 frames are 5 seconds at 60 frames per
second, and less on a faster display. If the states pass too quickly, set
`$HoldFrames` higher and `$View` to a new folder name (for example
`C:\Fuzion\KromView-si-2a-r2-b`), then repeat from step 2.
That file exists only in the copy. Nothing else about the
game changes; the test probe still applies exactly the states the automated
run checked.

**Please write only what you see in the windows.** The automated captures
are already recorded; the notes are the one thing they cannot provide.

Time: about 10 minutes. Disk: about 0.5 GB for the copies.

**Tested here (Linux), not on Windows:**

- The PowerShell blocks below ran in PowerShell 7.4 against a mock copy of
  the results folder layout, with a stand-in for `Krom.exe`. Checked: the
  copies, the extra states file (identical to the original except
  `settle_frames`), the Krom arguments, the notes template, and the
  unchanged fingerprint.
- The real compiled `lit_s2r_info_forward` game from a local run ran under
  the headless stand-in for Krom with the extra states file. It loaded it,
  recorded all five states and quit by itself after 1,647 frames (27
  seconds of game time).
- Not tested: real Krom on Windows, and Windows PowerShell 5.1.

**Which PowerShell.** The blocks were tested with PowerShell 7.4 (here, on
Linux). Use PowerShell 7 (`pwsh`) if you have it. **Windows PowerShell 5.1
is untested**: if you use it and a block fails or prints something other
than what the step expects, stop and send me the message; do not work
around it. A line that ends in a backtick (`` ` ``) continues on the next
line; copy each block whole.

## 0. Set the variables

Close Goo Engine and any Krom window first.

```powershell
$Repo  = "C:\Fuzion\Project"
$Work  = "C:\Fuzion\TestResults-si-2a-r2"        # R2 results (only read)
$Sdk   = "C:\Fuzion\FuzionSDK-si-2a-r2"          # R2 SDK (only Krom.exe is started)
$View  = "C:\Fuzion\KromView-si-2a-r2"           # NEW: copies of the games, and Krom's output
$Notes = "C:\Fuzion\krom-notes-si-2a-r2.txt"     # NEW: your notes
$Results = (Get-ChildItem $Work -Directory -Filter "goo-*" | Select-Object -First 1).FullName
$Krom  = Join-Path $Sdk "Krom\Krom.exe"
$HoldFrames = 300                                # frames each light state is held
$Results
```

The last line should print `C:\Fuzion\TestResults-si-2a-r2\goo-4.4.3-Goo-Engine`.

```powershell
Test-Path $View; Test-Path $Notes; Test-Path $Krom
```

This must print `False`, `False`, `True`. If one of the first two prints
`True`, choose another name for it; do not delete anything to make room.

## 1. Record the state before viewing

```powershell
function Get-Fingerprint($Path) {
    $f = Get-ChildItem $Path -Recurse -File -Force
    $newest = ($f | Sort-Object LastWriteTimeUtc | Select-Object -Last 1).LastWriteTimeUtc
    "{0} files, {1} bytes, newest {2:o}" -f $f.Count, ($f | Measure-Object Length -Sum).Sum, $newest
}
$Before = Get-Fingerprint $Work
$Before
```

This takes up to a minute. Keep the PowerShell window open: step 5
compares against `$Before`.

```powershell
py "$Repo\tools\sdk\make_fuzion_sdk.py" --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

## 2. Copy the built games

```powershell
$Scenes = @(
    "lit_s2r_info_forward", "lit_s2r_info_deferred",
    "lit_s2r_infospot_forward", "lit_s2r_infowindow_forward",
    "lit_s2r_infodim_forward", "lit_s2r_infomany_forward",
    "lit_s2r_inforig_forward", "lit_s2r_infoenv_forward"
)
New-Item -ItemType Directory $View | Out-Null
foreach ($s in $Scenes) {
    $src = "$Results\fuzion\$s\project\build_fuzion_baseline\debug"
    $dst = Join-Path $View $s
    New-Item -ItemType Directory $dst, "$dst\cwd" | Out-Null
    Copy-Item "$src\krom" "$dst\krom" -Recurse
    Copy-Item "$src\krom-resources" "$dst\krom-resources" -Recurse
    $text = [IO.File]::ReadAllText("$dst\krom\fuzion_states.json")
    $text = $text -replace '"settle_frames":\s*\d+', "`"settle_frames`": $HoldFrames"
    [IO.File]::WriteAllText("$dst\krom\fuzion_states_view.json", $text)
}
(Select-String -Path "$View\*\krom\fuzion_states_view.json" -SimpleMatch -Pattern "`"settle_frames`": $HoldFrames,").Count
```

The last line must print `8`. If a `Copy-Item` reports a missing folder,
stop and send me the message.

Create the notes file with one heading per scene, and open it:

```powershell
$Header = @("Krom viewing notes, Shader Info gate 2a R2 (FuzionSDK-si-2a-r2)",
    "Only what was seen in the live Krom windows.", "Date:", "PowerShell version: $($PSVersionTable.PSVersion)",
    "Display refresh rate, if known:", "Hold: $HoldFrames frames; roughly how many seconds each state stayed on screen:", "")
$Header + ($Scenes | ForEach-Object { "$($_):"; "" }) + @("Anything else (error dialogs, stderr.txt, windows that closed early):", "") |
    Set-Content -Path $Notes -Encoding UTF8
notepad $Notes
```

## 3. What each window should show

Every scene is seen from straight above. Each window starts with the scene
as authored, then applies the listed states one after another, holding each
for `$HoldFrames` frames (about 5 seconds at 60 frames per second), and then
**closes by itself**. A state always starts
again from the authored scene.

| Scene | Layout | States after `authored` |
|---|---|---|
| `lit_s2r_info_forward`, `lit_s2r_info_deferred` | A ground split down the middle, with two rows of three balls and a smaller ball between the rows. **Left half: Cast Shadows**, white where lit with black shadows of the balls (mostly white is correct here). **Right half: Diffuse Shading**, warm grey with a softer bright patch. Top row: a ball with a dark-to-light gradient, a light grey ball, and a flat coloured disc (Ambient Lighting, no shading). Bottom row: two balls with a hard two-tone toon step, and one smooth coloured ball. Forward and deferred should look the same | `point_moved`, `spot_moved`, `point2_recoloured` (one light turns red-orange and brighter), `sun_turned`. Shadows and lit areas move with each state |
| `lit_s2r_infospot_forward` | The same layout, lit by a dimmed sun and a spot. On the Cast Shadows half, the area outside the spot's cone is mid-grey (about half), with a bright patch where the cone falls | `spot_moved_a`, `spot_turned`, `spot_recoloured` |
| `lit_s2r_infowindow_forward` | The same layout, lit by one point light with a custom distance and no shadows. The Cast Shadows half is black outside the light's reach and white inside it | `point_moved_a`, `point_moved_b`, `point_recoloured` |
| `lit_s2r_infodim_forward` | The same layout, lit by two dim point lights: a dimmer scene, with a mid-grey Cast Shadows half | `dim_moved`, `dim_recoloured` |
| `lit_s2r_infomany_forward` | One large grey ball on a ground lit by a ring of 16 coloured lights | `ring_moved`, `ring_recoloured` |
| `lit_s2r_inforig_forward` | The skinned test rig from M1, with two-tone toon shading | `pose_held` (the rig holds a fixed pose), `pose_held_point_moved`, `pose_held_sun_turned` |
| `lit_s2r_infoenv_forward` | The same layout as `lit_s2r_info`, under an image world: the flat Ambient Lighting disc takes its colour from the world | `point_moved` |

**What would be wrong:** a black or blank window; a window that closes
before its states have run; an error dialog; flickering, torn or missing
geometry; balls or ground halves that do not change at all between states
where a light moves; a `stderr.txt` after the run (step 4 prints it).

## 4. View the scenes

This runs the eight scenes one after another. After each window closes, it
prints Krom's exit code and any `stderr.txt`, then waits: write your notes
for that scene, then press Enter for the next one.

```powershell
foreach ($s in $Scenes) {
    $dst = Join-Path $View $s
    $states = (Get-Content "$dst\krom\fuzion_states_view.json" -Raw | ConvertFrom-Json).states |
        ForEach-Object { $_.name }
    Write-Host ""
    Write-Host "Scene $s; states in order: $($states -join ', ')"
    $KromArgs = @("`"$dst\krom`"", "`"$dst\krom-resources`"",
                  "`"--fuzion-capture=$dst\view.ppm`"", "--fuzion-states=fuzion_states_view.json")
    $p = Start-Process -FilePath $Krom -ArgumentList $KromArgs -WorkingDirectory "$dst\cwd" -Wait -PassThru
    Write-Host "Krom exit code: $($p.ExitCode)"
    if (Test-Path "$dst\cwd\stderr.txt") { Write-Host "stderr.txt:"; Get-Content "$dst\cwd\stderr.txt" }
    Read-Host "Write your notes for $s, then press Enter for the next scene"
}
```

**To look at one scene for longer** (optional): this starts it without the
test probe's arguments, as Armory's Play button would. The probe then does
nothing, the window shows the authored scene only (no states), and it stays
open **until you close it**.

```powershell
$s = "lit_s2r_info_forward"
$dst = Join-Path $View $s
Start-Process -FilePath $Krom -ArgumentList "`"$dst\krom`"", "`"$dst\krom-resources`"" -WorkingDirectory "$dst\cwd" -Wait
```

## 5. Confirm nothing changed

```powershell
$After = Get-Fingerprint $Work
"before: $Before"; "after:  $After"; "unchanged: $($Before -eq $After)"
```

This must end with `unchanged: True`.

```powershell
py "$Repo\tools\sdk\make_fuzion_sdk.py" --dest $Sdk --verify
```

It must print `SDK copy intact: YES`.

```powershell
Get-ChildItem $View -Recurse -Filter stderr.txt | Select-Object FullName, Length
```

This should print nothing. If it lists files, paste their contents into your
notes.

Add the three outputs of this step to the end of your notes, save the file,
and send me `C:\Fuzion\krom-notes-si-2a-r2.txt`. No zip is needed.

## 6. Afterwards

- Keep `C:\Fuzion\KromView-si-2a-r2` until I have read your notes. It holds
  only the copies and Krom's output from this viewing. When you no longer
  need it, remove that folder only: check the path printed by `$View`
  first, then run `Remove-Item $View -Recurse`. Never point a delete
  command at `$Work`, `$Sdk` or any other SDK folder.
- `FuzionSDK-si-2a` (run 1's failure baseline), `FuzionSDK-si-2a-r2` (the
  tested candidate), `FuzionSDK-c20-0016`, `FuzionSDK-toon-0015`,
  `FuzionSDK-c18` and `FuzionSDK-m2` all stay as they are.
- Gate 2a is closed only when you accept the notes. Gate 2b (D26) waits for
  that.
