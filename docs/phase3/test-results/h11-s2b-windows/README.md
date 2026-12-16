# H11 S2b on Windows (Goo Engine 4.4.3)

- **What this is:** your package `h11-s2b.zip`, as you sent it.
  - It has 831 files, and its SHA-256 is
    `773730537f3ddd406d0a4a2d2da3d4d28b800f7aa58071df36d4e7c1168651b5`.
  - The files were extracted unchanged. This README is the only file
    added.
- **Run:** `WINDOWS_H11_DIAG.md` §3b, from `main` at
  `58f8bbe5dc6356028c0aac6b4b1777aa46276939`, with PowerShell 7.7.1.
  - Goo Engine 4.4.3, build `7a0e01b766a9`.
  - Two SDK copies: `FuzionSDK-si-2b` and a stock ArmorySDK copy.
- **Tools:** `manifest.txt` gives the SHA-256 of the tools with Windows
  (CRLF) line ends. They match the committed files at `58f8bbe` once
  converted. The checkout reported no local changes.
- **Review:** `docs/phase3/H11_RESULTS.md` §14. Decisions:
  `docs/phase3/H11_S2B_DECISION_MEMO.md`.
- **Not included:** S0b's `excerpts.txt` (`WINDOWS_H11_DIAG.md` §2.1),
  which was run separately.

| Folder | Cases | Contents |
|---|---:|---|
| `s2b-check/` | 2 | The first check: Goo alone and the C25 loop, with Goo's light-group operator |
| `inc-check/` | 1 | The first incremental-build check (no edit) |
| `s2b-si2b/`, `s2b-stock/` | 34 each | Handler arrangements G0–G6 under every change, with `FuzionSDK-si-2b` and the stock copy |
| `s2b-sweep/` | 60 | Recursion limits 990–1009 (stock copy): G2 under Goo's operator, and G4 under a material edit and under the operator |
| `inc-stock/`, `inc-si2b/` | 17 each | Incremental builds: export, edit, export into the same folder, then Clean and export |
| `inc-f3/` | 12 | Incremental builds of the gate 2b light-group scene, under Goo's operator, a rename and a Python add |
| `inc-sweep/` | 60 | Three incremental cases at limits 990–1009 |
| `s2b-scale/` | 9 | Goo alone, the C25 loop and G4 with 5, 50 and 500 materials |

**In each case folder:**

- `result.json` (the worker's record), `stdout.txt` and `stderr.txt`;
- for the incremental sets, `kept/`: the files that came out stale,
  with export 2's and export 3's versions side by side.

**Absent on purpose:** the build folders, which the tool deletes once a
case is recorded.
