# F3-A controlled A15 timing (A15-5 main stage), 19 December 2026: complete; informational

The analysed records of the controlled Linux export-timing comparison of
`FuzionSDK-f3a` against `FuzionSDK-si-2b` (A15, procedure r3;
`docs/phase3/F3_A_DESIGN.md` §14). You accepted A15 as complete on
19 December 2026, as an informational investigation
(`docs/phase3/M2_STATUS.md` §17.26). A15 is not an acceptance criterion
and found no regression.

**Design:** bpy 4.4.0 and 4.5.17; per version 16 paired blocks (8 AB,
8 BA) and 4 same-SDK control blocks; 2 warm-up and 9 timed exports per
mode; 160 processes and 2,160 timed exports, all passed, with the call
counts equal to the pilot's (1,440 exact; 240 `write_shader` counts above
zero).

| Blender | Configuration | R (f3a / si-2b) | 95% t-interval | Median d (ms) | Verdict |
|---|---|---:|---|---:|---|
| 4.4.0 | Goo-free | 1.0022 | [0.9667, 1.0391] | +0.16 | no measurable difference |
| 4.4.0 | groups, Batch Materials off | 1.0192 | [0.9880, 1.0514] | +4.13 | no measurable difference |
| 4.4.0 | groups, Batch Materials on | 1.0624 | [1.0378, 1.0876] | +13.39 | measured difference |
| 4.5.17 | Goo-free | 1.0197 | [0.9829, 1.0580] | +0.12 | no measurable difference |
| 4.5.17 | groups, Batch Materials off | 0.9929 | [0.9669, 1.0196] | +1.61 | no measurable difference |
| 4.5.17 | groups, Batch Materials on | 1.0435 | [1.0270, 1.0602] | +9.27 | measured difference |

**Accepted conclusions:** the earlier 4.5.17 ratios 2.028, 1.298 and
1.533 did not reproduce. Goo-free and Batch Materials off show no
measurable total-time difference. Batch Materials on shows measured
differences of about +6.24% (4.4.0) and +4.35% (4.5.17). No total-time
estimate exceeds the 1.10 review flag; 42 component-level estimates do,
most on the components that carry the intended Batch-on work. The
measurements do not establish the cause of the earlier large
differences.

**Limitations:** a shared, virtualised Linux container (CPU frequency not
fixed, no core pinning); incremental export with cache flags cleared, not
a first export, Play run or game; two fixtures on bpy, not Goo Engine on
Windows; arithmetic decompositions, nothing below the wrapped functions
profiled. A15 measures Blender's export time only, not frame time or
Krom's shader compilation and loading. The container had restarted
shortly before the stage; that caches were cold is inferred, not
measured.

**Windows:** these results do not transfer to Windows. The Windows run's
own A15 records are in `../goo-4.4.3-windows-f3a/results.json`; its
Goo-free ratio of 1.183 is a separate informational item, cause not
established (decision D-F3W-4).

## Files

Each file has its path inside the accepted package
`F3A-A15-Main-Evidence.zip` (SHA-256
`26a5de201ec6f22d47022be063e538251a1df0a4136cbb186ad03aeb62fc05fd`,
7,509,632 bytes) and is byte-identical to its entry in that package's
internal `SHA256SUMS`.

| File | Bytes | SHA-256 | What it is |
|---|---:|---|---|
| `main-report/r3/A15-MAIN-REPORT.md` | 56,889 | `6476a202aa1b902f63c8a66c8922ef6651bb5b486b1a40f705bfdf586f5f35db` | The accepted report, revision 3 |
| `main-report/r3/a15-main-tables.json` | 151,906 | `27580a65e56f070b114505e0321fc5a29e2273d1cfde117cf5623af7a36e1823` | Its tables |
| `main-report/r3/a15-earlier-vs-controlled.csv` | 8,605 | `4a93dfbac6f618e4ccc45d7bde292ea86163378c35f3d117a86daa993cbf72c7` | The 27 earlier ratios beside the controlled results |
| `main-report/r3/a15-main-resource-by-process.csv` | 44,668 | `21193e601f78b723d75585660cd771b840dc66181ba7a4162971649fe5c63594` | Wall, CPU, I/O and memory per process-mode (240 rows) |
| `analysis/a15-controlled-summary.json` | 359,040 | `c8cc901d439fc17d0d1f67ce9c50b29b59d11f50fa064b7608a1ad7e47ec45d3` | The statistical analysis |
| `analysis/a15-controlled-samples.csv` | 686,109 | `aacdc5e5261c7b43b59056964dbbd7f8af4f0a513ac79fec11b5edaec744c1d4` | Every export sample, by `stage` and `warmup`: main stage 2,160 timed and 480 warm-up, pilot 216 and 48 |
| `run/main-summary.json` | 1,278 | `ccaa10320479f442edebd5bb539ffe567a85ea7133551a94738ad31e2c1cbb10` | The main stage's summary |
| `run/pilot-summary.json` | 3,001 | `f83da2cf0f821bdb1f9f8776249b801325ab523234b10f5d1717b7301517185a` | The accepted pilot's summary (fixed call counts) |

**Kept outside the repository** (`F3_A_DESIGN.md` §14.12): the raw timing
records, process reports and logs of all 160 processes, the procedure,
tools and schedule, the integrity records, the r1 and r2 report drafts,
the pilot's raw records (`F3A-A15-Pilot-Evidence.zip`, SHA-256
`0f40b57f9529618775817aac6f39c48d1a4a8d5fc068fc0cb7647d0577e55472`) and
the A15-1 and safeguard review packages.

`.gitattributes` (`* -text`) stops Git from converting line endings in
this folder, so a checkout with `core.autocrlf=true` gets the bytes these
hashes name. `SHA256SUMS` lists every file in the folder except itself:

```bash
sha256sum -c SHA256SUMS
```
