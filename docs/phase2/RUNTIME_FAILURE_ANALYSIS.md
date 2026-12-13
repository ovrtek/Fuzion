# Phase 2: Krom start-up failure (C10) and the other Windows findings

This analyses the Windows test run of 13 December 2026 (Fuzion commit
`c5245ed`, Goo Engine 4.4.3, ArmorySDK-2026-2): 35 passed, 28 failed,
8 skipped.

**Status**

- **Root cause found and fixed** in the Fuzion SDK by patch `0004`.
- **Verified here** by compiling Iron's own loading code from each SDK with
  Haxe and running it under Node.js:
  - The stock SDK gives exactly your exception.
  - The patched SDK loads every exported file correctly, from JSON and from
    binary data.
- **Not yet verified**: the Krom run on Windows. It needs your rerun
  (`WINDOWS_RETEST.md`). Until that passes, the runtime baseline is not
  confirmed and Phase 3 does not start.
- **Update after your second run:** the fix took effect (the Twirl build
  started without the crash), but the gameplay builds hung on a test-harness
  defect. That run, the harness fix and the new C12 fix are analysed in
  `RUNTIME_ANALYSIS_ROUND3.md`.

## 1. What each failure was

| Your result | Count | Cause | Status |
|---|---|---|---|
| `runtime.*.krom_run_game_started_probe_active` timed out | 6 | **C10**: Iron cannot read JSON scene data in Krom (§3). Stock and Fuzion share it. | Fixed in Fuzion (patch 0004). Stock keeps the defect as the reference (XFAIL, §7). |
| Runtime checks that depend on a started game (logic nodes, input, scene switch, capture, …) | 18 | Never ran, because the game never started. **These are not 18 separate defects.** | Will run after the fix |
| `regression.identical_output.*`, all on `env_World.jpg` | 4 | Blender writes the .blend path, date and render timings into every rendered JPEG as comments. The image itself is identical (§5). | Comparison rule made exact (§5) |
| Skipped: numpy not installed | 8 | The Python running `run_tests.py` had no numpy | Install it (§6) |

The Windows run also exposed three defects in the test harness. Without
fixing them, the runtime checks could not pass on Windows even after C10:

1. **No Krom console output on Windows.** Krom's console output never
   reaches a redirected file there. The "game started" check read that output,
   so it would have failed on Windows anyway (§4).
2. **`stderr.txt` written into the SDK copies.** Krom writes it to its
   working folder, and the harness ran Krom inside the SDK copy's `Krom`
   folder.
3. **Timeouts instead of errors.** After a script exception, Krom keeps a
   frozen black window open. The harness waited the full 120 s and reported a
   timeout instead of the exception.

## 2. Where `iron.data.Probe` comes from (Priority 1)

**There is no `Probe.hx`.**
- Haxe lets one module (file) declare several types.
- `class Probe` is a second class in the module `iron.data.WorldData`:

  ```
  <SDK>\armory\Sources\iron\data\WorldData.hx
      line 73    class Probe {
      line 111   function setIrradiance(done: Float32Array->Void) {
  ```

- The compiled name `iron_data_Probe` is the package (`iron.data`) plus the
  class name, not a file name.
- To find it on Windows:

  ```powershell
  Select-String -Path "C:\Fuzion\FuzionSDK\armory\Sources\iron\data\WorldData.hx" -Pattern "class Probe"
  ```

**Revision**
- armory_legacy tag `26.02`, commit `36cb9e3e`, the version ArmorySDK-2026-2
  ships.
- `sdk/BASE.json` pins the SHA-256 of both files the fix touches:
  - `WorldData.hx`: `6b14544c…`
  - `Data.hx`: `f1819507…`
- `make_fuzion_sdk.py` compares your installed SDK's files against these pins
  and reports any difference before patching.
- Upstream is still affected. armory_legacy `main` at `a93ddae`
  (2026-12-07, 174 commits after 26.02) has the same `WorldData.hx` and
  `Data.hx`.

**Iron is bundled inside Armory.**
- In 26.02, Iron is part of the Armory repository at `armory/Sources/iron`.
- Older SDKs had a separate top-level `iron` folder. That is why Armory's
  khafile still asks for one: `write_data.py`, lines 244–248, adds
  `<SDK>/armory` and `<SDK>/iron` as libraries.
- Neither line is written if the project has its own `Libraries\armory` or
  `Libraries\iron` folder. That folder then replaces the SDK's copy.
- `<SDK>/iron` does not exist in 26.02. khamake accepts the absolute path
  without checking it and only adds a classpath that does not exist, which is
  harmless.
- So Haxe compiles `iron.data.Probe` from `<SDK>\armory\Sources\iron\data\WorldData.hx`
  of the SDK that built the game. Nothing else on the machine is involved.
- Kha works the same way. Armory uses a `Kha` folder inside the project
  instead of `<SDK>\Kha` when there is one (`arm/utils.py`,
  `get_kha_path`). Iron and Kha then come from different places, possibly at
  revisions that do not match. The test projects have no such folder.

**The builds now record which Iron they compiled.**
- khamake writes the exact classpaths it gives Haxe to
  `<project>\build_<name>\debug\project-krom.hxml`.
- For every compiled phase, the harness now reads that file. The new test
  `sdk.iron_source_compiled.<side>` passes only if `iron\data\WorldData.hx`
  and `iron\data\Data.hx` come from exactly one place: that SDK's
  `armory\Sources`.
- For AV TEST or any other project, the same check is available read-only:

  ```powershell
  py tools\sdk\which_iron.py --build <project>\build_<name> --sdk <SDK>
  ```

  It also reports which Kha was compiled, and whether `krom.js` contains the
  Fuzion C10 loader.

**SDK construction does not drop source files.** `make_fuzion_sdk.py` copies
the whole SDK, compares file lists, sizes and modification times, and records
a manifest. Your run reported `sdk.fuzion_copy_intact_after_run` and
`sdk.original_unchanged` (14,180 files) as passing.

## 3. Root cause (C10)

1. **Iron declares numeric arrays as Kha typed arrays.**
   - In `SceneFormat.hx`: `irradiance`, object transforms, vertex and index
     buffers, animation tracks, colours, gravity and so on, 29 fields in all.
   - They are typed as `kha.arrays.Float32Array`, `Uint32Array` or
     `Int16Array`.
2. **On Krom and HTML5 these are not JavaScript arrays.**
   - Each is a Haxe `abstract` over `kha.arrays.ByteArray`, which is itself an
     abstract over a JavaScript `DataView`. See `Kha/Sources/kha/arrays/Float32Array.hx`
     and `Kha/Backends/Krom/kha/arrays/ByteArray.hx`.
   - So `a[i]` compiles to `a.getFloat32(i * 4, LITTLE_ENDIAN)`. That is the
     code you found in `krom.js`.
3. **Binary data works; JSON data does not.**
   - Binary scene data (`.arm`, ArmPack) is decoded by `ArmPack.decode`, which
     creates real Kha typed arrays.
   - JSON scene data is decoded by `Json.parse`, which creates plain arrays.
   - Iron assigns the result through `Dynamic`, so the compiler cannot catch
     the mismatch. At run time the first typed access throws
     `getFloat32 is not a function`.
4. **JSON appears only when "Binary Scene Data" is off.**
   - The setting is Render Properties → Armory Exporter → Data → Binary
     Scene Data (`arm_minimize`).
   - It is on by default. The test harness turned it off in the
     `gameplay_forward`, `gameplay_deferred`, `materials` and `npr_twirl`
     phases, so that the exported files were readable JSON.
   - **AV TEST with default settings uses binary data and is not affected
     by C10.**
5. **Irradiance is only where it shows up first.** The world loads before
   any object, so `Probe.setIrradiance` is the first typed access.
   - Compiled from the stock SDK and run on the files exported by the
     harness, Iron's loaders fail on 12 of 14 JSON files with the same family
     of errors.
   - These include `Mat4.fromFloat32Array` on every object transform, mesh
     vertex buffers and action tracks.
   - A fix limited to irradiance would only have moved the crash to the next
     typed field.

None of this touches the Goo Engine export or Fuzion's Twirl node. The stock
build fails identically, as you found.

## 4. The fix: `sdk/patches/0004-Load-JSON-scene-data-into-typed-arrays-Fuzion-C10.patch`

The patch changes 2 files: 97 lines added, 3 removed. It applies after
patches 0001–0003.

- **`Data.parseJsonSceneRaw(s)` (new)**
  - It calls `Json.parse`, then walks the parsed data.
  - It converts every field SceneFormat declares as a typed array into the
    same Kha typed array `ArmPack.decode` would have produced.
  - The `values` field depends on its parent: Int16 under `vertex_arrays`,
    Uint32 under `index_arrays`, otherwise Float32.
  - Strings are left alone: `TWorldData.irradiance` names a file.
  - A typed field that is not an array, or holds a non-number, throws an
    error that names the field.
  - The conversion is compiled only for JS targets (Krom, HTML5). Other
    targets behave exactly as upstream.
- **`Data.getSceneRaw`** uses it for JSON files. The ArmPack and LZ4 branches
  are unchanged.
- **`Probe.setIrradiance`**
  - It uses `parseJsonSceneRaw` for JSON and `ArmPack.decode` for `.arm`, as
    before.
  - It then requires 27 coefficients (3 SH bands × RGB). 28 is also accepted,
    as already-padded data.
  - It fills Iron's 28-float buffer exactly as upstream: coefficients 0–26,
    with slot 27 as zero padding for 16-byte alignment.
  - Any other count throws, for example: `Probe "World": irradiance data
    "env_World_irradiance.json" has 26 values, expected 27`. Before, a short
    binary file threw "Offset is outside the bounds of the DataView", and a
    missing array threw a TypeError.

The exported data is not modified, world lighting is not disabled, and
`krom.js` is not edited. The patch changes the Haxe source that is compiled
into `krom.js`.

**Keeping the field list correct.** The test
`c10.loader.rules_match_sceneformat` parses the SDK's own `SceneFormat.hx`.
It fails if a typed-array field is added there and missing from the patch, or
is given the wrong array kind. That was checked against both mistakes on
purpose.

## 5. `env_World.jpg` (Priority 6)

- **What the file is.** Armory renders the world into
  `compiled/Assets/envmaps/env_World.jpg` with Cycles
  (`write_probes.render_envmap`). Blender adds its stamp metadata to every
  JPEG it saves, as COM (comment) segments: `Blender:File:<.blend path>`,
  `Blender:Date`, `Blender:RenderTime`, `Blender:Memory` and the
  `cycles.<layer>.*_time` timings.
- **Why the bytes differ.** The stock and Fuzion test projects are in
  different folders and are rendered at different times. So the file bytes
  differ even when the image is the same.
- **Evidence.** The same world was rendered twice with Blender 4.4 from two
  project folders:
  - The files differed.
  - Everything outside the comment segments was byte-identical: headers,
    quantisation and Huffman tables, and the entropy-coded scan data, 102,664
    bytes. So the decoded pixels are identical.
  - The differing fields were `File`, `Date`, `RenderTime`,
    `cycles.ViewLayer.synchronization_time` and `cycles.ViewLayer.total_time`.
- **Verdict.** This is deterministic image output plus per-run metadata. It
  is not a lighting difference and not nondeterministic rendering.

**The rule now applied by `regression.identical_output.*`.** Byte identity is
still required for every exported file, with one documented exception. An
env-map JPEG may differ only if both of these hold:

1. Everything except its comment segments is byte-identical. This is
   stronger than comparing decoded pixels.
2. Every differing comment field is one of Blender's per-run stamp fields:
   `File`, `Date`, `RenderTime`, `Memory`, `PeakMemory`, `Hostname`, or
   `cycles.*_time`.

Any other difference fails, including a different camera, scene, frame or
sample count. The test detail lists the fields that differed.

The radiance maps (`env_World_radiance*.jpg`) are generated from this image
and passed byte-identity on your machine.

## 6. NumPy (Priority 7)

The 8 skipped tests import numpy in the Python that runs `run_tests.py`.
Installing numpy for that same interpreter enables them: `py -m pip install
numpy` and `py tools\tests\run_tests.py` both use the default `py`
interpreter. `moderngl` is optional; it enables the GLSL draw check. They need
nothing else.

## 7. How stock failures are treated

The stock copy is the unmodified reference. Fuzion's fixes are measured
against it, so it is expected to keep its known defects.

- **XFAIL (expected failure).** A stock result showing a documented stock
  defect is reported as XFAIL, not FAIL. It does not count as a failure and
  does not change the exit code.
  - Today this applies to C10 on the JSON phases: `gameplay_forward`,
    `gameplay_deferred` and `npr_twirl`.
  - It covers the stock runtime checks, when Krom's error text contains the
    C10 signature, and the stock Iron loader results.
- **Stock problems that are not documented still FAIL.** Every Fuzion result
  is a normal PASS or FAIL.
  - `RESULTS.md` gives separate counts: "Failures on the Fuzion SDK: N; on
    the stock reference: M".
  - C10 is accepted on Windows only if `c10.fixed.<phase>` passes for all
    three JSON phases.
- **The defect is checked on both sides.**
  - `c10.reproduced_on_stock.<phase>` is PASS when the stock build shows the
    crash.
  - `c10.krom_js_has_fix.stock` checks that the stock `krom.js` has no Fuzion
    loader.
- **Binary data is tested separately.** The new `gameplay_binary` phase runs
  the same gameplay scene with Armory's default binary data, on both SDKs.
  Stock is expected to start there. That separates "stock Armory works in its
  default configuration" from C10.

## 8. Tests added for C10 (Priority 3)

| Test | What it exercises |
|---|---|
| `c10.loader.irradiance.<case>` | **Iron's own `Probe`**, compiled from the SDK with Haxe and run under Node.js with Krom's `loadBlob`. It loads your 27 exported coefficients from JSON and ArmPack and checks every value (float32), the 28-float length and the zero padding. It also checks padded (28) data and invalid data: 26 values, a non-number, a missing array, and a short ArmPack file. Each invalid case must give the specific error. |
| `c10.loader.fuzion.scenes.<phase>` | Iron's `Data.getSceneRaw` on every exported scene, mesh, action and shader file of each phase. Every typed field must be a real typed array holding the file's values, and every object transform must load through `Mat4.fromFloat32Array`. |
| `c10.loader.stock.*`, `c10.reproduced_on_stock.loader` | The same tests on the stock SDK. They reproduce your exception text exactly, and show that stock ArmPack loading works. |
| `c10.loader.rules_match_sceneformat` | The patch's field table against the SDK's `SceneFormat.hx` |
| `runtime.fuzion.<phase>.no_script_exceptions` | Krom reported no script exception: `stderr.txt` on Windows, `Trace:` lines on Linux and macOS |
| `runtime.fuzion.<phase>.world_irradiance_equals_the_exported_sh_coefficients` | The probe reads `Scene.active.world.probe.irradiance` in the running game. It must hold 28 floats equal to the exported file's 27 coefficients, then 0. |
| `c10.krom_js_has_fix.*`, `c10.fixed.<phase>` | The compiled game contains the fix, and the JSON builds start without the C10 crash |
| `sdk.iron_source_compiled.<side>` | Haxe compiled Iron from that SDK's `armory/Sources` only (§2) |
| `unit.ArmPackReader.*`, `unit.PatchSeries.test_c10_*`, `unit.KromRunner.*`, `unit.EnvmapMetadata.*`, `unit.IronLoaderRules.*` | The Python ArmPack reader, the patch's scope and field kinds, the Krom runner (with a stand-in Krom that reproduces your frozen-window case), the env-map rule and the field-table parser |

**Results from this container** (no Goo binary, no GPU; Haxe 4.2.5, Node 22):

- Stock SDK, Iron loader:
  - JSON irradiance fails with `TypeError: irradianceParsed.irradiance.getFloat32 is not a function`.
  - ArmPack irradiance loads correctly.
  - 12 of 14 JSON scene files fail.
- Fuzion SDK, Iron loader:
  - All 7 irradiance cases pass.
  - All scene files of every phase load, JSON and binary, and values equal
    the files.
- Full suite, `docs/phase2/test-results/`:
  - Blender 4.4.0: 78 passed, 0 failed, 3 skipped, 3 XFAIL.
  - Blender 4.5.17: 75 passed, 0 failed, 6 skipped, 3 XFAIL.
  - The skips are the Krom run, the Krom capture and the Goo render, which
    need your machine, and C1 on 4.5, where it does not apply.

**Haxe version note.**
- The loader test compiles with the Haxe in your SDK
  (`Kha\Tools\windows_x64\haxe.exe`). That is a 2022 development build of
  Haxe pinned by Kha.
- Ubuntu's Haxe 4.3.3 is not usable for this test. It compiles
  `ArmPack.readMap`'s `Std.string(read(i))` so that `read(i)` runs twice,
  which corrupts binary decoding.
- Haxe 4.2.5 compiles it correctly and was used here.
- This matters for any future Haxe upgrade of the SDK (requirement 2: no
  upgrades without authorisation).

## 9. Harness changes for Windows (§1)

- **Krom's working folder.** Krom now runs in
  `<work>\<label>\<side>\<phase>\krom-cwd`, never in an SDK folder.
  - Its `stderr.txt` is kept per phase.
  - The old harness shared one `Krom\stderr.txt` per SDK copy, so each run
    overwrote it. Your `FuzionSDK\Krom\stderr.txt` was therefore from the
    last Fuzion run, `npr_twirl`, not `gameplay_forward`.
  - That probably explains why the stack trace's line 8191 did not match the
    `gameplay_forward` `krom.js` you inspected. Searching for the symbol, as
    you did, is the reliable method.
- **The probe writes its own log.** `FuzionProbe` copies every line
  containing `FUZION_PROBE` to `<probe.json>.log`. That includes its own lines
  and the logic nodes' Print output.
  - Kinc logs with `WriteConsoleW` on Windows (`kinc/log.h`), and
    `WriteConsole` writes nothing when output is redirected to a file.
  - This is why your PowerShell redirection produced an empty log, and why the
    old "game started" check could never pass on Windows.
- **Early stop on exceptions.** The runner stops Krom 10 s after a script
  exception, unless the probe has written its result. The reported detail is
  the first line of the exception, not "timeout".
- **Results folder name.** The results folder is named after the Blender
  build, so for your Goo binary it is `goo-4.4.3-Goo-Engine`. The earlier
  instructions said `goo-4.4.3`, which was wrong.

## 10. Acceptance status (your §16)

| Requirement | Status |
|---|---|
| Authoritative Iron source located | **Done**: §2 |
| Irradiance loading corrected | **Done in source; verified** with Iron's own code under Node.js. In Krom: pending your rerun. |
| ArmPack compatibility | **Verified** (loader and `gameplay_binary` export); in Krom: pending |
| Krom start-up without the irradiance exception | Pending your rerun: `c10.fixed.*`, `runtime.fuzion.*.no_script_exceptions` |
| Forward, deferred and Twirl scenes launch and run | Pending your rerun |
| `probe.json` and `capture.ppm` | Pending your rerun. The harness changes (§9) were exercised with a stand-in Krom. |
| Gameplay assertions | Pending your rerun. Not counted until they execute. |
| No unexplained Fuzion regressions | Here: 0 Fuzion failures on both Blender versions. On Windows: pending. |
| Original installation unchanged | Checked by `sdk.original_unchanged` on every run |
| Corrective patch reproducible from GitHub | **Done**: `sdk/patches/0004…`, applied by `make_fuzion_sdk.py`; checked by `sdk.fuzion_built_from_these_patches` |
| Documentation | **Done**: this file, `WINDOWS_RETEST.md`, `STATUS.md`, `COMPATIBILITY_MATRIX.md`, `PROVENANCE.md` |
