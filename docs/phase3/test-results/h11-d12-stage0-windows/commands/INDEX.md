# D-12a Stage 0: index of the PowerShell commands

**Supplied:** by you, on 17 December 2026, as
`D12a_Stage0_PowerShell_Command_Provenance.zip` (SHA-256
`c09f983ca595592cc458c1d727f527a62710f4423c4f779c75e4e419ec54844f`). You
assembled it from your conversation with another assistant (ChatGPT), in
which the commands were issued and your console output was posted.

**What kind of record this is: transcriptions from a conversation, not
an execution record.**

- Not exported from PSReadLine history, `Get-History` or a terminal
  transcript.
- Whitespace, comments and line breaks were normalised when transcribed,
  and some comments were added.
- No line is claimed to have run exactly as written. Each step is
  supported by your console output as posted in that conversation, and
  the five CSV files by the files themselves.
- **Step 1's original command text is unavailable.** It is not
  reconstructed here.
- **Do not run these files.** Most depend on variables set by earlier
  steps in the same PowerShell session.

**Kept exactly as supplied:** every `.ps1` file, `README.md` (the
package's own description) and `ERRORS.txt`. The package's own index and
checksum list are kept unchanged in `as-supplied/`. This `INDEX.md` is
the repository's updated index; it changes nothing in them.

## Layout

| Path | What it holds |
|---|---|
| `used/` | The 19 commands whose results Stage 0 used, one file per step |
| `superseded/` | The 2 commands that failed or gave wrong counts |
| `ERRORS.txt` | The errors and corrections, with the console text as posted |
| `README.md` | The package's own description, with its CSV map and limitations |
| `as-supplied/INDEX.md` | The package's index, unchanged |
| `as-supplied/SHA256SUMS` | The package's checksum list, unchanged |
| `INDEX.md` | This file |

## Steps

| Step | File | Status | What it produced | Notes |
|---|---|---|---|---|
| 1 | none | **Not available** | Nothing archived | Prerequisites and folder counts. The original text is unavailable. The only Step 1 text in this project's record is the block I proposed on 17 December 2026; whether it was run as written is not known, so it is not archived as a command. `README.md` gives the seven folder names, in the order the CSV files use |
| 2 | `used/02-before-fingerprints.ps1` | Used | `before-fingerprints.csv` | Defines `Get-D12Fingerprint`. PowerShell warned that `-NoTypeInformation` is obsolete; the file was written (`ERRORS.txt`, item 1) |
| 3 | `used/03-sample-log-and-report.ps1` | Used | Nothing on disk | Two sample logs and reports, and the S0 scan's structure |
| 4 | `superseded/04-r2-original-count-and-json-parse-ERROR.ps1` | **Superseded** | Nothing on disk; rows in memory (`$Stage0Rows`) | Counted every traceback line (2,111 in 425 logs), not end-of-file headers. The default `ConvertFrom-Json` failed on a property with an empty name (`ERRORS.txt`, item 2). Its rows' `EOF` and `PreviousReport` fields were reused by steps 4A and 6A; see "Checks" below |
| 4A | `used/04A-r2-eof-only.ps1` | Used | Nothing on disk | R2: 27 end-of-file headers, each right after `report:`, from step 4's rows |
| 4B | `used/04B-r2-report-json-hashtable.ps1` | Used | Nothing on disk | R2's 425 reports parse with `-AsHashtable`; 0 problems |
| 5 | `used/05-earlier-folders-eof-scan.ps1` | Used | Rows in memory (`$EarlierRows`) | The six earlier folders: 1,832 logs, 122 headers |
| 6A | `used/06A-phase-distribution.ps1` | Used | Rows in memory (`$D12All`) | All seven folders: 2,257 logs, 149 headers, nine phases |
| 6A | `superseded/06A-bad-foreach-pipeline-PARSERERROR.ps1` | **Superseded** | Nothing | `ParserError`: an empty pipe element is not allowed (`ERRORS.txt`, item 3) |
| 6A | `used/06A-pair-comparisons-corrected.ps1` | Used | Nothing on disk | The corrected pair comparison: 14 of 14, 0 of 18, 18 of 18, 0 of 18 |
| 6A.1 | `used/06A-sun-control-recount.ps1` | Used | Nothing on disk | 18 `identity_sun_forward` logs in these seven folders, not 38 (`ERRORS.txt`, item 4) |
| 6B | `used/06B-four-log-marker-samples.ps1` | Used | Nothing on disk | The marker wording, in four logs |
| 6C | `used/06C-all-log-render-markers.ps1` | Used | Rows in memory (`$D12MarkerRows`, `$D12MarkerSummary`) | Cycles and cmft markers in all 2,257 logs; the data for `folder-summary.csv` |
| 6D | `used/06D-marker-cross-check.ps1` | Used | Nothing on disk | 149 header logs without the Cycles marker, 2,108 others with it; 85 header logs with cmft |
| 7A to 7E | `used/07A-…` to `used/07E-…` | Used | Nothing on disk | `report.json` holds no exit code for Blender's export. Its `returncode` fields belong to the compile, headless and run steps (`ERRORS.txt`, item 5) |
| 8A | `used/08A-post-report-and-fatal-audit.ps1` | Used | Rows in memory (`$D12PostLines`, `$D12TailAudit`) | Re-reads all 2,257 logs and reports: the `report:` line, the lines after it, and `fatal` |
| 9A | `used/09A-export-evidence-csvs.ps1` | Used | `log-audit.csv`, `post-report-lines.csv`, `folder-summary.csv` | The only step that writes these three |
| 9B | `used/09B-after-fingerprints.ps1` | Used | `after-fingerprints.csv` | Writes it only if all seven fingerprints match |

## Where each CSV file comes from

| CSV file | Written by | Data from |
|---|---|---|
| `before-fingerprints.csv` | Step 2 | Step 1's folder list and `Get-D12Fingerprint` |
| `log-audit.csv` | Step 9A | `EOFHeader`: steps 4 and 5 (R2 rows from step 4). Markers: step 6C. `report:` line, lines after it and `fatal`: step 8A |
| `post-report-lines.csv` | Step 9A | Step 8A |
| `folder-summary.csv` | Step 9A | Step 6C |
| `after-fingerprints.csv` | Step 9B | Step 1's folder list and `Get-D12Fingerprint` |

## Checks made here, 17 December 2026

By reading only. Nothing was run on your machine or here.

- **The package:** all 24 entries of `as-supplied/SHA256SUMS` match, and
  all 25 files are byte-identical in place.
- **The scripts against the five CSV files:**
  - the column names and their order match the objects that steps 2,
    6C, 8A, 9A and 9B build;
  - the fingerprints have `Get-D12Fingerprint`'s format;
  - the encoding is what PowerShell 7's `Export-Csv -Encoding utf8`
    writes: UTF-8 without a byte-order mark, every field quoted, Windows
    line endings;
  - `log-audit.csv` lists the folders in step 1's order, and within each
    folder the SDKs in the order fuzion, stock, previous, as steps 4 and
    5 read them;
  - for all 149 headers, `EOFHeaderLine` is `ReportMarkerLine` + 1, and
    `ExpectedHarnessExitCode` follows `FatalFieldPresent`, as step 9A
    computes them.
- **Step 4's reused rows:** R2's 27 headers come from the superseded
  step 4's rows. Step 8A re-read all 2,257 logs on its own: its 149
  `TracebackHeader` lines are in exactly the 149 logs marked
  `EOFHeader`, on the same line numbers, R2's 27 included. Only step 4's
  header count and JSON parsing were wrong, and neither reaches the CSV
  files.
- **Step 9A's own agreement check on `EOF`** compares copies of one
  field: steps 6C and 8A copy it from `$D12All`. So it is not an
  independent check. The independent one is step 8A's re-read, above.
- **Not checked:**
  - whether each line ran exactly as written;
  - the order of phases within each folder and SDK, which follows
    Windows' file listing and cannot be reproduced here.

## Differences between the transcriptions

- **The last-line test:** step 4 compares the last line exactly; steps 5
  and 8A trim it first. The 149 headers agree either way (above).
- **`$D12Sources`:** `README.md` writes it as an `@( … )` list. Step 1's
  text is unavailable, so the exact form used is unknown. The names and
  their order match the CSV files.
- **`-NoTypeInformation`:** step 2 passes it and steps 9A and 9B do not.
  In PowerShell 7 it makes no difference to the file.

## Checksums

- **`../SHA256SUMS`** lists every file of this folder, with paths from
  the Stage 0 folder. Check them from there with
  `sha256sum -c SHA256SUMS`.
- **`as-supplied/SHA256SUMS`** is the package's own list, unchanged. Its
  paths start at the package's root:
  - its `ERRORS.txt` and `README.md` are in this folder, and its
    `INDEX.md` is `as-supplied/INDEX.md`;
  - its `commands/used/…` and `commands/superseded/…` entries resolve
    from the Stage 0 folder.
