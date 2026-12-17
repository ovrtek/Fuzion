# H11, D-12: the 858 Linux export logs (supporting evidence)

**Archived:** 17 December 2026.

**What these are:** export logs from three local Linux runs of the test
suite, with stock Blender (bpy), made in my working environment. They
are cited in `H11_D12_DIAGNOSTIC_PLAN.md` R-8 and R-10, and in
`H11_RESULTS.md` T-O6 and T-O16.

**What they are not:**

- They are **not** part of the seven Windows Stage 0 datasets (D-12a,
  `../h11-d12-stage0-windows/`).
- They are not Windows, and not Goo Engine. Stock bpy has no Goo
  startup script, so C25 does not occur in them.
- 850 of the 858 come from runs with World probes off.

So they are **supporting evidence only**. Nothing in Stage 0's findings
depends on them, and they cannot separate Windows, Goo Engine and World
probes on.

## Files

| File | What it holds | SHA-256 |
|---|---|---|
| `linux-export-logs.tar.xz` | The 858 export logs, byte for byte, under `<set>/<blender>/<sdk>/<phase>.log`. File times are the originals | `4c63d4c5c25e3ce4353e286921f966a239ac175b5eb23189c41a2f2cf121106d` |
| `MANIFEST.csv` | One row per log: set, Blender label, SDK side, phase, path, bytes, SHA-256, line count, the line of the last `[fuzion-baseline] report:` line, and the number of lines after it | `53bbdcaf9da83e9321ffee3a0609fb7aee6e45ec879f585b0ac2639214391f77` |
| `runs.json` | Each run's metadata, copied from its `results.json`: date, Blender version, commits, options, counts | `535f0ce66d860e7337567880390ac01402d7153dc73200b8a13bef586bbc0f27` |

**Not archived:** the runs' full `results.json`, `RESULTS.md` and
`junit.xml`, the exported projects and the SDK copies. They stay in my
working folder, which does not survive the session.

## The three runs

| Set | Date (UTC) | Blender | Test checkout | SDK commit recorded | World probes | cmft OpenCL | Phases | Logs here |
|---|---|---|---|---|---|---|---:|---:|
| `si2b2-44` | 2026-12-15 23:11 | 4.4.0 (bpy) | `e119f44` | `8e08ac2-dirty` | **off** | off (D21) | 145 | 425 |
| `si2b2-45` | 2026-12-15 23:11 | 4.5.17 LTS (bpy) | `e119f44` | `8e08ac2-dirty` | **off** | off (D21) | 145 | 425 |
| `c23-probes` | 2026-12-14 21:36 | 4.4.0 (bpy) | `4532a48-dirty` | `c310395-dirty` | **on** | default | 4 | 8 |

- **`si2b2-44` and `si2b2-45`:** the gate 2b fix's Linux suites, recorded
  in `M2_STATUS.md` §17.10 (3,898 and 3,895 passed, 0 failures on the
  Fuzion SDK).
  - Each set has the Fuzion side (145 logs), the stock side (145) and
    the previous-SDK side (135).
  - Options: compile on, stand-in tools for Krom, headless on, Krom run
    off, `--skip-world-probes`.
- **`c23-probes`:** the local C23 run that R-8 describes. It ran the four
  Film > Transparent phases under the stock and Fuzion SDKs, with World
  probes on.
- **"-dirty":** the runner appends it when the working tree had
  uncommitted changes. The exact tree used is therefore not recoverable
  from the commit alone. §17.10 records that the gate 2b SDK was built
  from `c341804`'s `engine/` and `sdk/`.

## What was checked, 17 December 2026

- **The count:** 858 logs that contain a `[fuzion-baseline] report:`
  line. That is every export log of the three runs.
- **The observation:** in all 858, the last `report:` line is the
  log's last line. `LinesAfterReport` is 0 in every row.
- **The archive:** unpacked into an empty folder, every file's SHA-256
  equals its `MANIFEST.csv` row (858 of 858).
- **Privacy:** no user name, home path or mail address in the logs.
  They contain paths inside my working folder only.

## Limitations

- Local runs in my environment, not reproduced on your machine.
- Stock bpy, not Goo Engine; Linux, not Windows.
- World probes off in 850 logs. The environment-image phases never ran
  on Linux with World probes on.
- These logs show only that end B and end C did not occur in these
  runs. They do not show why.
