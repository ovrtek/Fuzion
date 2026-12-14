# Fixtures: cmft radiance maps from the M1 Windows retest

`env_World_radiance_0.jpg` from four exports of the same world in the M1
Windows retest (Goo Engine 4.4.3, `FuzionSDK-m1b` and the stock SDK copy,
13 December 2026): the `gameplay_forward` and `lit_states` phases, each on
the stock and the Fuzion SDK. Collected by the project owner.

- `gameplay_forward-stock` and `lit_states-fuzion` are byte-identical.
- `gameplay_forward-fuzion` and `lit_states-stock` each differ from them in
  one horizontal cube face of the latitude-longitude map, by at most 2 and 1
  levels. The suspected cause is that cmft filtered that face on the other
  device (OpenCL GPU or CPU thread), inferred from the pattern and cmft's
  source. It is **not experimentally confirmed**: 12 repeat runs on the same
  machine (`tools/baseline/envmap_repeat.py`) gave identical output.
  See `docs/phase3/M1_RETEST_ANALYSIS.md` §9.

Used by `tools/tests/unit_tests.py` (`EnvmapCmftJitter`): the real jitter
must be accepted, and changes that matter must not be.

Provenance: test data from the project owner's run; see docs/PROVENANCE.md.
