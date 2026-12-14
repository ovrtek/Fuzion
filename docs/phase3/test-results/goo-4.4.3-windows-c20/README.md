# C20 Windows run 1 (FuzionSDK-c20-0016), 14 December 2026: not accepted, 78 failures

Your first Windows run of M2 part 2, the C20 World background (D19, D20,
SDK patch 0016).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy |
|---|---|---|---|---|---|---|
| 3,801 | 78 | 1 (documented) | 102 | 108 | 76 | 2 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-c20-0016`, built from Fuzion commit `35a7a07` (the merge of `4532a48`; patches 0001–0016) |
| Test code | Fuzion commit `35a7a07` |
| Previous SDK | `C:\Fuzion\FuzionSDK-toon-0015` (17 `regression.previous_fuzion_identical.*`: all PASS) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (16 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.original_unchanged` (14180 files), `sdk.previous_fuzion_unchanged` (15413 files): all PASS; `sdk.envmap_generator_identical`: identical, `make_world.py` differs only by patch 0016 |

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them
  (`c20-validation-0016.zip`).
- `evidence/`:
  - `lit_s2r_orthoenv_forward.krom_vs_goo.authored.sbs.png`: Goo | Krom |
    difference in the authored state. Both draw the environment image
    alike; the open-view check failed because the image the test wrote was
    sRGB-encoded (H7).
  - `lit_s2r_orthoenvoff_forward.camera_turned.krom_vs_dome.png`: the
    setting off, stock C20.
  - `lit_s2r_orthosky_forward.krom_vs_goo.authored.sbs.png`: a one-colour
    authored frame, which is the correct image there (H9).

The causes of the 78 failures (C23, H7, H8, H9, cmft's radiance maps) are
in `docs/phase3/M2_STATUS.md` §15.8–15.9. The retest procedure is
`docs/phase3/WINDOWS_M2P2_C20_RETEST.md`.
