# Fuzion Engine
3D Blender Game Engine

Fuzion Engine integrates Goo Engine 4.4.3 (NPR rendering) with ArmorySDK-2026-2 (Armory3D runtime).

## Current status: Phase 2 (Fuzion 0.1 Foundation), runtime baseline pending

- The Blender-side integration is built, and the automated tests pass on Blender 4.4.0 and 4.5.17.
- The Krom build and run, and comparisons with Goo Engine renders, are scripted. They still need one run on a machine that has the Goo Engine and ArmorySDK installations.
- NPR renderer work (Phase 3) starts after that run passes.

| Document or tool | What it is |
|---|---|
| [Phase 2 status](docs/phase2/STATUS.md) | What is done and verified, what is pending, blockers, commands to run |
| [Compatibility matrix](docs/phase2/COMPATIBILITY_MATRIX.md) | Every Goo Engine NPR feature and gameplay system: implemented, partially implemented, not implemented or technically blocked, with verification level |
| [Provenance and licences](docs/PROVENANCE.md) | Origin and licence of every Fuzion component (decision D3) |
| [`docs/phase2/test-results/`](docs/phase2/test-results/) | Regression and parity results (JUnit, JSON, Markdown, images) |
| [`sdk/`](sdk/README.md) | Patch series for ArmorySDK-2026-2 (C1, C2, extension hook) and the fork workflow |
| [`engine/`](engine/) | `fuzion_armory` exporter extension (Goo node support, starting with Twirl) and the `FuzionProbe` test trait |
| [`tools/sdk/`](sdk/README.md) | Build, verify and launch a Fuzion SDK copy; toolchain check |
| [`tools/tests/`](tools/tests/README.md) | Automated stock-versus-Fuzion regression and parity tests |
| [`tools/baseline/`](tools/baseline/README.md) | Headless harness: test scenes, Armory export, optional Krom compile and run |
| [`tools/parity/`](tools/tests/README.md) | Image metrics, analytic references, Goo Engine reference renders |
| [Phase 1 feasibility report](docs/phase1/FEASIBILITY_REPORT.md) | Baseline, NPR inventory, architecture, implementation order |

The original Goo Engine and ArmorySDK installations are never modified. Fuzion works on a version-controlled copy of the SDK (`tools/sdk/make_fuzion_sdk.py`), used from a separate Blender profile (`tools/sdk/fuzion_profile.py`).
