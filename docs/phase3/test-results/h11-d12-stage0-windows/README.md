# D-12a, Stage 0 on Windows: read-only evidence

**Date:** 17 December 2026.

**Decision:** D-12a, approved by you and closed on 17 December 2026.

**What this is:** your read-only PowerShell inspection of the export logs
and reports in seven Windows results folders. It is Stage 0 of
`docs/phase3/H11_D12_DIAGNOSTIC_PLAN.md` (§4).

- **The five CSV files** are your outputs, archived byte for byte. Their
  Windows line endings are kept.
- **Nothing was run:** no Blender, Krom, exporter or diagnostic worker.
- **The review:** `H11_D12_DIAGNOSTIC_PLAN.md` R-9 and
  `H11_RESULTS.md` §15.8.

## Scope

- **Platform:** Windows, with Goo Engine 4.4.3.
- **Results folders, all under `C:\Fuzion`, only read:**
  - `TestResults-si-2b-r2`;
  - `TestResults-si-2b`;
  - `TestResults-si-2a-r2`;
  - `TestResults-si-2a`;
  - `TestResults-c20-0016b`;
  - `TestResults-c20-0016`;
  - `TestResults-toon`.
- **What was read:**
  - every export log of the Fuzion, previous and stock SDK copies (2,257);
  - each log's `report.json` (2,257).
- **Not read:** Goo Engine render logs, and the logs' text apart from
  the markers listed below.
- **Output on your machine:** `C:\Fuzion\D12Diag\stage0\`.

## Files

| File | Rows | What it holds | SHA-256 |
|---|---:|---|---|
| `before-fingerprints.csv` | 7 | Each results folder's fingerprint before the inspection: file count, total bytes, newest write time | `a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6` |
| `after-fingerprints.csv` | 7 | The same, after the inspection | `a0f61843b11b9b85eb5f5325fee8b7acc6de4deadde4ac7d0bb3180f565489b6` |
| `folder-summary.csv` | 7 | Per folder: logs, end-of-file headers, and how they meet the Cycles and cmft markers | `f3b6726f2399245dbb1fbc27ccc440fdfae27bb25490619e86a0e9090dbcd298` |
| `log-audit.csv` | 2,257 | One row per export log (columns below) | `d2eb5f2da071721cc0b9d8e3eea035ee88a152fbf155aee453f67da82cc10a97` |
| `post-report-lines.csv` | 2,063 | Every line after the harness's last `[fuzion-baseline] report:` line: folder, SDK, phase, line number, category and text | `1e1f24d1acf547918a0df2069ba69d0328024c738317137359c6e4eb09aa6455` |

**`SHA256SUMS`** lists these five hashes and every file under
`commands/`, with paths from this folder. On Linux, check them from this
folder with `sha256sum -c SHA256SUMS`; on Windows, compare each with
`(Get-FileHash -Algorithm SHA256 <file>).Hash`, which prints it in
capitals.

**`commands/`** holds the PowerShell commands of Stage 0, as you
supplied them (see "The commands" below).

**Not part of this archive:** the 858 Linux export logs cited as
supporting evidence (plan R-10) are outside the seven Windows datasets.
They are archived separately, with their own provenance, in
`../h11-d12-linux-logs/`.

**`log-audit.csv` columns:**

- `Folder`, `SDK` (`fuzion`, `stock` or `previous`), `Phase`;
- `EOFHeader` and `EOFHeaderLine`: whether the log ends with a lone
  `Traceback (most recent call last):` line, and on which line;
- `ReportMarkerLine` and `PostReportLines`: the line of the last
  `report:` line, and how many lines follow it;
- `CyclesMarker`: whether the log has `_arm_envmap_render` lines;
- `CMFTMarker`: whether the log has cmft output;
- `FatalFieldPresent` and `ExpectedHarnessExitCode`: whether
  `report.json` has a top-level `fatal`. The harness exits with 1 if it
  does and 0 if not;
- `ObservedBlenderExitCode`: `not recorded` in every row. The test
  runner never recorded it.

## The commands

**Status: supplied by you on 17 December 2026, archived in `commands/`.**
The full record is `commands/INDEX.md`.

- **What kind of record:** transcriptions from your conversation with
  another assistant (ChatGPT), in which the commands were issued and
  your console output was posted. **Not** an export of your PSReadLine
  history or a terminal transcript. Formatting was normalised and some
  comments added; no line is claimed to have run exactly as written.
- **Step 1's original text is unavailable.** It is not reconstructed. The
  only Step 1 text in this project's record is the block I proposed on
  17 December 2026; whether it was run as written is not known, so it is
  not archived as a command.
- **Kept apart:**
  - `commands/used/`: the 19 commands whose results Stage 0 used;
  - `commands/superseded/`: the 2 that failed or gave wrong counts. The
    first step 4 counted every traceback line and hit a JSON parsing
    error; the first step 6A raised a `ParserError`;
  - `commands/ERRORS.txt`: their errors, as posted.
- **Byte for byte:** every supplied file is kept unchanged, the
  package's own index and checksum list in `commands/as-supplied/`. No
  user name or profile path appears in them, so nothing was replaced.
- **Where each CSV file comes from:** step 2 wrote
  `before-fingerprints.csv`; step 9A wrote `log-audit.csv`,
  `post-report-lines.csv` and `folder-summary.csv`; step 9B wrote
  `after-fingerprints.csv`.
- **One dependency to know:** the R2 folder's `EOFHeader` values come
  from rows built by the superseded step 4. Step 8A's separate re-read of
  all 2,257 logs finds the same 149 headers, on the same lines
  (`commands/INDEX.md`, "Checks").

## Checks made here

These were made on 17 December 2026, by reading the CSV files only.

- **Totals:**
  - 2,257 logs;
  - 149 end-of-file headers;
  - 2,063 lines after `report:`;
  - 0 reports with `fatal`.

  Each `folder-summary.csv` row agrees with the `log-audit.csv` rows of
  its folder.
- **The 149 headers:**
  - each is on the line right after `report:`;
  - each is the only line after it;
  - each is the log's last line.
- **Lines after `report:`:**
  - they are consecutive in every log, and their number matches
    `PostReportLines`;
  - there are two kinds only:
    - 1,914 `Error in bpy.app.handlers.depsgraph_update_post[0]:` or
      `[1]:` lines, always as the pair `[0]` then `[1]`;
    - 149 traceback headers.
- **How each log ends (three ways):**

  | End | What follows `report:` | Logs |
  |---|---|---:|
  | A | nothing | 1,151 |
  | B | the pair `[0]:`, `[1]:` | 957 |
  | C | the lone traceback header | 149 |

- **Each phase ends the same way in every run:** for each of the 425
  phase and SDK combinations, all its runs end the same way. Each
  combination has at least two runs.
  - Only three phases end differently by SDK: `gameplay_forward`,
    `gameplay_deferred` and `gameplay_binary`. They end A with the stock
    SDK and B with the Fuzion and previous SDKs.
- **Cycles:** `CyclesMarker` is false in exactly the 149 C logs, and
  true in all 2,108 others.
- **cmft:** present in all 2,108 others. Among the 149:
  - present in the 85 environment-image logs (`orthoenv`, `orthoenvoff`,
    `infoenv`);
  - absent in the 64 Film > Transparent logs (`identity_transparent`,
    `orthofilltransparent`).
- **Fingerprints:** before and after are byte-identical files.
  - `TestResults-si-2b-r2`'s fingerprint also equals the one recorded
    when gate 2b closed (`goo-4.4.3-windows-si-2b-r2/krom-notes-si-2b-r2.txt`)
    and in the S0 scan (`h11-s2-windows/s0/fingerprints.csv`).
- **Privacy:** no user name, profile path or address in any file.

## Limitations

- **The fingerprints are aggregate:** file count, total bytes and newest
  write time. They are not hashes per file. They would not show an edit
  that kept a file's size and an old write time.
- **The commands are transcriptions, not an execution record**
  (`commands/INDEX.md`). The marker rules can now be read in them: the
  Cycles marker is a line containing `_arm_envmap_render`, the cmft
  marker a line matching `CMFT info:` (PowerShell's `-match`, so case
  does not matter), and a header a log's last line equal to
  `Traceback (most recent call last):` (step 5 trims it first; step 4
  does not). Step 1's text is unavailable.
- **Blender's exit code is unknown** for all 2,257 runs. The
  `returncode` values inside some reports belong to khamake, the
  headless runtime and Krom, not to Blender (steps 7C to 7E).
- **Only the end of each log and the markers were recorded.** Text in
  the middle of the logs was not read.
- **The 149 come from 9 phases, not 149 separate cases.** Each phase
  ends the same way in every run.
- **The Cycles separation is a correlation:** every other phase in these
  runs renders its World with Cycles, so "no Cycles World render" also
  goes with everything else that is particular to those nine scenes.
