# D-12g Stage 0c: forensic completion report

**Date:** 17 December 2026
**Scope:** D-12g. A read-only audit of all 2,257 existing Windows export
logs in the seven results folders that Stage 0 read (Goo Engine 4.4.3;
stock, Fuzion and previous-SDK sides).
**Status:** final. Accepted by you on 17 December 2026, after review of
R2, with one editorial correction (below). It is kept locally and is
not in the repository. Nothing was committed, pushed or merged, no
evidence was archived, and no project document or code was changed. No
Blender, Krom or Goo Engine process was run.

**Final decisions (17 December 2026):**
- D-12's identification question: **closed**.
- D-12g Stage 0c: **accepted**.
- D-12b and D-12c: **held in reserve**.
- T-1, T-2, T-2b, T-3 and R-11: **formally inconclusive**.
- H11, C25 and F3: **open**.
- Gate 2b: **accepted**. Gate 2c: **blocked**.

**Final editorial correction (after the R2 review):**
- §12.2: "identical behaviour" under the stock and Fuzion SDKs replaced
  by the precise observation: the same handler-error forms and
  incomplete-header pattern under both SDKs, with additional events in
  four Fuzion phases.
- §9: the matching sentence ("occur identically under the stock SDK")
  aligned to the same wording.

No findings changed.

**Changes from the first draft (R1) to R2:**
- §5 and §10: all 18 `ShaderNode` lines end in a lone LF (verified by
  you from `step4-materials.csv`).
- §7.4: the output-line differences between SDK sides are described from
  your verified Step 4 findings, kept apart from the unproven causes of
  the extra handler events. §7.3 and §10 are aligned with it.
- §2.4: script provenance corrected. Steps 1 and 2 were run from
  ChatGPT-reformatted commands. The hashes I give are of the files I
  supplied, not of the commands executed.
- §7.2 and §7.3: an error in R1 corrected (found while preparing R2).
  R1 said the gameplay exports differ from stock only in the C2 action
  file. The accepted record also lists C12's object transforms in the
  scene file and C9's inactive compositor block.
- §1, §11 and §12: your decision of 17 December 2026 to close D-12's
  identification question, and to hold D-12b and D-12c in reserve, is
  recorded with your wording.
- §12.4 and §12.5 updated to match.

Scope, integrity findings and population counts are unchanged from R1.

**How each statement is labelled:**
- **Observed:** read directly from the hash-verified logs, or from the
  Stage 0c CSVs computed from them.
- **Correlation:** a pattern across observations. It does not by itself
  link two lines causally.
- **Inference:** a conclusion that also rests on something not observed
  here, such as source code or an archived run. Each one names what it
  rests on.
- **Hypothesis:** R-11 and T-1 to T-3, as defined in
  `H11_D12_DIAGNOSTIC_PLAN.md`. None of them has been tested by a run.

Throughout, "line order" means the order in which lines appear in a log
file. It is not the order in which they were written. The plan's R-3
explains why the two can differ.

---

## 1. Summary

1. **Integrity held throughout** (observed). All seven folder
   fingerprints are the same at Stage 0, Step 1, Step 2 and Step 5. All
   2,257 logs kept their Step 2 SHA-256, size, line counts, line-ending
   counts and last-write time. All 28 checks of earlier evidence passed.
   The final manifest has 16 entries and re-checks. Its SHA-256 is
   `f60a29b335e665c079576f5689949a668a5b2bfc1db8acb6c1a2322c15fdde69`.
2. **Every exception print in the 2,257 logs belongs to a
   `depsgraph_update_post` handler error** (observed). There are 8,300
   complete tracebacks, 7,650 fallback dumps and 3,086 incomplete
   traceback headers. Each one belongs to an
   `Error in bpy.app.handlers.depsgraph_update_post[0]:` or `[1]:` line.
   - No handler index other than `[0]` and `[1]` occurs.
   - No `Error in sys.excepthook`, `Exception ignored in`,
     `Exception in thread`, `Fatal Python error`, bare exception line or
     dump outside a handler event occurs.
3. **Four exception forms, each tied to one kind of handler line**
   (observed):

   | Form | Count | Comes after |
   |---|---:|---|
   | complete traceback, ending `RecursionError: maximum recursion depth exceeded while calling a Python object` | 8,300 | a `[0]` line ending in CRLF |
   | dump of `MemoryError("couldn't create BPy_rna object")` | 3,086 | a `[0]` line ending in CRLF |
   | dump of `RecursionError` (empty repr) | 2,282 | a `[0]` line ending in LF |
   | dump of `MemoryError` (empty repr) | 2,282 | a `[1]` line ending in LF |

   All four forms occur under the stock, Fuzion and previous SDKs.
4. **Every one of the 3,086 incomplete headers goes with one
   `MemoryError("couldn't create BPy_rna object")` dump, by line order
   and count** (correlation).
   - **2,937 are mid-log.** Each is on the line directly after its own
     dump's `lost sys.stderr` line.
   - **The other 149 are the end-of-log headers H11 counts.** In each
     log, the last handler event before `report:` is such a dump, and no
     header follows it before `report:`.
   - No header is unlinked or out of order. No such dump lacks a header.
5. **Every pending line (a header or copy the queue of §3 expects)
   appears at one of two places only** (observed):
   - directly before a fresh CRLF handler line that starts a complete
     traceback (4,262 runs);
   - after `report:` at the end of the log (1,106 runs).

   It never appears anywhere else. No fresh CRLF handler line appears
   while something is pending. These are line-order facts. They match
   T-2b's hold-and-release reading, but they do not show the mechanism.
6. **The last handler event before `report:` predicts every log's end
   state** (correlation, 2,257 of 2,257):

   | Last event | Logs | End state |
   |---|---:|---|
   | complete traceback | 1,151 | A: nothing after `report:` |
   | LF pair (`[0]` and `[1]` lines ending in LF) | 957 | B: their two CRLF copies after `report:` |
   | `MemoryError("couldn't create BPy_rna object")` dump | 149 | C: one incomplete header after `report:` |

   The lines after `report:` are, in every log, exactly what was still
   pending.
7. **The 149 C logs are exactly the logs without a World render**
   (correlation: 149 of 149, and 0 of the other 2,108). No handler event
   of the `MemoryError("couldn't create BPy_rna object")` form, and no
   incomplete header, occurs after a World render starts in any log.
8. **The three flagged items** (§5 to §7):
   - **The 18 materials messages** are Blender report lines from the
     harness's node-type probe. They are not exception prints.
   - **The 676 handler lines after the World render** are in 114 logs.
     They are line-order facts only. Step 4 found none inside the
     render or cmft output.
   - **The SDK differences** are extra handler events in the Fuzion and
     previous-SDK logs of four phases. Stock's events are a prefix of
     theirs in all 44 differing pairs. They change the end state from A
     to B in the three gameplay phases, as the last-event rule predicts.
9. **For the hypotheses:**
   - Stage 0c supports T-2b population-wide by line order and count.
   - It further weakens T-1, but does not reject it.
   - It gives T-3 no support.
   - It is consistent with R-11, but does not test it.

   The plan's formal ratings still need runs, so every hypothesis stays
   **inconclusive** in the plan's terms.
10. **Your decision (17 December 2026):** D-12's identification question
    is closed, with this conclusion:

    > "All 149 incomplete end-of-log traceback headers are structurally
    > linked, by log ordering and counts, to earlier
    > `depsgraph_update_post[0]` exception-print failures. The
    > buffering/release mechanism remains inferred rather than
    > experimentally demonstrated."

    - D-12b and D-12c are held in reserve. Stage 0b's §9.2 outcome 1
      ("all rules hold everywhere") applies (§12.1).
    - Formal hypothesis ratings remain inconclusive. R-11 is not proven.
    - H11, C25 and F3 remain open.

---

## 2. Scope, integrity and provenance

### 2.1 The population (observed)

Each folder's logs, by SDK side:

| Folder | Fuzion | Stock | Previous | Total |
|---|---:|---:|---:|---:|
| `TestResults-toon` | 103 | 103 | 17 | 223 |
| `TestResults-c20-0016` | 103 | 103 | 17 | 223 |
| `TestResults-c20-0016b` | 105 | 105 | 17 | 227 |
| `TestResults-si-2a` | 131 | 131 | 105 | 367 |
| `TestResults-si-2a-r2` | 131 | 131 | 105 | 367 |
| `TestResults-si-2b` | 145 | 145 | 135 | 425 |
| `TestResults-si-2b-r2` | 145 | 145 | 135 | 425 |
| **Total** | **863** | **863** | **531** | **2,257** |

**Byte-level facts** (Step 2, rechecked in Step 5):
- 28,545,296 bytes and 302,123 lines in all.
- 168,622 lines end in CRLF and 133,501 in a lone LF. Every log has both.
- No lone CR, invalid UTF-8, BOM, empty log or missing final LF.
- Logs are 56 to 283 lines long.
- Last-write times run from 2026-12-14T18:41:01Z to
  2026-12-16T00:08:15Z.

### 2.2 Integrity checks (Steps 1–5)

| Step | Check | Result |
|---|---|---|
| 1 | Preflight: no Blender or Krom process; the output folder absent; 5 Stage 0 CSVs and the Stage 0b manifest verified; 2,257 logs present against Stage 0's audit rows (0 missing, 0 extra, 0 missing `report.json`); end states A 1,151, B 957, C 149; 7 fingerprints the same as Stage 0 | PASS |
| 2 | Before-state: 7 fingerprints recorded; per-log SHA-256, size, last-write time, line and line-ending counts recorded for 2,257 logs; personal-information check False | PASS |
| 3 | Classification: every log's SHA-256 and line count checked again before reading; 2,257 end states the same as Stage 0; last-event and pending rules held in 2,257 logs; 18 anomalies | Accepted |
| 4 | Flagged items: every log's SHA-256 and line count checked again; 18 materials `report.json` files read; you inspected the eight CSVs and found no reconciliation discrepancy | Accepted |
| 5 | Final: all 2,257 logs the same as Step 2 in every recorded column; 7 fingerprints the same as Step 2 and Stage 0; 28 of 28 earlier-evidence checks; manifest of 16 entries re-checked; 17 files in the folder; personal-information check False; no process | PASS |

**Final fingerprints** (taken at 2026-12-17T04:52:30.8098131Z, the same
as Step 2 and Stage 0):

| Folder | Fingerprint |
|---|---|
| `TestResults-si-2b-r2` | 56825 files, 7135341781 bytes, newest 2026-12-16T00:42:39.8913761Z |
| `TestResults-si-2b` | 56832 files, 7135269421 bytes, newest 2026-12-15T15:34:06.6971165Z |
| `TestResults-si-2a-r2` | 48702 files, 4820214314 bytes, newest 2026-12-15T05:53:12.8369721Z |
| `TestResults-si-2a` | 48707 files, 4820291531 bytes, newest 2026-12-15T03:34:03.5170327Z |
| `TestResults-c20-0016b` | 32926 files, 2749265381 bytes, newest 2026-12-15T00:29:49.5688205Z |
| `TestResults-c20-0016` | 32308 files, 2733287156 bytes, newest 2026-12-14T21:08:54.3043850Z |
| `TestResults-toon` | 32309 files, 2730187503 bytes, newest 2026-12-14T19:29:46.3655719Z |

### 2.3 Inventory of `C:\Fuzion\D12Diag\stage0c\` (17 files)

| File | Bytes | Rows | SHA-256 | Step |
|---|---:|---:|---|---|
| `before-fingerprints.csv` | 958 | 7 | `01c3708906f1785e13ab4980a208ba72718eed1a1a8ff3bbb8debe70430fdbb7` | 2 |
| `log-files-before.csv` | 646,619 | 2,257 | `3c63405dee458710c739cd3eb01050409857e79b19a8c602831a64e86234495c` | 2 |
| `step3-anomalies.csv` | 5,373 | 18 | `3959c4222f0d21f93d9f951a4849e562f36ac49f8d1cf49efe4cee8066bf7997` | 3 |
| `step3-logs.csv` | 767,944 | 2,257 | `266ec5434f017c7ed76f5e09188cf9f7fadc75892eac8f3a4a8f068d920cb046` | 3 |
| `step3-types.csv` | 451 | 4 | `85e6ae36c687e6900a28c13050b5780de6e7732c780a2f199106159a188803e5` | 3 |
| `step4-context.csv` | 762,632 | 4,588 | `eb205aec27d86910028b2ddc8bc2a85e3aef1c083ae8d3f99d9095358543e45b` | 4 |
| `step4-materials.csv` | 10,571 | 18 | `a3517d92fc2127e0b8c25abec43854f4e85e4a5d83463189e2c90b19a172384a` | 4 |
| `step4-pair-lines.csv` | 689,782 | 2,181 | `7663ab015517b08ea5c7150685942c182bb263a207ddf4b47e666f48a3b7fca9` | 4 |
| `step4-pair-shapes.csv` | 175,597 | 783 | `35275c716b113484c2e093f4468fe59347b162c54dc4d731a29aae96b691a8a0` | 4 |
| `step4-pairs.csv` | 269,404 | 1,394 | `ade83c96544dc1c8e83d1338961048b3e4070fbff5bb278dde05c498f5bc28fc` | 4 |
| `step4-render-events.csv` | 127,414 | 676 | `eda1360be2db35263fceafc88bb4d92475cec11abf83948e657b22faacf277fd` | 4 |
| `step4-render-shapes.csv` | 142,835 | 588 | `a7ec4b70b23eb274e6012c02efa60c92109c8cdc63edf0bbd49476df8e11c207` | 4 |
| `step4-render.csv` | 548,244 | 2,257 | `d85bba056f8671c0fcbcbc2c9a463f810a1d6209479b1c9d3c3bc7f90dbbacb5` | 4 |
| `after-fingerprints.csv` | 1,021 | 7 | `cef8654e8fc050f51f4ff6d800ed00cd999e5106e7462f2ee229b8558317b679` | 5 |
| `evidence-files.csv` | 6,256 | 28 | `38c1adf5fccc00cc830fb9ed843aa9b87f74ff70f1ea734c7e6d87ce50b02c27` | 5 |
| `log-files-after.csv` | 669,217 | 2,257 | `35625a84639639431a023cd1aa160e33abe0a8368cfa0b328bc4e404fa8f5c53` | 5 |
| `SHA256SUMS` | 1,376 | 16 | `f60a29b335e665c079576f5689949a668a5b2bfc1db8acb6c1a2322c15fdde69` | 5 |

### 2.4 Provenance notes (for any later archiving)

- **Scripts I supplied.** These hashes identify the script files I
  gave you. They are not hashes of the commands executed on Windows:

  | Step | SHA-256 of the file I supplied | What was executed |
  |---|---|---|
  | 1 | `bb4033fb3563c08dcf7b29d34b0165999f12efa6149686c3c5137daa46556f52` | ChatGPT-reformatted commands (you report). The exact text executed is not in this record |
  | 2 | `1aace6e5becbd0fe2948f32ecba7d597b6de32fc100d3d7e0b3e88dbea5fbe54` | ChatGPT-reformatted commands (you report). The exact text executed is not in this record |
  | 3 | `2a981e1afcc20be85c44b8000909d9519232e55803b0af51d5ff3ea1e0e9d4c4` | No reformatting reported. No hash of the executed text was recorded |
  | 4 | `cb13df73e5ebb2bf02fc86ee437bdcb326239a731f520f4b17e1a185daf0fc85` | No reformatting reported. No hash of the executed text was recorded |
  | 5 | `4d623584c8a6f0c690a85cc029f4c266701618b259d03cda2a56376f2e2a8ab2` | No reformatting reported. No hash of the executed text was recorded |

  - **For Steps 1 and 2,** the hashes must not be read as verifying what
    ran. The exact commands executed are unknown to this record.
  - **For Steps 3 to 5,** the hashes identify what I supplied. That this
    is exactly what ran is not verified.
  - **My mock tests** cover the files I supplied only. They show those
    files' logic, not the reformatted versions, and not behaviour on
    the real Windows folders.
  - **What the integrity findings rest on** is the recorded outputs, not
    the command text:
    - Step 2's `log-files-before.csv` and `before-fingerprints.csv` are
      hashed in the final manifest.
    - Step 5 recomputed every Step 2 column for all 2,257 logs and
      matched them all. It also matched the seven fingerprints against
      both Step 2 and Stage 0's archived values.
    - Step 1's checks (logs present, end states, Stage 0 and Stage 0b
      evidence, fingerprints) were repeated by Steps 3 to 5.
    - So, if a Step 1 or Step 2 command differed from what I supplied,
      the later steps' agreement with its outputs still holds. What the
      record cannot show is the exact text that produced those outputs.
- **What I have read myself:**
  - the three Step 3 CSVs;
  - the four Step 5 files (`SHA256SUMS`, `log-files-after.csv`,
    `evidence-files.csv`, `after-fingerprints.csv`);
  - the archived Stage 0 and Stage 0b evidence.
- **What I have not read:** the contents of the eight Step 4 CSVs. For
  those, this report relies on their hashes, sizes and row counts and
  on the findings you verified after inspecting them. That includes
  the materials lines' ending (§5) and the output-line differences
  between SDK sides (§7.4). Those statements are labelled as verified
  by you.
- **Step 2's two CSVs** were not uploaded again. Step 5 verified them on
  Windows, and their SHA-256 values are now in the manifest.
- **The console output** of each step reached me as your summaries and
  pastes. It has not been archived as a transcript.
- **Log names** in the CSVs are relative paths. The personal-information
  check found no user name or profile path in any new file.

---

## 3. How the logs were classified

Step 3 split each log at LF bytes, kept each line's ending (CRLF or a
lone LF), and gave each line one kind. It did not normalise anything.

**Handler events.** Each `Error in bpy.app.handlers.depsgraph_update_post[i]:`
line starts an event. The event's form depends on what follows it:

| Token | Form | What follows the handler line |
|---|---|---|
| `P0` | P | a CRLF `[0]` line, then a complete traceback |
| `H0` | H | a CRLF `[0]` line, then a fallback dump (five `object …` lines and `lost sys.stderr`); no traceback header |
| `L0`, `L1` | E pair | an LF `[0]` line and an LF `[1]` line, each followed by a dump |
| `c0`, `c1` | copy | a CRLF `[0]` or `[1]` line with no detail after it |
| `h` | header | `Traceback (most recent call last):` with no frame and no exception line |

**The pending queue.** An H event leaves one header pending. Each line
of an E pair leaves one CRLF copy pending. A pending item is matched
with the next unmatched header or copy, in order.

**The two rules:**
- **Last-event rule:** if the last event before `report:` is P (or there
  is none), the end state is A. If it is an E pair, it is B. If it is
  H, it is C.
- **Pending rule:** the lines after `report:` are exactly the items
  still pending at `report:`.

**Other exception-like lines.** Step 3 flagged any line that:
- starts with `Error in sys.excepthook`, `Original exception was`,
  `Exception ignored in`, `Exception in thread` or `Fatal Python error`;
- starts with `Error` and is not part of a handler event or traceback;
- looks like a bare exception line, such as `SomethingError: …`, outside
  a traceback;
- is a dump outside a handler event, or a dump type that Stage 0b had
  not seen;
- has one of the markers in the middle of a line;
- varies from the exact handler or traceback header text.

---

## 4. Population observations (Step 3)

### 4.1 Handler lines and events (observed)

| Handler line | Total | Ending in LF |
|---|---:|---:|
| `depsgraph_update_post[0]` | 15,950 | 2,282 |
| `depsgraph_update_post[1]` | 4,564 | 2,282 |
| any other handler or index | 0 | 0 |

| Event | Count |
|---|---:|
| P (`P0`) | 8,300 |
| H (`H0`) | 3,086 |
| E pair (`L0` + `L1`) | 2,282 pairs |
| copies (`c0` + `c1`) | 2,282 pairs: 1,325 before `report:`, 957 after |
| incomplete headers (`h`) | 3,086: 2,937 before `report:`, 149 after |

- Every log has at least one handler event. There is no log without one.
- No P or H event belongs to handler `[1]`.
- Every LF handler line belongs to an E pair.

### 4.2 Exception types (observed, Step 3's type tally)

| Source | After | Type and detail | Fuzion | Stock | Previous | Total |
|---|---|---|---:|---:|---:|---:|
| traceback | `[0]` CRLF | `RecursionError: maximum recursion depth exceeded while calling a Python object` | 3,189 | 3,126 | 1,985 | 8,300 |
| dump | `[0]` CRLF | `MemoryError("couldn't create BPy_rna object")` | 1,179 | 1,179 | 728 | 3,086 |
| dump | `[0]` LF | `RecursionError`, empty repr | 897 | 834 | 551 | 2,282 |
| dump | `[1]` LF | `MemoryError`, empty repr | 897 | 834 | 551 | 2,282 |

- No traceback is chained, and none ends in another type.
- Every dump is followed by `lost sys.stderr` (7,650 of 7,650).
- No dump type appears that Stage 0b had not seen. No dump appears
  outside a handler event.
- No type is unique to the C logs. All four forms occur in A, B and C
  logs. For example, 645 A logs and 621 B logs also contain H events.

### 4.3 Incomplete headers (observed line order; correlation for the linking)

| Measure | Count |
|---|---:|
| headers linked to the dump directly before them (mid-log) | 2,937 |
| of these, on the line directly after that dump's `lost sys.stderr` | 2,937 |
| headers linked as the pending item of the last H event (after `report:`) | 149 |
| headers out of order | 0 |
| headers not linked to any event | 0 |
| headers linked to a dump of another type | 0 |
| `MemoryError("couldn't create BPy_rna object")` dumps with no header | 0 |

### 4.4 Copies (observed line order)

- **4,564 CRLF copies match an earlier LF handler line,** in order. None
  is out of order or unmatched. Every LF handler line has its copy.
- No copy appears directly before a header or before any line other
  than a fresh handler line or the end of the log.

### 4.5 Where pending lines appear (observed line order)

| Where a run of pending lines appears | Runs |
|---|---:|
| directly before a fresh CRLF handler line | 4,262 (2,937 headers and 1,325 copy pairs) |
| after `report:`, at the end of the log | 1,106 (149 headers and 957 copy pairs) |
| anywhere else | 0 |
| fresh CRLF handler lines appearing while something is pending | 0 |

**What follows each H event and E pair** (observed event order, all
2,257 logs):

| Event | Followed by | Count |
|---|---|---:|
| `H0` | `h`, then `P0` | 2,937 |
| `H0` | nothing before `report:` | 149 |
| `L0` | `L1`, `c0`, `c1`, then `P0` | 1,325 |
| `L0` | `L1`, then nothing before `report:` | 957 |

- An H event or an E pair is never followed by another H event or E
  pair. The next event is always a P event, preceded by the pending
  lines, or there is no next event.
- At most two items were pending at once (one E pair's two copies).

### 4.6 End states and the rules (correlation)

- **Last-event rule:** holds in 2,257 of 2,257 logs.
- **Pending rule:** holds in 2,257 of 2,257 logs.
- **End state the same as Stage 0's:** 2,257 of 2,257.
- Every log has exactly one `report:` line.

| SDK side | A | B | C |
|---|---:|---:|---:|
| Fuzion | 432 | 375 | 56 |
| Stock | 453 | 354 | 56 |
| Previous | 266 | 228 | 37 |

| Folder | A | B | C |
|---|---:|---:|---:|
| `TestResults-toon` | 103 | 107 | 13 |
| `TestResults-c20-0016` | 103 | 107 | 13 |
| `TestResults-c20-0016b` | 103 | 107 | 17 |
| `TestResults-si-2a` | 185 | 156 | 26 |
| `TestResults-si-2a-r2` | 185 | 156 | 26 |
| `TestResults-si-2b` | 236 | 162 | 27 |
| `TestResults-si-2b-r2` | 236 | 162 | 27 |

### 4.7 The affected phases (observed)

There are 145 phases:
- 81 end A in every log;
- 52 end B in every log;
- 9 end C in every log;
- 3 are mixed: the gameplay phases (§7).

**The nine C phases.** Every log of each ends C, under every SDK side
and in every folder where the phase was run:

| Phase | Logs | Last handler event (stock) | `report:` (stock) |
|---|---:|---:|---:|
| `identity_transparent_forward` | 14 | line 37 | line 55 |
| `identity_transparent_deferred` | 14 | 37 | 55 |
| `lit_s2r_infoenv_forward` | 10 | 33 | 68 |
| `lit_s2r_orthoenv_forward` | 18 | 96 | 127 |
| `lit_s2r_orthoenv_deferred` | 18 | 96 | 127 |
| `lit_s2r_orthoenvoff_forward` | 18 | 96 | 127 |
| `lit_s2r_orthoenvoff_deferred` | 21 | 96 | 127 |
| `lit_s2r_orthofilltransparent_forward` | 18 | 73 | 101 |
| `lit_s2r_orthofilltransparent_deferred` | 18 | 73 | 101 |

- In every C log, the last handler event is 18 to 35 lines before
  `report:`.
- Each C log also has 0, 2 or 3 mid-log incomplete headers (38, 36 and
  75 logs).

**Stability across folders** (observed). Each of the 425 (SDK side,
phase) combinations appears in more than one folder. In all 425, the
event sequence is identical in every folder.

### 4.8 World render and cmft (observed; correlation with the end state)

| Lines with `_arm_envmap_render` | Logs | End states |
|---:|---:|---|
| 33 | 1,928 | A or B |
| 35 | 180 | A or B |
| 0 | 149 | C (all 149) |

| Lines with `CMFT info:` | Logs |
|---:|---:|
| 3 | 2,193 (including 85 C logs) |
| 0 | 64 (all C logs) |

- **No World render ⇔ end state C:** 149 of 149 C logs, and 0 of the
  other 2,108 logs.
- **cmft does not separate the groups:** 85 of the 149 C logs have cmft
  output.
- In the 2,108 logs with a render, the last handler event is before the
  render in 1,994 (A 1,081, B 913) and after it in 114 (A 70, B 44).

### 4.9 Other exception-like lines (observed)

| Anomaly class | Count |
|---|---:|
| `Error`-prefixed line outside handler events (`OtherErrorLine`) | 18 (§5) |
| bare exception line | 0 |
| `Error in sys.excepthook` / `Original exception was` | 0 |
| `Exception ignored in` | 0 |
| `Exception in thread` | 0 |
| `Fatal Python error` | 0 |
| dump outside a handler event | 0 |
| dump type not seen in Stage 0b | 0 |
| marker in the middle of a line | 0 |
| variant of the handler or traceback header text | 0 |

Step 3 also counted `…Warning:` lines. There were none.

---

## 5. The 18 materials messages (Steps 3 and 4)

**Observed:**
- There is one in each `materials` log: Fuzion 7, stock 7, previous 4.
- Each is on line 4 and reads exactly `Error: Node type ShaderNode undefined`.
- The line before it is Armory's
  `Info: Registering menu class: 'ARM_MT_NodeAddOverride', bl_idname 'NODE_MT_add' has been registered before, unregistering previous`.
- The line after it is the log's first handler line,
  `Error in bpy.app.handlers.depsgraph_update_post[0]:`, which starts a
  P event.
- All 18 logs end B. They are 154 to 156 lines long.
- **Step 4 (you confirmed):** each of the 18 `report.json` files lists
  `ShaderNode` with status `cannot_instantiate`.

**Inference** (from the harness's and Goo's source, not observed in a
run):
- The harness's materials phase creates one node of every
  `bpy.types.ShaderNode*` class (`tools/baseline/fuzion_baseline.py`,
  `build_material_scene()`).
- Its filter keeps the abstract base class `ShaderNode` itself.
  `nt.nodes.new('ShaderNode')` fails, and the harness records the type
  as `cannot_instantiate`.
- In Goo's source, `nodes.new` reports an unknown type as
  `"Node type %s undefined"` (`rna_nodetree.cc`). In background mode,
  Blender prints such a report as `Error: …` through C's `printf`
  (`report.cc`).

**What this means:**
- It is a Blender report line written because of the harness's probe.
  It is not a Python exception print. No traceback or dump goes with it.
- It does not belong to C25, the 149 headers or any SDK.
- It is a candidate harness note for the record. Changing the probe is
  not authorised and is not recommended now. Removing `ShaderNode` from
  the probe would change the materials phase's `report.json` and log,
  which the accepted runs compare.
- A future Python-error log check (D29(a)) must not count this line as
  a Python exception.

**Line ending (observed; verified by you from `step4-materials.csv`):**
all 18 `ShaderNode` lines end in a lone LF.
- This fits I-2's regularity: by the source reading above, the line is
  written by C's `printf`, and C-written lines end in a lone LF.
- That the line was written by C is still an inference from source
  (I-2). It was not observed in a run.

---

## 6. Handler events after the World render (Steps 3 and 4)

**Observed:**
- There are 676 handler lines after the first `_arm_envmap_render` line,
  in 114 logs (A 70, B 44, C 0).
- They are 276 copy lines, 202 P lines and 198 E-pair lines. There is no
  H event and no incomplete header after a render starts, in any log.
- **Step 4 (you confirmed):** every one of the 676 lines comes after
  both the render's marker lines and the cmft lines. None is inside
  either span.

| Phase | Fuzion logs | Previous logs | Stock logs | Handler lines after the render, per log |
|---|---:|---:|---:|---|
| `gameplay_forward`, `gameplay_deferred`, `gameplay_binary` (each) | 7 | 4 | 7 | Fuzion and previous 6; stock 3 |
| `identity_toon_forward` | 7 | 4 | 0 | 30 |
| `lit_s2r_inforig_forward` | 4 | 2 | 4 | 1 |
| `lit_s2r_rig_forward` | 7 | 7 | 7 | 1 |
| `lit_states` | 7 | 4 | 7 | 3 |

Stock's `identity_toon_forward` logs have no handler line after the
render.

**What this shows and does not show:**
- These are line-order facts. A handler line placed after the render's
  output does not mean the render caused that handler event. A later
  export step could have, or the line could have been held back (R-3).
- The render markers show that the World render function was entered,
  and the cmft lines that cmft ran. They do not show what ran between
  the render and a later handler line.
- **Correction to Stage 0b:** Stage 0b reported that no handler error
  occurs during or after the World render. That holds for its five
  phases only. Population-wide, handler events occur after the render
  in the seven phases above, but never inside the render or cmft
  output.
- **An untested lead:** six of the seven phases involve a rig, gameplay
  or animated lighting states. Whether animation export is what they
  share was not examined.

---

## 7. Differences between SDK sides (Steps 3 and 4)

### 7.1 Event sequences (observed)

| Comparison | Pairs | Same events | Different events |
|---|---:|---:|---:|
| stock and Fuzion | 863 | 835 (A–A 432, B–B 347, C–C 56) | 28 |
| stock and previous | 531 | 515 (A–A 266, B–B 212, C–C 37) | 16 |

**The differing pairs:**

| Phase | Pairs (stock–Fuzion / stock–previous) | End state | Extra events | Lines | `report:` line |
|---|---|---|---|---|---|
| `gameplay_forward`, `gameplay_deferred`, `gameplay_binary` | 7 each / 4 each | stock A; Fuzion and previous B | 3 (`P0`, `L0`, `L1`) | stock 180; Fuzion 203; previous 171 | 180; 201; 169 |
| `identity_toon_forward` | 7 / 4 | B in all | 30 (`c0`, `c1`, `P0`, `L0`, `L1`, six times) | stock 115; Fuzion and previous 275 | 113; 273 |

- **Stock's event sequence is a prefix of the other side's** in all 44
  differing pairs (Step 4, which you confirmed). The extra events come
  after stock's last event, and after the World render (§6).
- **All 33 end-state differences** (21 stock–Fuzion, 12 stock–previous)
  are in the gameplay phases, A to B. Each is what the last-event rule
  predicts: the extra events end with an E pair.
- **The extra events are of the same forms and types** as everywhere
  else. No new exception type appears.
- **The same difference is present in every folder.** It appears with
  each Fuzion SDK these folders used, from `FuzionSDK-toon-0015` to
  `FuzionSDK-si-2b`. Earlier SDKs are not in these datasets.
- **The previous-SDK logs are often shorter** than the stock and Fuzion
  logs, even where the events are the same. For example,
  `lit_s2r_rig_forward` has 166 lines (previous), 167 (stock) and 187
  (Fuzion).

### 7.2 Exports (from the accepted run records; not re-checked in Stage 0c)

The accepted si-2b-r2 results (`results.json`, archived in the
repository) record:
- **`regression.identical_output.gameplay_*`:** pass. Every recorded
  difference from stock is a documented Fuzion correction:
  - the C2 action file;
  - C12's object transforms in the scene file (`Crate`, `PhysBox`);
  - C9's inactive Standard output-transform block in
    `compositor_pass.frag.glsl`.

  Env maps differ in JPEG comment metadata only.
- **`regression.identical_output.identity_toon_forward`:** pass. No
  differing file; env maps differ in JPEG comment metadata only.
- **`regression.previous_fuzion_identical.identity_toon_forward`:**
  pass.

So, in that run, the extra handler events left the exported files
unchanged, apart from what was already accounted for.

### 7.3 Assessment

- **This is not a regression finding.** The extra events are more
  instances of the same C25 handler errors, in log output only. The
  exports are accounted for.
- **Why the Fuzion builds have them is not established.**
  - **A candidate for the gameplay phases (hypothesis, untested):**
    Fuzion's C2 and C12 changes to action baking and frame restoration.
    - The exports differ from stock only by documented corrections,
      among them the C2 action file and C12's object transforms (§7.2).
    - In the same logs, the harness's C2 and C12 checks fail for stock
      and pass for Fuzion (§7.4).
    - That shows Fuzion's C2 and C12 corrections were active in those
      exports. It does not show that they produced the extra handler
      events.
  - **A candidate for `identity_toon_forward`:** none is established.
    The Toon logs also differ in cache and environment-render messages
    (§7.4). Whether those go with the extra events causally is not
    known.

### 7.4 Output-line differences between SDK sides

**Source.** `step4-pair-lines.csv` (2,181 rows) and
`step4-pair-shapes.csv` (783 rows). You inspected and verified the
findings below. I have not read these files. You also confirmed that
the per-pair row cap dropped no rows.

**Observed output differences** (verified by you, Step 4):

| Difference | Where | What differs |
|---|---|---|
| SDK reload path | SDK pairs | The lines from the Armory add-on's reload differ between the SDK sides |
| Fuzion-specific success diagnostics | Fuzion SDK logs | Harness `OK` lines for Fuzion-specific baseline checks have no counterpart in the stock log |
| Toon cache and environment-render messages | `identity_toon_forward` | Cache and environment-render messages differ between the SDK sides |
| Stock `FAIL`, Fuzion `OK` | gameplay phases | Several harness checks print `FAIL` for stock and `OK` for Fuzion. These include the C12 transform check and the baked-action check |

**From the harness's source** (`tools/baseline/fuzion_baseline.py`; an
inference about which code printed these lines):
- Harness checks print `[fuzion-baseline] OK  <name>`, or
  `[fuzion-baseline] FAIL <name> :: <detail>`.
- The C12 transform check is `exported object transforms match the
  scene (C12)`. It fails when objects exported after an armature carry
  the last baked frame's pose: stock defect C12.
- The baked-action check is `baked bone actions move as authored`. It is
  the C2 regression check: stock defect C2.
- Both stock defects are corrected by Fuzion SDK patches: C2 by
  `sdk/patches/0002`, C12 by `sdk/patches/0005`. In the accepted
  si-2b-r2 results, the stock export cases still pass. C12's runtime
  effect on stock (`physics_fall`) is recorded as a known stock defect
  (XFAIL).

**Observed from Step 3's records** (which I have read):
- In all 44 pairs whose events differ, the World render's marker lines
  and the cmft lines are at the same line numbers on both sides.
  - The extra handler events come after the cmft lines (§6).
  - The line counts before the render are equal. So any output
    difference before it, such as a different reload line, neither adds
    nor removes lines. Where each difference sits is in the Step 4
    CSVs.
- Output differences are not confined to the pairs with extra handler
  events:
  - 720 of the 835 stock–Fuzion pairs with identical events still differ
    in line count;
  - 272 of the 515 stock–previous pairs with identical events still
    differ in line count;
  - for example, `lit_s2r_rig_forward` has the same events and the same
    last event line (140) on all three sides, with 167 (stock), 187
    (Fuzion) and 166 (previous) lines.

**What this does and does not show:**
- **Observed:** the Fuzion and previous-SDK logs differ from stock in
  output lines, and in four phases they also have extra handler events.
- **Not shown:** that any of these output differences, or the code
  paths behind them, caused the extra handler events. A Fuzion code path
  that prints differently need not trigger a dependency-graph update.
  Hundreds of pairs differ in output with no extra handler events.
- **Leads, untested:**
  - C2/C12 for the gameplay phases (§7.3);
  - the Toon cache and environment-render path for
    `identity_toon_forward`.
- **Still not described:** the exact text of the differing lines in each
  phase. It is in the two CSVs, which can be quoted directly when the
  evidence is archived.

---

## 8. Correlations and inferences

### C-1. Each incomplete header goes with one handler `[0]` dump (correlation, population-wide)

- 3,086 headers and 3,086 `MemoryError("couldn't create BPy_rna object")`
  dumps after CRLF `[0]` lines, matched one for one in line order (§4.3).
- This extends Stage 0b's C-1 from 20 headers to all of them.

### C-2. The last handler event before `report:` predicts the end state (correlation, 2,257 of 2,257)

- See §4.6. The pending rule also holds in every log.

### C-3. No World render ⇔ end state C (correlation, 2,257 of 2,257)

- Phases without a World render end with an H event and nothing after
  it. Phases with a render always have a P event or E pair after their
  last H event.
- Why the render's absence goes with this is not known (§10).

### I-1. Lines written through Python's standard error were held back and released by the next successful write or the final flush (inference)

**This rests on:**
- (a) C-1, and the fact that pending lines appear only before a fresh
  handler line that starts a complete traceback, or at the end (§4.5);
- (b) reading CPython's printing order (plan R-3 and R-5);
- (c) the harness's last lines: `sys.stdout.flush()`,
  `sys.stderr.flush()`, then `os._exit(…)`;
- (d) I-2.

**What it explains:**
- the header placed after its own dump;
- each E pair's CRLF copies placed later;
- the end states B and C.

**Not observed:** the buffer itself, its size, or why some writes
succeeded and others failed.

**A detail the inference does not by itself explain** (observed): the
line that releases pending lines is always one that starts a complete
traceback. Handler lines of H events and E pairs never release anything.
That fits a reading in which the writes that start a P print succeed,
while an H or E print's writes fail or are held. That reading is part of
R-11's account, and it is untested.

### I-2. A line's ending identifies its writer (inference, as in Stage 0b)

- **The regularity (observed):** lines that CPython's source says C
  writes (dumps, `lost sys.stderr`, and the E pairs' LF handler lines,
  which `sys_write`'s fallback would write) end in a lone LF. Lines written through Python's `sys.stderr` end in CRLF.
- **One more line fits it:** the 18 materials lines (§5), which
  Blender's report code writes with C's `printf`, also end in a lone LF
  (verified by you).
- **Not established:** why C's writes reach the file without CR.

---

## 9. What this means for the hypotheses

The plan's formal rules (§3 of `H11_D12_DIAGNOSTIC_PLAN.md`) rate each
hypothesis from Stage A and variants R, U and H. No such run has taken
place, so every hypothesis stays **inconclusive** in the plan's terms.
Below is Stage 0c's bearing on each, across all 2,257 logs.

| Hypothesis | Bearing of Stage 0c | Why | Not established |
|---|---|---|---|
| **T-1:** cut off by `os._exit` while being printed at the end | **Further weakened, not rejected** | All 149 end headers are accounted for as the pending item of the last H event. Every H event in the population has exactly one header (2,937 mid-log, 149 at the end). For T-1 to hold, each of those 149 H events would have to lose its own header, and an exit-time print would have to start in exactly those 149 logs and in none of the other 2,108 | No exit record (variant R). A print by another thread or callback at exit cannot be excluded from logs |
| **T-2:** the print fails after its first line | **Supported for all 3,086 linked prints** | Each wrote its header, then left a dump and `lost sys.stderr` | Why each print failed. The dump records the exception being printed, not the printing error |
| **T-2b:** the print failed earlier; its header was held and released by the final flush | **Supported population-wide by line order and count; mechanism not observed** | Pending lines appear only before a fresh handler line or after `report:` (§4.5). No fresh handler line appears while something is pending. The 149 headers are released after `report:`, where the harness's final `sys.stderr.flush()` runs | No run has removed the buffering (variant U) to show the header moving mid-log |
| **T-3** (D-11's wording, or D-12e's if approved): Armory's export of certain World configurations raises the exception | **Not supported** | No exception print outside handler events in any log. No exception type unique to the C logs. The linked exception was printed for handler `[0]`. The same form occurs in 1,266 A and B logs. Under D-11's wording ("near the end"), the C logs' last handler event is 18 to 35 lines before `report:` | Not formally rejected: no frames were recovered, so code called within handler `[0]`'s call is not excluded. The World configuration still correlates with the end state (C-3) |
| **R-11** (holding level, by recursion depth) | **Consistent, untested** | It accounts for the three event forms and for end states B and C. Archived S2b found that C25's outcomes alternate with the recursion limit's parity (`H11_RESULTS.md`) | No depth record. R-11 as written does not predict that a failed print is always followed by a successful one (§4.5); whether it fits depends on depth changes that are not recorded. Stock CPython not tested |

**Handler `[0]`:** the logs show the index only. That `[0]` is Goo's
`goo_engine_light_groups.sync_dg_handler`, and `[1]` is Armory's
`on_depsgraph_update_post`, comes from S2 and S2b's handler listings for
the same Goo build (`H11_RESULTS.md`). It is not re-observed in these
logs.

**Not Fuzion-specific:** all four exception forms, all three end states,
all nine C phases and the incomplete-header pattern also occur under
the stock SDK. Four Fuzion phases have additional handler events of the
same forms (§7).

---

## 10. What remains uncertain

1. **The release mechanism.** Which buffer holds lines, at which call
   depth, and why release happens only on the writes that start a
   complete traceback. These are inferred (I-1) and part of R-11, and
   untested.
2. **Why each linked print failed.** The dump records the exception
   being printed, not the error that stopped the print.
3. **Where the `MemoryError` was raised** within handler `[0]`'s call:
   in Goo's handler, in a nested Armory handler call, or in code they
   called. Its message comes from Blender's RNA layer and replaces the
   original error.
4. **Why the C phases end with an H event.** They have no World render,
   and every render phase has more handler events after its last H
   event. The causal path, for example recursion depth or timing, is
   not known.
5. **Why no H event or header occurs after a render starts,** in any
   log.
6. **Why the Fuzion and previous-SDK logs have extra handler events** in
   four phases (§7). The C2/C12 lead and the Toon cache/environment-render
   lead are hypotheses. The output differences of §7.4 co-occur with the
   extra events, but they also occur in hundreds of pairs without extra
   events.
7. **The exact text of the differing output lines** in SDK pairs. §7.4
   describes their kinds from your verified findings. The lines
   themselves are in two Step 4 CSVs I have not read.
8. **Blender's exit codes** are unknown (Stage 0's limitation).
9. **The line-ending attribution** (I-2) is an inference.
10. **Coverage:**
    - Windows only, Goo Engine 4.4.3, seven folders written between
      14 and 16 December 2026, with the SDKs those runs used.
    - The 858 Linux logs are outside these datasets.
    - Vanilla Blender was not examined (D-12d).
11. **The materials line's ending is now settled:** all 18 lines end in
    a lone LF (verified by you, §5). That C wrote them remains an
    inference (I-2).

---

## 11. Effect on tracked items (no change made)

- **H11: open.** It stays open until the Python-error log check (D29(a))
  is implemented, validated and accepted.
  - The 149 end-of-log headers stay counted separately (D-11).
  - **New for the record:** the same logs contain 2,937 mid-log
    incomplete headers of exactly the same linked form. H11's count
    covers end-of-log headers only.
  - **D-12's identification question: closed by your decision** (§1,
    item 10), with your conclusion: the 149 are structurally linked, by
    log ordering and counts, to earlier `depsgraph_update_post[0]`
    exception-print failures; the buffering/release mechanism remains
    inferred, not experimentally demonstrated.
  - The 149 stay independently tracked under H11. They are not
    reclassified as C25 defects proven by a run. How the H11 and D-11
    records word this is for the documentation update, when you
    authorise it.
- **C25: open.** Every exception print in the 2,257 logs is a C25
  handler error, under stock, Fuzion and previous SDKs alike. Every log
  has at least one. The extra events in four Fuzion phases (§7) are more
  instances of the same errors, not a new defect.
- **F3: open, unaffected.** Stage 0c says nothing about the shader-group
  constants signature.
- **C26:** candidate, unaffected.
- **Gate 2b:** accepted, with `FuzionSDK-si-2b`. **Gate 2c:** blocked.
- **D29(a), design input only** (for when you consider it):
  - The structural rule held in all 2,257 logs. An incomplete header is
    "linked" if it directly follows the `lost sys.stderr` of an H
    event's dump, or ends a log whose last handler event is H. Every
    header in these logs is linked, so an unlinked header in a future
    log would be a new signal.
  - A check that counts `Error in` lines naively would double-count the
    4,564 E-pair lines and their copies.
  - The check must not count Blender report lines such as `Error: Node
    type ShaderNode undefined` as Python exceptions.
  - Reporting mid-log and end-of-log headers separately would keep the
    149 comparable.
- **D29(b1), a prediction** (for its validation, if you authorise it):
  if removing the recursion removes C25's handler errors, every handler
  event should disappear from these phases' logs. That includes the
  3,086 headers, 7,650 dumps and 8,300 tracebacks, and with them end
  states B and C. The SDK differences of §7 would also disappear.
  Archived S2b's G4 cases point that way, but they are not these export
  logs.

---

## 12. Recommendation

### 12.1 D-12b and D-12c: held in reserve (your decision)

- **What they were for:**
  - **D-12b:** tools and a Linux self-test.
  - **D-12c:** Stages A and B on Windows (12 processes), to tell T-1
    from T-2b and recover the exception's frames.
- **Why identification no longer needs them:** Stage 0b's §9.2 set out
  the outcome "all rules hold everywhere". Its recommended step was to
  close D-12's identification question, and not to run D-12c to
  identify the source. Stage 0c found that outcome: every rule held in
  every log, with no unlinked header and no non-handler exception.
- **What only runs can still add:**
  - a demonstration of the hold-and-release mechanism (variant U). That
    would move T-2b from "supported by line order" to "supported by a
    run";
  - the `MemoryError`'s frames (variant H), to rate T-3 formally;
  - an exit record (variant R), to reject T-1 formally.
- **Your decision:** hold D-12b and D-12c in reserve. Closing H11
  depends on the D29(a) log check, not on D-12's mechanism question.
  D29(b1)'s validation, if you authorise it, would test the prediction
  of §11 on the actual fix.
- **If you do want formal ratings,** a narrowed D-12c is possible: one C
  phase and one B control, variants U and H only, about four processes
  instead of 12. I would propose it in detail only if you ask.

### 12.2 D-12d: not recommended now

Under Goo, Stage 0c shows the same handler-error forms and the same
incomplete-header pattern under both the stock and Fuzion SDKs. Four
Fuzion phases have additional handler events (§7), of the same forms. A
vanilla-Blender comparison would not change the identification.

### 12.3 D-12e: still recommended

No C log shows an exception near the end: the last handler event is 18
to 35 lines before `report:`. "Near the end" has no support in any of
the 2,257 logs.

### 12.4 Optional read-only work (each needs your authorisation; none started)

1. **Archived S2/S2b/G4 logs, here on Linux.** Apply Stage 0c's rules to
   the archived S2 and S2b logs in the repository. Check whether
   headers and the `MemoryError("couldn't create BPy_rna object")` dumps
   vanish in the G4 cases. This is low cost and needs no Windows time.
2. **The SDK differences.** Read the Fuzion code paths, starting with
   C2/C12, to explain the extra handler events in the gameplay and Toon
   phases. This is low priority: the exports are accounted for.
3. **The extra handler events' cause.** If wanted, read Fuzion's C2/C12
   and Toon export paths to see whether either triggers a
   dependency-graph update after the World render. This is the same
   low-priority item as 2, narrowed by §7.4's leads.

### 12.5 Documentation (pending your authorisation; not done)

When you authorise a documentation update, these would be its parts:
- archive the Stage 0b files (10) and the Stage 0c files (17), with a
  README and `SHA256SUMS`, under `docs/phase3/test-results/`;
- archive the step scripts I supplied, labelled as supplied and not as
  executed. Add the ChatGPT-reformatted Step 1 and Step 2 commands if
  you have them, labelled as conversation-derived, as was done for
  D-12a's command provenance. Add your console summaries;
- add Stage 0b and Stage 0c to `H11_D12_DIAGNOSTIC_PLAN.md` (as R-12 and
  R-13) and to `H11_RESULTS.md`;
- correct Stage 0b's statement about handler errors after the World
  render (§6);
- record the 2,937 mid-log headers alongside the 149;
- record the materials probe line as a harness note (§5);
- correct the outdated wording in `M2_STATUS.md` §17.21;
- record your decision closing D-12's identification question, with
  your conclusion's wording, and that D-12b and D-12c are held in
  reserve.

---

**Status:** Gate 2b accepted (`FuzionSDK-si-2b`); Gate 2c blocked; H11,
C25 and F3 open; C26 a candidate. D-12g Stage 0c accepted. D-12's
identification question closed; T-1, T-2, T-2b, T-3 and R-11 formally
inconclusive. D-12b and D-12c held in reserve. D-12b, D-12c, D-12d and
D-12e are not authorised. D29(a), D29(b1), SDK patch 0017, F3 and C26
fixes, and the optional S2/S2b/G4 analysis are not authorised. The GPL
provenance review remains a release blocker, and AV TEST checks remain
deferred.
