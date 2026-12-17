# D-12g, Stage 0c on Windows: read-only forensic evidence

**Date:** 17 December 2026 (UTC).

**Decision:** D-12g (Stage 0c), authorised by you on 17 December 2026.
You accepted it the same day: "D-12g Stage 0c: ACCEPTED and COMPLETE."
You closed D-12's identification question with this conclusion:

> All 149 incomplete end-of-log traceback headers are structurally
> linked, by log ordering and counts, to earlier
> `depsgraph_update_post[0]` exception-print failures. The
> buffering/release mechanism remains inferred rather than
> experimentally demonstrated.

**What this is:** your read-only PowerShell audit of all 2,257 Windows
export logs in the seven results folders of Stage 0. It extends
Stage 0b (`../h11-d12-stage0b-windows/`, plan §4) from ten logs to every
log.

- **The 17 Windows files** are your outputs, archived byte for byte in
  `windows/`. Their Windows line endings are kept.
- **Nothing was run:** no Blender, Krom, exporter or diagnostic worker.
- **The completion report** is archived unchanged as
  `D12g_Stage0c_completion_report.md`. It is the final version you
  accepted. Its header says it is "kept locally and is not in the
  repository"; that was true when it was accepted, and it is now
  archived here without change. One of its figures is corrected by the
  erratum below. The report itself is not edited.

## Scope

- **Platform:** Windows, with Goo Engine 4.4.3, PowerShell 7.7.1.
- **Results folders, all under `C:\Fuzion`, only read:**
  - `TestResults-si-2b-r2`;
  - `TestResults-si-2b`;
  - `TestResults-si-2a-r2`;
  - `TestResults-si-2a`;
  - `TestResults-c20-0016b`;
  - `TestResults-c20-0016`;
  - `TestResults-toon`.
- **What was read:**
  - every export log of the Fuzion, previous and stock SDK copies
    (2,257), in full;
  - the 18 `materials` phase `report.json` files (Step 4).
- **Output on your machine:** `C:\Fuzion\D12Diag\stage0c\` (17 files).

## Files

| Path | What it holds |
|---|---|
| `D12g_Stage0c_completion_report.md` | The final Stage 0c completion report, as accepted |
| `windows/` | The 17 files of `C:\Fuzion\D12Diag\stage0c\`, byte for byte |
| `commands/` | The step scripts as I supplied them, and the packaging script (see `commands/INDEX.md`) |
| `SHA256SUMS` | This archive's manifest: every file except `README.md` and `SHA256SUMS` itself |

### `windows/`

| File | Written by | Rows | Bytes | SHA-256 | What it holds |
|---|---|---:|---:|---|---|
| `before-fingerprints.csv` | Step 2 | 7 | 958 | `01c3708906f1785e13ab4980a208ba72718eed1a1a8ff3bbb8debe70430fdbb7` | The seven folders' fingerprints before reading, compared with Stage 0 |
| `log-files-before.csv` | Step 2 | 2,257 | 646,619 | `3c63405dee458710c739cd3eb01050409857e79b19a8c602831a64e86234495c` | Each log: bytes, lines, line-ending counts, UTF-8, BOM and final-LF checks, write time, SHA-256 |
| `step3-logs.csv` | Step 3 | 2,257 | 767,944 | `266ec5434f017c7ed76f5e09188cf9f7fadc75892eac8f3a4a8f068d920cb046` | Each log: end state, last event and both rules' results, event and dump counts, header and copy matching, render and cmft positions |
| `step3-anomalies.csv` | Step 3 | 18 | 5,373 | `3959c4222f0d21f93d9f951a4849e562f36ac49f8d1cf49efe4cee8066bf7997` | Every line that broke a rule or fitted no class: the 18 `ShaderNode` lines |
| `step3-types.csv` | Step 3 | 4 | 451 | `85e6ae36c687e6900a28c13050b5780de6e7732c780a2f199106159a188803e5` | Exception types in object dumps and complete tracebacks, by SDK |
| `step4-materials.csv` | Step 4 | 18 | 10,571 | `a3517d92fc2127e0b8c25abec43854f4e85e4a5d83463189e2c90b19a172384a` | The 18 `ShaderNode` lines, their neighbours and line endings, and the matching `report.json` entries |
| `step4-render.csv` | Step 4 | 2,257 | 548,244 | `d85bba056f8671c0fcbcbc2c9a463f810a1d6209479b1c9d3c3bc7f90dbbacb5` | Each log: the World-render and cmft spans, and handler lines before, inside and after each (see the column note below) |
| `step4-render-events.csv` | Step 4 | 676 | 127,414 | `eda1360be2db35263fceafc88bb4d92475cec11abf83948e657b22faacf277fd` | Each handler line after the World render starts, with the nearest output lines before and after it |
| `step4-render-shapes.csv` | Step 4 | 588 | 142,835 | `a7ec4b70b23eb274e6012c02efa60c92109c8cdc63edf0bbd49476df8e11c207` | The output lines around the render and cmft, normalised and tallied by shape |
| `step4-context.csv` | Step 4 | 4,588 | 762,632 | `eb205aec27d86910028b2ddc8bc2a85e3aef1c083ae8d3f99d9095358543e45b` | Every line of 27 `TestResults-si-2b-r2` logs: the phases with handler lines after the render, and two controls |
| `step4-pairs.csv` | Step 4 | 1,394 | 269,404 | `ade83c96544dc1c8e83d1338961048b3e4070fbff5bb278dde05c498f5bc28fc` | Each stock/Fuzion and stock/previous pair of the same folder and phase: end states, line counts, how the event sequences relate |
| `step4-pair-lines.csv` | Step 4 | 2,181 | 689,782 | `7663ab015517b08ea5c7150685942c182bb263a207ddf4b47e666f48a3b7fca9` | The events after the common start (429) and output lines in only one log of a pair (1,752) |
| `step4-pair-shapes.csv` | Step 4 | 783 | 175,597 | `35275c716b113484c2e093f4468fe59347b162c54dc4d731a29aae96b691a8a0` | Those output lines, normalised and tallied by shape |
| `after-fingerprints.csv` | Step 5 | 7 | 1,021 | `cef8654e8fc050f51f4ff6d800ed00cd999e5106e7462f2ee229b8558317b679` | The seven folders' fingerprints after reading, compared with Step 2 and Stage 0 |
| `log-files-after.csv` | Step 5 | 2,257 | 669,217 | `35625a84639639431a023cd1aa160e33abe0a8368cfa0b328bc4e404fa8f5c53` | Every Step 2 column computed again, with the comparison |
| `evidence-files.csv` | Step 5 | 28 | 6,256 | `38c1adf5fccc00cc830fb9ed843aa9b87f74ff70f1ea734c7e6d87ce50b02c27` | The earlier evidence on your machine (Stage 0's 5, Stage 0b's 10, Stage 0c's 13 from Steps 2 to 4), against the reviewed values |
| `SHA256SUMS` | Step 5 | 16 entries | 1,376 | `f60a29b335e665c079576f5689949a668a5b2bfc1db8acb6c1a2322c15fdde69` | The Windows manifest of the 16 files above, as written there |

## Key counts (from the files)

- **2,257 logs.** End states, as in Stage 0: A 1,151, B 957, C 149.
- **Incomplete traceback headers: 3,086 in all.** They are kept apart by
  position:
  - **149 at the end of a log** (the C logs). These are the 149
    end-of-log headers tracked under H11.
  - **2,937 in the middle of a log.** They are recorded separately here
    and are not part of the 149.

  All 3,086 follow, in line order, a `depsgraph_update_post[0]` handler
  line whose print failed and fell back to an object dump with
  `MemoryError("couldn't create BPy_rna object")`. None is unlinked or
  out of order. This is a correlation of order and counts; the
  buffering/release mechanism is inferred, not experimentally
  demonstrated.
- **Both rules hold in 2,257 of 2,257 logs:** the last handler event
  before `report:` predicts the end state, and the lines after
  `report:` are exactly what was pending there.
- **A log has no World render if, and only if, it ends in state C,**
  in 2,257 of 2,257 logs.
- **Complete tracebacks:** 8,300 (Fuzion 3,189, stock 3,126, previous
  1,985). All end with
  `RecursionError: maximum recursion depth exceeded while calling a Python object`.
- **Object dumps:** 7,650: 3,086 `MemoryError` with that message,
  2,282 `RecursionError` with an empty repr, 2,282 `MemoryError` with an
  empty repr.
- **The 18 `materials` lines:** `Error: Node type ShaderNode undefined`,
  on line 4 of each `materials` log. All 18 end in a lone LF, and each
  matches a `ShaderNode` entry marked `cannot_instantiate` in its
  `report.json`. They are Blender report lines from the harness's node
  probe, not Python exceptions. No defect ID is assigned.
- **Handler lines after the World render:** 676, in 114 logs (A 70,
  B 44) and seven phases. None is inside the render's lines or the cmft
  lines. This corrects a Stage 0b statement that held only for its ten
  logs (see the erratum in `../h11-d12-stage0b-windows/README.md`).
- **SDK pairs:** 1,394 (863 stock/Fuzion, 531 stock/previous).
  - 44 have different event sequences (28 Fuzion, 16 previous). In all
    44, stock's sequence is the start of the other's, and the other
    has extra handler events of the same forms.
  - 33 of the 44 change the end state, all from A to B, in the three
    gameplay phases. The other 11 are `identity_toon_forward`.
  - Why the Fuzion and previous SDKs have the extra events is not
    established.

## Column note: `HandlerAfterCMFT` in `step4-render.csv`

This column totals **996 lines in 199 logs**, not 676.

- **676 lines, in 114 logs,** are in logs with a World render. There,
  cmft output follows the render, so this column counts the same lines
  as `HandlerAfterRender`.
- **320 lines, in 85 C logs,** are in logs that have cmft output but no
  World render. The phases are `lit_s2r_orthoenv_forward`,
  `lit_s2r_orthoenv_deferred`, `lit_s2r_orthoenvoff_forward`,
  `lit_s2r_orthoenvoff_deferred` and `lit_s2r_infoenv_forward`.
  These lines come after cmft, not after a render, so they are not
  among the 676.

This agrees with the report's §4.8: 85 of the 149 C logs have cmft
output. The column's figures in the report stay correct.

## Erratum (range), 17 December 2026

The report says three times that, in every C log, the last handler
event is 18 to 35 lines before `report:`:

- §4.7 (line 452): "In every C log, the last handler event is 18 to 35
  lines before `report:`."
- §9, the T-3 row (line 793): "the C logs' last handler event is 18 to
  35 lines before `report:`".
- §12.3 (lines 931 to 932): "No C log shows an exception near the end:
  the last handler event is 18 to 35 lines before `report:`."

**That range holds only for the 56 stock-side C logs.** It matches
the report's per-phase table in §4.7, whose columns give stock's line
numbers. Across all 149 C logs, from `windows/step3-logs.csv`
(`ReportLine` minus `LastEventLine`, C logs only):

| SDK side | C logs | Lines from the last handler event to `report:` | Logs over 35 |
|---|---:|---|---:|
| stock | 56 | 18 to 35 | 0 |
| Fuzion | 56 | 18 to 58 | 46 |
| previous | 37 | 18 to 34 | 0 |
| all | 149 | **18 to 58** | 46 |

- **Verified twice:** re-derived here from the archived file, and
  verified independently by you against the original Stage 0c evidence
  on 17 December 2026, with the same figures.
- **Why the Fuzion side is longer:** more output lines follow the last
  handler event in those logs. They are not handler events.
- **What does not change:** no C log shows an exception near the end,
  and no exception print outside handler events was found in any log.
  The report's forensic conclusion, your closure conclusion and the
  formal ratings of T-1, T-2, T-2b, T-3 and R-11 stand.
- **The report is kept unchanged.** This erratum is the correction. The
  same erratum is recorded in `../../H11_D12_DIAGNOSTIC_PLAN.md` (R-13),
  `../../H11_RESULTS.md` (§15.10) and `../../M2_STATUS.md` (§17.22).

## Provenance

- **Produced by:** the five step scripts, run by you on Windows with
  PowerShell 7.7.1. What is known about the exact text that ran is in
  `commands/INDEX.md`:
  - **Steps 1 and 2** ran from commands reformatted in your ChatGPT
    conversation (you report). Their console records were recovered
    and supplied to me on 17 December 2026 (your decision Q3). What
    they show, and what they do not, is described below.
  - **Steps 3 to 5:** no reformatting was reported, no console record
    reached me (your reports of these steps were summaries), and no
    hash of the executed text was recorded.
  - **The script hashes in `commands/`** identify the files I supplied.
    They do not verify the commands executed on Windows.
  - **What the integrity findings rest on** is the recorded output:
    Step 5 recomputed every Step 2 column for all 2,257 logs and
    matched them all, and matched the seven fingerprints with Step 2
    and Stage 0.
- **The console records of Steps 1 and 2 (Q3, Q4):**
  - **What they are:** user-provided PowerShell output, copied from
    your console. They are not independently captured terminal
    transcripts. They are not archived here; archiving them would need
    your separate authorisation.

    | Record | Bytes | SHA-256 of the file as received |
    |---|---:|---|
    | Stage 0c Step 1 | 12,600 | `993d3eea41674e6227f6fed58444fe839a837e991fecc4eb88d2117b8a0512f8` |
    | Stage 0c Step 2 | 11,240 | `8e4cd4925f517b436fc1b6033e3fdbe977c93864f353b3eb5abd344d5c92ebaf` |

  - **What they show:** each holds the command block as your console
    echoed it, line by line after the `PS C:\Fuzion\Project>` and `>>`
    prompts, followed by its output in PowerShell 7.7.1. The records
    name no user and no profile path.
  - **Where they agree with this archive (checked here):**
    - Step 1 ends `Stage 0c preflight: PASS`. The hashes written into
      its code, for the five Stage 0 files and the Stage 0b manifest,
      equal the hashes of the files committed in
      `../h11-d12-stage0-windows/` and of
      `../h11-d12-stage0b-windows/windows/SHA256SUMS`.
    - Step 2's output lists `before-fingerprints.csv` at 958 bytes and
      `log-files-before.csv` at 646,619 bytes, the sizes of the files
      in `windows/`. The column names and order in its echoed code are
      those of the two files.
    - Both records list the seven fingerprints in
      `windows/before-fingerprints.csv`, and both report 2,257 logs.
  - **How the echoed text differs from the supplied files:** compared
    here with layout set aside, it has a different layout and comments,
    different and mostly shorter messages, a few added intermediate
    variables and, in Step 2, six added `-ErrorAction Stop` arguments.
    The folders, expected counts and hash constants are the same. The
    comparison found no other difference, but it does not prove the
    two equivalent.
  - **What they do not establish:** the exact bytes that ran. The text
    passed through the console's echo and a copy, so its line endings,
    trailing spaces and encoding are not recorded, and the records hold
    no code fingerprint like W1's. They are the nearest record of the
    executed text available, not a byte-for-byte one.
- **Packaged by:** step W1, `commands/packaging/D12_W1_check_and_package.ps1`,
  into `C:\Fuzion\D12Diag\d12-stage0c-evidence.zip`:
  - 466,626 bytes;
  - SHA-256 `f9649f9569eb42c7f80ab4c22494d26bdca8fffecb624ad448bfcd604ce195bf`.
- **W1 execution record (provided by you, not a captured terminal
  transcript):** you report that W1 ran in PowerShell 7.7.1, printed a
  code fingerprint of 16,471 characters with SHA-256
  `9b8d396cc02f120ce1a85cdbf8c1a2166bc016231688394b6f7771b0c156ada9`, and
  ended `Step W1: PASS`. The full console output is in your ChatGPT
  conversation; it is not archived here.
- **Why the zip is not archived (your decision, Q10):**
  - it holds exactly the 17 files in `windows/`, so it would duplicate
    them;
  - its entries carry local modification times without a time zone.
    Next to the UTC times in the CSV files, they would reveal the Windows
    machine's time-zone offset.

  Its name, size and SHA-256 are recorded above, so a copy of the zip
  can still be checked against this record.
- **What the report says it had not read:** when it was written, I had
  not read the eight Step 4 CSV files or received Step 2's two files
  again (report §2.4). The L1 check below then read all 17 files and
  re-derived the report's counts from them.

## Checks made

- **On Windows (Step 5):** all 2,257 logs matched Step 2 in every
  recorded column; the seven fingerprints matched Step 2 and Stage 0;
  all 28 earlier evidence files matched.
- **By you, in ChatGPT:** the zip's SHA-256 and every file inside it
  against its manifest.
- **Here, in the L1 check (17 December 2026), independently:**
  - the zip's size and SHA-256 before extraction, its CRC values, and
    no duplicate, folder, encrypted or unsafe entries;
  - each file against the Windows `SHA256SUMS`, the hashes you stated,
    the copies I already held, and `evidence-files.csv`;
  - the key counts above, the report's per-phase table, and its render
    and cmft tables, re-derived from the files. All agree.
- **Here, in the L2 step:** each archived file against the L1 copies,
  byte for byte.

## Privacy

- **On Windows,** Step 4 replaced the user profile path with
  `%USERPROFILE%` and the user name with `%USERNAME%` in the text it
  wrote. You reported the personal-information checks of Steps 2 and 5
  as False: no user name or profile path found.
- **Here,** no profile path, email address, network path or IP address
  was found.
- **What the text still shows:**
  - the sanitised Goo install path
    `%USERPROFILE%\Desktop\Blender\Fuzion Engine\goo-engine-experimental-4_4\…`
    (573 times, in `windows/step4-context.csv`);
  - the upstream Goo build path `W:\StudioGooThing\GooEngine-4_4\…`,
    from Goo's own messages.

  Both are already in other committed archives.

## How to verify

- **On Linux,** from this folder:
  - `sha256sum -c SHA256SUMS` checks this archive;
  - `(cd windows && sha256sum -c SHA256SUMS)` checks the 16 files
    against the Windows manifest.
- **On Windows,** compare each file with
  `(Get-FileHash -Algorithm SHA256 <file>).Hash`, which prints the hash
  in capitals.

## Limitations

- **These are summaries,** written by the step scripts. The 2,257 logs
  themselves stay on Windows and are not archived here.
- **The links and rules are correlations** of line order and counts.
  Why the prints failed, and what held lines back and released them,
  are not shown by any run. T-1, T-2, T-2b, T-3 and R-11 remain
  formally inconclusive.
- **The exact bytes of the commands that ran are not recorded.** For
  Steps 1 and 2, the console records, which are not archived, show the
  echoed text. For Steps 3 to 5, no record of the text reached me (see
  `commands/INDEX.md`).
- **Blender's exit codes are unknown,** as in Stage 0.

## Status unchanged by this archive

- D-12's identification question is closed. D-12b and D-12c are held in
  reserve.
- H11, C25 and F3 remain open.
- Gate 2b remains accepted. Gate 2c remains blocked.
