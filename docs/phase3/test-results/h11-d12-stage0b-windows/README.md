# D-12f, Stage 0b on Windows: read-only forensic evidence

**Date:** 17 December 2026 (UTC).

**Decision:** D-12f (Stage 0b), authorised by you on 17 December 2026.
You accepted it the same day: "I accept the reported D-12f Stage 0b
findings and successful Windows integrity verification."

**What this is:** your read-only PowerShell reading of ten Windows export
logs, in full rather than only their ends. It is Stage 0b of
`docs/phase3/H11_D12_DIAGNOSTIC_PLAN.md` (§4, proposed there as D-12f).
Stage 0c (`../h11-d12-stage0c-windows/`) later extended it to all 2,257
logs.

- **The ten Windows files** are your outputs, archived byte for byte
  in `windows/`. Their Windows line endings are kept.
- **Nothing was run:** no Blender, Krom, exporter or diagnostic worker.
- **The completion report** is archived unchanged as
  `D12f_Stage0b_completion_report.md`. One of its statements is
  corrected by the erratum below. The report itself is not edited.

## Scope

- **Platform:** Windows, with Goo Engine 4.4.3, PowerShell 7.7.1.
- **Results folder, only read:** `C:\Fuzion\TestResults-si-2b-r2`.
- **The ten logs:** the stock and Fuzion SDK export logs of five phases:

  | Phase | Role in Stage 0b | End state |
  |---|---|---|
  | `identity_transparent_forward` | affected | C |
  | `lit_s2r_orthoenv_forward` | affected | C |
  | `identity_sun_forward` | control | B |
  | `lit_s2r_orthosky_forward` | control | B |
  | `lit_s2r_sun_forward` | control | A |

  End states, as in the Stage 0 archive: A, nothing follows the last
  `report:` line; B, the handler-error pair `[0]:`, `[1]:` follows it;
  C, a lone `Traceback (most recent call last):` follows it.
- **Output on your machine:** `C:\Fuzion\D12Diag\stage0b\` (10 files).

## Files

| Path | What it holds |
|---|---|
| `D12f_Stage0b_completion_report.md` | The Stage 0b completion report, as delivered (see "The report's version") |
| `windows/` | The ten files of `C:\Fuzion\D12Diag\stage0b\`, byte for byte |
| `commands/` | The step scripts as I supplied them, and the packaging script (see `commands/INDEX.md`) |
| `SHA256SUMS` | This archive's manifest: every file except `README.md` and `SHA256SUMS` itself |

### `windows/`

| File | Written by | Rows | Bytes | SHA-256 | What it holds |
|---|---|---:|---:|---|---|
| `before-fingerprint.csv` | Step 2 | 1 | 159 | `8910e82e858d1a7d7fa9ca16221b25664e39496e4dde533acc6603a11adc7548` | The results folder's fingerprint before reading: file count, total bytes, newest write time |
| `log-files-before.csv` | Step 2 | 10 | 2,541 | `0c2a647846373cc8f2265489fbca64ec32f4cc8affdcf7ce469a008cf6ecaf9e` | Each log: bytes, lines, line-ending counts, UTF-8 and BOM checks, write time, SHA-256 |
| `step3-counts.csv` | Step 3 | 10 | 2,493 | `25079d8046f94f1174bc14d2212df832cd7403ba0d51ec00133743f408a7c8be` | Each log: handler-error lines, tracebacks, object dumps and related messages, with their line endings |
| `step3-lines.csv` | Step 3 | 306 | 54,679 | `8a3c17dad27c42cb37464529921dd0d63439b62abf9350aa2053b5d243f96e6a` | Each marked line: its number, ending, what follows it, and its text (profile path replaced) |
| `step4-dumps.csv` | Step 4 | 44 | 14,389 | `1765b0c0542114d60019ecbf8ec497977a40f8d33da073523e13ad77e6fb6348` | Each fallback object dump: type, repr, line endings, and what follows |
| `step4-landmarks.csv` | Step 4 | 10 | 987 | `21110549dca6a101ad53d9ca6c85ae0f84c296c2652d4b9e8460fda04d247cb4` | Each log: the `report:` line, the last handler event before it, and the World-render and cmft line positions |
| `after-fingerprint.csv` | Step 5 | 1 | 202 | `20db86cff55cf3482f9db50aa4a4066cbf87b8983bfc478c2318a0817b987563` | The fingerprint after reading, compared with Step 2 and Stage 0 |
| `log-files-after.csv` | Step 5 | 10 | 2,136 | `a677f59dd37c37791e1811f620fad2bf094ffb5574c54f7c0377081cd71bbf1a` | Each log's size, write time and SHA-256 again, compared with Step 2 |
| `stage0-csvs.csv` | Step 5 | 5 | 565 | `388ad33b914eac88289b1cc4e8d8f411ef232b6dd14cfc4c3374674201b559a0` | The five Stage 0 CSV files on your machine, compared with the archived copies |
| `SHA256SUMS` | Step 5 | 9 entries | 765 | `114038572b2e2225dedb06ce6af43c71e4bfbe0cdd42202428f73958e25730e2` | The Windows manifest of the nine files above, as written there |

## Key counts (from the files)

Stock and Fuzion give the same counts in every phase.

- **10 logs:** end states C 4, B 4, A 2.
- **Incomplete traceback headers: 20.** These are kept apart by
  position:
  - **4 at the end of a log**, one in each C log. They are 4 of the 149
    end-of-log headers tracked under H11.
  - **16 in the middle of a log.** They are not among the 149.
- **Complete tracebacks:** 38.
- **Fallback object dumps:** 44, each followed by `lost sys.stderr`:
  - 20 with `MemoryError("couldn't create BPy_rna object")`;
  - 12 `MemoryError` with an empty repr;
  - 12 `RecursionError` with an empty repr.

## Erratum (scope), 17 December 2026

The report's §3.9 (line 268) says:

> In the B and A logs, no handler error occurs during or after the World
> render.

**This holds only for the ten logs of Stage 0b.** It does not hold for
the 2,257 logs read by Stage 0c. There, 676 handler lines come after the
World render, in 114 logs (A 70, B 44) and seven phases. None is inside
the render's lines or the cmft lines. (Stage 0c report §6, "Correction
to Stage 0b"; `../h11-d12-stage0c-windows/`.)

The report is kept unchanged. This erratum is the correction.

## Items the report left open that Stage 0c answers

The report's §7 lists what remained inconclusive. Stage 0c answers three
of them across all 2,257 logs:

- **Item 1 (coverage):** Stage 0b read 4 of the 149 end-of-log headers.
  Stage 0c read all 2,257 logs, including all 149.
- **Item 6 (unclassified lines):** Stage 0c found no bare exception
  line, no `Error in sys.excepthook`, `Exception ignored in`,
  `Exception in thread` or `Fatal Python error` line, and no dump
  outside a handler event. Its only other finding was 18
  `Error: Node type ShaderNode undefined` lines in the `materials`
  phase, which are Blender report lines and not Python exceptions.
- **Item 7 (final lines of complete tracebacks):** all 8,300 complete
  tracebacks end with
  `RecursionError: maximum recursion depth exceeded while calling a Python object`.

Items 2 to 5, 8 and 9 remain open. The hypotheses T-1, T-2, T-2b, T-3
and R-11 remain formally inconclusive.

## The report's version

- **Archived:** `D12f_Stage0b_completion_report.md`, 28,272 bytes,
  SHA-256 `b4889848f15d69ea638c3431073624bf06c89c7eb8ff41802c60d09e08f945fb`.
- **What is known:** this is the text I delivered on 17 December 2026 at
  03:09:55 UTC. It was not changed afterwards. Your acceptance, at
  03:18 UTC, accepted "the reported D-12f Stage 0b findings".
- **Your decision (plan §2, Q5, 17 December 2026):** the report is
  archived unchanged, and the erratum above is kept as the correction.
- **Not independently verified:** that this exact text is the version
  you accepted. Your acceptance names the findings, not a file or a
  hash, and no other record names one. This archive therefore makes no
  claim about the accepted version beyond what is known above.
- **Its header** still says "Status: draft for your review. It is not
  in the repository." That is how it was delivered. It is kept as is.

## Provenance

- **Produced by:** the five step scripts, run by you on Windows with
  PowerShell 7.7.1. What is known about the exact text that ran is in
  `commands/INDEX.md`:
  - **Console records (your decision Q2, 17 December 2026):** you
    report that user-provided PowerShell console records exist for
    Steps 1 to 5, with evidence of reformatted commands.
  - **Only Step 3's record has reached me,** as a console paste in this
    project's conversation. It shows a reformatted text of my script.
    The records of Steps 1, 2, 4 and 5 have not been supplied here, so
    this archive does not say whether, or how, each of those steps
    differed from the supplied file.
  - **What the records are (Q4):** user-provided PowerShell output and
    execution summaries, not independently captured terminal
    transcripts. None is archived here; archiving them would need your
    separate authorisation. No missing record is reconstructed.
  - **The script hashes in `commands/`** identify the files I supplied.
    They do not verify the commands executed on Windows, and no record
    verifies those commands byte for byte.
- **Packaged by:** step W1, `commands/packaging/D12_W1_check_and_package.ps1`,
  into `C:\Fuzion\D12Diag\d12-stage0b-evidence.zip`:
  - 8,392 bytes;
  - SHA-256 `8df9f80f959a86133e810574660941f173369600a3145afc16acf0f8682e8567`.
- **W1 execution record (provided by you, not a captured terminal
  transcript):** you report that W1 ran in PowerShell 7.7.1, printed a
  code fingerprint of 16,471 characters with SHA-256
  `9b8d396cc02f120ce1a85cdbf8c1a2166bc016231688394b6f7771b0c156ada9`, and
  ended `Step W1: PASS`. The full console output is in your ChatGPT
  conversation; it is not archived here.
- **Why the zip is not archived (your decision, Q10):**
  - it holds exactly the ten files in `windows/`, so it would duplicate
    them;
  - its entries carry local modification times without a time zone.
    Next to the UTC times in the CSV files, they would reveal the Windows
    machine's time-zone offset.

  Its name, size and SHA-256 are recorded above, so a copy of the zip
  can still be checked against this record.

## Checks made

- **On Windows (Step 5):** the ten logs, the results-folder fingerprint
  and the five Stage 0 CSV files were unchanged; the fingerprint equals
  Stage 0's.
- **By you, in ChatGPT:** the zip's SHA-256 and every file inside it
  against its manifest.
- **Here, in the L1 check (17 December 2026), independently:**
  - the zip's size and SHA-256 before extraction, its CRC values, and
    no duplicate, folder, encrypted or unsafe entries;
  - each file against the Windows `SHA256SUMS`, the hashes you stated,
    the copies I already held, and Stage 0c's `evidence-files.csv`;
  - the key counts above, re-derived from the files. Each log's counts
    equal Stage 0c's row for the same log.
- **Here, in the L2 step:** each archived file against the L1 copies,
  byte for byte.

## Privacy

- **On Windows,** Steps 3 and 4 replaced the user profile path with
  `%USERPROFILE%` and the user name with `%USERNAME%`. Their checks found
  neither left in the output.
- **Here,** no profile path, email address, network path or IP address
  was found.
- **What the text still shows:** the sanitised Goo install path
  `%USERPROFILE%\Desktop\Blender\Fuzion Engine\goo-engine-experimental-4_4\…`
  (38 times, in `windows/step3-lines.csv`). The same path is already in
  other committed archives.

## How to verify

- **On Linux,** from this folder:
  - `sha256sum -c SHA256SUMS` checks this archive;
  - `(cd windows && sha256sum -c SHA256SUMS)` checks the ten files
    against the Windows manifest.
- **On Windows,** compare each file with
  `(Get-FileHash -Algorithm SHA256 <file>).Hash`, which prints the hash
  in capitals.

## Limitations

- **These are summaries,** written by the step scripts. The ten logs
  themselves stay on Windows and are not archived here.
- **The fingerprint is aggregate:** file count, total bytes and newest
  write time. The ten logs were also hashed one by one (Steps 2 and 5).
- **The exact command text that ran is not archived.** The console
  records you report for Steps 1 to 5 are not archived here, and only
  Step 3's has reached me (see `commands/INDEX.md`).
- **Blender's exit codes are unknown,** as in Stage 0.
- **The holding-back mechanism** described in the report (I-1) is
  inferred from line order. It has not been shown by a run.

## Status unchanged by this archive

- D-12's identification question is closed. D-12b and D-12c are held in
  reserve.
- H11, C25 and F3 remain open.
- Gate 2b remains accepted. Gate 2c remains blocked.
