# Radiance-map repeat test

Input: `C:\Fuzion\TestResults-c20-0016b\goo-4.4.3-Goo-Engine\fuzion\gameplay_forward\project\build_fuzion_baseline\compiled\Assets\envmaps\env_World_radiance.jpg` (sha256 5b6a34d69406a115...), 6 runs per mode, 24 CPU threads (logical CPU count (Armory's fallback; physical count failed: [WinError 2] The system cannot find the file specified)).

## Verdict

- kraffiti JPEG coding: deterministic (the same .hdr gave the same .jpg 5 times)
- OpenCL off: cmft output (.hdr) identical in all 6 runs
- OpenCL off: radiance JPEGs identical in every run
- export stock: input map matches the input used; every radiance JPEG reproduced by a run
- export fuzion: input map matches the input used; every radiance JPEG reproduced by a run

## cpu

OpenCL device: (none); cmft exit codes ['0']

| mip | different .hdr | different .jpg |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| 2 | 1 | 1 |
| 3 | 1 | 1 |
| 4 | 1 | 1 |
| 5 | 1 | 1 |
| 6 | 1 | 1 |
| 7 | 1 | 1 |
| 8 | (kraffiti scale) | 1 |
| 9 | (kraffiti scale) | 1 |

Mip-0 faces filtered per run (GPU, CPU): (0, 6), (0, 6), (0, 6), (0, 6), (0, 6), (0, 6)

## Exports

- stock (`C:\Fuzion\TestResults-c20-0016b\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseline\compiled\Assets\envmaps`):
  - mip 0: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 1: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 2: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 3: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 4: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 5: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 6: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 7: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 8: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 9: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
- fuzion (`C:\Fuzion\TestResults-c20-0016b\goo-4.4.3-Goo-Engine\fuzion\gameplay_forward\project\build_fuzion_baseline\compiled\Assets\envmaps`):
  - mip 0: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 1: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 2: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 3: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 4: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 5: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 6: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 7: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 8: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
  - mip 9: cpu run 1, cpu run 2, cpu run 3, cpu run 4, cpu run 5, cpu run 6
