# D-12g Stage 0c: index of the PowerShell scripts

**What kind of record this is: the scripts as I supplied them, not an
execution record.**

- Each file in `as-supplied/` is the PowerShell block I gave you in this
  project's conversation on 17 December 2026. Each matches the delivered
  block exactly, apart from the file's final newline.
- **Their SHA-256 values identify the files I supplied.** They do not
  verify the commands executed on Windows. What is known about the text
  that ran is in the table below.
- **Console records (your decisions Q3 and Q4, 17 December 2026):**
  - The console records of Steps 1 and 2 were recovered and supplied to
    me on 17 December 2026. They show each command block as your
    console echoed it, with its output; what that does and does not
    establish is set out in `../README.md` (Provenance).
  - Your reports of Steps 3 to 5 reached me as summaries. No console
    record of those steps reached me.
  - All of these are user-provided PowerShell output and execution
    summaries, not independently captured terminal transcripts. None
    is archived here; archiving them would need your separate
    authorisation. No missing record is reconstructed.
- **No record verifies the executed commands byte for byte.**
- **My mock tests** of these files show their logic only. They do not
  cover the reformatted versions, or the behaviour on the real Windows
  folders.
- **Do not run these files** on the original results. They read the
  seven results folders and write to `C:\Fuzion\D12Diag\stage0c\`, which
  already exists.

## Layout

| Path | What it holds |
|---|---|
| `as-supplied/D12g_Stage0c_Step1.ps1` to `Step5.ps1` | The five step scripts, as supplied |
| `packaging/D12_W1_check_and_package.ps1` | Step W1, which checked both evidence folders and made the zips |
| `INDEX.md` | This file |

## Steps

| Step | File | Bytes | SHA-256 of the supplied file | Supplied (UTC) | Output | What is known about the text that ran |
|---|---|---:|---|---|---|---|
| 1 | `as-supplied/D12g_Stage0c_Step1.ps1` | 7,976 | `bb4033fb3563c08dcf7b29d34b0165999f12efa6149686c3c5137daa46556f52` | 03:21:23 | Nothing on disk | **Reformatted** in your ChatGPT conversation (you report). Console record supplied (12,600 bytes, SHA-256 `993d3eea41674e6227f6fed58444fe839a837e991fecc4eb88d2117b8a0512f8`), not archived. It shows the echoed text, not the exact bytes that ran |
| 2 | `as-supplied/D12g_Stage0c_Step2.ps1` | 6,649 | `1aace6e5becbd0fe2948f32ecba7d597b6de32fc100d3d7e0b3e88dbea5fbe54` | 03:25:50 | `before-fingerprints.csv`, `log-files-before.csv` | **Reformatted** in your ChatGPT conversation (you report). Console record supplied (11,240 bytes, SHA-256 `8e4cd4925f517b436fc1b6033e3fdbe977c93864f353b3eb5abd344d5c92ebaf`), not archived. It shows the echoed text, not the exact bytes that ran |
| 3 | `as-supplied/D12g_Stage0c_Step3.ps1` | 29,217 | `2a981e1afcc20be85c44b8000909d9519232e55803b0af51d5ff3ea1e0e9d4c4` | 03:51:53 | `step3-logs.csv`, `step3-anomalies.csv`, `step3-types.csv` | No reformatting reported. No console record reached me. No hash of the executed text was recorded |
| 4 | `as-supplied/D12g_Stage0c_Step4.ps1` | 47,028 | `cb13df73e5ebb2bf02fc86ee437bdcb326239a731f520f4b17e1a185daf0fc85` | 04:28:19 | the eight `step4-*.csv` files | No reformatting reported. No console record reached me. No hash of the executed text was recorded |
| 5 | `as-supplied/D12g_Stage0c_Step5.ps1` | 18,454 | `4d623584c8a6f0c690a85cc029f4c266701618b259d03cda2a56376f2e2a8ab2` | 04:48:04 | `log-files-after.csv`, `evidence-files.csv`, `after-fingerprints.csv`, `SHA256SUMS` | No reformatting reported. No console record reached me. No hash of the executed text was recorded |

**What the integrity findings rest on** is the recorded output, not the
command text:

- Step 2's two files are hashed in the final `SHA256SUMS`.
- Step 5 recomputed every Step 2 column for all 2,257 logs and matched
  them all, and matched the seven fingerprints with Step 2 and Stage 0.
- Step 1's checks were repeated by Steps 3 to 5.
- So if a Step 1 or Step 2 command differed from what I supplied, the
  later steps' agreement with its output still holds. The console
  records show the text as echoed; no record shows the exact bytes that
  produced that output.

## Packaging (step W1)

| File | Bytes | SHA-256 of the supplied file | Supplied (UTC) |
|---|---:|---|---|
| `packaging/D12_W1_check_and_package.ps1` | 17,146 | `02347d012a0c8e89f2a80d65d97a9be937d78c80725e8dc168e29493adafd6ba` | 06:06:06 |

- **What it did:** checked `C:\Fuzion\D12Diag\stage0b\` (10 files) and
  `C:\Fuzion\D12Diag\stage0c\` (17 files) against their manifests, then
  wrote one zip of each, outside both folders. A copy of the same file
  is in `../../h11-d12-stage0b-windows/commands/packaging/`.
- **Its code fingerprint:** when run, the script prints the SHA-256 of
  its own code between the outer `& {` and the closing `}`, with CR
  characters removed. For this file that is 16,471 characters,
  SHA-256 `9b8d396cc02f120ce1a85cdbf8c1a2166bc016231688394b6f7771b0c156ada9`.
  The comment lines before `& {` are not covered.
- **Execution record, provided by you (not a captured terminal
  transcript):** PowerShell 7.7.1; 16,471 characters; fingerprint
  `9b8d396cc02f120ce1a85cdbf8c1a2166bc016231688394b6f7771b0c156ada9`;
  `Step W1: PASS`. The full console output is in your ChatGPT
  conversation and is not archived here.
- **What follows from that record:** the fingerprint you report equals
  this file's. On that record, the code that ran is this file's code
  between the braces, unchanged.
- **The zip it wrote:** `C:\Fuzion\D12Diag\d12-stage0c-evidence.zip`,
  466,626 bytes, SHA-256
  `f9649f9569eb42c7f80ab4c22494d26bdca8fffecb624ad448bfcd604ce195bf`.
  It is not archived (see `../README.md`).
