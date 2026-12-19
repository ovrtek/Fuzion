# Fuzion SDK: patch series and fork workflow

Decision D2: Fuzion keeps its Armory changes in a separate, version-controlled
copy of ArmorySDK-2026-2, plus a modular extension package. The original SDK
installation and the AV TEST setup are never modified.

## Contents

| File | Purpose |
|---|---|
| `BASE.json` | Identity of the upstream base: armory_legacy tag `26.02`, commit `36cb9e3e`, Kha `32a9716b`. Also the sha256 of every file the patches touch, the paths a usable SDK must contain, and the toolchain paths. |
| `patches/0001-Fix-Armory-stop-button-icon-on-Blender-4.4-Fuzion-C1.patch` | **C1.** `armory/blender/arm/props_ui.py`: the player panel and top bar use `SEQUENCE_COLOR_01` up to 4.5; Blender 4.4 already renamed it to `STRIP_COLOR_01`. The gate changes from `< (4, 5, 0)` to `< (4, 4, 0)`. 1 file, +4/−2. |
| `patches/0002-Select-an-action-slot-when-exporting-actions-Fuzion-.patch` | **C2.** `armory/blender/arm/exporter.py`. Details below the table. 1 file, +64/−4. |
| `patches/0003-Add-a-material-node-extension-point-Fuzion-hook.patch` | **Extension point.** `armory/blender/arm/material/node_meta.py` and `cycles.py`. Details below the table. 2 files, +44/−4. |
| `patches/0004-Load-JSON-scene-data-into-typed-arrays-Fuzion-C10.patch` | **C10.** Iron runtime: `armory/Sources/iron/data/Data.hx` and `WorldData.hx`. Details below the table. 2 files, +97/−3. |
| `patches/0005-Restore-the-scene-frame-after-exporting-bone-actions-Fuzion-C12.patch` | **C12.** `armory/blender/arm/exporter.py`. Details below the table. 1 file, +6. |
| `patches/0006-Add-a-Standard-sRGB-output-transform-Fuzion-C9.patch` | **C9 (Phase 3 M0).** `armory/blender/arm/props_renderpath.py`, `make_renderpath.py` and `armory/Shaders/compositor_pass/compositor_pass.frag.glsl`. Details below the table. 3 files, +13/−1. |
| `patches/0007-Export-and-upload-extra-light-data-for-extensions-Fuzion-M1.patch` | **Phase 3 M1, light data.** Exporter `node_meta.py` and `exporter.py`; Iron `SceneFormat.hx` and `LightObject.hx`; `armory/object/Uniforms.hx`. Details below the table. 5 files, +55/−3. |
| `patches/0008-Let-extensions-light-materials-in-forward-shading-Fuzion-M1.patch` | **Phase 3 M1, exporter hooks.** `armory/blender/arm/material/make_mesh.py`, `make_shader.py`, `make_inst.py` and `exporter.py`. Details below the table. 4 files, +26/−2. |
| `patches/0009-Draw-extension-forward-contexts-in-deferred-projects-Fuzion-M1.patch` | **Phase 3 M1, forward pass in deferred projects (D1).** `armory/Sources/armory/renderpath/RenderPathDeferred.hx`. Details below the table. 1 file, +16. |
| `patches/0010-Cull-clustered-lights-for-orthographic-cameras-Fuzion-C14.patch` | **C14 (Phase 3 M1 retest).** Iron runtime: `armory/Sources/iron/object/LightObject.hx`. Details below the table. 1 file, +40/−22. |
| `patches/0011-Declare-Goo-shadow-values-for-extension-lights-Fuzio.patch` | **Phase 3 M2, shadow values.** Iron `SceneFormat.hx`: two optional light fields, `fz_shadow_bias` and `fz_shadow_near`. Details below the table. 1 file, +2. |
| `patches/0012-Honour-Max-Lights-without-the-shadow-map-atlas-for-e.patch` | **Phase 3 M2, D13 option (a).** Exporter `make_renderpath.py`, `write_data.py`, `props_ui.py` and the hook list in `node_meta.py`. Details below the table. 4 files, +32/−3. |
| `patches/0013-Let-extensions-choose-a-material-s-cull-modes-per-pa.patch` | **Phase 3 M2, D15.** Exporter `exporter.py`, `material/make_depth.py`, `make_mesh.py`, `mat_batch.py` and `node_meta.py`. Details below the table. 5 files, +49/−5. |
| `patches/0014-Let-extensions-correct-orthographic-camera-planes-Fuzion-C18.patch` | **C18 (Phase 3 M2 part 2, D16 and D17).** Exporter `exporter.py`, the hook list in `material/node_meta.py`, and `armory/blender/start.py`. Details below the table. 3 files, +24. |
| `patches/0015-Let-extensions-handle-a-node-type-only-where-a-condition-holds-Fuzion-D18.patch` | **Toon BSDF (Phase 3 M2 part 2, D18).** Exporter `material/node_meta.py` and the material-signature line of `exporter.py`. Details below the table. 2 files, +47/−3. |
| `patches/0016-Let-extensions-draw-the-World-background-for-orthographic-cameras-Fuzion-C20.patch` | **C20 World background (Phase 3 M2 part 2, D19 and D20).** Exporter `make_world.py` and the hook list in `material/node_meta.py`; Armory's `RenderPathForward.hx` and `RenderPathDeferred.hx`. Details below the table. 4 files, +23/−3. |
| `patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch` | **F3-A (Phase 3, F3A-1 to F3A-9).** Exporter `exporter.py`, `material/mat_batch.py` and the hook list in `material/node_meta.py`. Details below the table. 3 files, +35/−1. **0017 is reserved for D29(b1)** and is not in the series. |

**Patch 0002 (C2).** When Armory bakes an action it assigns `animation_data.action`, but on Blender 4.4+ it never assigns an action slot. Patch 0002:

- Adds `assign_action()`, which tries the slot the object originally used.
- Falls back to the NLA strip's slot, then a suitable slot, then the action's first slot, and logs a warning when it falls back.
- Restores the original action and slot afterwards.
- Changes nothing on Blender versions without slots.

**Patch 0003 (extension point).** It adds:

- `EXTENSION_NODES`, `register_extension_node()` (which refuses to override Armory's own nodes) and `is_extension_node()`.
- Code that loads the `fuzion_armory` package when Armory's node table loads.
- Extension nodes accepted in the three `supported_node_types` checks in `cycles.py`.

Without the package the patch does nothing.

The extension package itself is `engine/fuzion_armory/`. It is installed into
the fork as `armory/blender/fuzion_armory/`. From Phase 3 M1 the extension also
has Haxe runtime code, `engine/Sources/fuzion/` (`fuzion.Lights`), installed as
`armory/Sources/fuzion/`; Iron refers to it only behind the `rp_fuzion_lights`
define, which the extension sets in projects with lit-node materials.

**Patch 0004 (C10).** With "Binary Scene Data" off, Armory writes scene data
as JSON. Stock Iron passes `Json.parse`'s plain arrays to code that expects Kha
typed arrays, so Krom and HTML5 crash at the first one. That is
`Probe.setIrradiance` while the world loads:
`irradianceParsed.irradiance.getFloat32 is not a function`. Patch 0004:

- Adds `Data.parseJsonSceneRaw()`, which converts every field `SceneFormat.hx`
  declares as a typed array after `Json.parse` (JS targets only).
- Uses it in `Data.getSceneRaw` and `Probe.setIrradiance`. The ArmPack path is
  unchanged.
- Checks the irradiance coefficient count (27, or 28 if already padded) and
  reports bad data by file and field.

The full analysis is in `docs/phase2/RUNTIME_FAILURE_ANALYSIS.md`.

**Patch 0005 (C12).** `write_bone_matrices()` bakes an armature's actions by
stepping the scene through every frame, and stock Armory restores the frame
only after the whole scene is written. Every object exported after the
armature is then written at the last baked frame: rigid bodies at their
simulated position, animated or constrained objects at that frame's pose.
Patch 0005 saves the frame before the armature's actions are baked and
restores it right after. It changes nothing for scenes without baked armature
actions. The analysis is in `docs/phase2/RUNTIME_ANALYSIS_ROUND3.md` §4.

**Patch 0006 (C9).** Adds the tonemap option "Standard (sRGB)" to Armory's
render path. The compositor then applies Blender's Standard view transform:
clip to 0..1 and the piecewise sRGB curve. Armory's "None" applies
`pow(c, 1/2.2)`, up to 9 8-bit steps off near black, and "Off" writes linear
values. The option is appended to the end of the list, so tonemaps stored in
existing `.blend` files keep their meaning. Nothing changes unless a project
selects it: the new shader block is inside `#ifdef _CToneStandard`. With Post
Process on, Armory chooses the tonemapper at run time, so the exporter warns
that Standard is not applied there. See `docs/phase3/PHASE3_PLAN.md` §3.9.

**Patches 0007–0009 (Phase 3 M1, decision D9).** They let the Fuzion extension
light materials the way Goo Engine does, without changing anything for
projects that do not use it:

- **0007** adds a hook table (`node_meta.EXTENSION_HOOKS`) and calls its
  `export_light` and `export_world` hooks, so the extension can write Goo's
  light units (`fz_*` fields) into lit-node projects' lights and world. In
  Iron, the light and world formats get these optional fields, and under the
  `rp_fuzion_lights` define only, `LightObject.updateLightsArray` lets
  `fuzion.Lights` fill its own per-light array in the same loop (so both
  arrays list the same lights at the same index), and `Uniforms.register`
  lets it add its uniform links.
- **0008** calls two more hooks from `make_mesh`: `forward_context` builds a
  claimed material in a deferred project with the forward builder, into a
  context named `fz_forward` (as Armory does for its `blend` context), and
  `forward_lighting` lets the extension write the material's lighting after
  the node graph.
- **0009** draws the `fz_forward` contexts in `RenderPathDeferred`, under the
  `rp_fuzion_forward` define only, after the deferred lighting and the sky and
  before blended materials, with the shadow maps bound as the forward path
  binds them. Armory's screen-space passes (SSAO, SSR, screen-space shadows)
  read the G-buffer and so do not see these materials.

**Patch 0010 (C14, found by the M1 Windows run).** Iron's
`LightObject.updateClusters` computed every clustered light's bounds from the
camera's field of view, which an orthographic camera does not have, so every
point and spot light was culled (with the shadow-map atlas, removed from the
light array). The patch adds an orthographic branch: x and y slices spaced
evenly across the camera's extents, every depth slice in front of the far
plane. Perspective cameras run the original code. It applies to every
project, not only lit-node ones, because it fixes a stock defect; only
projects with an orthographic camera and clustered point or spot lights
change. Details: `docs/phase3/M1_RETEST_ANALYSIS.md` §2.

**Patch 0011 (Phase 3 M2).** Declares two optional fields of Iron's light
data that the Fuzion exporter writes for every light of a lit-node project:
Goo's shadow bias in world units (`fz_shadow_bias`, 0.05 × the light's Bias)
and Goo's shadow clip start (`fz_shadow_near`). `fuzion.Lights` uploads them
with each light's rotation, its shadow-map slot and its own depth projection,
so lit-node materials read Armory's shadow maps with Goo's bias
(`engine/fuzion_armory/glsl/fz_shadows.glsl`). Nothing reads them in a
project without lit-node materials. Details: `docs/phase3/M2_STATUS.md` §2.

**Patch 0012 (D13 option (a)).** Without the shadow-map atlas Armory sizes its
light arrays to 4 point and spot lights, whatever the render path's Max
Lights says. The patch asks a new extension hook, `max_lights`, which Fuzion
answers with "this project has lit-node materials". When it says yes,
`write_data.py` uses Max Lights for Iron (the `rp_max_lights` define) and
`make_renderpath.py` writes Max Lights and Max Lights Shadows into
`compiled.inc`, as Armory already does with the atlas; `props_ui.py` enables
the two settings in that case. A project without lit-node materials keeps
Armory's 4 and stays byte-identical to stock. Shadow maps without the atlas
stay at 4 per type (Fuzion warns about lights beyond that).

**Patch 0013 (D15).** A new extension hook, `cull_modes(material)`, returns a
material's camera and shadow-map cull modes, or nothing. Fuzion answers for
lit-node materials only, from Goo's Backface Culling: off draws both sides in
every context (the material's `override_context`, as Armory's Two-Sided
writes); on culls back faces for the camera, and the shadow map draws both
sides, as Goo's shadow pass does. `make_mesh.draws_back_faces()` decides the
back-face normal flip, and the cull modes are part of the material's
signature so a change rebuilds it. With the render path's culling off, or a
material the hook does not answer for, Armory's own Two-Sided and Cull Mode
apply, unchanged.

**Patch 0014 (C18; D16, D17).** `export_camera` calls a new extension hook,
`export_ortho_camera(exporter, camera, proj, out_camera)`, right after
`extract_ortho`, in its orthographic branch only: perspective cameras and
the Play-in-viewport camera (`create_default_camera`, which calls
`extract_ortho` itself) never reach it. Two more hooks, `register_ui` and
`unregister_ui`, are called from `start.register` (after Armory's own panels)
and `start.unregister`, so an extension can add project settings; a failing
extension is logged and does not stop Armory. Fuzion uses them for two
project settings under Render Properties > Armory Project > Fuzion, both off
by default and honoured only in projects with Goo-node materials: **Correct
Orthographic Clipping** (D16: near and far are the camera's Clip Start and
Clip End) and **Correct Orthographic Lens Shift** (D17: the view box keeps
the lens shift). With both off, without Goo-node materials (a note says so
when a setting is on), or without the extension, the exported data is
byte-identical to stock. Details: `docs/phase3/C18_PROPOSAL.md` §10.

**Patch 0015 (D18).** The extension point of patch 0003 gains an optional
condition: `register_extension_node(type, meta, applies=None)`. Where a
condition is registered and declines a node, `is_extension_node` answers
False and `get_node_meta` raises the same `KeyError` as for a type Armory does
not know, so the node takes exactly stock Armory's path (for a Toon BSDF: the
"not supported" warning and the surface's default values). Without a
condition, registration behaves as before. Fuzion registers the Toon BSDF
with the condition "the project already contains Goo-specific material
nodes" (`litnodes.project_has_goo_nodes`, the test D16 and D17 use); a Toon
BSDF alone does not make a project eligible. In an eligible project the
extension draws it as Goo does: Armory's Diffuse BSDF surface with the
node's colour clamped to non-negative values and its normal (Size, Smooth
and the component are ignored, as in Goo). Because the condition depends
on the rest of the project, the exporter's material signature gains the
conditional node types whose condition holds (`extension_condition_signature`,
`|ext:BSDF_TOON`): with Armory's build cache on, a Toon material is rebuilt
when the project gains or loses its Goo-node materials, even if the material
itself was not edited. Where no condition holds, the signature is stock's.
Details: `docs/phase3/M2_STATUS.md` §14.

**Patch 0016 (C20; D19, D20).** `create_world_shaders` asks a new extension
hook, `world_contexts`, for shader contexts to add to the world's shader data
after its own; with no extension, or when it adds none, the world data are as
before. Under the khafile define `rp_fuzion_ortho_world`, the forward and
deferred render paths call `fuzion.OrthoWorld.draw(path)` before the
existing `drawSkydome`, which stays as it was and runs whenever `draw`
returns false. Fuzion uses them, behind the project setting *Fill the World
Background for Orthographic Cameras (C20)* (off by default; only with
Goo-node materials, the World background and an orthographic camera in an
exported scene), for a full-screen World pass: the world's own fragment
shader on a full-screen triangle at the far plane, depth-tested
less-or-equal and writing no depth, for orthographic scene cameras the
exporter marked (`fz_ortho_world`, through patch 0014's camera hook). With
the setting off, in any other project, or without the extension, no context
is added, the define is not set, and the exported data and the compiled game
are stock's. Perspective cameras keep the sky dome. Two more files are pinned
in `BASE.json` for this patch (`make_world.py`, `RenderPathForward.hx`).
Details: `docs/phase3/C20_PROPOSAL.md` and `docs/phase3/M2_STATUS.md` §15.

**Patch 0018 (F3-A; F3A-1 to F3A-9).** Two exporter hooks. `material_signature`
(material → str) is appended last to both signature formats, the
exporter's `get_signature` and `mat_batch.get_signature`; with no extension,
or where it returns `''`, both are exactly stock's, and a non-string answer
raises. `material_recache` (material → bool) is asked only with Batch
Materials on, for each material before `mat_batch.build`, which builds
shaders before the exporter's own signature check and recomputes a batch
signature only where the cached flag is already clear; where the hook
answers True that material's flag is cleared, and every other material keeps
its flag. Fuzion answers both for grouped Shader Info materials only: the
key is `|fzgroups:` and the SHA-256 of each Shader Info instance's
structural path and light and shadow sets (`''` where no instance leaves a
light out), and the recheck compares it with the key at the end of the
stored signature. No file is newly pinned in `BASE.json` (the three were
pinned for earlier patches). Details: `docs/phase3/F3_A_DESIGN.md` and
`docs/phase3/M2_STATUS.md` §17.23.

Without the extension installed, or in a project with no lit-node material,
the hooks return their defaults, the defines are not set, and the exported
data and compiled code are byte-identical to stock (checked by the identity
scenes, `regression.identical_output.identity_*`). Details:
`docs/phase3/PHASE3_PLAN.md` §3 and `docs/phase3/M1_STATUS.md`.

All patches are `git format-patch` files: author "Fuzion Engine", zero commit
hash. Patches 0001–0003 and 0005 are original Fuzion work under the Armory
exporter's GPL-2.0. Patch 0004 changes Iron and is under Iron's zlib licence.
Patch 0006 changes the exporter (GPL-2.0) and Armory's compositor shader (zlib).
Patches 0007 and 0008 change the exporter (GPL-2.0) and, for 0007, Iron and
Armory runtime sources (zlib); patch 0009 changes only Armory's render path
(zlib). Patches 0010 and 0011 change only Iron (zlib); patches 0012,
0013, 0014 and 0015 change only the exporter and the add-on's Python (GPL-2.0).
Patch 0016 changes the exporter (GPL-2.0) and Armory's two render paths
(zlib). Patch 0018 changes only the exporter (GPL-2.0). See
`docs/PROVENANCE.md`.

**Updating an existing Fuzion SDK** to a newer patch series means building a
new one. `make_fuzion_sdk.py` refuses an existing destination, so build into
a new folder and keep the old one until the new one passes. The Windows steps
are in `docs/phase2/WINDOWS_RETEST.md`. Check where a build's Iron came from
with `tools/sdk/which_iron.py`.

## Build a Fuzion SDK

```bash
python3 tools/sdk/make_fuzion_sdk.py --source /path/to/ArmorySDK-2026-2 --dest /path/to/FuzionSDK
```

What the builder does:

1. Checks that the source looks like ArmorySDK-2026-2. It prints a note for
   every patched file that differs from upstream 26.02, and for any required
   path that is missing.
2. Copies the SDK. The source is only read: its file list, sizes and
   modification times are compared before and after the copy. Python caches
   and the source's own `.git` are skipped.
3. Initialises git in the copy:
   - `armory.py` and `armory/` are tracked
   - toolchain folders (Kha, Krom, lib, nodejs, …) are git-ignored, but
     every file is recorded in `FUZION_SDK_MANIFEST.tsv` (path, size, sha256)
4. Commits the base, applies each patch with `git am` (one commit each),
   installs `fuzion_armory`, and writes `FUZION_SDK.json` (source, base,
   Fuzion commit, patch hashes).

Requires Python 3.8+ and git. Disk space: one full copy of the SDK.

Other modes:

| Command | Use |
|---|---|
| `make_fuzion_sdk.py --dest SDK --verify [--deep]` | Check a copy. Tracked files must be unchanged since the last commit, and every toolchain file present with its recorded size (`--deep`: also its sha256). |
| `make_fuzion_sdk.py --dest SDK --update-extension` | After changing `engine/fuzion_armory`, reinstall it and commit |
| `make_fuzion_sdk.py --source ORIG --dest STOCK --stock` | Unpatched, version-controlled copy: the "stock" side of the regression tests |

If a patch does not apply, for example because your installed SDK differs from
26.02, the builder stops at that patch and leaves the copy for inspection.
Upgrading the base needs your authorization (engineering rule 2).

## Use it without disturbing AV TEST

```bash
python3 tools/sdk/fuzion_profile.py --blender /path/to/goo-engine/blender --sdk /path/to/FuzionSDK --profile /path/to/fuzion-profile -- /path/to/AV_TEST-copy/av_test.blend
```

The launcher:

- gives Goo Engine separate user folders (`BLENDER_USER_*` under `--profile`)
- sets Armory's `ARMSDK` variable to the Fuzion SDK; Armory checks this
  before its own preference and before a project-local `armsdk` folder

Your normal Goo Engine profile, which AV TEST uses with the original SDK, is
not touched.

On first run, the launcher enables Armory in the new profile and saves that
profile's preferences. `--print-env sh|powershell|cmd` prints the variables,
if you prefer your own shortcut.

Open a copy or a separate branch of AV TEST in this profile. Armory writes
build folders next to the `.blend`, and saving can change the file.

## Check the toolchain

```bash
python3 tools/sdk/check_toolchain.py --sdk /path/to/ArmorySDK-2026-2 --run-versions
```

This is read-only. It lists, for your OS, the files Armory needs to compile
and run a Krom build:

- Kha, khamake, Haxe and its standard library
- krafix and kraffiti
- node, Krom and cmft

It runs `haxe --version` and `node --version` from the SDK, then prints
`Complete toolchain: YES/NO`.
