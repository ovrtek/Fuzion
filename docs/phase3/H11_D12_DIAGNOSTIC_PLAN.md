# H11, D-12: a diagnostic proposal for the incomplete end-of-file traceback headers

**Date:** 16 December 2026.

**Status:** proposal only, for your review. **D-12's execution is not
authorised.**

- **Nothing run:** no diagnostic, no Blender process, no test.
- **Nothing written outside `docs/`:** no file under `engine/`, `sdk/` or
  `tools/`, no SDK rebuilt.
- **What this is:** the test plan you asked for, to tell T-1, T-2 and T-3
  apart (`H11_RESULTS.md` §15.4). It also records what reading alone
  already shows (§2). That reading used the archived evidence, the
  harness, Armory 26.02, Goo Engine 4.4's source and CPython 3.11's
  source.
- **Tracking (D-11, approved 16 December 2026):** the headers are a
  separately counted item under H11, not a defect. The record is in
  `H11_RESULTS.md` §15.6.

**Unchanged by this proposal:**

- Gate 2b stays accepted, with `FuzionSDK-si-2b`. Gate 2c stays blocked.
- C25, H11 and F3 stay open.
- The approved D-10 reviewed set stays as it is (`H11_RESULTS.md` §6.8).
- D-1, D-3 to D-5, D-7 and D-8 stay open.
- D29 (a) and (b1), SDK patch 0017 and any F3 or C26 fix stay not
  authorised.

## 1. The question

**What is tracked:** 27 lone `Traceback (most recent call last):` lines.

- **Where:** the export logs of nine phases in your gate 2b R2 results
  (`C:\Fuzion\TestResults-si-2b-r2`):
  - `identity_transparent` (forward, deferred);
  - `lit_s2r_orthoenv` and `lit_s2r_orthoenvoff` (forward, deferred);
  - `lit_s2r_orthofilltransparent` (forward, deferred);
  - `lit_s2r_infoenv_forward`.
- **Under which SDKs:** each phase appears under the Fuzion SDK
  (`FuzionSDK-si-2b`), the previous SDK (`FuzionSDK-si-2a-r2`) and the
  stock SDK copy, on Windows with Goo Engine 4.4.3.
- **Shape:** each is the last line of its log, right after the
  harness's `[fuzion-baseline] report: …` line.

**D-12's question:** why does each of these processes start printing an
exception and stop after the first line, and where does that exception
come from?

**The three hypotheses, all untested:**

- **T-1:** an exception being printed is cut off when the harness's
  `os._exit` ends the process.
- **T-2:** printing the traceback fails after its first line.
- **T-3:** Armory's export of certain World configurations raises an
  exception near the end of the process.

**How they relate:** T-3 is about where the exception comes from. T-1
and T-2 are about why its text is lost. So T-3 can hold together with
T-1 or T-2.

## 2. What reading already shows (no run)

Each finding carries a status, as elsewhere in the H11 record. None of
them tests a hypothesis. They decide which cases are worth running.

### R-1. Matched pairs in the archive

**Status:** Confirmed by the archived S0 scan (22 results folders,
`test-results/h11-s2-windows/s0/`).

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

### R-2. Which World-export path each phase takes

**Status:** from Armory 26.02's code (`arm/make_world.py`, `build()` and
`build_node_tree()`). Not tested.

| World | Armory's path, with World probes on | In which phases |
|---|---|---|
| Film > Transparent | `_EnvCol`: irradiance from one colour (`write_color_irradiance`). No Cycles render and no cmft | the affected transparent phases |
| Environment image | probes from the image, by cmft, during node parsing. No Cycles render | the affected environment phases |
| Nishita sky | Cycles renders the World (`render_envmap`, scene `_arm_envmap_render`), then cmft | `orthosky` (control) |
| Plain colour from nodes (`uniform_world`) | the same Cycles render, then cmft. Such a World gets `_Irr` but not `_EnvCol` | `orthofill`, `info` (controls) |

- **The pattern:** in R-1's three pairs that use `uniform_world` or a
  sky, the affected phase is the one whose World export skips the Cycles
  World render.
- **The logs agree as far as they go:** each of the ten archived,
  unaffected Windows logs has the render (33 `_arm_envmap_render`
  progress lines each).
- **Not established:**
  - The affected logs have not been read in full; the excerpts are
    short.
  - The factory World that `identity_sun` uses was not checked here.
  - A correlation is not a cause.

### R-3. When the header reached the log

**Status:** inferred from the harness's code, Python's buffering rules
and the archived logs. Not tested.

- **Buffering:**
  - Python's standard output is block-buffered when it goes to a file.
    Standard error is line-buffered.
  - Goo Engine keeps Python's default buffering: its Python setup does
    not change `buffered_stdio`.
- **The archived logs show it:**
  - Every harness line arrives in one block at the end of the log,
    after the Cycles and cmft output that happened during the export.
  - The harness flushes standard output only in its last lines:
    `sys.stdout.flush()`, then `sys.stderr.flush()`, then `os._exit(…)`.
- **So:** a standard-error line that appears after the `report:` line
  was written after that final flush began. The 27 headers were written
  in the script's last steps, or as the process ended.
- **Caveat:** this holds only if nothing flushed standard output between
  the `report:` print and the end. Nothing in the harness does, and no
  log shows it.

### R-4. Output after the final flush is not unique to the nine phases

**Status:** Confirmed in two archived logs.

- Two of the ten archived unaffected logs, `identity_groups_forward`
  and `identity_groups_deferred`, end with two lines after `report:`:
  - `Error in bpy.app.handlers.depsgraph_update_post[0]:`
  - `Error in bpy.app.handlers.depsgraph_update_post[1]:`
- These are C25's handler-error headers, each with nothing after it.
  Blender prints that line through Python's `sys.stderr`
  (`bpy_app_handlers.cc`).
- **So:** in some phases, handlers run in the process's last steps. Why
  they run there is not known.

### R-5. What a failed traceback print normally leaves

**Status:** from CPython 3.11's source (`Python/pythonrun.c`,
`_PyErr_Display`). Goo's Windows build files name Python 3.11. Not
tested on Goo.

- **What CPython does:** when Python's standard exception display fails
  part-way, it writes `object address …`, the exception's type, and
  `lost sys.stderr` to the C-level standard error.
- **The same logs show this:** C25's episodes in them have exactly those
  lines.
- **None of the 27** has anything after the header.
- **So, for T-2:** if the header came from that printer and its printing
  failed, either:
  - the process ended before those fallback lines were written; or
  - the printer was a different one, such as Python's `traceback`
    module, which has no such fallback.

### R-6. No preamble before the header

**Status:** Confirmed for the 27 (excerpts), given R-3.

- **A thread failure would show one:** an uncaught exception in a
  `threading.Thread` prints `Exception in thread …:` before its
  traceback.
- **So would an ignored exception:** it prints `Exception ignored in: …`.
- **Where it would appear:** both preambles go to standard error just
  before the header, so they would sit between `report:` and the header.
- **In the 27, nothing does.**

### R-7. Not a completed script failure

**Status:** from Goo's code (`creator_args.cc`) and the excerpts.

- **What a script failure looks like:** if an exception escaped the
  harness script, Blender would print its traceback, then
  `Error: script failed, file: '…', exiting.`, and exit with code 1
  (`--python-exit-code 1`).
- **None of the 27 has that line.**
- **The harness:** `main()` catches `Exception`; only a
  `BaseException`, or an error in the last three lines, could escape.
- **The exit code was never recorded,** so this is not yet confirmed.

### R-8. Correction to the Linux comparison (T-O6)

**Status:** Confirmed from the Linux reports. This corrects
`H11_RESULTS.md` §15.2, T-O6.

- **What was missed:** both Linux suites that T-O6 cites, Blender 4.4.0
  and 4.5.17, ran with World probes off (`--skip-world-probes`).
  - Their reports record irradiance and radiance off.
  - So Armory's World-probe export (R-2) did not run on Linux at all.
- **One earlier Linux run had World probes on.**
  - **Which:** a local run on 14 December 2026, made for the C23
    investigation. It stays in my working folder and is not archived.
  - **What it ran:** stock bpy 4.4.0, the four transparent phases,
    under both the stock and the Fuzion SDK.
  - **What it shows:** all eight logs end with the `report:` line,
    with no header. Their one traceback is H6's complete one, at line 2.
- **Not run on Linux:** the environment-image phases with World probes
  on.
- **So T-O6 cannot separate three things:** Windows, Goo Engine, and
  World probes on. That holds for the environment phases. For the
  transparent phases, the unarchived run suggests probes alone do not
  produce the header on stock Blender.

### What reading leaves open

- **Timing (R-3):** points to the process's last steps. That fits T-1,
  or T-2 with an immediate end. It does not explain why R-4's handler
  activity happens there.
- **Ruled unlikely, not ruled out:**
  - a standard thread failure or an ignored exception (R-6);
  - a completed script failure (R-7).
- **The trigger:** follows the World-export path in R-1 and R-2. That
  bears on T-3, but does not show that Armory's code raises.
- **None of the three hypotheses is tested.**

## 3. What each hypothesis predicts

The stages and variants are defined in §4.

| | T-1: cut off by `os._exit` | T-2: printing fails after line 1 | T-3: Armory's World export raises late |
|---|---|---|---|
| **Exit code** | the code the harness asked for: 0 without `fatal` in the report | the harness's code, if the failure is outside the main flow | not decided by the exit code |
| **Exception hooks (B0)** | a hook records a complete exception, from another thread or a callback, just before or at the exit | a hook records the exception, then a second failure while printing it | the recorded exception's innermost frames are in Armory's export code (`arm/make_world.py`, `arm/write_probes.py`, `arm/material/…`), or code it started |
| **Standard-error tee (B1)** | the header written, then the exit, with no failed write between | the header written, then a write that raises, or formatting that raises | — |
| **Delayed exit (B2)** | the full traceback now appears in the log | still only the header, and the hook or tee shows the failure | the same frames as in B0 |
| **Controls** | no header | no header | no header, and no such exception |

**Rejection:**

- **T-1** is rejected if B2 still shows only the header and no thread
  or callback was printing when the exit began.
- **T-2** is rejected if the tee shows every line of the traceback
  written successfully.
- **T-3** is rejected if the exception's frames are outside Armory's
  export code, for example in Goo's scripts, Blender's own modules or
  the harness. It is also rejected if Stage A shows the header in a
  control or without it in an affected phase.

## 4. The cases (point 1)

All Windows stages use your Goo Engine 4.4.3, export only (no
`--compile`, no Krom), with cmft's OpenCL off as in D21. They run one
process at a time.

### Stage 0: read only, no Blender

**Reads:** every export log and its `report.json` in
`C:\Fuzion\TestResults-si-2b-r2` and the six earlier results folders
that have headers.

**Records, for each log:**

- the phase and the SDK kind;
- whether it ends with a lone header, and on which line;
- every line after `report:`, as its text and category;
- whether the Cycles World render ran (`_arm_envmap_render` lines) and
  whether cmft ran (`CMFT info` lines);
- whether `report.json` has `fatal`, which sets the expected exit code.

**What it answers without running anything:**

- R-2's pattern over every phase: does a header appear exactly where
  the World is not rendered?
- R-4's frequency: how many logs have handler lines after `report:`?
- T-O4's open part: are the other 122 headers also at the end of their
  logs?

**Output:** a new folder, `C:\Fuzion\D12Diag\stage0\`. The results
folders are fingerprinted before and after, as in S0b.

### Stage A: the unmodified harness

**Pairs:**

- **P1:** `identity_transparent_forward` / `identity_sun_forward`
  (Film > Transparent only).
- **P2:** `lit_s2r_orthoenv_forward` / `lit_s2r_orthosky_forward`
  (environment image against sky).

**SDK:** the stock SDK copy, the one S2 read (`$Stock` in
`WINDOWS_H11_DIAG.md`), read only. The archive shows the headers under
all three SDK kinds, and stock is the plainest.

**Each phase runs twice:**

- **Merged:** standard output and standard error in one file, with the
  same command line and environment as `run_tests.py`:
  `-b --factory-startup --python-exit-code 1 --python fuzion_baseline.py -- --sdk … --out … --phase … --target krom --cmft-opencl off`,
  with an isolated Blender profile.
- **Separate:** the same, with the two streams in two files.

**Size:** 4 phases × 2 = **8 runs**.

**Optional P3:** `lit_s2r_orthofilltransparent_forward` /
`lit_s2r_orthofill_forward`, 4 more runs. Add it only if P1 and P2
disagree.

### Stage B: the same phases through an isolated wrapper

The wrapper is loaded with `--python` instead of the harness. It runs
the unchanged harness with `runpy.run_path`. It has three variants:

- **B0, record only:**
  - It records `sys.excepthook`, `threading.excepthook` and
    `sys.unraisablehook`, then calls the original hook unchanged.
  - It records the `os._exit` call: the code, the time, and every live
    thread with its Python stack.
  - `faulthandler` writes native faults to the side log.
  - Standard output and standard error are left untouched, and the exit
    happens at once, as now.
- **B1:** B0, plus a tee on `sys.stderr`. It records each write's time,
  thread, calling stack, length and text, and whether the write raised.
- **B2:** B1, plus a bounded wait before the real `os._exit`. It waits
  up to 30 s for other Python threads to finish, then exits with the
  same code.

**Runs:**

- the two affected phases in B0, B1 and B2: 6 runs;
- the two controls in B2: 2 runs.

**Size:** **8 runs.**

### Stage C: optional, separate approval

**What:** P1's and P2's affected phases, in Stage A form, with a stock
Blender 4.4 release for Windows that you supply, unpacked to its own
folder.

**Why:** it has no Goo script, so C25 does not occur. It separates
Windows from Goo Engine.

**Size:** 2 runs.

**When:** only if A and B leave that question open.

**Total:** Stage 0, then **16 Goo Engine processes** in Stages A and B.
Each is a single export-only phase.

## 5. Capturing the whole exception (point 2)

- **A side log that survives the end of the process.**
  - The wrapper opens its own file and writes each record with
    `os.write`, so the record reaches the operating system at once.
  - Python's buffers are not involved, so `os._exit` cannot lose a
    record.
  - No `fsync` is needed: the records only have to survive the process
    ending, not the machine.
- **Formatted before anything can fail.** Each hook formats the full
  exception with `traceback.format_exception` and writes it to the side
  log, then calls the original hook.
  - If formatting fails, the hook records the original exception's
    type and `repr` and the formatting failure, by a minimal fallback.
- **At the exit:** the `os._exit` record lists every live thread, with
  its name, whether it is a daemon, and its current Python stack
  (`sys._current_frames()`).
  - This is what decides T-1: whether a thread or callback was printing
    when the exit began.
- **Native faults:** `faulthandler`, enabled on the side log for all
  threads, records a native fault with every thread's Python stack.
- **Separate streams (Stage A):** these show which stream carries the
  header. Its position among the standard-error lines is then in event
  order.
- **What the wrapper changes:** an extra module, three hooks, and in B1
  and B2 a proxy around `sys.stderr`.
  - B0 leaves the streams untouched.
  - If the header disappears only when the proxy is present, that is
    itself evidence that the stream object matters, as T-2 would need.

## 6. Exit codes (point 3)

- **How they are recorded:** the runner reads each process's exit code
  from Windows through the process handle that it also uses for the
  memory cap. In Stage B the wrapper also records the code the harness
  asked for. The two must agree.
- **How each code is read:**

| Exit code | Meaning |
|---|---|
| 0 | The harness's `os._exit(0)`: a report without `fatal` |
| 1 | `os._exit(1)` with `fatal` in the report, or Blender's `--python-exit-code 1` after a script failure. In the second case, `Error: script failed …` is in the log (R-7) |
| Time limit | The runner records "time limit" itself and ends the process |
| Anything else, for example `0xC0000005` (3221225477) or `0xC0000409` | Windows ended the process for a native fault |

- **Stage 0's role:** it gives the code each archived run should have
  had (from `fatal`), so Stage A's codes can be compared with what the
  suite would have seen.

## 7. Harness shutdown or a genuine exception (point 5)

- **A genuine Armory, Goo or Blender exception:**
  - a hook records an exception object with frames in Armory (`arm/…`),
    Goo's scripts (`goo_engine_*.py`) or Blender's modules;
  - it is raised before the harness calls `os._exit`;
  - B0 and B2 record the same one.
- **An exception caused by the harness:** the recorded frames are in
  `fuzion_baseline.py`.
- **An artefact of the shutdown:** any one of these:
  - nothing is recorded before the `os._exit` record;
  - the header disappears in B2 and no exception is recorded anywhere;
  - the only exception recorded is raised by the exit itself.
- **The rule:** where the frames are decides "whose exception". When it
  was raised, relative to the `os._exit` record, decides "why its text
  was lost". The two answers are reported separately.

## 8. Safeguards (point 6)

- **One process at a time.**
- **Memory cap:** each process runs in a Windows Job Object that caps
  its committed memory at 8 GB and records its peak.
  - The runner imports that code from `h11_handler_loop.py`, which ran
    on your machine in S2 and S2b; it does not copy it.
  - The runner stops when a process comes within 10 % of the cap.
- **Time limit:** 900 s per run. The Job Object ends the process and
  suppresses Windows' crash dialog.
- **Workspace:** `C:\Fuzion\D12Diag`, new. Each run gets its own folder,
  its own `TEMP`, and its own isolated Blender profile (the four
  `BLENDER_USER_*` folders, as `run_tests.py` sets them), with
  `--factory-startup`. Your Blender preferences are not read or written.
- **SDKs:**
  - The stock SDK copy is only read, and fingerprinted before and
    after, as in S2.
  - `FuzionSDK-si-2b` is not used.
  - The original ArmorySDK and Goo Engine's folder are never written.
- **Original logs:**
  - Stage 0 only reads the results folders, with fingerprints before
    and after.
  - Stages A to C never touch them.
  - Nothing in the archived evidence in `docs/phase3/test-results/`
    changes.
- **Disk:** under 1 GB in all. The runner reports the size.

## 9. Tool changes (point 7)

- **None to production code:**
  - nothing in `tools/baseline/` (the harness), `tools/tests/` (the
    runner and its checks), `engine/` or `sdk/`;
  - no accepted SDK changes.
- **Two new investigation files**, in `tools/investigations/` only, if
  you authorise them:
  - `h11_d12_runner.py`: runs Stages A to C with the Job Object, exit
    codes, fingerprints and stop rules, and writes a summary;
  - `h11_d12_wrapper.py`: variants B0 to B2.
  - They never run in the acceptance suite.
- **A Linux self-test, before Windows.** Stock bpy 4.4.0 and 4.5.17
  each run a stand-in script that produces each case:
  - a thread printing at the exit;
  - a printer failing after its first line;
  - an exception escaping the script.

  The self-test shows that the wrapper records each one. It says
  nothing about Goo.
- **Stage 0 needs no new file:** it is PowerShell that only reads.
- **The Windows steps:** written into `WINDOWS_H11_DIAG.md` as a new §6,
  once authorised.

## 10. Acceptance and stop conditions (point 8)

**D-12 is complete when:**

1. **Stage 0:** its table is delivered, and every results folder's
   fingerprint is unchanged.
2. **Every run:** has an exit code, duration, peak memory, and the
   header's presence, line and stream.
3. **Reproduction:** both affected phases show the header in Stage A's
   merged runs.
   - If neither does, stop. "Not reproduced outside the suite" is a
     result, and the next step comes back to you.
4. **Controls:** no control shows a header, in any stage.
5. **Each hypothesis is rated** Supported, Rejected or Inconclusive,
   citing the records (run, file, line).
   - An Inconclusive rating says what is missing.
6. **The exception's text:**
   - where it is recovered, it is quoted in full;
   - where it is not, B2 shows whether it can be.
7. **Preservation:** the SDK and results fingerprints are unchanged,
   and Goo Engine's folder is untouched.

**Stop at once, and report before going on, on:**

- an SDK or results fingerprint that changes;
- a crash, a time limit, or memory within 10 % of the cap;
- a header in a control phase;
- a kind of error not seen in the archive, such as `Error: script
  failed` or a native-fault exit code;
- a wrapper variant that changes the phase's own checks in its
  `report.json` compared with Stage A, which would mean the wrapper
  disturbs the export;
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

| # | Decision | My recommendation |
|---|---|---|
| D-12a | Authorise Stage 0: read-only PowerShell on your existing results, no new code | **Yes, first.** It may settle R-2's pattern and the 122 unread headers at no risk |
| D-12b | Authorise the two investigation files and their Linux self-test, in `tools/investigations/` only | **Yes, after D-12a's results**, in case Stage 0 changes which cases are needed |
| D-12c | Authorise Stages A and B on Windows (16 processes), after reviewing D-12b's files | After D-12b |
| D-12d | Stage C, with a stock Blender 4.4 for Windows | **Only if** A and B leave Windows against Goo open |
