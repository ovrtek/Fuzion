# D-12f Stage 0b: completion report

**Date:** 17 December 2026
**Scope:** D-12f. A read-only reading of the middle of ten existing Windows
export logs in `C:\Fuzion\TestResults-si-2b-r2` (Goo Engine 4.4.3; stock and
Fuzion SDK sides; five forward phases).
**Status:** draft for your review. It is not in the repository. Nothing was
committed, pushed or merged, and no project document was changed.

**How each statement is labelled:**
- **Observed:** read directly from the hash-verified logs or CSVs.
- **Correlation:** a pattern across observations. It does not by itself
  link two lines causally.
- **Inference:** a conclusion that also rests on something not observed
  here, such as reading source code. Each one names what it rests on.
- **Hypothesis:** R-11 and T-1 to T-3, as defined in
  `H11_D12_DIAGNOSTIC_PLAN.md`. None of them has been tested by a run.

---

## 1. Summary

1. **Integrity held throughout.** The results folder's fingerprint is the
   same at Stage 0, step 2 and step 5:
   `56825 files, 7135341781 bytes, newest 2026-12-16T00:42:39.8913761Z`.
   All ten logs kept their step 2 SHA-256, size and last-write time. No
   Blender or Krom process was started.
2. **Every exception print in the ten logs belongs to a
   `depsgraph_update_post` handler error** (observed). Each of the 44
   fallback dumps and the 38 complete tracebacks starts on the line
   directly after an `Error in bpy.app.handlers.depsgraph_update_post[i]:`
   line. None of `Error in sys.excepthook`, `Exception ignored in` or
   `Exception in thread` occurs.
3. **Three dump types, each tied to one kind of handler line** (observed):

   | Type | Count | Comes after |
   |---|---:|---|
   | `MemoryError("couldn't create BPy_rna object")` | 20 | a `[0]` line ending in CRLF |
   | `RecursionError` (empty repr) | 12 | a `[0]` line ending in LF |
   | `MemoryError` (empty repr) | 12 | a `[1]` line ending in LF |

   No type is unique to the affected (C) phases.
4. **The 20 incomplete headers match the 20 `MemoryError("couldn't create
   BPy_rna object")` dumps one for one, by order and count** (correlation).
   - 16 are mid-log. Each sits on the line directly after that dump's
     `lost sys.stderr` line, and directly before the next `Error in` line.
   - The other 4 are the end-of-log headers of the two C phases. In each,
     the last handler event before `report:` is such a dump, and no
     header follows it before `report:`.
5. **The last handler event before `report:` predicts the end state in
   all 10 logs** (correlation). The C phases differ from their B controls
   only in that last event.
6. **For the hypotheses:**
   - Stage 0b supports T-2b by order and count.
   - It weakens T-1 but does not reject it.
   - It gives T-3 no support.
   - It is consistent with R-11 but does not test it.

   None is confirmed. The plan's formal ratings (§3) still need runs.
7. **Recommendation: hold D-12b.** First, a separately authorised
   read-only population check (proposed **D-12g**, "Stage 0c"). It would
   test whether these rules hold for all 149 end-of-log headers and all
   2,257 logs. Details in §9.

---

## 2. Scope, integrity and provenance

### 2.1 The ten logs

`C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\{stock,fuzion}\<phase>.log`

| Phase | Role (R-9) | Lines (stock / fuzion) | `report:` line (stock / fuzion) |
|---|---|---|---|
| `identity_transparent_forward` | affected, end C | 56 / 56 | 55 / 55 |
| `lit_s2r_orthoenv_forward` | affected, end C | 128 / 151 | 127 / 150 |
| `identity_sun_forward` | control, end B | 113 / 113 | 111 / 111 |
| `lit_s2r_orthosky_forward` | control, end B | 179 / 202 | 177 / 200 |
| `lit_s2r_sun_forward` | control, end A | 129 / 150 | 129 / 150 |

All ten logs are valid UTF-8, with no BOM and no lone CR. Each mixes CRLF
and bare-LF line endings (step 2).

### 2.2 Integrity checks (steps 1–5)

| Check | Result |
|---|---|
| Fingerprint of `TestResults-si-2b-r2`: step 1, step 2 (before) and step 5 (after) | identical, and equal to Stage 0's |
| The ten logs' SHA-256 at steps 3, 4 and 5, against step 2 | identical every time |
| The ten logs' size and last-write time at step 5, against step 2 | identical |
| Stage 0's five CSVs in `C:\Fuzion\D12Diag\stage0` against the repository archive | identical (SHA-256) |
| The step 3/4 CSVs on disk against the copies uploaded for review | identical (SHA-256) |
| Blender or Krom processes (steps 1 and 5) | 0 |
| User name or profile path in any written CSV | none |
| Files written | only in `C:\Fuzion\D12Diag\stage0b\`, 10 in total |

### 2.3 Inventory of `C:\Fuzion\D12Diag\stage0b\`

From the step 5 `SHA256SUMS`. The 9 listed files plus `SHA256SUMS` itself
make 10. Of the 9, 7 were also checked here against the uploaded copies:
the step 3/4 CSVs, the two fingerprint files and `stage0-csvs.csv`.

| File | Step | SHA-256 | Checked here |
|---|---|---|---|
| `before-fingerprint.csv` | 2 | `8910e82e…c7548` | yes |
| `log-files-before.csv` | 2 | `0c2a6478…caf9e` | no (not uploaded) |
| `step3-counts.csv` | 3 | `25079d80…7c8be` | yes |
| `step3-lines.csv` | 3 | `8a3c17da…f96e6a` | yes |
| `step4-dumps.csv` | 4 | `1765b0c0…b6348` | yes |
| `step4-landmarks.csv` | 4 | `21110549…47cb4` | yes |
| `after-fingerprint.csv` | 5 | `20db86cf…87563` | yes |
| `log-files-after.csv` | 5 | `a677f59d…bbf1a` | no (not uploaded) |
| `stage0-csvs.csv` | 5 | `388ad33b…559a0` | yes |
| `SHA256SUMS` | 5 | `114038572b…30e2` (of the uploaded copy) | — |

### 2.4 Provenance notes (for any later archiving)

- **Step 3:** you ran a reformatted text of my step 3. It adds a sanitised
  `NextText` column and words some messages differently; the logic is
  equivalent. Your console paste is the record of the text as run.
- **Steps 4 and 5:** reported as passed. I have the step 4 CSVs and four
  of the step 5 files. Your console transcripts of steps 4 and 5 were not
  pasted. If the outputs are archived later, those transcripts would
  complete the record.

---

## 3. Observations from the ten logs

**Stock and Fuzion:** each phase's stock and Fuzion logs have the same
sequence of handler events, on the same line numbers, up to the last
handler event. They differ only in harness output after it, so their
`report:` lines differ. Each row below therefore covers both logs.

### 3.1 Counts per log (step 3; the same for both SDKs)

| Phase (end) | `[0]` lines (LF) | `[1]` lines (LF) | Dumps = `lost` | Tracebacks: complete / incomplete | Incomplete header lines | Last line |
|---|---|---|---:|---|---|---|
| transparent (C) | 5 (1) | 2 (1) | 3 | 2 / 1 | 56 (end of log) | the header |
| orthoenv (C) | 11 (1) | 2 (1) | 6 | 5 / 4 | 21, 39, 57, end of log (128 / 151) | the header |
| identity_sun (B) | 6 (2) | 4 (2) | 4 | 2 / 0 | — | a `[1]` line |
| orthosky (B) | 12 (2) | 4 (2) | 7 | 5 / 3 | 21, 39, 57 | a `[1]` line |
| sun (A) | 7 (0) | 0 | 2 | 5 / 2 | 28, 46 | `report:` |

Totals over the ten logs:
- `[0]` lines: 82. `[1]` lines: 24.
- Fallback dumps: 44.
- Complete tracebacks: 38. Incomplete headers: 20.
- `Error in sys.excepthook`, `Exception ignored in`, `Exception in
  thread`, and any marker part-way through a line: 0.
- **Line endings:**
  - Every dump line and every `lost sys.stderr` line ends in a bare LF.
  - Every traceback and `  File "` line ends in CRLF.

### 3.2 Exception types in the fallback dumps (step 4)

Each dump has five `object …` lines, all ending in LF, followed by
`lost sys.stderr`. Line numbers are the dump's first line, the same in
both SDKs. Each count covers both SDKs.

| Type and repr | After | Count | Dump lines |
|---|---|---:|---|
| `MemoryError("couldn't create BPy_rna object")` | `[0]`, CRLF | 20 | transparent 38; orthoenv 15, 33, 51, 97; orthosky 15, 33, 51; sun 22, 40 |
| `RecursionError`, empty repr | `[0]`, LF | 12 | transparent 12; orthoenv 66; identity_sun 12, 35; orthosky 66, 89 |
| `MemoryError`, empty repr | `[1]`, LF | 12 | transparent 19; orthoenv 73; identity_sun 19, 42; orthosky 73, 96 |

- **By phase type:** the message-bearing MemoryError appears in both C
  phases, in one B phase (orthosky) and in the A phase. No type occurs
  only in the C logs.
- **Addresses:** within each process, the MemoryError dumps share one
  object address. This is recorded only; nothing is concluded from it.

**What a dump represents** (inference, by reading CPython 3.11's
`_PyErr_Display` in `Python/pythonrun.c`):
- When printing an exception fails, CPython dumps the exception that was
  being printed, then writes `lost sys.stderr`.
- So a dump's type is the handler's exception. It is not the error that
  stopped the print. What stopped each print is not recorded.

**Where the message comes from** (inference, by reading Goo Engine
4.4.3's `bpy_rna.cc`, about line 8390):
- `couldn't create BPy_rna object` is set as a `MemoryError` in
  `pyrna_prop_CreatePyObject` when creating a Python wrapper for an RNA
  property fails.
- It replaces whatever error made that call fail. So the underlying
  failure is unknown. It may or may not be the recursion limit.

### 3.3 The three forms of handler event

The names P, H and E are labels for this report.

| Form | Lines, in file order | Count over the 10 logs |
|---|---|---:|
| **P** | `Error in …[0]:` (CRLF) → complete traceback (CRLF) | 38 |
| **H** | `Error in …[0]:` (CRLF) → dump of `MemoryError("couldn't create BPy_rna object")` (LF) → `lost sys.stderr` (LF) → … → **incomplete header** (CRLF) | 20 |
| **E pair** | `Error in …[0]:` (LF) → `RecursionError` dump → `lost` (LF); `Error in …[1]:` (LF) → empty `MemoryError` dump → `lost` (LF); later, the **same two `Error in` lines again, with CRLF and no detail** | 12 pairs |

### 3.4 Each log's sequence (line numbers; the same in both SDKs unless shown)

| Phase (end) | Events before `report:` | After `report:` |
|---|---|---|
| transparent (C) | P 4 · E pair 11/18 · copies 25–26 · P 27 · **H 37** (dump 38, `lost` 43) | header 56 |
| identity_sun (B) | P 4 · E pair 11/18 · copies 25–26 · P 27 · **E pair 34/41** | copies 112–113 |
| orthoenv (C) | P 4 · H 14 (header 21) · P 22 · H 32 (header 39) · P 40 · H 50 (header 57) · P 58 · E pair 65/72 · cmft 79–81 · copies 84–85 · P 86 · **H 96** (dump 97, `lost` 102) | header 128 / 151 |
| orthosky (B) | P 4 · H 14 (21) · P 22 · H 32 (39) · P 40 · H 50 (57) · P 58 · E pair 65/72 · copies 79–80 · P 81 · **E pair 88/95** · World render 102–136 · cmft 140–142 | copies 178–179 / 201–202 |
| sun (A) | P 4 · P 11 · H 21 (28) · P 29 · H 39 (46) · P 47 · **P 54** · World render 61–93 · cmft 97–99 | nothing |

### 3.5 Where each incomplete header sits (observed)

- **The 16 mid-log headers:** each is on the line directly after an
  H event's `lost sys.stderr` line, and directly before the next CRLF
  `Error in …[0]:` line.
- **The 4 end-of-log headers:**
  - each is the log's last line, directly after `report:`;
  - each log's last handler event before `report:` is an H event (37, 96)
    whose `lost` line (43, 102) is not followed by a header before
    `report:`.
- **The count:** 20 H events and 20 incomplete headers. Each H event's
  `lost` line is followed by exactly one incomplete header before the
  next handler-error line, or at the end of the log. No incomplete header
  appears anywhere else.

### 3.6 Where each bare-LF `Error in` line reappears (observed)

- There are 12 E pairs: 24 lines ending in bare LF, each followed by its
  own dump.
- For every pair, the same two lines appear again later, with CRLF and no
  detail, in the same order (`[0]`, then `[1]`):
  - **8 pairs mid-log:** directly before the next CRLF `Error in …[0]:`
    line (lines 25–26, 84–85, 79–80);
  - **4 pairs after `report:`:** in the B logs (112–113; 178–179 or
    201–202).
- These copies are the "headers without detail" that S0 counted. S0's
  per-log counts (2, 2, 4, 4 and 0) match them.

### 3.7 The end state and the last handler event (correlation, 10 of 10 logs)

| Last handler event before `report:` | End state | Logs |
|---|---|---|
| P | A: nothing after `report:` | sun (2) |
| E pair | B: the pair's CRLF copies after `report:` | identity_sun, orthosky (4) |
| H | C: one incomplete header after `report:` | transparent, orthoenv (4) |

### 3.8 Affected phases against their controls (observed)

- **transparent (C) against identity_sun (B):**
  - identical events on identical lines through line 28 (P, E pair,
    copies, P);
  - they differ only in the last event: transparent ends with **H**
    (line 37); identity_sun ends with an **E pair** (34/41).
- **orthoenv (C) against orthosky (B):**
  - identical events on identical lines through line 78 (P, H, P, H, P,
    H, P, E pair);
  - each then releases its copies and has one P event;
  - they differ only in the last event: orthoenv ends with **H** (line
    96); orthosky ends with an **E pair** (88/95).

### 3.9 World render and cmft landmarks (step 4)

| Phase | Cycles World render (`_arm_envmap_render`) | cmft (`CMFT info:`) | Last handler event |
|---|---|---|---|
| transparent (C) | none | none | 37 |
| orthoenv (C) | none | 79–81 | 96 (after cmft) |
| identity_sun (B) | 48–80 | 84–86 | 41 (7 lines before the render) |
| orthosky (B) | 102–136 | 140–142 | 95 (7 lines before the render) |
| sun (A) | 61–93 | 97–99 | 54 (7 lines before the render) |

- In the B and A logs, no handler error occurs during or after the World
  render.
- The two C logs have no World render. In orthoenv, handler events
  continue after cmft.

---

## 4. Supporting evidence from the archived S2 and S2b runs (outside Stage 0b's ten logs)

**What this is:** a check made here, read only, on the archived copies in
`docs/phase3/test-results/h11-s2-windows/` and
`docs/phase3/test-results/h11-s2b-windows/`. These are earlier
diagnostic runs on your machine with Goo Engine 4.4.3. They are not
part of D-12f's ten logs, and they are labelled separately here.

| Archive | Incomplete headers | Line before | Line after |
|---|---:|---|---|
| S2 (`s2-sweep`, `s2-si2b`, `s2-stock`) | 12 | `lost sys.stderr`, from a `MemoryError("couldn't create BPy_rna object")` dump, in every case | `H11-TRIGGER-END …`, in every case |
| S2b (`inc-*`, `s2b-sweep`) | 358 | the same, in every case | an `H11-INC-STEP END …` or `H11-TRIGGER-END …` marker, or the next `Error in …` line, in every case |

- **How the markers are written:** both tools write them with
  `sys.stderr.write`: `h11_handler_loop.py` lines 299 and 304, and
  `h11_incremental_export.py` line 130.
- **What this shows (correlation):** in 370 incomplete headers from
  controlled runs, the header is always the line just before the next
  line written through Python's `sys.stderr`.
- **None is at the end of a log,** because those tools always write a
  marker afterwards.
- This is the same pattern as the 16 mid-log headers in §3.5.

---

## 5. Correlations and inferences

### C-1. Each incomplete header goes with the H event before it (correlation)

- **Evidence:** order and count in 10 logs (§3.5), and the same pattern
  in 370 headers in the S2/S2b archives (§4).
- **What is missing:** nothing in the log ties a header to a dump by an
  identifier. The link is positional.

### C-2. The last handler event before `report:` predicts the end state (correlation)

- **Evidence:** 10 of 10 logs (§3.7).
- **What is missing:** the rule has not been tested on the other 2,247
  logs.

### I-1. Lines written through Python's standard error were held back and released later (inference)

**The order inversion (observed):**
- In each H event, the CRLF header comes **after** the LF dump and
  `lost` line.
- Yet by CPython's source (`_PyErr_Display`, then `print_exception` and
  `PyTraceBack_Print`), the header is written **before** the frames, and
  the dump is written only after printing has failed.

**What it suggests:**
- The header was held in a Python-level buffer of `sys.stderr` while the
  C-level fallback wrote straight to the file.
- The held header then came out with the next successful write through
  `sys.stderr`:
  - mid-log, that write is the next `Error in` line;
  - in S2/S2b, it is the tool's marker;
  - at the end, it is the harness's final `sys.stderr.flush()` (R-3,
    corrected).

**The E pairs show the same signature:**
- The bare-LF `Error in` lines are written at once, by C (`sys_write`'s
  `fputs` fallback, by source).
- Their CRLF copies come out at the next successful write or the final
  flush.

**This rests on:**
- (a) C-1;
- (b) reading CPython's printing order;
- (c) I-2.

The buffer itself was never observed.

### I-2. A line's ending identifies its writer (inference)

- **The regularity (observed):** in all ten logs, and in the S2 archive,
  the lines that CPython's source says C writes (dumps, `lost
  sys.stderr`, `sys_write`'s fallback) end in a bare LF. The lines written
  through Python's `sys.stderr` end in CRLF.
- **Why that would be:** on Windows, Python's text layer translates
  `\n` to `\r\n`. Why C's writes reach the file without CR has not been
  established.

### I-3. R-11's depth account fits every form seen (hypothesis, untested)

| Form | What R-11 would say happened |
|---|---|
| H | the `Error in` line was written at once; the header, one call deeper, fell in the holding level and was held |
| E pair | the `Error in` line fell in the holding level and was held (with an immediate C fallback copy); the header, one level deeper still, was lost (no header at all) |
| P | the whole print had room |

- Stage 0b has no record of recursion depth, so it cannot test R-11.
- **Archived evidence that fits (not proof):** S2b found that C25's
  outcomes alternate with the recursion limit's parity
  (`H11_RESULTS.md` §3.3, §10.3).

---

## 6. What this means for the hypotheses

The plan's formal rules (§3 of `H11_D12_DIAGNOSTIC_PLAN.md`) rate each
hypothesis from Stage A and variants R, U and H. No such run has taken
place, so the documents keep every hypothesis **inconclusive**. Below is
Stage 0b's bearing on each, for these 4 end-of-log headers (and the 16
mid-log headers).

| Hypothesis | Bearing of Stage 0b | Why | Not established |
|---|---|---|---|
| **T-1:** cut off by `os._exit` while being printed at the end | **Weakened, not rejected** | Each end-of-log header is already accounted for by the last H event. That event's header would otherwise be the only H header missing (16 of 16 mid-log H events show theirs). T-1 would need that header lost by a different path, plus an exit-time print starting in exactly the C logs | No exit record (variant R). A thread printing at the exit cannot be excluded from logs |
| **T-2:** the print fails after its first line | **Supported, for the linked prints** | Each linked print wrote the header and then failed: a dump and `lost sys.stderr` | Why it failed. The dump holds the handler's exception, not the printing error |
| **T-2b:** the print failed earlier; its header was held and released by the final flush | **Supported by order and count; mechanism not observed** | The linked prints ran at lines 37 and 96, long before `report:`. The mid-log headers and 370 archived headers show the same hold-then-release order (I-1). End-of-log release by the final flush fits R-3 | No run has removed the buffering (variant U) to show the header moving mid-log |
| **T-3** (D-11's wording, or D-12e's if approved): Armory's export of certain World configurations raises the exception | **Not supported** | No exception print outside handler events. No type unique to the C logs (the plan's Stage 0b lead is absent). The linked exception was raised within a call of handler `[0]` (Goo's `sync_dg_handler`), and the same type occurs in the B and A controls | Not formally rejected: no frames, so code called within the handler call is not excluded. The World configuration still correlates with the end state through the form of the last event (§3.8, §3.9) |
| **R-11** (holding level, by depth) | **Consistent, untested** | It accounts for H, E pairs and P (I-3), and for the B and C end states | No depth record; stock CPython not tested (D-12b's self-test) |

**For C25 and D-11:**
- In these 10 logs, every incomplete header goes, by order and count,
  with an exception printed for handler `[0]`. That is Goo's
  `sync_dg_handler`, the handler C25 concerns.
- This is consistent with C25 as the source. It is a correlation, not a
  recovered traceback.
- So the 149 headers stay counted separately under H11 (D-11), with
  their cause formally unknown.
- Reclassifying them is your decision. I recommend waiting for the
  population check (§9), because Stage 0b covers only 4 of the 149.

**Not Fuzion-specific in these logs:** each stock log and its Fuzion log
show the same events on the same lines.

---

## 7. What remains inconclusive

1. **Coverage.**
   - Stage 0b read 4 of the 149 end-of-log headers (2.7%), in one results
     folder and forward phases only.
   - Not read: `lit_s2r_orthoenvoff`, `lit_s2r_orthofilltransparent`,
     `lit_s2r_infoenv_forward`, the deferred variants, and the six older
     folders.
2. **How holding back works** (which buffer, which call depth). It is
   inferred (I-1), and R-11's mechanism is untested.
3. **Why each linked print failed.** The dump records the exception
   being printed, not the error that stopped the print.
4. **Where the MemoryError was raised** within handler `[0]`'s call: in
   Goo's handler, in nested Armory handler calls, or in code they called.
   The message comes from Blender's RNA layer and replaces the original
   error (§3.2).
5. **Why the last event is H in the C phases and an E pair in the B
   phases.** The World-export path correlates (no Cycles World render in
   C), but the causal path, for example depth or timing, is unknown.
6. **Lines that matched no marker were not classified.** Examples:
   transparent 44–54, orthoenv 103–126 (stock) or 103–149 (Fuzion).
   - An exception printed without a header (a bare `Type: message` line)
     or a warning would not have been counted.
   - Which stream wrote these lines is not known.
   - T-2b expects no successful `sys.stderr` write between the last H
     event and `report:`. That is consistent with the logs, but not
     verified.
7. **The complete tracebacks' final exception lines** were outside the
   authorised observations and were not tallied.
   - S0's per-log RecursionError counts fit every complete traceback
     ending in `RecursionError`. For example, sun has 5 complete
     tracebacks, no RecursionError dump, and S0 counts 5.
   - Stage 0b did not read those lines, so this is not verified.
8. **Blender's exit codes** are unknown (Stage 0's limitation).
9. **The line-ending attribution** (I-2) is an inference.

---

## 8. Effect on tracked items (no change made)

- **H11:** open. The 149 headers stay tracked separately, cause unknown.
  Stage 0b adds a structural signature for 4 of them, and 16 mid-log
  incomplete headers. The mid-log ones are outside the 149, which counts
  end-of-log headers only.
- **C25:** open. Stage 0b adds observational detail on how its handler
  errors appear in export logs (§3.3).
- **F3:** open, unaffected.
- **Gate 2b:** accepted. **Gate 2c:** blocked.
- **D-12b, c, d, e:** not authorised. My recommendations follow in §9.
- **D29(a) design** (for when you consider it): Stage 0b suggests a
  structural rule. An incomplete header directly after a handler
  fallback's `lost sys.stderr` line, or at the end of a log whose last
  handler event is H, could be told apart from an unlinked incomplete
  header. Whether to use such a rule is your decision. It should wait
  for the population check.

---

## 9. Recommendation for the next investigation

### 9.1 D-12b: hold

- **D-12b's purpose:** the Linux self-test and the R/U/H tools, which
  serve Stages A and B.
- **Stage 0b has already shown, for these logs,** what U and H were
  designed to find first:
  - that the header's print ran earlier and was released at the end
    (U's question), by order and count;
  - which exception it belongs to (H's question), by type, but without
    frames.
- **What is left for runs:** the mechanism (R-11) and the frames. These
  matter less for a decision than whether the pattern holds across all
  149 headers.
- **The cheaper next step** is a read-only check of that.

### 9.2 Proposed D-12g: Stage 0c, a read-only population check (requires your authorisation)

**Question:** do C-1, C-2 and the related rules hold in every log of the
seven folders Stage 0 read?

**Hypotheses tested** (each one is a rule over all 2,257 logs):

| Rule | Statement |
|---|---|
| **R-a (pairing)** | Every incomplete header either (i) sits directly after the `lost sys.stderr` of a dump of `MemoryError("couldn't create BPy_rna object")` that follows a CRLF `Error in …[0]:` line, and directly before the next CRLF `Error in` line; or (ii) is the last line of a log whose last handler event before `report:` is such an event |
| **R-b (end state)** | Each log's end state is what its last handler event before `report:` predicts: H gives C; an E pair gives B; P or no event gives A |
| **R-c (copies)** | Each bare-LF `Error in` line has a later CRLF copy, in the same order |
| **R-d (no other exceptions)** | No traceback, dump or bare exception line outside handler events, and no `Error in sys.excepthook`, `Exception ignored in` or `Exception in thread` lines |

**Method:**
- PowerShell 7.7.1, read only, one step at a time, as in Stage 0b.
- The same byte-level line splitting (CR/LF recorded, no
  normalisation).
- Outputs only under `C:\Fuzion\D12Diag\stage0c\`.
- No Blender, Krom or new tools.

**Records:**
- per log: end state; last-event form; header positions; dump-type
  tally; each rule held or broken;
- for each break: the log, its line numbers, and sanitised neighbouring
  lines.

**Safety:**
- the seven folders' Stage 0 fingerprints checked before and after;
- per-log SHA-256 recorded before and checked after;
- stop at once on any fingerprint or hash mismatch, or on an unexpected
  file in the output folder;
- user name and profile path sanitised and leak-checked.

**Acceptance:**
- all 2,257 logs read;
- both fingerprints unchanged;
- each rule reported as "holds in N of M", with line references for every
  break;
- the 149 end-of-log headers each classified as (i), (ii) or unlinked.

**Outcomes:**

| Outcome | Meaning | Next step I would recommend |
|---|---|---|
| All rules hold everywhere | The 149 headers are linked population-wide, by structure, to C25 handler `[0]` events (still a correlation) | Close D-12's identification question as "linked by structure, mechanism inferred". Do not run D-12c to identify the source. Consider the structural rule for D29(a). Predict, for D29(b1)'s validation if authorised, that removing the recursion removes the headers |
| Some logs break a rule | The breaks are the cases still unexplained | A narrowed D-12b/c, aimed at those phases and logs only |
| A non-handler exception is found | A new lead for T-3 or another source | Report it at once; plan from it |

**Optional (b), done here on Linux, read only, needing no Windows time:**
- Apply the same rules to the archived S2/S2b logs in the repository.
- Include their G4 and G5 cases, to see whether incomplete headers and
  the MemoryError dumps vanish where G4 removes the recursion.
- This also needs your authorisation; I have not done it.

### 9.3 D-12e

- **Recommendation:** still yes.
- Stage 0b found no exception near the end of the C logs: their last
  handler event is at line 37 of 56 and line 96 of 128 (stock). "Near
  the end" has no support.
- Under either wording, Stage 0b gives T-3 no support.

### 9.4 Documentation (pending your authorisation; not done)

When you authorise a documentation update, these would be its parts:
- archive the 10 `stage0b` files, the five step scripts as given and as
  run, and your console transcripts, with a README and `SHA256SUMS`;
- add Stage 0b's results to `H11_D12_DIAGNOSTIC_PLAN.md` (as R-12) and
  to `H11_RESULTS.md`;
- correct the outdated wording in `M2_STATUS.md` §17.21.
