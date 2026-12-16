# H11 diagnostic plan (proposal for review)

**Status:** approved as diagnostics only (S0–S4; no fix, D29 not
authorised), 16 December 2026.

- **Done:** S0's local part and S1. Results: `H11_RESULTS.md`.
- **S2:** authorised after your review of S1 (accepted for the stand-in
  only). Procedure: `WINDOWS_H11_DIAG.md`. Run on Windows and reviewed
  16 December 2026 (`H11_RESULTS.md` §10): confirmed on Goo Engine
  4.4.3. Its cause is approved as stock defect C25 (16 December 2026).
- **S2b:** authorised 16 December 2026, as diagnostics only
  (`D29_DESIGN.md` §5). The Linux part is done (`H11_RESULTS.md` §13).
  The Windows steps are `WINDOWS_H11_DIAG.md` §3b; they ran on
  16 December 2026 and are reviewed in `H11_RESULTS.md` §14, with the
  decisions in `H11_S2B_DECISION_MEMO.md`. H11 stays open until
  the Python-error log check is implemented, validated and accepted.
- **S0:** the Windows scan is done (`H11_RESULTS.md` §10.6). S0b, a
  read-only follow-up for the tracebacks outside handlers
  (`WINDOWS_H11_DIAG.md` §2.1), is done too. Its 27 entries are
  classified as incomplete end-of-file traceback headers, cause unknown
  (`H11_RESULTS.md` §15).
- **D29:** the design is in `D29_DESIGN.md`. Nothing is implemented.
- **S4:** designed and tried on logs (`H11_RESULTS.md` §6), not built
  into the test suite.
- **Below:** the proposal as approved. Where S1 has since answered a
  point, `H11_RESULTS.md` takes precedence.

**What H11 is:** in the gate 2b Windows R2 export logs, Goo Engine 4.4.3's
own startup script `goo_engine_light_groups.py` fails in its
`depsgraph_update_post` handler with `RecursionError`. The logs also show
`MemoryError("couldn't create BPy_rna object")`, `lost sys.stderr`, and
error headers with nothing after them. No check reports any of it.

Gate 2b stays accepted: no exported or rendered result has been shown to
be wrong. But the absence of a `stderr.txt`, or of messages in a log, is not
proof that no Python error occurred (§2.4).

## 1. Questions the diagnosis must answer

| # | Question (from your approval) | Answered by |
|---|---|---|
| Q1 | The precise recursion cause and reproduction conditions | S1, S2 |
| Q2 | Confined to the test harness, or also in ordinary Goo Engine projects? | S0, S2, S3 |
| Q3 | Does Blender keep producing correct results after the exception? | S2 |
| Q4 | Can later errors be reliably detected? | S2, S4 |
| Q5 | Is a harness-side fix enough, or must Goo Engine (or Armory) change? | §7, after S0–S4 |

## 2. What the archived logs show (facts)

From `test-results/goo-4.4.3-windows-si-2b-r2/export-logs/`:

| Log | Handler errors | in `[0]` | in `[1]` | `RecursionError` | `MemoryError` | `lost sys.stderr` | headers with no detail |
|---|---:|---:|---:|---:|---:|---:|---:|
| `lit_s2r_infogroups_forward`, `_deferred`, `info_session_b`, `_c` (each) | 16 | 16 | 0 | 9 | 7 | 7 | 0 |
| `identity_groups_forward`, `_deferred` (each) | 10 | 6 | 4 | 4 | 2 | 4 | 4 |
| `groups_s2r_forward`, `_deferred`, `info_fallback_forward`, `_deferred` (each) | 2 | 2 | 0 | 2 | 0 | 0 | 0 |

The `RecursionError` and `MemoryError` columns count both full tracebacks
and the C-level `object type name:` dumps. The last column counts
`Error in bpy.app.handlers` lines followed by nothing about the error.

### 2.1 Which handlers fail

- **`[0]` is Goo's `sync_dg_handler`.** It is the only
  `depsgraph_update_post` handler in Goo's startup scripts, and startup
  scripts register before add-ons.
- **`[1]` is Armory's `on_depsgraph_update_post`** (`arm/handlers.py:35`,
  registered at line 286). It is the only other one:
  - the harness runs Blender with `--factory-startup`;
  - neither the harness nor `engine/` registers any handler.
- **Armory's handler fails too.** In each `identity_groups` log it fails 4
  times, and none of those has a traceback: two show only a C-level
  `MemoryError` dump and `lost sys.stderr`, and two only the header. My
  closure notes said only Goo's script failed; that was incomplete.

### 2.2 Where Goo's handler fails

The failures are in Goo's script, at these lines (the line numbers match
the Goo source I compare against):

- **Line 30 of `map_bits` (`isinstance`).** This is directly after line 29
  has set the datablock's `light_group_bits` to `(0, 0, 0, 0)`.
- **Line 25 (`set_bit`, called from lines 37 and 42).** Here the bits are
  partly set.

So a failure can leave a datablock's stored bits zeroed or partly set (§3,
P6).

### 2.3 The log's line order is not the order of events

- **How the log is written:** the harness sends Blender's stdout and
  stderr to one file (`run_tests.py:348`).
- **Python's prints are buffered:** Python's `sys.stdout` is block-buffered
  when it goes to a file. All the harness's `[fuzion-baseline]` lines
  appear together, after the Cycles output of the export and after the
  first errors.
- **Consequence:** the log does not show at which harness step the errors
  occur. My closure notes said "while the harness builds the group scenes,
  before the export"; that is not established, and I have corrected it.

### 2.4 Lost messages

- **`lost sys.stderr` is not permanent.** In the infogroups logs, full
  tracebacks are printed after a `lost sys.stderr` line.
- **But some messages are lost entirely.** In the `identity_groups` logs,
  4 error headers have nothing after them, and the 4 failures of Armory's
  handler have no traceback.
- **The likely reason (unconfirmed):**
  - Python-level writes to `sys.stderr` can fail close to the recursion
    limit.
  - The `object ...` lines and `lost sys.stderr` come from C-level output,
    which still works there.
- **So the log counts are a lower bound.** An error that happens deep in
  the recursion may leave no trace in the log at all.

## 3. Leading hypothesis (from source reading; unconfirmed)

**Two handlers that are each harmless alone re-enter each other.**

1. **Goo's handler runs first.** A Material or Light update is evaluated,
   and Blender runs the `depsgraph_update_post` callbacks. Goo's
   `sync_dg_handler` (`[0]`) sees the update and calls
   `sync_light_groups()`. Its `map_bits` writes `light_group_bits` (and the
   shadow bits) on every material, every Shader Info node with its own
   groups, and every light.
   - **It always writes,** even when the values do not change: it first
     sets `(0, 0, 0, 0)`, then sets bits.
   - **Every write tags the datablock for update.** The RNA update
     callbacks are `rna_Material_draw_update`, `rna_Light_update` and
     `rna_Node_update`.
2. **Armory's handler runs second.** Its `on_depsgraph_update_post`
   (`[1]`) takes one argument, so Blender passes it only the scene, not
   the depsgraph. Unless an Armory build process is running
   (`state.proc_build`), it calls `bpy.context.evaluated_depsgraph_get()`.
3. **That call re-enters the update.** It evaluates the depsgraph, which
   step 1 has just tagged. That runs `scene_graph_update_tagged`
   (`blenkernel/intern/scene.cc:2534`) again, inside the callbacks. The
   tagged Material and Light updates make it run the callbacks again, so
   Goo's handler writes again and Armory's handler evaluates again.
4. **It ends at Python's recursion limit.** Each round nests one level
   deeper, in C and in Python, until the limit (1000 by default) raises
   `RecursionError`.
   - The innermost handler fails, and printing its error can fail too.
   - The levels then unwind, and each finishes its update.

**Why neither handler loops on its own:**

- **Goo alone:** Blender runs a second pass when callbacks have tagged
  something, but that pass runs no callbacks (`scene.cc:2583–2591`).
- **Armory alone:** it evaluates the depsgraph *before* it writes
  `arm_cached`, so when it evaluates, nothing is tagged.

**Predictions to test:**

- **P1, it is not specific to the harness:** it happens in any Goo Engine
  session with the Armory add-on enabled, whenever a Material or Light
  update is evaluated and no Armory build is running. That includes:
  - stock Armory projects;
  - projects with no light groups at all, because Goo writes the default
    bits anyway;
  - interactive material and light edits in the editor.
- **P2, Goo without Armory:** no recursion.
- **P3, Armory's handler before Goo's:** no recursion.
- **P4, a Goo-like handler that writes only when a value changes:** at
  most one extra level, then it stops.
- **P5, Armory's handler using the depsgraph Blender passes it, or a
  re-entry guard:** no recursion.
- **P6, the stored bits can end up wrong:** the innermost, failed sync can
  leave stored bits zeroed or partly set. Whether a later, shallower sync
  repairs them is unknown. Goo's F12 renders re-sync at `render_init`, so
  Goo's reference renders would still be right. Goo's viewport might not.
- **P7, Armory's cache can go stale:** when Armory's handler fails, it can
  skip resetting `arm_cached` for edited meshes and materials, so Armory's
  export cache could go stale in an interactive session. The harness
  always starts with an empty cache, so its results would not show this.

**Ruled out from the source:**

- **The harness's own code:** it registers no handler, and calls
  `view_layer.update()` and `evaluated_depsgraph_get()` only at top level.
- **Fuzion's engine:** `engine/` and the SDK patches register no
  `depsgraph_update_post` handler.

**If P1 holds,** H11 is a compatibility defect between Goo 4.4.3 and
Armory 26.02 that the harness only exposed. I would then propose moving it
to the C series (C25).

## 4. Diagnostic steps

### S0: scan the existing Windows results (read-only, about 5 minutes, your machine)

- **What:** a PowerShell block that only reads `*.log` files under
  `C:\Fuzion\TestResults-si-2b-r2`, and under `C:\Fuzion\TestResults-si-2a-r2`
  if it still exists.
- **Output:** a line per log with:
  - the error, `RecursionError`, `MemoryError` and `lost sys.stderr`
    counts;
  - which handler failed;
  - whether the log is a Fuzion, stock, previous-SDK or Goo-render log.

  The counts go into a text file under `C:\Fuzion\H11Diag\`.
- **Tests:**
  - **P1:** stock-SDK logs and scenes without light groups should show
    the errors as well.
  - **P2:** Goo render logs, which run without the Armory add-on, should
    show none.
  - It also answers whether gate 2a's runs had it.
- **Safety:** nothing is written inside the results folders.

### S1: reproduce locally (Linux, stock bpy 4.4.0 and 4.5.17)

- **The stand-in for Goo's handler:** a handler written from Goo's
  *behaviour*, not its code (D3). On a Material or Light update, it writes
  each material's `diffuse_color` back with its own value. That property
  has the same update callback as Goo's bits (`rna_Material_draw_update`),
  so each write tags the material just as Goo's does.
- **Armory's handler:** the real one, from a read-only SDK copy.
- **Cases:**
  - stand-in + Armory;
  - stand-in alone;
  - Armory alone;
  - reversed order;
  - stand-in writing only on change;
  - Armory's handler with the passed depsgraph (a modified copy inside
    the diagnostic script, not an SDK patch);
  - Armory's handler with a re-entry guard (same).
- **Recorded for each case:**
  - the deepest nesting level and the number of calls to each handler,
    using counting wrappers added in the diagnostic process only;
  - the number of `RecursionError`s, and how many errors reached the log;
  - the time for one update;
  - whether the process crashed.
- **Tests:** P2–P5 and the mechanism in §3.
- **Limit:** this does not test Goo itself.

### S2: confirm with your Goo Engine 4.4.3 (your machine, about 15 minutes)

- **Where it runs:**
  - a new folder `C:\Fuzion\H11Diag`;
  - Blender in background mode with an isolated profile, using the same
    `BLENDER_USER_*` variables the harness sets, so your Goo and Armory
    preferences are not read or written;
  - Armory from `FuzionSDK-si-2b` and from the stock SDK copy, both
    read-only, with the SDK check from earlier procedures run before and
    after.
- **Output:** the script writes its own JSON results with flushed prints,
  so the order of events is recorded, not inferred from the log.
- **Cases:**
  - Goo alone;
  - Goo + Armory, on a project without light groups and on one with
    groups;
  - for each: a material colour change, a light change, and adding a
    group, which is what the harness does.
- **Recorded:**
  - **Q1:** the nesting depth and calls per handler;
  - **Q3:** the stored bits after each step compared with the names, and
    after a later `render_init` (P6);
  - **P7:** whether `arm_cached` was reset on the edited datablocks;
  - **Q4:** whether a deliberate error raised after the episode is printed
    in full;
  - **Q4:** how many failures the counting wrappers saw, compared with
    how many reached the log;
  - the time for each update.

### S3: interactive check (optional, your machine, about 10 minutes)

- **Why:** to see whether an ordinary editing session hits it (Q2, P1).
- **How:**
  - Start Goo Engine from a PowerShell window that sets the isolated
    profile variables for that window only.
  - Enable Armory in that profile, from `FuzionSDK-si-2b`.
  - Open the system console (Window > Toggle System Console) and change a
    material's colour.
  - Repeat with Armory disabled.
- **Record:** only what the console shows.

### S4: detectability (design only, applied to the archived logs)

- **Proposed harness check `logs.python_errors`:** it would scan every
  Blender log for `Traceback`, `Error in bpy.app.handlers`,
  `lost sys.stderr` and `object type name:`.
  - It would report H11's known signature as INFO with counts.
  - It would fail on anything else.
  - A Python error anywhere in a log would then no longer go unnoticed.
- **Retrospective:** applied by hand to the archived R2 logs, it gives the
  §2 table: no unknown errors there.
- **Its limit:**
  - Messages lost near the recursion limit cannot be recovered (§2.4), so
    a log scan is a lower bound.
  - While H11 recurs, the only reliable detection is to prevent the
    recursion (§7) or to count failures inside the process (S2's
    wrappers).
- **Also proposed:** flushing the harness's prints, so log order becomes
  meaningful.
- **Status:** these are harness changes, so they are listed for approval
  and not built.

## 5. What this could mean for accepted results

- **Fuzion's exports:** if P6 holds, Fuzion's exports are not affected.
  The exporter reads Goo's named groups, not the stored bits (D26).
- **Goo's reference renders:** not affected if they re-sync at
  `render_init`. S2 checks this.
- **The stale-bits warning:** it compares stored bits with names, so it
  could fire, or stay silent, because of H11 rather than the project. In
  R2 the stored bits agreed with the names at export in every session.
- **Interactive use:** Goo's viewport and Armory's export cache are the
  things to watch (P6, P7).
- **If a gate 2a or gate 2b result turns out to depend on H11,** I will
  report it rather than leave the acceptance as it stands.

## 6. Deliverables if approved

- **`tools/investigations/h11_handler_loop.py`:** the S1 and S2 script. It
  is not part of the test suite and changes nothing it reads.
- **`docs/phase3/WINDOWS_H11_DIAG.md`:** the S0, S2 and S3 procedure, in
  PowerShell 7. Windows PowerShell 5.1 would be marked untested.
- **`docs/phase3/H11_RESULTS.md`:** the findings, with each prediction
  marked confirmed, refuted or inconclusive.
- **No changes** to `engine/`, `sdk/`, `tools/tests/` or `tools/baseline/`,
  and no SDK rebuild.

## 7. Fix options (for a later decision, D29; none authorised)

| Option | Change | Effect | Concerns |
|---|---|---|---|
| (a) Harness only | The S4 log check | Errors become visible; H11 itself stays | Does not stop the recursion or lost messages, in the harness or for users |
| (b) SDK patch to Armory's handler | Use the depsgraph Blender passes (a 2-argument handler), or a re-entry guard | Stops the recursion for every Goo + Armory user | A 17th SDK patch; needs your approval; changes editor behaviour, not exports, which identity tests would show; plain Blender never re-enters, so it should behave as stock there |
| (c) Upstream Goo Engine | `map_bits` writes only when a value changes | Removes the cause in Goo | Not ours to change; we must not modify your Goo install; only a report (draft below, after S2) |
| (d) Fuzion add-on workaround | Reorder or wrap the two handlers at registration | Stops it without an SDK patch | Changes Goo's behaviour at run time; fragile; not recommended |

My expectation, to be confirmed by S1 and S2: (a) plus (b) is the
smallest change that removes the recursion for Fuzion users, with (c)
reported upstream. The draft upstream report would be written after S2, so
it can quote measured numbers. You decide whether to file it.

## 8. Decision requested

- **Approve S0–S4 as diagnostics only.** S0, S2 and S3 run on your
  machine; S1 runs here.
- **Additions:** the files in §6, and nothing else.
- **D29, the fix option, waits for the results.**
- **Classification:** H11 stays open. It moves to the C series only if S0
  or S2 confirms P1.
