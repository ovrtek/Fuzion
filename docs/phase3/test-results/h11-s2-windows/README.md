# H11 S0 and S2 on Windows (Goo Engine 4.4.3)

- **What this is:** your sanitized package `h11-diag-sanitized.zip`, as
  you sent it. It has 276 files and its SHA-256 is
  `6c3c16595b00b0e4353ab02e0b37d1803e658dad868782368b8229e022dd5842`.
  The files were extracted unchanged; this README is the only file
  added.
- **Run:** `WINDOWS_H11_DIAG.md` §2 and §3, from `main` at `a2bd28f`,
  with PowerShell 7.7.1.
- **Tools:** `manifest.txt` gives the SHA-256 of both tools with Windows
  (CRLF) line ends. They match the committed files once converted.
- **Review:** `docs/phase3/H11_RESULTS.md` §10 (results, two tool
  defects, answers to the ten questions) and `docs/phase3/D29_DESIGN.md`
  (what follows from them).

| Folder | Contents |
|---|---|
| `s0/` | Scan reports (`.json`, `.md`) for 22 results folders, read only |
| `s2-check/` | The two-case check (Armory alone, Goo alone) |
| `s2-si2b/` | The 16 cases with `FuzionSDK-si-2b` |
| `s2-stock/` | The same 16 cases with the stock SDK copy |
| `s2-sweep/` | 40 cases, recursion limits 990–1009, stock SDK |

- **Known defects in the tool:** the "light groups" change ran no
  handler, and the Goo cases had no sync before the change
  (`H11_RESULTS.md` §10.4). So G4 and G5, and the 20 group cases of the
  sweep, establish nothing.
