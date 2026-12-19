# F3-A corrected Linux validation (F3A-11), 18 December 2026: accepted

The two full Linux suites of the corrected F3-A validation
(`docs/phase3/F3_A_DESIGN.md` §13.4). You accepted the corrected Linux
functional validation on 18 December 2026, within its tested scope
(`docs/phase3/M2_STATUS.md` §17.26). The Windows run that closed F3 is in
`../goo-4.4.3-windows-f3a/`.

| Suite | Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy |
|---|---:|---:|---:|---:|---:|---:|---:|
| `blender-4.4.0/` (06:33–07:21 UTC) | 4,384 | 0 | 152 | 73 | 111 | 0 | 0 |
| `blender-4.5.17-LTS/` (07:21–08:08 UTC) | 4,381 | 0 | 155 | 73 | 111 | 0 | 0 |

- **SDKs:** `FuzionSDK-f3a` (patches 0001–0016 and 0018) against
  `FuzionSDK-si-2b`, with `--cmft-opencl-off` (D21). Each suite has the
  same 476 F3 checks.
- **Run settings:** bpy 4.4.0 and 4.5.17 as Python modules (no Goo Engine
  nodes); target Krom, compiled, not run (headless, stand-in shader and
  image tools); world probes off. Krom rendering, Goo Engine and the
  NVIDIA GPU were covered by the Windows run only.
- **`-dirty` commit:** the records name `b3ab4547…-dirty`, because the
  F3-A implementation and the corrected harness were not yet committed
  when the suites ran (branch `claude/f3a-implementation`). The tested
  files' SHA-256 are recorded in `F3_A_DESIGN.md` §13.4 and §13.6. They
  are the files committed at `b7584c2`: `run_tests.py` `8ec5b328…`,
  `unit_tests.py` `308c2d3e…`, `f3_checks.py` `3be75bdc…`,
  `c27_compare.py` `b482150b…`, `fuzion_baseline.py` `39929504…`, patch
  0018 `8f583846…`, `hooks.py` `39d70225…`, `shader_info.py` `8fadca38…`
  (checked 19 December 2026).
- **Paths:** the records name the session scratchpad (`/tmp/claude-0/…`),
  which is not kept. They contain no personal data.

## Files

| File | SHA-256 |
|---|---|
| `blender-4.4.0/results.json` | `c7bab36b9ff4f0c179afe9f79d4a711631b16f0ca456921d6f8c52e60dfab0fb` |
| `blender-4.4.0/RESULTS.md` | `a5ded3070f39a1ada3f01e80e9877a7a4b04620669fc22dd6ce49cf0b39a7963` |
| `blender-4.4.0/junit.xml` | `c0b8532e70381cbb0af4a2a228785a001f505f967076a2db191b53fe51b8afa6` |
| `blender-4.5.17-LTS/results.json` | `27dbc75e20d12931c1f144910529228a644b74efa7b23093a317e780afbf7df4` |
| `blender-4.5.17-LTS/RESULTS.md` | `43dc1e9193d5e058fbc270b2da67b6ab107097e2a608b9b15f0ed1ce8c6f247e` |
| `blender-4.5.17-LTS/junit.xml` | `818f36bf9853447052b2406b1eeb6aa6b4696f4067137b1d3c685438a5483427` |

Each file is byte-identical to its entry in the accepted evidence package
`F3A-Corrected-Linux-Validation-Evidence.zip` (SHA-256
`7f658aa7bf499849d2ab8ad5a0f8fb2db57e3985693d83a062f92fed6db2d2db`,
17,316,250 bytes). That package, kept outside the repository
(`F3_A_DESIGN.md` §14.12), also holds the logs, reports and harness
records of both suites.

`.gitattributes` (`* -text`) stops Git from converting line endings in
this folder, so a checkout with `core.autocrlf=true` gets the bytes these
hashes name. `SHA256SUMS` lists every file in the folder except itself:

```bash
sha256sum -c SHA256SUMS
```
