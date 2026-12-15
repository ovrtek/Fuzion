# Shader Info gate 2a, Windows run 1 (FuzionSDK-si-2a, D21 on), 15 December 2026: failed; not accepted

Your first Windows run of Shader Info gate 2a (M2 part 2, step 4: Shader
Info's Diffuse Shading, Cast Shadows, Half-lambert factor and Ambient
Lighting outputs, with the D25 fallbacks). You did not accept it: 15
failures on the Fuzion SDK. It is kept as the failure baseline for the
corrected run (`docs/phase3/M2_STATUS.md` §16.9).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy |
|---|---|---|---|---|---|---|
| 4,948 | 15 | 1 (documented) | 109 | 127 | 15 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-si-2a`, built from Fuzion commit `e4b8e89` (`e4b8e893cdd49e4cb29de80bc24b4de726930887`; patches 0001–0016, engine as in gate 2a commit `dba54e7`) |
| Test code | the same commit, `main` |
| Previous SDK | `C:\Fuzion\FuzionSDK-c20-0016`, built from `35a7a07` (104 of 105 `regression.previous_fuzion_identical.*` PASS) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU (`runtime.gpu`: 39 runs where the adapter was identified) |
| cmft | D21: OpenCL off in the harness's own Blender profile, in all 367 exports (`sdk.cmft_mode` PASS); `regression.radiance_maps_reproducible` PASS: 2,508 of 2,508 radiance maps byte-identical in 236 export pairs |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (16 patches), `sdk.original_unchanged` (14,180 files), `sdk.previous_fuzion_unchanged` (15,430 files, git status clean): PASS |

## The 15 failures and their causes

**14 D25 warning failures** (12 × `shaderinfo.<scene>.no_fallback_warnings`,
2 × `shaderinfo.info_fallback_<path>.d25_fallbacks`). Cause: a defect in
the gate 2a exporter code (`engine/fuzion_armory/nodes/shader_info.py`).
It decided whether a material, a node or a light was outside Goo's default
light group by comparing the stored group bits with `(0, 0, 0, 1)`, the
value in Goo's source. Your Goo Engine 4.4.3 stores the default group as
`(0, 0, 0, -2147483648)` (bit 31 of the last integer, read back signed),
and the first named group as `(1, 0, 0, -2147483648)`. Every material and
light was therefore reported as outside the default group. The legitimate
warning about the light `Key` in the named group `Fuzion Rim` was there;
the extra parts of the warning were wrong. Fixed in commit `7094a92`
(details in `M2_STATUS.md` §16.9).

**1 previous-SDK identity failure** (`regression.previous_fuzion_identical.materials`):
`build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeShaderToRGB_mesh.vert.glsl`
is no longer written. Cause: a gap in the test harness (H10), not an export
regression. The newly translated Shader Info coverage material writes a
vertex shader whose text is identical to Shader to RGB's, and Armory keeps
only one file per identical shader. This run already showed that the two
texts are identical (`cov_ShaderNodeShaderToRGB_data.json` was explained as
a shared shader name); only the old file's absence was left unexplained.
Fixed in commit `6d0a772`.

## What passed

- Shader Info parity in every gate 2a scene: Krom vs Goo, Krom vs the
  analytic reference, Goo vs the analytic reference and the generated GLSL
  vs the analytic reference (`parity.s2r.lit_s2r_info*`), apart from the
  documented INFO comparison of `lit_s2r_infoenv_forward` (Ambient Lighting
  under an environment-image world: Armory's harmonics, not Goo's probe).
- Toon threshold checks, Shader Info translation checks, stock rejection
  checks, and the negative controls (averaged Half-lambert, spot cone
  ignored, shadowed Diffuse Shading, World Strength ignored), each rejected.
- The worlds of the Shader Info scenes have Background Strength 2: Krom vs
  Goo passed there, the first runtime measurement of lit-node world
  lighting with a Strength other than 1 (C21). Stock C21 is still
  unmeasured.
- 104 of 105 previous-SDK export comparisons.
- D21, the radiance-map reproducibility check and the SDK integrity checks.
- `perf.info_cost` (INFO), RTX 5070: Shader Info toon vs Shader to RGB toon,
  between −0.146 and +0.037 ms mean at 1, 4 and 16 lights, forward and
  deferred (no measurable cost).

Not included: `krom-notes.txt` (your notes on the Krom windows) and any
`stderr.txt`; none was written.

## Files

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them
  (`si-2a-validation.zip`).
- `evidence/` (Goo | Krom | difference):
  - `lit_s2r_info_forward.krom_vs_goo.authored.sbs.png`
  - `lit_s2r_info_deferred.krom_vs_goo.sun_turned.sbs.png`
