# H11 results: S0, S1, S2, S2b, S0b, D-12a, D-12f and D-12g

**Status (17 December 2026):** diagnostics only. H11 stays **open**.
No fix is implemented. Nothing under `engine/`, `sdk/`, `tools/tests/` or
`tools/baseline/` changed, and no SDK was rebuilt.

- **S1:** you accepted it, for the stand-in only.
- **S0 and S2:** you ran them on Windows with Goo Engine 4.4.3. §10 is my
  independent review of the package:
  - it confirms the loop with Goo's real handler, under both SDKs;
  - it recommends classifying the cause as stock defect **C25** (§10.7);
  - it discloses two defects in my S2 tool (§10.4).
- **F3:** a Fuzion defect found during the review (§11), separate from
  C25.
- **Your decisions (16 December 2026):** the cause is approved as stock
  defect **C25**, open. H11 stays open until the Python-error log check
  is built, validated and accepted. F3 is recorded as an open Fuzion
  defect, and gate 2c stays blocked until an F3 correction is approved
  and validated. S2b and S0b are authorised as diagnostics only.
- **S2b on Linux (§13):** done with the stand-in. Two findings come
  from Armory's own exporter and do not need Goo: every export clears
  every material's cache flag (§13.6, which corrects §11.2's reading
  of F3), and object sizes lag one export behind mesh edits (candidate
  **C26**, §13.7). The Windows steps are `WINDOWS_H11_DIAG.md` §3b.
- **S2b on Windows (§14):** your run with Goo Engine 4.4.3, reviewed.
  - (b1)'s mechanism, as a diagnostic substitute, stops the loop on Goo
    with correct values and flags.
  - Armory's export clears every material's flag on Goo too, so no
    stale material came out of a Play or Build path; nor did F3.
  - C26 is confirmed in the exported data.
  - Live patching is the one untested path that could still show F3
    (§14.7).
  - Decisions: `H11_S2B_DECISION_MEMO.md`.
- **S0b (§15):** your excerpts of the 27 tracebacks outside handlers,
  checked by you against the original logs. Each is a lone
  `Traceback (most recent call last):` line at the end of its log.
  - They were classified on 16 December 2026 as incomplete end-of-file
    traceback headers, cause unknown.
  - **Current tracking label (your decision, 17 December 2026):** "149
    incomplete end-of-log traceback headers, structurally linked by log
    ordering and counts to earlier `depsgraph_update_post[0]`
    exception-print failures. The buffering/release mechanism remains
    inferred, not experimentally demonstrated." It replaces "cause
    unknown" as the current wording (§15.6). The 2,937 mid-log headers
    of the same linked form are recorded separately (§15.10).
  - They are not attributed to C25, and not dismissed. The label's link
    is one of line order and counts; no run has shown its mechanism, and
    the headers stay counted separately from C25 (D-11).
  - The log check would record them as their own category, judged
    against a reviewed set (§6.8; design approved as D-9 and D-10,
    not built).
  - **D-11 (approved 16 December 2026):** they are tracked under H11
    as a separately counted item, not as a defect (§15.6).
  - **D-12:** a diagnostic to tell the hypotheses apart, in
    `H11_D12_DIAGNOSTIC_PLAN.md`.
    - **D-12a (Stage 0), done and closed 17 December 2026:** your
      read-only inspection of 2,257 Windows export logs. All 149
      headers have the same shape as the 27 (§15.8).
    - **D-12f (Stage 0b), done and accepted 17 December 2026:** your
      read-only reading of ten logs in full (§15.9).
    - **D-12g (Stage 0c), done, accepted and complete 17 December
      2026:** your read-only reading of all 2,257 logs in full
      (§15.10).
    - **D-12's identification question: closed** by your decision
      (§15.11). D-12b and D-12c are held in reserve. T-1, T-2, T-2b,
      T-3 and R-11 stay formally inconclusive.
    - *(Updated 17 December 2026. This bullet read: "**The rest is
      revised and proposed, not authorised** (§15.7).")*
  - **Corrected (16 December 2026):** the Linux suites that T-O6 cites
    ran with World probes off, so they cannot rule out a World-probe
    cause (§15.2).
  - **Corrected (17 December 2026):** a line's place after the
    harness's `report:` line does not show when it was written. The
    earlier reading that the headers were written "in the process's last
    steps" is withdrawn (§15.3, §15.7). How a line could be held back is
    a hypothesis (R-11), not an observation.
  - **Added (17 December 2026):** hypothesis T-2b, untested (§15.4).
- **Next:** `D29_DESIGN.md` gives the fix options and the validation
  plan (V4 and V7 revisions proposed in its §7.1, the log-check rows
  in its §7.2). All of them are proposals. No fix is authorised.
- **Added 19 December 2026 (cross-reference, §16):** F3 was closed on
  19 December 2026 by F3-A (`F3_A_DESIGN.md` §15). C25's handler
  recursion appears in every export log of F3-A's Windows run, on both
  SDKs. That run does not isolate C25. H11 and C25 stay **open**, and
  D-11 and the classification of the incomplete headers are unchanged.
  The status above is the 17 December 2026 record and is kept as
  written.

Evidence is marked **Confirmed**, **Refuted** or **Inconclusive**. The
cause (§4.1) is kept apart from its observable effects (§4.2).
"Stand-in" means the handler written for S1 from Goo's *behaviour*, not
its code (§3.1). A result about the stand-in is not yet a result about Goo
Engine.

## 1. Short answers so far

| Question | Answer so far | Status |
|---|---|---|
| Q1: cause and conditions | Two `depsgraph_update_post` handlers re-enter each other. One rewrites data on every Material or Light update (Goo's sync). The other is Armory's, which calls `evaluated_depsgraph_get()` inside the callbacks. Neither loops alone, and the order matters. | **Confirmed** on Goo Engine 4.4.3 with its real handler, under the stock and Fuzion SDKs (S2, §10). |
| Q2: harness only, or ordinary projects? | Ordinary projects. It needs no light groups, no Shader Info and no Fuzion code: only a material or light edit, or a top-level `evaluated_depsgraph_get()`, with Armory enabled in Goo Engine. | **Confirmed** (S2 stock SDK, `nogroups` scene, no harness. S0: every stock-SDK export log since Phase 2; no Goo-only render log). |
| Q3: correct results afterwards? | Fresh exports, as in every acceptance run: no wrong output found. Goo's stored bits: one owner zeroed per episode until the next sync; a render repairs it. Armory's cache flags: left set on edited data, or reset for everything, depending on stack depth. With the stand-in, Armory's own export then clears every material's flag before writing (§13.6), so no stale material or mesh file came out of an incremental build. Separately, F3 (§11) and candidate C26 (§13.7). | **Confirmed** for the stored bits and the flags (S2). Incremental builds through Play or Build: no stale output except C26, with the stand-in (§13) and **on Goo** (107 cases, §14.4). Live patching: untested (§14.7). |
| Q4: can later errors be detected? | Yes: a later error and a plain stderr write print in full in every run. During an episode, 2 of 5 failures print only their `Error in bpy.app.handlers…` header. | **Confirmed** on Goo (S2). |
| Q5: harness fix enough? | No. A log check makes it visible but does not stop it. Stopping it needs Armory's handler or Goo's script to change. A re-entry guard alone leaves Armory's cache stale (stand-in). | Options, recommendation and validation plan in `D29_DESIGN.md`. |

## 2. S0: the archived logs (the part that can be done here)

- **Which logs exist here:** the only Goo Engine logs anywhere in this
  repository or in your uploads are the 10 export logs in
  `test-results/goo-4.4.3-windows-si-2b-r2/export-logs/`. They are all
  Fuzion-SDK phases with light groups. The M1 packages hold only Krom and
  khamake logs, and none of those has any of H11's lines.
- **Scan:** `tools/investigations/h11_log_scan.py` (read only) over those
  10 logs:

  | Handler errors | Classed H11 | Unknown | Unattributed | `lost sys.stderr` | Headers with no detail | Tracebacks outside handlers |
  |---:|---:|---:|---:|---:|---:|---:|
  | 92 | 92 | 0 | 0 | 36 | 8 | 0 |

  - The per-log counts are those in `H11_DIAGNOSTIC_PLAN.md` §2: 16 in
    each infogroups and session log, 10 in each `identity_groups` log
    (4 of them in Armory's handler), and 2 in each `groups_s2r` and
    `info_fallback` log.
  - In every log, the first error comes before Blender's first render
    line (`Fra:`, which Blender flushes as it prints). The errors
    therefore happen before Armory's world-probe render, during the scene
    build or early in the export. Line order cannot narrow it further
    (plan §2.3).
- **Not answerable here (Windows S0 in `WINDOWS_H11_DIAG.md` §2):**
  - whether stock-SDK and group-free phases show H11 (P1);
  - whether the Goo-render logs do (P2);
  - whether earlier runs, gate 2a's included, had it.

  The R2 package held only the group-scene logs; the others are still in
  your results folders.

  The Goo-render logs are a real test of P2. The reference-render script
  changes light colours and energies, then calls `frame_set`, in a Goo
  Engine process without Armory. Goo's handler therefore syncs on real
  Light updates there, with no Armory handler to re-enter it.

## 3. S1: reproduction on stock Blender

### 3.1 Setup

- **Tool:** `tools/investigations/h11_handler_loop.py`. Each case runs in
  its own process with:
  - an isolated Blender profile;
  - a time limit (200 s; 120 s in the sweeps);
  - an 8 GB address-space limit, and no core dumps.

  For S2 on Windows, the tool now also caps each case's committed memory
  (a Job Object), records peak memory, keeps Blender's temporary files
  and crash log in the case's folder, and stops after the first case that
  crashes, times out, nears the cap, cannot run or changes the SDK. With
  these changes the S1 set gave the same results on both versions, case
  for case. Each case peaked at 238–263 MB.

  The tool fingerprints the Armory SDK copy (path, size, time and
  permission bits of every file and folder) before and after the run, and
  reports a run as failed if anything changed.
- **Blender:** the `bpy` modules of stock Blender 4.4.0 and 4.5.17 (Python
  3.11, recursion limit 1000). Each set was run twice:
  - with Python reading its environment;
  - isolated (`-I`), as Blender runs its own Python. Blender starts Python
    with an isolated configuration (`bpy_interface.cc`).
- **Armory:** the real `on_depsgraph_update_post` from a full copy of the
  stock SDK download (its `armory/` and `armory.py` are identical to the
  original's). It is registered as the harness does, except that the
  Linux-only `apply_unix_permissions` step (H6) is disabled. Otherwise
  that step would change the copy's file permissions.
- **The stand-in for Goo's handler:**
  - On a Material or Light update, it rewrites a colour on every material
    and light: first `(0, …)`, then the intended value through a `ctypes`
    conversion.
  - It mirrors the parts of Goo's `sync_dg_handler` that matter here:
    - it writes even when nothing changed;
    - it clears a value before setting it;
    - it has the same call depth (handler, sync, per owner, per value);
    - its writes have the same update callback as Goo's bits
      (`rna_Material_draw_update`).

  It is not Goo's code (D3).
- **The scene:** disposable and built in memory: 3 quad meshes with one
  material each, a sun and a point light. Nothing is saved.
- **Counting:** each handler is wrapped to count calls, nesting depth and
  the exceptions that pass through it. The wrapper adds one Python frame.
  "Raw" cases install the handlers unwrapped.
- **Runs:** 236 runs, all with exit code 0:
  - 19 cases × 2 versions × 2 modes;
  - 160 recursion-limit sweep runs.

  The SDK copy was unchanged after every set, and no `__pycache__` was
  added to it.

### 3.2 The cases

Both versions gave the same results apart from timings, and both modes
gave the same nesting, stored values and cache flags. The "errors" column
gives the non-isolated count, with the isolated count after the slash.

| Case | Handlers, in order | Change | Deepest nesting | Errors in stderr (no detail) | Stored value left wrong | Armory cache flag reset on the edited data | Time for the change |
|---|---|---|---:|---|---|---|---:|
| A | stand-in, Armory | material | 332 | 3 (0) / 5 (2) | 1 of 5: `H11_Mat_A` left `(0, 0, 0, 0)` | **no** | 0.043–0.048 s |
| A | stand-in, Armory | light | 332 | 3 (0) / 5 (2) | 1 of 5 | (no material or mesh edited) | 0.043–0.050 s |
| A | stand-in, Armory | material, then `evaluated_depsgraph_get()` at top level, as Armory's exporter does (`exporter.py:131`) | 332 | 3 (0) / 5 (2) | 1 of 5 | **no** | 0.046–0.057 s |
| A | stand-in, Armory | mesh only | 1 | 0 | none | yes | < 0.001 s |
| A | stand-in, Armory | mesh and material | 332 | 3 (0) / 5 (2) | 1 of 5 | **no** (mesh and material) | 0.044–0.057 s |
| A raw | stand-in, Armory, unwrapped | material | (not counted) | 2 (0) / 2 (0) | 1 of 5 | yes | 0.062–0.073 s |
| B | stand-in alone | material | 1 | 0 | none | (no Armory) | < 0.001 s |
| C | Armory alone | material; mesh and material | 1 | 0 | (nothing writes them) | yes | < 0.001 s |
| D | Armory, stand-in (reversed) | material | 1 | 0 | none | yes | < 0.001 s |
| E | stand-in writing only on change, Armory | material | 1 | 0 | none | yes | < 0.001 s |
| F | stand-in, Armory reading the depsgraph Blender passes | material; mesh and material | 1 | 0 | none | yes (only the edited mesh among the meshes) | < 0.001 s |
| G | stand-in, Armory behind a re-entry guard | material; mesh and material | 2 | 0 | none | **no** | < 0.001 s |

F and G are diagnostic variants that exist only inside the tool. They are
not SDK patches.

### 3.3 Where the deepest failure lands: recursion-limit sweeps

- **Why sweep:** the outcome depends on exactly where Python's recursion
  limit falls in the deepest round, and that depends on how deep the
  stack already was where the change was made. Moving the limit from 990
  to 1009 stands in for changes made from different places in a program.
- **The pattern:** in each sweep the outcome repeats every 3 limits
  (wrapped) or every 2 (raw), because each round adds a fixed number of
  frames. Over 20 consecutive limits:

  | Handlers | Limits | Errors in stderr (no detail): plain / isolated | Stored value left wrong | Armory cache flag reset |
  |---|---|---|---|---|
  | wrapped | 7 of 20 (limit ≡ 0 mod 3) | 1 (0) / 1 (0) | none: the stand-in failed before writing | yes |
  | wrapped | 7 of 20 (≡ 1) | 3 (0) / 5 (2) | `H11_Mat_A` zeroed | **no** |
  | wrapped | 6 of 20 (≡ 2) | 3 (0) / 3 (0) | `H11_Mat_A` zeroed | **no** |
  | raw | 10 of 20 (even) | 2 (0) / 2 (0) | `H11_Mat_A` zeroed | yes |
  | raw | 10 of 20 (odd) | 3 (0) / 5 (2) | `H11_Mat_A` zeroed | **no** |

  The wrapped rows hold for both changes swept (material, and mesh plus
  material). The only difference between the versions: in the ≡ 2 rows,
  Armory's deepest failure is labelled `MemoryError` on 4.4.0 and
  `RecursionError` on 4.5.17.
- **What this means for real use:** the same change made from the same
  place in a program always ends the same way. Changes made from different
  places can end differently. This fits the harness logs, whose phases
  show different error patterns (16, 10 or 2 per log, and Armory failing
  only in `identity_groups`).
- **Unwrapped results:** with the handlers unwrapped, which is closest to
  real use, the stored value was left wrong in all 20 runs, and the cache
  flag stale in 10.

### 3.4 What each level sees (the observer cases)

An extra handler, installed after Armory's, recorded which updates the
depsgraph still listed at each nesting level:

- **Armory alone:** level 1 lists the edited material, mesh, object and
  node tree.
- **Stand-in and Armory:** every level lists nothing. Armory's
  `evaluated_depsgraph_get()` inside the callbacks runs the next level's
  update, and that update clears the list (`DEG_ids_clear_recalc` at the
  end of `scene_graph_update_tagged`).
  - So at every level but the innermost, Armory reads an empty list.
  - Only the innermost Armory call can see updates, and only if it does
    not fail itself. What it sees then is the stand-in's writes one level
    up, which reach every material and, through them, every mesh. It does
    not see the edit that started the episode as such.
- **Re-entry guard:** level 2 lists everything, but the guard makes
  Armory skip it. Level 1 lists nothing.
- **Armory reading the passed depsgraph:** level 1 lists the edit and the
  stand-in's writes, and Armory resets exactly those.

## 4. Evidence, prediction by prediction

### 4.1 The cause

| # | Statement | Evidence | Status |
|---|---|---|---|
| M1 | A handler that rewrites data on every Material or Light update, followed by Armory's handler, re-enter each other until Python's recursion limit: 332 levels, each handler called 332 times. | S1 A, both versions, both modes | **Confirmed** (stand-in) |
| M1-Goo | The same happens with Goo's real `sync_dg_handler`. | S2 G2: 332 levels, 332 calls each, under both SDKs and in both scenes (§10.2) | **Confirmed** |
| P2 | Goo's kind of handler alone does not loop. | S1 B; S2 G1 (nesting 1, no errors); 0 of 656 Goo-render logs (S0) | **Confirmed** (stand-in and Goo) |
| — | Armory's handler alone does not loop. | S1 C | **Confirmed** |
| P3 | With Armory's handler first, there is no loop. | S1 D; S2 G3: nesting 1, no errors, and exactly the edited material and mesh reset | **Confirmed** (stand-in and Goo) |
| P4 | Writing only when a value changes stops it. | S1 E (nesting 1, cache correct) | **Confirmed** (stand-in). Goo's script cannot be changed to test this. |
| P5a | Armory reading the depsgraph Blender passes stops it. | S1 F (nesting 1, cache correct). S2 G4 never ran a handler (§10.4 a) | **Confirmed** (stand-in). **Inconclusive** on Goo until S2b |
| P5b | A re-entry guard on Armory's handler is enough. | S1 G: the recursion stops (nesting 2, no errors), but the cache flags of the edited data are **not** reset. S2 G5 never ran a handler | **Refuted** as a remedy (stand-in). Not tested on Goo |
| — | Mesh-only edits do not start it. Light edits, and a top-level `evaluated_depsgraph_get()` after a material edit, do. | S1 A rows | **Confirmed** (stand-in) |
| P1 | It is not specific to the harness. | S2 runs without the suite, with the stock SDK, in a scene without groups; S0 finds it in every stock-SDK export log | **Confirmed** |

### 4.2 Its effects

| # | Effect | Evidence | Status |
|---|---|---|---|
| E1 | The `MemoryError("couldn't create BPy_rna object")` is a relabelled recursion failure, not memory exhaustion. | `bpy_rna.cc:8390`: when creating a property's Python object fails, the pending error is replaced by that `MemoryError`. S1 reproduces it exactly at the recursion boundary, with a 5-object scene under an 8 GB cap. | **Confirmed** |
| E2 | `lost sys.stderr` means printing that one exception failed near the limit. It does not mean stderr is gone. | CPython 3.11 `pythonrun.c` (`_PyErr_Display`, lines 1579–1582): if printing the exception fails, it dumps the object at C level (the `object address/refcount/type…` lines) and prints `lost sys.stderr`. S1: a deliberate handler error raised after the episode printed with its full traceback, and a plain stderr write appeared, in all 236 runs. | **Confirmed** (stand-in and Goo) |
| E3 | Some failures print only their header, and some never reach the handler's own code, so counting inside the process misses them. | Isolated S1: 2 extra failures per episode print only `Error in bpy.app.handlers…`, and the counting wrappers never saw them. Blender failed while creating the handler's arguments. The header itself still gets out, because CPython falls back to C `stderr` when the Python write fails (`sysmodule.c` `sys_write`). In S1 every failure the wrappers saw has a header. | **Confirmed** (stand-in; on Goo 2 of 5 per episode print only a header). Whether every failure leaves at least a header: indicated, not proven. |
| E4 (P6) | The innermost, failed write is left half done, and nothing repairs it. | S1: `H11_Mat_A` left `(0, 0, 0, 0)` (cleared, then the set failed) in each sweep: 26 of its 40 wrapped runs and all 20 raw runs. Outer levels finish all their writes *before* Armory re-enters, so the deepest partial write is the last one made. | **Confirmed** (stand-in) |
| E4-Goo | The same with Goo's bits: an owner's `light_group_bits` left `(0, 0, 0, 0)` until the next clean sync. | S2: one owner per episode (`H11_Mat_A`, or `H11_Light_Key` at even raw limits). One render repaired it in every run | **Confirmed**. Goo's viewport in between: **inconclusive** |
| E5 (P7) | Armory's `arm_cached` stays set on edited data when Armory's innermost call fails. | S1 sweeps; S2: left set in the wrapped runs and at odd raw limits, all reset at even raw limits | **Confirmed** (stand-in and Goo) |
| E5, consequence | In a session that already has a build, the next build can reuse an outdated mesh file (`exporter.py:1878`) or shader (`make_shader.py` `write_shader`). **Correction:** I wrote before that the material signature "catches node changes". It catches node types, links, unlinked socket values and image paths. It does not catch node settings (a Math node's operation, a Color Ramp's stops, a Mix node's blend type) or material settings. | Its two halves are shown separately: the flag stays set (S2), and a set flag keeps the old shader (§11.2) | **Inconclusive** end to end (S2b) |
| E6 | Cost: 0.036–0.068 s per episode on Goo (0.043–0.073 s with the stand-in), against 0.0001–0.0004 s without the loop, on a 5-object scene. Goo's real sync rewrites every owner at each of about 332 levels, so the cost grows with the scene. | S1 and S2 timings | **Confirmed** for this scene. Scaling: **inconclusive** (S2b) |

## 5. What this means for accepted results

- **Fuzion's exports:** not affected by E4. The exporter derives groups
  from the named groups (D26), not from the stored bits.
- **The stale-bits warning:** E4 can make it fire, or stay silent,
  because of H11 rather than the project. In R2 it found the stored bits
  agreeing with the names in every session. That fits E4: each export
  process opens the saved file, and Goo's `load_post` re-syncs it.
- **Goo's reference renders:** re-synced at `render_init` (source; S2
  checks it with a render).
- **Armory's cache (E5):** the harness always builds into new folders, so
  no harness result can have used a stale mesh file.
- **Gate 2a and 2b acceptance:** nothing found here changes them. S2
  found no result that depends on H11. Every acceptance export was a
  fresh build.
- **F3 (§11):** a separate Fuzion defect in incremental builds. It
  does not change any accepted result, all of which are fresh exports.

## 6. S4: design for a log check (`logs.python_errors`), not built

**Status:** design only. It is not in `tools/tests/`.
`h11_log_scan.py` implements the classification below so that it could
be tried on real logs.

### 6.1 What it would read

- Every Blender log the harness writes: the phase logs and the
  Goo-render logs.
- The version probe's output. The harness does not save it today; the
  check would need it saved.

### 6.2 How it would classify

- **Blocks:** a block starts at `Error in bpy.app.handlers.<list>[<i>]:`
  and takes the traceback, the C-level `object …` dump and the
  `lost sys.stderr` lines that follow.
- **H11 (known, open defect):** a `depsgraph_update_post` block whose
  traceback frames are all in `goo_engine_light_groups.py`.
- **H11 without a traceback:** a block with only a `RecursionError` or
  `MemoryError` dump, or with nothing after its header. Nothing shows
  where it failed, so it counts as H11 only in a log that also has a
  traceback through Goo's script. Anywhere else it is **unattributed**.
- **Unknown:** any other handler error, and any traceback outside a
  handler block.

### 6.3 What it would report

- **INFO** with counts per log for H11: handler errors per handler index,
  `RecursionError`s, `MemoryError`s, `lost sys.stderr` and headers with
  no detail.
- **FAIL** for any unknown or unattributed block, with its file, line and
  last frame.
- **FAIL** if a log has `lost sys.stderr` or a header with no detail and
  no H11 block. Messages were lost there for a reason the check does not
  know.

### 6.4 Known expected errors

- **Allowed by exact signature only:** exception type, innermost file and
  function, platform and SDK kind. Each allowed signature must name a
  tracked defect.
- **The one needed today is H6:** on Linux, enabling Armory raises
  `FileNotFoundError` for `Kha/Tools/linux_x64/haxe` in
  `apply_unix_permissions`.
- **Trial on the last Linux suites:** 425 logs per Blender version. Each
  holds exactly that one traceback outside the handlers, and nothing
  else: no handler errors, and no H11 (stock Blender has no Goo script).
  Without the H6 entry, the check would fail on all 425.
- **Stock known defects (XFAIL):** none of them raises a Python error in
  Blender. C1's icon error is in a UI draw function, which does not run
  in background mode. The trial confirms none appears in the stock logs.

### 6.5 Trials so far

| Logs | Result |
|---|---|
| The 10 archived Windows logs | 92 H11, 0 unknown, 0 unattributed |
| 850 Linux suite logs (two versions) | Only H6, as expected |
| Stand-in output, where the frames are not Goo's | Tracebacks: unknown. Dump-only blocks: unattributed. The deliberate later error: unknown. |
| 8 built-in self-test cases (`--self-test`) | All pass |

Windows S0 runs the same scan over your full results folders.

### 6.6 Its limit

- **A lower bound:** a log check can only count what was printed. A clean
  log is evidence, not proof (E3).
- **Lost messages:** detail lost near the recursion limit cannot be
  recovered.
- **What reliable detection needs:** preventing the recursion (§7).
  Counting inside the process also misses failures that happen before a
  handler's code starts (E3).

### 6.7 Also proposed

Flushing the harness's prints, so that a log's line order becomes the
order of events.

### 6.8 Revision after S0b (approved as design, 16 December 2026; not built)

S0b (§15) shows a kind of line that §6.2 does not separate: a traceback
header outside any handler block with nothing after it. §6.2 would class
it as **unknown** and fail it. As you instructed, the revision keeps it
apart.

- **Approved:** this text (D-9), with option (3) of D-10, the reviewed
  set, on 16 December 2026. Where it differs from §6.2 and §6.3, it
  replaces them.
- **Not built:** the log check (a) is still not authorised.

**Terms:**

- **Handler header with no detail:** `Error in bpy.app.handlers…` with
  nothing after it. It is part of a handler block, as in §6.2.
- **Incomplete traceback header:** `Traceback (most recent call last):`
  outside any handler block, followed by no frame line (`  File "…",
  line …`) and no exception line before the next unrelated line or the
  end of the log. The 27 of §15 are all of this kind, at the end of the
  log.

**Three categories, each reported separately:**

| Category | What counts | Reported | Fails when |
|---|---|---|---|
| Complete exceptions | A traceback, inside or outside a handler block, with at least one frame and an exception line, and not in the C25 category | Each one: log, line, exception type and message, innermost frame, phase and SDK kind | Always, unless it matches an allowed signature (§6.4) that names a tracked defect. Today that is only H6 on Linux |
| Known C25 handler exceptions | §6.2's "H11" blocks, renamed C25 now that the cause is classified. Header-only, dump-only and `lost sys.stderr` blocks count as C25 only in a log that also has a C25 block with Goo's frames | Counts per log and per handler index: errors, `RecursionError`s, `MemoryError`s, lost and header-only messages | Never before (b1). After (b1), on the patched SDK: any (V6). Unattributed blocks fail, as in §6.3 |
| Incomplete traceback headers | As defined above | Their own count and list: log, line, the line before, whether it is the last line, phase, SDK kind, and Blender's exit code once recorded. Never merged into the other two counts | Any header outside the reviewed set (below): in another phase, a second one in a log, or one that is not its log's last line. Once exit codes are recorded, also one whose exit code the report does not imply. A reviewed header that disappears is reported as a change, not failed |

**The reviewed set** (D-10, option (3)):

- **Phases:** `identity_transparent_forward` and `_deferred`,
  `lit_s2r_orthoenv_forward` and `_deferred`,
  `lit_s2r_orthoenvoff_forward` and `_deferred`,
  `lit_s2r_orthofilltransparent_forward` and `_deferred`, and
  `lit_s2r_infoenv_forward`.
- **SDK kinds:** Fuzion, previous and stock.
- **Shape:** one header per log, as the log's last line, directly after
  the harness's `report:` line.
- **Wording in every report:** "incomplete, cause unknown, tracked under
  H11". The set records what was reviewed. It does not explain the
  headers and does not make them harmless.
- **Open detail for when (a) is built:** the set was reviewed on Windows
  with Goo Engine 4.4.3 only. My recommendation is that it applies
  there only, so a header in these phases on another platform or Goo
  build fails until you review it.

**Rules that stay:**

- A log with `lost sys.stderr`, or a handler header with no detail,
  and no C25 block, fails (§6.3).
- An incomplete header is never counted as a pass, and never
  attributed to C25 or to any other defect without evidence.
- An allowed signature is never written for an incomplete header. It
  has no exception type or frame to match.

**Needed alongside the check:**

- The harness records Blender's exit code for each phase (§15.3).
- The scanner's self-tests gain fixtures for an incomplete header at the
  end of a log, one followed by unrelated lines, and a complete
  traceback whose message is cut.

These are design text only. Nothing is built.

## 7. D29: the fix options as they now stand

My recommendation comes after S2.

| Option | Change | S1 evidence | Trade-offs and regression risk |
|---|---|---|---|
| (a) Harness log check (§6) | Makes Python errors in any Blender log visible | Design trial in §6 | Detects only; stops nothing. Needed in any case, with an H11 entry while H11 is open. |
| (b1) SDK patch: Armory's handler takes the depsgraph Blender passes | Armory no longer evaluates inside the callbacks | F: no loop; the cache is reset for exactly what the depsgraph lists | A 17th SDK patch. In plain Blender it reads the same update list without forcing an evaluation. It may also see updates from other view layers' and render depsgraphs, which resets more flags than now (only extra re-exports). With Goo, every Material or Light edit flags every material, because Goo rewrites them all; today's successful innermost call does the same. Exports should stay byte-identical; the identity suites would show it. |
| (b2) SDK patch: re-entry guard only | Stops the recursion | G: no loop, but the cache is stale | **Not sufficient** (P5b refuted) |
| (c) Upstream Goo: `map_bits` writes only on change | Removes the cause in Goo | E: no loop, cache correct | Not ours to change; a report only. Goo's maintainers decide. |
| (d) Fuzion code moves Armory's handler ahead of Goo's | No SDK patch | D: no loop, cache correct | Must be redone after every Armory restart, which re-registers its handler. It depends on registration order, so it is fragile. It is a run-time workaround, which you have not authorised. |

**Superseded by `D29_DESIGN.md`.** That document has the comparison
after S2, the recommendation, and the validation plan.

## 8. What S2 must establish (`WINDOWS_H11_DIAG.md` §3)

Your ten questions map to the cases as follows. Each answer will be
marked Confirmed, Refuted or Inconclusive, with the cause kept apart from
its effects.

| Your question | Cases and evidence |
|---|---|
| 1. Do the real handlers re-enter each other? | G2 (Goo's handler, then Armory's): nesting, calls and the stderr signature |
| 2. Does either handler alone produce the errors? | G0 (Armory alone) and G1 (Goo alone), with and without groups |
| 3. Does the order matter? | G3 against G2; the recorded order after Armory's registration |
| 4. Outside the test suite? | All of S2 runs without the suite. The stock-SDK set has no Fuzion code. |
| 5. Without Shader Info or light groups? | The `nogroups` scene: no Shader Info node, no named group |
| 6. Stored group bits afterwards? | *Stored values wrong*, against Goo's own clean sync |
| 7. Armory's cache? | `arm_cached reset` on the edited data |
| 8. Later errors observable? | `Later error printed` (handler error and plain write), and headers without detail |
| 9. After rendering? | Stored bits after one 8 × 8 render (`after render`) |
| 10. Cost and frequency? | Time per edit, peak memory, and the recursion-limit sweep's outcome counts |

- **M1-Goo:** Goo's real handler and Armory's loop, with the same depth
  and signature, on `FuzionSDK-si-2b` **and on the stock SDK**, in a
  scene **without** light groups (P1) and with groups.
- **P2, P3, P5a:** with Goo, using cases G1, G3 and G4. G0 checks
  Armory's handler alone on Goo Engine.
- **E4-Goo:**
  - whether an owner's bits are left wrong;
  - whether one render repairs them;
  - with a recursion-limit sweep over the raw case, how often each
    outcome occurs with Goo's real call depth.
- **E5:** Armory's cache flags with Goo.
- **E2, E3:** whether a later error prints in full, and how many failures
  print only a header.
- **E6:** the time per episode with Goo.

S2 runs in a new folder `C:\Fuzion\H11Diag`, with an isolated Blender
profile, and with every SDK read only and fingerprinted.

## 9. Files

- `tools/investigations/h11_handler_loop.py`: S1 and S2 (read only on the
  SDK; refuses to write inside it). Its Windows memory cap could only be
  checked here for its data layout (the structure is 144 bytes, as on
  64-bit Windows). Its other safeguards were tested here: the time limit,
  the memory cap, a case that cannot run, and a crash with its crash log.
- `tools/investigations/h11_log_scan.py`: S0 and the S4 trial (read
  only; refuses to write inside the folders it scans).
- `docs/phase3/WINDOWS_H11_DIAG.md`: S0, S2 and optional S3 on Windows.
  Its blocks were run here with PowerShell 7.4 against a mock folder
  layout and a stand-in for Goo Engine with no Goo script. There, every
  Goo case stops with the tool's message that this Blender has no Goo
  handler, and the Goo-free case runs through. This checks the commands
  and the package step, not Goo.
  Its S2b blocks (§3b and §5.1) were run the same way. The incremental
  tool's blocks ran through, with the stand-in added by the mock
  launcher.
- `tools/investigations/f3_group_cache.py`: the F3 reproduction (§11).
  It reads the harness without changing it.
- `tools/investigations/h11_incremental_export.py` (S2b): exports a
  disposable scene into one build folder before and after an edit, then
  after Armory's Clean, and compares (§13.1). Read only on the SDK, with
  the same safeguards as `h11_handler_loop.py`. It deletes each case's
  project folder after recording it, unless given `--keep-build`, and
  keeps the stale files it finds.
- `docs/phase3/test-results/h11-s2-windows/`: your sanitized S0 and S2
  package, unchanged.
- `docs/phase3/test-results/h11-s2b-linux/`: the summaries of the
  Linux S2b sets (§13), with the stand-in.
- `docs/phase3/test-results/h11-s2b-windows/`: your Windows S2b
  package, unchanged (§14).
- `docs/phase3/test-results/h11-s0b-windows/`: your S0b excerpts,
  unchanged (§15).
- `docs/phase3/H11_D12_DIAGNOSTIC_PLAN.md`: the D-12 proposal (§15.7).
  Nothing in it has run.
- **Not committed:** the S1 run folders (236 runs) and the S2b case
  folders. They stay in this session's scratch space and can be
  regenerated with the commands in `WINDOWS_H11_DIAG.md` §6.

## 10. S0 and S2 on Windows: your run, reviewed

You ran S0 and S2 with Goo Engine 4.4.3 and sent
`h11-diag-sanitized.zip` (276 files, archived unchanged in
`test-results/h11-s2-windows/`) and your own review. This section is my
independent reading of the package. Where it says "S2" it means your
Windows run, not S1 on Linux.

### 10.1 What was run, and the checks on the package

- **Tools:**
  - The manifest names commit `a2bd28f` (PR #23, which merged `88f1b7e`)
    and reports no changed tools.
  - Its SHA-256 values match the committed `h11_handler_loop.py` and
    `h11_log_scan.py` byte for byte once their line ends are CRLF:
    `d7aeed02…` and `0d4bd584…`. With LF line ends, as in the
    repository, they are `8b21212d…` and `e2d728fe…`.
  - So the run used the committed tools unmodified. Your review noted
    that the archive alone cannot show this; checked against the
    repository, it can.
- **Goo Engine:**
  - `4.4.3 Goo Engine`, build `7a0e01b766a9`, branch
    `goo-engine-v4.4-release (modified)`, dated 2025-12-21.
  - Python 3.11.11, recursion limit 1000.
  - At start-up the only `depsgraph_update_post` handler was Goo's
    `goo_engine_light_groups.sync_dg_handler`. Enabling Armory appended
    `arm.handlers.on_depsgraph_update_post` after it. So G2's order
    (Goo's, then Armory's) is the order every Goo Engine session with
    Armory has.
- **Runs:**
  - 16 cases with `FuzionSDK-si-2b`, the same 16 with the stock SDK, a
    40-case sweep with the stock SDK, and the 2-case check.
  - Every run exited 0. None was stopped early.
  - The SDK was unchanged after each set.
  - Peak memory was 191–410 MB per Goo process.
- **Privacy:** paths are given as `%USERPROFILE%` or `C:\Fuzion\…`. No
  user name, computer name or e-mail address appears in the package.

### 10.2 The cases (with `FuzionSDK-si-2b`)

The stock-SDK set gives the same result as this one in every column but
the time.

| Case | Order | Change | Nesting | Errors (no detail) | `lost sys.stderr` | Stored values wrong after it | After a render | Armory cache flag of the edited data | Time |
|---|---|---|---:|---|---:|---|---|---|---:|
| G0 | Armory alone | material | 1 | 0 | 0 | n/a | n/a | reset | 0.0002 s |
| G1 | Goo alone | material | 1 | 0 | 0 | 0 of 5 | 0 | n/a | 0.0004 s |
| G2 | Goo, Armory | material | 332 | 5 (2) | 2 | 1: `H11_Mat_A` `(0,0,0,0)` | 0 | **left set** | 0.037–0.046 s |
| G2 | Goo, Armory | light | 332 | 5 (2) | 2 | 1 | 0 | (no material or mesh edited) | 0.036–0.039 s |
| G2 | Goo, Armory | material, then a top-level `evaluated_depsgraph_get()` (group scene) | 332 | 5 (2) | 2 | 1 | 0 | **left set** | 0.046–0.047 s |
| G2 | Goo, Armory | mesh only | 1 | 0 | 0 | (see §10.4 b) | 0 | reset | 0.0001–0.0002 s |
| G2 | Goo, Armory | mesh and material | 332 | 5 (2) | 2 | 1 | 0 | **left set** (mesh and material) | 0.039–0.050 s |
| G2 raw | Goo, Armory, unwrapped | material | (not counted) | 2 (0) | 1 | 1: `H11_Light_Key` zeroed | 0 | reset, and every other flag too | 0.054–0.068 s |
| G3 | Armory, Goo | material | 1 | 0 | 0 | 0 of 5 | 0 | reset: exactly `H11_Mat_A` and `H11_Mesh_A` | 0.0004 s |
| G4, G5 | Goo, Armory variants | light groups | 0 | — | — | (§10.4) | — | **not tested** | — |
| G6 | Goo, Armory, observer | mesh and material | 332 | 7 (3) | 3 | 1 | 0 | **left set** | 0.040 s |

- **Without the loop:** the same edits take 0.0001–0.0004 s.
- **Later errors:** in every run, a handler error raised after the
  episode and a plain stderr write were printed in full.

### 10.3 The recursion-limit sweep (stock SDK, limits 990–1009)

| Change | Limits | Errors (no detail) | Stored value left wrong | Cache flags |
|---|---|---|---|---|
| material, raw | 10 even | 2 (0) | `H11_Light_Key` zeroed | all six reset (the edited ones and every other) |
| material, raw | 10 odd | 5 (2) | `H11_Mat_A` zeroed | **none reset** |
| light groups | 20 | none: no handler ran (§10.4 a) | n/a | n/a |

- **Repaired by a render:** every wrong value, in every run.
- **Parity:** the pattern repeats every 2 limits. S1 showed the same
  parity for its raw runs with the stand-in. On Goo the wrong owner moves
  between the material and the key light; with the stand-in it was
  always the material.
- **Which way real use goes:** at the default limit 1000 and this tool's
  call depth, the even pattern holds. The depth of the stack where the
  Blender UI fires the handlers is different and has not been measured.
  So in ordinary use either pattern may occur. Only an interactive test
  can say which (S3).

### 10.4 Two defects in my S2 tool

I found both while reviewing your package. Neither touches the loop
rows, or the comparison between the stock and Fuzion SDKs.

- **(a) The "light groups" change starts no update.**
  - The tool added a group to the material and named it, then called
    `view_layer.update()`.
  - Neither step tags a data-block: adding to a collection does not, and
    a property group's built-in `name` has no update. So nothing was
    evaluated and no handler ran: 0 calls.
  - This affects `G0_armory_alone_groups`, `G1_goo_alone_groups`,
    `G2_goo_armory_groups`, G4, G5 and the 20 group cases of the sweep.
  - Goo's own "new light group" operator resyncs directly, and sets the
    group index, whose property has an update function.
  - As your review says, G4 and G5 therefore establish nothing. P5a
    (Armory reading the depsgraph it is passed) and P5b (a re-entry
    guard) are still untested on Goo.
- **(b) The Goo cases had no initial sync.**
  - Before the change, the scene's owners still held Goo's DNA default
    bits, not bits from a sync.
  - So where Goo's handler did not resync, "stored values wrong 5 of 5"
    compares never-synced values with a clean sync. That is not damage.
    It applies to the group cases and `G2_mesh`, where Goo's handler
    ran once but ignores mesh updates.
  - Where the loop ran, Goo's handler had synced every owner many times
    over. There the one wrong owner is real damage from the failed
    innermost write.

### 10.5 Your ten questions

| # | Question | Finding | Status |
|---|---|---|---|
| 1 | Do the real handlers re-enter each other? | Yes: 332 levels, 332 calls each. Goo's handler fails with `RecursionError` and `MemoryError`, Armory's with `MemoryError`. | **Confirmed** (both SDKs, both scenes) |
| 2 | Does either alone produce the errors? | No. G0 and G1 nest once, with no errors. 0 of 656 Goo-render logs (Goo without Armory) has a handler error. | **Refuted** (neither alone) |
| 3 | Does the order matter? | Yes. Armory's handler first (G3) gives no loop, and exactly the edited data's flags reset. The natural order is Goo's first. | **Confirmed** |
| 4 | Outside the test suite? | Yes. S2 uses no harness code, and the stock SDK set has no Fuzion code. | **Confirmed** |
| 5 | Without Shader Info or light groups? | Yes. The `nogroups` scene has no Shader Info node and no named group. | **Confirmed** |
| 6 | Stored group bits afterwards? | One owner per episode left zeroed (the material, or the key light at even raw limits). | **Confirmed** |
| 7 | Armory's cache? | Left set on the edited material and mesh in the wrapped runs and at odd raw limits. At even raw limits every flag was reset, the edited ones included. | **Confirmed** (both outcomes occur) |
| 8 | Later errors observable? | Yes, in full, in every run. During an episode, 2 of 5 errors (3 of 7 with the observer) print only their header. | **Confirmed** |
| 9 | After rendering? | One 8 × 8 Cycles render (Goo resyncs at `render_init`) repaired every wrong value. Goo's viewport between edit and render was not examined. | **Confirmed** for renders. **Inconclusive** for the viewport |
| 10 | Cost and frequency? | Every Material or Light edit, and every top-level evaluation after one: 0.036–0.068 s per episode on a 5-object scene, against 0.0001–0.0004 s without the loop. Memory does not grow. The outcome alternates with stack-depth parity. | **Confirmed** for this scene. Scaling with scene size: **inconclusive** |

### 10.6 S0 on Windows (read only)

- **Scope:** 22 results folders, from the first Phase 2 run to gate 2b
  R2. The before and after fingerprints were identical, and every scan
  exited 0.
  - `TestResults-c10` held no logs, probably a link.

| Log kind | Logs with H11 | Handler errors | `lost sys.stderr` | Headers with no detail | Tracebacks outside handlers |
|---|---:|---:|---:|---:|---:|
| Stock-SDK exports | 1,305 of 1,305 | 11,729 | 4,314 | 2,716 | 56 |
| Fuzion-SDK exports | 1,305 of 1,305 | 12,254 | 4,524 | 2,926 | 56 |
| Previous-SDK exports | 545 of 545 | 5,027 | 1,864 | 1,114 | 37 |
| Goo renders (no Armory) | 0 of 656 | 0 | 0 | 0 | 0 |

- **Classification:** 0 unknown and 0 unattributed handler blocks in
  every folder.
- **Since when:** H11 is in every export log of every run, gate 2a's
  (`si-2a`, 131 of 131) and the first Phase 2 run included. It was in
  the harness logs all along and went unnoticed until gate 2b R2.
- **Tracebacks outside handlers (not H11):**
  - They are in 9 phases only, under all three SDKs:
    - `lit_s2r_orthoenv` and `lit_s2r_orthoenvoff` (forward, deferred);
    - `lit_s2r_orthofilltransparent` (forward, deferred);
    - `identity_transparent` (forward, deferred);
    - `lit_s2r_infoenv_forward`.
  - All have an environment-image World, or Film > Transparent with
    Armory's probes (C23).
  - The scanner found no exception line in any of them (`exception:
    null`), so they are cut short.
  - *S0b has since been read (§15): each is a lone header at the end of
    its log, classified as an incomplete traceback header, cause
    unknown. The rest of this list is kept as written.*
  - Your review notes one next to C23's missing-radiance exception. I do
    not attribute them to H11 or to C23 until their text is read.
  - `WINDOWS_H11_DIAG.md` §2.1 (S0b) extracts them, read only. The S4
    check needs them classified before it can fail on unknown
    tracebacks.

### 10.7 Recommendation: classify the cause as stock defect C25

- **Why it qualifies as a stock defect:**
  - Reproduced with the stock SDK, outside the harness, in a scene
    without light groups or Shader Info, in the order every session
    has.
  - Neither component fails alone.
  - Present in every stock-SDK export log since Phase 2.
- **Proposed C25:** "Goo Engine 4.4.3's light-group handler and Armory
  26.02's depsgraph handler re-enter each other on every Material or
  Light edit."
  - **Effects:** about 0.04–0.07 s per edit on a small scene. 2–7 error
    reports per edit, some with no detail. One owner's stored group bits
    zeroed until Goo's next sync. Armory's cache flags either left set
    on edited data or reset for everything, depending on stack depth.
  - **Not affected:** fresh exports. Every acceptance run so far
    exported into new folders, and all their identity and parity
    comparisons passed.
- **H11 stays open** as the Fuzion-side item: the harness still cannot
  see Python errors (S4 is designed, not built). It closes when the
  D29(a) log check is accepted. C25 closes when a correction is
  validated, or when you accept it as a documented limitation.
- **The decision is yours.** The D29 options, and the plan to validate
  them, are in `D29_DESIGN.md`.

## 11. F3 (new): baked light-group constants outlive the build cache

While checking what C25's stale cache flags would mean for Fuzion, I
found a Fuzion defect that does not depend on C25. I am reporting it as
**F3**.

### 11.1 The defect

- **Where the sets live:**
  - Each Shader Info node whose groups leave out a light gets its light
    and shadow sets written into the fragment shader as `ivec4`
    constants (`nodes/shader_info.py`).
  - The sets come from the export's canonical mapping: the sorted names
    of the exported lights' groups (D26).
  - The lights' own sets go into the scene data, which every export
    rewrites.
- **When Armory rewrites a shader:**
  - Only when the material's `arm_cached` flag is clear, or the file is
    missing (`make_shader.py` `write_shader`).
  - The flag is cleared by:
    - a change of the material's signature (node types, links,
      unlinked socket values, image paths, and patches 0013 and 0015's
      suffixes);
    - Armory's depsgraph handler, seeing the material updated;
    - Clean.
  - The canonical mapping is in none of these.
- **The result:** in an incremental build, a change that moves the
  mapping can leave a material testing old bit positions against
  lights that already use new ones. Its light-group lighting is then
  wrong: lights included or left out wrongly. For example:
  - a group name added, removed or renamed on an exported light;
  - a light deleted, or moved into or out of an exported scene.

### 11.2 Reproduction

- **Tool:** `tools/investigations/f3_group_cache.py`.
  - It loads the harness's helpers without running the harness.
  - It builds the gate 2b `infogroups` scene with the Shader Info and
    light-group stand-ins.
  - It exports with the gate 2b SDK copy into one build folder, five
    times.
  - At the exporter's entry it sets the grouped materials' flags to what
    an interactive session leaves. This is the method of the accepted
    D18 Toon cache check.
- **Runs:** Blender 4.4.0 and 4.5.17 gave identical results.
- **Correction (S2b, §13.6):** the flags at entry were *forced* here.
  Armory's own export clears every material's flag before writing, so
  on stock Blender F3 was not reproduced through Play or Build. The
  mechanism below stands; the path that reaches it is not shown.

| Step | Mapping | Flags at entry | Shaders written | Constants match the mapping |
|---|---|---|---:|---:|
| fresh | 81 names | as left (clear) | 21 of 21 | 21 of 21 |
| again_cached | unchanged | set | 0 of 21 (cache used) | 21 of 21 |
| shift_cached | one name added to one light; every named bit moves up one | set | 0 of 21 | **3 of 21** (18 stale) |
| shift_cleared | the same | clear | 21 of 21 | 21 of 21 |
| unshift_cached | the name removed again | set | 0 of 21 | **3 of 21** (18 stale) |

- **The 3 that match** use only the default group, whose bit (127) never
  moves.
- **Signatures:** unchanged in every step.
- **An example:** in `shift_cached`, `S2R_GrpNamedCast_Mat`'s shader
  still tests bit 31, while the light it should take (`GrpPoint`) is
  exported on bit 32.

### 11.3 Status, scope and workaround

- **Confirmed** with the stand-ins and Armory's real exporter, on both
  Blender versions, **with the flags forced** at the exporter's entry.
  Through Armory's own export on stock Blender it did **not** occur
  (§13.6). On Goo Engine itself it is still **inconclusive**; S2b
  (`WINDOWS_H11_DIAG.md` §3b.5) runs the same test there.
- **Your decision (16 December 2026):** F3 is recorded as an open
  Fuzion defect, and gate 2c stays blocked until an F3 correction is
  separately approved and validated. No fix is authorised.
- **Not caught by the acceptance runs:** every acceptance run exported
  into a new folder. Every accepted gate 2b result is a fresh export, so
  none of them changes.
- **Interplay with C25:** Goo's resync tags every material on a light
  edit, so whether the next build rewrites the shaders depends on C25:
  - If Armory's handler sees those materials (D29 option b1 would make
    sure it does), the flags clear and the shaders are rewritten.
  - In the C25 loop they may stay set.
  - No option covers the cases with no Material or Light update, such as
    deleting a light or changing which scenes are exported.
  - So F3 needs its own fix (`D29_DESIGN.md` §4).
- **Workaround until it is fixed:** after changing light groups, or
  which lights are exported, use Armory's **Clean**. It deletes the
  build folder and clears every material's flag (`make.py` `clean`).
- **Scope:** only Goo Engine projects with named light groups and
  Shader Info nodes. Goo-free projects are not affected: their mapping
  never changes. The same applies to Self Shadows (gate 2c) when it
  uses the shadow sets.

## 12. Gaps that remain

*S2b closed gaps 1, 2, 3 and 6 on Goo, and gap 4 for the normal
export path (§14). Live patching is a new gap (§14.7). Gaps 5 and 8
are S3's. Gap 7 is S0b's: its excerpts are read (§15). The headers are
classified as incomplete end-of-file traceback headers, cause unknown,
and recorded as their own category (§6.8).*

*(Updated 17 December 2026: the headers' current tracking label is in
§15.6, and D-12's identification question is closed (§15.11). They stay
their own category.)*

| # | Gap | Why it matters | Proposed step |
|---|---|---|---|
| 1 | P5a and P5b untested on Goo (G4 and G5 never ran a handler) | D29 b1 rests on P5a | S2b: G4 and G5 with material, light, evaluate, mesh-and-material and real group changes, in both scenes |
| 2 | Goo cases had no initial sync | Baseline rows are hard to read | S2b: one Goo sync before every change |
| 3 | No real light-group edit tested | Group edits are where Fuzion users work | S2b: Goo's operator path (add, name, set the index, resync), a rename, and a group on a light |
| 4 | Stale cache never followed into a real incremental build on Goo (E5 end to end; F3 on Goo) | Shows whether users see old shaders or meshes | S2b: two exports in one Goo session with both handlers. Cases: a node-setting edit invisible to the signature (a Math node's operation), a mesh-and-material edit, and F3's shift |
| 5 | Which parity outcome the UI produces | Decides whether users meet stale flags or over-invalidation | S3 (interactive, isolated profile) |
| 6 | Cost with scene size | Goo rewrites every owner at each of about 332 levels | S2b: G2 on scenes with 5, 50 and 500 owners |
| 7 | The 9 phases' tracebacks outside handlers | S4 cannot fail on unknowns until they are classified | S0b (read only) |
| 8 | Goo's viewport between an edit and the next sync | Goo-side effect of the zeroed bits | S3: observation only |

## 13. S2b on Linux: the tools checked, and what the stand-in shows

**Authorised:** 16 December 2026, as diagnostics only (`D29_DESIGN.md`
§5). Nothing was fixed. Nothing under `engine/`, `sdk/`, `tools/tests/`
or `tools/baseline/` changed.

**What this section is:**

- **A check of the tools:** stock Blender 4.4.0 and 4.5.17, with the
  stand-in for Goo's handler (`--standin-for-goo`) and Armory's real
  handler and exporter.
- **What it is not:** evidence about Goo Engine. As for S1, every result
  here holds **for the stand-in only**. Goo's own handler runs only in
  the Windows steps (`WINDOWS_H11_DIAG.md` §3b).
- **Two findings are not about Goo** (§13.6 and §13.7). They come from
  Armory's own exporter, and they hold with Goo's handler absent.

### 13.1 What ran

| Set | Tool | SDK | Cases |
|---|---|---|---:|
| `s2b` | `h11_handler_loop.py` | gate 2b copy, and the stock copy | 34 each |
| `s2b-sweep` | `h11_handler_loop.py` | stock | 3 × 20 limits (990–1009) |
| `s2b-scale` | `h11_handler_loop.py` | gate 2b | 9 |
| `inc` | `h11_incremental_export.py` (new) | stock, and gate 2b | 17 each |
| `inc-f3` | `h11_incremental_export.py` | gate 2b | 12 |
| `inc-sweep` | `h11_incremental_export.py` | gate 2b | 3 × 20 limits |

- **Versions:** each set ran on Blender 4.4.0 and 4.5.17. The tool
  versions are those of this commit.
- **The SDK copies:** unchanged after every case of every set (their
  fingerprints).
- **Between the versions:** every recorded outcome is the same, apart
  from times, memory and one detail. In the even-limit sweep cases, one
  of the two lost exceptions is a `MemoryError` on 4.4 and a
  `RecursionError` on 4.5.
- **Between the SDKs:** `s2b` and `inc` give the same outcomes with the
  stock and the gate 2b copy.
- **The new tool, step 4:**
  - In one process, it builds a disposable scene, saves it in the case
    folder, and turns the build cache on and world probes off.
  - It syncs once, exports (export 1), edits, and exports into the same
    folder (export 2). Then it runs Armory's Clean and exports again
    (export 3, the fresh build).
  - It records:
    - the cache flags at each step, including at the entry of
      `export_scene`;
    - the files each export rewrote;
    - the files export 2 got wrong (stale), decoded and kept;
    - each mesh object's exported size against its geometry;
    - for F3, each grouped shader's constants against the mapping;
    - the handler errors printed in each step.
  - Its export goes through `make.export_data`, the function Armory's
    Play and Build call.

### 13.2 Real light-group edits (step 2)

- **The operator path:** add a group, name it, set its index (which
  syncs), then sync again. It starts updates.
  - With the stand-in alone: one call (nesting 1).
  - With Armory's handler after it: 331 levels.
- **A rename through the name field** (Goo's `viz_name` setter, which
  renames the group on every owner) starts **no update at all**: 0
  calls, with or without Armory.
  - **Why:** in stock Blender 4.4 and 4.5, Python writes to Python-
    defined properties tag nothing. Adding to a collection, setting a
    name, a get/set property or a flag produced no update. Only a
    property with an update callback (the group index) ran code.
  - **On Goo:** whether a rename alone updates anything is to be shown.
    If it does not, Goo's stored bits keep the old numbering until its
    next sync. That does not reach Fuzion's export, which builds the
    mapping from the names (D26).

### 13.3 G4 and G5 with real changes (step 3)

**G4** (Armory reading the depsgraph Blender passes, option (b1) in the
tool, not a fix). For every change in both scenes, and at every limit
from 990 to 1009:

- nesting 1, no errors, no wrong stored values;
- the edited data flagged.

The over-invalidation D29 predicted shows:

- **One material edited:** all three materials are flagged. The
  stand-in rewrites every owner, and Blender lists those IDs in the
  depsgraph it passes.
- **A mesh-only edit:** no material is flagged.

**G5** (a re-entry guard):

- nesting 2, no errors;
- the edited data **not** flagged, as in S1.

**G2 under real group edits:**

- The same loop as for a material edit.
- The sweep shows the same split as S1 and S2:
  - even limits: 3 errors, 2 lost, flags not reset;
  - odd limits: 2 errors, none lost, all flags reset.
- One stored value is wrong at every limit.

### 13.4 Headroom (step 6)

- **Free stack levels at the change:** 995 at the default limit of
  1000. In the sweep, the limit minus 5 at every limit.
- **What this means:** the tools start every change five levels deep.
  The parity of the limit is therefore the parity of the free stack.
  Which parity the editor's own calls produce is S3's question.

### 13.5 Scene size (step 5)

Time per edit and peak memory, with the stand-in. Each owner is a
material on its own object; G2 is the C25 loop.

| Owners | G1 (stand-in alone) | G2 (C25 loop) | G4 ((b1) in the tool) |
|---:|---|---|---|
| 5 | 0.002 s, 239–245 MB | 0.070–0.079 s, 258–265 MB | 0.002 s, 257–264 MB |
| 50 | 0.003 s, 246–252 MB | 0.45–0.50 s, 265–271 MB | 0.004 s, 263–269 MB |
| 500 | 0.017 s, 313–318 MB | **5.2–5.4 s**, 335–341 MB | 0.037–0.039 s, 329–335 MB |

(Ranges: Blender 4.4.0 and 4.5.17.)

- **G2 grows linearly with the number of owners:** about 10 ms per owner
  for each edit. At each of its 332 levels, the stand-in rewrites every
  owner, as Goo's sync does. At every size it gives 332 levels, 3 errors
  and 2 lost messages.
- **Stored values:** at every size, one stored value is wrong: the owner
  whose write was interrupted.
- **G4** stays about 140 times faster than G2 at 500 owners.
- **On Goo:** whether its handler costs the same is for §3b.6.
- **A correction to an earlier run here:** a first run reported 73 of
  502 values wrong at 500 owners. That was the stand-in clamping its own
  colours, now fixed.

### 13.6 Finding: Armory's own export clears every material's cache flag

This finding is about Armory alone. It does not need Goo, the stand-in
or C25.

- **The mechanism** (`make.py` `export_data`, the function Play and
  Build call):
  - Every export links a temporary collection, `export_coll`, to the
    scene, unconditionally. Then it calls
    `bpy.context.evaluated_depsgraph_get()`.
  - That evaluation runs the `depsgraph_update_post` handlers. Its update
    list holds every object and every material, plus the scene and its
    collections. A probe during this work recorded the list; the
    committed tool records the result, the flags at `export_scene`'s
    entry.
  - Armory's own handler then clears each material's `arm_cached`.
  - It is not skipped: `state.proc_build` is set only when the compiler
    starts, after the export, so it is `None` here in Play and Build as
    well.
- **Measured:** the material flags at the entry of `export_scene` are
  0 of 3 (plain scene) and 0 of 23 (F3 scene) in every case:
  - every handler arrangement, the natural one, (b1) in the tool, and
    Armory alone;
  - every edit;
  - every limit from 990 to 1009;
  - both Blender versions.
- **Meshes are different:** their flags survive that evaluation when
  nothing else cleared them. With Armory alone and with G4, 3 of 3 were
  still set, or 2 of 3 after an edit flagged one, and unchanged meshes
  were not rewritten. In the natural arrangement with the stand-in they
  were cleared, 0 of 3.
- **Consequences, on stock Blender:**
  - **Materials:** through Armory's export, every material's shaders are
    written again at every export. On these scenes, a material can never
    come out stale, whatever happened before the export.
  - **C25's stale material flags (E5)** therefore do not reach a build
    through this path.
  - **F3 does not occur through this path.** In `inc-f3`, Goo's
    operator path, a rename and a Python add each moved the mapping, and
    export 2 wrote 21 of 21 grouped shaders with the new mapping's
    constants. That held in every arrangement, at every limit, and on
    both versions.
  - **Correction to §11.2:** the F3 reproduction set the flags at the
    exporter's entry, as "what an interactive session leaves". Armory's
    own export does not leave that state. The mechanism of §11.1 is
    right, and a material whose flag is set when `export_scene` starts
    keeps stale constants. But no path through Play or Build was found
    that leaves such a flag set.
- **Still open, on Goo:** in the C25 loop at the export's own
  evaluation, could the innermost failure land so that Armory's
  handler, at the outer level, no longer clears the flags? With the
  stand-in it does not, at any of the 20 limits. `inc-f3` and
  `inc-sweep` on Windows answer this for Goo. *Answered: no, on Goo
  either (§14.4).*

### 13.7 Finding: object sizes lag one export behind mesh edits (candidate C26)

This is also stock Armory, independent of Goo, C25 and Fuzion.

- **Measured:**
  - A vertex edit raises one quad's height from 0 to 0.5.
  - Export 2 writes the new mesh file, but its scene file still gives
    that object `dimensions[2] = 0.0`. Export 3 gives 0.5.
  - It is the only stale data in every `inc` case.
  - It happens in every arrangement, both versions and both SDKs.
  - It happens also when Armory's Clean runs between the edit and
    export 2 (the `*_clean2` cases). So it is not a cache effect.
- **The cause** (`exporter.py`):
  - When an object is exported, its `dimensions` are copied from
    `Mesh.arm_aabb` (lines 1008–1011).
  - `arm_aabb` is recomputed only when the mesh itself is exported
    (`calc_aabb`, line 1940; `exporter_opt.py:208`). Meshes are exported
    after all objects (line 2606).
  - The object's export computes `arm_aabb` only when it is all zeros,
    as on the first export. Clean does not reset it.
- **What uses the value in the game:**
  - Iron's `Transform.computeDim` scales it into `transform.dim`
    (`Transform.hx:259`). Its length is the radius used for frustum
    culling (`computeRadius`; `MeshObject`).
  - Bullet's `RigidBody` sizes its box, sphere, capsule, cylinder and
    cone shapes from `transform.dim` (`RigidBody.hx:177–205`).
- **Effect:** after a mesh edit that changes its bounds, the next Play
  uses the old bounds. An object that grew can be culled while partly
  on screen, and its rigid-body shape has the old size. The Play after
  that is right.
- **Status:** a candidate stock defect, **C26**. It is measured in the
  exported data only, not yet in Krom. No fix is proposed or
  authorised.
- **Scope:** fresh exports, and so every acceptance run, are not
  affected: the first export computes the bounds.
- **Relevance to AV TEST:** rigid bodies and animated meshes make it
  relevant there. Its checks stay deferred.

### 13.8 What this changes, and what it does not

- **C25** (approved, open): unchanged in cause. Its consequence for
  builds is smaller than §10 assumed:
  - **Materials:** the export clears their flags anyway.
  - **Meshes:** no stale mesh file came out in any case.
  - **What remains:** handler errors on every edit and every export,
    lost messages, briefly wrong stored values (E4), and the cost
    (§13.5).
  - **On Goo:** to be confirmed on Windows.
- **F3** stays **open** and gate 2c stays **blocked**, as you decided.
  - **Corrected record:** the mechanism is confirmed with forced flags.
    It was not reproduced through Armory's own export on stock Blender.
    On Goo it is inconclusive until §3b.
  - **After the Windows run:** if Goo also clears the flags at export,
    F3 is latent, with no known path to a wrong build. Its fix would then
    guard a path Armory does not use today. I will propose how to
    weigh that with the Windows results. Your decision is not changed
    here.
- **D29:**
  - **The case for (b1):** it now rests less on build correctness and
    more on the errors, E4 and the cost.
  - **Its over-invalidation** (§13.3) has no practical cost for
    materials, since the export rewrites them all anyway.
  - **The recommendation:** waits for the Windows S2b run.
- **H6** (harness, Linux and macOS only):
  - `f3_group_cache.py` registers Armory through the harness, so H6
    applies to it on Linux. In this session it changed nothing: the SDK
    fingerprint was unchanged.
  - The new incremental tool registers in the safe order.
  - The harness is unchanged: `tools/baseline/` is outside S2b.

## 14. S2b on Windows: your run, reviewed (16 December 2026)

**What this section is:** my independent review of `h11-s2b.zip`, run
on your Goo Engine 4.4.3 (build `7a0e01b766a9`) from `main` at
`58f8bbe`, PowerShell 7.7.1. It is checked against your review,
`H11_S2b_Windows_Evidence_Review.md`. Goo's real handler ran in every
Goo case, so these results are about Goo, not the stand-in. Nothing
was fixed. Decisions are in `H11_S2B_DECISION_MEMO.md`.

### 14.1 The package

- **The file:** SHA-256 `773730537f3ddd40…68651b5`, the value your review
  gives. Its CRCs are good.
- **Contents:** 831 files. All 256 JSON files parse. There are 72
  `.arm` files (36 kept pairs).
- **Cases:** 246 in 10 sets, every one with exit code 0 and no crash
  log.
- **SDK copies:** unchanged in every set, and no set stopped early.
- **Tools:** the manifest's four SHA-256 values are those of the files at
  `58f8bbe` with Windows (CRLF) line ends. The checkout reported no
  local changes.
- **Privacy:** paths are written with `%USERPROFILE%`. A scan for
  `C:\Users\`, `/Users/` and mail addresses found nothing.
- **Agreement:** every count in your §1 agrees with mine.

### 14.2 C25 on Goo, with the sync baseline and real group edits

Both SDK copies gave the same outcome in every column except time and
memory.

| Arrangement | Changes | Nesting | Errors (header only) | `lost sys.stderr` | Stored values | Edited data flagged |
|---|---|---:|---|---:|---|---|
| G2 (Goo, then Armory) | material, light, evaluate, mesh and material, both scenes; Goo's operator on a material and on a light | 331–332 | 5 (2) | 2 | 1 of 5 owners fully zeroed (`H11_Mat_A`, default bit included); a render repairs it | no |
| G2 | mesh only | 1 | 0 | 0 | correct | yes |
| G2, G4, G1 | rename through Goo's name field | 0 calls | 0 | 0 | see §14.5 | no update to flag |
| G3 (Armory, then Goo) | material; operator | 1 | 0 | 0 | correct | yes |

**The two parity patterns:**

- **They follow the free stack, not the limit itself.** The 20 raw G2
  cases at limits 990–1009 alternate:

  | Free stack at the change | Errors (header only) | Lost | Zeroed owner | Cache flags |
  |---|---|---:|---|---|
  | odd (even limits) | 5 (2) | 2 | `H11_Mat_A` | none reset |
  | even (odd limits) | 2 (0) | 1 | `H11_Light_Key` | all reset, edited and unedited |

- **S2's sweep showed the same two patterns on the opposite limits**
  (§10.3). The S2b tool records the free stack and starts 5 levels deep.
  S2's tool started at a different depth, which it did not record. So
  both runs fit one rule, by the parity of the free stack. Which parity
  the editor's own calls give is still S3's question.
- **Goo against the stand-in:** the pattern is the same, but the counts
  differ. The stand-in gave 3 errors (none header-only) where Goo gives
  5 (2), and 0 lost where Goo gives 1.

**Cost** (`s2b-scale`, one run per size; one material per object). The
time covers the edit and every handler it starts, Goo's own sync
included:

| Owners | G1 Goo alone | G2 C25 loop | G4 (b1) in the tool | G4 minus G1 |
|---:|---:|---:|---:|---:|
| 5 | 1.5 ms | 53.9 ms | 2.9 ms | 1.4 ms |
| 50 | 2.1 ms | 296.7 ms | 3.2 ms | 1.1 ms |
| 500 | 10.8 ms | 3345.5 ms | 21.2 ms | 10.4 ms |

- **Peak memory:** at most 539 MB, far below the 8 GB cap.
- **Wrong values:** one at every size in G2, none in G4.
- **How G2 grows:** linearly, about 6.7 ms per owner per edit on your
  machine. The stand-in on Linux gave about 10 ms.

### 14.3 G4 and G5 on Goo (gap 1 closed)

**G4:** Armory's handler reading the depsgraph Blender passes, option
(b1) in the tool. Every change that starts an update gave nesting 1,
no errors, no wrong stored values, and the edited data flagged. That
holds:

- in both scenes and with both SDK copies;
- for material, light, evaluate, mesh, mesh and material, Goo's
  operator on a material and on a light;
- at every limit from 990 to 1009, in 40 raw cases.

**Over-invalidation**, as predicted:

- **A material or light edit:** every material is flagged (3 of 3, and
  500 of 500 at the largest size). Goo rewrites every owner, and Blender
  lists them all in the depsgraph it passes.
- **Meshes:** a material edit flags one mesh, exactly as with Armory
  alone (G0). That is Armory's own behaviour, not over-invalidation.

**G5** (a re-entry guard): nesting 2 and no errors, but the edited data
is not flagged in any of its 3 cases. It is not an equivalent remedy.

### 14.4 Incremental builds on Goo (gap 4 closed for the normal path)

The `inc`, `inc-f3` and `inc-sweep` sets, plus `inc-check`: 107 cases.

- **Material flags when export 2 starts: 0 in all 107.**
  - That holds in every arrangement (natural, (b1) in the tool, Armory
    alone), for every edit, at every limit, and with both SDK copies.
  - So on Goo too, Armory's own export clears every material's flag
    before writing (§13.6). Its export evaluates the scene with a
    temporary collection linked, so every material is listed as updated.
  - **The answer to §13.6's open question is no:** at no limit did the
    loop leave Armory's handler unable to clear the flags.
- **Mesh flags when export 2 starts:**
  - In the natural arrangement: 0, so every mesh is rewritten too
    (15 files written, against 12–13 with (b1) or Armory alone).
  - With (b1) or Armory alone: unedited meshes keep their flags.
- **Stale output:**
  - The only stale data anywhere is C26: `Scene.arm`
    `/objects[H11_Obj_A]/dimensions[2]` 0.0 → 0.5, in all 36 cases
    with a mesh edit (8 + 8 + 20).
  - That includes the cases with Clean before export 2.
  - Each kept pair is 2,867 bytes and differs in one byte, from
    `00 00 00 00` to `00 00 00 3F`, which is 0.5 as a float.
- **F3:** 0 of 21 stale constants in all 32 F3 cases.
  - The F3 edits were Goo's operator, a rename and a Python add.
  - The cases cover every arrangement, plus 20 limits of the operator
    case.
  - Each edit changes 19 files, and export 2 rewrote 79.
- **Handler errors in the natural arrangement:**
  - At the default limit: setup 7, each export 2, and 5 for an edit that
    starts the loop.
  - In the sweep, the exports' count and the edit's count swap between
    2 and 5 from one limit to the next. The export's own evaluation and
    the edit run at depths that differ by one.
- **Arrangements without Goo's handler still log 2 (F3 scene: 9)
  errors during setup.** That is C25 itself while the scene is built and
  Armory is registered, before the tool removes Goo's handler
  (`handlers_after_registration` lists both). The flags were clear when
  export 1 started, so it does not affect the comparison.

### 14.5 Renaming a group (gap 3, last part)

- **A rename through Goo's name field starts no update on Goo** (0
  calls in G1, G2 and G4, both SDKs), as on stock Blender (§13.2).
- **What it leaves behind in G1:** in G1 the stored bits keep the old
  numbering. All 5 owners differ from what a sync would now give, and a
  render repairs them.
  - The difference is a consistent swap of bits 0 and 1. The materials
    and the key light share one bit before and after.
  - So which lights reach which materials does not change. The tool's
    "Stored values wrong 5/5" overstates it.
- **In G2 and G4 the same rename gave 0 of 5.**
- **Hypothesis, not tested:**
  - Goo numbers the groups in Python `set` order
    (`goo_engine_light_groups.py`, `sync_light_groups`). That order
    depends on string hashing, which changes between processes.
  - So whether a sync after a rename renumbers is a matter of chance.
    It depends on neither the handler arrangement nor the SDK.
  - This fits the three different numberings gate 2b saw across
    sessions.
- **Fuzion exports are unaffected:** they map groups by name (D26), and
  `inc-f3`'s rename cases were correct.

### 14.6 C26 on Goo

- **Confirmed** in the exported data on Goo Engine 4.4.3, with both
  SDK copies.
  - It is the same one-value lag as on stock Blender (§13.7): every
    arrangement, every limit, and with Clean before the export.
  - It is not caused by C25 or by Fuzion code.
- **Not shown:** an effect in the running game. Culling and rigid-body
  sizes are read from that value (`Transform.hx:259`,
  `RigidBody.hx:177–205`), but no Krom run has been made.
- **No workaround validated:**
  - Clean does not help: the `*_clean2` cases were stale.
  - The export after the stale one was right in every case, but there it
    always followed Clean. A plain second export without Clean has not
    been tested.

### 14.7 Paths S2b did not cover

**Live patching** (Armory's Play with live patch on):

- **How it re-exports:** after most operators it calls
  `ArmoryExporter.export_scene` directly (`live_patch.py`
  `patch_export`), not through `make.export_data`. So the step that
  clears every material's flag (§14.4) does not happen there.
- **F3 hypothesis:** this is the one path found on which a material's
  flag can still be set when a light-group change is exported. If so,
  F3's stale constants can reach a live-patched game.
- **C25 hypothesis:** Armory's handler calls the live-patch operator
  hook after its `evaluated_depsgraph_get()`. In the C25 loop, each of
  up to 331 outer levels can reach that hook after a single edit.
  Starting a build sets `state.proc_build`, which should make the later
  calls return early. Only a test can show how many partial exports are
  attempted first, at nearly exhausted stack depth.
- **Status:** both are hypotheses, and neither is tested.

**Other paths** (§11.1's examples, outside live patching):

- Deleting a light, or changing which scenes are exported, both go
  through `make.export_data`. By the mechanism of §14.4, the export would
  clear every material flag there as well.
- That is expected from the code, but not tested.

### 14.8 Effect on the evidence status

| Question | Before | After the Windows S2b run |
|---|---|---|
| Does (b1)'s mechanism stop the loop on Goo, with correct values and flags? | Inconclusive (G4 never ran in S2) | **Confirmed** for the diagnostic substitute, every update-starting change, every limit. The real patch is untested |
| Does C25 put stale shaders or meshes into a Play or Build? | Inconclusive | **Refuted on the normal path** (107 cases on Goo). Live patching untested (§14.7) |
| F3 through Play or Build on Goo | Inconclusive | **Not reproduced** (32 cases). The mechanism stands (forced flags, §11.2). Live patching untested |
| C26 in exported data, on Goo | Candidate (Linux) | **Confirmed**. Effect in the game untested |
| Later errors visible after an episode | Confirmed (S2) | Confirmed again in all 246 cases (`Later error printed: yes / yes`) |
| Which parity the editor gives | Inconclusive | Inconclusive (S3) |

## 15. S0b: the tracebacks outside handlers (D-6, 16 December 2026)

**Classification (your instruction, 16 December 2026):** incomplete
end-of-file traceback headers, **cause unknown**.

*(Updated 17 December 2026: this classification is kept as the record of
16 December. The current tracking label is in §15.6, and D-12's
identification question is closed (§15.11).)*

- They are not 27 confirmed defects.
- They are not attributed to C25, nor to C23.
- They are not dismissed as harmless.
- They are recorded separately from complete exceptions and from C25's
  handler errors (§6.8).

Nothing was run for this section. It reads your excerpts, your check of
them, the archived S0 scan data and the code.

### 15.1 What was checked

- **Your excerpts:** `test-results/h11-s0b-windows/`, archived
  unchanged.
  - 27 entries from `C:\Fuzion\TestResults-si-2b-r2`.
  - Nine phases, each under the Fuzion, previous and stock SDK copies.
- **Your check against the original logs:**
  - 27 matching `Traceback (most recent call last):` lines;
  - all 27 are the last line of their log, with 0 lines after them;
  - 0 logs missing or mismatched.
- **The file itself agrees:**
  - Each excerpt's line range ends at the header's own line. S0b's
    block stops there only when the header is the log's last line.
  - In all 27, the line before the header is the harness's
    `[fuzion-baseline] report: …` line.
- **The archived S0 scan** (`test-results/h11-s2-windows/s0/`) gives the
  pattern across all 22 results folders. Only the 27 above have been
  read as text.

### 15.2 Observations supported by the evidence

| # | Observation | Evidence | Status |
|---|---|---|---|
| T-O1 | Each of the 27 is the single line `Traceback (most recent call last):`. It has no frame, no exception type and no message, and it is the last line of its log | Your check; the excerpt ranges | **Confirmed** |
| T-O2 | In each of the 27, the line before it is the harness's `report:` line. The harness prints that line after writing the phase's `report.json` | Excerpts; `fuzion_baseline.py` `main()` | **Confirmed** |
| T-O3 | Exactly one per log, in nine phases only: `identity_transparent` (forward, deferred), `lit_s2r_orthoenv` and `lit_s2r_orthoenvoff` (forward, deferred), `lit_s2r_orthofilltransparent` (forward, deferred) and `lit_s2r_infoenv_forward` | S0 data | **Confirmed** by the scan |
| T-O4 | Those nine phases ran 149 times across 7 results folders, under all three SDK copies. All 149 runs have one. No other phase has one, in 1,305 stock, 1,305 Fuzion and 545 previous-SDK export logs. No Goo-render log has one (0 of 656) | S0 data: `si-2b-r2` 27, `si-2b` 27, `si-2a-r2` 26, `si-2a` 26, `c20-0016b` 17, `c20-0016` 13, `toon` 13 | **Confirmed** by the scan. *(Updated 17 December 2026: Stage 0 has now read the end of all 149 logs. Each header is the last line of its log and the only line after `report:`, as in the 27 (§15.8).)* |
| T-O5 | The nine phases have an environment-image World (`orthoenv`, `orthoenvoff`, `infoenv`), or Film > Transparent with Armory's probes (`identity_transparent`, `orthofilltransparent`). The phases with a Nishita sky World (`lit_s2r_orthosky`, `perf_world_*_sky`) and every plain-colour World have none | Phase settings; S0 data | **Confirmed** as a pattern. Which setting matters is not established |
| T-O6 | On Linux, with stock Blender 4.4.0 and 4.5.17 and the same harness, the same nine phases end with the `report:` line and have no such header. Their only traceback is H6's complete one, at line 2. *(Corrected 16 December 2026: both suites ran with World probes off, `--skip-world-probes`, so Armory's World-probe export did not run there at all. One local Linux run with World probes on, made on 14 December 2026 for C23 (archived 17 December 2026 as set `c23-probes` in `test-results/h11-d12-linux-logs/`), covered the four transparent phases under the stock and Fuzion SDKs: all eight logs end with the `report:` line, without a header. The environment-image phases have not run on Linux with World probes on.)* | The last Linux suite logs, read here (54 logs); their reports; the C23 run (now archived) | **Confirmed** for those runs. They cannot separate Windows, Goo Engine and World probes on (`H11_D12_DIAGNOSTIC_PLAN.md` §2, R-8) |
| T-O7 | C25's handler errors are in every export log, these nine phases and all others alike. So the presence of C25 does not set these nine apart. That is neither an attribution nor an exclusion | S0 data (§10.6) | **Confirmed** |
| T-O8 | C23's missing radiance file shows in 2 of the 9 phases (`identity_transparent`), as a harness check line (`FAIL exported data complete`), not as a Python exception. The other seven do not have it | Excerpts | **Confirmed** |
| T-O9 | In all 27, the checks before the header ran and reported: OK, or the expected stock and C23 failures. The seven Fuzion phases among them that start Krom report `Krom quit by itself (exit code 0)` | Excerpts | **Confirmed** |

### 15.3 What the code shows (no run)

- **How a phase ends:** the harness prints the `report:` line, flushes
  standard output and standard error, then calls `os._exit(…)`
  (`tools/baseline/fuzion_baseline.py`, last lines).
  - `os._exit` stops the process at once. It does not wait for other
    threads or run Blender's shutdown. It does not let a traceback that
    is being printed finish.
- **Line order is not event order:** Blender's standard output and
  standard error go to the same log file, each with its own buffer, and
  the harness does not flush its prints as it goes (§6.7).
- **A line's place after `report:` does not show when it was written**
  (added 17 December 2026):
  - **Confirmed:** C25's handler pair sits after `report:` in 957 logs
    (T-O11).
  - **Inferred, from reading the harness and Blender's handler code:**
    nothing at that point runs a handler, so those lines were most
    likely produced earlier and reached the log later. Not observed.
  - **Hypothesis:** how a line could be held back and then released by
    the harness's final `sys.stderr.flush()`. R-11 proposes a mechanism
    from reading CPython 3.11's source. It has not been observed, on
    Goo or elsewhere.

  So when the headers were written is unknown
  (`H11_D12_DIAGNOSTIC_PLAN.md` R-3, R-4, R-11).
- **Exit codes are not recorded:** `run_tests.py` does not record
  Blender's exit code. Whether these processes ended through the
  harness's `os._exit` is not known.
  - Stage 0 found no `fatal` in any of the 2,257 reports, so the
    harness asked for 0 in every run (§15.8).

### 15.4 Hypotheses (not tested, not authorised)

| # | Hypothesis | What would test it |
|---|---|---|
| T-1 | An exception raised outside the script's main flow (another thread, or a callback Blender runs) was being printed when the harness's `os._exit` ended the process, so only its first line reached the log | Record Blender's exit code, and run one of the nine phases with a separate error log written as each line is printed. Both need tool changes, which are not authorised. *(Revised 17 December 2026: D-12's variant R records every thread's stack at the exit, and variant U shows whether the line is still written at the end.)* |
| T-2 | The traceback's own printing failed after its first line, and that second failure was lost. The shape is like the header-only errors in C25's episodes, but these lines are outside any handler block | The same separate error log. *(Revised 17 December 2026: after the timing correction, a failure at the end falls under T-1's test, and a failure earlier is T-2b.)* |
| T-2b *(added 17 December 2026; a special case of T-2)* | The print ran and failed earlier in the process. Its first line stayed in Python's standard-error buffer, and the harness's final `sys.stderr.flush()` released it after `report:`. C25's handler pair also reaches 957 logs after `report:`, although it was most likely produced earlier (inferred, §15.3); how is not known. R-11 proposes a mechanism from reading CPython 3.11's source, a hypothesis that has not been observed (`H11_D12_DIAGNOSTIC_PLAN.md` R-11) | D-12's variant U, a standard error designed to hold nothing back. If the header still follows `report:` there, T-2b is rejected for that phase, provided U behaves as designed. If it moves mid-log, that supports T-2b (plan §4) |
| T-3 | Something in Armory's export of these Worlds (an environment image, or Film > Transparent with probes) leaves work that raises at the end, on Windows or under Goo Engine. The absence in the sky-World phases narrows this; it identifies nothing. *(Corrected 16 December 2026: this row also cited the absence on Linux, where the suites ran with World probes off; see T-O6.)* *(17 December 2026: "at the end" rested on the withdrawn timing reading. Rewording it to "raises the exception whose traceback is lost" is proposed as D-12e, not decided. Until then this wording stands.)* | One of the nine phases with a plain-colour World, on Windows, as a control. D-12 proposes matched pairs from existing phases (`H11_D12_DIAGNOSTIC_PLAN.md` §4), and recovering the exception's frames through variant U |

- These hypotheses can overlap, and none is confirmed.
- **Stage 0 (§15.8) leaves all four Inconclusive.** It was read only and
  was not designed to rate them.
- Any test needs your authorisation, and so does any change to the
  harness or the scanner.

### 15.5 What it means

- **Accepted results:** none changes.
  - The headers show that in each of these processes an exception
    started to print and its text was lost.
  - What raised it, and whether it affected anything, is unknown.
  - A missing traceback is not evidence that no error occurred (E3).
- **The log check (a):** it must record these headers as their own
  category, apart from complete exceptions and from C25. That design is
  in §6.8 and `D29_DESIGN.md` §7.2, approved as text with the reviewed
  set (D-9, D-10 option (3), 16 December 2026). It is not built.
- **§10.6:** this supersedes its note that the headers were not
  attributed "until their text is read". The text has been read, and the
  header is all there is.
- **§12, gap 7:** classified. Its cause is still open.

### 15.6 Tracking (D-11, approved 16 December 2026)

**Your decision:** the headers are tracked under H11 as a separately
counted investigation item, not as a new defect.

**What this record keeps:**

- **Classification:** incomplete end-of-file traceback headers, cause
  unknown. Not 27 confirmed defects, not attributed to C25 or C23, and
  not dismissed as harmless.
- **Tracking label (your decision, 17 December 2026):** "149 incomplete
  end-of-log traceback headers, structurally linked by log ordering and
  counts to earlier `depsgraph_update_post[0]` exception-print failures.
  The buffering/release mechanism remains inferred, not experimentally
  demonstrated."
  - *(Updated 17 December 2026: the classification above is D-11's
    wording of 16 December 2026, kept as the record. The label is the
    current wording, after Stages 0b and 0c, §15.9 and §15.10.)*
  - The link is by line order and counts, and no traceback frames were
    recovered. It does not attribute the headers to C25, from which they
    stay counted separately.
- **Mid-log headers, recorded separately (17 December 2026):** Stage 0c
  found 2,937 further incomplete headers of the same linked form in the
  middle of logs: in 1,377 of the 2,257 logs (A 645, B 621, C 111), in
  82 of the 145 phases and all seven folders, at most seven in one log
  (§15.10). They are reported separately from the 149 and are not part
  of D-11's count.
- **The verified entries:** 27, one per log, each checked by you against
  its original log (§15.1). They come from nine phases:
  - `identity_transparent` (forward, deferred);
  - `lit_s2r_orthoenv` and `lit_s2r_orthoenvoff` (forward, deferred);
  - `lit_s2r_orthofilltransparent` (forward, deferred);
  - `lit_s2r_infoenv_forward`.
- **Scope:**
  - **Platform:** Windows, with Goo Engine 4.4.3.
  - **Verified results:** `C:\Fuzion\TestResults-si-2b-r2`.
  - **SDK configurations:** the Fuzion SDK (`FuzionSDK-si-2b`), the
    previous SDK (`FuzionSDK-si-2a-r2`) and the stock SDK copy.
  - **Counted but not read:** the S0 scan counts the same pattern in
    122 further runs, in six earlier results folders with their own
    SDKs (T-O4). Those were counted only; their text was not read.
  - **Read by Stage 0 (D-12a, 17 December 2026):** the ends of all
    149 logs, in seven folders. All 149 have the same shape as the 27:
    a lone header, the last line, the only line after `report:`
    (§15.8). The 27 verified entries and the nine phases are
    unchanged.
- **Distinct from C25:** C25's handler errors are in every export log,
  these nine phases and all others alike (T-O7). The headers are
  counted apart from them.
- **Distinct from C23:** C23 shows in 2 of the 9 phases
  (`identity_transparent`), as a harness check line, not as a Python
  exception (T-O8).
- **Hypotheses (§15.4), none tested:**
  - **T-1:** an exception is cut off by the harness's `os._exit`.
  - **T-2:** printing the traceback fails after its first line.
  - **T-2b (added 17 December 2026):** that print failed earlier, and
    its first line was held back in Python's standard-error buffer
    until the harness's final flush. How a line could be held back is
    itself a hypothesis (R-11).
  - **T-3:** Armory's export of certain World configurations raises an
    exception near the end of the process. (Rewording proposed as
    D-12e, not decided.)
  - *(Updated 17 December 2026: after Stages 0b and 0c all four, and
    R-11, stay formally inconclusive. Their bearing is in §15.10.)*
- **The log check:** the approved D-10 reviewed set is unchanged
  (§6.8). Every report lists them as "incomplete, cause unknown, tracked
  under H11".
  - *(Note, 17 December 2026: this approved report wording is not
    changed here. Whether D29(a) should use the new tracking label
    instead is for your decision when D29(a) is considered;
    `D29_DESIGN.md` records Stage 0c's design inputs.)*
- **Counted separately:** H11 records them as their own count, next to
  its C25 handler errors.
- **If H11 closes before their cause is known:** they move to a tracked
  item of their own then, by your decision.

### 15.7 D-12: the diagnostic plan (revised 17 December 2026)

`H11_D12_DIAGNOSTIC_PLAN.md` proposes how to tell the hypotheses apart.
Stage 0 (D-12a) is done and closed. **The rest is not authorised.**

*(Updated 17 December 2026: this section describes the plan as revised
after Stage 0 and is kept as written. Since then, Stage 0b (D-12f,
§15.9) and Stage 0c (D-12g, §15.10) have been authorised, run and
accepted, and D-12's identification question is closed (§15.11). D-12b
and D-12c are held in reserve; D-12d is not recommended now; D-12e is
still recommended and not decided. None of them is authorised.)*

**What reading shows, before any run** (its §2). R-3 to R-6 were
corrected on 17 December 2026, and R-9 to R-11 added:

- **R-1:** matched pairs exist among the archived phases. For example,
  `identity_transparent_forward` has the header in 14 of 14 runs, and
  `identity_sun_forward`, which differs only in Film > Transparent, in
  0 of 38. (Those are the 22-folder S0 scan's counts. In Stage 0's seven
  folders the sun control has 18 runs, 0 with the header.)
- **R-2:** in Armory 26.02's code, the affected phases are those whose
  World export skips the Cycles World render. Stage 0 confirms the
  correlation over all 2,257 logs.
- **R-3 (corrected):** a line after `report:` reached the log during the
  final flush or after it began. When it was *written* is unknown. A
  line written earlier could have been held back and released then; the
  mechanism is a hypothesis (R-11). *(The 16 December reading, "the
  header reached the log in the process's last steps", treated the time
  a line reached the log as the time it was written. It is withdrawn.)*
- **R-4 (corrected):** 957 logs end with C25's handler pair after
  `report:` (confirmed). Nothing at that point runs a handler, by the
  harness's and Blender's code, so those lines were most likely produced
  earlier and held back (inferred, not observed; how is a hypothesis,
  R-11). *(The 16 December conclusion that handlers run in the
  process's last steps is withdrawn.)*
- **R-5 (corrected):** a failed print's fallback (`lost sys.stderr`)
  goes to the C-level standard error at once, so it lands mid-log at the
  time of the failure. Its absence after the header is therefore
  neutral. *(The 16 December version took it as a sign the process
  ended first.)*
- **R-6 (corrected):** no thread or ignored-exception preamble was
  released with the header. That counts against those cases only if the
  header was written at the end.
- **R-7:** no `Error: script failed` line. No report has `fatal`, so the
  harness asked for exit code 0 in every run.
- **R-8:** the T-O6 correction above.
- **R-9:** Stage 0's results (§15.8).
- **R-10:** 858 local Linux logs, from stock bpy without Goo's script,
  all end at `report:`. Supporting evidence outside the seven Windows
  Stage 0 datasets, now archived with its provenance
  (`test-results/h11-d12-linux-logs/`).
- **R-11 (a hypothesis):** reading CPython 3.11's source suggests that a
  print failing at one particular call depth would hold its line in the
  buffer instead of losing it. Blender's `Error in …` line and the same
  error's traceback header would be one level apart, which would fit
  end B. Never observed, on Goo or elsewhere; Goo's Python could differ.
  Not evidence that T-2b happened, and not an attribution to C25. D-12's
  Linux self-test would first check it on stock CPython.

**What it proposes:**

- **Stage 0b:** read the middle of ten existing logs, read only, for the
  type of any exception whose print failed.
- **Stage A:** five phases through the unmodified harness: two affected,
  two type-B controls, one type-A control.
- **Stage B:** a setup script, loaded before the unchanged harness:
  - **R** records every thread's stack at the exit (2 runs);
  - **U** adds a standard error designed to hold nothing back (5 runs);
  - **H** records the exception hooks (4 runs), only if U leaves the
    source open.
- **Stage C:** optional, stock Blender for Windows.
- **Size:** 12 Goo Engine processes required, 16 with H.

**Decisions:** in its §11:

- D-12a: closed;
- D-12b and D-12c: revised;
- D-12d: optional;
- D-12e: T-3's rewording;
- D-12f: Stage 0b.

*(Updated 17 December 2026. Current state, in the plan's §11 and §12:
D-12a closed; D-12b and D-12c held in reserve; D-12d not recommended
now; D-12e still recommended, not decided; D-12f done and accepted;
D-12g, added as Stage 0c, done, accepted and complete.)*

### 15.8 D-12a, Stage 0 on Windows (closed 17 December 2026)

**What it was:** your read-only PowerShell inspection of existing files.
No Blender, Krom or exporter ran. **Decision:** D-12a, approved, and
closed by you on 17 December 2026.

- **Read:** seven results folders under `C:\Fuzion`:
  `TestResults-si-2b-r2`, `TestResults-si-2b`, `TestResults-si-2a-r2`,
  `TestResults-si-2a`, `TestResults-c20-0016b`, `TestResults-c20-0016`
  and `TestResults-toon`.
  - 2,257 export logs (Fuzion, previous and stock SDK sides);
  - their 2,257 `report.json` files.
- **Evidence:** `test-results/h11-d12-stage0-windows/`: your five CSV
  files, byte for byte, with SHA-256 values in its README.
- **Recounted here** from the CSV files on 17 December 2026; every count
  below agrees with your summary.

**Confirmed findings:**

| # | Finding | Status |
|---|---|---|
| T-O10 | 149 end-of-file headers in 2,257 logs. Each is the single line after `report:` and the log's last line. They come from the nine phases of T-O3. The 122 not read at D-11 have the same shape as the 27 | **Confirmed** |
| T-O11 | Every log ends in one of three ways: nothing after `report:` (A, 1,151), C25's pair `Error in …[0]:` then `[1]:` (B, 957), or the lone header (C, 149). The 2,063 lines after `report:` are those pairs (1,914 lines) and the 149 headers, nothing else | **Confirmed** |
| T-O12 | Each phase ends the same way in every run: none of the 425 phase and SDK combinations varies, and each has at least two runs. Only `gameplay_forward`, `gameplay_deferred` and `gameplay_binary` differ by SDK: A with the stock SDK, B with the Fuzion and previous SDKs | **Confirmed** |
| T-O13 | The Cycles World render's marker is absent in exactly the 149 C logs, and present in all 2,108 others. cmft ran in all 2,108 others, and in the 85 environment-image C logs, but not in the 64 Film > Transparent C logs | **Confirmed** as a correlation. A cause is not established |
| T-O14 | No report has `fatal`, so the harness asked for exit code 0 in every run. Blender's actual exit code was never recorded: the `returncode` fields in `report.json` belong to the compile, headless and run steps (your steps 7C to 7E) | **Confirmed** (expected code); observed code **unknown** |
| T-O15 | The fingerprints before and after are identical. `TestResults-si-2b-r2`'s also equals the one recorded at gate 2b's closure and in the S0 scan | **Confirmed** (aggregate fingerprints) |
| T-O16 | My 858 local Linux export logs (stock bpy 4.4.0 and 4.5.17, without Goo's script) all end at `report:`: no end B and no end C | **Confirmed** for those runs. **Supporting evidence outside the seven Windows Stage 0 datasets**, not part of D-12a. Archived with a manifest of per-log SHA-256 values and the runs' metadata in `test-results/h11-d12-linux-logs/`. 850 of the 858 had World probes off (T-O6) |

**What Stage 0 corrects:** T-O11's end B puts C25's handler lines after
`report:`, where nothing runs a handler. So a line's place after
`report:` cannot be taken as the time it was written (§15.3; inferred
from reading the code, the mechanism unobserved). The earlier reading of
the headers' timing is withdrawn (§15.7, R-3 and R-4).

**Hypotheses, none tested:**

| # | Status after Stage 0 | Why |
|---|---|---|
| T-1 | Inconclusive | The end-of-file position fits it, but no longer shows it (§15.3) |
| T-2 | Inconclusive | Untouched by reading |
| T-2b | Inconclusive (new, untested) | End B suggests that C25's lines are held back (inferred; the mechanism, R-11, is a hypothesis). Whether the header is held back is not known |
| T-3 | Inconclusive | The World-export correlation holds over all 2,257 logs (T-O13). It does not show that Armory raises |

**Unknowns:**

- when each header was written;
- which exception each belongs to, its type, frames and source;
- whether it is the same exception in all nine phases;
- Blender's exit code in any of the 2,257 runs;
- what is in the middle of the logs. Stage 0 recorded only their ends
  and two markers.

*(Updated 17 December 2026: Stages 0b and 0c have since read the middle
of the logs (§15.9, §15.10). By line order and counts, each header now
goes with a `MemoryError("couldn't create BPy_rna object")` dump printed
for handler `[0]`, the same form in all nine phases. When each header
was written, the exception's frames and where it was raised, and
Blender's exit codes remain unknown. The list above is kept as
written.)*

**Limitations:**

- **The fingerprints are aggregate:** file count, total bytes and newest
  write time, not hashes per file.
- **The commands are transcriptions, not an execution record.** You
  supplied them on 17 December 2026, assembled from your conversation
  with another assistant, in which they were issued and your console
  output posted. They are archived in
  `test-results/h11-d12-stage0-windows/commands/`: 19 used, 2
  superseded (the first count of traceback lines with its JSON parsing
  error, and a `ParserError`), with the errors as posted. Step 1's
  original text is unavailable. Step 8A's separate re-read of all 2,257
  logs confirms the 149 headers on the same lines, including the 27 R2
  rows built by the superseded step 4 (`commands/INDEX.md`).
- **The 149 are nine phases, not 149 independent cases:** each phase
  ends the same way in every run.
- **Unchanged:** the D-10 reviewed set, gate 2b's acceptance, C25, H11
  and F3 (all open), and the separate count under D-11.

### 15.9 D-12f, Stage 0b on Windows (accepted 17 December 2026)

**What it was:** your read-only PowerShell reading of ten export logs in
full, in five steps. No Blender, Krom or exporter ran. **Decision:**
D-12f, authorised by you on 17 December 2026 and accepted the same day.

- **Read:** the stock and Fuzion SDK export logs of five phases, from
  `C:\Fuzion\TestResults-si-2b-r2`:
  - `identity_transparent_forward` and `lit_s2r_orthoenv_forward`
    (affected, end C);
  - `identity_sun_forward` and `lit_s2r_orthosky_forward` (end B);
  - `lit_s2r_sun_forward` (end A).
- **Evidence:** `docs/phase3/test-results/h11-d12-stage0b-windows/`:
  your ten files byte for byte with their Windows `SHA256SUMS`, the
  completion report unchanged, the step scripts as I supplied them, and
  a repository manifest.
- **Re-derived here** from the files (L1 check, 17 December 2026); every
  count below agrees with the report and with Stage 0c's rows for the
  same ten logs.

**Confirmed findings:**

| # | Finding | Status |
|---|---|---|
| T-O17 | Every exception print in the ten logs follows a `depsgraph_update_post` handler line: 38 complete tracebacks and 44 fallback object dumps, each dump followed by `lost sys.stderr`. No `Error in sys.excepthook`, `Exception ignored in` or `Exception in thread` line occurs | **Confirmed** |
| T-O18 | Three dump types, each after one kind of handler line: `MemoryError("couldn't create BPy_rna object")` 20 (after `[0]`, CRLF), `RecursionError` with an empty repr 12 (after `[0]`, LF), `MemoryError` with an empty repr 12 (after `[1]`, LF). No type is unique to the C logs | **Confirmed** |
| T-O19 | 20 incomplete headers: 4 at the end of a log, one per C log (4 of the 149), and 16 in the middle of a log (not among the 149). They match the 20 message-bearing `MemoryError` dumps one for one, by order and count | Positions **confirmed**; the match is a **correlation** |
| T-O20 | The last handler event before `report:` predicts the end state in all ten logs | **Confirmed** as a correlation |
| T-O21 | Each stock log and its Fuzion log show the same handler events, in the same order and on the same line numbers, up to the last handler event before `report:`. In three phases the Fuzion log's longer harness output then moves its `report:` line and the lines after it (by 21 to 23 lines); the events after `report:` are the same | **Confirmed** |
| T-O22 | The results folder's fingerprint (56,825 files, 7,135,341,781 bytes, newest 2026-12-16T00:42:39.8913761Z) is the same at Stage 0, Step 2 and Step 5. Every log kept its Step 2 SHA-256, size and write time | **Confirmed** |

**Erratum (scope), 17 December 2026:** the report's §3.9 says "In the B
and A logs, no handler error occurs during or after the World render."
That holds for its ten logs only. Across all 2,257 logs, 676 handler
lines follow the World render, in 114 logs (T-O27). The report is
archived unchanged; the erratum is also in the archive's `README.md`.

**Hypotheses:** Stage 0b's bearing, for its 4 end-of-log and 16 mid-log
headers, was the same as Stage 0c's (§15.10), on ten logs. All stay
formally inconclusive.

**Execution record, as you reported it** (a user-provided record, not a
captured terminal transcript):

- **Step 1:** PowerShell 7.7.1; no Blender or Krom process; all ten logs
  had the expected line counts and `report:` positions; the fingerprint
  equalled Stage 0's; the output folder did not yet exist.
- **Step 2:** the fingerprint equalled Stage 0's; all ten logs valid
  UTF-8, with no BOM and no lone CR, each with mixed CRLF and lone LF
  endings; ten SHA-256 values recorded; two files written; two
  PowerShell `-NoTypeInformation` deprecation warnings, no errors.
- **Step 3:** your console paste; handler counts equal to S0's in all
  ten logs; `report:` lines equal to Step 1's; 306 rows written; no
  profile path or user name in the output.
- **Step 4:** all ten logs matched their Step 2 SHA-256 values; all 44
  dumps had five LF
  `object` lines followed by `lost sys.stderr`; every predicted
  last-handler position and post-`report:` count matched; six files
  present.
- **Step 5:** "Stage 0b final check: PASS"; the ten logs, the
  fingerprint and the five Stage 0 CSV files unchanged; a Windows
  manifest of nine entries verified; ten files in the output folder.

**Provenance and limitations:**

- **Executed text (your decisions Q2 and Q4):** you report that
  user-provided PowerShell console records exist for Steps 1 to 5. They
  are not independently captured terminal transcripts, and they are not
  archived. Only Step 3's record has reached me; it shows a reformatted
  text of my script. The exact bytes of the commands executed are
  unverified, and how each step's text differed from my supplied
  scripts is not fully established (the archive's README, Provenance).
- **Script hashes:** those in the archive's `commands/` identify the
  files I supplied. They are not hashes of the commands executed on
  Windows.
- **The report's version:** the archived report is the text I delivered
  on 17 December 2026, unchanged. Your acceptance accepted "the reported
  D-12f Stage 0b findings"; no acceptance record names the report's
  text, so its exact accepted version is not independently verified
  (your decision Q5).
- **Coverage:** ten logs, 4 of the 149 end-of-log headers. Stage 0c
  extends the reading to all 2,257 logs (§15.10).
- **Blender's exit codes** are unknown, as in Stage 0.

### 15.10 D-12g, Stage 0c on Windows (accepted and complete, 17 December 2026)

**What it was:** your read-only PowerShell audit of every export log in
Stage 0's seven results folders, in full, in five steps. No Blender,
Krom or exporter ran. **Decision:** D-12g, authorised by you on
17 December 2026 and accepted as complete the same day.

- **Read:** 2,257 export logs (Fuzion, previous and stock SDK sides),
  and the 18 `materials` reports.
- **Evidence:** `docs/phase3/test-results/h11-d12-stage0c-windows/`:
  your 17 files byte for byte with their Windows `SHA256SUMS`, the
  accepted completion report unchanged, the step scripts as I supplied
  them, and a repository manifest.
- **Re-derived here** from the files (L1 check, 17 December 2026); every
  count below agrees with the accepted report.

**Confirmed findings:**

| # | Finding | Status |
|---|---|---|
| T-O23 | Every exception print belongs to a `depsgraph_update_post` handler error, at index `[0]` or `[1]` only. No `Error in sys.excepthook`, `Exception ignored in`, `Exception in thread`, `Fatal Python error`, bare exception line or dump outside a handler event occurs | **Confirmed** |
| T-O24 | Four exception forms, under all three SDK kinds: 8,300 complete tracebacks, all ending `RecursionError: maximum recursion depth exceeded while calling a Python object` (Fuzion 3,189, stock 3,126, previous 1,985); 3,086 dumps of `MemoryError("couldn't create BPy_rna object")`; 2,282 `RecursionError` and 2,282 `MemoryError` dumps with an empty repr | **Confirmed** |
| T-O25 | 3,086 incomplete headers. **149 at the end of a log**, one per C log: the 149 under H11. **2,937 in the middle of a log**, in 1,377 logs (A 645, B 621, C 111), 82 of the 145 phases and all seven folders, at most seven in one log. Each follows its own message-bearing `MemoryError` dump after a CRLF `[0]` line, one for one; none is unlinked or out of order | Positions and counts **confirmed**; the link is a **correlation** |
| T-O26 | The last handler event before `report:` predicts the end state in 2,257 of 2,257 logs (A 1,151, B 957, C 149), and the lines after `report:` are exactly what was pending there. A log has no World render if, and only if, it ends in state C | **Confirmed** as correlations. Their causes are not established |
| T-O27 | 676 handler lines follow the World render, in 114 logs (A 70, B 44) and seven phases. None is inside the render or cmft lines, and none is a message-bearing `MemoryError` event or an incomplete header. Separately, 320 handler lines follow cmft in 85 C logs that have no World render; they are counted apart from the 676 (the `HandlerAfterCMFT` column totals 996 = 676 + 320) | **Confirmed** |
| T-O28 | 18 `Error: Node type ShaderNode undefined` lines, on line 4 of each `materials` log, all ending in a lone LF. Each matches a `ShaderNode` entry marked `cannot_instantiate` in its report. They are Blender report lines from the harness's node-type probe, not Python exceptions. No defect ID is assigned | **Confirmed** |
| T-O29 | Of 1,394 SDK pairs (863 stock/Fuzion, 531 stock/previous), 44 differ in their event sequences (28 Fuzion, 16 previous), in four phases. In all 44, stock's sequence is a prefix of the other's and the extra events have the same forms. 33 change the end state from A to B in the three gameplay phases (21 Fuzion, 12 previous); 11 are `identity_toon_forward`. Output lines also differ in kind, as they do in many pairs with identical events. The exports are accounted for by the accepted gate 2b record (C2, C9, C12) | Sequences **confirmed**; why the extra events occur is **unknown** |
| T-O30 | All seven folder fingerprints equal Stage 0's at Steps 1, 2 and 5. All 2,257 logs kept every Step 2 column (SHA-256, size, line and line-ending counts, write time). All 28 checks of earlier evidence passed. The final Windows manifest has 16 entries and re-checks | **Confirmed** |

**Correlations** (2,257 of 2,257 logs; they do not by themselves link
lines causally):

- **C-1:** each incomplete header goes with one message-bearing
  `MemoryError` dump after a CRLF `[0]` line.
- **C-2:** the last handler event before `report:` predicts the end
  state, and the lines after `report:` are exactly what was pending.
- **C-3:** a log has no World render if, and only if, it ends in state
  C.

**Inferences** (each rests on something not observed in the logs):

- **I-1:** lines written through Python's standard error were held back
  and released by the next successful write or by the harness's final
  flush. It rests on C-1, the pending-line positions, reading CPython's
  printing order, and the harness's last lines. The buffer was not
  observed.
- **I-2:** a line's ending identifies its writer: a lone LF for C's
  writes, CRLF for writes through Python's `sys.stderr`.

**Hypotheses, none tested by a run:**

| # | Status | Bearing of Stage 0c |
|---|---|---|
| T-1 | Inconclusive | Further weakened, not rejected: all 149 end-of-log headers are accounted for as the pending line of the last handler event. No exit record |
| T-2 | Inconclusive | Supported for all 3,086 linked prints. Why each failed is not recorded |
| T-2b | Inconclusive | Supported population-wide by line order and count. The mechanism has not been shown by a run |
| T-3 | Inconclusive | Not supported: no exception print outside handler events, and no type unique to the C logs. Not formally rejected: no frames were recovered |
| R-11 | Hypothesis, inconclusive | Consistent, untested. Stage 0c observed that every failed print is followed by a complete one unless it is its log's last handler event; R-11 as written does not predict that |

**Unknowns:**

- the release mechanism, and why only a write that starts a complete
  traceback releases pending lines;
- why each linked print failed, and where the `MemoryError` was raised
  within handler `[0]`'s call;
- why the C phases end with such an event, and why none follows a World
  render;
- why the Fuzion and previous-SDK logs have extra handler events in four
  phases;
- Blender's exit codes.

**Execution record, as you reported it** (a user-provided record, not a
captured terminal transcript):

- **Step 1:** "Stage 0c preflight: PASS": PowerShell 7.7.1; no Blender
  or Krom process; 2,257 logs matching Stage 0's 2,257 rows, none
  missing or extra; end states A 1,151, B 957, C 149; the seven
  fingerprints equal Stage 0's.
- **Step 2:** 2,257 logs, 28,545,296 bytes, 302,123 lines; every log
  with mixed CRLF and lone LF endings (133,501 lone LF lines); no
  invalid UTF-8, BOM, lone CR, missing final LF or empty log; no profile
  path or user name; two files written.
- **Step 3:** every log matched its Step 2 SHA-256 and line count;
  three files written; accepted by you after inspecting them.
- **Step 4:** eight files written; accepted by you after inspecting all
  eight and checking them against each other.
- **Step 5:** "Stage 0c final check: PASS"; every log matched Step 2 in
  every column; the seven fingerprints matched; 28 of 28 earlier
  evidence checks passed; a Windows manifest of 16 entries re-checked;
  17 files in the output folder.

**Provenance and limitations:**

- **Executed text (your decisions Q3 and Q4):** Steps 1 and 2 ran from
  commands reformatted in your ChatGPT conversation. Their console
  records were recovered and supplied on 17 December 2026. They are
  user-provided PowerShell output, not independently captured terminal
  transcripts, and they are not archived.
  - **What they establish:** the command text as your console echoed
    it, with documented differences from my supplied scripts in layout,
    comments, message wording, a few added helper variables and, in
    Step 2, six added `-ErrorAction Stop` arguments.
  - **What they corroborate:** the recorded evidence. Their hash
    constants, output file sizes and columns, and the seven fingerprints
    agree with the archive.
  - **What they do not establish:** the exact bytes executed.
  - **Steps 3 to 5:** no reformatting was reported, no console record
    reached me, and no hash of the executed text was recorded.

  The archive's README (Provenance) gives the records' sizes and
  SHA-256 values as received.
- **Script hashes:** those in the archive's `commands/` identify the
  files I supplied. They are not hashes of the commands executed. The
  integrity findings rest on the recorded outputs, which Step 5
  re-checked.
- **Correlations, not demonstrations:** the links and rules above are
  of line order and counts. No run has shown why the prints failed or
  what held lines back.
- **Coverage:** Windows only, Goo Engine 4.4.3, seven folders whose
  newest files date from 14 to 16 December 2026 (UTC, from Stage 0's
  fingerprints), with the SDKs those runs used. The
  858 Linux logs (T-O16) are outside these datasets. Vanilla Blender
  was not examined.
- **Blender's exit codes** are unknown, as in Stage 0.

**Erratum (found 17 December 2026, while preparing this update):** the
accepted report says, in its §4.7, §9 and §12.3, that in every C log the
last handler event is 18 to 35 lines before `report:`. That range holds
for the 56 stock-side C logs only. Across all 149 C logs, re-derived
from `step3-logs.csv` (`ReportLine` minus `LastEventLine`), it is 18 to
58 lines: 46 Fuzion-side logs exceed 35, because their harness output
after the last event is longer. The conclusion that no C log shows an
exception near the end is unchanged. The report is archived unchanged;
the plan's R-13 records the same erratum.

### 15.11 D-12's identification question: closed (your decision, 17 December 2026)

**Conclusion, as you worded it:**

> All 149 incomplete end-of-log traceback headers are structurally
> linked, by log ordering and counts, to earlier
> `depsgraph_update_post[0]` exception-print failures. The
> buffering/release mechanism remains inferred rather than
> experimentally demonstrated.

**Your final decisions:**

- D-12's identification question: **closed**.
- D-12g Stage 0c: **accepted and complete**.
- D-12b and D-12c: **held in reserve**.
- T-1, T-2, T-2b, T-3 and R-11: **formally inconclusive**.
- H11, C25 and F3: **open**.
- Gate 2b: **accepted**, with `FuzionSDK-si-2b`. Gate 2c: **blocked**.

**Your decisions on the record (17 December 2026):**

- **Tracking label (Q6):** "149 incomplete end-of-log traceback headers,
  structurally linked by log ordering and counts to earlier
  `depsgraph_update_post[0]` exception-print failures. The
  buffering/release mechanism remains inferred, not experimentally
  demonstrated." It is the label in §15.6.
- **Mid-log headers:** the 2,937 are reported separately from the 149
  (§15.6, T-O25).
- **The 18 `ShaderNode` lines:** an observation, with no defect ID
  (T-O28).
- **Provenance (Q2 to Q5):** recorded as stated in §15.9 and §15.10,
  without inferring what was not recorded. Your console records and
  summaries are user-provided execution records, not independently
  captured terminal transcripts; none is archived. The supplied
  scripts' hashes do not show what ran, and no record establishes the
  exact bytes executed.

**What stays as it was:**

- H11 stays open until the Python-error log check (D29(a)) is
  implemented, validated and accepted. Closing H11 does not depend on
  D-12's mechanism question.
- The headers stay counted separately under H11 (D-11). They are not
  reclassified as C25 defects shown by a run.
- The approved D-10 reviewed set is unchanged (§6.8).
- Not authorised: D-12b to D-12e; D29 (a) and (b1); the production log
  check; SDK patch 0017; any F3 or C26 fix; the optional S2, S2b and G4
  analysis of Stage 0c's report; gate 2c.

## 16. F3-A's Windows run: C25 in its logs (cross-reference, 19 December 2026)

This section records what F3-A's Windows validation shows about C25. It
adds no diagnostic run and changes nothing above. F3 was closed on 19
December 2026 under F3A-7, within its approved scope (decision D-F3W-1;
`F3_A_DESIGN.md` §15, `M2_STATUS.md` §17.27). That run's evidence is in
`docs/phase3/test-results/goo-4.4.3-windows-f3a/`, and the
classification rule and counts come from its completion report, §3.2.

**Counts in the 25 packaged export logs** (Goo Engine 4.4.3, D21 on;
read-only tool `review/tools/tbcount2.py`, output `review/tbcount.txt`):

| Logs | Header occurrences | Complete `RecursionError` | Incomplete, mid-log | Incomplete, at end of log |
|---|---|---|---|---|
| 12 `fuzion` (`FuzionSDK-f3a`) | 358 | 259 | 95 | 4 |
| 12 `previous` (`FuzionSDK-si-2b`) | 358 | 259 | 95 | 4 |
| stock `f3_nested` | 11 | 8 | 3 | 0 |

- **What the counts are:**
  - A header occurrence is a `Traceback (most recent call last):` line,
    complete or not. They number 4 to 71 per log.
  - Complete `RecursionError` tracebacks number 3 to 50 per log.
  - In every log, occurrences equal complete plus incomplete. No
    complete traceback of any other exception type appears.
- **Where it was observed:** handler recursion appears in every F3
  phase, on both SDKs. The Linux records of the same phases have none:
  no line there mentions `depsgraph_update_post`.
- **Not isolated:** the F3 acceptance outcomes agree across the tested
  platforms. That comparison does not isolate C25 experimentally,
  because the platforms differ in more than C25: Blender build, Goo's
  native nodes against stand-ins, operating system and GPU. No claim is
  made that C25 had no effect on F3-A's exports, or that F3-A's results
  are causally independent of it.
- **Not D-12's tooling:** the rule is consistent in kind with Stage 0c's
  mid-log and end-of-log categories (§15.10). It is not D-12's tool, and
  these counts are not added to D-12's totals (the 149 and the 2,937).
- **D-11 and H11 unchanged:** the incomplete headers, mid-log and at the
  end of the log, are counted separately here too. They are not
  attributed to C25 and not reclassified. The eight logs that end with
  an incomplete header are `f3_batch_control`, `f3_batch_fresh`,
  `f3_perf_goofree` and `f3_perf_groups`, on both SDKs.
- **Statuses:**
  - H11, C25 and D29 stay open. D-12b to D-12e, D29(a) and (b1), the
    production log check and SDK patch 0017 stay unauthorised.
  - C26 keeps its disposition.
  - F3's closure resolves none of these items.
