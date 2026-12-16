# H11 S2b, Linux part: run summaries (16 December 2026)

Diagnostics only (`D29_DESIGN.md` §5). Nothing was fixed.

- **What ran:** stock Blender 4.4.0 (`blender-44/`) and 4.5.17
  (`blender-45/`), through the `bpy` module.
- **Goo's handler:** a stand-in (`--standin-for-goo`), written from Goo's
  behaviour, not its code. These results hold **for the stand-in only**.
  They are a check of the tools, not evidence about Goo Engine.
- **Armory:** its real handler and exporter. The SDK copies were:
  - the stock ArmorySDK-2026-2 copy (`*-stock`);
  - the gate 2b Fuzion copy (`*-si2b`, `inc-f3`, `inc-sweep`,
    `s2b-scale`).

  Both copies were unchanged after every case.
- **Review:** `docs/phase3/H11_RESULTS.md` §13.
- **Tools:** `tool-hashes.txt` gives the SHA-256 of the tools that
  produced these files. They are the versions committed with this
  folder.

## The sets

| Folder | Tool | Cases |
|---|---|---:|
| `s2b-si2b`, `s2b-stock` | `h11_handler_loop.py --set s2b` | 34 |
| `s2b-sweep` | `h11_handler_loop.py --set s2b-sweep --recursion-limits 990:1009` | 60 |
| `s2b-scale` | `h11_handler_loop.py --set s2b-scale` | 9 |
| `inc-stock`, `inc-si2b` | `h11_incremental_export.py --set inc` | 17 |
| `inc-f3` | `h11_incremental_export.py --set inc-f3` | 12 |
| `inc-sweep` | `h11_incremental_export.py --set inc-sweep --recursion-limits 990:1009` | 60 |

## What is kept, and what is not

- **Kept here:** only each set's `summary.md`.
- **Not committed:**
  - the per-case JSON and stdout;
  - the `summary.json` files (about 3 MB per Blender version);
  - the kept stale files.

  They stay in the session's scratch space. The commands in
  `WINDOWS_H11_DIAG.md` §6 regenerate them.
