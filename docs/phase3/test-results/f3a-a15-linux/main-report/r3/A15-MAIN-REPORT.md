# A15-5 main stage: checkpoint report and controlled timing analysis

A15 is informational. This report applies procedure r3 §6 unchanged: no new threshold, and no statement that any component caused a difference. "Measured difference" is the §6.5 verdict name; it is not a regression finding. Pilot measurements are not used anywhere in the statistics below.

## 1. Summary

- Stage: **pass**; 160 of 160 processes; stop reason: None; review items: none; recording problems: none.
- Operator window: start 2026-12-19T01:16:56Z; end 2026-12-19T01:55:08Z exit 0.
- Timed exports: 2160 (plus 480 warm-ups), in 240 process-modes.

Total export time, f3a against si-2b (16 paired blocks per cell; per-process medians over 9 timed exports):

| Blender | Configuration | f3a median of process medians (ms) | si-2b (ms) | median d (ms) | R = exp(mean ln ratio) | 95% t-interval | 95% bootstrap | §6.5 verdict | 1.10 flags |
|---|---|---:|---:|---:|---:|---|---|---|---|
| 4.4.0 | Goo-free | 16.88 | 17.01 | +0.16 | 1.0022 | [0.9667, 1.0391] | [0.9694, 1.0345] | no measurable difference | none |
| 4.4.0 | groups, Batch Materials off | 244.76 | 241.78 | +4.13 | 1.0192 | [0.9880, 1.0514] | [0.9936, 1.0503] | no measurable difference | none |
| 4.4.0 | groups, Batch Materials on | 230.83 | 219.83 | +13.39 | 1.0624 | [1.0378, 1.0876] | [1.0405, 1.0848] | measured difference | none |
| 4.5.17 | Goo-free | 16.46 | 16.36 | +0.12 | 1.0197 | [0.9829, 1.0580] | [0.9912, 1.0575] | no measurable difference | none |
| 4.5.17 | groups, Batch Materials off | 222.26 | 224.95 | +1.61 | 0.9929 | [0.9669, 1.0196] | [0.9687, 1.0151] | no measurable difference | none |
| 4.5.17 | groups, Batch Materials on | 206.05 | 196.73 | +9.27 | 1.0435 | [1.0270, 1.0602] | [1.0290, 1.0586] | measured difference | none |

Earlier 4.5.17 full-suite ratios named for review (2.028, 1.298, 1.533): see §7. In this run the same three cells give Goo-free 1.0197 [0.9829, 1.0580] against earlier 2.028; groups, Batch Materials off 0.9929 [0.9669, 1.0196] against earlier 1.298; groups, Batch Materials on 1.0435 [1.0270, 1.0602] against earlier 1.533. None of the three earlier values lies inside the corresponding controlled 95% t-interval.

- No total-time estimate (overall, f3a-first, si-2b-first, exp(δ) or control ratio) exceeds the 1.10 review flag in any cell. 42 component-level estimates do (§6); most are on the components that carry the intended Batch-on work.
- With Batch on, the remainder after intended work and hooks is "not established" in both versions (§5.3, §5.6, §8).

## 2. Run identity and preflight

- Tools (unchanged; SHA-256):
  - `a15_analyse.py` `7a52561b47774b365f037bd382be80dade6a68bf84f4975fa6626792080f90b5`
  - `a15_controlled.py` `86da20a358cad980491c46f16f6c1c4087299b7baf11b71d7bda03585f2bb202`
  - `a15_driver.py` `f150d0ee862ce57aa71d2a1e50ab7b928dcb7c8825ac612374920b06207b1331`
  - `a15_run.py` `818f95a79ba41e09cd8cbdfbee68250dbbcd2d4026cc51b833834a97344ddb98`
  - `selftest_a15.py` `d9d93ac9ac2a6f1e28dab0a274fbe44e8e5046c8f6d74d4351b09d409406baa3`
- Schedule: canonical SHA-256 `0c4a32177065c01274d8c652c8111a2dbcb347fe752f5cfe5419f56431f6cd28` (reviewed, run copy and rebuilt all equal); file SHA-256 `0b185b9fe816b7ea825948ef9eb1c40bfa491032319e3c327c7ddab8ef51efc2`; 160 main processes; blocks per version: 4.4.0 AA 2, 4.4.0 AB 8, 4.4.0 BA 8, 4.4.0 BB 2, 4.5.17 AA 2, 4.5.17 AB 8, 4.5.17 BA 8, 4.5.17 BB 2.
- Pilot summary: status pass, SHA-256 `f83da2cf0f821bdb1f9f8776249b801325ab523234b10f5d1717b7301517185a` (equal to the packaged copy); 12 fixed call counts, matching the accepted values: True.
- Preflight record `prereq-before-main.json`: fails ["processes running: []"]; `harness_markers_seen_by_gate` [{"marker": "a15_driver.py", "name": "bash", "pid": 640}]; `harness_or_blender_processes` []. This was a false failure: the gate's process scan matched the harness-marker string in the command line of the shell that wrote the check script; no Blender or harness process was running. The record is kept unchanged.
- Preflight record `prereq-before-main-2.json` (rerun from a command line without the marker strings): fails []; integrity fails {}; free 2354962432 bytes against the 1620000000-byte requirement (margin 734962432); uptime 390 s.
- Environmental observation: the container had restarted about six minutes before the preflight (uptime 370 s), so file and page caches were cold when the stage started.

## 3. Execution checks (checkpoint r2)

- Call counts: 1440 call-count checks matched exact predictions; 240 write_shader checks satisfied the requirement that their counts be greater than zero; all 1680 checks equal the pilot's fixed counts (`all_calls_match` True; problems none).
- Process-modes (240): 2 warm-ups 240; 9 timed 240; one repeat hash 240; warm-up 2 equal to the timed exports 240; inventory matches the tracker 240; identical calls 240; identical workloads 240; workload equal to the expectation 240.
- Repeatability: in all 8 (SDK, version, scene) groups of 20 processes, the main export output is identical, the mode hashes are identical, and both are identical to the pilot: True.
- Workload per export (materials exported / shader data used / GLSL files):
  - f3a|goofree|off: 2 / 2 / 47
  - f3a|groups|off: 21 / 21 / 56
  - f3a|groups|on: 21 / 6 / 41
  - si2b|goofree|off: 2 / 2 / 47
  - si2b|groups|off: 21 / 21 / 56
  - si2b|groups|on: 21 / 1 / 36
- Files written per timed export: f3a|goofree|off [27], f3a|groups|off [81], f3a|groups|on [51], si2b|goofree|off [27], si2b|groups|off [81], si2b|groups|on [41].
- Option (a) removal of successful output: groups projects [[112, 200435285], [112, 200435290], [112, 200443763], [112, 200443768]] (files, bytes); goofree [[58, 792208], [58, 792215], [58, 798078], [58, 798085]]; project folders left 0; sub-run folders left 0; retained failed output: none.
- Integrity records (fails): main-entry {}; main-midpoint {}; main-postflight {}; main-preflight {}.
  Each shows branch `claude/f3a-implementation`, HEAD and main `b3ab4547a1f997012d766a9ea7ce6dac932e6db6`, nothing staged, 16 status lines, 13 SDK trees with none differing.
- Checkpoint r1 (kept unchanged) reported `workload_matches_expected` 0 because its own extraction compared the material count against the workload dictionary, which has no such field. r2 takes the count from the mode record, where the runner checks it. r1 and r2 agree in every other check.

## 4. Environment, disturbances, timing and disk

- Disturbance: processes marked disturbed per version {} (limit 2); largest steal fraction 0.00483 (disturbed above 0.10); largest CPU PSI some avg10 0.12 (disturbed above 20).
- Gate waits: median 6.01 s, maximum 6.01 s, over 7 s: none.
- Process wall time: groups median 12.511 s (min 11.759, max 16.515); goofree median 1.377 s (min 1.251, max 1.504). Main preflight 3.7 s; processes 1–80 1143 s; midpoint check 3.6 s; processes 81–160 1134 s; postflight 3.7 s; cycle 14.23 s per process.
- Slowest processes (s, sequence, Blender, SDK, scene): 16.515 p017 4.4.0 f3a groups; 14.513 p018 4.4.0 si2b groups; 13.514 p054 4.5.17 f3a groups; 13.512 p057 4.5.17 f3a groups; 13.512 p021 4.5.17 f3a groups; 13.263 p146 4.4.0 f3a groups. Sequence 17 was the first process after the container restart (4.4.0, block 1, AB: f3a first). Its block is kept in the analysis as the procedure requires.
- Disk: free at main entry 2354835456 bytes, midpoint 2307878912, postflight 2260992000; lowest free during any process 2056687616; peak measured use 205754368; main records 80475576 bytes; records per process: groups 863872, goofree 142073 bytes.
- Mode order inside groups processes (process count): 4.4.0 f3a: off>on 10, on>off 10; 4.4.0 si2b: off>on 10, on>off 10; 4.5.17 f3a: off>on 10, on>off 10; 4.5.17 si2b: off>on 10, on>off 10.

## 5. Results per Blender version and configuration

Notation: d = f3a − si-2b (ms) per paired block, from per-process medians. R = exp(mean of ln(f3a/si-2b)). f3a-first and si-2b-first are R over the 8 AB and the 8 BA blocks. exp(δ) is the order-removed SDK effect; exp(φ) the first-position effect (both Welch 95% intervals). Controls are ln(first/second) for the 4 same-SDK blocks, shown as ratios. The §6.6 decomposition uses per-process means over the 9 timed exports, so its total differs from the paired-median d. In the resource tables, cpu_ms is process CPU time summed over all threads (`time.process_time`); it exceeds wall time in 240 of 240 process-configurations (per-process medians), so wall_minus_cpu_ms is mostly negative and cannot be read as waiting time.

### 5.1 Blender 4.4.0, Goo-free

**Absolute total export time** (per-process medians, 16 paired blocks): f3a median 16.88 ms (min 16.09, max 18.24); si-2b median 17.01 ms (min 15.81, max 18.65).

**Primary paired analysis, total:** median d +0.16 ms, mean d +0.03 ms [-0.59, +0.65]; R 1.0022, t-interval [0.9667, 1.0391], bootstrap [0.9694, 1.0345]; sign test 8+ / 8−, p = 1; f3a-first 1.0041, si-2b-first 1.0003; exp(δ) 1.0022 [0.9651, 1.0407]; exp(φ) 1.0019 [0.9649, 1.0404]; controls AA b5 1.0148 (+0.25 ms), BB b10 0.9676 (-0.55 ms), BB b15 0.9087 (-1.61 ms), AA b20 1.0078 (+0.13 ms) (largest |ln| 0.0957 against |mean r| 0.0022). Verdict: **no measurable difference**. 1.10 flags: none.

| Metric | R | 95% t-interval | 95% bootstrap | f3a-first | si-2b-first | median d (ms) | mean d (ms) [95% t] | verdict | 1.10 flags |
|---|---:|---|---|---:|---:|---:|---|---|---|
| total | 1.0022 | [0.9667, 1.0391] | [0.9694, 1.0345] | 1.0041 | 1.0003 | +0.16 | +0.03 [-0.59, +0.65] | no measurable difference |  |
| hooks | undefined | | | | | +0.070 | +0.069 [+0.067, +0.071] | ratio undefined (a measurement is zero); see the ms differences | |
| outside_hooks | 0.9977 | [0.9622, 1.0344] | [0.9648, 1.0298] | 0.9995 | 0.9958 | +0.08 | -0.05 [-0.66, +0.57] | no measurable difference |  |
| residual | 0.9912 | [0.9568, 1.0269] | [0.9601, 1.0229] | 0.9905 | 0.9919 | -0.03 | -0.12 [-0.61, +0.36] | no measurable difference |  |
| excl:hook_signature | undefined | | | | | +0.070 | +0.069 [+0.067, +0.071] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:hook_recache | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:export_materials | 1.0244 | [0.9913, 1.0587] | [0.9934, 1.0535] | 1.0240 | 1.0249 | +0.018 | +0.012 [-0.005, +0.029] | no measurable difference |  |
| excl:mat_batch_build | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:make_material_parse | 1.0315 | [0.9544, 1.1148] | [0.9666, 1.1081] | 1.0488 | 1.0144 | +0.001 | +0.002 [-0.002, +0.006] | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) | control BB block 10: first / second |
| excl:make_shader_build | 1.0066 | [0.9724, 1.0419] | [0.9753, 1.0378] | 1.0095 | 1.0037 | +0.025 | +0.010 [-0.049, +0.070] | no measurable difference |  |
| excl:make_shader_write_shader | 0.9973 | [0.9393, 1.0588] | [0.9444, 1.0494] | 0.9996 | 0.9949 | +0.012 | -0.003 [-0.057, +0.052] | no measurable difference | control AA block 20: first / second; control AA block 5: first / second |

Order effect in ms for the zero-rule metrics (φ, Welch 95%): hooks -0.001 [-0.003, +0.001]; excl:hook_signature -0.001 [-0.003, +0.001]; excl:hook_recache +0.000 [+0.000, +0.000]; excl:mat_batch_build +0.000 [+0.000, +0.000].

**Additive mean decomposition (§6.6, arithmetic only):** mean total d -0.73 ms [-2.54, +1.09]; sum check 3.33e-16 ms.

| Component | mean d (ms) | 95% t-interval | share of total difference |
|---|---:|---|---:|
| residual | -0.715 | [-1.976, +0.546] | 0.985 |
| excl:hook_signature | +0.073 | [+0.070, +0.076] | -0.101 |
| excl:hook_recache | +0.000 | [+0.000, +0.000] | -0.000 |
| excl:export_materials | +0.021 | [-0.007, +0.049] | -0.029 |
| excl:mat_batch_build | +0.000 | [+0.000, +0.000] | -0.000 |
| excl:make_material_parse | +0.002 | [-0.003, +0.007] | -0.003 |
| excl:make_shader_build | -0.186 | [-0.729, +0.356] | 0.257 |
| excl:make_shader_write_shader | +0.080 | [-0.441, +0.601] | -0.110 |

The mean total difference is small, so the shares are ratios of small numbers and can exceed 1 in magnitude.

**Wrapper overhead (§6.8, estimate, not an upper bound, not subtracted):** f3a 0.0118 ms per export, si-2b 0.0110 ms; difference +0.0009 ms.

**Resource use and file writing (descriptive; outside the §6 analysis).** Median over 20 processes per SDK of the per-process medians over 9 timed exports; paired d is the median over the 16 paired blocks.

| Measure | f3a median (min–max) | si-2b median (min–max) | paired median d |
|---|---|---|---:|
| wall_ms | 17.03 (16.09–18.24) | 16.94 (15.81–18.65) | +0.16 |
| cpu_ms | 32.32 (31.71–34.42) | 32.27 (31.12–34.20) | +0.09 |
| wall_minus_cpu_ms | -15.55 (-16.43–-15.01) | -15.61 (-16.09–-14.87) | -0.25 |
| files_written | 27 (27–27) | 27 (27–27) | +0 |
| wchar_bytes | 107358 (107358–107358) | 107366 (107366–107366) | -8 |
| write_bytes | 204800 (204800–204800) | 204800 (204800–204800) | +0 |
| oublock | 400 (400–400) | 400 (400–400) | +0 |
| nvcsw | 39 (39–40) | 39 (39–40) | +0 |
| nivcsw | 2 (2–3) | 3 (2–4) | -1 |
| majflt | 0 (0–0) | 0 (0–0) | +0 |
| rss_after_mb | 257.97 (257.74–258.16) | 257.92 (257.70–258.14) | +0.06 |

### 5.2 Blender 4.4.0, groups, Batch Materials off

**Absolute total export time** (per-process medians, 16 paired blocks): f3a median 244.76 ms (min 234.42, max 293.84); si-2b median 241.78 ms (min 231.62, max 253.70).

**Primary paired analysis, total:** median d +4.13 ms, mean d +4.93 ms [-3.13, +12.99]; R 1.0192, t-interval [0.9880, 1.0514], bootstrap [0.9936, 1.0503]; sign test 10+ / 6−, p = 0.4545; f3a-first 1.0312, si-2b-first 1.0074; exp(δ) 1.0192 [0.9862, 1.0533]; exp(φ) 1.0118 [0.9790, 1.0456]; controls AA b5 0.8915 (-29.37 ms), BB b10 0.9554 (-10.80 ms), BB b15 1.0283 (+6.64 ms), AA b20 1.0785 (+18.72 ms) (largest |ln| 0.1149 against |mean r| 0.0190). Verdict: **no measurable difference**. 1.10 flags: none.

| Metric | R | 95% t-interval | 95% bootstrap | f3a-first | si-2b-first | median d (ms) | mean d (ms) [95% t] | verdict | 1.10 flags |
|---|---:|---|---|---:|---:|---:|---|---|---|
| total | 1.0192 | [0.9880, 1.0514] | [0.9936, 1.0503] | 1.0312 | 1.0074 | +4.13 | +4.93 [-3.13, +12.99] | no measurable difference |  |
| hooks | undefined | | | | | +1.856 | +1.859 [+1.822, +1.896] | ratio undefined (a measurement is zero); see the ms differences | |
| outside_hooks | 1.0116 | [0.9805, 1.0436] | [0.9861, 1.0425] | 1.0236 | 0.9996 | +2.24 | +3.07 [-4.97, +11.11] | no measurable difference |  |
| residual | 1.0079 | [0.9810, 1.0356] | [0.9863, 1.0348] | 1.0188 | 0.9972 | +0.49 | +1.84 [-4.21, +7.90] | no measurable difference |  |
| excl:hook_signature | undefined | | | | | +1.856 | +1.859 [+1.822, +1.896] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:hook_recache | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:export_materials | 1.0733 | [1.0275, 1.1210] | [1.0329, 1.1152] | 1.0938 | 1.0531 | +0.229 | +0.181 [+0.068, +0.294] | inconclusive (not beyond the same-SDK controls) | control AA block 20: first / second |
| excl:mat_batch_build | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:make_material_parse | 1.0194 | [0.9116, 1.1400] | [0.9239, 1.1275] | 1.0285 | 1.0104 | +0.021 | +0.010 [-0.049, +0.069] | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) | control AA block 20: first / second |
| excl:make_shader_build | 0.9896 | [0.9640, 1.0159] | [0.9663, 1.0125] | 0.9909 | 0.9882 | -0.099 | -0.215 [-0.760, +0.330] | no measurable difference | control AA block 20: first / second |
| excl:make_shader_write_shader | 1.0189 | [0.9305, 1.1156] | [0.9409, 1.1034] | 1.0169 | 1.0208 | -0.106 | +0.090 [-0.428, +0.609] | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) | control BB block 15: first / second |

Order effect in ms for the zero-rule metrics (φ, Welch 95%): hooks +0.020 [-0.017, +0.058]; excl:hook_signature +0.020 [-0.017, +0.058]; excl:hook_recache +0.000 [+0.000, +0.000]; excl:mat_batch_build +0.000 [+0.000, +0.000].

**Additive mean decomposition (§6.6, arithmetic only):** mean total d -0.50 ms [-7.67, +6.67]; sum check -1.89e-15 ms.

| Component | mean d (ms) | 95% t-interval | share of total difference |
|---|---:|---|---:|
| residual | -2.174 | [-8.350, +4.003] | 4.328 |
| excl:hook_signature | +1.878 | [+1.823, +1.932] | -3.739 |
| excl:hook_recache | +0.000 | [+0.000, +0.000] | -0.000 |
| excl:export_materials | +0.183 | [+0.058, +0.308] | -0.365 |
| excl:mat_batch_build | +0.000 | [+0.000, +0.000] | -0.000 |
| excl:make_material_parse | +0.010 | [-0.044, +0.064] | -0.020 |
| excl:make_shader_build | +0.120 | [-0.778, +1.017] | -0.239 |
| excl:make_shader_write_shader | -0.519 | [-2.100, +1.062] | 1.034 |

The mean total difference is small, so the shares are ratios of small numbers and can exceed 1 in magnitude.

**Wrapper overhead (§6.8, estimate, not an upper bound, not subtracted):** f3a 0.1144 ms per export, si-2b 0.1037 ms; difference +0.0108 ms.

**Resource use and file writing (descriptive; outside the §6 analysis).** Median over 20 processes per SDK of the per-process medians over 9 timed exports; paired d is the median over the 16 paired blocks.

| Measure | f3a median (min–max) | si-2b median (min–max) | paired median d |
|---|---|---|---:|
| wall_ms | 244.76 (234.42–293.84) | 241.66 (231.27–253.70) | +4.13 |
| cpu_ms | 443.24 (434.45–465.11) | 440.58 (432.87–448.56) | -1.60 |
| wall_minus_cpu_ms | -198.32 (-200.88–-172.26) | -197.46 (-203.01–-189.67) | -0.54 |
| files_written | 81 (81–81) | 81 (81–81) | +0 |
| wchar_bytes | 3141654 (3141653–3141655) | 3141660 (3141659–3141661) | -6 |
| write_bytes | 3264512 (3264512–3264512) | 3264512 (3264512–3264512) | +0 |
| oublock | 6376 (6376–6376) | 6376 (6376–6376) | +0 |
| nvcsw | 280 (274–284) | 278 (274–285) | +2 |
| nivcsw | 13 (10–19) | 13 (12–16) | -1 |
| majflt | 0 (0–0) | 0 (0–0) | +0 |
| rss_after_mb | 305.43 (303.01–306.26) | 305.45 (304.51–306.27) | +0.02 |

### 5.3 Blender 4.4.0, groups, Batch Materials on

**Absolute total export time** (per-process medians, 16 paired blocks): f3a median 230.83 ms (min 220.78, max 297.81); si-2b median 219.83 ms (min 212.91, max 262.39).

**Primary paired analysis, total:** median d +13.39 ms, mean d +14.13 ms [+8.38, +19.89]; R 1.0624, t-interval [1.0378, 1.0876], bootstrap [1.0405, 1.0848]; sign test 14+ / 2−, p = 0.004181; f3a-first 1.0552, si-2b-first 1.0697; exp(δ) 1.0624 [1.0370, 1.0885]; exp(φ) 0.9932 [0.9694, 1.0176]; controls AA b5 0.9905 (-2.24 ms), BB b10 0.9461 (-11.83 ms), BB b15 1.0265 (+5.66 ms), AA b20 1.0623 (+14.41 ms) (largest |ln| 0.0604 against |mean r| 0.0606). Verdict: **measured difference**. 1.10 flags: none.

| Metric | R | 95% t-interval | 95% bootstrap | f3a-first | si-2b-first | median d (ms) | mean d (ms) [95% t] | verdict | 1.10 flags |
|---|---:|---|---|---:|---:|---:|---|---|---|
| total | 1.0624 | [1.0378, 1.0876] | [1.0405, 1.0848] | 1.0552 | 1.0697 | +13.39 | +14.13 [+8.38, +19.89] | measured difference |  |
| hooks | undefined | | | | | +3.356 | +3.391 [+3.328, +3.454] | ratio undefined (a measurement is zero); see the ms differences | |
| outside_hooks | 1.0469 | [1.0226, 1.0717] | [1.0251, 1.0689] | 1.0397 | 1.0541 | +10.14 | +10.68 [+5.03, +16.33] | inconclusive (not beyond the same-SDK controls) |  |
| residual | 1.0158 | [0.9942, 1.0379] | [0.9968, 1.0356] | 1.0112 | 1.0205 | +2.26 | +3.68 [-1.22, +8.59] | no measurable difference |  |
| excl:hook_signature | undefined | | | | | +2.058 | +2.081 [+2.040, +2.122] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:hook_recache | undefined | | | | | +1.298 | +1.312 [+1.287, +1.337] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:export_materials | 1.2795 | [1.2528, 1.3067] | [1.2555, 1.3040] | 1.2660 | 1.2931 | +0.442 | +0.453 [+0.415, +0.492] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |
| excl:mat_batch_build | 1.3100 | [1.2722, 1.3489] | [1.2731, 1.3391] | 1.2796 | 1.3411 | +0.430 | +0.417 [+0.373, +0.462] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |
| excl:make_material_parse | 1.0838 | [1.0565, 1.1117] | [1.0587, 1.1079] | 1.0660 | 1.1018 | +0.049 | +0.045 [+0.031, +0.060] | measured difference | f3a / si-2b, si-2b first |
| excl:make_shader_build | 4.2585 | [4.1275, 4.3937] | [4.1415, 4.3794] | 4.2194 | 4.2980 | +4.861 | +4.829 [+4.695, +4.963] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |
| excl:make_shader_write_shader | 2.3980 | [2.2172, 2.5935] | [2.2393, 2.5740] | 2.3624 | 2.4341 | +1.170 | +1.248 [+1.102, +1.394] | measured difference | SDK effect exp(delta), order removed; control BB block 15: first / second; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |

Order effect in ms for the zero-rule metrics (φ, Welch 95%): hooks -0.008 [-0.073, +0.058]; excl:hook_signature -0.005 [-0.048, +0.039]; excl:hook_recache -0.011 [-0.036, +0.015].

**Additive mean decomposition (§6.6, arithmetic only):** mean total d +13.18 ms [+8.22, +18.13]; sum check -5.33e-15 ms.

| Component | mean d (ms) | 95% t-interval | share of total difference |
|---|---:|---|---:|
| residual | +1.984 | [-2.213, +6.180] | 0.151 |
| excl:hook_signature | +2.108 | [+2.043, +2.173] | 0.160 |
| excl:hook_recache | +1.353 | [+1.295, +1.411] | 0.103 |
| excl:export_materials | +0.446 | [+0.394, +0.498] | 0.034 |
| excl:mat_batch_build | +0.441 | [+0.394, +0.489] | 0.034 |
| excl:make_material_parse | +0.041 | [+0.025, +0.057] | 0.003 |
| excl:make_shader_build | +5.159 | [+4.786, +5.531] | 0.392 |
| excl:make_shader_write_shader | +1.644 | [+0.435, +2.854] | 0.125 |

**Intended work with Batch Materials on (§6.7):** total +13.18 ms [+8.22, +18.13] = intended +6.80 ms [+5.36, +8.24] + hooks +3.46 ms [+3.35, +3.57] + remainder +2.91 ms [-1.36, +7.18]. Independent estimate of the intended generation: 5 extra builds × 1.403 ms = 7.01 ms (excludes the extra writes). Remainder statement: **remainder difference not established**.

**Wrapper overhead (§6.8, estimate, not an upper bound, not subtracted):** f3a 0.0638 ms per export, si-2b 0.0146 ms; difference +0.0492 ms.

**Resource use and file writing (descriptive; outside the §6 analysis).** Median over 20 processes per SDK of the per-process medians over 9 timed exports; paired d is the median over the 16 paired blocks.

| Measure | f3a median (min–max) | si-2b median (min–max) | paired median d |
|---|---|---|---:|
| wall_ms | 232.13 (220.78–297.81) | 219.33 (207.44–262.39) | +13.39 |
| cpu_ms | 431.49 (424.27–497.65) | 419.33 (413.01–461.27) | +10.46 |
| wall_minus_cpu_ms | -198.86 (-203.55–-188.96) | -202.02 (-206.17–-196.10) | +2.57 |
| files_written | 51 (51–51) | 41 (41–41) | +10 |
| wchar_bytes | 2871090 (2871089–2871091) | 2778374 (2778373–2778375) | +92716 |
| write_bytes | 2953216 (2953216–2957312) | 2850816 (2850816–2850816) | +102400 |
| oublock | 5768 (5768–5776) | 5568 (5568–5568) | +200 |
| nvcsw | 252 (248–257) | 242 (239–246) | +10 |
| nivcsw | 13 (9–16) | 13 (12–17) | +0 |
| majflt | 0 (0–0) | 0 (0–0) | +0 |
| rss_after_mb | 305.44 (303.08–306.20) | 305.47 (304.50–306.25) | +0.01 |

### 5.4 Blender 4.5.17, Goo-free

**Absolute total export time** (per-process medians, 16 paired blocks): f3a median 16.46 ms (min 15.71, max 20.57); si-2b median 16.36 ms (min 15.37, max 17.31).

**Primary paired analysis, total:** median d +0.12 ms, mean d +0.35 ms [-0.31, +1.01]; R 1.0197, t-interval [0.9829, 1.0580], bootstrap [0.9912, 1.0575]; sign test 8+ / 8−, p = 1; f3a-first 1.0475, si-2b-first 0.9927; exp(δ) 1.0197 [0.9830, 1.0578]; exp(φ) 1.0273 [0.9903, 1.0656]; controls AA b5 0.8877 (-2.30 ms), BB b10 1.0689 (+1.05 ms), BB b15 0.9499 (-0.84 ms), AA b20 0.9651 (-0.58 ms) (largest |ln| 0.1191 against |mean r| 0.0196). Verdict: **no measurable difference**. 1.10 flags: none.

| Metric | R | 95% t-interval | 95% bootstrap | f3a-first | si-2b-first | median d (ms) | mean d (ms) [95% t] | verdict | 1.10 flags |
|---|---:|---|---|---:|---:|---:|---|---|---|
| total | 1.0197 | [0.9829, 1.0580] | [0.9912, 1.0575] | 1.0475 | 0.9927 | +0.12 | +0.35 [-0.31, +1.01] | no measurable difference |  |
| hooks | undefined | | | | | +0.069 | +0.071 [+0.068, +0.075] | ratio undefined (a measurement is zero); see the ms differences | |
| outside_hooks | 1.0148 | [0.9782, 1.0527] | [0.9865, 1.0524] | 1.0420 | 0.9884 | +0.05 | +0.27 [-0.38, +0.92] | no measurable difference |  |
| residual | 1.0120 | [0.9790, 1.0461] | [0.9865, 1.0456] | 1.0318 | 0.9926 | +0.07 | +0.18 [-0.29, +0.64] | no measurable difference |  |
| excl:hook_signature | undefined | | | | | +0.069 | +0.071 [+0.068, +0.075] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:hook_recache | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:export_materials | 1.0375 | [1.0092, 1.0665] | [1.0132, 1.0642] | 1.0491 | 1.0260 | +0.022 | +0.022 [+0.005, +0.038] | inconclusive (not beyond the same-SDK controls) |  |
| excl:mat_batch_build | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:make_material_parse | 1.0404 | [0.9813, 1.1029] | [0.9911, 1.1009] | 1.0080 | 1.0738 | +0.001 | +0.002 [-0.001, +0.006] | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) |  |
| excl:make_shader_build | 1.0198 | [0.9855, 1.0552] | [0.9941, 1.0552] | 1.0445 | 0.9956 | +0.014 | +0.039 [-0.028, +0.107] | no measurable difference |  |
| excl:make_shader_write_shader | 1.0069 | [0.9314, 1.0885] | [0.9401, 1.0758] | 1.0952 | 0.9258 | +0.020 | +0.007 [-0.063, +0.076] | no measurable difference |  |

Order effect in ms for the zero-rule metrics (φ, Welch 95%): hooks +0.002 [-0.002, +0.006]; excl:hook_signature +0.002 [-0.002, +0.006]; excl:hook_recache +0.000 [+0.000, +0.000]; excl:mat_batch_build +0.000 [+0.000, +0.000].

**Additive mean decomposition (§6.6, arithmetic only):** mean total d +0.08 ms [-0.67, +0.83]; sum check -7.77e-16 ms.

| Component | mean d (ms) | 95% t-interval | share of total difference |
|---|---:|---|---:|
| residual | -0.002 | [-0.622, +0.618] | -0.022 |
| excl:hook_signature | +0.075 | [+0.072, +0.078] | 0.931 |
| excl:hook_recache | +0.000 | [+0.000, +0.000] | 0.000 |
| excl:export_materials | +0.025 | [+0.002, +0.048] | 0.310 |
| excl:mat_batch_build | +0.000 | [+0.000, +0.000] | 0.000 |
| excl:make_material_parse | +0.000 | [-0.003, +0.004] | 0.003 |
| excl:make_shader_build | +0.031 | [-0.027, +0.089] | 0.383 |
| excl:make_shader_write_shader | -0.049 | [-0.196, +0.098] | -0.605 |

The mean total difference is small, so the shares are ratios of small numbers and can exceed 1 in magnitude.

**Wrapper overhead (§6.8, estimate, not an upper bound, not subtracted):** f3a 0.0119 ms per export, si-2b 0.0108 ms; difference +0.0011 ms.

**Resource use and file writing (descriptive; outside the §6 analysis).** Median over 20 processes per SDK of the per-process medians over 9 timed exports; paired d is the median over the 16 paired blocks.

| Measure | f3a median (min–max) | si-2b median (min–max) | paired median d |
|---|---|---|---:|
| wall_ms | 16.58 (15.71–20.57) | 16.33 (15.18–17.31) | +0.12 |
| cpu_ms | 30.92 (29.87–37.56) | 30.76 (29.48–31.28) | +0.23 |
| wall_minus_cpu_ms | -14.35 (-16.83–-13.77) | -14.14 (-14.57–-13.41) | -0.23 |
| files_written | 27 (27–27) | 27 (27–27) | +0 |
| wchar_bytes | 107358 (107358–107358) | 107366 (107366–107366) | -8 |
| write_bytes | 204800 (204800–204800) | 204800 (204800–204800) | +0 |
| oublock | 400 (400–400) | 400 (400–400) | +0 |
| nvcsw | 39 (39–42) | 39 (39–39) | +0 |
| nivcsw | 3 (2–3) | 2 (2–3) | +0 |
| majflt | 0 (0–0) | 0 (0–0) | +0 |
| rss_after_mb | 266.59 (266.46–266.82) | 266.65 (266.47–266.74) | -0.05 |

### 5.5 Blender 4.5.17, groups, Batch Materials off

**Absolute total export time** (per-process medians, 16 paired blocks): f3a median 222.26 ms (min 217.27, max 240.05); si-2b median 224.95 ms (min 214.77, max 254.68).

**Primary paired analysis, total:** median d +1.61 ms, mean d -1.71 ms [-7.86, +4.44]; R 0.9929, t-interval [0.9669, 1.0196], bootstrap [0.9687, 1.0151]; sign test 9+ / 7−, p = 0.8036; f3a-first 1.0018, si-2b-first 0.9840; exp(δ) 0.9929 [0.9656, 1.0208]; exp(φ) 1.0090 [0.9813, 1.0374]; controls AA b5 0.9458 (-12.39 ms), BB b10 0.9953 (-1.01 ms), BB b15 0.9729 (-5.95 ms), AA b20 0.9671 (-7.42 ms) (largest |ln| 0.0557 against |mean r| 0.0072). Verdict: **no measurable difference**. 1.10 flags: none.

| Metric | R | 95% t-interval | 95% bootstrap | f3a-first | si-2b-first | median d (ms) | mean d (ms) [95% t] | verdict | 1.10 flags |
|---|---:|---|---|---:|---:|---:|---|---|---|
| total | 0.9929 | [0.9669, 1.0196] | [0.9687, 1.0151] | 1.0018 | 0.9840 | +1.61 | -1.71 [-7.86, +4.44] | no measurable difference |  |
| hooks | undefined | | | | | +1.901 | +1.898 [+1.872, +1.925] | ratio undefined (a measurement is zero); see the ms differences | |
| outside_hooks | 0.9844 | [0.9586, 1.0108] | [0.9604, 1.0064] | 0.9932 | 0.9756 | -0.26 | -3.62 [-9.76, +2.51] | no measurable difference |  |
| residual | 0.9835 | [0.9594, 1.0083] | [0.9612, 1.0041] | 0.9901 | 0.9771 | -1.46 | -3.27 [-8.26, +1.71] | no measurable difference |  |
| excl:hook_signature | undefined | | | | | +1.901 | +1.898 [+1.872, +1.925] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:hook_recache | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:export_materials | 1.0707 | [1.0316, 1.1113] | [1.0350, 1.1055] | 1.0524 | 1.0894 | +0.232 | +0.177 [+0.077, +0.277] | measured difference |  |
| excl:mat_batch_build | undefined | | | | | +0.000 | +0.000 [+0.000, +0.000] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:make_material_parse | 0.9880 | [0.9246, 1.0557] | [0.9298, 1.0455] | 0.9410 | 1.0373 | +0.013 | -0.008 [-0.042, +0.026] | no measurable difference | control AA block 20: first / second |
| excl:make_shader_build | 0.9847 | [0.9518, 1.0187] | [0.9557, 1.0143] | 0.9838 | 0.9856 | -0.230 | -0.330 [-1.059, +0.400] | no measurable difference |  |
| excl:make_shader_write_shader | 1.0066 | [0.9380, 1.0802] | [0.9473, 1.0754] | 1.0499 | 0.9650 | -0.193 | +0.046 [-0.359, +0.451] | no measurable difference |  |

Order effect in ms for the zero-rule metrics (φ, Welch 95%): hooks -0.010 [-0.038, +0.018]; excl:hook_signature -0.010 [-0.038, +0.018]; excl:hook_recache +0.000 [+0.000, +0.000]; excl:mat_batch_build +0.000 [+0.000, +0.000].

**Additive mean decomposition (§6.6, arithmetic only):** mean total d -3.91 ms [-10.97, +3.16]; sum check 1.33e-15 ms.

| Component | mean d (ms) | 95% t-interval | share of total difference |
|---|---:|---|---:|
| residual | -5.021 | [-10.790, +0.749] | 1.285 |
| excl:hook_signature | +1.912 | [+1.882, +1.942] | -0.489 |
| excl:hook_recache | +0.000 | [+0.000, +0.000] | -0.000 |
| excl:export_materials | +0.171 | [+0.074, +0.269] | -0.044 |
| excl:mat_batch_build | +0.000 | [+0.000, +0.000] | -0.000 |
| excl:make_material_parse | -0.003 | [-0.035, +0.028] | 0.001 |
| excl:make_shader_build | -0.530 | [-1.363, +0.304] | 0.136 |
| excl:make_shader_write_shader | -0.437 | [-2.154, +1.280] | 0.112 |

**Wrapper overhead (§6.8, estimate, not an upper bound, not subtracted):** f3a 0.1132 ms per export, si-2b 0.1041 ms; difference +0.0091 ms.

**Resource use and file writing (descriptive; outside the §6 analysis).** Median over 20 processes per SDK of the per-process medians over 9 timed exports; paired d is the median over the 16 paired blocks.

| Measure | f3a median (min–max) | si-2b median (min–max) | paired median d |
|---|---|---|---:|
| wall_ms | 222.26 (216.28–240.05) | 224.09 (212.61–254.68) | +1.61 |
| cpu_ms | 421.24 (415.90–432.24) | 418.73 (412.01–433.20) | +1.75 |
| wall_minus_cpu_ms | -198.36 (-202.48–-194.46) | -197.03 (-201.90–-186.86) | -1.60 |
| files_written | 81 (81–81) | 81 (81–81) | +0 |
| wchar_bytes | 3141654 (3141653–3141655) | 3141660 (3141659–3141661) | -6 |
| write_bytes | 3264512 (3264512–3264512) | 3264512 (3264512–3264512) | +0 |
| oublock | 6376 (6376–6376) | 6376 (6376–6376) | +0 |
| nvcsw | 279 (276–283) | 279 (273–285) | -1 |
| nivcsw | 14 (11–18) | 14 (11–18) | +1 |
| majflt | 0 (0–0) | 0 (0–0) | +0 |
| rss_after_mb | 315.66 (313.13–316.04) | 315.66 (314.64–316.25) | -0.09 |

### 5.6 Blender 4.5.17, groups, Batch Materials on

**Absolute total export time** (per-process medians, 16 paired blocks): f3a median 206.05 ms (min 201.74, max 217.69); si-2b median 196.73 ms (min 191.30, max 218.74).

**Primary paired analysis, total:** median d +9.27 ms, mean d +8.57 ms [+5.31, +11.83]; R 1.0435, t-interval [1.0270, 1.0602], bootstrap [1.0290, 1.0586]; sign test 15+ / 1−, p = 0.0005188; f3a-first 1.0423, si-2b-first 1.0447; exp(δ) 1.0435 [1.0261, 1.0612]; exp(φ) 0.9989 [0.9822, 1.0158]; controls AA b5 0.9751 (-5.23 ms), BB b10 0.9911 (-1.72 ms), BB b15 1.0252 (+4.93 ms), AA b20 0.9653 (-7.28 ms) (largest |ln| 0.0353 against |mean r| 0.0426). Verdict: **measured difference**. 1.10 flags: none.

| Metric | R | 95% t-interval | 95% bootstrap | f3a-first | si-2b-first | median d (ms) | mean d (ms) [95% t] | verdict | 1.10 flags |
|---|---:|---|---|---:|---:|---:|---|---|---|
| total | 1.0435 | [1.0270, 1.0602] | [1.0290, 1.0586] | 1.0423 | 1.0447 | +9.27 | +8.57 [+5.31, +11.83] | measured difference |  |
| hooks | undefined | | | | | +3.403 | +3.414 [+3.381, +3.447] | ratio undefined (a measurement is zero); see the ms differences | |
| outside_hooks | 1.0261 | [1.0099, 1.0425] | [1.0118, 1.0410] | 1.0249 | 1.0273 | +5.73 | +5.12 [+1.87, +8.37] | inconclusive (not beyond the same-SDK controls) |  |
| residual | 0.9920 | [0.9771, 1.0072] | [0.9785, 1.0054] | 0.9918 | 0.9922 | -0.84 | -1.60 [-4.59, +1.39] | no measurable difference |  |
| excl:hook_signature | undefined | | | | | +2.076 | +2.081 [+2.062, +2.100] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:hook_recache | undefined | | | | | +1.327 | +1.322 [+1.308, +1.336] | ratio undefined (a measurement is zero); see the ms differences | |
| excl:export_materials | 1.2472 | [1.2298, 1.2648] | [1.2320, 1.2632] | 1.2442 | 1.2501 | +0.421 | +0.428 [+0.399, +0.457] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |
| excl:mat_batch_build | 1.2657 | [1.2481, 1.2836] | [1.2496, 1.2806] | 1.2623 | 1.2691 | +0.394 | +0.389 [+0.367, +0.412] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |
| excl:make_material_parse | 1.0584 | [1.0385, 1.0786] | [1.0414, 1.0769] | 1.0520 | 1.0647 | +0.030 | +0.034 [+0.022, +0.045] | inconclusive (not beyond the same-SDK controls) |  |
| excl:make_shader_build | 4.2797 | [4.1887, 4.3728] | [4.2035, 4.3631] | 4.2469 | 4.3128 | +4.755 | +4.758 [+4.639, +4.877] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |
| excl:make_shader_write_shader | 2.3032 | [2.1799, 2.4334] | [2.1922, 2.4160] | 2.1847 | 2.4280 | +1.149 | +1.160 [+1.069, +1.251] | measured difference | SDK effect exp(delta), order removed; f3a / si-2b, all blocks; f3a / si-2b, f3a first; f3a / si-2b, si-2b first |

Order effect in ms for the zero-rule metrics (φ, Welch 95%): hooks +0.009 [-0.026, +0.044]; excl:hook_signature +0.001 [-0.019, +0.020]; excl:hook_recache +0.001 [-0.014, +0.015].

**Additive mean decomposition (§6.6, arithmetic only):** mean total d +6.50 ms [+2.17, +10.82]; sum check 8.88e-16 ms.

| Component | mean d (ms) | 95% t-interval | share of total difference |
|---|---:|---|---:|
| residual | -3.536 | [-7.573, +0.500] | -0.544 |
| excl:hook_signature | +2.095 | [+2.074, +2.116] | 0.323 |
| excl:hook_recache | +1.335 | [+1.316, +1.354] | 0.206 |
| excl:export_materials | +0.420 | [+0.385, +0.455] | 0.065 |
| excl:mat_batch_build | +0.353 | [+0.304, +0.402] | 0.054 |
| excl:make_material_parse | +0.031 | [+0.020, +0.042] | 0.005 |
| excl:make_shader_build | +4.843 | [+4.711, +4.976] | 0.746 |
| excl:make_shader_write_shader | +0.953 | [+0.219, +1.688] | 0.147 |

**Intended work with Batch Materials on (§6.7):** total +6.50 ms [+2.17, +10.82] = intended +5.80 ms [+4.99, +6.61] + hooks +3.43 ms [+3.40, +3.46] + remainder -2.73 ms [-6.82, +1.36]. Independent estimate of the intended generation: 5 extra builds × 1.380 ms = 6.90 ms (excludes the extra writes). Remainder statement: **remainder difference not established**.

**Wrapper overhead (§6.8, estimate, not an upper bound, not subtracted):** f3a 0.0631 ms per export, si-2b 0.0147 ms; difference +0.0485 ms.

**Resource use and file writing (descriptive; outside the §6 analysis).** Median over 20 processes per SDK of the per-process medians over 9 timed exports; paired d is the median over the 16 paired blocks.

| Measure | f3a median (min–max) | si-2b median (min–max) | paired median d |
|---|---|---|---:|
| wall_ms | 206.05 (201.74–217.69) | 196.34 (191.28–218.74) | +9.27 |
| cpu_ms | 408.34 (402.44–416.18) | 398.21 (394.60–421.19) | +9.87 |
| wall_minus_cpu_ms | -201.85 (-204.39–-196.78) | -201.37 (-206.27–-197.40) | -0.73 |
| files_written | 51 (51–51) | 41 (41–41) | +10 |
| wchar_bytes | 2871090 (2871089–2871091) | 2778374 (2778373–2778375) | +92716 |
| write_bytes | 2953216 (2953216–2957312) | 2850816 (2850816–2850816) | +102400 |
| oublock | 5768 (5768–5776) | 5568 (5568–5568) | +200 |
| nvcsw | 252 (250–255) | 243 (240–247) | +10 |
| nivcsw | 13 (11–17) | 13 (12–15) | +0 |
| majflt | 0 (0–0) | 0 (0–0) | +0 |
| rss_after_mb | 315.68 (313.19–315.97) | 315.63 (314.71–316.33) | -0.11 |

## 6. Every estimate over the 1.10 review flag

Total export time: none of the overall, f3a-first, si-2b-first, exp(δ) or control ratios exceeds 1.10 in any cell.

| Cell | Metric | Estimate | Value | Verdict of that metric |
|---|---|---|---:|---|
| 4.4.0 goofree | excl:make_material_parse | control BB block 10: first / second | 1.2869 | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) |
| 4.4.0 goofree | excl:make_shader_write_shader | control AA block 20: first / second | 1.1012 | no measurable difference |
| 4.4.0 goofree | excl:make_shader_write_shader | control AA block 5: first / second | 1.2026 | no measurable difference |
| 4.4.0 groups-off | excl:export_materials | control AA block 20: first / second | 1.1666 | inconclusive (not beyond the same-SDK controls) |
| 4.4.0 groups-off | excl:make_material_parse | control AA block 20: first / second | 1.1421 | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) |
| 4.4.0 groups-off | excl:make_shader_build | control AA block 20: first / second | 1.1160 | no measurable difference |
| 4.4.0 groups-off | excl:make_shader_write_shader | control BB block 15: first / second | 1.2008 | inconclusive (interval includes 1.0 but reaches beyond the 1.10 review range) |
| 4.4.0 groups-on | excl:export_materials | SDK effect exp(delta), order removed | 1.2795 | measured difference |
| 4.4.0 groups-on | excl:export_materials | f3a / si-2b, all blocks | 1.2795 | measured difference |
| 4.4.0 groups-on | excl:export_materials | f3a / si-2b, f3a first | 1.2660 | measured difference |
| 4.4.0 groups-on | excl:export_materials | f3a / si-2b, si-2b first | 1.2931 | measured difference |
| 4.4.0 groups-on | excl:mat_batch_build | SDK effect exp(delta), order removed | 1.3100 | measured difference |
| 4.4.0 groups-on | excl:mat_batch_build | f3a / si-2b, all blocks | 1.3100 | measured difference |
| 4.4.0 groups-on | excl:mat_batch_build | f3a / si-2b, f3a first | 1.2796 | measured difference |
| 4.4.0 groups-on | excl:mat_batch_build | f3a / si-2b, si-2b first | 1.3411 | measured difference |
| 4.4.0 groups-on | excl:make_material_parse | f3a / si-2b, si-2b first | 1.1018 | measured difference |
| 4.4.0 groups-on | excl:make_shader_build | SDK effect exp(delta), order removed | 4.2585 | measured difference |
| 4.4.0 groups-on | excl:make_shader_build | f3a / si-2b, all blocks | 4.2585 | measured difference |
| 4.4.0 groups-on | excl:make_shader_build | f3a / si-2b, f3a first | 4.2194 | measured difference |
| 4.4.0 groups-on | excl:make_shader_build | f3a / si-2b, si-2b first | 4.2980 | measured difference |
| 4.4.0 groups-on | excl:make_shader_write_shader | SDK effect exp(delta), order removed | 2.3980 | measured difference |
| 4.4.0 groups-on | excl:make_shader_write_shader | control BB block 15: first / second | 1.1066 | measured difference |
| 4.4.0 groups-on | excl:make_shader_write_shader | f3a / si-2b, all blocks | 2.3980 | measured difference |
| 4.4.0 groups-on | excl:make_shader_write_shader | f3a / si-2b, f3a first | 2.3624 | measured difference |
| 4.4.0 groups-on | excl:make_shader_write_shader | f3a / si-2b, si-2b first | 2.4341 | measured difference |
| 4.5.17 groups-off | excl:make_material_parse | control AA block 20: first / second | 1.2622 | no measurable difference |
| 4.5.17 groups-on | excl:export_materials | SDK effect exp(delta), order removed | 1.2472 | measured difference |
| 4.5.17 groups-on | excl:export_materials | f3a / si-2b, all blocks | 1.2472 | measured difference |
| 4.5.17 groups-on | excl:export_materials | f3a / si-2b, f3a first | 1.2442 | measured difference |
| 4.5.17 groups-on | excl:export_materials | f3a / si-2b, si-2b first | 1.2501 | measured difference |
| 4.5.17 groups-on | excl:mat_batch_build | SDK effect exp(delta), order removed | 1.2657 | measured difference |
| 4.5.17 groups-on | excl:mat_batch_build | f3a / si-2b, all blocks | 1.2657 | measured difference |
| 4.5.17 groups-on | excl:mat_batch_build | f3a / si-2b, f3a first | 1.2623 | measured difference |
| 4.5.17 groups-on | excl:mat_batch_build | f3a / si-2b, si-2b first | 1.2691 | measured difference |
| 4.5.17 groups-on | excl:make_shader_build | SDK effect exp(delta), order removed | 4.2797 | measured difference |
| 4.5.17 groups-on | excl:make_shader_build | f3a / si-2b, all blocks | 4.2797 | measured difference |
| 4.5.17 groups-on | excl:make_shader_build | f3a / si-2b, f3a first | 4.2469 | measured difference |
| 4.5.17 groups-on | excl:make_shader_build | f3a / si-2b, si-2b first | 4.3128 | measured difference |
| 4.5.17 groups-on | excl:make_shader_write_shader | SDK effect exp(delta), order removed | 2.3032 | measured difference |
| 4.5.17 groups-on | excl:make_shader_write_shader | f3a / si-2b, all blocks | 2.3032 | measured difference |
| 4.5.17 groups-on | excl:make_shader_write_shader | f3a / si-2b, f3a first | 2.1847 | measured difference |
| 4.5.17 groups-on | excl:make_shader_write_shader | f3a / si-2b, si-2b first | 2.4280 | measured difference |

Flags on `make_shader_build` and `make_shader_write_shader` with Batch on are on the components that carry the intended extra work (f3a builds 6 shader data where si-2b builds 1; 41 against 36 GLSL files). Control-ratio flags are same-SDK process-to-process differences. The flags are review markers only.

## 7. Earlier runs (§6.9): the 27 earlier ratios beside the controlled results

The earlier values are listed, not pooled. Every one is always-first data (f3a timed first), with 1 warm-up and 5 timed exports, under the conditions named in each row; δ and φ are not identifiable in them. "Inside" states only whether the earlier point value lies inside this run's 95% t-interval for the same Blender version and configuration. In the earlier records, "this round" means the F3A-11 corrected Linux validation (its focused F3 run and its two full suites), not this A15 run.

| # | Earlier run | Blender | Configuration | earlier f3a / si-2b median (ms) | earlier d (ms) | earlier ratio | controlled R [95% t] | controlled median d (ms) | controlled f3a / si-2b (ms) | inside |
|---:|---|---|---|---|---:|---:|---|---:|---|---|
| 1 | first run (F3-A, 37 failures) | 4.4.0 | groups, Batch Materials off | 259.4 / 238.0 | +21.4 | 1.090 | 1.0192 [0.9880, 1.0514] | +4.13 | 244.8 / 241.8 | no |
| 2 | first run (F3-A, 37 failures) | 4.4.0 | groups, Batch Materials on | 236.9 / 197.7 | +39.2 | 1.198 | 1.0624 [1.0378, 1.0876] | +13.39 | 230.8 / 219.8 | no |
| 3 | first run (F3-A, 37 failures) | 4.4.0 | Goo-free | 16.1 / 20.7 | -4.6 | 0.776 | 1.0022 [0.9667, 1.0391] | +0.16 | 16.9 / 17.0 | no |
| 4 | first run (F3-A, 37 failures) | 4.5.17 | groups, Batch Materials off | 228.2 / 226.8 | +1.4 | 1.006 | 0.9929 [0.9669, 1.0196] | +1.61 | 222.3 / 225.0 | yes |
| 5 | first run (F3-A, 37 failures) | 4.5.17 | groups, Batch Materials on | 215.9 / 197.8 | +18.1 | 1.091 | 1.0435 [1.0270, 1.0602] | +9.27 | 206.1 / 196.7 | no |
| 6 | first run (F3-A, 37 failures) | 4.5.17 | Goo-free | 16.3 / 20.9 | -4.7 | 0.778 | 1.0197 [0.9829, 1.0580] | +0.12 | 16.5 / 16.4 | no |
| 7 | quiet rerun (A15 only) | 4.4.0 | groups, Batch Materials off | 224.4 / 224.8 | -0.4 | 0.998 | 1.0192 [0.9880, 1.0514] | +4.13 | 244.8 / 241.8 | yes |
| 8 | quiet rerun (A15 only) | 4.4.0 | groups, Batch Materials on | 184.4 / 202.7 | -18.2 | 0.910 | 1.0624 [1.0378, 1.0876] | +13.39 | 230.8 / 219.8 | no |
| 9 | quiet rerun (A15 only) | 4.4.0 | Goo-free | 14.2 / 16.5 | -2.3 | 0.860 | 1.0022 [0.9667, 1.0391] | +0.16 | 16.9 / 17.0 | no |
| 10 | quiet rerun (A15 only) | 4.5.17 | groups, Batch Materials off | 203.3 / 213.1 | -9.8 | 0.954 | 0.9929 [0.9669, 1.0196] | +1.61 | 222.3 / 225.0 | no |
| 11 | quiet rerun (A15 only) | 4.5.17 | groups, Batch Materials on | 179.8 / 194.7 | -14.9 | 0.923 | 1.0435 [1.0270, 1.0602] | +9.27 | 206.1 / 196.7 | no |
| 12 | quiet rerun (A15 only) | 4.5.17 | Goo-free | 13.6 / 17.7 | -4.1 | 0.771 | 1.0197 [0.9829, 1.0580] | +0.12 | 16.5 / 16.4 | no |
| 13 | F3A-10 rerun | 4.4.0 | groups, Batch Materials off | 215.3 / 236.6 | -21.3 | 0.910 | 1.0192 [0.9880, 1.0514] | +4.13 | 244.8 / 241.8 | no |
| 14 | F3A-10 rerun | 4.4.0 | groups, Batch Materials on | 227.3 / 223.1 | +4.2 | 1.019 | 1.0624 [1.0378, 1.0876] | +13.39 | 230.8 / 219.8 | no |
| 15 | F3A-10 rerun | 4.4.0 | Goo-free | 21.2 / 17.9 | +3.3 | 1.187 | 1.0022 [0.9667, 1.0391] | +0.16 | 16.9 / 17.0 | no |
| 16 | F3A-10 rerun | 4.5.17 | groups, Batch Materials off | 191.7 / 198.4 | -6.7 | 0.966 | 0.9929 [0.9669, 1.0196] | +1.61 | 222.3 / 225.0 | no |
| 17 | F3A-10 rerun | 4.5.17 | groups, Batch Materials on | 167.4 / 197.1 | -29.7 | 0.849 | 1.0435 [1.0270, 1.0602] | +9.27 | 206.1 / 196.7 | no |
| 18 | F3A-10 rerun | 4.5.17 | Goo-free | 16.0 / 13.1 | +3.0 | 1.228 | 1.0197 [0.9829, 1.0580] | +0.12 | 16.5 / 16.4 | no |
| 19 | this round: focused F3 run | 4.4.0 | groups, Batch Materials off | 287.9 / 228.3 | +59.7 | 1.261 | 1.0192 [0.9880, 1.0514] | +4.13 | 244.8 / 241.8 | no |
| 20 | this round: focused F3 run | 4.4.0 | groups, Batch Materials on | 244.9 / 220.7 | +24.2 | 1.110 | 1.0624 [1.0378, 1.0876] | +13.39 | 230.8 / 219.8 | no |
| 21 | this round: focused F3 run | 4.4.0 | Goo-free | 27.6 / 17.1 | +10.4 | 1.610 | 1.0022 [0.9667, 1.0391] | +0.16 | 16.9 / 17.0 | no |
| 22 | this round: full suite | 4.4.0 | groups, Batch Materials off | 232.7 / 233.5 | -0.8 | 0.997 | 1.0192 [0.9880, 1.0514] | +4.13 | 244.8 / 241.8 | yes |
| 23 | this round: full suite | 4.4.0 | groups, Batch Materials on | 229.4 / 256.2 | -26.8 | 0.895 | 1.0624 [1.0378, 1.0876] | +13.39 | 230.8 / 219.8 | no |
| 24 | this round: full suite | 4.4.0 | Goo-free | 23.4 / 23.0 | +0.4 | 1.017 | 1.0022 [0.9667, 1.0391] | +0.16 | 16.9 / 17.0 | yes |
| 25 | this round: full suite | 4.5.17 | groups, Batch Materials off | 291.3 / 224.4 | +66.8 | 1.298 | 0.9929 [0.9669, 1.0196] | +1.61 | 222.3 / 225.0 | no |
| 26 | this round: full suite | 4.5.17 | groups, Batch Materials on | 293.6 / 191.5 | +102.1 | 1.533 | 1.0435 [1.0270, 1.0602] | +9.27 | 206.1 / 196.7 | no |
| 27 | this round: full suite | 4.5.17 | Goo-free | 29.9 / 14.8 | +15.2 | 2.028 | 1.0197 [0.9829, 1.0580] | +0.12 | 16.5 / 16.4 | no |

4 of the 27 earlier ratios lie inside the corresponding controlled 95% t-interval; 23 lie outside.

**The three 4.5.17 full-suite observations.**

- Goo-free: earlier 2.028 (29.9 against 14.8 ms, d +15.2 ms). Controlled: R 1.0197 [0.9829, 1.0580], median d +0.12 ms, f3a 16.5 against si-2b 16.4 ms; largest same-SDK control ratio deviation |ln| 0.1191; verdict no measurable difference. Not reproduced: the earlier value lies outside the controlled interval.
- groups, Batch Materials off: earlier 1.298 (291.3 against 224.4 ms, d +66.8 ms). Controlled: R 0.9929 [0.9669, 1.0196], median d +1.61 ms, f3a 222.3 against si-2b 225.0 ms; largest same-SDK control ratio deviation |ln| 0.0557; verdict no measurable difference. Not reproduced: the earlier value lies outside the controlled interval.
- groups, Batch Materials on: earlier 1.533 (293.6 against 191.5 ms, d +102.1 ms). Controlled: R 1.0435 [1.0270, 1.0602], median d +9.27 ms, f3a 206.1 against si-2b 196.7 ms; largest same-SDK control ratio deviation |ln| 0.0353; verdict measured difference. Not reproduced: the earlier value lies outside the controlled interval.

In those three earlier cells the si-2b medians are close to the controlled si-2b levels, while the earlier f3a medians are well above the controlled f3a levels (table above). This design does not establish why. What it does show is that, with order counterbalanced, the two SDKs adjacent in time, no concurrent suite and a settle gate, the earlier magnitudes do not recur.

## 8. Reading against the procedure's hypotheses (measured, not established causes)

- **E (order or environment).** With Batch off and Goo-free, the total verdicts are: 4.4.0 Goo-free: no measurable difference; 4.4.0 groups, Batch Materials off: no measurable difference; 4.5.17 Goo-free: no measurable difference; 4.5.17 groups, Batch Materials off: no measurable difference. The first-position effect on total time: 4.4.0 Goo-free exp(φ) 1.0019 [0.9649, 1.0404]; 4.4.0 groups, Batch Materials off exp(φ) 1.0118 [0.9790, 1.0456]; 4.4.0 groups, Batch Materials on exp(φ) 0.9932 [0.9694, 1.0176]; 4.5.17 Goo-free exp(φ) 1.0273 [0.9903, 1.0656]; 4.5.17 groups, Batch Materials off exp(φ) 1.0090 [0.9813, 1.0374]; 4.5.17 groups, Batch Materials on exp(φ) 0.9989 [0.9822, 1.0158]; every interval includes 1.0. So the data are consistent with E's prediction of ratios near 1.0 for these configurations, but they show no first-position effect that would account for the earlier large ratios. An interval that contains 1.0 is not evidence that no order effect exists.
- **W (intended work).** With Batch on: 4.4.0: total +13.18 ms, intended +6.80 ms, hooks +3.46 ms, remainder +2.91 ms [-1.36, +7.18] (remainder difference not established); 4.5.17: total +6.50 ms, intended +5.80 ms, hooks +3.43 ms, remainder -2.73 ms [-6.82, +1.36] (remainder difference not established). 4.4.0: intended alone 0.52 of the total, intended + hooks +10.26 ms against total +13.18 ms; 4.5.17: intended alone 0.89 of the total, intended + hooks +9.23 ms against total +6.50 ms. W predicted an intended-work difference about as large as the total and a remainder that is not established: the remainder is not established in either version, but the intended work alone matches the total only approximately, and the hooks are a separate part of the difference. This is arithmetic, not attribution.
- **U (additional cost outside the hooks and intended work).** Neither U criterion is met: the remainder interval includes 0 in both versions, and the residual's paired verdict with Batch on is: 4.4.0 no measurable difference; 4.5.17 no measurable difference. This does not show that no additional cost exists.
- **Component-level items for review.** `export_materials` exclusive time in every cell: 4.4.0 Goo-free: R 1.0244 [0.9913, 1.0587], median d +0.018 ms, no measurable difference; 4.4.0 groups, Batch Materials off: R 1.0733 [1.0275, 1.1210], median d +0.229 ms, inconclusive (not beyond the same-SDK controls); 4.4.0 groups, Batch Materials on: R 1.2795 [1.2528, 1.3067], median d +0.442 ms, measured difference; 4.5.17 Goo-free: R 1.0375 [1.0092, 1.0665], median d +0.022 ms, inconclusive (not beyond the same-SDK controls); 4.5.17 groups, Batch Materials off: R 1.0707 [1.0316, 1.1113], median d +0.232 ms, measured difference; 4.5.17 groups, Batch Materials on: R 1.2472 [1.2298, 1.2648], median d +0.421 ms, measured difference. Every "measured difference" verdict outside the total and outside the intended-work components (with Batch on, `make_shader_build`, `make_shader_write_shader` and `outside_hooks`, which contains them): 4.4.0 groups, Batch Materials on `excl:export_materials`: R 1.2795 [1.2528, 1.3067], median d +0.442 ms; 4.4.0 groups, Batch Materials on `excl:mat_batch_build`: R 1.3100 [1.2722, 1.3489], median d +0.430 ms; 4.4.0 groups, Batch Materials on `excl:make_material_parse`: R 1.0838 [1.0565, 1.1117], median d +0.049 ms; 4.5.17 groups, Batch Materials off `excl:export_materials`: R 1.0707 [1.0316, 1.1113], median d +0.232 ms; 4.5.17 groups, Batch Materials on `excl:export_materials`: R 1.2472 [1.2298, 1.2648], median d +0.421 ms; 4.5.17 groups, Batch Materials on `excl:mat_batch_build`: R 1.2657 [1.2481, 1.2836], median d +0.394 ms. Each is below 0.5 ms in median. They lie in exclusive times, which exclude the wrapped hooks; the procedure does not profile below wrapped functions, so their source is not established.
- **Margin note.** In 4.4.0 with Batch on, |mean r| 0.06056 exceeds the largest control |ln| 0.06044 by 0.00013; the verdict rule is met, but narrowly.
- **Cold start (environmental observation).** Sequence 17, the first process after the container restart, is the f3a process of 4.4.0 block 1 (AB) and contains both groups modes; sequence 18 is its si-2b partner. Block 1, groups, Batch Materials off: f3a 293.84 ms, si-2b 244.44 ms, ratio 1.2021 (median ratio of the other 15 blocks 1.0146); groups, Batch Materials on: f3a 297.81 ms, si-2b 262.39 ms, ratio 1.1350 (median ratio of the other 15 blocks 1.0597). As the procedure requires, no block was excluded or reweighted.

## 9. Limitations (procedure §11, unchanged)

- Shared, virtualised Linux container; CPU frequency not readable or fixed; no core pinning.
- Incremental export into a cached project with every material's cache flag cleared; not a first export, Play run or game.
- Two fixtures on bpy 4.4.0 and 4.5.17 as Python modules; not Goo Engine on Windows.
- Wrapper overhead is an estimate, not a bound; it differs between SDKs because si-2b has fewer wrapped calls.
- Four same-SDK control blocks per cell show process-to-process noise; they are not a null distribution.
- Decompositions are arithmetic; nothing below the wrapped functions is profiled.

## 10. Inputs (SHA-256)

- `analysis/a15-controlled-summary.json` `c8cc901d439fc17d0d1f67ce9c50b29b59d11f50fa064b7608a1ad7e47ec45d3`
- `analysis/a15-controlled-samples.csv` `aacdc5e5261c7b43b59056964dbbd7f8af4f0a513ac79fec11b5edaec744c1d4`
- `main-checkpoint/r2/main-checkpoint.json` `8beb2984ffc2daf469f1fdc6b2c0249c70e139288bb4d96d7d5394216b370791`
- `run/main-summary.json` `ccaa10320479f442edebd5bb539ffe567a85ea7133551a94738ad31e2c1cbb10`
- `run/pilot-summary.json` `f83da2cf0f821bdb1f9f8776249b801325ab523234b10f5d1717b7301517185a`
- `run/schedule.json` `0b185b9fe816b7ea825948ef9eb1c40bfa491032319e3c327c7ddab8ef51efc2`
- `main-prereq/prereq-before-main.json` `9356db3181a5958e72857993fe0f4c1d4ef77856a8a19aa8b122015db1db7d57`
- `main-prereq/prereq-before-main-2.json` `11bcdd73acab5f3eb410a2dcec393c90c86f6acb9d882d31ad1cab259dde949a`
- `main-operator.txt` `c00d1196abc2dd47b3b12e4af6a44c689650e3ac6b6e42e74f7edfe2ca693676`
- `earlier a15-timings.json` `54d076a71a074bdf467b92a2d6e5bd7317fe105a4b87f06cbde6922ab8d0e23b`
