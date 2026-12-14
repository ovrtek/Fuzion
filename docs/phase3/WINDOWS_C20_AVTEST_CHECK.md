# Windows: is AV TEST's camera exposed to C20? (read-only check)

You asked for AV TEST's actual camera Clip End and orientation, and whether
its configuration is exposed to stock defect C20 (Armory's World background
can miss part of the view: `C20_PROPOSAL.md` §1). AV TEST is on your machine
and is not reachable from the session that wrote this, so this check runs
there. It takes about a minute per `.blend` and **changes nothing in AV
TEST**:

- it copies the `.blend` into an output folder **outside** AV TEST's folder
  and opens only the copy, with the file's own scripts not run;
- it never saves anything; linked libraries with relative paths are pointed
  back at AV TEST's folder in memory only;
- it records the original's size, modification time and SHA-256 before and
  after, and stops with an error if any of them changed;
- Goo Engine starts with `--factory-startup`, so your preferences and
  add-ons (Armory included) are not loaded and not changed;
- the SDK copy is only read (Python writes no bytecode into it).

It is independent of the next Fuzion steps and of every SDK copy: no SDK is
built, and no test result folder is touched.

## 0. Variables

```powershell
$Repo   = "C:\Fuzion\Project"
$Goo    = "D:\path\to\goo-engine\blender.exe"   # your Goo Engine 4.4.3
$Stock  = "C:\Fuzion\TestResults\stock-sdk"     # a stock SDK copy (only read)
$AvTest = "D:\path\to\AV TEST\AVTest.blend"     # AV TEST's main .blend (only copied)
$Out    = "C:\Fuzion\c20-avtest-check"          # NEW folder, outside AV TEST's folder
```

## 1. Get the check script

The C18 retest is finished and archived, so your checkout can move to the
current `main` once you have merged `claude/gifted-franklin-lva7e6`:

```powershell
git -C $Repo status --short
```

If that prints nothing:

```powershell
git -C $Repo switch main
```

```powershell
git -C $Repo pull --ff-only
```

```powershell
Test-Path "$Repo\tools\investigations\c20_camera_check.py"
```

It must print `True`. If you would rather leave `C:\Fuzion\Project` where it
is, clone `main` into a separate folder instead and use that as `$Repo`:

```powershell
git clone --branch main https://github.com/ovrtek/Fuzion.git C:\Fuzion\Project-c20check
```

## 2. Run the check

Close AV TEST in Goo Engine first (not required for safety, but it avoids
checking an older saved state than the one on screen; the check reads the
file as saved).

```powershell
& $Goo --background --factory-startup --python "$Repo\tools\investigations\c20_camera_check.py" -- --blend $AvTest --sdk $Stock --out $Out
```

Messages about missing textures or unknown add-on properties are harmless:
the check reads cameras, worlds, materials and Armory's stored settings only.

If AV TEST has several `.blend` files with their own scenes or cameras (for
example one per level), run the check once per file, each with its own
output folder:

```powershell
& $Goo --background --factory-startup --python "$Repo\tools\investigations\c20_camera_check.py" -- --blend "D:\path\to\AV TEST\Level2.blend" --sdk $Stock --out "$Out\Level2"
```

## 3. Read the result

```powershell
Get-Content "$Out\C20_CAMERA_CHECK.md"
```

- The first line must say the original is **unchanged**; the run fails
  otherwise.
- **Armory render path:** the renderer and the background (World, Clear or
  Off). With Clear, C20 cannot occur.
- **Materials:** which Goo-specific nodes, Shader to RGB and Toon BSDF
  AV TEST uses. With no Goo-specific nodes, the approved C20 fix (patch
  0016) does not apply to AV TEST at all, and neither does Toon BSDF patch
  0015 (D18).
- **Per camera:** type, Clip Start and End, orthographic scale or focal
  length, where it looks (degrees below the horizon), parent, constraints,
  animation and traits, then the verdict:
  - *not susceptible*: the sky dome fills the whole view at every pitch;
  - *not at the authored pose, susceptible if the camera turns*: the pitch
    at which a camera controller would start to show C20;
  - *susceptible at the authored pose*: how much of the view the dome
    misses, and how much of that is not covered by geometry either
    (estimated from the objects as authored);
  - *no World* or *background Off*: the same symptom, not C20 itself.

## 4. Send back

- `$Out\C20_CAMERA_CHECK.md`
- `$Out\c20_camera_check.json`

Do **not** send `$Out\blend-copy\`: it is a copy of AV TEST. Delete it when
you are done if you do not want a second copy on disk:

```powershell
Remove-Item -Recurse "$Out\blend-copy"
```
