# D-12a Stage 0 — PowerShell command provenance from the ChatGPT conversation

**Purpose:** Supply Claude with the commands that ChatGPT issued and that the user's posted PowerShell console output corroborates. These are transcriptions from the conversation, **not** a direct export of the user's PSReadLine command history. Whitespace, comments, some formatting and duplicated/repeated fragments have been normalized. No assertion is made that every line here was executed verbatim. In particular, Step 1's exact command block is unavailable; its outputs were summarized in the conversation.

**Do not execute this archive.** These `.ps1` files are historical evidence, not a runnable single script. Most depend on variables created by earlier commands in the same PowerShell session, and the baseline/after commands explicitly reject existing output files.

The user posted successful outputs for Step 2, Step 3, Step 4A/4B, Steps 5–9B, including the five CSV outputs and the matching fingerprints. The two unsuccessful commands and their console errors are separately archived in `commands/superseded/` and `ERRORS.txt`. The original Stage 0 inputs and five CSV bytes are **not included** in this package; they are already in Claude's archive.

## CSV production map

| Output CSV | Direct writer (PowerShell command) | Data collected earlier | User-confirmed verification |
|---|---|---|---|
| `before-fingerprints.csv` | `commands/used/02-before-fingerprints.ps1` | Step 1 `$D12Sources` preflight; `Get-D12Fingerprint` defined in Step 2 | 7 rows, file exists, inventory fingerprints printed |
| `log-audit.csv` | `commands/used/09A-export-evidence-csvs.ps1` | Steps 4/4A/5/6A/6C/8A ($D12All, $D12MarkerRows, $D12TailAudit) | 2,257 rows, 149 EOF headers, 269875 bytes |
| `post-report-lines.csv` | `commands/used/09A-export-evidence-csvs.ps1` | Step 8A ($D12PostLines) | 2,063 rows, 287380 bytes |
| `folder-summary.csv` | `commands/used/09A-export-evidence-csvs.ps1` | Step 6C ($D12MarkerSummary) | 7 rows, 417 bytes |
| `after-fingerprints.csv` | `commands/used/09B-after-fingerprints.ps1` | Step 2 `$D12Sources` and `Get-D12Fingerprint` | 7 matching fingerprints, zero mismatches, file exists |

The SHA-256 values of Claude's copies of the CSVs are **not revalidated here** because this package does not contain those files. Claude independently reported `sha256sum -c` success for all five archived CSVs.

## Step index / status

| Stage step | Provenance status | Role |
|---|---|---|
| 01-preflight | NOT AVAILABLE | Step 1 preflight: seven source folders and S0 JSON were checked, 0 Blender/Krom; the exact original Step 1 command text is not present in this conversation. Do not infer its contents. |
| 02 | BEFORE CSV | before-fingerprints.csv; 7 rows; original aggregate inventory fingerprints; harmless PS NoTypeInformation warning. |
| 03 | OBSERVATION | two representative logs + reports; R2 S0 structure, no CSV. |
| 04 | SUPERSEDED | initial full-scan (counts all traceback lines) and default JSON parser error; produced in-memory Stage0Rows, but not valid header counts. |
| 04A | OBSERVATION | R2 corrected EOF classification; 425 logs; 27 EOF headers; 0 misplaced. |
| 04B | OBSERVATION | R2 425 reports parse with -AsHashtable; zero problems. |
| 05 | OBSERVATION | earlier 6 folders: 1832 logs, 122 EOF headers; in-memory EarlierRows/EarlierSummary. |
| 06A | OBSERVATION | all seven folders: 2257 logs and 149 EOF headers in 9 reviewed phases; in-memory D12All. |
| 06A-bad | SUPERSEDED | foreach | Out-Null caused PowerShell ParserError; did not produce pair comparison. |
| 06A-corrected | OBSERVATION | four paired comparisons: 14/14, 0/18, 18/18, 0/18; in-memory PairResults. |
| 06A.1 | OBSERVATION | Sun control independently verified 18 not 38; in-memory SunBreakdown. |
| 06B | OBSERVATION | four representative logs checked to identify marker semantics. |
| 06C | FOLDER SUMMARY SOURCE | full 2257-log Cycles/CMFT scan; $D12MarkerRows and $D12MarkerSummary. Summary ultimately saved in Step 9A. |
| 06D | OBSERVATION | 2x2 cross-check: EOF/no Cycles 149, no-EOF/Cycles 2108; 85 EOF with CMFT. |
| 07A | OBSERVATION | two sample JSON reports plus R2 S0 structural metadata; no CSV. |
| 07B | OBSERVATION | affected report and all 494 R2 S0 log-record keys; no Blender exit metadata. |
| 07C | OBSERVATION | all 2257 reports parsed; 2331 nested property-name matches; broad regex is not exporter exit-code evidence. |
| 07D | OBSERVATION | nested compile/headless/run returncode fields and gpu process fields examined. |
| 07E | OBSERVATION | owner metadata proves these are khamake/headless/Krom, not Blender exporter exit codes. |
| 08A | POST-REPORT CSV SOURCE | full post-report scan: 2063 lines, 1914 handler headers, 149 traceback headers; $D12PostLines, $D12TailAudit. Saved in Step 9A. |
| 09A | THREE CSV EXPORTS | log-audit.csv 2257 rows, post-report-lines.csv 2063, folder-summary.csv 7; exact export operation. |
| 09B | AFTER CSV | after-fingerprints.csv; seven folders matched original counts/bytes/newest timestamps. |

## Limitations

- This is **conversation-derived provenance** rather than a terminal-generated transcript. The messages show both the original commands supplied by ChatGPT and selected commands/results echoed by the user, but not a complete byte-for-byte PowerShell session recording.
- Step 1's preflight commands are not reproduced because their exact text is not available in this chat context. `$D12Sources` is known (see below); the available outcome was seven folders, expected counts and S0 JSONs, Blender/Krom process count 0, and initial `D12Diag` not present. Claude may provide its original proposed Step 1 script, labeling it "proposed, execution not independently verified".
- The command text in the `.ps1` files is an edited transcription: spacing and multi-line formatting may differ, and some comments have been added. For strict executed-command fidelity, cross-check against the user's `Get-History`, PSReadLine history, or a terminal transcript, if still accessible. A history file may include commands unrelated to this investigation; **review and sanitize before sharing**.
- Several steps were performed in parts and some outputs were posted without the entire preceding command block; the supplied assistant-authored block plus the console-confirmed outcome is the best available reconstruction.
- This package was generated without running PowerShell or Blender and did not access or alter the user's Windows source folders, SDK or test results.
- The archive includes no claim that stderr flush/buffering theory was experimentally verified: all T-1/T-2/T-2b/T-3 remain untested.

`$D12Sources` names, from Stage 1 preflight:

```powershell
$D12Sources = @(
    "TestResults-si-2b-r2"
    "TestResults-si-2b"
    "TestResults-si-2a-r2"
    "TestResults-si-2a"
    "TestResults-c20-0016b"
    "TestResults-c20-0016"
    "TestResults-toon"
)
```

**Repository insertion guidance:** Preserve this README as an explicit transcription of chat-supplied commands, not a machine-extracted run history. Claude can place the used/superseded scripts and error explanations under `docs/phase3/test-results/h11-d12-stage0-windows/commands/` and update `INDEX.md` and `SHA256SUMS` with the archive's exact bytes. Do not silently rewrite them to appear as original history. Nothing is authorized to commit or push by provision of this package.
