# Shader Info gate 2a, Windows run 2 (R2: FuzionSDK-si-2a-r2, D21 on), 15 December 2026: accepted; gate 2a CLOSED

Your second Windows run of Shader Info gate 2a (M2 part 2, step 4: Shader
Info's Diffuse Shading, Cast Shadows, Half-lambert factor and Ambient
Lighting outputs, with the D25 fallbacks), after the run 1 fixes. You
**accepted the automated validation**: 0 failures on the Fuzion SDK, and all
15 failures of run 1 resolved. The record of what the live Krom windows
showed was not in the R2 package; you made it afterwards with
`docs/phase3/WINDOWS_M2P2_SI_2A_KROM_VIEW.md` (`krom-notes-si-2a-r2.txt`,
below) and then **formally accepted and closed gate 2a** (15 December 2026;
`docs/phase3/M2_STATUS.md` §16.13).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy |
|---|---|---|---|---|---|---|
| 4,970 | 0 | 1 (documented) | 109 | 127 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-si-2a-r2`, built from Fuzion commit `94878f8` (`94878f8d4fb34ab4c28e4944c44e583ae494ccf7`; patches 0001–0016 unchanged since `35a7a07`; extension with the D25 fix `7094a92`) |
| Test code | the same commit, `94878f8` on `main` (harness fix H10 `6d0a772`, scene values `15f0608`) |
| Previous SDK | `C:\Fuzion\FuzionSDK-c20-0016`, built from `35a7a07`, only read: 105 of 105 `regression.previous_fuzion_identical.*` PASS |
| Failure baseline | `C:\Fuzion\FuzionSDK-si-2a` and run 1's results (archived in `../goo-4.4.3-windows-si-2a/`), kept unchanged |
| Goo Engine | 4.4.3 (folder `goo-engine-experimental-4_4`) |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU (`runtime.gpu`: 39 runs where the adapter was identified, all on it) |
| cmft | D21: OpenCL off in the harness's own Blender profile, in all 367 exports (`sdk.cmft_mode` PASS); `regression.radiance_maps_reproducible` PASS: 2,508 of 2,508 radiance maps byte-identical in 236 export pairs. This validates the CPU path only, not Armory's default OpenCL path |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (16 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_copy_intact_after_run`, `sdk.original_unchanged` (14,180 files), `sdk.previous_fuzion_unchanged` (15,430 files, git status clean): PASS |

The one skip is the documented `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`
(the GLSL atlas simulation limit; the Krom vs Goo atlas comparison passes).

## The 15 checks that failed in run 1

- `shaderinfo.<scene>.no_fallback_warnings`: 12 of 12 PASS. Materials,
  nodes and lights in Goo's default group give no warning.
- `shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks`: PASS. Each of
  the four fallback materials (`S2R_InfoSelfShadows_Mat`,
  `S2R_InfoMatGroups_Mat`, `S2R_InfoOwnGroups_Mat`, `S2R_InfoShadowID_Mat`)
  "warned as expected", naming the material and the node, and its shaders
  equal its twin's (the fallback is the documented one). Stored bits, recorded
  as information only: `Key (1, 0, 0, -2147483648)`,
  `Sun (0, 0, 0, -2147483648)`.
- `regression.previous_fuzion_identical.materials`: PASS, 404 files identical
  to `FuzionSDK-c20-0016`'s export. The only allowances are the newly
  translated Shader Info coverage material's files and
  `cov_ShaderNodeShaderToRGB_mesh.vert.glsl`, no longer written because
  Armory reuses the identical `cov_ShaderNodeShaderInfo_mesh.vert.glsl` (H10).

## Your Goo Engine's light-group encoding (confirmed)

`goo-light-groups-script.txt` is your step 3 record, converted from UTF-16
to UTF-8. **The only change:** the user-profile part of the path
(`C:\Users\<name>\`) is replaced with `%USERPROFILE%\`, so your Windows user
name is not in the repository. The sha256 is that of the script file in your
Goo Engine folder (`6FC320FB…F532`), not of this record. The lines read:

```
16: SIZEOF_INT = 32
17: MAX_LIGHT_GROUP_BIT = 127
22:     mask = 1 << (bit % SIZEOF_INT)
```

The four Goo source branches checked have `mask = 1 << ((bit + 1) % SIZEOF_INT)`.
Your build's line puts the default group (bit 127) on bit 31 of the last
integer, read back signed as `-2147483648`, and the first named group (bit 0)
on `x = 1`: exactly the stored bits run 1 found. The corrected exporter reads
Goo's named groups, not the bits, so it gives the same warnings under both
encodings (`M2_STATUS.md` §16.9).

## What passed

- **Shader Info rendering**, every gate 2a scene, forward and deferred
  (`parity.s2r.lit_s2r_info*`: 63 PASS, 1 INFO): Krom vs Goo, Krom vs the
  analytic reference, Goo vs the analytic reference, and the generated GLSL vs
  the analytic reference. Krom vs Goo, worst mean ΔE_OK per scene: `info`
  0.0404 (5 states), `infospot` 0.0231, `infowindow` 0.0252, `infodim`
  0.0258, `infomany` 0.0267, `inforig` 0.0525. `lit_s2r_infoenv_forward`
  stays INFO by design (Ambient Lighting under an environment-image world:
  Armory's harmonics, not Goo's probe; worst mean 0.1626).
- **`shaderinfo.*`:** 57 PASS (translation, toon thresholds, stock rejection,
  negative controls, D25 warnings and fallbacks).
- **World Background Strength 2** in the Shader Info scenes: Krom vs Goo
  passed for lit-node world lighting (C21, lit-node path). Stock C21 stays
  unmeasured.
- **Earlier milestones:** the Toon, C18, C20, D13, D15 and identity checks
  all pass; 105 of 105 previous-SDK comparisons.
- **`perf.info_cost`** (INFO; Shader Info toon vs Shader to RGB toon, mean;
  RTX 5070 Laptop GPU):

  | Lights | Forward | Deferred |
  |---|---|---|
  | 1 | +0.003 ms (0.950 → 0.953) | −0.019 ms (1.117 → 1.098) |
  | 4 | +0.103 ms (3.127 → 3.229) | +0.082 ms (3.214 → 3.295) |
  | 16 | +0.016 ms (13.585 → 13.601) | −0.021 ms (13.621 → 13.600) |

## The manual Krom record (added after the run)

- **Not in the R2 package:** `krom-notes.txt`. Part of the reason was an
  error in my R2 procedure: its step 5 said the lights change "every few
  seconds", but in the automated run each Shader Info window steps through
  its light states a few frames apart and closes after about 1.5 seconds,
  too fast to watch.
- **Made afterwards:** `krom-notes-si-2a-r2.txt`, your notes from the
  viewing procedure (`WINDOWS_M2P2_SI_2A_KROM_VIEW.md`): the eight Shader
  Info games R2 built, run from copies in `C:\Fuzion\KromView-si-2a-r2`
  with each light state held for 300 frames. Archived as you wrote it
  (line endings converted to LF only). It records PowerShell 7.7.1, about
  6 seconds per state as you observed it, and for every scene: geometry
  shown, lighting changed, the window closed normally with exit code 0, no
  black screen, artefact or error. Preservation: the results folder's
  fingerprint was unchanged (48,702 files), `SDK copy intact: YES`, and no
  `stderr.txt`.
- **What the record is:** your observation of the live windows. It does not
  replace the automated captures, and nothing in it was reconstructed from
  them.
- `stderr.txt` in the R2 run: none was written.

## Files

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them
  (`si-2a-r2-validation.zip`).
- `goo-light-groups-script.txt`: your step 3 record (see above for the one
  change).
- `krom-notes-si-2a-r2.txt`: your manual Krom record (see above).
- `evidence/` (Goo | Krom | difference):
  - `lit_s2r_info_forward.krom_vs_goo.authored.sbs.png`
  - `lit_s2r_infospot_forward.krom_vs_goo.authored.sbs.png`
  - `lit_s2r_infowindow_forward.krom_vs_goo.authored.sbs.png`
  - `lit_s2r_infodim_deferred.krom_vs_goo.dim_recoloured.sbs.png`
  - `lit_s2r_infomany_forward.krom_vs_goo.ring_moved.sbs.png`
  - `lit_s2r_inforig_forward.krom_vs_goo.pose_held.sbs.png`
