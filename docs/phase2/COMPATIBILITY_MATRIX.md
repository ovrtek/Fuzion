# Fuzion Engine — compatibility matrix (revised after Phase 2 and the Windows test runs)

This revision replaces the planning matrix in the Phase 1 report (§7). It covers:

- every Goo Engine 4.4.3 NPR feature found in the source inventory (Phase 1 §5)
- the Armory compatibility issues C1–C13, and the harness defects H1 and H2
- the gameplay systems that must keep working

**No feature has been dropped.** Anything not yet built stays listed as *Not
implemented*, with its planned phase.

## Legend

**Status**

| Status | Meaning |
|---|---|
| **Implemented** | Code complete *and* verified in the running Krom game, with visual parity measured against a Goo Engine render where that applies. |
| **Partially implemented** | Some Fuzion code exists. The row says what is missing, including missing verification. |
| **Not implemented** | No Fuzion code yet. The row gives the planned phase. |
| **Technically blocked** | Cannot be reproduced exactly in a real-time Armory runtime with any known approach. The row gives the closest achievable approximation. Needs your acceptance as a documented limitation. |

**Verification levels.** Each level is recorded separately; ✅ means done, ⏳ pending, — not applicable.

| Level | What it checks |
|---|---|
| **E** (export) | Armory's exporter accepts the scene and generates GLSL, data and Haxe without errors. Automated (`tools/tests/run_tests.py`). |
| **G** (GLSL executed) | The generated shaders were compiled and drawn on a GPU and compared with a reference image. In Phase 2 this ran on Mesa llvmpipe, a software OpenGL 4.5 driver (`tools/tests/glsl_exec_check.py`). This tests the shader code, not the game runtime. |
| **H** (headless) | The compiled game (`krom.js`) run under Node.js with a stand-in Krom (`--headless`, `tools/tests/headless_krom`). Scene loading, traits, logic nodes, injected input, physics, animation, the scene switch and file loading run for real; graphics and audio calls are only counted, so no image is checked. |
| **R** (runtime) | Running inside a Krom build of the game (`--compile --run` with the probe). |
| **P** (parity) | Compared with a Goo Engine 4.4.3 render of the same scene (`tools/parity`). |
| **S** (skinned) | Also verified on an animated, skinned mesh. |

Blender builds used for E and G in Phase 2:

- `bpy` 4.4.0 and 4.5.17 (Python modules from PyPI)
- Goo Engine's own node GLSL, read from its source tag at commit `745be86`

**No Goo Engine binary was available** (see `STATUS.md`).

## A. Engine foundation and gameplay (must not regress)

| System | Status | E | G | H | R | Evidence / notes |
|---|---|---|---|---|---|---|
| Armory export stage on Blender/Goo 4.4 | **Implemented (export)** | ✅ | — | — | — | Exports succeed on both SDKs, in every phase, on 4.4.0, 4.5.17 and Goo 4.4.3. Every referenced file is written. Outputs are byte-identical to stock Armory, except for the C2 and C12 fixes. |
| Armory player UI (play/stop panel) on 4.4 | **Implemented** (C1 fixed) | ✅ | — | — | ⏳ GUI | The headless draw check passes, on your Goo 4.4.3 too. Confirming it visually in Goo's UI needs your machine. |
| Haxe traits (bundled `SimpleRotateObject`) | Verified headless | ✅ | — | ✅ | ⏳ | Probe check `traits_keyboard` passes in the compiled game. |
| Logic nodes (On Init, Print, Keyboard, Mouse, Gamepad, Spawn, Apply Impulse, Translate Object, Play Action, Set Scene) | Verified headless | ✅ | — | ✅ | ⏳ | Every logic-node path the probe drives passes in the compiled game. |
| Keyboard, mouse and gamepad input | Verified headless (injected) | ✅ | — | ✅ | ⏳ | The probe injects input through Iron's own listeners. Physical devices need a manual check. |
| Character movement | Verified headless | ✅ | — | ✅ | ⏳ | W held → Translate Object on `AV_Rig` (probe check `character_movement`). The AV TEST character controller itself is not yet in the test scene. |
| Rigid-body physics and collision | Verified headless | ✅ | — | ✅ | ⏳ | `physics_fall` (from the authored height) and `logic_gamepad_impulse` pass. Needed C12 for correct start positions. |
| Object animation | Verified headless | ✅ | — | ✅ | ⏳ | Probe check `object_animation`. |
| Skeletal animation and skinning | Verified headless | ✅ | — | ✅ | ⏳ | Bone actions bake with their authored angles (C2 fixed). Probe check `skeletal_animation`. |
| Slotted actions (Blender 4.4+) | **Implemented (export)** (C2 fixed) | ✅ | — | ✅ | ⏳ | Shared action authored on another rig: baked peak −0.9 rad, as authored. Stock bakes 0.0. |
| Object placement next to animated rigs | **Fixed in Fuzion (C12)** | ✅ | — | ✅ | ⏳ | Stock exports objects after an animated armature at its last baked frame. Patch 0005. |
| Object spawning and removal | Verified headless (spawning) | ✅ | — | ✅ | ⏳ | Probe check `logic_keyboard_spawn`. Removal is not yet tested. |
| Scene transitions | Verified headless | ✅ | — | ✅ | ⏳ | N → Set Scene: the probe instance in Level2 reports. |
| Runtime audio | Export-only | ✅ | — | — | ⏳ | A speaker with a sound is exported and loaded. No playback check yet. |
| Enemy AI and navigation | **Not covered yet** | ⏳ | — | ⏳ | ⏳ | Not in the test scene. To be added with navmesh and agents once the Krom baseline runs (STATUS §9). |
| UI and HUD (Zui / Armory2D canvas) | **Not covered yet** | ⏳ | — | ⏳ | ⏳ | Not in the test scene. To be added, same condition. |
| Krom desktop build (D4) | **Starts and draws in Krom on Windows; gameplay checks in Krom pending** | — | — | ✅ | ⏳ | Your first run crashed on C10, your second hung on the harness defect H1. In your third run every Fuzion build started with no script exception and the gameplay builds captured a non-black frame; the runs then ended early, most likely from the probe defect H2. Fixed; every Fuzion build starts, draws and passes every check headless (`RUNTIME_ANALYSIS_ROUND4.md`). |
| Binary scene data (Armory's default) | Verified headless | ✅ | — | ✅ | ⏳ | `gameplay_binary`: every check passes on Fuzion; stock passes too, except physics (C12). |
| JSON scene data ("Binary Scene Data" off) | **Fixed in Fuzion (C10)** | ✅ | — | ✅ | ⏳ | Stock Iron cannot load it in Krom or HTML5 (C10); the stock headless runs crash with it. Fuzion's start and pass. |
| HTML5 build | Not tested | ⏳ | — | — | ⏳ | Secondary (D4). The harness accepts `--target html5`. |
| Frame-time measurement | Ready; measured once on Windows (Twirl: mean 16.64 ms, vsync-limited) | — | — | — | ⏳ | The probe records mean, p50, p95 and max frame times. `run_tests.py` compares stock with Fuzion. |

## B. Armory compatibility issues found in Phase 1

| ID | Issue | Status | Verification |
|---|---|---|---|
| C1 | Wrong icon name breaks the play/stop panel on 4.4 | **Fixed**: patch 0001 | Reproduced on stock 4.4.0 (`SEQUENCE_COLOR_01` not found) and fixed in Fuzion. Not applicable on 4.5. E ✅, GUI ⏳ |
| C2 | Actions bake from the wrong slot, giving frozen poses (4.4, 4.5) | **Fixed**: patch 0002 | Reproduced on stock 4.4.0 and 4.5.17 and fixed in Fuzion. Only that action file changes. E ✅, H ✅, R ⏳ |
| C3 | Goo's restored EEVEE Legacy settings are ignored | Not implemented | Phase 5 settings mapping |
| C4 | All 13 Goo nodes rejected | **Partially implemented** | Extension point (patch 0003) plus 1 of 13 nodes (Twirl) |
| C5 | Armory chmods SDK binaries and fails if any is missing | Not changed | The harness disables the chmod in its own process. Change Armory only if it causes problems on a complete SDK. |
| C6 | Stale library paths `iron` and `lib/zui` | **Harmless** (`iron`); `lib/zui` unverified | Armory's khafile adds `<SDK>/iron`, which does not exist in 26.02. Iron is bundled in `armory/Sources/iron`. khamake only adds a nonexistent classpath; your Windows compile succeeded with it. `sdk.iron_source_compiled` now checks where Iron comes from. |
| C7 | bpy 4.4.0 Diffuse BSDF type name | Not applicable to Goo | — |
| C8 | One shadowed sun in Armory, many in Goo | Not implemented | Documented. Optional in Phase 5. |
| C9 | Colour management differs | **Partially implemented** | Parity scenes use Standard view transform with tonemap Off. The Standard → Off mapping is not yet automatic in the exporter. AgX is not implemented. |
| C10 | JSON scene data crashes Krom and HTML5: `irradianceParsed.irradiance.getFloat32 is not a function` | **Fixed: patch 0004**; Krom confirmation pending | Found by your Windows run, on stock and Fuzion alike. Cause: `Json.parse` gives plain arrays where Iron expects Kha typed arrays. Every typed field fails, not only irradiance. Still present in upstream `main`. Reproduced and fixed by running Iron's own loaders compiled from each SDK. Stock stays XFAIL. See `RUNTIME_FAILURE_ANALYSIS.md`. E ✅, H ✅, R ⏳ |
| C11 | Test harness on Windows: empty Krom log (Kinc's `WriteConsoleW`), `stderr.txt` written into SDK copies, timeouts hiding exceptions | **Fixed in the harness** | Krom runs in a per-phase `krom-cwd`. The probe writes everything the game logs to its own log. Exceptions are reported. Your second run used it: no `stderr.txt` in the SDK copies. |
| C12 | Objects exported after an animated armature are written at its last baked frame (rigid bodies, animated or constrained objects start in the wrong place) | **Fixed: patch 0005**; Krom confirmation pending | Found through your second run. `write_bone_matrices()` steps the scene frame; stock restores it only after the whole scene. Test scene: a box authored at z = 4 is exported at z = 0.94 by stock and at 4 by Fuzion. Reproduced and fixed in every gameplay phase, on 4.4.0 and 4.5.17; affects AV TEST on the original SDK. Stock physics check stays XFAIL. See `RUNTIME_ANALYSIS_ROUND3.md` §4. E ✅, H ✅, R ⏳ |
| C13 | *(Stock Kha/Kinc, Direct3D 11.)* `kha.Image.getPixels()` on a render target allocates `width × 4` bytes per row, but Kinc's Direct3D 11 read copies the driver's padded `RowPitch` per row. When the driver pads, the copy overruns the buffer and corrupts Krom's heap; Krom crashes later with no script exception. Affects the stock logic nodes Get Image Color, Write Image and Draw To Image. | **Identified; not fixed in the SDK**; confirmation on your GPU pending | Found through your third run (see H2). Traced in the Kha, armorcore and Kinc sources Kha pins; reproduced under the headless runner's Direct3D 11 model. OpenGL builds are not affected. Your next run measures your GPU's row size. Fix options (Kha patch 0006 recommended) in `RUNTIME_ANALYSIS_ROUND4.md` §5. |
| H1 | *(Harness defect, not Armory.)* The test harness exported without Armory's build guard, so Armory's shader-cache invalidation deleted the exported material shader data and world shaders. Games hung while loading; the Twirl game drew nothing. | **Fixed in the harness** | Armory's own Play, Build and Publish set the guard, so AV TEST was not affected. New checks: every referenced file exists after export; headless runs report missing files and whether the render path draws. See `RUNTIME_ANALYSIS_ROUND3.md` §2–3. |
| H2 | *(Probe defect, not Armory.)* Round 3 added a read-back self-test to the test probe that read a 4×4 render target with `getPixels()`, which triggers C13 (a 960-byte overrun with 256-byte rows). Krom then died without a script exception: the gameplay runs before the mouse step, the Twirl and stock binary runs before writing the capture. | **Fixed in the probe and harness**; confirmation pending | The probe now reads render targets into buffers with room for any padding, measures Krom's row size, and writes a progress file. The harness decodes Krom's exit code, lists every probe check with how far the run got, and has a new step that fails unless Krom quit by itself. The headless runner models Direct3D 11's padded rows. See `RUNTIME_ANALYSIS_ROUND4.md`. |

Other findings:

- **Goo render vs analytic (Windows, 20.58% of pixels over threshold).**
  Blender's render dithering. Measured: dither 1.0 reproduces the numbers,
  dither 0 matches exactly. The reference render now sets dither 0
  (`RUNTIME_ANALYSIS_ROUND3.md` §5).
- **Iron's first frame after loading** has a time delta equal to the whole
  loading time, so physics catches up in one go (stock behaviour, not
  changed). The probe allows for it.

- **`env_World.jpg` byte differences** between stock and Fuzion builds (Windows run).
  - Cause: Blender writes the `.blend` path, the date and render timings into
    every rendered JPEG as comments.
  - The image data is identical.
  - The regression test now allows only those per-run fields to differ, and
    still requires every other byte to be identical (`RUNTIME_FAILURE_ANALYSIS.md` §5).
- **Haxe 4.3.3** compiles `ArmPack.readMap` into a double read that corrupts
  binary decoding. The SDK's pinned Haxe and Haxe 4.2.5 are correct. This
  matters for any future Haxe upgrade (not authorised).

- Armory's stock `tex_checker` applies its edge epsilon differently from Blender's (`(co + 1e-6) * scale` instead of `(co * scale + 1e-6) * 0.999999`). The result differs only when a coordinate lies within about 1e-5 of a cell edge. No pixel differed in the 512×512 parity scene. Not a Fuzion change; noted for exact-parity work.

## C. Goo Engine NPR features

### C.1 Shader nodes (13)

| Node | Status | E | G | R | P | S | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|---|---|---|---|---|
| **Twirl** (`TWIRL`) | **Partially implemented** | ✅ | ✅ | ⏳ | ⏳ | ⏳ | Krom runtime capture and its comparison with the analytic image and the Goo render. Done: export of the real Goo 4.4.3 node on your machine (here a stand-in node with the same sockets); the compiled game starts and draws headless. Your second run's black capture was H1 (missing world shaders), not Twirl. | 0.1 (done early as the architecture test) | Exact: 512×512 pixels identical to Goo's own node GLSL on the same GPU |
| Hex Grid Texture (`TEX_HEXAGON`) | Not implemented | | | | | | Port; match Blender's hash functions | 0.3 | Exact if hashes match |
| Water Ripples (`WATER_RIPPLES`) | Not implemented | | | | | | Port; map animated Time to a runtime uniform | 0.3 | Exact maths; animation mapping needed |
| SDF Primitive (`SDF_PRIMITIVE`) | Not implemented | | | | | | Port from the MIT originals (44 primitives) | 0.3 | Exact |
| SDF Operator (`SDF_OP`) | Not implemented | | | | | | Port from the MIT originals (about 33 operations) | 0.3 | Exact |
| SDF Vector Operator (`SDF_VECTOR_OP`) | Not implemented | | | | | | Port from the MIT originals (about 23 operations) | 0.3 | Exact |
| SDF Noise (`SDF_NOISE`) | Not implemented | | | | | | Port | 0.3 | Exact if hashes match |
| OKLab Color Ramp (`OKLAB_COLOR_RAMP`) | Not implemented | | | | | | GLSL for few stops; 1-D texture for many | 0.3 | Exact for computed stops; texture sampling within 1/256 |
| Shader Info (`SHADERINFO`) | Not implemented | | | | | | Lit-node infrastructure (D1), forward pass | 0.2 | Approximate: Armory's light units, falloff and shadow filtering differ from EEVEE Legacy |
| Light Info (`LIGHT_INFO`) | Not implemented | | | | | | Bind to runtime light data | 0.2 | Exact for constant lights |
| Screenspace Info (`SCREENSPACEINFO`) | Not implemented | | | | | | Depth copy and scene-colour copy | 0.3 | Close; draw order must match |
| Set Depth (`SET_DEPTH`) | Not implemented | | | | | | `gl_FragDepth` in mesh and shadow contexts; check krafix → HLSL | 0.3 | Exact |
| Curvature (`CURVATURE`) | Not implemented | | | | | | Port sampling over the depth copy | 0.3 | Approximate: Goo jitters per TAA sample and accumulates; Armory renders single frames |

### C.2 Lighting and shading features

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Lit-node infrastructure (lighting results inside the node graph, D1) | Not implemented | GLSL light-loop library; forward sub-pass in deferred projects | 0.2 | — |
| Shader to RGB | Not implemented | Evaluate the BSDF with the light loop | 0.2 | Approximate (Armory's BRDF differs) |
| Half-Lambert (Shader Info output) | Not implemented | Inside the light loop | 0.2 | Exact maths |
| Custom toon lighting (Shader Info / Shader to RGB → ramp) | Not implemented | Follows from the two rows above, plus colour ramps (stock ramps already export) | 0.2 | Depends on the light-loop match |
| Cast shadows and self-shadows as separate outputs | Not implemented | Shader Info outputs; Shadow ID | 0.2 | Approximate filtering (PCF vs Goo soft shadows) |
| Shadow ID filtering (Check Self Shadowing) | Not implemented | ID layer in the shadow-map pass; 4-tap compare | 0.2 | Close; atlas layout and bias differ |
| Light Groups (lighting mask) | Not implemented | Export the packed bits; per-light uniform | 0.2 | Exact |
| Light Groups (shadow mask) | Not implemented | Same data; gate shadow lookups | 0.2 | Exact |
| Per-node light groups | Not implemented | Constants in the generated GLSL | 0.2 | Exact |
| Ambient lighting (Shader Info output) | Not implemented | Irradiance spherical harmonics | 0.2 | Approximate (probe resolution) |
| Area lights in Shader Info | Not implemented | Include in the light loop | 0.2 | Approximate |
| Toon BSDF (falls back to Diffuse in Goo) | Not implemented | Map to Diffuse | 0.2 | Exact (same fallback) |
| Multiple shadowed suns | Not implemented | Optional second cascaded sun | 0.4 | Limited by Armory's single-sun design (C8) |

### C.3 Depth and screen space

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Scene depth sampling | Not implemented | Screenspace Info | 0.3 | Close |
| Scene colour sampling | Not implemented | Screenspace Info, refraction copy | 0.3 | Close |
| Depth-based effects (soft intersections, fog, edges) | Not implemented | Built from the two rows above | 0.3 | Close |
| Programmable depth (Set Depth) | Not implemented | See C.1 | 0.3 | Exact |

### C.4 Transparency, masking, outlines and compositing

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Blend modes Opaque, Clip, Blend; alpha threshold | Not implemented | Map to `arm_blending` and `arm_discard` | 0.4 | Exact for Opaque, Clip, Blend |
| Blend mode Hashed | Not implemented | Clip plus dither | 0.4 | Approximate: needs EEVEE's temporal accumulation |
| `shadow_method`, `show_transparent_back` | Not implemented | Map to `arm_cast_shadow` and cull mode | 0.4 | Exact |
| Screen refraction | Not implemented | Enable the refraction parser; map settings | 0.4 | Close |
| Holdout and custom holdout | Not implemented | Write alpha 0 and colour 0; define composition | 0.4 | Close |
| Material-specific masking (mask IDs for outlines and effects) | Not implemented | Per-material mask ID target | 0.4 | — |
| Outlines: inverted hull (D5) | Not implemented | Fuzion outline option generating a `next_pass` shell, including skinned meshes | 0.4 (may move earlier) | Exact for a modelled hull |
| Outlines: screen-space edges (D5) | Not implemented | Post pass on depth and normals with mask IDs | 0.4 | Approximate (Goo users build these in material graphs) |
| Line Art / Freestyle lines | **Technically blocked (exact)** | Approximations: bake Line Art to meshes at export (static geometry only), or runtime silhouette and crease extraction. Both are large. | 0.4 (investigate) | Blender computes these lines offline from the whole scene's geometry; a game cannot reproduce that exactly per frame |
| Grease Pencil objects in game | Not implemented | Investigate converting strokes to mesh ribbons at export | 0.4 (investigate) | Approximate |
| Bloom (restored EEVEE settings) | Not implemented | Map `eevee.bloom_*` to Armory bloom (C3) | 0.4 | Approximate (different kernel) |
| Ambient Occlusion node and GTAO | Not implemented | Map to Armory SSAO | 0.4 | Approximate |
| Render passes (bloom pass, AOVs, cryptomatte) and the compositor | **Technically blocked (as offline passes)** | Reproduce chosen effects as Armory post-process passes instead | 0.4 (document) | Blender's compositor runs after rendering on finished passes; Armory has no runtime compositor graph |
| Colour management: Standard | Partially implemented | Automatic Standard → tonemap Off mapping in the exporter | 0.1–0.4 | Exact |
| Colour management: Filmic, AgX, looks | Not implemented | LUT or new operator | 0.4 | Close with a LUT |

### C.5 Engine-level Goo features

| Feature | Status | Notes |
|---|---|---|
| Restored EEVEE Legacy settings (scene, light and material) | Not implemented | Settings mapping (C3), phases 0.2–0.4 |
| Colour-band OKLab interpolation (stock Color Ramp) | Not implemented | Phase 0.3 |
| Goo authoring tweaks (texture modifier random UV, auto-close strokes, Geometry Nodes camera override, constraint invert) | Not applicable at runtime | These are evaluated in Blender before export; the exporter sees their results |

## D. Stock-node gaps relevant to NPR (unchanged from Phase 1 §8)

Shader to RGB, Toon BSDF, Float Curve, White Noise, AO (colour), Refraction BSDF,
Metallic BSDF, Gabor, legacy MixRGB: all **Not implemented**, phases 0.2–0.4.

The coverage regression test confirms Fuzion supports every node stock Armory
supports. On 4.4.0: 66 accepted, 2 accepted with warnings, 26 unsupported.

## E. Cross-cutting

| Requirement | Status | Notes |
|---|---|---|
| Skinned and animated meshes with NPR materials | Not implemented | Every lit-node and depth feature needs a skinned test variant (S column) |
| Animated node inputs (keyframes or drivers on node sockets) | Not implemented | Needed for Water Ripples Time and similar; phase 0.3 |
| Forward NPR pass in deferred projects (D1) | Not implemented | Phase 0.2 |
| Direct support for Goo materials (no manual shader recreation) | **Architecture in place** | The extension point routes Goo node types to Fuzion parsers. Twirl is the first. |
