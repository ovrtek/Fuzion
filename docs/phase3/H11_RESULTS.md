# H11 results: S0 (local part) and S1

**Status (16 December 2026):** diagnostics only. H11 stays **open**.
Nothing under `engine/`, `sdk/`, `tools/tests/` or `tools/baseline/`
changed, no SDK was rebuilt, and no fix is proposed for approval here.

- **S1:** you accepted it, for the stand-in only. It does not show that
  Goo Engine 4.4.3's own handler behaves the same way.
- **Next:** you authorised Windows S0 and S2 (`WINDOWS_H11_DIAG.md`). §8
  lists what S2 must establish.

Evidence is marked **Confirmed**, **Refuted** or **Inconclusive**. The
cause (§4.1) is kept apart from its observable effects (§4.2).
"Stand-in" means the handler written for S1 from Goo's *behaviour*, not
its code (§3.1). A result about the stand-in is not yet a result about Goo
Engine.

## 1. Short answers so far

| Question | Answer so far | Status |
|---|---|---|
| Q1: cause and conditions | Two `depsgraph_update_post` handlers re-enter each other. One rewrites data on every Material or Light update (Goo's sync). The other is Armory's, which calls `evaluated_depsgraph_get()` inside the callbacks. Neither loops alone, and the order matters. | Confirmed with the stand-in on stock Blender 4.4.0 and 4.5.17. Inconclusive for Goo itself until S2. |
| Q2: harness only, or ordinary projects? | Nothing in the S1 setup comes from the harness. It needs no light groups and no Fuzion code, only an ordinary material or light edit, or a top-level `evaluated_depsgraph_get()`, with Armory enabled. | Strongly indicated. Inconclusive until S0 on Windows (stock and group-free logs) and S2 (stock SDK, scene without groups). |
| Q3: correct results afterwards? | The innermost, failed write is left half done. Armory's cache flags can be left set for edited data. Fuzion's exports read group names, not stored bits, so they are not affected. | Effects confirmed with the stand-in. Inconclusive for Goo until S2. |
| Q4: can later errors be detected? | Yes: stderr works again after an episode. But during an episode, some failures print only an `Error in bpy.app.handlers…` header. Some never reach the handler's own code, so counting inside the process cannot see them either. | Confirmed with the stand-in. Goo is checked in S2. |
| Q5: harness fix enough? | No. A log check makes it visible but does not stop it. Stopping it needs Armory's handler or Goo's script to change. A re-entry guard alone leaves Armory's cache stale. | For D29, after S2 (§7). |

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
| M1-Goo | The same happens with Goo's real `sync_dg_handler`. | Same handler structure (source). Same signature in the Windows logs: `RecursionError` in Goo's write path, C-level `MemoryError` dumps, `lost sys.stderr` in `[0]` and `[1]`, headers with no detail. | **Inconclusive** until S2 (strongly indicated) |
| P2 | Goo's kind of handler alone does not loop. | S1 B (nesting 1) | **Confirmed** (stand-in). Goo: S2 G1 and the S0 Goo-render logs |
| — | Armory's handler alone does not loop. | S1 C | **Confirmed** |
| P3 | With Armory's handler first, there is no loop. | S1 D | **Confirmed** (stand-in). Goo: S2 G3 |
| P4 | Writing only when a value changes stops it. | S1 E (nesting 1, cache correct) | **Confirmed** (stand-in). Goo's script cannot be changed to test this. |
| P5a | Armory reading the depsgraph Blender passes stops it. | S1 F (nesting 1, cache correct) | **Confirmed** (stand-in). Goo: S2 G4 |
| P5b | A re-entry guard on Armory's handler is enough. | S1 G: the recursion stops (nesting 2, no errors), but the cache flags of the edited data are **not** reset. | **Refuted** as a remedy |
| — | Mesh-only edits do not start it. Light edits, and a top-level `evaluated_depsgraph_get()` after a material edit, do. | S1 A rows | **Confirmed** (stand-in) |
| P1 | It is not specific to the harness. | S1 uses no harness code, no light groups and no Fuzion code. | **Inconclusive** until S0 (Windows) and S2; strongly indicated |

### 4.2 Its effects

| # | Effect | Evidence | Status |
|---|---|---|---|
| E1 | The `MemoryError("couldn't create BPy_rna object")` is a relabelled recursion failure, not memory exhaustion. | `bpy_rna.cc:8390`: when creating a property's Python object fails, the pending error is replaced by that `MemoryError`. S1 reproduces it exactly at the recursion boundary, with a 5-object scene under an 8 GB cap. | **Confirmed** |
| E2 | `lost sys.stderr` means printing that one exception failed near the limit. It does not mean stderr is gone. | CPython 3.11 `pythonrun.c` (`_PyErr_Display`, lines 1579–1582): if printing the exception fails, it dumps the object at C level (the `object address/refcount/type…` lines) and prints `lost sys.stderr`. S1: a deliberate handler error raised after the episode printed with its full traceback, and a plain stderr write appeared, in all 236 runs. | **Confirmed** (Goo: S2) |
| E3 | Some failures print only their header, and some never reach the handler's own code, so counting inside the process misses them. | Isolated S1: 2 extra failures per episode print only `Error in bpy.app.handlers…`, and the counting wrappers never saw them. Blender failed while creating the handler's arguments. The header itself still gets out, because CPython falls back to C `stderr` when the Python write fails (`sysmodule.c` `sys_write`). In S1 every failure the wrappers saw has a header. | **Confirmed** (stand-in). Whether every failure leaves at least a header: indicated, not proven. |
| E4 (P6) | The innermost, failed write is left half done, and nothing repairs it. | S1: `H11_Mat_A` left `(0, 0, 0, 0)` (cleared, then the set failed) in each sweep: 26 of its 40 wrapped runs and all 20 raw runs. Outer levels finish all their writes *before* Armory re-enters, so the deepest partial write is the last one made. | **Confirmed** (stand-in) |
| E4-Goo | The same with Goo's bits: an owner's `light_group_bits` left `(0, 0, 0, 0)` or partly set until the next clean sync. | Goo's tracebacks end at `map_bits` line 30 (right after line 29 zeroes the bits) and at `set_bit` line 25. Goo re-syncs at `render_init` and `load_post`, so F12 renders and newly opened files are right (source). Goo's viewport would show the wrong bits in between. | **Inconclusive** until S2 (S2 also checks a render) |
| E5 (P7) | Armory's `arm_cached` stays set on edited data when Armory's innermost call fails. | S1: stale in each sweep: 26 of its 40 wrapped runs and 10 of its 20 raw runs. | **Confirmed** (stand-in) |
| E5, consequence | In a session that already has a build, the next Armory build can reuse an outdated mesh file. The exporter skips a mesh whose flag is set and whose file exists (`exporter.py:1878`). For materials, it re-checks a node-tree signature (`exporter.py:2279–2281`), which catches node changes. Only an update that includes a Material or Light change and the mesh change can do this: mesh-only edits do not start the loop. | Source reading | **Inconclusive** (not run) |
| E6 | Cost: one episode took 0.043–0.073 s, against 0.0001–0.0011 s without the loop, on a 5-object scene. Goo's real sync rewrites every material, Shader Info node with its own groups, and light at each of about 332 levels, so the cost grows with the scene. | S1 timings | **Confirmed** (stand-in). Goo's own cost: S2 |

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
- **Gate 2a and 2b acceptance:** nothing found here changes them. If S2
  shows a result that depends on H11, I will report it.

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

## 7. D29: the fix options as they now stand

My recommendation comes after S2.

| Option | Change | S1 evidence | Trade-offs and regression risk |
|---|---|---|---|
| (a) Harness log check (§6) | Makes Python errors in any Blender log visible | Design trial in §6 | Detects only; stops nothing. Needed in any case, with an H11 entry while H11 is open. |
| (b1) SDK patch: Armory's handler takes the depsgraph Blender passes | Armory no longer evaluates inside the callbacks | F: no loop; the cache is reset for exactly what the depsgraph lists | A 17th SDK patch. In plain Blender it reads the same update list without forcing an evaluation. It may also see updates from other view layers' and render depsgraphs, which resets more flags than now (only extra re-exports). With Goo, every Material or Light edit flags every material, because Goo rewrites them all; today's successful innermost call does the same. Exports should stay byte-identical; the identity suites would show it. |
| (b2) SDK patch: re-entry guard only | Stops the recursion | G: no loop, but the cache is stale | **Not sufficient** (P5b refuted) |
| (c) Upstream Goo: `map_bits` writes only on change | Removes the cause in Goo | E: no loop, cache correct | Not ours to change; a report only. Goo's maintainers decide. |
| (d) Fuzion code moves Armory's handler ahead of Goo's | No SDK patch | D: no loop, cache correct | Must be redone after every Armory restart, which re-registers its handler. It depends on registration order, so it is fragile. It is a run-time workaround, which you have not authorised. |

**Leaning, to be settled after S2:** (a) + (b1), and a report to Goo
Engine's maintainers for (c). The report would quote S2's numbers. You
decide whether to file it.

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
- **Not committed:** the S1 run folders (236 runs). They stay in this
  session's scratch space and can be regenerated with the commands in
  `WINDOWS_H11_DIAG.md` §6.
