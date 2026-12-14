# Fuzion Engine — code provenance and licences

This file records where every piece of Fuzion code comes from and which
licence terms apply to it. It follows decision D3 from the Phase 1 review:
GPL-covered Goo Engine shader code is not copied into shaders that ship inside
games, and provenance is tracked.

This record is not legal advice. Keeping GPL code out of runtime shaders does
not by itself guarantee that a commercial release complies with every licence.
Have the final distribution reviewed before publishing (see *Open items*).

## Licences of the base software

| Component | Licence | Notes |
|---|---|---|
| Goo Engine 4.4.3 (Blender fork) | GPL-2.0-or-later (Blender), with Goo additions under the same terms | Authoring tool only. Fuzion does not redistribute it. |
| Armory SDK 26.02: Blender exporter (`armory/blender/arm`) | GPL-2.0 (`armory/blender/arm/LICENSE.md`) | Runs inside Blender. Fuzion's patches modify it (below). |
| Armory SDK 26.02: everything else, including `armory.py` | zlib (top-level `LICENSE.md`) | — |
| Armory SDK 26.02: runtime (`armory/Sources`, Iron, Kha, Krom, Zui) | zlib (Armory/Iron/Zui) and zlib/MIT-style (Kha/Kinc/Krom) | Compiled into games. |
| Armory shader library (`armory/Shaders`) | zlib | Compiled into games. |

The Phase 1 report (§13) gives the full licence inventory.

## Fuzion components

| Component | Path | Origin | Ships inside games? | Licence |
|---|---|---|---|---|
| SDK patch 0001 (C1) | `sdk/patches/0001-*.patch` | Original Fuzion change to Armory's `props_ui.py` (two version gates and a comment) | No (Blender add-on) | GPL-2.0, as a modification of the Armory exporter |
| SDK patch 0002 (C2) | `sdk/patches/0002-*.patch` | Original Fuzion change to Armory's `exporter.py`. It uses Blender's public Python API (`action_slot`, `action_suitable_slots`). | No | GPL-2.0, as above |
| SDK patch 0003 (extension hook) | `sdk/patches/0003-*.patch` | Original Fuzion change to Armory's `node_meta.py` and `cycles.py` | No | GPL-2.0, as above |
| SDK patch 0004 (C10) | `sdk/patches/0004-*.patch` | Original Fuzion change to Iron's `Data.hx` and `WorldData.hx`. The field list follows Iron's own `SceneFormat.hx`. No Goo or Blender code is involved. | **Yes**: Iron is compiled into every game | zlib, as a modification of Iron (zlib) |
| SDK patch 0005 (C12) | `sdk/patches/0005-*.patch` | Original Fuzion change to Armory's `exporter.py` (saves and restores the scene frame with Blender's public `frame_set` API) | No | GPL-2.0, as a modification of the Armory exporter |
| SDK patch 0006 (C9, Phase 3 M0) | `sdk/patches/0006-*.patch` | Original Fuzion change. Armory's `props_renderpath.py` gets a "Standard (sRGB)" tonemap option and `make_renderpath.py` a warning; Armory's `compositor_pass.frag.glsl` gets a `_CToneStandard` block. The block applies the piecewise sRGB encoding defined by IEC 61966-2-1 (a published standard: linear below 0.0031308, otherwise 1.055·c^(1/2.4) − 0.055). No Goo or Blender code is involved. | **Yes**: the compositor shader is compiled into games. The block is inactive unless the option is chosen. | zlib for the shader change (Armory shader library); GPL-2.0 for the two Python changes |
| SDK patch 0007 (Phase 3 M1, light data) | `sdk/patches/0007-*.patch` | Original Fuzion change. Armory's `node_meta.py` gets an extension-hook table and `exporter.py` calls two hooks (`export_light`, `export_world`). Iron's `SceneFormat.hx` gets optional `fz_*` fields; `LightObject.hx` and `armory/object/Uniforms.hx` call `fuzion.Lights` under the `rp_fuzion_lights` define only. No Goo or Blender code is involved. | **Yes**: the Iron and Armory runtime changes are compiled into games that use lit-node materials (inactive without the define). | zlib for the runtime changes (Iron/Armory); GPL-2.0 for the exporter changes |
| SDK patch 0008 (Phase 3 M1, forward lighting hooks) | `sdk/patches/0008-*.patch` | Original Fuzion change to Armory's `make_mesh.py`, `make_shader.py`, `make_inst.py` and `exporter.py`. The `fz_forward` naming copies the pattern Armory already uses for its `blend` context. | No (exporter) | GPL-2.0, as a modification of the Armory exporter |
| SDK patch 0009 (Phase 3 M1, `fz_forward` pass) | `sdk/patches/0009-*.patch` | Original Fuzion change to Armory's `RenderPathDeferred.hx`: one `#if rp_fuzion_forward` block that binds the shadow maps as Armory's forward path does and draws the `fz_forward` contexts. | **Yes**, in deferred projects with lit-node materials | zlib (Armory runtime) |
| `fuzion_armory` exporter extension | `engine/fuzion_armory/**/*.py` | Original Fuzion code. It is imported by the patched add-on. From M1 it includes the Shader to RGB parser, lit-node detection, the Goo light values (`lights.py`: formulas re-derived from the behaviour of Goo's light code, **which the author had read**; no code copied) and the light-library generator (`lighting.py`, below). | No | Must be GPL-2.0-compatible because it runs as part of the GPL-2.0 Armory exporter. Proposed: GPL-2.0-or-later (owner's decision). |
| `fz_twirl` GLSL | `engine/fuzion_armory/glsl/fz_twirl.glsl` | Written for Fuzion from the node's mathematical behaviour: rotate around a centre by distance × amount. It uses a rotation-matrix form, not Goo's polar (`atan`/`cos`/`sin`) code. The author **had read** Goo's `gpu_shader_material_twirl.glsl` before writing it, so this is an independent rewrite, not a clean-room one. The function is five lines of standard maths. | **Yes**: the exporter copies it into generated material shaders. | Proposed: zlib, to match Armory's runtime (owner's decision). |
| `fz_sphere_integral` GLSL (Phase 3 M0) | `engine/fuzion_armory/glsl/fz_sphere_integral.glsl` | Written for Fuzion from the published closed-form solution for the illuminance of a horizon-clipped sphere: J. Snyder, "Area light sources for real-time graphics" (Microsoft Research, 1996), and S. Lagarde and C. de Rousiers, "Moving Frostbite to Physically Based Rendering" (SIGGRAPH 2014 course notes, section 4.7). Those notes give the formula as a short code listing; the Fuzion function implements the same expressions. To follow Goo's output rather than the exact curve, it evaluates the formula at a 64 × 64 grid of nodes and interpolates bilinearly, as Goo samples its own table. The node layout (64 × 64, the mapping of cos θ and form factor to texture coordinates) was learned by reading Goo's `ltc_lib.glsl` and `eevee_lut.cc`. **The author had read those GPL files.** No code and none of Goo's table values are copied: the node values come from the formula. | **Yes, from M1**, when lit-node materials start to use it. In M0 it is only executed by the tests. | Proposed: zlib (owner's decision). **Flagged for legal review before distribution** (see Open items). |
| `fz_lighting` GLSL (Phase 3 M1) | `engine/fuzion_armory/glsl/fz_lighting.glsl` | Written for Fuzion from the mathematical description of Goo Engine 4.4.3's legacy-EEVEE light terms (plan §1.1): the disk/sphere form factors, the horizon-clipped sphere integral (via `fz_sphere_integral`), the distance window `saturate(1 - (d²/R²)²)²`, the spot-cone smoothstep, and an approximate specular built on Armory's own GGX (`std/brdf.glsl`). **The author had read Goo's GPL light code** (`draw/engines/gooengine/shaders/lights_lib.glsl`, `eevee_lights.cc`) to learn this behaviour, so this is an independent rewrite, not a clean-room one. No code is copied; the expressions are standard ones written in Fuzion's own form. | **Yes, from M1**: copied into the shaders of lit-node materials. | Proposed: zlib (owner's decision). **Flagged for legal review before distribution** (see Open items). |
| Light-library GLSL generated by `lighting.py` (Phase 3 M1) | `engine/fuzion_armory/lighting.py` (`fz_direct`, `fz_ambient`, `fz_shade` and the forward-lighting lines) | Original Fuzion code generator. The emitted GLSL uses Armory's uniforms, shadow functions and shader library (`std/light.glsl`, `std/shadows.glsl`, `std/brdf.glsl`, `std/shirr.glsl`) and follows the structure of Armory's own `make_mesh.make_forward_base`, as stock Armory's generated shaders do; the world-reflection lines repeat Armory's. Goo's model enters only through `fz_lighting` and the exported light values. | **Yes**: the emitted GLSL is part of lit-node materials' shaders. | The generator is GPL-2.0-compatible (exporter). The emitted shader text: proposed zlib, the same status as the shaders stock Armory's GPL exporter emits into games. Included in the legal review below. |
| `fuzion.Lights` runtime (Phase 3 M1) | `engine/Sources/fuzion/Lights.hx` (installed as `armory/Sources/fuzion`) | Original Fuzion code. It uses public Iron APIs (`LightObject`, `Uniforms`, `MaterialData`) to fill a per-light array and the uniforms `_fzSunData`, `_fzPointData`, `_fzLightsArray`, `_fzWorldAmbient` from the exported `fz_*` values. No Goo code is involved. | **Yes**, in games with lit-node materials (`rp_fuzion_lights`) | Proposed: zlib (owner's decision) |
| `FuzionProbe` trait | `engine/haxe/FuzionProbe.hx` | Original Fuzion test code. It only uses public Iron/Kha APIs plus three private Iron input listeners. | Only in test builds made by the harness | Proposed: zlib |
| Test and parity tools | `tools/**` | Original Fuzion code. Includes `tools/baseline/armpack_read.py`, a Python reader for ArmPack written from the format as Iron's `ArmPack.hx` decodes it, and the Iron loader test (`tools/tests/iron_loader/`). That test compiles the SDK's own Iron and Kha sources at run time and stores none of them. | No | Proposed: MIT or zlib (owner's decision). The headers of `armpack_read.py`, `krom_runner.py` and `which_iron.py` say MIT, pending that decision. |
| Headless Krom runner and stand-in converters | `tools/tests/headless_krom/` | Original Fuzion code. The runner implements the Krom JavaScript API surface as Kha's Krom backend calls it (names and arguments as Kha's Krom backend and the SDK's armorcore sources use them); no Krom, armorcore or Kinc code is copied. The stand-ins copy files; the real krafix, kraffiti and oggenc are not included or run. | No | Tools licence (open item below) |
| Light model and Phase 3 test tools | `tools/parity/light_model.py`, `tools/tests/glsl_snippet_eval.py`, `tools/baseline/gpu_info.py`, the Phase 3 parts of `tools/parity/goo_reference_render.py` and `tools/parity/references.py` | Original Fuzion code. `light_model.py` restates, in NumPy, the light formulas described in `docs/phase3/PHASE3_PLAN.md` §1.1. The author derived them by reading Goo's light code (GPL) and wrote them from the mathematics and the publications above; no code is copied. `gpu_info.py` uses Windows' public interfaces only: DXGI through `ctypes`, the `typeperf` command and `nvidia-smi`. | No | Tools licence (open item below) |
| Phase 3 M1 test tools | `tools/tests/lit_scene_check.py`, `references.lit_s2r` in `tools/parity/references.py`, the `lit_s2r_*` scenes in `tools/baseline/fuzion_baseline.py`, the uniform recording in `tools/tests/headless_krom/headless_krom.js` | Original Fuzion code. The analytic reference uses `tools/parity/light_model.py` (M0). | No | Proposed: MIT or zlib (owner's decision) |
| M1 retest: view vector and skinned face normals | Lit-node lighting in `engine/fuzion_armory/lighting.py` (`write_forward_lighting`, `flat_skinned_users`) | Original Fuzion code. The view-vector rule (towards the camera for perspective, the camera's forward axis for orthographic) is Blender's general convention, also used by Goo; it is written independently. Face normals from screen-space derivatives of the position are a standard technique. | **Yes**: in the shaders of lit-node materials | Proposed: zlib (owner's decision); covered by the M1 lit-node legal review below |
| SDK patch 0010 (C14) | `sdk/patches/0010-*.patch` | Original Fuzion code changing Iron's `LightObject.hx` | **Yes**: Iron runtime, every project | zlib (Iron's licence) |
| M1 retest test tools | `tools/baseline/glsl_checks.py`, `tools/parity/rig_normal_model.py`, the light-uniform and view-vector checks in `tools/baseline/fuzion_baseline.py` and `tools/tests/run_tests.py`, the side-by-side images in `tools/parity/parity_lib.py` | Original Fuzion code | No | Proposed: MIT or zlib (owner's decision) |
| SDK patch 0011 (Phase 3 M2, shadow values) | `sdk/patches/0011-*.patch` | Original Fuzion change: two optional fields in Iron's `SceneFormat.hx` | **Yes**: Iron runtime (inactive without lit-node materials) | zlib (Iron's licence) |
| SDK patches 0012 (D13) and 0013 (D15) | `sdk/patches/0012-*.patch`, `0013-*.patch` | Original Fuzion changes to Armory's exporter (`make_renderpath.py`, `write_data.py`, `props_ui.py`, `exporter.py`, `material/make_depth.py`, `make_mesh.py`, `mat_batch.py`, `node_meta.py`) | No (exporter) | GPL-2.0, as a modification of the Armory exporter |
| `fz_shadows` GLSL and the shadow lines of the light library (Phase 3 M2) | `engine/fuzion_armory/glsl/fz_shadows.glsl`; the shadow lookups `lighting.py` emits; the shadow values in `engine/Sources/fuzion/Lights.hx` | Written for Fuzion from the behaviour of Goo Engine 4.4.3's legacy-EEVEE shadow test: a sun's shadow is compared at the shaded point moved towards the sun by the bias; a point or spot light's at the point's largest coordinate in the light's own axes minus the bias, no nearer than the clip start. **The author had read Goo's GPL shadow code** (`lights_lib.glsl`, `eevee_shadows*.cc`) to learn this, so this is an independent rewrite, not a clean-room one; no code is copied. The quaternion rotation is the standard formula. The lookups themselves call Armory's own shadow functions and PCF (`std/shadows.glsl`, zlib). In `Lights.hx`, the atlas tile (`atlasTile`) and the depth constants (`setLightProj`) repeat what Iron's own `Uniforms.hx` and `LightObject.hx` (zlib) compute, as their comments say. | **Yes**: in games with lit-node materials and shadows | Proposed: zlib (owner's decision). **Flagged for legal review before distribution** (Open items) |
| M2 test tools | `tools/tests/shadow_maps.py` (including the shadow-bias handling added for H4), `tools/tests/shadow_bias_gl_check.py`, `tools/parity/goo_shadow_model_check.py`, the shadow and culling references in `tools/parity/references.py` (`goo_shadow_*`, `cull_*`, `s2r_shadow_edge_band`, `s2r_exclude_mask`), the band and exclusion support in `tools/parity/parity_lib.py`, the `lit_s2r_shadow*`, `lit_s2r_many_*`, `lit_s2r_cull_*` and `perf_cull_*` scenes in `tools/baseline/fuzion_baseline.py`, and the D13, D15 and shadow checks in `tools/tests/run_tests.py` | Original Fuzion code. `shadow_maps.py` draws the shadow maps as Armory's render path does, from Iron's and Armory's sources as references (no code copied). `goo_shadow_model_check.py` compares Goo's renders with the analytic model; the coarse-cascade zone it can leave out follows Goo's cascade texel size, read from Goo's source (`eevee_shadows_cascade.cc`; no code copied). | No | Proposed: MIT or zlib (owner's decision) |
| C18 investigation | `tools/investigations/c18_ortho_planes.py` and its outputs in `docs/phase3/c18/` | Original Fuzion code. It imports the stock Armory exporter read-only to call its `extract_ortho` and `extract_projection`, and transcribes Iron's `Mat4.ortho`, `Uniforms` plane constants, `RayCaster.getDirection`, `gbuffer.glsl getPos` and `LightObject.setCascade` from the Armory 26.02 sources as references (no code copied). | No (investigation tool, not part of the engine) | Proposed: MIT (owner's decision) |
| SDK patch 0014 (C18; D16, D17) | `sdk/patches/0014-*.patch` | Original Fuzion change to Armory's `exporter.py` (one hook call after `extract_ortho`), the hook list in `material/node_meta.py`, and `start.py` (`register_ui` / `unregister_ui` hooks) | No (exporter and add-on) | GPL-2.0, as a modification of the Armory exporter |
| C18 camera correction | `engine/fuzion_armory/cameras.py`; `export_ortho_camera` in `hooks.py`; `goo_node_types` / `project_has_goo_nodes` in `litnodes.py` | Original Fuzion code. The corrected values follow from Blender's orthographic matrix layout (its public `calc_matrix_camera` and `view_frame` results, checked by `unit.C18Blender`): the box from column 3 and the diagonal, the planes from the camera's Clip Start and End. The project settings and panel use Blender's public `bpy.props` and `bpy.types.Panel`. No Goo or GPL shader code is involved. | No (exporter extension) | Must be GPL-2.0-compatible (exporter); proposed GPL-2.0-or-later, as the rest of `fuzion_armory` |
| SDK patch 0015 (D18, Toon BSDF) | `sdk/patches/0015-*.patch` | Original Fuzion change to Armory's `material/node_meta.py`: an optional condition per extension node type (`EXTENSION_CONDITIONS`), consulted by `is_extension_node` and `get_node_meta`, and a term of the material signature in `exporter.py` naming the conditions that hold (`extension_condition_signature`) | No (exporter) | GPL-2.0, as a modification of the Armory exporter |
| Toon BSDF parser (D18) | `engine/fuzion_armory/nodes/toon.py`; `NodeSpec.applies` and `CONDITIONAL_NODES` in `engine/fuzion_armory/nodes/__init__.py`; the conditional registration in `engine/fuzion_armory/__init__.py` | Original Fuzion code. It writes the same surface values as Armory's own Diffuse BSDF parser (`cycles_functions.parse_bsdfdiffuse`, called through Armory's public parser helpers, not copied), with the colour wrapped in `max(colour, vec3(0.0))`. That Goo draws a Toon BSDF as a Diffuse BSDF with a non-negative colour and its normal, ignoring Size, Smooth and the component, was learned by **reading Goo's GPL `gpu_shader_material_toon.glsl`**; no code is copied, and the emitted GLSL is Armory's own Diffuse surface plus a standard clamp. | No (exporter extension); the shader text it emits is Armory's Diffuse surface | Must be GPL-2.0-compatible (exporter); proposed GPL-2.0-or-later, as the rest of `fuzion_armory`. Emitted shader text: as for Armory's own generated shaders. Included in the lit-node legal review (Open items) only through the Shader to RGB path it feeds |
| Toon BSDF test tools (D18) | `tools/baseline/shader_text.py`; the `identity_toon_*` and `lit_s2r_toon_*` scenes and `inspect_toon` in `tools/baseline/fuzion_baseline.py`; `check_toon`, `check_previous_fuzion`, `explain_envmaps` and the shared-shader-name explanation in `check_identical` (`tools/tests/run_tests.py`); the `Patch0015`, `ToonBsdf` and `ShaderText` unit tests | Original Fuzion code | No | Proposed: MIT or zlib (owner's decision) |
| Project export identity (AV TEST) | `tools/investigations/project_identity.py` | Original Fuzion code. It copies a project folder, registers Armory from an SDK copy as the test harness does, and calls Armory's own `make.export_data`, `utils.check_default_props` and `props.create_wrd` (GPL-2.0, run, not copied) on the copies; the comparison reuses `run_tests.explain_envmaps` and `c9_only` | No (investigation only) | Tools licence (open item below) |
| C18 test tools | The probe's camera record (`cameraReport` in `engine/haxe/FuzionProbe.hx`), the `lit_s2r_ortho*` and `identity_ortho_*` scenes in `tools/baseline/fuzion_baseline.py`, `quad_*` / `lit_quads` in `tools/parity/references.py`, the moved-camera view in `tools/tests/lit_scene_check.py`, `check_c18*` and `c18_hook_scope` in `tools/tests/run_tests.py`, and the `C18*` unit tests | Original Fuzion code | No (the probe is in test builds only) | Proposed: MIT or zlib (owner's decision); the probe zlib |
| C20 test tools | `sky_dome_mesh`, `sky_dome_depth` and `sky_dome_visible` in `tools/parity/references.py`, `tools/investigations/c20_sky_dome.py`, `check_c20` in `tools/tests/run_tests.py`, the `lit_s2r_orthoworld_*` scenes and the C18 scenes' background setting in `tools/baseline/fuzion_baseline.py`, the `C20SkyDome` unit tests, and `tools/tests/fixtures/c20/` (Krom captures from your C18 Windows run and the scenes' geometry records) | Original Fuzion code. Iron's sky dome mesh is read from the SDK copy at test time (`ConstData.hx`, zlib); it is not copied into the repository | No (test tools only) | Proposed: MIT or zlib (owner's decision) |
| C20 proposal investigation | `tools/investigations/c20_world_background.py` and its output in `docs/phase3/c20/` | Original Fuzion code. Part 1 casts rays against Iron's sky dome mesh, read from the SDK copy at run time (`ConstData.hx`, zlib; not copied). Part 2 runs the stock exporter's `make_world.create_world_shaders` on test worlds and stores the world shaders it writes (`c20_worlds.json`): those shader fragments are Armory's own generated output, kept as evidence only. No Goo code is involved; the description of Goo's background in `C20_PROPOSAL.md` §1.5 comes from reading Goo's GPL shaders and is recorded there as such. | No (investigation only) | Tools licence (open item below) |
| C20 camera check (AV TEST) | `tools/investigations/c20_camera_check.py` | Original Fuzion code. It reads a copy of a project's `.blend` (never the original, never saved), calls stock Armory's `ArmoryExporter.extract_ortho` and `extract_projection` from a read-only SDK copy (GPL-2.0, run, not copied), reads Iron's sky dome from `ConstData.hx` (zlib) through `references.sky_dome_mesh`, and reuses the ray caster of `c20_world_background.py`. Goo node types are matched by name (`enum_name_legacy` values read in Goo's source; no code copied). Goo-node detection reuses `engine/fuzion_armory/litnodes.py` by file path. | No (investigation only) | Tools licence (open item below) |
| M1 radiance-map comparison (retest) | `tools/parity/jpeg_baseline.py`, `tools/baseline/envmap_compare.py`, `tools/baseline/envmap_repeat.py`, the `regression.envmap_cmft_jitter` and `sdk.envmap_generator_identical` checks in `tools/tests/run_tests.py` | Original Fuzion code. `jpeg_baseline.py` is a baseline (sequential, Huffman) JPEG decoder and encoder written from the published standards: ITU-T T.81 (ISO/IEC 10918-1), its Annex K Huffman tables and quantisation tables (published in the standard), the JFIF colour conversion, and the IJG quality-scaling formula as a published convention; no libjpeg, Pillow or kraffiti code is copied. `envmap_repeat.py` repeats the command lines that Armory's `write_probes.py` passes to cmft and kraffiti (program arguments, with references to the lines), not Armory's code. How cmft shares radiance tasks between its OpenCL device and CPU threads was learned by reading cmft's `src/cmft/cubemapfilter.cpp` (BSD-2-Clause, D. Manesku); nothing is copied. | No | Proposed: MIT or zlib (owner's decision) |
| M1 retest radiance-map fixtures | `tools/tests/fixtures/envmap_m1_retest/*.jpg` | Four `env_World_radiance_0.jpg` files exported by the project owner's M1 retest: Armory's own output (cmft and kraffiti) for a Fuzion test world. No third-party content. | No | Test data, same licence as the tools |
| Export completeness check, dither experiment | `tools/baseline/export_check.py`, `tools/parity/dither_experiment.py` | Original Fuzion code, written from the exported file formats and Blender's public Python API | No | Tools licence (open item below) |
| Haxe 4.2.5 and 4.3.3, Node.js 22, 10.13.0 and 8.9.3 | — | Used in the test container only (official release downloads), to compile the test games with khamake and to run the Iron loader test and the headless runner | No: not stored in the repository or in any SDK. On your machine the test uses the SDK's own Haxe and Node.js. | Haxe: GPL-2.0 compiler, MIT standard library; Node.js: MIT |
| OKLab matrices in `tools/parity/parity_lib.py` | — | Published constants from B. Ottosson, "A perceptual color space for image processing" (2020); public reference implementation. | No | Constants are facts; the reference code is public domain / MIT |
| SSIM in `tools/parity/parity_lib.py` | — | Implemented from Wang et al., 2004 (the paper) | No | — |

### Goo Engine code that the tests read but that Fuzion does not contain

`tools/tests/glsl_exec_check.py --goo-source DIR` reads two GLSL files from a
local Goo Engine source checkout **at run time**:

- `gpu_shader_material_twirl.glsl`
- `gpu_shader_material_tex_checker.glsl`

It compiles them in memory on the test machine and compares the output with
Fuzion's shader.

From Phase 3, `tools/parity/light_model.py` (`goo_table_from_source`, used by
the unit tests when `--goo-source` is given) also reads Goo's 64 × 64 sphere
integral table from `source/blender/draw/engines/eevee_next/eevee_lut.cc` **at
run time**, to measure `fz_sphere_integral` against it. The values are held in
memory for the comparison and never written anywhere. The unit test
`GooSettings.test_goo_source_reads_r_mblur` reads
`source/blender/draw/engines/gooengine/eevee_motion_blur.cc` and
`eevee_engine.cc` the same way, only to check that a pattern
(`scene->r.mode & R_MBLUR`) is present. None of that code is stored in this repository, in a Fuzion
SDK, or in any game build. The committed parity images are *renders* of it
(`docs/phase2/test-results/parity/twirl_glsl_goo_nodes.png`), not code.

### Rules for future NPR work (from D3)

1. Runtime GLSL (`engine/fuzion_armory/glsl/`) is written for Fuzion or
   ported from permissively licensed originals, and every file gets an entry
   here. Examples of permissive originals:
   - the MIT originals of the SDF functions (Inigo Quilez, hg_sdf)
   - Blender's hash functions, which come from Bob Jenkins' public-domain
     lookup3 (check each function's origin before porting)
2. Do not paste Goo or Blender GLSL into runtime shaders. Reading it to learn
   the behaviour is allowed, as for `fz_twirl`. Record that it was read.
3. Each runtime GLSL file starts with a header naming its purpose and pointing
   to its entry in this file.
4. Exporter-side Python is GPL-2.0-compatible, because it runs inside the
   GPL-2.0 Armory exporter.

## Open items for the project owner

- **The Fuzion repository has no LICENSE file.** Choose licences for:
  - runtime GLSL and Haxe (proposed: zlib, matching Armory's runtime)
  - exporter Python (must be GPL-2.0-compatible; proposed GPL-2.0-or-later)
  - the tools (proposed MIT or zlib)
- **Legal review of `fz_twirl`** before commercial distribution. The function
  is trivial maths written independently, but its author had read Goo's
  implementation.
- **Legal review of `fz_sphere_integral`** (Phase 3) before any build that
  contains it is distributed. It is written from published formulas and
  computes its own values, but its author had read Goo's GPL implementation,
  and it deliberately reproduces Goo's sampling layout (a 64 × 64 grid with
  bilinear interpolation) so that its output matches Goo's. Every later
  lit-node shader (`fz_lighting`, `fz_shader_info`, `fz_shade`) will be in
  the same position and will be listed here when it is written.
- **Legal review of the M1 lit-node shader code before any game that uses
  Shader to RGB is distributed:** `fz_lighting.glsl` and the light library
  `lighting.py` emits (`fz_direct`, `fz_ambient`, `fz_shade`). They reproduce
  Goo's light terms so that the output matches Goo's; the formulas are
  standard, written in Fuzion's own form and no code is copied, but the author
  had read Goo's GPL light code. From M1 these ship inside every game that
  uses a lit-node material, together with `fz_sphere_integral`. Games without
  lit-node materials contain none of them (the identity scenes check this on
  every run).
- **Legal review of the M2 shadow code** (`fz_shadows.glsl` and the shadow
  lines the light library emits) before any game that uses lit-node
  materials with shadows is distributed. It reproduces Goo's shadow bias so
  that shadows match Goo's; the formulas are short and written in Fuzion's own
  form, and no code is copied, but the author had read Goo's GPL shadow code.
- **Toon BSDF (D18)**, listed for the same review: it adds no runtime library
  code. In an eligible project the exporter writes Armory's own Diffuse
  surface with the colour clamped to non-negative values; that this matches
  Goo was learned by reading Goo's GPL `gpu_shader_material_toon.glsl`. The
  GPL provenance review stays a release blocker; this step does not change
  that.
- **Before redistributing a Fuzion SDK**, keep the licence files that
  ArmorySDK-2026-2 includes and add this file. The patch series must remain
  available in source form (GPL).
