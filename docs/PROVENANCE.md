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
| `fuzion_armory` exporter extension | `engine/fuzion_armory/**/*.py` | Original Fuzion code. It is imported by the patched add-on. | No | Must be GPL-2.0-compatible because it runs as part of the GPL-2.0 Armory exporter. Proposed: GPL-2.0-or-later (owner's decision). |
| `fz_twirl` GLSL | `engine/fuzion_armory/glsl/fz_twirl.glsl` | Written for Fuzion from the node's mathematical behaviour: rotate around a centre by distance × amount. It uses a rotation-matrix form, not Goo's polar (`atan`/`cos`/`sin`) code. The author **had read** Goo's `gpu_shader_material_twirl.glsl` before writing it, so this is an independent rewrite, not a clean-room one. The function is five lines of standard maths. | **Yes**: the exporter copies it into generated material shaders. | Proposed: zlib, to match Armory's runtime (owner's decision). |
| `FuzionProbe` trait | `engine/haxe/FuzionProbe.hx` | Original Fuzion test code. It only uses public Iron/Kha APIs plus three private Iron input listeners. | Only in test builds made by the harness | Proposed: zlib |
| Test and parity tools | `tools/**` | Original Fuzion code. Includes `tools/baseline/armpack_read.py`, a Python reader for ArmPack written from the format as Iron's `ArmPack.hx` decodes it, and the Iron loader test (`tools/tests/iron_loader/`). That test compiles the SDK's own Iron and Kha sources at run time and stores none of them. | No | Proposed: MIT or zlib (owner's decision). The headers of `armpack_read.py`, `krom_runner.py` and `which_iron.py` say MIT, pending that decision. |
| Headless Krom runner and stand-in converters | `tools/tests/headless_krom/` | Original Fuzion code. The runner implements the Krom JavaScript API surface as Kha's Krom backend calls it (names and arguments as Kha's Krom backend and the SDK's armorcore sources use them); no Krom, armorcore or Kinc code is copied. The stand-ins copy files; the real krafix, kraffiti and oggenc are not included or run. | No | Tools licence (open item below) |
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
Fuzion's shader. None of that code is stored in this repository, in a Fuzion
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
- **Before redistributing a Fuzion SDK**, keep the licence files that
  ArmorySDK-2026-2 includes and add this file. The patch series must remain
  available in source form (GPL).
