# H11, D-12: a diagnostic plan for the incomplete end-of-file traceback headers

**Dates:** proposed 16 December 2026. Revised 17 December 2026, after
Stage 0. Updated 17 December 2026, after Stages 0b and 0c (R-12, R-13,
§12).

**Status:**

- **D-12a (Stage 0): done and closed** on 17 December 2026, by your
  decision. It only read existing files on Windows.
  - Results: R-9 below and `H11_RESULTS.md` §15.8.
  - Evidence: `test-results/h11-d12-stage0-windows/`.
- **D-12f (Stage 0b): done and accepted** on 17 December 2026. It read
  ten existing Windows export logs in full, read only.
  - Results: R-12 below and `H11_RESULTS.md` §15.9.
  - Evidence: `docs/phase3/test-results/h11-d12-stage0b-windows/`.
- **D-12g (Stage 0c): done, accepted and complete** on 17 December
  2026. It read all 2,257 existing Windows export logs in full, read
  only.
  - Results: R-13 below and `H11_RESULTS.md` §15.10.
  - Evidence: `docs/phase3/test-results/h11-d12-stage0c-windows/`.
- **D-12's identification question: closed** by your decision of
  17 December 2026, with the conclusion quoted in §12.
- **D-12b and D-12c: held in reserve** (your decision). D-12d is not
  recommended now. D-12e is still recommended and not decided. None of
  the four is authorised.
- *(Updated 17 December 2026. This bullet read: "**The rest of D-12 is
  a proposal, for your review.** D-12b to D-12f are not authorised."
  D-12f and D-12g have since been authorised, run on Windows and
  accepted.)*
- **Nothing run by me:** no diagnostic, no Blender or Krom process, no
  test.
- **Nothing written outside `docs/`:** no file under `engine/`, `sdk/`
  or `tools/`, no SDK rebuilt.
- **What the 17 December revision changes:**
  - It corrects R-3 to R-6. A line's place after the harness's
    `report:` line shows when it reached the log, not when it was
    written.
  - It adds R-9 (Stage 0), R-10 (the Linux logs, supporting evidence
    outside the Windows datasets) and R-11 (a hypothesis, from reading
    CPython's source, of how a line could be held back), and hypothesis
    T-2b, untested.
  - No mechanism for holding a line back has been observed. R-3's
    candidate, R-11 and variant U's expected behaviour are all labelled
    as hypotheses.
  - The Stage 0 commands are archived (`test-results/h11-d12-stage0-windows/commands/`):
    transcriptions from your conversation with another assistant, not
    an execution record. Step 1's text is unavailable.
  - It replaces the stage design (§3, §4):
    - a type-B control and a type-A control;
    - a setup script instead of a wrapper;
    - an unbuffered standard-error variant, U, with an evaluation of how
      it could itself change what it measures.
  - It proposes a read-only Stage 0b and a rewording of T-3, as
    decisions D-12f and D-12e.
- **Tracking (D-11, approved 16 December 2026):** the headers are a
  separately counted item under H11, not a defect. The record is in
  `H11_RESULTS.md` §15.6.
- **Tracking label (your decision, 17 December 2026):** "149 incomplete
  end-of-log traceback headers, structurally linked by log ordering and
  counts to earlier `depsgraph_update_post[0]` exception-print
  failures. The buffering/release mechanism remains inferred, not
  experimentally demonstrated."
  - The same logs hold 2,937 mid-log incomplete headers of the same
    linked form. They are recorded separately (R-13) and are not part
    of the 149.

**Unchanged by this plan:**

- Gate 2b stays accepted, with `FuzionSDK-si-2b`. Gate 2c stays blocked.
- C25, H11 and F3 stay open.
- T-1, T-2, T-2b, T-3 and R-11 stay formally inconclusive. Stages 0b and
  0c only read logs; the plan's formal ratings need runs (§3, §12).
- The approved D-10 reviewed set stays as it is (`H11_RESULTS.md` §6.8).
- D-1, D-3 to D-5, D-7 and D-8 stay open.
- D29 (a) and (b1), SDK patch 0017 and any F3 or C26 fix stay not
  authorised.

## 1. The question

**What is tracked:** lone `Traceback (most recent call last):` lines at
the end of export logs.

- **How many:** 149 in seven Windows results folders (Stage 0, R-9).
  They include the 27 that D-6 verified in your gate 2b R2 results
  (`C:\Fuzion\TestResults-si-2b-r2`).
- **Where:** the export logs of nine phases:
  - `identity_transparent` (forward, deferred);
  - `lit_s2r_orthoenv` and `lit_s2r_orthoenvoff` (forward, deferred);
  - `lit_s2r_orthofilltransparent` (forward, deferred);
  - `lit_s2r_infoenv_forward`.
- **Under which SDKs:** each phase has them under the Fuzion SDK, the
  previous SDK and the stock SDK copy, on Windows with Goo Engine 4.4.3.
- **Shape:** each is the last line of its log, and the only line after
  the harness's `[fuzion-baseline] report: …` line.

**D-12's question:** why does each of these processes start printing an
exception and stop after the first line, and where does that exception
come from?

**The hypotheses, all untested:**

- **T-1:** an exception being printed is cut off when the harness's
  `os._exit` ends the process.
- **T-2:** printing the traceback fails after its first line.
- **T-2b (added 17 December 2026; a special case of T-2):** the print
  ran and failed earlier in the process. Its first line stayed in
  Python's standard-error buffer, and the harness's final
  `sys.stderr.flush()` released it after `report:`.
- **T-3 (wording approved with D-11):** Armory's export of certain World
  configurations raises an exception near the end of the process.
  - **Proposed rewording (D-12e, your decision):** "Armory's export of
    certain World configurations raises the exception whose traceback is
    lost."
  - **Why:** "near the end" rested on R-3's timing, which is withdrawn
    (§2). The exception may have been raised at any time.
  - **Until you decide:** T-3 keeps D-11's wording. The runs record both
    the exception's source and its time, so both readings can be rated.

**How they relate:**

- T-1, T-2 and T-2b are about why the text is lost. T-3 is about where
  the exception comes from. So T-3 can hold together with any of them.
- After R-3's correction, two ways remain for a line to reach the log
  after `report:`:
  - **written at the end:** by something running while the harness
    flushes and exits. The main thread is running the harness then, so
    the writer would be another thread or a callback (T-1, or T-2 at
    the end);
  - **written earlier and held back:** released by the final flush
    (T-2b).

  The stages below are built to tell these two apart first. A way not
  foreseen here would show as an outcome that fits neither (§3,
  outcome 6).

**Other sources are not excluded:** C25's handler errors, Goo's scripts,
Blender's own modules, the harness. R-11's reading suggests how C25's own
handler errors could leave such a line under T-2b. That is a possibility, not an
attribution. The headers stay counted separately from C25 (D-11), and
their source stays open until a run identifies it.

**Update (17 December 2026), after Stages 0b and 0c:** the paragraph
above was written before them and is kept as written. By your decision,
D-12's identification question is now closed without a run (§12), with
this conclusion:

> All 149 incomplete end-of-log traceback headers are structurally
> linked, by log ordering and counts, to earlier
> `depsgraph_update_post[0]` exception-print failures. The
> buffering/release mechanism remains inferred rather than
> experimentally demonstrated.

- This is a link by line order and counts (R-13). It is not an
  attribution shown by a run, and no traceback frames were recovered.
- The 149 stay counted separately under H11 (D-11). H11, C25 and F3
  stay open.

## 2. What reading shows (no run)

Each finding carries a status, as elsewhere in the H11 record. None of
them tests a hypothesis. They decide which cases are worth running.
Findings corrected or added on 17 December 2026 say so.

### R-1. Matched pairs in the archive

**Status:** Confirmed by the archived S0 scan (22 results folders,
`test-results/h11-s2-windows/s0/`), and again by Stage 0 (R-9).

**Two populations:** the table's counts are the S0 scan's. Stage 0
covers seven of those folders and gives the same counts except for
`identity_sun_forward`: 0 of 18 there, against 0 of 38 in the 22
folders (17 of them have that phase). Your step 6A.1 found the
difference; it is not an error in either count.

| Affected phase | Runs with a header | Control phase | Runs with a header | What differs |
|---|---|---|---|---|
| `identity_transparent_forward` | 14 of 14 | `identity_sun_forward` | 0 of 38 | Film > Transparent only: same scene, same Sun, same World. The harness also records and checks C23 in the affected one |
| `lit_s2r_orthoenv_forward` | 18 of 18 | `lit_s2r_orthosky_forward` | 0 of 18 | World: an environment image instead of a Nishita sky |
| `lit_s2r_orthofilltransparent_forward` | 18 of 18 | `lit_s2r_orthofill_forward` | 0 of 18 | Film > Transparent, and Radiance off (the C23 workaround) |
| `lit_s2r_infoenv_forward` | 10 of 10 | `lit_s2r_info_forward` | 0 of 10 | World: an environment image instead of a plain colour |

- **Counts:** every run under all three SDK kinds is included.
- **C25 does not separate them:** every log in both columns has C25's
  handler errors.
- **What the pairs give:** a control that differs in one setting, or
  two, without writing any new scene.
- **How the controls end (Stage 0):** three of them end with C25's
  handler pair after `report:` (end B in R-9); `lit_s2r_info_forward`
  ends with nothing after it (end A).

### R-2. Which World-export path each phase takes

**Status:** from Armory 26.02's code (`arm/make_world.py`, `build()` and
`build_node_tree()`). Not tested. The correlation is confirmed by
Stage 0 (R-9).

| World | Armory's path, with World probes on | In which phases |
|---|---|---|
| Film > Transparent | `_EnvCol`: irradiance from one colour (`write_color_irradiance`). No Cycles render and no cmft | the affected transparent phases |
| Environment image | probes from the image, by cmft, during node parsing. No Cycles render | the affected environment phases |
| Nishita sky | Cycles renders the World (`render_envmap`, scene `_arm_envmap_render`), then cmft | `orthosky` (control) |
| Plain colour from nodes (`uniform_world`) | the same Cycles render, then cmft. Such a World gets `_Irr` but not `_EnvCol` | `orthofill`, `info` (controls) |

- **The pattern:** the affected phases are the ones whose World export
  skips the Cycles World render.
- **Stage 0 extends it to every log:** the Cycles World render's marker
  is absent in exactly the 149 logs with a header, and present in all
  2,108 others (R-9).
- **The factory World that `identity_sun` uses** is rendered by Cycles:
  Stage 0 finds the marker in all its logs.
- **Not established:** a correlation is not a cause. Every other phase
  in these runs renders its World with Cycles, so "no Cycles World
  render" also goes with everything else that is particular to those
  nine scenes.

### R-3. A line's place after `report:` does not show when it was written (corrected 17 December 2026)

**This replaces R-3 of 16 December.** Its conclusion, "the 27 headers
were written in the script's last steps, or as the process ended", is
withdrawn.

**Status, part by part:**

| Part | Status |
|---|---|
| Lines after `report:` exist that were not produced at that point (C25's pair, R-4) | **Inferred** from Stage 0's logs and the harness's code. Not tested by a run |
| So a line's position after `report:` does not establish when it was written | **Inferred**, from the line above |
| *How* such a line is held back until the end | **Hypothesis.** The candidate below comes from reading CPython 3.11's source. It has not been observed on Goo or anywhere else |

- **What stands from the first version (from code and logs):**
  - Python's standard output is block-buffered when it goes to a file.
    Standard error is line-buffered (CPython 3.11's default).
  - Goo Engine's Python setup does not change `buffered_stdio`. Its
    actual stream settings have never been observed in a run.
  - Every harness line arrives in one block at the end of the log, after
    the Cycles and cmft output that happened during the export.
  - The harness's last lines are `sys.stdout.flush()`, then
    `sys.stderr.flush()`, then `os._exit(…)`.
- **What was wrong:** the first version read a line's position as the
  time it was written. A line after `report:` shows only that it reached
  the file after standard output's final flush began.
- **The candidate mechanism (hypothesis, from CPython 3.11's source:
  `Modules/_io/textio.c`, `Modules/_io/bufferedio.c`):**
  - writing a line through `sys.stderr` takes three steps. The text
    layer (`TextIOWrapper`) passes the encoded bytes to the buffer
    (`BufferedWriter.write`) and asks it to flush. The buffer then
    writes them to the file (`FileIO.write`);
  - by the source, if that last write fails, the buffer keeps the
    bytes: it does not advance its position on an error
    (`_bufferedwriter_flush_unlocked`);
  - kept bytes would leave at the next flush of standard error that
    succeeds. The harness's `sys.stderr.flush()` is the last flush in
    the process, so bytes still kept then would be written there, after
    `report:`.
- **An alternative that no run has excluded:** if Goo's standard error
  were buffered in some other way than CPython 3.11's default, ordinary
  buffering could also put lines there. The tails argue against plain
  block buffering: they are always exactly the pair, or one header,
  never an arbitrary run of lines. But no run has recorded the stream's
  settings. Variant R records them (§4).
- **So, for the 149 headers:**
  - each reached the file during the final flush, or after it began;
  - when each was written is not known;
  - T-1 (written at the end) and T-2b (written earlier and held back)
    both fit.
- **Caveat (kept):** this assumes nothing flushed standard output
  between the `report:` print and the end. Nothing in the harness does,
  and no log shows it.

### R-4. Lines after `report:` are common: C25's handler pair in 957 logs (corrected 17 December 2026)

**This replaces R-4 of 16 December,** which rested on two archived logs.

**Status, part by part:**

| Part | Status |
|---|---|
| 957 logs end with exactly C25's pair after `report:` | **Confirmed** by Stage 0 over 2,257 logs (R-9) |
| Nothing at that point can produce them | **Inferred** from the harness's and Blender's code. Not tested |
| They were held back, and how | **Hypothesis** (R-3's candidate mechanism, untested) |

- **957 logs end with exactly two lines after `report:`:**
  - `Error in bpy.app.handlers.depsgraph_update_post[0]:`
  - `Error in bpy.app.handlers.depsgraph_update_post[1]:`

  These are C25's handler-error headers, with nothing after either.
  Blender prints that line through Python's `sys.stderr`
  (`bpy_app_handlers.cc`).
- **Nothing at that point should be able to produce them.** Between the
  `report:` print and `os._exit`, the harness only prints, flushes the
  two streams and exits. `write_report()`, just before, writes a JSON
  file (`fuzion_baseline.py`, the `finally` block of `main()` and the
  last three lines). None of these asks Blender to evaluate the
  dependency graph, which is what fires `depsgraph_update_post`.
- **So (inferred):** these pairs were produced before `report:` was
  printed, and reached the log only at the end. When they were produced
  is not known from the log. Why they were held back is the hypothesis
  in R-3.
- **Withdrawn:** the 16 December conclusion that "in some phases,
  handlers run in the process's last steps".

### R-5. What a failed print leaves, and where it lands (corrected 17 December 2026)

**Status:** from CPython 3.11's source (`Python/pythonrun.c`,
`_PyErr_Display`; `Python/sysmodule.c`, `sys_write`). Goo's Windows
build files name Python 3.11. Not tested on Goo.

- **The exception printer's fallback:** when `_PyErr_Display` fails
  part-way, it writes an object dump (`object address …`, the
  exception's type name and `repr`) and `lost sys.stderr` to the C-level
  standard error. Then it asks `sys.stderr` to flush, and ignores a
  failure.
- **Blender's handler header's fallback:** `PySys_WriteStderr` falls
  back to writing the same text to the C-level standard error with
  `fputs` when the write through `sys.stderr` fails.
- **Where the fallback would land (by the source; not observed):** the
  C-level standard error is not buffered, and Python's buffers are not
  involved. So fallback lines would reach the log when the failure
  happens: in the middle of the log, not next to a line that was held
  back and released at the end.
- **Correction:** the first version said that, if the header came from
  that printer, "the process ended before those fallback lines were
  written". That does not follow. Under T-2b the fallback would sit
  mid-log, at the time of the failure.
- **So the absence of fallback lines after the header is neutral.**
- **Pairing a header with its fallback is not possible from Stage 0:**
  - the archived S0 and S2 excerpts show C25 episodes with such
    fallbacks mid-log;
  - Stage 0 did not read the middle of the logs.

  Stage 0b (§4) proposes reading it.
- **Unchanged:** a different printer, such as Python's `traceback`
  module, has no such fallback.

### R-6. No preamble was released with the header (corrected 17 December 2026)

**Status:** Confirmed for the 149 by Stage 0: the header is the only
line after `report:`. What it shows is narrower than first stated.

- **The preambles:**
  - an uncaught exception in a `threading.Thread` prints
    `Exception in thread …:` before its traceback;
  - an ignored exception prints `Exception ignored in: …`.
- **What their absence shows:** that no preamble was released together
  with the header.
- **Correction:** the first version took that to make both cases
  unlikely. That holds only for text written in the same buffered window
  as the header:
  - **if the header was written at the end (T-1):** a preamble would sit
    right before it. Its absence still counts against a thread failure
    or an ignored exception there;
  - **if the header was held back from earlier (T-2b):** a preamble written
    successfully before it would have reached the log mid-log. Stage 0
    did not read there, so it is not excluded.

### R-7. Not a completed script failure

**Status:** from Goo's code (`creator_args.cc`) and the excerpts.

- **What a script failure looks like:** if an exception escaped the
  harness script, Blender would print its traceback, then
  `Error: script failed, file: '…', exiting.`, and exit with code 1
  (`--python-exit-code 1`).
- **None of the 149 has that line** (Stage 0: the header is the only
  line after `report:`).
- **The harness:** `main()` catches `Exception`; only a
  `BaseException`, or an error in the last three lines, could escape.
- **Exit codes:** no report among the 2,257 has `fatal` (R-9), so the
  harness asked for 0 in every run. The code Blender actually returned
  was never recorded, so this is not yet confirmed.

### R-8. Correction to the Linux comparison (T-O6)

**Status:** Confirmed from the Linux reports. This corrects
`H11_RESULTS.md` §15.2, T-O6.

- **What was missed:** both Linux suites that T-O6 cites, Blender 4.4.0
  and 4.5.17, ran with World probes off (`--skip-world-probes`).
  - Their reports record irradiance and radiance off.
  - So Armory's World-probe export (R-2) did not run on Linux at all.
- **One earlier Linux run had World probes on.**
  - **Which:** a local run on 14 December 2026, made for the C23
    investigation. *(17 December 2026: its 8 export logs are now
    archived in `test-results/h11-d12-linux-logs/`, set `c23-probes`.)*
  - **What it ran:** stock bpy 4.4.0, the four transparent phases,
    under both the stock and the Fuzion SDK.
  - **What it shows:** all eight logs end with the `report:` line,
    with no header. Their one traceback is H6's complete one, at line 2.
- **Not run on Linux:** the environment-image phases with World probes
  on.
- **So T-O6 cannot separate three things:** Windows, Goo Engine, and
  World probes on. That holds for the environment phases. For the
  transparent phases, that run suggests probes alone do not produce the
  header on stock Blender.

### R-9. Stage 0's results (added 17 December 2026)

**Status:** Confirmed by your Stage 0 files, and recounted here from
them. Archive: `test-results/h11-d12-stage0-windows/`.

- **Read:** seven results folders; 2,257 export logs and their 2,257
  reports.
- **The 149 headers:**
  - each is the single line after `report:` and the log's last line;
  - they come from the nine phases in §1, not from 149 separate cases.
- **The 122 that D-11 counted but had not read** have the same shape as
  the 27.
- **Every log ends in one of three ways:**

  | End | What follows `report:` | Logs |
  |---|---|---:|
  | A | nothing | 1,151 |
  | B | C25's pair, `Error in …[0]:` then `[1]:` | 957 |
  | C | the lone traceback header | 149 |

- **Each phase ends the same way in every run:**
  - 425 phase and SDK combinations, each with at least two runs; none
    varies;
  - only `gameplay_forward`, `gameplay_deferred` and `gameplay_binary`
    end differently by SDK: A with the stock SDK, B with the Fuzion and
    previous SDKs.
- **World markers:**
  - the Cycles World render's marker is absent in exactly the 149 C
    logs;
  - cmft ran in all 2,108 other logs. Among the 149 it ran in the 85
    environment-image logs and not in the 64 Film > Transparent logs.
- **Exit codes:**
  - expected: 0 in every run (no `fatal`);
  - observed: not recorded.
- **Fingerprints:** before and after are identical. Those of
  `TestResults-si-2b-r2` also equal the ones recorded when gate 2b
  closed and in the S0 scan.

**The phases used as cases in §4:**

| Phase | Runs in Stage 0 | End | Cycles World render | cmft |
|---|---:|---|---|---|
| `identity_transparent_forward` | 14 | C | no | no |
| `lit_s2r_orthoenv_forward` | 18 | C | no | yes |
| `identity_sun_forward` | 18 | B | yes | yes |
| `lit_s2r_orthosky_forward` | 18 | B | yes | yes |
| `lit_s2r_sun_forward` | 18 | A | yes | yes |

**Limitations:**

- **The fingerprints are aggregate:** file count, total bytes and newest
  write time. They are not hashes per file.
- **The commands are transcriptions, not an execution record**
  (`test-results/h11-d12-stage0-windows/commands/INDEX.md`). The marker
  rules can be read in them; Step 1's text is unavailable. Step 8A's
  separate re-read of all 2,257 logs confirms the 149 headers that steps
  4 and 5 found, on the same lines.
- **Only the end of each log and the markers were recorded.** The middle
  of the logs was not read.
- **Blender's exit code is unknown** for every run.

### R-10. The Linux logs end at `report:` (added 17 December 2026)

**Status:** **supporting evidence, outside the seven Windows Stage 0
datasets.** Confirmed in 858 local Linux export logs, read on
17 December 2026.

- **Provenance:** archived in `test-results/h11-d12-linux-logs/`: the
  logs byte for byte, a manifest with each log's SHA-256, and each run's
  date, Blender version, commits and options.
- **858 export logs, from stock bpy:**
  - the gate 2b fix's Linux suites, 4.4.0 and 4.5.17, 15 December 2026
    (`M2_STATUS.md` §17.10; 425 logs each, World probes off);
  - the C23 run of R-8, 14 December 2026 (8 logs, World probes on).
- **In every one,** the `report:` line is the last line.
- **What this is consistent with:** bpy has no Goo script, so C25 does
  not occur there (S1). The absence of both end B and end C on Linux
  fits a cause that needs C25 or Goo.
- **What it does not show:** that cause. 850 of the 858 had World probes
  off (R-8), and the platform differs too. Nothing in Stage 0's findings
  rests on these logs.

### R-11. How a line could be held back, and why C25's pair and a traceback header could differ: a hypothesis (added 17 December 2026)

**Status:** **hypothesis.** It comes from reading CPython 3.11's source
and Goo's `bpy_app_handlers.cc`:

- `Objects/descrobject.c` and `Objects/methodobject.c`: how each call
  into a C method counts;
- `Python/ceval.c`: `_Py_CheckRecursiveCall`;
- `Modules/_io/textio.c` and `Modules/_io/bufferedio.c`;
- `Python/pythonrun.c` and `Python/traceback.c`.

No part of it has been observed in a run, on Goo or anywhere else. It
shows only that, if CPython 3.11 behaves as its source reads, T-2b is
possible. It does not show that T-2b happened, and Goo's Python could
differ from the source read here.

- **By the source, each call into a method written in C counts one
  level** against Python's recursion limit (`method_enter_call`,
  `cfunction_enter_call`). At the limit the call raises `RecursionError`
  instead of running.
- **By the source, a line written through `sys.stderr` uses three nested
  calls:**
  - `TextIOWrapper.write`, at some level n;
  - `BufferedWriter.write` and `BufferedWriter.flush`, at n + 1;
  - `FileIO.write`, at n + 2, called by the flush.
- **So, by this reading, what happens to the line would depend on where
  the limit falls:**

  | First level that fails | What would happen to the line |
  |---|---|
  | n + 1 | lost. The text layer has already dropped its copy (`_textiowrapper_writeflush` clears it before the call) |
  | n + 2 | **held back** in the buffer, and written at the next flush that succeeds |
  | none of them | written at once |

  By this reading, only that one level would hold a line back.
- **Blender prints a handler's error in two parts**
  (`bpy_app_handlers.cc`, lines 405–409):
  1. `PySys_WriteStderr("Error in bpy.app.handlers.…")`, which calls
     `sys.stderr.write` directly;
  2. `PyErr_PrintEx(0)`, which calls `sys.excepthook`, which writes the
     traceback header.

  By the source, the header's write is one call deeper than the
  `Error in …` line's.
- **If this reading is right, it would account for end B.** Where the
  `Error in …` line falls in the holding level, the same error's
  traceback header is one level deeper and would be lost, not held. That
  would leave the `Error in …` lines after `report:` and no traceback
  header, as in all 957 B logs. This is an explanation that fits, not an
  observation.
- **By the same reading, a held traceback header would need its print to
  sit one level shallower.** Many prints could do that, including a
  later C25 handler error:
  - its `Error in …` line would then be written in full;
  - a later successful write would release any earlier held line;
  - so only the last held header would remain at the end, as in the C
    logs.

  So would a print of an exception from Armory, Goo's scripts or the
  harness.
- **What else fits:**
  - the end state would then depend on the depth of the last such
    episode. A different World-export path, with or without the Cycles
    render, could change that depth;
  - S2b found that C25's outcomes alternate with the recursion limit's
    parity, and that some handler errors print with no detail
    (`H11_RESULTS.md` §3.3, §10.3).

  These fit together. They are not evidence; Stage B is built to test
  them, and the Linux self-test (D-12b) would first check that stock
  CPython behaves as read here.
- **Not an attribution:** this reading allows C25 as the source of the
  149 under T-2b. It does not show it. D-11's separate count stands.
- **Update (17 December 2026):** R-12 and R-13 are consistent with this
  reading and do not test it. R-13 observed that every failed print is
  followed by a complete one unless it is its log's last handler event.
  R-11 as written does not predict that; whether it fits depends on
  depth changes that were not recorded. R-11 stays a hypothesis,
  formally inconclusive.

### R-12. Stage 0b's results (added 17 December 2026, after D-12f)

**Status:** Observed in your ten Stage 0b files, written read only on
Windows and re-derived here (L1 check, 17 December 2026). Accepted by
you on 17 December 2026. Evidence, with the completion report archived
unchanged: `docs/phase3/test-results/h11-d12-stage0b-windows/`.

- **Read in full:** the stock and Fuzion export logs of the five phases
  in R-9's table, from `C:\Fuzion\TestResults-si-2b-r2`: 10 logs, end
  states C 4, B 4, A 2. Stock and Fuzion give the same event counts in
  every phase.
- **Every exception print follows a `depsgraph_update_post` handler
  line** (observed): 38 complete tracebacks and 44 fallback object
  dumps, each dump followed by `lost sys.stderr`:
  - 20 `MemoryError("couldn't create BPy_rna object")`, after `[0]`
    lines ending in CRLF;
  - 12 `RecursionError` with an empty repr, after `[0]` lines ending in
    LF;
  - 12 `MemoryError` with an empty repr, after `[1]` lines ending in LF.
- **No type is unique to the C logs** (observed). The lead that §3
  allowed for Stage 0b did not appear.
- **Incomplete traceback headers: 20,** kept apart by position
  (observed):
  - **4 at the end of a log,** one in each C log. They are 4 of the 149.
  - **16 in the middle of a log.** They are not among the 149.
- **The 20 headers match the 20 message-bearing `MemoryError` dumps one
  for one, by order and count** (correlation).
- **The last handler event before `report:` predicts the end state** in
  all ten logs (correlation).
- **Superseded statement (erratum):** the report's §3.9 says "In the B
  and A logs, no handler error occurs during or after the World render."
  That holds for its ten logs only. Across all 2,257 logs, 676 handler
  lines follow the World render (R-13). The report is archived
  unchanged; the erratum is in the archive's `README.md`.
- **Not shown:** whether these rules hold beyond the ten logs (R-13
  answers that), why each print failed, and how lines were held back.

### R-13. Stage 0c's results (added 17 December 2026, after D-12g)

**Status:** Observed in your 17 Stage 0c files, written read only on
Windows and re-derived here (L1 check, 17 December 2026). Accepted by
you on 17 December 2026 as complete. Evidence, with the completion
report archived unchanged:
`docs/phase3/test-results/h11-d12-stage0c-windows/`.

**Read in full:** all 2,257 export logs of R-9's seven results folders,
and the 18 `materials` reports. Integrity held: every log kept its
Step 2 SHA-256 and metadata, and all seven fingerprints equal Stage 0's.

**Observed:**

- **Every exception print belongs to a `depsgraph_update_post` handler
  error,** at index `[0]` or `[1]` only. There is no
  `Error in sys.excepthook`, `Exception ignored in`,
  `Exception in thread`, `Fatal Python error`, bare exception line or
  dump outside a handler event.
- **Four exception forms,** under the stock, Fuzion and previous SDKs
  alike:

  | Form | Count | After |
  |---|---:|---|
  | complete traceback, ending `RecursionError: maximum recursion depth exceeded while calling a Python object` | 8,300 | a `[0]` line ending in CRLF |
  | dump of `MemoryError("couldn't create BPy_rna object")` | 3,086 | a `[0]` line ending in CRLF |
  | dump of `RecursionError`, empty repr | 2,282 | a `[0]` line ending in LF |
  | dump of `MemoryError`, empty repr | 2,282 | a `[1]` line ending in LF |

- **Incomplete traceback headers: 3,086,** kept apart by position:
  - **149 at the end of a log,** one in each C log. These are the 149
    tracked under H11.
  - **2,937 in the middle of a log,** in 1,377 logs (A 645, B 621,
    C 111), in 82 of the 145 phases and in all seven folders, at most
    seven in one log. They are not part of the 149.
- **Pending lines** (a header, or the CRLF copies of an LF pair) appear
  only directly before a fresh CRLF handler line that starts a complete
  traceback (4,262 times), or after `report:` (1,106 times).
- **Handler lines after the World render:** 676, in 114 logs (A 70,
  B 44) and seven phases. None is inside the render's lines or the cmft
  lines. None is a `MemoryError("couldn't create BPy_rna object")`
  event or an incomplete header.
- **Handler lines after cmft in logs with no World render:** a further
  320, in 85 C logs of five environment-image phases. They are counted
  apart from the 676. (The `HandlerAfterCMFT` column of
  `step4-render.csv` totals 996 = 676 + 320; the archive's `README.md`
  explains it.)
- **18 `Error: Node type ShaderNode undefined` lines,** on line 4 of
  each `materials` log, all ending in a lone LF. Each matches a
  `ShaderNode` entry marked `cannot_instantiate` in its `report.json`.
  They are Blender report lines from the harness's node-type probe, not
  Python exceptions. No defect ID is assigned.
- **SDK pairs:** 1,394 (863 stock/Fuzion, 531 stock/previous).
  - 44 have different event sequences (28 Fuzion, 16 previous), in four
    phases. In all 44, stock's sequence is the start of the other's,
    and the extra events have the same forms.
  - 33 of the 44 change the end state from A to B, in the three gameplay
    phases. The other 11 are `identity_toon_forward`.
  - Output lines also differ between sides: add-on reload lines,
    Fuzion-specific diagnostics, Toon cache and environment-render
    messages, and stock `FAIL` against Fuzion `OK` for the C12 transform
    and C2 baked-action checks. Such differences are common without
    extra events too: 720 of the 835 stock/Fuzion pairs with identical
    events, and 272 of the 515 stock/previous ones, differ in line
    count.
  - Why the extra handler events occur is not established.

**Correlations (2,257 of 2,257 logs):**

- **C-1:** each of the 3,086 headers goes with one
  `MemoryError("couldn't create BPy_rna object")` dump after a CRLF
  `[0]` line, one for one in line order. No header is unlinked or out
  of order.
- **C-2:** the last handler event before `report:` predicts the end
  state: a complete traceback gives A (1,151), an LF pair gives B (957),
  and a `MemoryError("couldn't create BPy_rna object")` dump gives C
  (149). The lines after `report:` are exactly what was still pending.
- **C-3:** a log has no World render if, and only if, it ends in state
  C. Why is not known.

**Inferences** (each rests on something not observed in the logs):

- **I-1:** lines written through Python's standard error were held back
  and released by the next successful write or by the final flush. It
  rests on C-1, the pending-line positions, CPython's printing order
  (R-3, R-5) and the harness's last lines. The buffer itself was not
  observed.
- **I-2:** a line's ending identifies its writer: a lone LF for C's
  writes, CRLF for writes through Python's `sys.stderr`.

**Hypotheses:** none tested by a run. Stage 0c's bearing on each is in
§3. All stay formally inconclusive.

**Not established:** why each linked print failed; where the
`MemoryError` was raised within handler `[0]`'s call; why the C phases
end with such an event; why no such event follows a World render; why
the Fuzion and previous SDKs have the extra events; Blender's exit
codes.

**Erratum (found 17 December 2026, while preparing this update):** the
accepted Stage 0c report says three times (its §4.7, §9 and §12.3) that
in every C log the last handler event is 18 to 35 lines before
`report:`. That range holds for the 56 stock-side C logs only. Across
all 149 C logs, re-derived from `step3-logs.csv` (`ReportLine` minus
`LastEventLine`), it is 18 to 58 lines: 46 Fuzion-side logs exceed 35,
because their harness output after the last event is longer. The
conclusion that no C log shows an exception near the end is unchanged.
The report is archived unchanged; this erratum is recorded here and in
`H11_RESULTS.md` §15.10.

### What reading leaves open (revised 17 December 2026)

- **Timing:** unknown. Position after `report:` does not give the time
  a line was written (R-3). Written at the end (T-1) and written earlier
  and held back (T-2b) both fit.
- **T-2b is possible by reading CPython's source** (R-11, a hypothesis).
  C25's pair reaches the log after `report:` in 957 logs (R-4), which
  fits the same kind of holding back. How either is held back has not
  been observed.
- **Ruled unlikely, not ruled out:**
  - a completed script failure (R-7);
  - a thread failure or an ignored exception, but only for text written
    at the end (R-6).
- **The trigger:** follows the World-export path (R-2, R-9). That bears
  on T-3, but does not show that Armory's code raises.
- **The exception's identity:** unknown. Its type may already be in the
  middle of the existing logs, as a fallback object dump (R-5). That is
  what Stage 0b would read.
- **None of the hypotheses is tested.**

**Update (17 December 2026), after Stages 0b and 0c:** the list above is
kept as written. Reading has since answered part of it:

- **The exception's identity:** by line order and counts, each header
  goes with a fallback dump of
  `MemoryError("couldn't create BPy_rna object")`, printed for handler
  `[0]` (R-12, R-13). Its frames, and
  where it was raised within that handler's call, remain unknown.
- **The trigger:** still follows the World-export path (C-3 in R-13),
  now as an exact correlation in 2,257 of 2,257 logs. It still does not
  show that Armory's code raises.
- **Timing:** still unknown. The line order fits holding back and
  release (R-13, I-1), but no run has shown it.
- **None of the hypotheses is tested** by a run.

## 3. What each hypothesis predicts (revised 17 December 2026)

The stages and variants are defined in §4. In short:

- **Stage 0b:** reads the middle of ten existing logs. Read only.
- **Stage A:** the unmodified harness.
- **Variant R:** records the threads and stacks at `os._exit`.
- **Variant U:** R, plus a standard error designed to hold nothing
  back.
- **Variant H:** R, plus records of the exception hooks.

**Every entry below is a prediction under a hypothesis,** not an
expected fact. U's predictions in particular rest on R-11, which is
itself untested.

*(Added 17 December 2026: Stages 0b and 0c have since read the logs.
Their bearing on each hypothesis is at the end of this section. The
formal ratings below still need runs, so every hypothesis stays
inconclusive.)*

**Exit code:** 0 under every hypothesis (no `fatal`, R-9). Any other
code is a new finding, not a prediction.

| Observation | T-1: written at the end, cut off by the exit | T-2b: written earlier, held back, released at the end | T-3: source in Armory's World export |
|---|---|---|---|
| **Stage 0b**, object dumps mid-log | nothing required | a dump at the failed print. Its type may be `RecursionError` (C25 or another deep print) or another type (another source). It cannot be paired with the header by position | an exception type that occurs in the C logs and not in the B or A logs is a lead, not proof |
| **Stage A** | the archive's end states reproduce: C in the affected phases, B in the B controls, A in the A control | same | same |
| **R**, exit record | a thread other than the main one, or a callback, is inside an exception print when `os._exit` is called | only the main thread has Python frames; it is at the harness's last line | — |
| **R**, end states | as in Stage A | as in Stage A | — |
| **U**, affected phases | the header is still written at the end, so it still follows `report:`. More of its traceback may follow, since U holds nothing back | nothing after `report:`. The print's outcome appears mid-log, at the time it ran. R-11's reading predicts the whole traceback without source lines (the level that held the line would now have room); a lone or partial header followed by `lost sys.stderr` would also fit | if a traceback is recovered, its innermost frames are in Armory's export code (`arm/make_world.py`, `arm/write_probes.py`, `arm/material/…`), or code it called |
| **U**, B controls | the pair moves mid-log (R-4 infers it is not produced at the end) | the pair moves mid-log | — |
| **U**, A control | nothing after `report:` | nothing after `report:` | nothing after `report:` |
| **H**, exceptions recorded | one from `threading.excepthook` or `sys.unraisablehook`, or from a non-main thread, near the exit | one recorded on the main thread before `report:`. H shifts the print path, so it cannot show the print failing | one with Armory World-export frames in the affected phases and not in the controls |

**Rejection and support rules:**

- **T-1 is rejected** if, in R:
  - the affected phases still end C;
  - at the exit, only the main thread has Python frames, and
    `threading` lists only the main thread.

  **Residual gap:** a native thread printing through Python without any
  Python frame would not show. This is recorded as a limit, not ignored.
- **T-2b is rejected** for a phase if, in U, the header still follows
  `report:`. U is designed to hold nothing back, so the line would have
  been written at the end. This rule holds only if U behaves as
  designed: the self-test and R's stream record must confirm it.
- **T-2b loses its main support** if, in U, the B controls' pair still
  follows `report:`. That would mean either U does not behave as
  designed on Goo, or R-11's proposed mechanism is not how those lines
  get there. R's stream record and the self-test separate the two.
- **T-2b is supported** for a phase if all of these hold in U:
  - the header no longer follows `report:`;
  - its print, or its fallback, appears mid-log;
  - the B pair moves mid-log;
  - the A control is unchanged;
  - the exports equal Stage A's.
- **T-3 (source)** is:
  - **supported** if the recovered frames are in Armory's World-export
    code;
  - **rejected** if they are elsewhere: in C25's handlers, Goo's
    scripts, Blender's modules or the harness;
  - **also rejected** if Stage A shows the header in a control, or
    without it in an affected phase.
- **T-3 (time, D-11's wording only):** also needs the exception raised
  near the end, after the harness's export steps. Its time comes from
  U's position in the log or H's record times.

**Outcomes that would stay ambiguous:**

1. **U moves the header, but nothing identifiable appears mid-log:** no
   traceback and no new fallback. That supports holding back, but says
   nothing about the source. H would then be the next step.
2. **U recovers a complete traceback that Stage A never shows:** it may
   exist only because U gave the print one more level of room (R-11).
   It is very likely the same exception, but U's run is not identical.
   It would be checked against the type in Stage A's own object dump,
   or against H.
3. **The B and C phases react differently to U:** for example, the pair
   moves but the header stays. Each phase is then rated on its own, and
   the mechanisms may differ.
4. **R changes an end state:** the exit record cannot be trusted for
   that phase. This is a stop condition.
5. **H changes end states:** expected, because it adds a level on the
   print path (§4). H's print observations are never used; only its
   list of exceptions is.
6. **The header persists after `report:` in U, and no thread is printing
   at the exit in R:** neither T-1 nor T-2b fits. All are rated
   Inconclusive, and the result comes back to you.
7. **H may miss the exception:** at the exact limit, the hook itself
   cannot be called. Python then prints `Error in sys.excepthook:`
   instead, and the exception is missing from the list. The count of
   such lines says how many were missed.
8. **The stream at the exit is not U's:** if something replaced
   `sys.stderr` during the run, U is invalid for that run.

### Bearing of Stages 0b and 0c (added 17 December 2026)

Stages 0b and 0c read existing logs only. None of the rules above can
be applied without the runs of Stages A and B, so **every hypothesis
stays formally inconclusive.** Their bearing, across all 2,257 logs
(R-12, R-13; the Stage 0c report's §9 has the full table):

| Hypothesis | Bearing | Not established |
|---|---|---|
| **T-1** | Further weakened, not rejected. All 149 end-of-log headers are accounted for as the pending line of the last handler event. T-1 would need an exit-time print in exactly those 149 logs and in none of the other 2,108 | No exit record (variant R). A print at the exit by another thread or a callback cannot be excluded from logs |
| **T-2** | Supported for all 3,086 linked prints: each wrote its header, then left a dump and `lost sys.stderr` | Why each print failed |
| **T-2b** | Supported population-wide by line order and count. Pending lines appear only before a fresh handler line or after `report:` | The mechanism: no run has removed the buffering (variant U) |
| **T-3** | Not supported. No exception print outside handler events, and no exception type unique to the C logs: Stage 0b's lead in the table above is absent. Under D-11's wording ("near the end"), the C logs' last handler event is 18 to 58 lines before `report:` (18 to 35 in the 56 stock-side C logs; see the erratum in R-13) | Not formally rejected: no frames were recovered. The World configuration still correlates with the end state (C-3) |
| **R-11** | Consistent, untested | No depth record; stock CPython not tested |

## 4. The cases (revised 17 December 2026)

All Windows stages use your Goo Engine 4.4.3, with cmft's OpenCL off as
in D21. Blender stages run export only (no `--compile`, no Krom), one
process at a time.

- **Export only:** the identity phases also ran that way in the suite
  (`EXPORT_ONLY_PREFIXES`). The `lit_s2r_*` phases may have been
  compiled and run there.
- **If export only does not reproduce a phase's archived end state,**
  that is itself a finding: Stage A stops, and the result comes back to
  you.
- **One run per case:** Stage 0 shows each phase ends the same way in
  every run (R-9). So one run per case is enough. A result that differs
  from the archive stops the stage instead of being repeated.

### Stage 0: read only, no Blender. Done (D-12a, 17 December 2026)

- **Results:** R-9, `H11_RESULTS.md` §15.8.
- **Evidence:** `test-results/h11-d12-stage0-windows/`.

### Stage 0b: read the middle of ten existing logs. Done and accepted (D-12f, 17 December 2026)

*(Updated 17 December 2026. The heading read "(proposed, D-12f)". The
stage was authorised, run on Windows and accepted. Results: R-12.
Evidence: `docs/phase3/test-results/h11-d12-stage0b-windows/`. The
text below is the proposal as written.)*

**What:** read-only PowerShell on existing export logs, as in Stage 0.
No Blender, no new code.

**Logs:** `C:\Fuzion\TestResults-si-2b-r2`, the stock and Fuzion SDK
sides, the five phases in R-9's table: 10 logs.

**Records, for each log:**

- counts of:
  - `Error in bpy.app.handlers.depsgraph_update_post[0]:` and `[1]:`
    lines;
  - `Traceback (most recent call last):` lines, and how many are
    directly followed by a `  File "` line;
  - `lost sys.stderr`, `Error in sys.excepthook`,
    `Exception ignored in` and `Exception in thread` lines;
- how many `Error in …` lines are directly followed by `object address`
  (the traceback print lost) and how many by `Traceback` (printed);
- a tally of the `object type name:` values in the fallback dumps;
- the full text of every dump whose type is not `RecursionError`,
  sanitised as in S0b.

**What it can show:**

- **The exception's type,** if its print left a fallback dump (R-5). A
  type found in the C logs and not in the B and A logs would be a strong
  lead for its source.
- **R-11's prediction for end B:** that in the B logs some `Error in …`
  lines are followed directly by a dump, with no traceback.

**What it cannot show:**

- which dump belongs to the header;
- the frames, since a dump has no traceback;
- whether T-1 or T-2b holds.

If every dump is a `RecursionError` in all ten logs, C25 and another
deep print remain equally possible.

**Output:** `C:\Fuzion\D12Diag\stage0b\`, with the results folder
fingerprinted before and after.

### Stage 0c: read all 2,257 logs in full. Done, accepted and complete (D-12g, 17 December 2026)

Added after Stage 0b, which proposed it. Authorised by you on
17 December 2026 and accepted the same day.

- **What:** read-only PowerShell 7.7.1 on the seven results folders of
  Stage 0, in five steps. No Blender, no Krom, no new code.
- **Read:** every export log (2,257) in full, and the 18 `materials`
  reports.
- **What it tested:** whether Stage 0b's rules hold for every log: the
  link between each incomplete header and an earlier failed handler
  print; the last-event rule for the end state; the three end states;
  the line endings; and the stock, Fuzion and previous SDK sides.
- **Result:** every rule held in all 2,257 logs (R-13).
- **Output:** `C:\Fuzion\D12Diag\stage0c\` (17 files), with the seven
  folders fingerprinted before and after, and every log hashed before
  and after.
- **Evidence:** `docs/phase3/test-results/h11-d12-stage0c-windows/`.

### Stage A: the unmodified harness (5 runs)

**The cases:**

| Phase | Archive end | Role |
|---|---|---|
| `identity_transparent_forward` | C | affected, Film > Transparent (P1) |
| `lit_s2r_orthoenv_forward` | C | affected, environment image (P2) |
| `identity_sun_forward` | B | P1's control, and the type-B control |
| `lit_s2r_orthosky_forward` | B | P2's control, a second type-B control |
| `lit_s2r_sun_forward` | A | the type-A control |

- **SDK:** the stock SDK copy, the one S2 read (`$Stock` in
  `WINDOWS_H11_DIAG.md`), read only. The archive shows every end state
  under all three SDK kinds, and stock is the plainest.
- **Command line:** the same as `run_tests.py`, with merged streams:
  `-b --factory-startup --python-exit-code 1 --python fuzion_baseline.py -- --sdk … --out … --phase … --target krom --cmft-opencl off`,
  with an isolated Blender profile.
- **Dropped from the first version:**
  - **the separate-stream runs:** with the streams separated, the order
    of lines in each stream is still flush order, so they would not show
    write times;
  - **the optional P3:** not needed for the questions now asked.

### Stage B: the same harness, with a setup script

**How:** a separate setup script is loaded with its own `--python`,
before the unchanged harness:

`… --python h11_d12_setup.py --python fuzion_baseline.py -- <the harness's arguments>`

- **Why a setup script:**
  - Blender runs each `--python` file in turn, each at the top level
    (`creator_args.cc`). So the harness's stack depth is the same as in
    Stage A.
  - The first version's `runpy` wrapper would have added frames under
    the harness. That could move every C25 episode by a level or more,
    and S2b showed depth changes outcomes. It is dropped.
- **Its settings** come from environment variables (variant, side-log
  path), so the harness's own arguments are unchanged.

**Variant R, record only (2 runs: the two affected phases):**

- It replaces `os._exit` with a function that records, then calls the
  real one with the same code:
  - the code, the time;
  - every thread `threading` lists, with name and daemon flag;
  - every thread's Python stack (`sys._current_frames()`);
  - the type and settings of `sys.stderr`.
- It enables `faulthandler` on the side log, for all threads.
- It changes no stream, and adds no frame on any print path.

**Variant U, R plus unbuffered standard error (5 runs: the Stage A
cases):**

- It flushes the original `sys.stderr`, then replaces it with a stream
  designed to hold nothing back:
  `io.TextIOWrapper(io.FileIO(2, 'wb', closefd=False), encoding=<original>, errors=<original>, newline=None, line_buffering=False, write_through=True)`.
- That is the arrangement Python's own `-u` option uses, with no
  `BufferedWriter`.
- The exit record checks that `sys.stderr` is still this stream.
- That it holds nothing back is a design expectation from CPython's
  source. The Linux self-test (D-12b) checks it on stock CPython before
  any Windows run; it is not established for Goo.

**Variant H, R plus exception hooks (4 runs: the two affected phases and
the two B controls). Only if U leaves the source unidentified, and only
after you review U's results:**

- It replaces `sys.excepthook`, `threading.excepthook` and
  `sys.unraisablehook`.
- Each replacement records the exception minimally, then calls the
  original unchanged:
  - the type and message;
  - up to 20 innermost frames, by walking the traceback;
  - the thread and the time.
- Records go to the side log with `os.write`.
- Blender's `PyErr_PrintEx` calls `sys.excepthook` for every printed
  error, so H lists C25's handler errors too. The B controls give the
  list to compare against.
- **H perturbs, by design:** its hook adds a level on every print path,
  so H's end states and printed lines are not used (§3, outcomes 5 and
  7).

### Could U itself change what it measures?

Every point below is an expectation from reading CPython's source, not
an observation. Points 4 and 7 say how each is checked.

1. **Holding back would be removed. That is the intent,** not yet
   shown. With U, a line should be written at once or lost, and never
   held back. The self-test checks this on stock CPython; R's stream
   record checks U's settings on Goo.
2. **The write path is one call shorter.** There is no
   `BufferedWriter`. If R-11's reading is right:
   - a write that was held back would now succeed;
   - a write that was lost would still be lost;
   - a write that succeeded would still succeed.

   So the log would show the same lines as before, plus the held-back
   ones at their real time. It might also show more lines of a print
   that used to stop at a held-back line.
3. **Python code that writes to `sys.stderr` could see a different
   result.** In the holding level, a `print(…, file=sys.stderr)` would
   have raised and would now succeed. If any code writes there at that
   depth, its control flow changes under U.
   - By the source, Blender's own printing (`PySys_WriteStderr`,
     `PyErr_PrintEx`) swallows failures, so its control flow would not
     change.
   - This is checked, not assumed (point 4).
4. **The check:** for every U run:
   - the phase's checks in `report.json` must equal Stage A's;
   - its export hashes (`output_hashes`) must equal Stage A's, under the
     suite's existing JPEG-metadata rule (`envmap_metadata_only`).

   A difference stops the stage.
5. **The same bytes for the same text:** U copies the original stream's
   encoding and error handler, and translates newlines the same way.
6. **Line order:** standard error's lines arrive in write order.
   Standard output is unchanged and still arrives in blocks. So the
   harness's own lines keep their place, as in Stage A.
7. **Handler-error counts may differ.** Under R-11, a held-back
   `Error in …` line would appear twice in Stage A: its C-level fallback
   copy at once, and the held copy at the end. In U it would appear
   once. So the difference between Stage A's and U's counts would
   estimate how many lines were held back. It is recorded, not a
   criterion.
8. **Cost:** standard error already flushes on every line, so U adds
   nothing measurable.

### Stage C: optional, separate approval (D-12d)

- **What:** the two affected phases, in Stage A form, with a stock
  Blender 4.4 release for Windows that you supply, unpacked to its own
  folder.
- **Why:** it has no Goo script, so C25 does not occur. It separates
  Windows from Goo Engine.
- **Size:** 2 runs.
- **When:** only if A and B leave that question open.

### The matrix

| Stage | What runs | Cases | Processes | Decision |
|---|---|---|---:|---|
| 0 | read only | 2,257 logs | 0 | D-12a, **closed** |
| 0b | read only | 10 logs | 0 | D-12f, **done and accepted** |
| 0c | read only | 2,257 logs | 0 | D-12g, **done, accepted and complete** |
| A | unmodified harness | 2 C, 2 B, 1 A | 5 | D-12c, held in reserve |
| B, R | exit record | 2 C | 2 | D-12c, held in reserve |
| B, U | R + unbuffered standard error | 2 C, 2 B, 1 A | 5 | D-12c, held in reserve |
| B, H | R + hooks, only if U leaves the source open | 2 C, 2 B | 4 | after you review U |
| C | stock Blender for Windows | 2 C | 2 | D-12d, optional; not recommended now |

*(Updated 17 December 2026: rows 0b and 0c record the stages done. The
0b row read "D-12f, proposed", and the A and B rows "D-12c". The
process counts below apply only if D-12c is ever authorised.)*

- **Required:** 12 Goo Engine processes (A, R and U).
- **At most:** 16 Goo Engine processes with H, and 2 stock Blender
  processes with Stage C.
- **The first version:** 16 Goo Engine processes.
- **Order:** A, then R, then U. Each stage starts only after the
  previous one has passed its checks (§10).

## 5. Capturing the whole exception

- **A side log that survives the end of the process:**
  - the setup script opens its own file and writes each record with
    `os.write`, so the record reaches the operating system at once;
  - Python's buffers are not involved, so `os._exit` cannot lose a
    record;
  - no `fsync` is needed: the records only have to survive the process
    ending, not the machine.
- **Minimal records near the limit:**
  - the first version formatted each exception with
    `traceback.format_exception`. That calls many Python functions and
    would itself fail near the recursion limit. It is dropped;
  - H walks the traceback's frames directly and writes short records,
    so it needs about two levels of room. At the exact limit it may not
    run (§3, outcome 7).
- **At the exit:** R's record lists every thread with its Python stack
  (`sys._current_frames()`). This decides T-1: whether a thread or a
  callback was printing when the exit began.
- **Native faults:** `faulthandler`, enabled on the side log for all
  threads, records a native fault with every thread's Python stack.
  - On Windows it also reports native exceptions that the program then
    handles itself.
  - So a `faulthandler` record counts only if the process then ends
    with a native-fault code.
- **Recovering the text itself:** U is the main route. If holding back
  is what hides the traceback (T-2b, untested), U should let the print
  reach the log at its real time (§3).

## 6. Exit codes

- **How they are recorded:** the runner reads each process's exit code
  from Windows, through the process handle that it also uses for the
  memory cap. In Stage B, R also records the code the harness asked for.
  The two must agree.
- **What is expected:** 0 in every run. Stage 0 found no `fatal` in any
  of the 2,257 reports (R-9).
- **How each code is read:**

| Exit code | Meaning |
|---|---|
| 0 | The harness's `os._exit(0)`: a report without `fatal` |
| 1 | `os._exit(1)` with `fatal` in the report, or Blender's `--python-exit-code 1` after a script failure. In the second case, `Error: script failed …` is in the log (R-7) |
| Time limit | The runner records "time limit" itself and ends the process |
| Anything else, for example `0xC0000005` (3221225477) or `0xC0000409` | Windows ended the process for a native fault |

## 7. Harness shutdown or a genuine exception

- **A genuine Armory, Goo or Blender exception:**
  - its frames are in Armory (`arm/…`), Goo's scripts
    (`goo_engine_*.py`) or Blender's modules;
  - it is raised before the harness calls `os._exit`;
  - U recovers it mid-log, or H records it, or both.
- **An exception caused by the harness:** its frames are in
  `fuzion_baseline.py`.
- **An artefact of the shutdown:** any one of these:
  - in U the header still follows `report:`, and R shows a thread
    printing at the exit;
  - nothing is recovered or recorded anywhere, and the header vanishes
    only when the exit is changed;
  - the only exception recorded is raised by the exit itself.
- **The rule:**
  - where the frames are decides "whose exception";
  - whether the line was held back or written at the end decides "why its
    text was lost".

  The two answers are reported separately.

## 8. Safeguards

- **One process at a time.**
- **Memory cap:** each process runs in a Windows Job Object that caps
  its committed memory at 8 GB and records its peak.
  - The runner imports that code from `h11_handler_loop.py`, which ran
    on your machine in S2 and S2b; it does not copy it.
  - The runner stops when a process comes within 10 % of the cap.
- **Time limit:** 900 s per run. The Job Object ends the process and
  suppresses Windows' crash dialog.
- **Workspace:** `C:\Fuzion\D12Diag`, new: `stage0b`, `stageA` and
  `stageB`.
  - Each run gets its own folder, its own `TEMP`, and its own isolated
    Blender profile: the four `BLENDER_USER_*` folders, as `run_tests.py`
    sets them, with `--factory-startup`.
  - Your Blender preferences are not read or written.
- **Side log:** capped at 50 MB per run. On reaching the cap, the setup
  script writes one line saying so and stops recording; the run then
  stops the stage (§10).
- **SDKs:**
  - the stock SDK copy is only read, and fingerprinted before and
    after, as in S2;
  - `FuzionSDK-si-2b` is not used;
  - the original ArmorySDK and Goo Engine's folder are never written.
- **Original logs:**
  - Stages 0 and 0b only read the results folders, with fingerprints
    before and after;
  - Stages A to C never touch them;
  - nothing in the archived evidence in `docs/phase3/test-results/`
    changes.
- **Disk:** under 1 GB in all. The runner reports the size.

## 9. Tool changes

- **None to production code:**
  - nothing in `tools/baseline/` (the harness), `tools/tests/` (the
    runner and its checks), `engine/` or `sdk/`;
  - no accepted SDK changes.
- **Two new investigation files**, in `tools/investigations/` only, if
  you authorise them (D-12b):
  - `h11_d12_runner.py`: runs Stages A to C with the Job Object, exit
    codes, fingerprints and stop rules, and writes a summary;
  - `h11_d12_setup.py`: variants R, U and H. It replaces the first
    version's `h11_d12_wrapper.py`.
  - They never run in the acceptance suite.
- **A Linux self-test, before Windows.** Stock bpy 4.4.0 and 4.5.17 each
  run stand-in scripts that produce each case:
  - a thread printing at the exit;
  - a line held back by a print that fails at the holding level of
    R-11. The self-test looks for that level by stepping the depth;
  - an exception escaping the script.

  It shows whether R records the first and third, and whether U writes
  a held-back line at once. It also checks U's stream settings, the
  side-log cap and the exit record. It says nothing about Goo.
- **The self-test also tests R-11's reading on stock CPython.** If no
  depth holds a line back, that is reported: T-2b's proposed mechanism
  then loses its basis, and the plan comes back to you before any
  Windows run.
- **Stages 0b and the fingerprints need no new file:** they are
  PowerShell that only reads.
- **The Windows steps:** written into `WINDOWS_H11_DIAG.md` as a new §6,
  once authorised.

## 10. Acceptance and stop conditions

*(Added 17 December 2026: these criteria were written for D-12 with its
runs. D-12's identification question was closed without them, on the
read-only evidence of Stages 0b and 0c (§12). They stay as written for
D-12b and D-12c, should either ever be authorised.)*

**D-12 is complete when:**

1. **Stage 0:** its table is delivered, and every results folder's
   fingerprint is unchanged. **Done.**
2. **Every run records:**
   - its exit code, duration and peak memory;
   - its end state, and every line after `report:`;
   - counts of `Error in bpy.app.handlers`, `lost sys.stderr`,
     `Error in sys.excepthook` and traceback headers (and how many are
     followed by a `  File "` line);
   - its `report.json` checks and export hashes, compared with Stage A.
3. **Reproduction:** Stage A reproduces all five archived end states.
   - If not, stop. "Not reproduced outside the suite" is a result, and
     the next step comes back to you.
4. **R preserves** both affected phases' end states, report checks and
   export hashes.
5. **U preserves** every phase's report checks and export hashes, and
   adds nothing after `report:` in the A control.
6. **Each hypothesis is rated** Supported, Rejected or Inconclusive,
   citing the records (run, file, line).
   - An Inconclusive rating says what is missing.
   - T-3 is rated under D-11's wording and, if you approve D-12e, under
     the new one.
7. **The exception's text:**
   - where it is recovered, it is quoted in full;
   - where it is not, the record says which variant failed to recover
     it, and why.
8. **Preservation:** the SDK and results fingerprints are unchanged,
   and Goo Engine's folder is untouched.

**Stop at once, and report before going on, on:**

- an SDK or results fingerprint that changes;
- a crash, a time limit, or memory within 10 % of the cap;
- Stage A: an end state that differs from the archive, in any case;
- R: an end state that differs from Stage A;
- a kind of error not seen in the archive, such as `Error: script
  failed`, or an exit code other than 0;
- a variant whose report checks or export hashes differ from Stage A's,
  beyond the suite's existing JPEG-metadata rule;
- U adding any line after `report:` in the A control;
- U's stream check failing at the exit;
- the side log reaching its cap;
- a PowerShell block that fails or prints something the step does not
  describe.

**What D-12 does not do:**

- It fixes nothing.
- It does not change the D-10 reviewed set, gate 2b's acceptance, or
  any threshold.
- A cause, if found, comes back to you to classify: for example a new
  stock defect, a harness defect, or a report to Goo Engine's
  maintainers.

## 11. Decisions for you

| # | Decision | Status or recommendation |
|---|---|---|
| D-12a | Stage 0: read-only PowerShell on your existing results | **Done and closed, 17 December 2026** |
| D-12b | The two investigation files (`h11_d12_runner.py`, `h11_d12_setup.py`) and their Linux self-test, in `tools/investigations/` only | **Held in reserve** (your decision, 17 December 2026). Not authorised. Needed only to demonstrate the mechanism or to rate the hypotheses formally (§12) |
| D-12c | Stages A and B on Windows: 12 processes (A 5, R 2, U 5). H's 4 only after you review U's results | **Held in reserve** (your decision, 17 December 2026). Not authorised. A narrowed form of about four processes is possible if formal ratings are wanted (§12) |
| D-12d | Stage C, with a stock Blender 4.4 for Windows | **Not recommended now.** Not authorised. Stage 0c shows the same handler-error forms and incomplete-header pattern under the stock and Fuzion SDKs |
| D-12e | Reword T-3 to drop "near the end of the process" | **Yes, still recommended;** not decided, not authorised. The timing it rested on is withdrawn (R-3), and no C log shows an exception near the end (R-13) |
| D-12f | Stage 0b: read the middle of ten existing logs, read only | **Done and accepted, 17 December 2026** (R-12) |
| D-12g | Stage 0c: read all 2,257 existing logs in full, read only | **Done, accepted and complete, 17 December 2026** (R-13) |

*(Updated 17 December 2026. Before Stages 0b and 0c, the
recommendations read: D-12b "Revised. **Yes, after Stage 0b,** in case
it changes which cases are needed"; D-12c "Revised. After D-12b"; D-12d
"**Only if** A and B leave Windows against Goo open"; D-12e "**Yes:**
the timing it rested on is withdrawn (R-3). The time is still recorded,
so nothing is lost"; D-12f "**Yes, next:** it may give the exception's
type without running anything".)*

## 12. Outcome (added 17 December 2026)

**Your decision (17 December 2026):** D-12's identification question is
**closed**, with this conclusion:

> All 149 incomplete end-of-log traceback headers are structurally
> linked, by log ordering and counts, to earlier
> `depsgraph_update_post[0]` exception-print failures. The
> buffering/release mechanism remains inferred rather than
> experimentally demonstrated.

**What it rests on:** Stages 0b and 0c (R-12, R-13), which read existing
logs only. Stage 0b's §9.2 had set out the outcome "all rules hold
everywhere", with the recommended step of closing the identification
question rather than running D-12c to identify the source. Stage 0c
found that outcome in all 2,257 logs.

**Your final decisions (17 December 2026):**

- D-12's identification question: **closed**.
- D-12g Stage 0c: **accepted and complete**.
- D-12b and D-12c: **held in reserve**.
- T-1, T-2, T-2b, T-3 and R-11: **formally inconclusive**.
- H11, C25 and F3: **open**.
- Gate 2b: **accepted**. Gate 2c: **blocked**.

**Tracking label (your decision):** "149 incomplete end-of-log traceback
headers, structurally linked by log ordering and counts to earlier
`depsgraph_update_post[0]` exception-print failures. The
buffering/release mechanism remains inferred, not experimentally
demonstrated."

- The 2,937 mid-log incomplete headers are recorded separately (R-13).
- The 18 `ShaderNode` lines need no defect ID (R-13).

**What only runs could still add** (all held in reserve, none
authorised):

- **Variant U:** a demonstration of the hold-and-release mechanism. It
  would move T-2b from "supported by line order" to "supported by a
  run".
- **Variant H:** the `MemoryError`'s frames, to rate T-3 formally.
- **Variant R:** an exit record, to reject T-1 formally.

**What this does not change:**

- H11 stays open until the Python-error log check (D29(a)) is
  implemented, validated and accepted. Closing it does not depend on
  D-12's mechanism question.
- The headers stay counted separately under H11 (D-11). They are not
  reclassified as C25 defects shown by a run.
- The approved D-10 reviewed set is unchanged.
- D29 (a) and (b1), SDK patch 0017, D-12b to D-12e and any F3 or C26 fix
  stay not authorised.
