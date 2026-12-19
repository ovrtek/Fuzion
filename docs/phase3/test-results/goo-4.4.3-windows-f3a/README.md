# F3-A Windows validation (FuzionSDK-f3a, D21 on), 19 December 2026: accepted; F3 CLOSED

Your Windows validation run of F3-A (acceptance item A13 of
`docs/phase3/F3_A_DESIGN.md`), made with `docs/phase3/WINDOWS_M2P2_F3A.md`
Steps 1–7. It reported 0 failures on the Fuzion SDK. You **accepted the
F3-A technical validation results and formally closed F3** under F3A-7,
within its approved scope (19 December 2026, decision D-F3W-1;
`docs/phase3/M2_STATUS.md` §17.27, `docs/phase3/F3_A_DESIGN.md` §15).

**This folder holds a sanitized derivative of the Windows evidence, not
the original package** (D-F3W-2). See "Evidence: sanitized derivative and
original" below.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy | Exit code |
|---|---|---|---|---|---|---|---|
| 5,845 | 0 | 1 (documented) | 110 | 240 | 0 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-f3a`, built from `main` at `b7584c2` (`b7584c2414b560efc45088c633f510880ce19a0f`) with patches 0001–0016 and 0018 (`sdk.fuzion_built_from_these_patches`: 17 patches). Patch 0017 stays reserved for D29(b1) |
| Test code | `b7584c2` (`fuzion_commit` and `checkout_commit` in `results.json`) |
| Previous SDK | `C:\Fuzion\FuzionSDK-si-2b` (accepted gate 2b), only read: 147 of 147 `regression.previous_fuzion_identical.*` PASS (see A9 below); `sdk.previous_fuzion_unchanged` 15,436 files |
| Stock SDK copy | `C:\Fuzion\TestResults\stock-sdk`; `sdk.original_unchanged` 14,180 files |
| Goo Engine | 4.4.3 (`blender.version_string` "4.4.3 Goo Engine") |
| Runtime | Krom, NVIDIA GeForce RTX 5070 Laptop GPU (`runtime.gpu`: 46 runs where the adapter was identified, all on it) |
| cmft | D21: OpenCL off in the harness's own Blender profile, in all 450 exports (`sdk.cmft_mode` PASS); `regression.radiance_maps_reproducible` PASS: 3,135 of 3,135 radiance maps byte-identical in 293 export pairs. This validates the CPU path only |
| Phases | 157 Fuzion, 146 stock, 147 previous-SDK export reports, as Step 5 reported (450 of 450) |

The one skip is the documented `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`
(the GLSL atlas simulation limit; the Krom vs Goo atlas comparison passes).

## Decisions (19 December 2026)

- **D-F3W-1, approved:** F3-A technical validation accepted; **F3 closed**
  under F3A-7, with the documented scope limitations. `FuzionSDK-f3a` is
  the accepted SDK baseline; `FuzionSDK-si-2b` is kept as the previous
  accepted baseline; the stable AV TEST installation is unchanged.
- **D-F3W-2, option (a):** sanitized evidence only in the repository. The
  original Windows ZIP is kept privately. Both hashes and the
  sanitization provenance are recorded separately (below).
- **D-F3W-3:** the procedure corrections P1–P4 approved in principle; their
  exact text was reviewed separately (`WINDOWS_M2P2_F3A.md`).
- **D-F3W-4, approved:** the Windows Goo-free A15 ratio of 1.183 is an
  informational item, cause not established. No further performance
  investigation is authorised or required for F3's closure.

Gate 2b stays accepted. Gate 2c became eligible for separate
authorisation; nothing for it has started. H11, C25, C26, C27, C28 and
D29 keep their dispositions. AV TEST stays deferred, not waived. The GPL
provenance review stays a release blocker, now including patch 0018 and
the F3-A engine code.

## Two statements the closure keeps

- **A9 (previous-SDK identity):** all 147 comparisons pass under the
  existing rules. **Raw byte identity holds for 9 of 147.** The other 138
  differ only in JPEG comment (stamp) metadata of one env-map file each,
  which the existing allowance (`envmap_metadata_only` in
  `tools/tests/run_tests.py`, since the Phase 2 C10 fix) accepts. Accepted
  identity and raw byte identity are different figures.
- **A15 (informational):** the Windows Goo-free total-export medians are
  about 102.476 ms (`FuzionSDK-f3a`) and 86.642 ms (`FuzionSDK-si-2b`), a
  difference of 15.834 ms and a ratio of 1.183, over the 1.10 review flag;
  the cause is not established. Both SDKs produced the same file counts;
  the timed exports were not byte-compared, so identical output is not
  established. The A15 record holds no power, thermal or background
  state. The controlled Linux A15 results (`../f3a-a15-linux/`) do not
  transfer to Windows.

C25 handler recursion was observed in every packaged F3 export log on
both Fuzion SDKs (259, 259 and 8 complete `RecursionError` tracebacks in
the 12 Fuzion, 12 previous-SDK and 1 stock log). The F3 acceptance
outcomes agree across the tested platforms; the comparison does not
isolate C25 experimentally (report §3.2).

## Evidence: sanitized derivative and original

**Sanitized derivative (this folder):**
- The 58 files below are the derivative's files, byte for byte, unchanged.
- ZIP: 1,560,045 bytes, SHA-256
  `816f6335966dc1cbfe2773df91001572ab5bd403c70d63135f23498facfbc6e3`.
  Verified by Claude: 58 entries, `testzip` clean; each file here equals
  its ZIP entry.
- `SHA256SUMS` (SHA-256
  `4625f1834ebf44916a46e88c83b5cbafdb8b8c45f1a731850a5b5a4156d2933c`)
  lists the other 57 files; 57 of 57 verify.

**Sanitization provenance:**
- ChatGPT produced the derivative from your original Windows ZIP, as you
  reported. It replaced 1,928 occurrences of the Windows profile path with
  `%USERPROFILE%` in 50 files (25 export logs, 25 `report.json`) and
  regenerated `SHA256SUMS`.
- The derivative's hashes for those 50 files, and its `SHA256SUMS`, are
  **not** the original evidence hashes.
- Seven files contain no substitution: `results.json`, `RESULTS.md`,
  `junit.xml`, `PACKAGE-STATUS.txt` and the three `stderr.txt`. Claude
  verified that they contain no substitution; that they are byte-identical
  to the original's is externally supplied (below).

**Original Windows evidence (kept privately, not in the repository):**
- `f3a-validation.zip`, 1,716,397 bytes, SHA-256
  `e1ed1243a16c3f82f1f060a853010360f450dec7ecd5905d91d28f76ac89cb56`,
  written by Step 7 on Windows and kept there unchanged.
- **User-reported:** Step 7's record (53 of 53 required files, 3
  additional stock `stderr.txt`, 58 ZIP entries, 57 of 57 manifest entries
  verified, the 56 copied evidence files equal to their originals).
- **Externally supplied verification (ChatGPT, as you reported):** both
  ZIP hashes, both internal manifests, and the seven unaffected files
  byte-identical across the two packages.
- Claude does not hold the original and has not verified its hash, its
  manifest or the seven files' identity.

## Files

| Path | What it is |
|---|---|
| `SHA256SUMS` | The derivative's manifest of the 57 files below (regenerated after sanitization) |
| `PACKAGE-STATUS.txt` | Step 7's status: COMPLETE, 53 of 53. Its note that `results.json` could not be read is procedure defect P2 (corrected in `WINDOWS_M2P2_F3A.md`) |
| `results.json`, `RESULTS.md`, `junit.xml` | The full run's results (6,196 checks) |
| `fuzion/<phase>.log`, `fuzion/<phase>/report.json` | The 12 F3 phases on `FuzionSDK-f3a`: export log and report |
| `previous/<phase>.log`, `previous/<phase>/report.json` | The same 12 phases on `FuzionSDK-si-2b` |
| `stock/f3_nested.log`, `stock/f3_nested/report.json` | The stock F3 phase |
| `stock/{gameplay_forward,gameplay_deferred,npr_twirl}/krom-cwd/stderr.txt` | The three expected stock C10 reproductions |
| `README.md` | This file (added for the archive) |
| `.gitattributes` | `* -text`, added for the archive (see "Line endings") |
| `F3A_WINDOWS_COMPLETION_REPORT.md` | The accepted completion report, revision 2, unchanged (below) |
| `review/` | The review's read-only tools and their outputs (below) |
| `procedure-scripts/` | The Step 1–7 PowerShell scripts as supplied (below) |
| `ARCHIVE-ADDITIONS.SHA256SUMS` | SHA-256 of every file added for the archive (all files except the 58 evidence files and itself) |

The 12 F3 phases are `f3_cache`, `f3_control`, `f3_changes_json`,
`f3_changes_binary`, `f3_live`, `f3_batch_fresh`, `f3_batch_cached`,
`f3_batch_control`, `f3_batch_clean`, `f3_nested`, `f3_perf_groups` and
`f3_perf_goofree`.

## The completion report

`F3A_WINDOWS_COMPLETION_REPORT.md` is **revision 2**, SHA-256
`df3901a686404365f51a43696afe8f84acaa348ba2b974f6916f6b52d8242282`,
archived byte for byte.

- You **formally accepted revision 2 as the technical closure record** on
  19 December 2026. ChatGPT, as you reported, independently verified its
  ten corrections and found that the revision diff reproduces it exactly.
- Its heading, "revision 2, final draft for review", and its header line
  "This report is held in the scratchpad only. It is not yet in the
  repository." describe its state when it was written, before your
  acceptance and before this archive. They are kept as written; the
  report is not edited.
- Its §8 names the review's scratchpad folder. That folder is not kept.
  The tools and outputs it lists are in `review/` here; revision 1, the
  r1-to-r2 diff and the extracted ZIP (`in/`) are not archived (the
  extracted ZIP's files are the 58 evidence files of this folder).

## review/

The read-only tools of the review and their outputs, so the report's
figures can be recomputed from this archive.

| Tool (`review/tools/`) | Output (`review/`) | What it computes |
|---|---|---|
| `tbcount2.py` | `tbcount.txt` | Traceback headers in the 25 export logs: complete by exception type, incomplete mid-log or at EOF (report §3.2) |
| `detail_breakdown.py` | `detail-breakdown.txt` | The 54 F3 detail differences against each Linux suite (report §3.1) |
| `r2_checks.py` | `r2-checks.txt` | A9, C27, A8 and A15 figures (report §2.4, §2.5, §3.1, §4.2) |
| `privacy_scan.py` | `privacy-scan.txt` | Counts only, never matched text, of personal-data patterns in the archive candidates |
| `analyse.py` | `analysis.txt` | Groups, totals, comparisons with Linux and gate 2b R2 (report r1 basis) |
| `f3_cases_inline.py` | `f3-cases.txt` | Every F3, `sdk.*` and skipped check with its text |
| `detail_diffs_inline.py` | `detail-diffs.txt` | The F3 detail differences against Linux 4.4.0, as text |

- `f3_cases_inline.py` and `detail_diffs_inline.py` were run as inline
  scripts during the review; they are the exact text of those commands,
  taken from the session's command record. Rerun from that text, both
  reproduce their outputs byte for byte.
- `analyse.py`, `detail_diffs_inline.py` and the outputs name the review's
  scratchpad paths. To rerun against this archive, point the tools at:
  `results.json` here, `../f3a-11-linux/blender-4.4.0/results.json`,
  `../f3a-11-linux/blender-4.5.17-LTS/results.json` and
  `../goo-4.4.3-windows-si-2b-r2/results.json`. `tbcount2.py` takes this
  folder.

## procedure-scripts/

The PowerShell 7 scripts supplied for Steps 1–7 of the Windows run.
Three kinds of record are kept apart:

1. **Supplied scripts** (these files). Each file's SHA-256 equals the
   hash stated when the script was supplied, and its text equals the
   script as supplied (a code block in the conversation, a file, or both).
   This was checked from the session's record.
2. **User-reported execution records.** Your summaries of each step's
   console output (Step 1: passed; Step 1b: passed; Step 2: all checks
   passed; Step 3: PASS; Step 4: PASS; Step 5: exit code 0; Step 6:
   accepted as a successful validation checkpoint; Step 7: completed).
   They are summaries, not console bytes, and are recorded in
   `docs/phase3/M2_STATUS.md` §17.27.
3. **Independently verified execution bytes: none.** No executed script
   bytes or complete console transcripts were returned. The supplied
   hashes do not establish exactly what ran on Windows.

| Script | SHA-256 | Bytes | How it was supplied | What it does |
|---|---|---:|---|---|
| `step1.ps1` | `cec36b4f438f1741e6368fa0813a977fb2289bd781033258ba9ad8d364425c4e` | 8,011 | Code block and file | Read-only preflight: PowerShell, processes, paths, SDKs, checkout state |
| `step1b.ps1` | `cd0613d5dc68dd1f6970b77a261111dd0ac5196ed3fb75a934e7859964375d66` | 7,823 | Code block and file | Read-only Git diagnostic (fetch refspec, detached HEAD, refs) |
| `step2.ps1` | `d3b6dc2842b1cb8ab846e72481db3af7bf748e35e9f45736be6b46284034a217` | 14,452 | Code block and file | Fetch `main` by explicit refspec, create `main` with no upstream, switch to it, verify |
| `step3.ps1` | `a0bb8c6ed1ee966ccf570ea7408339be834e92966af11ae6919170487102c517` | 30,858 | Code block | Build `FuzionSDK-f3a` (procedure §2) and verify it |
| `step4.ps1` | `eaf98cc65dffb03f33156c1b1c899a3f46ca7d53ba8b17882c12c4500c723d44` | 15,720 | Code block | Prerequisite checks (procedure §3) |
| `step5.ps1` | `185a88ea17acd90559ebdb9c1734f8fccaed21369522e8bb2d2f9e5733122ced` | 18,418 | Code block | The full suite (procedure §5) |
| `step6.ps1` | `40dfc01797adb3adeb04c6eb6e659e3ea1c9ef4b7e8b1db6a1d8be6947b64b74` | 81,480 | File | Structured checks (procedure §6). Part A: the committed block, then, only if it stops on the empty-string key, a copy with one change, `-AsHashtable` (P1). Part B: separate read-only investigation |
| `step7.ps1` | `7e150dd640c31bc9dfa02b5eef35ccdb34e059d859c48ac091dd42d4ae355ac1` | 42,583 | File | Packaging (procedure §7) with checks before and after |

**Other copies of Steps 1, 1b and 2.** ChatGPT's retained copies of
three scripts have different SHA-256 values, as you reported (prefixes):
Step 1 `10a74ea1…` against the archived `cec36b4f…`, Step 1b `3bc58bd5…`
against `cd0613d5…`, and Step 2 `fcb39191…` against `d3b6dc28…`. Steps
3–7 match. ChatGPT then compared its copies with the archived files line
by line and reported these as the complete textual differences (an
external report; the retained copies are not in this archive, so it was
not checked here):

- Step 1: the editable Armory and Goo path placeholders are replaced by
  paths derived from `$env:USERPROFILE`, and the comment about them is
  updated to match.
- Step 1b: the Git helper and the `cat-file` checks add
  `--no-lazy-fetch`, and the script stops explicitly if `git status`
  fails.
- Step 2: `git switch --no-guess main` adds `--no-overwrite-ignore`.

The session's record shows each of the three archived scripts supplied
once, as a file and as a code block with identical text, and the
archived files are those bytes. Re-encoding them (ten variants each) did
not reproduce ChatGPT's hashes, as expected for differences in content.
The archived files are kept unchanged. Neither version establishes the
bytes executed on Windows.

A small test helper written during offline testing was never supplied
and is not included.

## Line endings

The evidence files keep their Windows bytes: the logs mix CRLF and LF,
and the JSON, XML, text and `stderr.txt` files keep whatever endings
they had. The hashes apply to these bytes. `.gitattributes` (`* -text`)
stops Git from converting line endings in this folder, so a checkout with
`core.autocrlf=true` (as on the Windows machine) gets the same bytes as
the hashes here. The earlier archives have no such file and are
unchanged.

## Verifying this folder

From this folder:

```bash
sha256sum -c SHA256SUMS
```

```bash
sha256sum -c ARCHIVE-ADDITIONS.SHA256SUMS
```
