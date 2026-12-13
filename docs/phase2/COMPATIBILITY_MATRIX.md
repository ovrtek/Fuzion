# Fuzion Engine — compatibility matrix (revised after Phase 2 and the Windows test run)

This revision replaces the planning matrix in the Phase 1 report (§7). It covers:

- every Goo Engine 4.4.3 NPR feature found in the source inventory (Phase 1 §5)
- the Armory compatibility issues C1–C11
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
| **R** (runtime) | Running inside a Krom build of the game (`--compile --run` with the probe). |
| **P** (parity) | Compared with a Goo Engine 4.4.3 render of the same scene (`tools/parity`). |
| **S** (skinned) | Also verified on an animated, skinned mesh. |

Blender builds used for E and G in Phase 2:

- `bpy` 4.4.0 and 4.5.17 (Python modules from PyPI)
- Goo Engine's own node GLSL, read from its source tag at commit `745be86`

**No Goo Engine binary was available** (see `STATUS.md`).

## A. Engine foundation and gameplay (must not regress)

| System | Status | E | G | R | Evidence / notes |
|---|---|---|---|---|---|
| Armory export stage on Blender/Goo 4.4 | **Implemented (export)** | ✅ | — | — | Exports succeed on both SDKs, in every phase, on 4.4.0 and 4.5.17. Outputs are byte-identical to stock Armory, except for the C2 fix. |
| Armory player UI (play/stop panel) on 4.4 | **Implemented** (C1 fixed) | ✅ | — | ⏳ GUI | The headless draw check passes. Confirming it visually in Goo's UI needs your machine. |
| Haxe traits (bundled `SimpleRotateObject`) | Export-verified | ✅ | — | ⏳ | Exported with its trait. The probe check `traits_keyboard` is ready. |
| Logic nodes (On Init, Print, Keyboard, Mouse, Gamepad, Spawn, Apply Impulse, Translate Object, Play Action, Set Scene) | Export-verified | ✅ | — | ⏳ | The generated `AV_Gameplay.hx` has the expected nodes and values. The probe checks those paths at runtime. |
| Keyboard, mouse and gamepad input | Export-verified | ✅ | — | ⏳ | The probe injects input through Iron's own listeners. Physical devices need a manual check. |
| Character movement | Export-verified | ✅ | — | ⏳ | W held → Translate Object on `AV_Rig` (probe check `character_movement`). The AV TEST character controller itself is not yet in the test scene. |
| Rigid-body physics and collision | Export-verified | ✅ | — | ⏳ | Physics world and rigid bodies exported. Probe checks `physics_fall` and `logic_gamepad_impulse`. |
| Object animation | Export-verified | ✅ | — | ⏳ | Probe check `object_animation`. |
| Skeletal animation and skinning | Export-verified | ✅ | — | ⏳ | Bone actions bake with their authored angles (C2 fixed). Probe check `skeletal_animation`. |
| Slotted actions (Blender 4.4+) | **Implemented (export)** (C2 fixed) | ✅ | — | ⏳ | Shared action authored on another rig: baked peak −0.9 rad, as authored. Stock bakes 0.0. |
| Object spawning and removal | Export-verified (spawning) | ✅ | — | ⏳ | Probe check `logic_keyboard_spawn`. Removal is not yet tested. |
| Scene transitions | Export-verified | ✅ | — | ⏳ | Level2 is exported with its own camera. The probe reports from Level2. |
| Runtime audio | Export-only | ✅ | — | ⏳ | A speaker with a sound is exported. No playback check yet. |
| Enemy AI and navigation | **Not covered yet** | ⏳ | — | ⏳ | Not in the test scene. To be added with navmesh and agents once the runtime baseline runs (STATUS §9). |
| UI and HUD (Zui / Armory2D canvas) | **Not covered yet** | ⏳ | — | ⏳ | Not in the test scene. To be added, same condition. |
| Krom desktop build (D4) | **Compiles on Windows; start-up fix pending rerun** | — | — | ⏳ | Your Windows run (13 Dec 2026) compiled all six game builds (stock and Fuzion, Direct3D 11). Both stock and Fuzion builds then crashed at start-up with C10. The fix (patch 0004) is verified with Iron's own loaders. The Krom run must be repeated (`WINDOWS_RETEST.md`). |
| Binary scene data (Armory's default) | Export-verified | ✅ | — | ⏳ | New `gameplay_binary` phase: the same gameplay scene with "Binary Scene Data" on. Fuzion's Iron loads every `.arm` file correctly. |
| JSON scene data ("Binary Scene Data" off) | **Fixed in Fuzion (C10)** | ✅ | — | ⏳ | Stock Iron cannot load it in Krom or HTML5 (C10). Patched Iron loads it, verified. |
| HTML5 build | Not tested | ⏳ | — | ⏳ | Secondary (D4). The harness accepts `--target html5`. |
| Frame-time measurement | Ready, not run | — | — | ⏳ | The probe records mean, p50, p95 and max frame times. `run_tests.py` compares stock with Fuzion. |

## B. Armory compatibility issues found in Phase 1

| ID | Issue | Status | Verification |
|---|---|---|---|
| C1 | Wrong icon name breaks the play/stop panel on 4.4 | **Fixed**: patch 0001 | Reproduced on stock 4.4.0 (`SEQUENCE_COLOR_01` not found) and fixed in Fuzion. Not applicable on 4.5. E ✅, GUI ⏳ |
| C2 | Actions bake from the wrong slot, giving frozen poses (4.4, 4.5) | **Fixed**: patch 0002 | Reproduced on stock 4.4.0 and 4.5.17 and fixed in Fuzion. Only that action file changes. E ✅, R ⏳ |
| C3 | Goo's restored EEVEE Legacy settings are ignored | Not implemented | Phase 5 settings mapping |
| C4 | All 13 Goo nodes rejected | **Partially implemented** | Extension point (patch 0003) plus 1 of 13 nodes (Twirl) |
| C5 | Armory chmods SDK binaries and fails if any is missing | Not changed | The harness disables the chmod in its own process. Change Armory only if it causes problems on a complete SDK. |
| C6 | Stale library paths `iron` and `lib/zui` | **Harmless** (`iron`); `lib/zui` unverified | Armory's khafile adds `<SDK>/iron`, which does not exist in 26.02. Iron is bundled in `armory/Sources/iron`. khamake only adds a nonexistent classpath; your Windows compile succeeded with it. `sdk.iron_source_compiled` now checks where Iron comes from. |
| C7 | bpy 4.4.0 Diffuse BSDF type name | Not applicable to Goo | — |
| C8 | One shadowed sun in Armory, many in Goo | Not implemented | Documented. Optional in Phase 5. |
| C9 | Colour management differs | **Partially implemented** | Parity scenes use Standard view transform with tonemap Off. The Standard → Off mapping is not yet automatic in the exporter. AgX is not implemented. |
| C10 | JSON scene data crashes Krom and HTML5: `irradianceParsed.irradiance.getFloat32 is not a function` | **Fixed: patch 0004**; Krom confirmation pending | Found by your Windows run, on stock and Fuzion alike. Cause: `Json.parse` gives plain arrays where Iron expects Kha typed arrays. Every typed field fails, not only irradiance. Still present in upstream `main`. Reproduced and fixed by running Iron's own loaders compiled from each SDK. Stock stays XFAIL. See `RUNTIME_FAILURE_ANALYSIS.md`. E ✅, R ⏳ |
| C11 | Test harness on Windows: empty Krom log (Kinc's `WriteConsoleW`), `stderr.txt` written into SDK copies, timeouts hiding exceptions | **Fixed in the harness** | Krom runs in a per-phase `krom-cwd`. The probe writes its own log. Exceptions are reported. Tested with a stand-in Krom; real Windows run pending. |

Other findings:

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
| **Twirl** (`TWIRL`) | **Partially implemented** | ✅* | ✅ | ⏳ | ⏳ | ⏳ | Krom runtime capture; Goo render comparison; export of a real Goo node instance (*E used a stand-in node with the same sockets, routed to the same parser) | 0.1 (done early as the architecture test) | Exact: 512×512 pixels identical to Goo's own node GLSL on the same GPU |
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
