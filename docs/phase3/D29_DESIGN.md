# D29: correcting C25 (Goo and Armory handler recursion), design only

**Status (16 December 2026):** a proposal for review. **Your decisions
(16 December 2026):**

- **C25:** approved as a stock compatibility defect, and open.
- **H11:** open until the Python-error log check is implemented,
  validated and accepted.
- **S2b and S0b:** authorised, as diagnostics only (§5).
  - **Linux:** done (`H11_RESULTS.md` §13).
  - **Windows:** your run reviewed in `H11_RESULTS.md` §14. The
    decisions it raises are in `H11_S2B_DECISION_MEMO.md`.
  - **Proposed:** revisions to V4 and V7, and two new rows (§7.1). Not
    yet approved.
  - **S0b:** your excerpts are read (`H11_RESULTS.md` §15). The 27
    tracebacks outside handlers are classified as incomplete
    end-of-file traceback headers, cause unknown. Log-check rows for
    them: §7.2, approved as text (D-9, and option (3) of D-10, a
    reviewed set; 16 December 2026). (a) itself stays not authorised.
    Their cause is tracked under H11 as a separately counted item
    (D-11, approved 16 December 2026). A diagnostic for it is proposed
    in `H11_D12_DIAGNOSTIC_PLAN.md` (D-12). Its read-only Stage 0
    (D-12a) is done and closed (17 December 2026; `H11_RESULTS.md`
    §15.8): no report has `fatal`, so the harness asked for exit code 0
    in every run, and V6b's expected value for these phases is 0.
    Blender's observed exit code is still unrecorded; D-12's later
    stages, revised and not authorised, would record it.
  - *(Updated 17 December 2026.)* D-12f (Stage 0b) and D-12g (Stage 0c),
    read-only readings of ten logs and then of all 2,257, are done and
    accepted (`H11_RESULTS.md` §15.9–§15.10). D-12's identification
    question is closed by your decision: the 149 are structurally
    linked, by log ordering and counts, to earlier
    `depsgraph_update_post[0]` exception-print failures; the
    buffering/release mechanism remains inferred, not experimentally
    demonstrated (§15.11). The later stages that would record the exit
    code (D-12b, D-12c) are held in reserve, not authorised. Stage 0c's
    inputs for the log check are in §7.3: input only, not adopted, and
    D29 stays not authorised. The headers' current tracking label is in
    `H11_RESULTS.md` §15.6; "cause unknown" above is the classification
    of 16 December 2026, kept as written.
- **F3:** an open Fuzion defect. Gate 2c stays blocked until an F3
  correction is separately approved and validated.
- **Not authorised:**
  - D29's implementation, including option (a), the production
    log check;
  - SDK patch 0017;
  - any F3 fix;
  - gate 2c;
  - any change to accepted SDKs or results.

**Not done:** no fix, no SDK patch, no harness check and no SDK build.
Nothing under `engine/`, `sdk/`, `tools/tests/` or `tools/baseline/`
changed.

- **Decisions requested:** §8 (C25, S2b and F3 decided; D29 itself
  later).
- **Background:** `H11_RESULTS.md`. §10 reviews your Windows S0 and S2;
  §11 describes F3.

## 1. The problem, and the evidence it rests on

- **The cause:** Goo Engine 4.4.3's `sync_dg_handler` rewrites every
  light-group owner's stored bits on every Material or Light update.
  Armory 26.02's `on_depsgraph_update_post`, registered after it,
  evaluates the depsgraph inside the callback
  (`bpy.context.evaluated_depsgraph_get()`). That evaluation re-runs both
  handlers, 332 levels deep, until Python's recursion limit. Proposed as
  stock defect **C25**.
- **Confirmed on Goo Engine 4.4.3** (S2), with the stock SDK and with
  `FuzionSDK-si-2b`, with or without light groups, outside the harness:
  - the loop itself;
  - neither handler loops alone;
  - Armory's handler first gives no loop;
  - one owner's stored bits are left zeroed until the next sync, and a
    render repairs them;
  - Armory's cache flags are left set on edited data, or reset for
    everything, depending on stack-depth parity;
  - later errors still print;
  - 0.036–0.068 s per edit on a 5-object scene.
- **Confirmed only with the stand-in** (S1):
  - Armory reading the depsgraph Blender passes stops the loop and keeps
    the cache right (P5a);
  - a re-entry guard alone leaves the cache stale (P5b refuted);
  - writing only on change stops it (P4).
- **Not yet shown:**
  - P5a on Goo, because S2's G4 never ran a handler;
  - a stale cache leading to a stale build, end to end on Goo;
  - the cost on larger scenes;
  - which parity outcome the Blender UI gives.

## 2. What a correction must achieve

| # | Requirement |
|---|---|
| R1 | No recursion, whichever handler is registered first. |
| R2 | Every data-block whose export can change has its cache flag cleared at the next build, so no incremental build reuses outdated output. Extra re-exports are acceptable; missed ones are not. |
| R3 | Goo's stored values are correct after every edit. No half-done writes. |
| R4 | Errors raised after an edit are printed in full. |
| R5 | Fresh exports stay byte-identical: the 145 stock-identity comparisons, the 135 previous-SDK comparisons and D21. |
| R6 | Behaviour in plain Blender (no Goo) is unchanged, or shown equivalent. |
| R7 | No Goo Engine code is modified or copied (GPL). Your Goo Engine installation is not touched. |
| R8 | Armory's other uses of the handler are unchanged: live patching during Play and operator tracking. |

## 3. Options

| Option | Where it lives | Stops the recursion | Armory's cache (R2) | Goo's stored values (R3) | Compatibility and risk | Evidence |
|---|---|---|---|---|---|---|
| **(a)** Harness check `logs.python_errors` (`H11_RESULTS.md` §6) | `tools/tests` only | No | No change | No change | None for users. Needs the S0b tracebacks classified first, or it fails on them. | Design trial on 850 Linux logs, 10 archived Windows logs and 8 self-tests |
| **(b1)** Armory's handler takes the depsgraph Blender passes (`(scene, depsgraph)`) and no longer calls `evaluated_depsgraph_get()` | New SDK patch 0017, about 10 lines in `arm/handlers.py` | Yes (stand-in F) | Correct. With Goo it over-invalidates: Goo's writes make every material, and the meshes that use them, re-export after any material or light edit | Correct: nothing interrupts Goo's writes | Changes a stock handler. In plain Blender it reads the same update list without forcing a nested evaluation. A handler call for another view layer or a render depsgraph may clear more flags, which only costs extra re-exports. | Stand-in: S1 F. Goo: **not yet** (G4 did not run) |
| **(b2)** Re-entry guard on Armory's handler | SDK patch | Yes | **Stale**: the edited data is not flagged | Correct | Not sufficient | S1 G (P5b refuted) |
| **(c)** Goo writes the bits only when they change | Goo Engine (upstream) | Yes | Correct; Armory unchanged | Correct | Not ours to change. Depends on Goo's maintainers and on users updating Goo. | Stand-in: S1 E |
| **(d)** Fuzion moves Armory's handler ahead of Goo's at run time | `engine/` workaround | Yes (G3) | Edited data flagged. Goo's later writes are not seen, which makes F3 more likely | Correct | Must be redone after every Armory restart. Fragile, and a run-time workaround you have not authorised. | S1 D; Goo: S2 G3 |
| **(e)** Fuzion disables or replaces Goo's handler | `engine/` | Yes | — | **Wrong**: Goo's light groups stop updating | Breaks Goo functionality | Rejected |
| **(f)** Document C25 and the Clean workaround only | docs | No | Clean before Play is needed | Repaired at the next render | Every edit still costs 0.04–0.07 s or more, and errors keep flooding the console | — |

**(b1) in plain Blender:**

- **Today:** Armory's handler evaluates the context's depsgraph and reads
  its update list. It is called after an evaluation has just finished, so
  the context's depsgraph is normally already up to date and the list is
  the one just produced.
- **With (b1):** it reads the list of the depsgraph Blender hands it.
- **The cache-flag effect** is the same set of data-blocks, or a superset
  when another view layer's depsgraph is updated. A superset only adds
  re-exports.
- **To be checked in validation** (§7, V2 and V5): that no Goo-free
  export changes, and that the flags behave as today in plain Blender.

**Scope of (b1):** a choice for you when D29 is decided.

- **Unconditional (recommended):** the Linux suites then exercise the
  new path on every run.
- **Only under Goo Engine:** detected by Goo's handler being registered.
  It keeps plain Blender exactly as stock, but leaves the new code path
  untested on Linux.

## 4. F3 and C25 are separate problems

- **F3** (`H11_RESULTS.md` §11): Fuzion bakes the canonical light-group
  sets into Shader Info shaders. Armory's cache key does not include
  them, so an incremental build can keep stale sets after the mapping
  changes.
- **Not fixed by any D29 option:**
  - **(b1)** makes Goo's resync, after a light edit, clear every
    material's flag. That covers light-group edits on lights. It does
    not cover deleting a light, or changing which scenes are exported:
    there is no Material or Light update for Goo's resync to follow.
  - **(c) and (d)** make F3 more likely, because Goo's writes no longer
    reach Armory's handler.
- **F3's own fix** (design to follow, separately; a decision number
  will be proposed with it):
  - **F3-A (preferred):** an SDK hook that lets an extension add to a
    material's signature, in the style of patches 0013 and 0015.
    - Fuzion would add a key of the export's mapping and the node's
      sets, only for materials with grouped Shader Info nodes.
    - Every other material, Goo-free projects included, keeps exactly
      the stock signature.
    - A changed key clears the flag through Armory's own check
      (`exporter.py:2279–2281`).
  - **F3-B:** pass the sets as material uniforms instead of constants.
    - The shader text would then not depend on the mapping.
    - It changes gate 2b's generated shaders, so gate 2b's whole
      validation would have to be repeated.
  - **F3-C:** clear the flags of grouped materials when the mapping
    differs from one recorded in the build folder.
    - It needs a hook at the start of an export, which does not exist,
      so it is an SDK patch as well.
- **Until fixed:** use Armory's Clean after changing light groups, or
  which lights are exported.
- **Gate 2c (Self Shadows)** would use the same shadow sets, so F3
  should be fixed first.
- **Update (18 December 2026):** F3-A was designed (`F3_A_DESIGN.md`,
  R3 approved) and is implemented and validated on Linux, as SDK patch
  **0018**. It has no dependency on D29, C25 or C26, and 0017
  stays reserved for D29(b1). It does not change C25. Its Linux suites
  use the light-group stand-ins, not Goo's handler, so the interaction
  with C25 is seen only in the Windows run. Decision F3A-10 (approved
  with conditions, 18 December 2026) was applied in the test harness
  only, and A4's and A6's checks were corrected after your review of it.
  You accepted the corrected Linux functional validation (18 December
  2026) and the controlled A15 timing (19 December 2026, informational).
  F3 stays open pending the Windows run and your acceptance
  (`F3_A_DESIGN.md` §11–§14).

## 5. S2b: closing the gaps before D29 is decided (authorised 16 December 2026)

**Status:**

- **Linux:** all six steps are built and were run on Linux with the
  stand-in (`H11_RESULTS.md` §13). That checks the tools, not Goo.
- **Two findings about stock Armory** (Armory alone, not about Goo):
  - **Every export clears all material flags.** Armory's export clears
    every material's cache flag before writing (§13.6). On stock
    Blender, this kept F3 and C25's stale material flags out of every
    build.
  - **Object sizes lag** one export behind mesh edits (candidate C26,
    §13.7).
- **Windows:** the steps are ready (`WINDOWS_H11_DIAG.md` §3b).

These are diagnostics only. They need your authorisation. Each step is
verified on Linux with the stand-in first (Blender 4.4.0 and 4.5.17),
then written into `WINDOWS_H11_DIAG.md` §3b. They keep S2's safeguards:

- an isolated profile and a disposable scene per case;
- the Job Object memory cap and time limit, and the stop rules;
- SDK fingerprints;
- no `.blend` saved outside the case folder.

| Step | Change to the diagnostic tools (`tools/investigations/` only) | Closes gap |
|---|---|---|
| 1 | One Goo sync before every change in Goo cases | 2 |
| 2 | Group changes that start updates: Goo's operator path (add, name, set the group index, resync); a group added to a light; a rename of an existing group (records whether a rename alone updates anything) | 1, 3 |
| 3 | G4 (Armory reading the passed depsgraph, i.e. (b1) in the tool) and G5 (guard), with material, light, evaluate, mesh-and-material and the step 2 changes, in both scenes, with both SDKs, plus a 40-limit sweep of G4 | 1 |
| 4 | Incremental export on Goo: in one process with both handlers in their natural order, export with the build cache on, then edit, then export into the same folder. Compare with a fresh export of the edited state. Edits: a Math node's operation (invisible to the signature), a mesh-and-material edit, a light edit, and F3's mapping shift. Run with the plain handler and with G4's | 4, and F3 on Goo |
| 5 | G2 on scenes with 5, 50 and 500 owners: time per episode, peak memory | 6 |
| 6 | Record the Python stack depth at each change, to relate parity to outcome | 5 (in part) |

- **S0b** (`WINDOWS_H11_DIAG.md` §2.1, read only) covers gap 7. You can
  run it now; it is within the S0 authorisation.
- **S3** (optional, after S2b) covers gaps 5 and 8 interactively.

## 6. Recommendation

1. **Classify C25 now** (`H11_RESULTS.md` §10.7).
   - H11 stays open until (a) is accepted.
   - C25 stays open until a correction is validated, or until you accept
     it as a documented limitation.
2. **Authorise S2b and run S0b.**
3. **After S2b, if G4 on Goo** shows nesting 1, no errors, correct
   stored values and the edited data flagged, for every change:
   1. **(a) first**, as its own commit: harness only, no SDK change.
      - Until (b1) lands, C25's errors are counted and reported, not
        failed.
      - Everything else unexplained fails.
   2. **Then (b1)**, in its own commit, as SDK patch 0017 and a new SDK
      build `C:\Fuzion\FuzionSDK-d29`. The validated SDKs stay unchanged.
   3. **Then (c)** as a report to Goo Engine's maintainers. I would draft
      it from behaviour and numbers, with no Goo code and no personal
      data; you decide whether to send it.
   *S2b on Linux (§5) changes the weight of the arguments, not the
   order. Armory's export already rewrites every material's shaders at
   each export. So on stock Blender (b1)'s benefit is the errors, the
   briefly wrong stored values and the cost, more than build
   correctness, and its over-invalidation costs nothing for materials.
   The recommendation is reviewed with the Windows S2b results.*
   *Windows S2b (`H11_RESULTS.md` §14) confirms both points on Goo:*
   - *G4, the diagnostic substitute for (b1), met every condition of
     this step, for every change that starts an update.*
   - *Armory's export cleared every material's flag in all 107
     incremental cases.*

   *The order above stands. (a) waits for the S0b classification
   (`H11_S2B_DECISION_MEMO.md`), and (b1) for its own authorisation.*

   *S0b is now classified (`H11_RESULTS.md` §15). Step 3.1's rule
   "everything else unexplained fails" would fail every run on the 27
   incomplete headers. The proposed revision gives them their own
   category instead (§7.2). You approved that, judged against a
   reviewed set (`H11_S2B_DECISION_MEMO.md` §7, D-9 and D-10 option
   (3)).*
4. **Not recommended:**
   - (b2): refuted;
   - (d): a fragile run-time workaround that worsens F3;
   - (e): breaks Goo;
   - (f) alone: leaves the cost and the error flood.
5. **F3:** its own proposal next, preferring F3-A. The Clean
   workaround is documented now.

**Why (b1) is the safest correction:**

- **Size and provenance:** it is the smallest change, in Armory's own
  code (zlib licence), with no Goo code involved.
- **Cause:** it removes the cause on Armory's side whatever Goo version
  is installed.
- **Intent:** it keeps Armory's intent, which is to flag what changed.
- **Testability:** S1 already shows the mechanism, and S2b would show it
  on Goo before any patch is written.
- **Its cost:** over-invalidation with Goo. That means more re-export
  work in incremental builds (measured in V7), never stale output.

## 7. Validation plan for (a) and (b1), once authorised

| # | Check | Pass condition |
|---|---|---|
| V1 | Unit tests | Handler: takes `(scene, depsgraph)`; never calls `evaluated_depsgraph_get()`; returns early during a build (`state.proc_build`); clears the flags of each listed type; live patching untouched. Log check: the self-tests, plus the H6 entry and the S0b classifications |
| V2 | Linux, stand-in matrix (S1 A–G and the 40-limit sweeps) on the patched SDK, Blender 4.4.0 and 4.5.17 | Every A case: nesting 1, 0 errors, 0 wrong values, edited data flagged. The sweep's outcome is the same at every limit |
| V3 | Windows, real Goo (S2 and S2b cases), patched candidate SDK, with the stock SDK as negative control | Patched: as V2 for every change, both scenes. Stock: still loops, which shows the test still detects C25 |
| V4 | Incremental builds (S2b step 4), Linux and Windows | For each edit, export-edit-export equals a fresh export of the edited state, byte for byte (except documented nondeterminism and C26's object sizes, a stock difference every arrangement shows). Stock: stale in some parities (negative control). *S2b on Linux found no such parity with the stand-in (`H11_RESULTS.md` §13.6), so this negative control may not exist; the Windows S2b run decides whether V4 keeps one* |
| V5 | Full suites, Linux 4.4/4.5 and Windows | 0 Fuzion failures. 145 stock-identity and 135 previous-SDK comparisons identical. D21 reproducible. Gate 2a/2b parity with unchanged thresholds (the 0.8358 % margin stays the reference) |
| V6 | Logs, with (a) | Fuzion-SDK export logs: 0 C25 handler errors (fail otherwise). Stock-SDK logs: C25 counted as expected (a live negative control). Goo renders: 0 |
| V7 | Performance | Handler time per edit (expected below 1 ms, against 36–68 ms now). Incremental export time after a material edit with 5, 50 and 500 materials, patched against stock (the cost of over-invalidation) |
| V8 | Interactive (manual, isolated profile) | Material and light edits in the UI print no handler errors. Play shows the edit. Observation notes recorded as for the Krom inspections |
| V9 | Preservation | Original ArmorySDK and the validated SDKs unchanged. Exports leave the `.blend` unchanged (D26 requirement 6) |
| V10 | Provenance | `PROVENANCE.md` entry: original Armory-side code, no Goo code |

Acceptance needs every row to pass, and your review of the Windows run.

### 7.1 Proposed revisions after Windows S2b (not yet approved)

The Windows S2b run (`H11_RESULTS.md` §14) shows that two rows above
cannot be used as written. Until you approve these revisions, the rows
above stay as they are.

**V4, incremental builds.** As written, its negative control assumes
stock leaves stale output at some parities. Neither the stand-in nor Goo
did: 0 stale outputs apart from C26, in 107 Goo cases at both parities.
Proposed text:

| # | Check | Pass condition |
|---|---|---|
| V4 | Incremental builds (`h11_incremental_export.py`, sets `inc`, `inc-f3`, `inc-sweep`), Linux and Windows, patched SDK, with the stock SDK run alongside | For every edit, and at every limit of the sweep, export-edit-export equals a fresh export byte for byte, with one exception. After a mesh edit, `Scene.arm` may differ in that object's `dimensions` only (C26). The decoded diff must show that path and nothing else. Stock gives the same outputs: it is a reference, not a negative control. Sensitivity control: `f3_group_cache.py` with forced flags must still report 18 of 21 stale constants. That shows the comparison detects a stale shader. C26 is the live check that the `Scene.arm` comparison works. The negative control for C25 itself stays in V3 |

**V7, performance.** As written, it expects "handler time per edit below
1 ms". No measurement supported that figure, and the tool measures
something else: the whole change, from the edit to the last handler,
Goo's own sync included. G4 on Goo took 2.9, 3.2 and 21.2 ms at 5, 50
and 500 owners, of which Goo alone took 1.5, 2.1 and 10.8 ms (one run
each). Proposed text:

| # | Check | Pass condition |
|---|---|---|
| V7a | Change cost, `s2b-scale` sizes 5, 50 and 500, patched SDK against Goo alone (G1) and stock (G2), on the same machine, median of 5 runs | Patched minus Goo alone is at most 5 ms at 5 and 50 owners, and at most 25 ms at 500. That is two to four times the G4 share measured once on your machine: 1.4, 1.1 and 10.4 ms. Patched is below stock G2 at every size. Nesting 1, as in V2 and V3 |
| V7b | Export cost of over-invalidation: an incremental export after a material edit, 5, 50 and 500 materials, patched against stock, median of 5 runs | Patched export time at most 1.10 × stock, with the files written counted and reported. *Expected, not yet measured:* patched at or below stock, because stock's loop also clears every mesh flag at export (15 files written, against 12–13 with the substitute) |

**Two rows not in the plan, for paths S2b did not cover** (`H11_RESULTS.md`
§14.7):

| # | Check | Pass condition |
|---|---|---|
| V11 | Live patching (Krom target, live patch on), with Goo: a material edit, a light-group operator and a light deletion while the game runs | Patched: one export per operator, no handler errors, and the running game shows the change. Stock is recorded as the reference, with its export count and errors. Needs a diagnostic tool first (not built, not authorised) |
| V12 | Armory's other per-call work in the handler (the live-patch operator hook and `on_operator_post`) | Each runs once per update with the patch. Today it can run at each of up to 331 levels. Covered by V1 unit tests and V11 |

### 7.2 Log-check rows after S0b (approved as text, 16 December 2026)

S0b (`H11_RESULTS.md` §15) adds a third kind of log entry: a lone
`Traceback (most recent call last):` line outside any handler, with
nothing after it. Its cause is unknown. Proposed text for (a), keeping it
apart from complete exceptions and from C25. You approved it on
16 December 2026 (D-9, with option (3) of D-10). It replaces V1's
log-check part and V6 above. It is not built: (a) is not authorised.

| # | Check | Pass condition |
|---|---|---|
| V1 (log check part) | Unit tests of the classifier (`H11_RESULTS.md` §6.8) | Each category is told apart, with fixtures for: a complete exception outside handlers; H6's allowed signature; a C25 block with Goo's frames; header-only and dump-only blocks with and without a C25 block in the log; an incomplete header at the end of a log; an incomplete header followed by unrelated lines; and a complete traceback with a cut message. The 27 S0b excerpts are read as incomplete headers, none as C25 and none as complete exceptions |
| V6 | Logs, with (a) | Reported as three separate counts per log, never merged. Complete exceptions: 0 outside allowed signatures (fail otherwise). C25: as V6 above (0 on the patched SDK, counted on stock). Incomplete headers: listed with log, line, the line before, end-of-log flag, phase, SDK kind and Blender's exit code, and judged against the reviewed set (`H11_RESULTS.md` §6.8; D-10 option (3)). Never shown as a clean pass |
| V6b | Exit codes | The harness records Blender's exit code for every phase. Any code other than the one its report implies (0, or 1 for a fatal report) is reported with the phase |

### 7.3 Inputs from Stages 0b and 0c (17 December 2026; input only)

**Status:** recorded for when you consider (a) and (b1). **Not
adopted:** nothing in §6.8 of `H11_RESULTS.md`, §7.2 above or D-10 is
changed by them. **Not authorised:** D29 (a) and (b1), the production
log check and SDK patch 0017. Source: Stage 0c's accepted report (§11)
and its files, `docs/phase3/test-results/h11-d12-stage0c-windows/`.

**For (a), the log check:**

- **The linking rule held in all 2,257 logs** (observed). An incomplete
  header either directly follows the `lost sys.stderr` line of a
  `MemoryError("couldn't create BPy_rna object")` dump printed for a
  CRLF `[0]` handler line, or ends a log whose last handler event is
  such a dump. Every header in these logs is linked in that way, so an
  unlinked header in a future log would be a new signal.
- **Where a handler block ends decides how the 2,937 mid-log headers are classed**
  (an inference from reading S0's scanner,
  `tools/investigations/h11_log_scan.py`, against Stage 0c's line
  positions):
  - §6.2's block rule, as that scanner applies it, takes a `Traceback`
    line that directly follows a block's `lost sys.stderr` into the
    block. By that rule, the 2,937 mid-log headers are inside handler
    blocks, and only the 149 end-of-log headers are outside them. That
    matches S0's count of 149. (Checked on 17 December 2026 by passing
    a synthetic log fragment of each kind to the scanner's own
    `scan_text`: the mid-log header was counted inside a block, the
    end-of-log header outside.)
  - A classifier that ended a block at `lost sys.stderr` would instead
    see 2,937 more headers outside handler blocks, in 1,377 logs, in 82
    of the 145 phases. The reviewed set of D-10 would fail them (a
    second header in a log, or one that is not its log's last line).
  - How (a) draws this boundary, and whether mid-log headers get their
    own count, is for your decision when (a) is considered.
- **Do not double-count E pairs** (observed): 4,564 handler lines ending
  in a lone LF each reappear later as a CRLF copy with no detail. A
  count of `Error in` lines would count each of those errors twice.
- **Blender report lines are not Python exceptions** (observed): the 18
  `Error: Node type ShaderNode undefined` lines of the `materials` phase
  come from the harness's node-type probe. The check must not count
  them as exceptions.
- **Report mid-log and end-of-log headers separately,** so the 149 stay
  comparable with the D-11 count.
- **Report wording:** D-10's approved wording, "incomplete, cause
  unknown, tracked under H11", is unchanged. The tracking label adopted
  on 17 December 2026 is in `H11_RESULTS.md` §15.6. Whether (a)'s
  report uses it is for your decision.

**For (b1)'s validation, a prediction** (not a result): if removing the
recursion removes C25's handler errors, every handler event should
disappear from these phases' export logs. That includes the 3,086
headers, 7,650 dumps and 8,300 tracebacks, and with them end states B
and C and the SDK differences of Stage 0c. Archived S2b's G4 cases
point that way, but they are not these export logs.

## 8. Decisions requested

- **C25:** approve classifying H11's cause as stock compatibility defect
  C25 (`H11_RESULTS.md` §10.7). H11 stays open as the harness item.
- **S2b:** authorise the diagnostic steps of §5 (tools under
  `tools/investigations/` and a Windows procedure; no fix).
- **D29 itself:** later, after S2b. No implementation is requested now.
- **F3:** acknowledge it as an open Fuzion defect with the Clean
  workaround. Its fix proposal follows separately.
