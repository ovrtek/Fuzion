# C20 Windows run 2 (FuzionSDK-c20-0016, D21 on), 15 December 2026: passed; automated validation accepted

Your second Windows run of M2 part 2, step 3: the C20 World background for
orthographic scene cameras (D19, D20, SDK patch 0016), with D21 on
(`--cmft-opencl-off`). You accepted it and closed the D19/D20 milestone on
15 December 2026.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy |
|---|---|---|---|---|---|---|
| 3,943 | 0 | 1 (documented) | 102 | 99 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-c20-0016`, built from Fuzion commit `35a7a07` (the merge of `4532a48`; patches 0001–0016), reused unchanged from run 1 |
| Test code | Fuzion commit `2d70756` (`2d707564cad5edfb1de87a55b4b325fb32f9f9cf`), `main` |
| Previous SDK | `C:\Fuzion\FuzionSDK-toon-0015`, built from `c310395` (17 `regression.previous_fuzion_identical.*`: all PASS) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU (`runtime.gpu`: every run where the adapter was identified) |
| cmft | D21: OpenCL off in the harness's own Blender profile, in all 227 exports (`sdk.cmft_mode` PASS) |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (16 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.original_unchanged` (14,180 files), `sdk.previous_fuzion_unchanged` (15,413 files), copies intact: all PASS; `sdk.envmap_generator_identical` (INFO): identical, `make_world.py` differs only by patch 0016, outside the radiance-map code |

Files:

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them
  (`c20-validation-0016b.zip`).
- `envmap-repeat-cpu/`, `envmap-repeat-cpu-sky/`: the retest's step 6,
  `envmap_repeat.py --modes cpu --runs 6` on the gameplay world and on the
  Nishita sky world that differed by 4 levels in run 1. Both: cmft's `.hdr`
  output identical in all 6 runs, the radiance JPEGs identical in every run,
  all mip-0 faces filtered on the CPU (0 GPU, 6 CPU in every run), kraffiti
  deterministic (the same `.hdr` gave the same `.jpg` 5 times); for the
  gameplay world, both exports' maps were reproduced by every run.
- `evidence/` (Goo | Krom | difference):
  - `lit_s2r_orthoenv_forward.krom_vs_goo.camera_turned.sbs.png` and
    `lit_s2r_orthoenv_deferred…`: an environment-image World after the
    orthographic camera turns, setting on.
  - `lit_s2r_orthoenvoff_forward.krom_vs_goo.camera_turned.sbs.png`: the
    same with the setting off, stock C20 (the negative control; INFO by
    design).
  - `lit_s2r_orthofilltransparent_forward.krom_vs_goo.camera_forward.sbs.png`:
    Film > Transparent, after the camera moves forward (the C23 test
    workaround: Radiance off in that scene).
  - `lit_s2r_orthosky_deferred.krom_vs_goo.camera_moved.sbs.png`: a
    Nishita sky in a deferred project. Krom draws Armory's own sky model,
    so this comparison is INFO; the checks that gate are
    `c20.lit_s2r_orthosky_*.world_pass` and `.open_view` (the World pass
    draws one sky colour along the camera's forward axis, and it changes
    when the camera turns, not when it moves): both PASS.

The only skip is `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic` (the
GLSL check does not model the shadow-map atlas; the atlas scene's Krom vs
Goo comparison passes). There were no `regression.envmap_cmft_jitter` lines
and no `stderr.txt` from any Fuzion run.

The analysis and the performance numbers are in `docs/phase3/M2_STATUS.md`
§15.14. Run 1 is in `../goo-4.4.3-windows-c20/`.
