# C18 Windows run 1 (FuzionSDK-c18), 14 December 2026

Your first Windows run of M2 part 2, step 1 (the C18 correction, SDK patch
0014): `FuzionSDK-c18` (patches 0001–0014), checkout `35b97e6`, Goo Engine
4.4.3, Krom on Direct3D 11.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK |
|---|---|---|---|---|---|
| 2,000 | 14 | 1 (documented) | 87 | 52 | 14 |

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them.
- `evidence/c20_prediction.json`: per C18 scene and state, the sky-dome
  pixels predicted from Iron's dome mesh against the world-colour pixels of
  your Krom captures, and (forward) the empty pixels that hold the previous
  state's frame. Made with `tools/investigations/c20_sky_dome.py`.
- `evidence/c20_orthoclip_camera_forward.png`: `orthoclip`, state
  `camera_forward`. Top row forward, bottom row deferred; columns: Goo, Krom,
  the prediction (red: sky dome; grey: empty elsewhere; black: panels).
- The Krom captures of `orthoclip` (forward and deferred, three states) are
  kept as unit-test fixtures in `tools/tests/fixtures/c20/`.

The two causes (harness defect H5 and stock defect C20) and the fix are in
`docs/phase3/M2_STATUS.md` §13.2–13.3. The retest on the same SDK:
`docs/phase3/WINDOWS_M2P2_C18_RETEST.md`.
