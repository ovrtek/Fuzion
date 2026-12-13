# Phase 2 runtime analysis, round 4: the real-Krom stalls

> **Confirmed by your fourth run** (13 December 2026; round-4 test code `bb5e81b`, merged into `main` as `9aec513`):
> 265 passed, 0 failed, 0 failures on the Fuzion SDK. Every Krom run reached
> its end and quit with exit code 0, including stock `gameplay_binary`. Your
> driver copies **128 bytes per row** for a 4-pixel-wide render target
> (16 tight), so the round-3 self-test wrote **448 bytes** past its buffer
> (the estimates below assumed 256-byte rows). C13 is therefore confirmed on
> your GPU and remains outstanding (§5). Results:
> `test-results/goo-4.4.3-windows-round4/`.

Input: your Windows run of 13 December 2026 (Fuzion `d448c46`, Fuzion SDK
`C:\Fuzion\FuzionSDK-c12`, Goo Engine 4.4.3). It had 201 passed and 14 failed,
of which 10 were on the Fuzion SDK.

In short: all 14 failures most likely share one cause. **The cause is in our
test probe (recorded as H2), not in Armory, Iron or the Fuzion patches.** Last round I added a
read-back self-test to the probe. It reads a 4×4 render target through Kha's
`Image.getPixels()`, and on Direct3D 11 that call copies more bytes than the
buffer holds. That corrupts Krom's memory, and Krom dies a moment later
without a script exception. The same defect sits in the stock Kha/Kinc stack
and affects three Armory logic nodes. It is now recorded as **C13**.

No Armory gameplay code was changed. The probe no longer uses `getPixels()`,
and the harness now reports how each run ended, so the next Windows run will
confirm or refute this diagnosis directly (§6).

## 1. The failures

| Run | Started | Script exception | Capture | What is missing |
|---|---|---|---|---|
| Fuzion `gameplay_forward` | yes | none | written (attempt 1) | mouse print, `probe.json`, Level2 report |
| Fuzion `gameplay_deferred` | yes | none | written (attempt 1) | same |
| Fuzion `gameplay_binary` | yes | none | written (attempt 1) | same |
| Fuzion `npr_twirl` | yes | none | **not written** | capture, timings (`perf.npr_twirl` absent) |
| stock `gameplay_binary` | yes | none | **not written** | capture, mouse print, `probe.json`, Level2 report |
| stock JSON phases | C10 crash (expected) | C10 | — | XFAIL, unchanged |

The headless runs of the same builds passed every check.

All four failing kinds of check depend on the probe reaching a later point
of its script:

- The **mouse step** runs at game time 2.1 s.
- The **world irradiance** is recorded at 0.2 s, but last round it was only
  written to disk with the final result, at 3.2 s.
- The **scene transition** happens at 3.4 s.
- The **capture** happens at 1.0 s.

So the runs ended, or stopped advancing, between 1.0 s and 2.1 s of game time
(gameplay), or before the capture file was written (Twirl and stock binary).
Why the runs stopped is not visible in `RESULTS.md`; the harness has been
fixed to report it (§5).

## 2. The cause: a native buffer overrun in a render-target read (C13)

### 2.1 The code path

1. **Kha** (`Kha/Backends/Krom/kha/Image.hx`, `getPixels()`) allocates
   `formatByteSize * width * height` bytes for a render target's pixels. For
   RGBA32 that is `width * 4` bytes per row, with no padding. It passes this
   buffer to `Krom.getRenderTargetPixels`.
2. **Krom** (`armorcore/Sources/main.cpp`, `krom_get_render_target_pixels`)
   passes the buffer's memory straight to Kinc. It does not check the size.
3. **Kinc's Direct3D 11 backend** (`kinc_g4_render_target_get_pixels`, in
   `Backends/Graphics4/Direct3D11/.../rendertarget.c.h` of the Kinc commit
   Kha pins, `6d4b229`) copies the target into a staging texture and maps it.
   It then runs `memcpy(data, pData, RowPitch * texHeight)`.

   `RowPitch` is the driver's row size, rounded up to the driver's alignment.
   Common alignments are 64 to 256 bytes.

When `RowPitch` is larger than `width * 4`, the copy runs past the end of
Kha's buffer:

| Target | Kha's buffer | Copy with 256-byte rows | Past the end |
|---|---|---|---|
| 4×4 (the round-3 self-test) | 64 bytes | 1,024 bytes | **960 bytes** |
| 4×4, 64-byte rows | 64 bytes | 256 bytes | 192 bytes |
| 1920×1080 (the capture) | 8,294,400 bytes | 8,294,400 bytes (7,680 = 30 × 256) | none |

Writing past a buffer corrupts the process heap. Windows detects that at a
later allocation or free and terminates the process (typically
`0xC0000374 STATUS_HEAP_CORRUPTION`). There is no script exception, so
nothing reaches `stderr.txt`. That matches all of your runs.

### 2.2 Why it fits every failure

The capture routine used to do these steps in this order:

1. render the frame
2. read the 1920-wide frame (fits)
3. compute pixel statistics
4. **run the 4×4 self-test (overruns)**
5. write `capture.ppm`
6. write `capture.ppm.diag.json`

A corrupted heap does not fail at once. It fails at the next memory operation
that touches the damaged area, so when it fails varies from run to run:

- **Fuzion gameplay runs:** Krom survived long enough to write the capture
  and its diag file, then died before game time 2.1 s. That explains the
  missing mouse print, final result, Level2 report and irradiance.
- **Twirl and stock binary:** Krom died between steps 4 and 5, so no capture
  was written.

The stock and Fuzion `gameplay_binary` builds run identical JavaScript (C10
code only runs for JSON data). One captured and the other did not, which
points to timing, not to the build.

### 2.3 Evidence

- **History.** The self-test was added in round 3 (commit `bc144a0`). In your
  round-2 run, the probe read only the 1920-wide frame. That Twirl run lived
  its full 4 s, recorded 211 frames of timings, and wrote its capture (black,
  because of H1). Round 3 added the 4×4 read, and from then on the runs ended
  early.
- **Reproduced with the headless runner.** The headless runner now models
  Kinc's Direct3D 11 copy, rows padded to 256 bytes (§4). Under it, last
  round's compiled builds stop exactly where your Windows runs did:
  - `gameplay_forward`: after 137 frames, with the capture already written
  - `npr_twirl`: in the same frame as the capture
  - reported overrun: `getRenderTargetPixels on a 4x4 render target copies 1024 bytes (256 per row) into a buffer of 64`
- **The other explanations do not fit:**
  - **Input injection:** headless uses the same Iron listener calls. A wrong
    injection would fail one check, not stop the whole script, the capture
    and the timings.
  - **Pause on focus loss:** neither armorcore's update loop nor Kha's
    scheduler pauses when the window loses focus. Kinc's Windows loop has no
    pause either.
  - **A failed file write:** armorcore's `fileSaveBytes` returns quietly when
    a file cannot be opened. It does not crash.

### 2.4 What is not proven yet

**What is not known:**

- your GPU driver's row pitch
- Krom's exit code in your run: `RESULTS.md` did not show it, and
  `results.json` was not sent

**What the next run records** (§6):

- the bytes Krom copies per row, for a 4-pixel-wide target and for the
  capture width (`capture.ppm.diag.json`)
- each run's exit code (`runtime.*.krom_quit_by_itself_exit_code_0`)

If the 4-pixel row is larger than 16 bytes, the round-3 self-test overran its
buffer on your machine; the diag file states by how many bytes. If, after
this fix, a run still ends early, the new details say where and how, and I
will treat that as a separate problem.

## 3. Your questions, answered

**Why do Krom and headless differ?** Headless Node.js has no native memory
copy: the old stand-in filled the buffer it was given and could not overrun
it. Everything else the four failing checks depend on is identical:

- **Input injection:** the same Iron listener calls.
- **Scene-transition timing:** the transition is step 13, at 3.4 s; the real
  runs never got there.
- **Probe completion:** the final result is written at step 12, at 3.2 s,
  which the real runs did not reach.
- **Irradiance reporting:** Iron's coefficients were recorded at step 0, but
  only written to disk at step 12.

**Do the failures share a cause?** Yes: all 10 Fuzion failures and the 4
stock `gameplay_binary` failures.

**Was Armory's gameplay code changed?** No. Neither Armory, Iron, Kha nor the
patch series changed this round.

**The missing Twirl capture, on its own.** The Twirl build is capture-only. It
has no gameplay steps, so the capture routine was the only thing that could
go wrong in it. The crash happened between the self-test and the file write.
Nothing in the Twirl material, its shaders or the render path is implicated:

- the frame rendered and was read back (step 2 above)
- the headless run of that build draws 744 indexed draws in 242 frames

The Twirl image itself is still unverified in Krom.

## 4. What changed

### 4.1 The probe (`engine/haxe/FuzionProbe.hx`)

- **No `getPixels()` on render targets.**
  - `measureRow(w)` clears a one-row target of width `w` to a known colour.
    It reads that target twice, into buffers prefilled with two different
    sentinel bytes. The last byte that differs from its sentinel ends Krom's
    copy, which gives the exact number of bytes Krom copies per row. The
    first pixel read is the read-back self-test.
  - `readTarget` reads into a buffer of `(row bytes + 4096) × height +
    64 KiB`, so the copy always fits. The capture is then de-strided by the
    measured row size, so padded rows produce a correct image.
  - The capture's render target is unloaded after use.
- **New: the diag file records the row sizes.** `row_bytes` holds the capture
  width's row; `row_bytes_4px` holds the round-3 self-test's size and the
  number of bytes that test overran its buffer by.
- **New: a progress file.** `probe.json.progress.json`, or
  `capture.ppm.progress.json` for capture-only runs, is rewritten after every
  step and every half second. It holds:
  - frames rendered, game time and real time
  - the step reached, and the last event
  - the irradiance and the checks made so far
- **Cheaper logging.** Ordinary log lines are written at most four times a
  second instead of every frame; the log file is rewritten whole each time.
  Probe lines and asset errors are still written at once.

### 4.2 The harness

- **How each run ended.**
  - Krom's exit code is decoded: `0xC0000374 STATUS_HEAP_CORRUPTION`,
    `0xC0000005`, POSIX signals.
  - Every step whose assertion did not run says how the run ended and how far
    the probe got. For example: `not reached: Krom ended with exit code
    0xC0000374 … after 6.1 s; the probe's last progress report: 104 frames,
    game time 1.75 s, 4 of 14 steps done`.
  - New step: `runtime: Krom quit by itself (exit code 0)`. The probe ends
    every run itself, so any other ending is reported.
  - Windows' crash dialog is switched off for Krom, so a crash ends the run
    at once instead of waiting for the 120 s timeout.
- **Every probe check is listed.**
  - `character_movement`, `traits_keyboard`, `object_animation`,
    `skeletal_animation`, `logic_keyboard_spawn`, `physics_fall` and
    `logic_gamepad_impulse` now appear for every Krom run. A check the run
    never reached fails with `not reached`.
  - Last round they were silently absent from `RESULTS.md` when
    `probe.json` was missing.
  - A check the probe did make before a crash is taken from the progress
    file. The irradiance is handled the same way.
- **C12 XFAIL only for checks that ran.** The stock `physics_fall` result
  counts as C12 only when the check ran.
- **Headless runner (`headless_krom.js`).** It models Kinc's Direct3D 11 copy:
  - rows padded to `--row-pitch-align` bytes, default 256
  - cleared colours and padding filled in
  - a buffer smaller than the copy stops the run, with the overrun named

  New step: `headless: render-target pixel reads fit their buffers (C13)`.
- **Unit tests** (unit tests overall: 34 → 41):
  - the Direct3D 11 model, with padding and an overrun
  - exit-code decoding
  - partial JSON files
  - a check that the probe never calls `.getPixels()` outside its non-Krom
    fallback
- **Node.js unit tests on your machine.** They now use `--node`, else the
  Fuzion SDK's bundled Node. On your machine they previously skipped with
  "no node on PATH".

## 5. C13: the stock defect

**Scope.** Any code that reads render-target pixels through
`kha.Image.getPixels()` in a Krom build on Direct3D 11 (Windows), when the
driver pads rows. Padding happens whenever `width × 4` is not a multiple of
the driver's row alignment. In stock Armory 26.02 that includes:

- the logic nodes **Get Image Color** (`GetImageColorNode.hx`)
- **Write Image** (`WriteImageNode.hx`)
- **Draw To Image** (`DrawToImageNode.hx`)

The internal **TerrainPhysics** trait also calls `getPixels()`, but on a
height texture, not a render target. That goes through
`Krom.getTexturePixels`, a different path that was not examined.

**Effect.** The heap is corrupted, and Krom crashes later, with no script
exception. Builds that use OpenGL are not affected: Kinc's OpenGL read
packs rows tightly.

**Status.** Identified from the source code and reproduced under the
headless model. **Not yet fixed in the Fuzion SDK.** Whether your GPU pads
rows will be known from the next run's diag file.

**Is AV TEST affected?** Only if it uses one of those nodes, or calls
`getPixels()` on a render target in its own Haxe code. Step 10 of
`WINDOWS_RETEST.md` shows how to check AV TEST's Haxe sources.

**Fix options**, to decide after the measurement confirms the defect on your
GPU:

1. **Kha patch 0006 (recommended).** In the SDK fork, `Image.getPixels()`
   would read into a buffer with room for padding and de-stride into the
   tight buffer callers expect. Two choices:
   - measure the row size once per width, as the probe does
   - read twice with sentinels on the target itself

   It is about 40 lines of Haxe in Kha's Krom backend, needs no native
   rebuild, and comes with a regression test under the headless model.
2. **Fix Kinc and rebuild Krom.** This is the correct place for the fix: copy
   row by row using `RowPitch`. It means building and shipping our own Krom
   binary. That is a major change, and I would ask for approval first.
3. **Do nothing and document it**, if AV TEST does not use these nodes.

## 6. Acceptance for this round

On your machine, `WINDOWS_RETEST.md` (round 4). The runtime blocker is
resolved when:

- **"Failures on the Fuzion SDK" is 0.** That covers:
  - `runtime.fuzion.<phase>.krom_quit_by_itself_exit_code_0` in all four Krom
    phases
  - every gameplay check, the mouse print, the Level2 transition and the
    world irradiance in the three gameplay phases
  - `runtime.fuzion.npr_twirl.frame_captured` and
    `parity.twirl.krom_vs_analytic`
- **Stock** shows only the documented XFAILs:
  - C10 on the JSON phases
  - C12 on `physics_fall` of `gameplay_binary`

  Stock `gameplay_binary` should otherwise now pass too.
- **`capture.ppm.diag.json` holds the measured row sizes.** They confirm or
  refute C13 on your GPU.
