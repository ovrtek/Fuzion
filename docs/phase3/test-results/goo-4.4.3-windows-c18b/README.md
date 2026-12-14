# C18 Windows run 2 (FuzionSDK-c18), 14 December 2026: accepted

Your retest of M2 part 2, step 1 (the C18 correction, SDK patch 0014), on
the same SDK as run 1. You approved C18's closure on this run.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 2,105 | 0 | 1 (documented) | 88 | 54 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-c18`, built from Fuzion commit `35b97e6` (patches 0001–0014) |
| Test code | Fuzion commit `7a88bc7` (`35b97e6` plus the H5/C20 harness fix `1b7b873` and the D18 record `b7f6f67`) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (14 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.c18_hook_only_for_scene_ortho_cameras`, `sdk.original_unchanged` (14180 files): all PASS |

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them.
- `evidence/c18/`: the Goo | Krom | difference images of every C18 scene in
  state `camera_forward` (the state that failed in run 1), forward and
  deferred. The full `c18.zip` (432 files, 24 MB) is not kept in the
  repository.
- `evidence/c20/`: the six `orthoworld` images (`c20.zip`): left your Krom
  capture, right the predicted sky dome (red) over the panels (black). They
  reproduce stock defect C20 in forward and deferred Krom: the dome covers
  only a ring of the orthographic view, and in forward the rest keeps an
  earlier frame.

What it shows is in `docs/phase3/M2_STATUS.md` §13.6.
