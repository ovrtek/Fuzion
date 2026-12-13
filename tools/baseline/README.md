# Fuzion baseline harness (Phase 1)

A headless check that the ArmorySDK-2026-2 add-on registers and exports correctly in a given Blender or Goo Engine build. It runs three phases:

| Phase | What it builds and checks |
|---|---|
| `gameplay_forward` | Test scene, forward renderer, with: camera; sun, point and spot lights; skinned two-bone rig with an active action, an NLA action and an action shared from another rig; rigid bodies; an animated crate; a speaker; a logic-node tree using keyboard, mouse, gamepad, spawn, impulse, play action and set scene; a Haxe trait; a second scene. |
| `gameplay_deferred` | The same scene with the deferred renderer. |
| `materials` | One plane per shader-node type found in the build, Goo Engine nodes included. Records whether Armory translates each one. |

Each phase runs Armory's Python export stage (`make.export_data`) and inspects the output:

- scene JSON, traits and logic nodes
- baked actions (does every track actually move?)
- generated GLSL
- `khafile.js`
- Armory warnings and errors per material

It does **not** run khamake, Haxe, krafix or Krom. See "Compile and run check" below.

## Safety

- The SDK is only read. `armory.py` is copied into an isolated add-on folder under `--out`.
- Blender's user config, scripts, datafiles and extensions folders are redirected to `--out/_isolated_profile/<phase>` (`BLENDER_USER_*`), and Blender starts with `--factory-startup`. Your Goo Engine preferences and add-ons are not touched.
- Armory's start-up routine that chmods SDK binaries to 0777 is disabled inside the harness process.

Even so, point `--sdk` at a **copy** of ArmorySDK-2026-2.

## Run it

### Linux or macOS

```bash
tools/baseline/run_baseline.sh --blender "/path/to/goo-engine/blender" --sdk "/path/to/ArmorySDK-2026-2-copy" --out ./baseline-goo443
```

On macOS the binary is inside the app bundle, e.g. `/Applications/Goo Engine.app/Contents/MacOS/Blender`.

Leave out `--skip-world-probes` on a real install. That flag turns off world irradiance/radiance probe generation (Cycles + kraffiti + cmft), which was only needed in an environment without those tools.

### Windows (PowerShell)

The launcher is a bash script. Either run it from Git Bash, or run each phase directly:

```powershell
$repo = "C:\path\to\Fuzion"; $sdk = "C:\path\to\ArmorySDK-2026-2-copy"; $out = "C:\path\to\baseline-goo443"
foreach ($phase in "gameplay_forward","gameplay_deferred","materials") {
  $iso = "$out\_isolated_profile\$phase"
  foreach ($d in "config","scripts","datafiles","extensions") { New-Item -ItemType Directory -Force "$iso\$d" | Out-Null }
  $env:BLENDER_USER_CONFIG="$iso\config"; $env:BLENDER_USER_SCRIPTS="$iso\scripts"
  $env:BLENDER_USER_DATAFILES="$iso\datafiles"; $env:BLENDER_USER_EXTENSIONS="$iso\extensions"
  & "C:\path\to\goo-engine\blender.exe" -b --factory-startup --python-exit-code 1 --python "$repo\tools\baseline\fuzion_baseline.py" -- --sdk $sdk --out $out --phase $phase *> "$out\$phase.log"
}
python "$repo\tools\baseline\summarize_baseline.py" $out
```

The Windows path has not been tested yet.

## Read the results

Open `<out>/summary.md`. On a Goo Engine 4.4.3 build, check these points:

| What to check | Where | Expected |
|---|---|---|
| Correct build | Each phase's `Blender:` line | `4.4.3 … (Goo Engine nodes present: True)` |
| Steps | `PASS` lines | All four PASS. A FAIL line shows the error; an export failure also appends its traceback. |
| Icon issue C1 | `Icon literals missing` | `SEQUENCE_COLOR_01` is listed on 4.4.x. |
| Shared-action issue C2 | `Baked action …AV_Shared_Dodge` | `0/2 tracks move` until C2 is fixed. `AV_Idle` and `AV_Attack` should show `1/2` (the Arm bone moves). |
| Goo nodes | Node-coverage table, `Goo-only` column | Each Goo node should be listed. Today they are expected to be `unsupported`. |

Per-phase raw data is in `<out>/<phase>/report.json`. The exported project (`.blend`, `build_*/`, generated shaders) is in `<out>/<phase>/project/`.

The Phase 1 results from this harness (bpy 4.4.0 and 4.5.17) are in `docs/phase1/baseline-results/`.

## Compile and run check (manual, not automated yet)

The harness stops after Armory's Python export stage. To confirm compilation and runtime on your installation:

1. Open `<out>/gameplay_forward/project/fuzion_baseline.blend` in Goo Engine with the SDK copy set in Armory's preferences.
2. Press Armory **Play** (Krom). Record any khamake, Haxe or shader compile errors from the console.
3. In the running game, check:
   - the logic-node print on init
   - keyboard, mouse and gamepad input
   - spawn and impulse
   - the crate's physics and rotation
   - the rig animation
   - the scene switch
4. Repeat with `gameplay_deferred`, then with the AV TEST project.

Automating this (a Krom run with frame capture and timing) is planned for Phase 2.

## Files

| File | Purpose |
|---|---|
| `run_baseline.sh` | Launcher: isolated profile per phase, logs, summary. |
| `fuzion_baseline.py` | The harness. Runs as a script inside Blender (`blender -b --python … -- args`) or with a Python that has the `bpy` module (`python fuzion_baseline.py args`). |
| `summarize_baseline.py` | Writes `summary.md` from the per-phase reports. |
