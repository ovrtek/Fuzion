# D-12f Stage 0b: index of the PowerShell scripts

**What kind of record this is: the scripts as I supplied them, not an
execution record.**

- Each file in `as-supplied/` is the PowerShell block I gave you in this
  project's conversation on 17 December 2026. Each matches the delivered
  block exactly, apart from the file's final newline.
- **Their SHA-256 values identify the files I supplied.** They do not
  verify the commands executed on Windows. What is known about the text
  that ran is in the table below.
- **Console records (your decisions Q2 and Q4, 17 December 2026):**
  - You report that user-provided PowerShell console records exist for
    Steps 1 to 5, with evidence of reformatted commands.
  - They are user-provided PowerShell output and execution summaries,
    not independently captured terminal transcripts.
  - Only Step 3's record has reached me, as a console paste in this
    project's conversation. Your reports of Steps 1, 2, 4 and 5 reached
    me as summaries.
  - None is archived here; archiving them would need your separate
    authorisation. No missing record is reconstructed.
- **No record verifies the executed commands byte for byte.**
- **Do not run these files** on the original results. They read
  `C:\Fuzion\TestResults-si-2b-r2` and write to
  `C:\Fuzion\D12Diag\stage0b\`, which already exists.

## Layout

| Path | What it holds |
|---|---|
| `as-supplied/D12f_Stage0b_Step1.ps1` to `Step5.ps1` | The five step scripts, as supplied |
| `packaging/D12_W1_check_and_package.ps1` | Step W1, which checked both evidence folders and made the zips |
| `INDEX.md` | This file |

## Steps

| Step | File | Bytes | SHA-256 of the supplied file | Supplied (UTC) | Output | What is known about the text that ran |
|---|---|---:|---|---|---|---|
| 1 | `as-supplied/D12f_Stage0b_Step1.ps1` | 2,200 | `f0bc0121b230767a066684e6a1b763124883079da6107b0288a9cb3e8608797a` | 02:21:25 | Nothing on disk | **Console record exists** (you report, Q2); not supplied here, not archived. Your report of this step reached me as a summary. Whether and how its text differed from the supplied file is not established here |
| 2 | `as-supplied/D12f_Stage0b_Step2.ps1` | 4,389 | `2f9c28aebac7be8d4962c9ed1064a62319f381e445b9ebc72a9b7a1661e9421b` | 02:26:34 | `before-fingerprint.csv`, `log-files-before.csv` | **Console record exists** (you report, Q2); not supplied here, not archived. Your report of this step reached me as a summary. Whether and how its text differed from the supplied file is not established here |
| 3 | `as-supplied/D12f_Stage0b_Step3.ps1` | 9,839 | `45f974450604cf798b92f77a2eb72754ceb7487244f8dec64a5c3c0ca103ea88` | 02:38:29 | `step3-counts.csv`, `step3-lines.csv` | **Reformatted.** Your console paste (a user-provided record, Q4) shows a different layout and comments; the report (§2.4) notes it adds a sanitised `NextText` column and words some messages differently. The logic was judged equivalent. The paste is not archived |
| 4 | `as-supplied/D12f_Stage0b_Step4.ps1` | 6,905 | `dae034161d4e041e1447ff3c97057622fe13f4437cfe1c2803335ffe5894e635` | 02:48:18 | `step4-dumps.csv`, `step4-landmarks.csv` | **Console record exists** (you report, Q2); not supplied here, not archived. Your report of this step reached me as a summary. Whether and how its text differed from the supplied file is not established here |
| 5 | `as-supplied/D12f_Stage0b_Step5.ps1` | 10,026 | `148bbbcccee9152867ba614db6e09454845a45b76c6ded4f6bf0edc2e87bc6df` | 02:58:28 | `after-fingerprint.csv`, `log-files-after.csv`, `stage0-csvs.csv`, `SHA256SUMS` | **Console record exists** (you report, Q2); not supplied here, not archived. Your report of this step reached me as a summary. Whether and how its text differed from the supplied file is not established here |

**What the integrity findings rest on** is the recorded output, not the
command text. Step 5 recomputed each log's size, write time and SHA-256
and compared them with Step 2's records, and its `SHA256SUMS` hashes
every output file. The L1 check here re-derived the counts from the
files themselves.

## Packaging (step W1)

| File | Bytes | SHA-256 of the supplied file | Supplied (UTC) |
|---|---:|---|---|
| `packaging/D12_W1_check_and_package.ps1` | 17,146 | `02347d012a0c8e89f2a80d65d97a9be937d78c80725e8dc168e29493adafd6ba` | 06:06:06 |

- **What it did:** checked `C:\Fuzion\D12Diag\stage0b\` (10 files) and
  `C:\Fuzion\D12Diag\stage0c\` (17 files) against their manifests, then
  wrote one zip of each, outside both folders. A copy of the same file
  is in `../../h11-d12-stage0c-windows/commands/packaging/`.
- **Its code fingerprint:** when run, the script prints the SHA-256 of
  its own code between the outer `& {` and the closing `}`, with CR
  characters removed. For this file that is 16,471 characters,
  SHA-256 `9b8d396cc02f120ce1a85cdbf8c1a2166bc016231688394b6f7771b0c156ada9`.
  The comment lines before `& {` are not covered.
- **Execution record, provided by you (not a captured terminal
  transcript):** PowerShell 7.7.1; 16,471 characters; fingerprint
  `9b8d396cc02f120ce1a85cdbf8c1a2166bc016231688394b6f7771b0c156ada9`;
  `Step W1: PASS`. The full console output is in your ChatGPT
  conversation and is not archived here.
- **What follows from that record:** the fingerprint you report equals
  this file's. On that record, the code that ran is this file's code
  between the braces, unchanged.
- **The zip it wrote:** `C:\Fuzion\D12Diag\d12-stage0b-evidence.zip`,
  8,392 bytes, SHA-256
  `8df9f80f959a86133e810574660941f173369600a3145afc16acf0f8682e8567`.
  It is not archived (see `../README.md`).
