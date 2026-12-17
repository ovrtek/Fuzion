# H11 S2b on Windows: decision memo

**Date:** 16 December 2026.

**Status:** documentation only, for your review.

- **Nothing implemented:** no SDK patch, no SDK build, no harness
  check, and no change to production code or accepted results.
- **D-2, done:** you approved it, and this memo was pushed and merged
  into `main` as `7a79f3405ea89ecda5a7fc39dd467f1b03ccfdbc`.
- **D-6, answered:** you sent the S0b excerpts and set their
  classification. §7 records it and the decisions it raises. You
  approved D-9 and chose option (3) for D-10 (16 December 2026). That
  section was merged into `main` as `2b2cd56`.
- **D-11, approved (16 December 2026):** the headers are tracked under
  H11 as a separately counted item, not as a defect
  (`H11_RESULTS.md` §15.6).
- **D-12, proposal written:** `H11_D12_DIAGNOSTIC_PLAN.md`. It raises
  D-12a to D-12d.
  - **D-12a (Stage 0), done and closed (17 December 2026):** your
    read-only inspection of 2,257 Windows logs (`H11_RESULTS.md`
    §15.8).
  - **D-12f (Stage 0b), done and accepted (17 December 2026):** your
    read-only reading of ten Windows logs in full (`H11_RESULTS.md`
    §15.9).
  - **D-12g (Stage 0c), done, accepted and complete (17 December
    2026):** your read-only reading of all 2,257 Windows logs in full
    (`H11_RESULTS.md` §15.10).
  - **D-12's identification question: closed** by your decision
    (17 December 2026; `H11_RESULTS.md` §15.11). D-12b and D-12c are
    held in reserve; D-12d is not recommended now; D-12e is still
    recommended and not decided. None of them is authorised.
  - *(Updated 17 December 2026. This bullet read: "**The rest is
    revised (17 December 2026) and not authorised.** The revision adds
    D-12e (T-3's wording) and D-12f (Stage 0b, read only).")*

**Evidence:**

- your package `h11-s2b.zip` (SHA-256 `773730537f3ddd40…68651b5`), run
  from `main` at `58f8bbe5dc6356028c0aac6b4b1777aa46276939`;
- your review `H11_S2b_Windows_Evidence_Review.md`.

**My review:** `H11_RESULTS.md` §14.

**Unchanged by this memo:**

- Gate 2b stays accepted, and `FuzionSDK-si-2b` stays its baseline.
- C25, H11 and F3 stay open.
- Gate 2c stays blocked.
- D29 (a) and (b1), SDK patch 0017, and any F3 or C26 fix stay not
  authorised.

## 1. Agreement with your review

I checked every count and claim in your review against the archive.
All of them hold.

- **Package:** 246 cases, all with exit code 0. 831 files, of which 256
  are JSON. 36 kept `Scene.arm` pairs, each differing in one byte. The
  SDK copies were unchanged.
- **Tool hashes:** they are the committed files with Windows line ends.
- **C25:**
  - 331–332 levels, with 5 errors, 2 of them header-only.
  - The two-pattern sweep.
  - G3 avoids the loop, but is fragile.
- **G4:** it stopped the loop, with correct values and flags, including
  its 40-limit sweep.
- **G5:** it is not an equivalent remedy.
- **Cost:** the table, and the ratios.
- **F3:** 0 of 21 stale constants. Each edit changes 19 files, and
  export 2 rewrote 79.
- **C26:** confirmed in the exported data. No effect in the game is
  shown, and Clean is not a workaround.

**Additions and refinements** (`H11_RESULTS.md` §14):

1. **The two parity patterns follow the free stack, not the limit.**
   - S2's sweep showed them on the opposite limits. S2b records the free
     stack, and the patterns line up with it.
   - So S2 and S2b fit one rule, and the zeroed owner alternates with
     the pattern (the material, or the key light).
2. **What the times measure:** the whole change, from the edit to the
   last handler, Goo's own sync included.
   - Goo alone took 1.5, 2.1 and 10.8 ms at 5, 50 and 500 owners.
   - So Armory's share under G4 was 1.4, 1.1 and 10.4 ms.
3. **G4's over-invalidation is in materials only.** A material edit
   flags one mesh with Armory alone too (G0), so that is Armory's own
   behaviour.
4. **A rename through Goo's name field starts no update on Goo.**
   - In G1 it left all 5 owners on the old numbering: a consistent swap
     of two bits that changes no light-to-material relation. A render
     repaired it.
   - In G2 and G4 the same rename left 0 of 5.
   - Fuzion exports map by name and were correct.
5. **The Armory-only arrangements still log 2 errors (9 in the F3
   scene) during setup.** That is C25 itself while the scene is built
   with Goo's handler present, before the tool rearranges. Export 1
   started with clear flags, so the comparison is unaffected.
6. **Live patching is the one path the run did not cover** (§3 H-2,
   H-3).

## 2. Observations supported by the archived results

| # | Observation | Evidence |
|---|---|---|
| O-1 | C25 occurs on Goo with both SDK copies for material, light, evaluate, mesh-and-material changes and Goo's light-group operator, in scenes with and without named groups. A mesh-only edit and a rename start no loop | `s2b-si2b`, `s2b-stock` (68 cases) |
| O-2 | The outcome depends on the parity of the free stack. Odd: 5 errors (2 header-only), 2 lost, `H11_Mat_A` zeroed, no flags reset. Even: 2 errors, 1 lost, `H11_Light_Key` zeroed, every flag reset. A render repairs the zeroed owner | `s2b-sweep`, G2 (20 cases) |
| O-3 | G4, the diagnostic substitute for (b1), stops the loop. It gives nesting 1, no errors, correct stored values and the edited data flagged, for every change that starts an update, at every limit. It also flags every material on a material or light edit | `s2b-*` G4 (22 cases), `s2b-sweep` G4 (40), `s2b-scale` |
| O-4 | G5 (a guard) stops the loop, but leaves the edited data unflagged | 3 cases × 2 SDK copies |
| O-5 | The cost of C25 grows with the number of materials: 53.9, 296.7 and 3345.5 ms per edit at 5, 50 and 500, against 2.9, 3.2 and 21.2 ms for G4 | `s2b-scale`, one run each |
| O-6 | Armory's export (Play and Build) clears every material's cache flag before writing, on Goo, in every arrangement and at every limit | 107 incremental cases |
| O-7 | No incremental build through Armory's export produced stale output apart from C26, including F3's three kinds of group edit | 107 cases; F3: 32 cases, 0 of 21 stale |
| O-8 | C26: after a mesh edit, the next export writes the object's old `dimensions`, even with Clean before it. It is independent of C25, Fuzion and the SDK copy | 36 cases, decoded and byte-checked |
| O-9 | A later Python error, and a plain stderr write, still print in full after a C25 episode | all 246 cases |

## 3. Hypotheses that need more tests

| # | Hypothesis | What would test it | Authorised? |
|---|---|---|---|
| H-1 | Whether a rename renumbers Goo's stored bits at its next sync is chance: Goo numbers groups in Python `set` order, which changes between processes | Repeat the rename cases several times per arrangement and record the numbering before and after | No; low priority, because exports are unaffected |
| H-2 | **F3 can reach a live-patched game.** Live patching re-exports through `export_scene` directly, so material flags set from an earlier build are not cleared there | A live-patch diagnostic: build, start Play with live patch, change a light group, inspect the re-exported shaders | No (new diagnostic tool) |
| H-3 | **C25 and live patching:** each outer level of the loop can reach Armory's live-patch operator hook, so one edit could attempt several re-exports at almost no stack depth before one succeeds | The same diagnostic: count the export attempts and errors per operator, stock against (b1) | No |
| H-4 | C26 makes the next Play cull and collide with the old bounds | A Krom probe: grow a mesh, export incrementally, read the object's culling radius and its rigid-body shape size, and compare with a fresh export | No |
| H-5 | A plain second export, without Clean, corrects C26 (the code suggests it does) | One incremental case without Clean before export 3 | No |
| H-6 | Which parity the editor's own calls produce | S3, interactive | S3 is authorised as optional |
| H-7 | Patched (b1) costs about what G4 cost, and its incremental exports are no slower than stock's | V7a and V7b, once (b1) exists | No (part of D29) |
| H-8 | Deleting a light, or changing which scenes are exported, also clears every material flag at export, so F3 does not occur there through Play or Build | Two incremental cases | No |

## 4. D29's validation plan: V4 and V7

Both are revised in `D29_DESIGN.md` §7.1. The original rows stay in
force until you approve the revisions.

- **V4:**
  - **Why it changes:** the stock negative control it relies on ("stale
    in some parities") did not exist on Goo or with the stand-in.
  - **The revision:**
    - It keeps the byte-for-byte equality with a fresh build, with only
      C26's `dimensions` path allowed, and only after a mesh edit.
    - It treats stock as a reference.
    - It adds a sensitivity control: the forced-flag F3 reproduction
      must still detect 18 of 21 stale constants.
    - The negative control for C25 itself stays in V3.
- **V7:**
  - **Why it changes:** "below 1 ms per edit" had no measurement behind
    it. The tool measures the whole change, which includes Goo's own
    sync.
  - **V7a, the change cost:** the patched cost above Goo alone may be
    at most 5 ms at 5 and 50 owners and at most 25 ms at 500, as a
    median of 5 runs. It must also be below stock at every size.
  - **V7b, the export cost:** an incremental export after a material
    edit may take at most 1.10 × stock, with the files written reported.
  - **The thresholds are proposals for you to set.** They are two to
    four times the G4 share measured once on your RTX 5070 laptop.
- **New rows:** V11 (live patching) and V12 (Armory's other work per
  handler call). They are for the paths S2b did not cover.

## 5. Decisions for you

Each needs your explicit decision. Nothing in this list is done,
apart from D-2 (approved, pushed and merged) and D-6 (excerpts received;
see §7).

| # | Decision | My recommendation |
|---|---|---|
| D-1 | Accept the Windows S2b evidence and close S2b as a diagnostic step | **Accept.** The package is complete, consistent and preserved. H11 and C25 stay open |
| D-2 | Approve pushing this documentation commit to the working branch and merging it into `main`. It adds your package, unchanged, as `docs/phase3/test-results/h11-s2b-windows/` (15 MB unpacked) | **Approve.** It is documentation and evidence only |
| D-3 | Approve the V4 and V7 revisions and V11 and V12 (`D29_DESIGN.md` §7.1), as text | **Approve.** Choose the V7 thresholds, or keep the proposed ones |
| D-4 | C26: change it from candidate to **confirmed stock defect in the exported data**, with its effect in the game unverified. Optionally authorise H-4 and H-5 as diagnostics | **Confirm**; H-4 and H-5 when convenient. Not needed before D29 |
| D-5 | F3: keep it open. Authorise (i) a written F3-A design (an SDK hook that adds the mapping to the signature of grouped materials only), and (ii) the live-patch diagnostic for H-2 and H-3 | **Authorise both, as design and diagnostics only.** H-2 is now the most likely real path for F3, and gate 2c stays blocked until F3 is fixed |
| D-6 | H11 and D29 (a), the log check: send `$Diag\s0b\excerpts.txt`, so the 27 tracebacks outside handlers can be classified | **Send it first.** (a) cannot fail on unknown errors until they are classified. Then decide on (a)'s implementation |
| D-7 | D29 (b1), SDK patch 0017 and a new `FuzionSDK-d29` | **Decide after D-3 and D-6.** S2b now shows the mechanism on Goo. My recommendation stays: (a) first, then (b1) in its own commit and build, validated by V1–V12. The validated SDKs stay unchanged |
| D-8 | A report to Goo Engine's maintainers (option (c)) | **Optional.** I can draft it from behaviour and numbers, with no Goo code and no personal data. You decide whether to send it |

## 6. What S2b changes in the case for (b1)

**What (b1) removes**, all confirmed on Goo:

- the handler errors on every edit and export, and the messages that
  are lost with them;
- the zeroed light-group bits until the next sync;
- a cost that reaches seconds per edit in large scenes;
- the per-call work Armory's handler repeats inside the loop.

**What (b1) does not change:**

- **Build correctness through Play and Build:** Armory's export clears
  the material flags anyway, so there is nothing to correct there.
- **C26.**
- **F3:** it needs its own fix (D-5).

**Whether it matters for live patching** is untested (H-2, H-3).

## 7. D-6: the S0b excerpts (added 16 December 2026)

**Status:** documentation only, for your review. It is committed on the
working branch and not pushed. Nothing was run, built or implemented.

**Your classification:** the 27 tracebacks outside handlers are
incomplete end-of-file traceback headers, **cause unknown**.

*(Updated 17 December 2026: kept as the record of 16 December. The
current tracking label, after D-12f and D-12g, is in `H11_RESULTS.md`
§15.6.)*

- They are not 27 confirmed defects.
- They are not attributed to C25.
- They are not dismissed as harmless.

My review is `H11_RESULTS.md` §15. Your excerpts are archived unchanged
in `docs/phase3/test-results/h11-s0b-windows/`.

**(i) Supported by the evidence** (`H11_RESULTS.md` §15.2):

- Each is a lone `Traceback (most recent call last):` line. It is the
  last line of its log, directly after the harness's `report:` line.
- It is in nine phases only, once per log, under all three SDK copies.
  It is in all 149 runs of those phases in your archived results, and in
  no other phase and no Goo render. Only the 27 have been read as text.
- The nine have an environment-image World or Film > Transparent with
  probes. The sky-World phases do not show it.
- The Linux suites with stock Blender do not show it in the same
  phases. *(Corrected 16 December 2026: those suites ran with World
  probes off, so they cannot rule out a World-probe cause.
  `H11_RESULTS.md` T-O6.)*
- C25's errors are in every export log, so C25 does not set these
  apart.
- C23 shows in only 2 of the 9.

**(ii) Hypotheses that need tests** (`H11_RESULTS.md` §15.4; none
authorised):

- **T-1:** an exception elsewhere in the process is cut off when the
  harness's `os._exit` ends it.
- **T-2:** the traceback's own printing fails after its first line.
- **T-2b (added 17 December 2026):** that print failed earlier, and its
  first line was held back in standard error's buffer until the
  harness's final flush. How a line could be held back is itself a
  hypothesis (plan R-11), not an observation.
- **T-3:** something in Armory's export of these Worlds raises at the
  end, on Windows or under Goo. (Dropping "at the end" is proposed as
  D-12e, not decided.)
- *(Updated 17 December 2026: after Stages 0b and 0c, all four, and
  R-11, stay formally inconclusive; `H11_RESULTS.md` §15.10.)*

**(iii) Decisions for you:** D-9 approved, option (3) chosen for D-10,
and D-11 approved, on 16 December 2026. For D-12 you asked for a
proposal; its execution is not authorised.

| # | Decision | My recommendation |
|---|---|---|
| D-9 | Approve the classification record and the design text that keeps three categories apart: complete exceptions, known C25 handler exceptions, and incomplete traceback headers (`H11_RESULTS.md` §6.8, `D29_DESIGN.md` §7.2) | **Approved** (16 December 2026), as text. Nothing is built |
| D-10 | How the log check (a) treats incomplete headers: **(1)** fail on every one, **(2)** report only, or **(3)** a reviewed set | **(3), approved** (16 December 2026). Details below |
| D-11 | Where their cause is tracked | **Approved** (16 December 2026): under H11, as a separately counted item, not as a defect. If H11 closes while the cause is still unknown, they move to their own tracked item at that time, by your decision. Record: `H11_RESULTS.md` §15.6 |
| D-12 | Whether to authorise a diagnostic for T-1 to T-3 | **Proposal requested** (16 December 2026). The proposal is `H11_D12_DIAGNOSTIC_PLAN.md`. It splits D-12 into D-12a (a read-only scan of your results), D-12b (two investigation files and their Linux self-test), D-12c (16 Goo Engine processes on Windows) and D-12d (optional, stock Blender for Windows). **D-12a done and closed** (17 December 2026; `H11_RESULTS.md` §15.8). **Revised** (17 December 2026), not authorised: T-2b added; D-12c now 12 processes required, 16 with the conditional hooks variant; new D-12e (reword T-3) and D-12f (Stage 0b, read only). **Outcome (17 December 2026):** D-12f and D-12g (Stage 0c, all 2,257 logs) done and accepted; the identification question **closed** by your decision: all 149 are structurally linked, by log ordering and counts, to earlier `depsgraph_update_post[0]` exception-print failures, the buffering/release mechanism remains inferred, not experimentally demonstrated (`H11_RESULTS.md` §15.11). D-12b and D-12c held in reserve; T-1, T-2, T-2b, T-3 and R-11 formally inconclusive |

**D-10 in detail:**

- **(1) Fail on every one:** every Windows run fails on the 27 until
  their cause is found and removed. Every milestone gate is blocked
  meanwhile.
- **(2) Report only:** nothing about them ever fails. A new incomplete
  header in another phase would pass with an INFO line.
- **(3) A reviewed set (approved):**
  - **Passes** only if every incomplete header is in the set you
    approve: the nine phases of §15, one per log, each the last line of
    its log, after the `report:` line.
  - **Fails** on a header in any other phase, a second header in one
    log, or a header that is not the last line. Once exit codes are
    recorded, it also fails on an exit code the report does not imply.
  - **Reported, not failed:** a header in the set that disappears, as a
    change for review.
  - **Wording:** the report always lists them as "incomplete, cause
    unknown, tracked under H11". The set records what was reviewed; it
    does not explain them and does not make them harmless.

**Unchanged:** gate 2b stays accepted. Gate 2c stays blocked. C25, H11
and F3 stay open. D29 (a) and (b1), SDK patch 0017, the production log
check, and any F3 or C26 fix stay not authorised.
