# Toon BSDF Windows run (FuzionSDK-toon-0015), 14 December 2026: passed, awaiting your closure decision

Your Windows run of M2 part 2, the Toon BSDF step (D18, SDK patch 0015),
from the Toon commit alone (no part of patch 0016).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 2,266 | 0 | 1 (documented) | 89 | 61 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-toon-0015`, built from Fuzion commit `c310395` (patches 0001–0015) |
| Test code | Fuzion commit `c310395` |
| Previous SDK | `C:\Fuzion\FuzionSDK-c18` (14 `regression.previous_fuzion_identical.*`: all PASS) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (15 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.original_unchanged`: all PASS |

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them
  (`toon-validation-0015.zip`).
- `evidence/`: the Goo | Krom | difference images of `lit_s2r_toon_forward`
  and `_deferred` in the authored state.

What it shows is in `docs/phase3/M2_STATUS.md` §14.8. AV TEST's own export
check is deferred until AV TEST exists.
