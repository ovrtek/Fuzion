# Shader Info gate 2b, Windows run 2 (R2: FuzionSDK-si-2b, D21 on), 15 December 2026: accepted; gate 2b CLOSED

Your second Windows run of Shader Info gate 2b (M2 part 2, step 5: light
groups in Shader Info; D26, D27, D28), after the run 1 test-code fixes
(`../goo-4.4.3-windows-si-2b/`). It reported 0 failures on the Fuzion SDK,
and your manual Krom record was made in the same procedure. You **formally
accepted and closed gate 2b** (15 December 2026; `docs/phase3/M2_STATUS.md`
§17.11).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy | Exit code |
|---|---|---|---|---|---|---|---|
| 5,359 | 0 | 1 (documented) | 110 | 136 | 0 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-si-2b`, built for run 1 from `main` at `c341804` (`c34180451758c8ba6effe52ec1536d7683a3b8fb`; patches 0001–0016 unchanged since `35a7a07`; gate 2b engine of `67b9536`), reused unchanged |
| Test code | `97a69e5` (`97a69e5c01a89a46102ca1242afb3da4840710ac`) on `main`, with the run 1 fix `f3c9c1c` |
| Previous SDK | `C:\Fuzion\FuzionSDK-si-2a-r2` (accepted gate 2a), only read: 135 of 135 `regression.previous_fuzion_identical.*` PASS |
| Goo Engine | 4.4.3 (build hash `7a0e01b766a9`) |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU (`runtime.gpu`: 46 runs where the adapter was identified, all on it) |
| cmft | D21: OpenCL off in the harness's own Blender profile, in all 425 exports (`sdk.cmft_mode` PASS); `regression.radiance_maps_reproducible` PASS: 2,992 of 2,992 radiance maps byte-identical in 280 export pairs. This validates the CPU path only, not Armory's default OpenCL path |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (16 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_copy_intact_after_run`, `sdk.original_unchanged` (14,180 files), `sdk.previous_fuzion_unchanged` (15,432 files, git status clean): PASS |

The one skip is the documented `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`
(the GLSL atlas simulation limit; the Krom vs Goo atlas comparison passes).

## The 3 checks that failed in run 1

- `runtime.fuzion.lit_s2r_infogroups_{forward,deferred}.state_solo_grplost`:
  PASS, "0.000% of pixels changed: the same image as authored, as
  expected". GrpLost shares no light group with any Shader Info node; the
  check now fails if the picture changes.
- `infogroups.sessions.identical_exports`: PASS, 122 compiled files byte
  for byte; the world's env map JPEG `env_S2R_World.jpg` equal but for
  Blender's stamp fields, image data byte for byte (session B:
  `Blender:Date`, `Blender:File`; session C: also the three render-time
  fields).

## Light groups (D26) and the warnings (D27, D28)

- **Rendering**, forward (JSON) and deferred (binary), 8 light states each
  (`parity.s2r.lit_s2r_infogroups_*`, 12 PASS): Krom vs Goo, Krom vs the
  analytic reference, Goo vs the analytic reference and the generated GLSL
  vs the analytic reference, with the gate 2a thresholds (mean ΔE_OK at
  most 1.0, at most 1.0 % of pixels over ΔE_OK 2 outside the 3 px
  shadow-edge band). Goo vs analytic: worst mean 0.0017. Krom vs Goo:
  worst mean 0.6791 (`point_moved`), worst 0.8358 % of pixels over
  threshold (`sun_turned`). **This is the smallest margin of the gate 2b
  comparisons.** The differing pixels sit mostly on sphere edges,
  strongest in the first column (see `evidence/`). The generated shaders
  show the same numbers against the analytic reference, in R2 (0.6687 and
  0.8365 %) and in the local runs (0.6686 and 0.8365 %). So Krom draws
  what Armory's generated shaders compute; the remaining difference is
  between those shaders and Goo. Not investigated further; nothing was
  changed.
- **Light contributions** (`infogroups.<scene>.contribution`, both paths):
  sources analytic, GLSL, Goo and Krom. Each solo light changes the
  Diffuse Shading spheres it reaches by at least 20 % of their pixels. It
  changes nothing whose node leaves it out, and no Cast Shadows surface
  that takes it without its shadows (at most 1 %).
- **Goo's own sessions** (`infogroups.<scene>.goo_session_sets`, both
  paths): the bits Goo Engine stored for its renders give the same shared
  light and shadow groups as the canonical sets, for 25 owners and 5
  lights. Its numberings of the single-name groups were `g031` 37, `g040`
  22, `g080` 75 (forward render session) and 35, 4, 10 (deferred).
- **Export sessions** (`infogroups.sessions.numberings_differ`): 3
  different stored numberings among 3 export sessions, written by Goo
  Engine itself in these runs: `g031`/`g040`/`g080` at 31/5/17, 23/54/31
  and 5/26/72. So cross-session independence is **shown with real Goo
  numberings**, not only with the controlled permutations; those stay
  separate evidence (`unit.LightGroups.test_exports_identical_across_session_numberings`).
- **Stale bits and the `.blend`** (`stale_bits_warning`,
  `properties_unchanged`, all four group scenes): stored bits agree with
  the names, so there is no warning. Names and flags are unchanged, and
  each `.blend` is unchanged. The stored bits changed in the session,
  recorded only: Goo resyncs them itself.
- **Negative controls:** `shaderinfo.lit_s2r_infogroups_{forward,deferred}.negative_controls`,
  160 comparisons each, every one rejected; `negative_controls_cover_every_rule`
  PASS.
- **D27:** `groups.<scene>.m3_warnings` PASS in all four scenes. Each
  scene gives 2 warnings, one per affected material, naming excluded
  lighting and excluded shadows separately. The material Goo lights the
  same is not named. Two of the scenes have no Goo nodes
  (`identity_groups_*`); their exported files are still stock-identical
  (`regression.identical_output.*` 145 of 145).
- **D28:** `shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks`
  PASS. The two light-group materials give no fallback warning, and their
  shaders equal their twins'. Self Shadows (gate 2c) and Shadow ID are
  still warned, naming the material and the node.
- **`perf.info_groups_cost`** (INFO; Shader Info with light groups,
  `fz_shader_info_g`, half the lights in a named group without their
  shadows, against without; mean; RTX 5070 Laptop GPU):

  | Lights | Forward | Deferred |
  |---|---|---|
  | 1 | +0.004 ms (0.958 → 0.962) | +0.002 ms (1.103 → 1.105) |
  | 4 | +0.112 ms (3.137 → 3.249) | −0.020 ms (3.349 → 3.330) |
  | 16 | +0.186 ms (13.445 → 13.632) | +0.170 ms (13.551 → 13.721) |

## The manual Krom record

`krom-notes-si-2b-r2.txt`, made with step 6 of
`WINDOWS_M2P2_SI_2B_R2.md`, is archived as you wrote it; only the line
endings were converted to LF. It records:

- PowerShell 7.7.1, 300-frame hold, about 8 seconds per state as
  observed;
- `lit_s2r_infogroups_forward` and `_deferred`: seven lighting-group
  columns;
- `lit_s2r_info_forward`: spheres and a ground plane lit by several
  lights;
- in all three scenes: the lighting changed as expected, the window
  closed by itself with Krom exit code 0, and there was no black screen,
  artefact or error;
- preservation:
  - the results folder's fingerprint was unchanged before and after
    (56,825 files, 7,135,341,781 bytes);
  - `SDK copy intact: YES`;
  - no `stderr.txt`.

These are your observations of the live windows. Nothing in them was
reconstructed from the captures.

## Found in the export logs: Goo Engine's light-group script overflows (H11)

The export logs (`export-logs/`) show an error that no check reports.
Goo Engine's own startup script `goo_engine_light_groups.py` fails in its
`depsgraph_update_post` handler with `RecursionError: maximum recursion
depth exceeded` (in `sync_light_groups` → `map_bits`). It is followed by
`MemoryError("couldn't create BPy_rna object")` and `lost sys.stderr`.

- **When:** not established. *(Corrected 16 December 2026: this said
  "while the harness builds the group scenes, before the export".)* The
  log's line order is not the order of events: the harness's own prints
  are buffered and appear in one block, after errors and export output.
- **Which handlers:** mostly Goo's handler (`depsgraph_update_post[0]`).
  In each `identity_groups` log, Armory's own handler
  (`depsgraph_update_post[1]`) also fails 4 times, with no traceback.
- **Where:** all ten logs. There are 16 handler errors in each infogroups
  and session log, 10 in each `identity_groups` log, and 2 in each
  `groups_s2r` and `info_fallback` log. *(Corrected 16 December 2026:
  this gave 9, 4 and 2, which counted only `RecursionError`s.)*
- **Effect on the results: none found.** After it, the stored bits in
  every session agree with the names (`stale_bits_warning`), and the bits
  Goo used for its renders give the canonical sets (`goo_session_sets`).
  The exporter reads Goo's named groups, not the stored bits (D26), and
  every comparison passes.
- **Lost messages.** *(Corrected 16 December 2026: this said only that
  later errors "might not be printed".)* `lost sys.stderr` is not
  permanent: full tracebacks are printed after it in the infogroups logs.
  But some messages are lost entirely: in each `identity_groups` log, 4
  error headers have nothing after them. So the log gives a lower bound,
  and a clean log is not proof that no Python error occurred.
- **Never seen here:** the Linux suites use stand-in properties without
  Goo's script. The `info_fallback` scenes existed in gate 2a too, so the
  same errors probably occurred there unnoticed. Gate 2a's packages held
  no export logs, so this cannot be checked.

Recorded as **H11, open**. The leading hypothesis, from source reading
only, is that Goo's handler and Armory's handler re-enter each other:
Goo's handler rewrites the bits on every update, and Armory's handler
then re-evaluates the depsgraph inside the same callbacks. If that is
right, it is not specific to the harness. The diagnostic proposal is
`docs/phase3/H11_DIAGNOSTIC_PLAN.md`; no fix is authorised.

## Files

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them
  (`si-2b-r2-validation.zip`).
- `krom-notes-si-2b-r2.txt`: your manual Krom record (line endings only).
- `export-logs/`: the ten light-group scenes' export logs. **The only
  change:** the user-profile part of Goo Engine's path (`C:\Users\<name>\`)
  is replaced with `%USERPROFILE%\` (164 places), so your Windows user name
  is not in the repository.
- `evidence/` (Goo | Krom | difference, 512 × 512):
  - `lit_s2r_infogroups_forward.krom_vs_goo.authored.sbs.png`
  - `lit_s2r_infogroups_forward.krom_vs_goo.sun_turned.sbs.png` (the
    largest share over threshold, 0.8358 %)
  - `lit_s2r_infogroups_forward.krom_vs_goo.solo_grppoint.sbs.png`
  - `lit_s2r_infogroups_forward.krom_vs_goo.solo_grpspot.sbs.png`
  - `lit_s2r_infogroups_deferred.krom_vs_goo.solo_grppoint2.sbs.png`
  - `lit_s2r_infogroups_deferred.krom_vs_goo.solo_grplost.sbs.png` (the
    same image as authored)

Not archived: the other 765 comparison files of the package
(`parity-s2r-info/`); they stay in your package and results folder.
