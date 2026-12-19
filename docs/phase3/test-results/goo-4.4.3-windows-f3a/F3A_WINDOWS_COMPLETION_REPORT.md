# F3-A Windows completion report (revision 2, final draft for review)

- **Date:** 19 December 2026.
- **Revision:** r2. It applies your ten reporting corrections of
  19 December 2026, each checked again against the evidence (§9), and
  records your decisions D-F3W-1 to D-F3W-4 (§0.1).
  - r1: SHA-256
    `de42907646ae775f48ec3c9350ef467dd5a22b64348399d31e534690aaae6d8e`.
  - The r1-to-r2 diff is kept beside this file (§8).
- **Scope:** the F3-A Windows validation run (A13) and the evidence for
  closing F3 under decision F3A-7.
- **Status:**
  - **F3 is formally closed** under F3A-7, within its approved scope, by
    your decision D-F3W-1.
  - **`FuzionSDK-f3a`** (built from `b7584c2` with patches 0001–0016 and
    0018) is the accepted SDK baseline.
  - **`FuzionSDK-si-2b`** is preserved as the previous accepted baseline.
  - The stable AV TEST installation is unchanged.
  - Gate 2b stays accepted. **Gate 2c is eligible for separate
    authorisation**; nothing for it has started.
  - This report is held in the scratchpad only. It is not yet in the
    repository.
- **Basis:** a read-only review of the sanitized evidence ZIP you supplied,
  compared with:
  - the accepted corrected Linux suites (F3A-11);
  - the accepted Gate 2b R2 Windows run;
  - the committed procedure and design documents at `b7584c2`.
- **What this review did not do:**
  - change any repository file;
  - stage, commit, push or merge;
  - create an archive;
  - delete evidence;
  - rerun any test.

## 0. Summary

| Item | Result |
|---|---|
| Sanitized ZIP and manifest | Verified here: 1,560,045 bytes, SHA-256 `816f6335…c6e3`, 58 entries, 57 of 57 manifest entries match |
| Original ZIP | User-reported, and verified externally (ChatGPT, as you reported); not verified here (§1.3) |
| Suite totals | 5,845 passed, 0 failed, 1 skipped (the documented one), 110 expected stock failures, 240 informational; 0 Fuzion failures, 0 unexpected stock failures |
| Committed §6 required groups | 56 of 56 pass, recomputed independently in Python (also 56 of 56 on both Linux suites) |
| F3 checks | The same 476 ids and statuses as both accepted Linux suites, with 0 status differences |
| Gate 2b regressions | All 5,359 checks that passed in Gate 2b R2 still pass; no id removed; no status changed; same 110 expected-failure ids |
| A1–A14 | Every Windows-applicable criterion passes (§2) |
| A9 previous-SDK identity | 147 of 147 pass under the existing rules. **Raw byte identity: 9 of 147.** The other 138 differ only in one env-map JPEG's stamp metadata, which the existing allowance accepts (§2.5) |
| A15 | Informational. Goo-free total-export ratio 1.183, flagged; cause not established (§4.2) |
| Discrepancies | None in the results. The differences from Linux are explained (§3) |
| Closure blockers | **No technical blocker.** Four procedure defects (P1–P4) are recorded; none affects the result (§5) |
| Decision | **F3 closed** under F3A-7 by your decision D-F3W-1 (§0.1, §6) |

### 0.1 Decisions recorded (19 December 2026)

| Decision | Outcome |
|---|---|
| **D-F3W-1** | **Approved.** You accepted the F3-A technical validation results and closed F3 under F3A-7, with the documented scope limitations and the reporting corrections applied in r2. `FuzionSDK-f3a` becomes the accepted SDK baseline; `FuzionSDK-si-2b` is preserved as the previous accepted baseline; the stable AV TEST installation is unchanged |
| **D-F3W-2** | **Option (a): sanitized evidence only** in the repository. The original Windows ZIP is kept privately. Both hashes and the sanitization provenance are recorded separately (§1.2, §1.3) |
| **D-F3W-3** | **P1–P4 approved in principle**, pending your review of the exact documentation changes. The proposed text is in the integration plan, not applied |
| **D-F3W-4** | **Approved.** The Windows Goo-free ratio of 1.183 is recorded as an informational item, cause not established. No further performance investigation is authorised or required for F3's closure (§4.2) |

**Unchanged by these decisions:**
- H11, C25, C26, C27, C28 and D29 keep their existing dispositions.
- Patch 0017 stays reserved for D29(b1).
- AV TEST compatibility stays deferred, not waived.
- The GPL provenance review stays a release blocker. It now includes
  patch 0018 and the F3-A engine code.

**Not yet authorised:** repository changes, the permanent archive, any
commit, push or merge, and any Gate 2c planning or implementation.

## 1. Evidence verification

### 1.1 The sanitized derivative (verified here)

| Property | Value |
|---|---|
| File | `1e14c186-f3a-validation-sanitized.zip` (upload) |
| Size | 1,560,045 bytes (matches your figure) |
| SHA-256 | `816f6335966dc1cbfe2773df91001572ab5bd403c70d63135f23498facfbc6e3` (matches) |
| Entries | 58 files, no directory entries, no unsafe names; `testzip` clean; 34,186,191 bytes uncompressed |
| Extracted copy | Byte-equal to the ZIP entries |
| `SHA256SUMS` | 57 lines, none malformed, sorted ordinally, LF only with a final LF. 57 of 57 hashes match; no extra or unlisted file |
| `SHA256SUMS` hash | `4625f1834ebf44916a46e88c83b5cbafdb8b8c45f1a731850a5b5a4156d2933c` |

**Inventory:**
- the 53 required files: `results.json`, `RESULTS.md`, `junit.xml`, and
  25 export logs with their 25 `report.json`, for the 12 F3 phases on each
  of the two Fuzion SDKs plus stock `f3_nested`;
- 3 additional stock `stderr.txt` files;
- `PACKAGE-STATUS.txt`;
- `SHA256SUMS`.

**`PACKAGE-STATUS.txt`:**
- COMPLETE, 53 of 53 required files, created `20261219T081426Z`,
  PowerShell 7.7.1;
- it lists the three stderr files;
- it carries the note that `results.json` could not be read because of the
  empty-string key (defect P2, §5).

### 1.2 Sanitization (verified here)

- `%USERPROFILE%` occurs **1,928 times in 50 files**: 1,903 in the 25 logs
  and 25 in the 25 `report.json` files. This matches your figure.
- No `X:\Users\` path remains in any file.
- `results.json`, `RESULTS.md`, `junit.xml`, `PACKAGE-STATUS.txt` and the
  three stderr files contain no substitution.
- The derivative's `SHA256SUMS` was regenerated after the substitution.
  Its hashes for the 50 substituted files are **not** the original
  evidence hashes.

Hashes of the seven files without substitution, in the derivative:

| File | SHA-256 |
|---|---|
| `results.json` | `320db60cb404269107c1125601adfef6b8febff46cfe249878064dfac1368128` |
| `RESULTS.md` | `c6676f6b870b7b795b4f60eb2c392812e09b5bcf053bdd22cdc0a07b8747c8ac` |
| `junit.xml` | `f7a34f53e16f36ad06a497ddc2884395f9fcba8d9894dfabb791653057786865` |
| `PACKAGE-STATUS.txt` | `f7e0c7568a0f39443299ae959732219f6d46fc8755ac3e1ccef544c04326dfaa` |
| three stock `stderr.txt` | listed in the derivative's `SHA256SUMS` |

### 1.3 The original Windows evidence (user-reported and externally verified)

Kept apart from §1.1–1.2, as D-F3W-2 requires.

- **Original package:** `f3a-validation.zip`, 1,716,397 bytes, SHA-256
  `e1ed1243a16c3f82f1f060a853010360f450dec7ecd5905d91d28f76ac89cb56`. It
  stays on Windows, unchanged, and is kept privately (D-F3W-2).
- **Windows record (Step 7 output, as you reported it):** 53 of 53
  required files; 3 additional stock stderr files; 58 ZIP entries; 57 of
  57 manifest entries verified; all 56 copied evidence files equal to
  their originals.
- **Externally supplied verification (ChatGPT, as you reported it):**
  - both the original and the sanitized ZIP hashes verified;
  - both internal manifests verified;
  - the seven unaffected evidence files byte-identical across the two
    packages.
- **What I verified myself:** only the sanitized derivative (§1.1–1.2). I
  do not hold the original ZIP, so I have not verified its hash, its
  manifest or the seven files' identity. My finding that those seven files
  contain no substitution is consistent with that identity but does not
  establish it.

### 1.4 Run identity (from `results.json`)

- **Label and date:** `goo-4.4.3-Goo-Engine`, 2026-12-19T06:49:03Z.
- **Blender:** `4.4.3 Goo Engine` (`goo: true`).
- **SDKs:**
  - Fuzion SDK: `C:\Fuzion\FuzionSDK-f3a`;
  - previous SDK: `C:\Fuzion\FuzionSDK-si-2b`;
  - stock: `C:\Fuzion\TestResults\stock-sdk`.
- **Commits:** `fuzion_commit` and `checkout_commit` are both
  `b7584c2414b560efc45088c633f510880ce19a0f`.
- **Settings:**
  - target `krom`; compile, run and headless on;
  - `stand_in_tools: false`; `skip_world_probes: false`;
  - `cmft_opencl_off: true` (D21).
- **Cases:** 6,196.
  - The recount equals the header: 5,845 pass, 240 info, 110 xfail, 1 skip.
  - 0 duplicate ids, 0 FAIL, 157 phases.
  - `fuzion_failures` 0, `stock_failures` 0.

## 2. Acceptance re-derived

The figures below come from `results.json` alone. Separate Python scripts
recomputed every group and comparison (§8); they are independent of the
PowerShell used in Steps 6 and 7.

### 2.1 Design criteria (`F3_A_DESIGN.md` §6.3)

| # | Windows criterion | Windows evidence | Result |
|---|---|---|---|
| A1 | `FuzionSDK-si-2b`, `shift_cached` stale count recorded; 0 stops for review; 21 of 21 after Clean | **18 of 21 stale**; `fresh` and `again_cached` 21 of 21; after `arm.make.clean()` 21 of 21 ("Clean verified as a workaround without batching on this platform") | Pass |
| A2 | 21 of 21 correct in every step; optimisation target reported | 21 of 21 by oracle and fresh constants in all seven steps (`fresh`, `again_cached`, `shift_cached`, `shift_cleared`, `unshift_cached`, `reshift_cached`, `clean`). Target "all met as measured": `again_cached` writes no material fragment shader; `shift_cached` writes them for the 18 changed materials only (A7 `f3_cache`: 21 / 0 / 18 written) | Pass, target met |
| A3 | Both hooks off before the first export: stale as A1; no stored `\|fzgroups:` | 18 of 21 stale; "no stored signature holds \|fzgroups: in the main export or any of 4 steps"; 21 of 21 after Clean | Pass |
| A4 | Both formats; each cached step equal to fresh except recognised C27; scene file present; correct by oracle | JSON and binary, 19 steps each (38): `correct` 19 + 19. `comparison`, `shader_content`, `no_unexpected_difference`, `fixture`, `dimensions` and `scene_file` pass in all 36 cached steps. `raw_byte_identity` says "NOT byte-identical" in 36 of 36, which is expected. **`c27_recognised` reports all three classifications in all 36, but only C27-A and C27-B occur: C27-A 1, C27-B 24, C27-C 0 in every one** — the same in all 36 records of both Linux suites | Pass |
| A5 | Live-patch emulation equal to fresh and correct; retained-cache behaviour exercised | All three edits: 21 of 21; 46 files equal to fresh within the live-patch scope; no dimension difference. **"Retained-cache behaviour exercised"** in all three: flag set at entry and at the signature check for 18 of 18, 12 of 12 and 15 of 15 changed materials. `FuzionSDK-si-2b` recorded 18 stale in each case | Pass; counts as Windows evidence |
| A6 | No unnecessary rewrites; conservative case and control as specified | 8 steps once each in order; 7 comparisons; 6 `no_shader_rewrite` pass. `again_cached` wrote only two recognised C27-A duplicates. `c27_stability` stable (2, 2, 2). Conservative `F3_Unreached_Mat`: key non-empty, identical-content rewrite (F3A-9). `F3_AmbientOnly_Mat`: key `''`, not written | Pass |
| A7 | The three measurements present | "correctness, content changed and files written recorded separately in all 74 steps" | Pass |
| A8 | Every signature equals `FuzionSDK-si-2b`'s, plus the key only for grouped Shader Info; deep Goo-free material exports | 833 signatures in 147 phases: 657 equal, 176 equal plus `\|fzgroups:` and 64 hex digits. Deep Goo-free material (72 levels, 12 repeats): exported, key `''` | Pass |
| A9 | `regression.previous_fuzion_identical.*` for every phase, strict, no new allowance | **147 of 147 pass** under the existing rules, in the same 147 phases as both Linux suites. **Raw byte identity in 9; in the other 138, one env-map JPEG differs in stamp metadata only**, accepted by the existing allowance (§2.5). No cmft jitter, unexplained difference or other allowance was used | Pass |
| A10a | B-1: two shaders, each correct; predicted sharing on `FuzionSDK-si-2b`; SDK differences only the explicit list | 2 of 2 correct; the predicted sharing appeared (`F3_BatchB_Mat` used `F3_BatchA_Mat`'s data); differences limited to the explicit list | Pass |
| A10b | B-2: pre-edit 21 of 21 on both SDKs; previous SDK stale; new SDK 21 of 21 | Pre-edit 21 of 21 and no shared batch signature on both SDKs. `FuzionSDK-si-2b` **18 of 21 stale**. New SDK: `shift_cached` 21 of 21, live edit 21 of 21 | Pass |
| A10b-ctl | Key on, recheck off: stale | 18 of 21 stale; 18 after the live edit. This shows the recheck itself is needed, as on Linux | Pass |
| A10c | Clean after the B-2 stale state: 21 of 21 | `FuzionSDK-si-2b` 18 of 21 stale, then Clean 21 of 21 ("Clean verified as a workaround for cached Batch Materials on this platform") | Pass |
| A11 | Unit tests (Linux criterion) | Also run on Windows: 298 of 298 unit tests pass, including the 40 new ones (`F3Key` 14, `C27Compare` 8, `F3AcceptanceGaps` 18). `C18Blender`, which skips on Linux, passes on Goo | Pass (Linux-applicable) |
| A11b | Key-to-shader consistency | Main exports: 398 Shader Info materials in 157 phases, every emitted instance in the key with the oracle's and the decoded constants' value. Sub-runs: 1,602 records in 74 steps consistent, with 54 stale records in the controls only. `f3.oracle.main_exports` passes | Pass |
| A12 | Linux suites (Linux criterion) | Already accepted (F3A-11): 0 Fuzion failures on 4.4.0 and 4.5.17 | Pass (accepted earlier) |
| A13 | Windows suite: 0 Fuzion failures, 0 unexpected stock failures, D21 checks pass | 0 and 0. `sdk.cmft_mode`: "recorded off in all 450 exports". The 24 cmft and radiance checks: 20 pass, 4 expected stock failures | Pass |
| A14 | Preservation | `sdk.original_unchanged` (14,180 files). `sdk.previous_fuzion_unchanged` (15,436 files, git clean). `fuzion_copy_intact_after_run`, `previous_fuzion_intact_before_run` and `stock_copy_intact_after_run` pass. 17 patches match; extension and runtime sources current. As you reported them: in Step 5, 49 of 50 fingerprinted folders unchanged, the one change being `FuzionSDK-f3a\.git\index` (anticipated); in Step 7, all 50 other fingerprinted folders and both Git indexes unchanged; the checkout clean at `b7584c2` | Pass |
| A15 | Informational; above 1.10 flagged | Groups, Batch off 0.975; Groups, Batch on 1.096; **Goo-free, Batch off 1.183 (flagged)** | Informational (§4.2) |

### 2.2 The committed procedure's acceptance list (`WINDOWS_M2P2_F3A.md` items 1–9)

| Item | Result |
|---|---|
| 1. Fuzion failures 0, no unexpected stock failure | Met |
| 2. Reproduction counts recorded; none 0 | A1, A3, A10b, A10b-ctl and A10c: 18, 18, 18, 18, 18. No "STOP FOR REVIEW" |
| 3. A2, A4, A5, A10a, A10b, A10c correct in every step | Met: 21 of 21 throughout, 24 of 24 in the change scenes, 2 of 2 in A10a |
| 4. A5 "retained-cache behaviour exercised" | Met in all three cases |
| 5. A8, A11b | Met |
| 6. A9 strict, no new allowance | Met: 147 of 147 under the existing rules (9 raw byte-identical, 138 accepted by the existing JPEG stamp-metadata allowance); no new allowance (§2.5) |
| 7. A14 checks | Met |
| 8. A15 recorded and flagged | Recorded. One flag: `f3.a15.f3_perf_goofree.batch_off`, "ABOVE 1.10 TIMES". It is the only review marker in the run: no "STOP FOR REVIEW", "not exercised" or "TARGET MISSED" |
| 9. F3A-10 (C27) groups and counts | Met: every required count exact (38 steps, 36 of each per-step record, 7 A6 comparisons, 6 `no_shader_rewrite`, stability), 11 control steps, `coverage` and `previous_stale_detected` |

### 2.3 Skip and stderr files

- **The one skip** is `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`:
  "the shadow-map atlas is not modelled by lit_scene_check (this scene is
  checked in Krom)". This is the documented skip, unchanged since M2.
- **The three `stderr.txt` files** are all on the **stock** side, in the
  `krom-cwd` folders of `gameplay_forward`, `gameplay_deferred` and
  `npr_twirl`.
  - Each holds `TypeError: irradianceParsed.irradiance.getFloat32 is not a
    function`, raised in `iron_data_Probe.setIrradiance`. That is stock
    defect **C10**, reproduced on stock as designed:
    `c10.reproduced_on_stock.*` pass, `c10.loader.stock.*` are expected
    failures, and `c10.fixed.*` pass on Fuzion.
  - No `stderr.txt` exists under `fuzion`.

### 2.4 C27 negative controls and the previous SDK

- **11 control steps:** 123 mutations applied, every one rejected.
  - Some controls were reported as not applicable in some steps, each
    stated in the record: `shader_reference_unresolved` 2,
    `reference_to_different_content` 2, `duplicate_not_attributable` 2,
    `light_group_constant_stale` 3.
  - `f3.c27.controls.coverage`: every control was applied and rejected at
    least once (12 cases), and every unmutated pair was accepted.
- **`f3.c27.previous_stale_detected`:** on `FuzionSDK-si-2b`, all 37 cached
  steps with stale materials are rejected by the F3A-10 comparison. **The
  C27 allowance does not hide F3.**
- **No unexpected difference was accepted.** Every
  `no_unexpected_difference` check passes.
- **Classifications in the A4 cached comparisons:** all three (C27-A, -B
  and -C) are reported in each of the 36 records, but only two occur:
  every recorded difference is C27-A (1 per record) or C27-B (24 per
  record); C27-C is 0 in all 36. The counts are the same on both Linux
  suites.

### 2.5 A9: raw byte identity and accepted identity

**The existing rule.** A9 uses the harness's env-map comparison:
- `tools/tests/run_tests.py` line 762, `VOLATILE_STAMP`, names the JPEG
  stamp fields that may differ: `Blender:File`, `Date`, `RenderTime`,
  `Memory`, `PeakMemory`, `Hostname` and `cycles.*_time`.
- `envmap_metadata_only()` (lines 765–787) requires every byte outside
  the JPEG comment segments to be identical, and allows only those stamp
  fields to differ inside them.
- The rule dates from commit `3cf65a9` (13 December 2026, the Phase 2 C10
  fix). F3-A did not add or change it.

**What the records show:**

| Run | Checks | Pass | Raw byte-identical | Stamp-metadata allowance used | Other allowance used |
|---|---|---|---|---|---|
| Windows F3-A | 147 | 147 | **9** | **138** | 0 |
| Linux 4.4.0 | 147 | 147 | 147 | 0 | 0 |
| Linux 4.5.17 | 147 | 147 | 147 | 0 | 0 |
| Gate 2b R2 Windows (precedent) | 135 | 135 | 9 | 126 | 2 |

In Gate 2b R2, the 2 records that used Gate 2b's D26 group-field
allowance also used the stamp-metadata allowance, so 9 + 126 = 135.

- **Windows, the 138:** each has exactly one differing file, an env-map
  JPEG: `env_S2R_World.jpg` 95, `env_World.jpg` 33,
  `env_C20_Sky_World.jpg` 10.
- **The stamp fields that differed:** `Blender:Date` and `Blender:File` in
  all 138; in 46 of them also one or more of `RenderTime` and the
  `cycles.ViewLayer.*_time` fields.

  | Fields that differed | Checks |
  |---|---|
  | Date, File | 92 |
  | Date, File, RenderTime | 22 |
  | Date, File, RenderTime, total_time | 11 |
  | Date, File, RenderTime, synchronization_time, total_time | 8 |
  | five other combinations | 1 each |

- No cmft jitter, unexplained env-map difference or group-field allowance
  appears in any Windows A9 record.

**Two different statements, kept apart:**
- **Accepted identity under the existing rules:** 147 of 147.
- **Raw byte identity:** 9 of 147 on Windows; 147 of 147 on both Linux
  suites.

## 3. Reconciliation with the accepted evidence

### 3.1 Against the accepted Linux suites (F3A-11)

The references:

| Run | `results.json` SHA-256 |
|---|---|
| 4.4.0 | `c7bab36b9ff4f0c179afe9f79d4a711631b16f0ca456921d6f8c52e60dfab0fb` |
| 4.5.17 | `27dbc75e20d12931c1f144910529228a644b74efa7b23093a317e780afbf7df4` |

Both match entries 01 and 02 of the accepted corrected Linux evidence
package.

**What matches:**
- **Ids and statuses:** the same **476 F3 ids** on all three runs, and
  **0 status differences** against either Linux suite.
- **Detail text:** 422 of 476 identical against each Linux suite.
- **Reproduction counts, identical on Windows, 4.4.0 and 4.5.17:** 18 stale
  in A1, A3, A10b, A10b-ctl and A10c, the A10b-ctl live edit, and the three
  A5 previous-SDK cases.
- **A5 retained-cache counts:** 18, 12 and 15, the same on all three.
- **Further identical results:**
  - A2's rewrite targets;
  - A7's `f3_cache` figures (new SDK and previous SDK);
  - A11b's 1,602 sub-run records in 74 steps;
  - the C27 counts per A4 step (C27-A 1, C27-B 24, C27-C 0 in 36 of 36);
  - A6 stability;
  - the 123 rejected mutations;
  - the 37 rejected previous-SDK stale steps;
  - A9's 147 phases (but see §2.5 for raw byte identity).

**The 54 differing details.** The same 54 ids differ against each Linux
suite. Their breakdown differs by version:

| Category | vs 4.4.0 | vs 4.5.17 |
|---|---|---|
| Stale-count wording, by design | 5 | 5 |
| Numbers only | 48 | 47 |
| A15 review flag differs | 1 | 2 |
| **Total** | **54** | **54** |

- **Stale-count wording (5):** `f3.a1.previous`, `f3.a10b.previous`,
  `f3.a10b_ctl`, `f3.a10c.previous` and `f3.a3`, each
  `.shift_cached_stale`. The harness (`tools/tests/run_tests.py`
  3036–3047) wants exactly 18 on the Linux stand-ins, and at least 1 on
  Goo, where 0 stops the run. Windows measured 18, the same number.
- **Numbers only:**
  - **vs 4.4.0 (48):** `f3.a4` 18, `f3.fuzion` 12, `f3.previous` 12,
    `f3.a8` 2, `f3.a15` 2, `f3.a11b` 1, `f3.stock` 1.
  - **vs 4.5.17 (47):** the same, except `f3.a15` 1.
  - What differs: sub-run timings (the Windows sub-runs take 1.9 to 7.0
    times as long as on Linux 4.4.0, median 2.6, over 25 sub-runs); A4
    scene-file sizes (Goo's `LitS2R.json` is about 2.4 KB larger); the
    signature time in A8's deep Goo-free record; and the A8 and A11b totals
    below.
- **A15 review flags:**
  - **vs 4.4.0:** the Goo-free flag differs. Windows 1.183, flagged;
    Linux 1.017, not flagged. The two grouped records are unflagged on
    both (Windows 0.975 and 1.096; Linux 0.997 and 0.895), so they count
    as numbers only.
  - **vs 4.5.17:** the two grouped flags differ. Windows 0.975 and 1.096,
    not flagged; Linux 1.298 and 1.533, flagged. The Goo-free record is
    flagged on both (Windows 1.183, Linux 2.028), so it counts as numbers
    only.

**Totals that need a note, not a correction:**
- **A8:** 833 signatures on Windows, against 820 on Linux 4.4.0 and 821
  on Linux 4.5.17: **differences of 13 and 12**.
  - The 176 grouped Shader Info signatures are the same count on all
    three. The difference is entirely in the signatures equal to
    `FuzionSDK-si-2b`'s: 657 against 644 and 645.
  - Which signatures make up the difference is **not itemised**: the
    package does not hold the reports of the regression phases they come
    from, and this review does not attribute a cause.
  - A8 compares each signature with `FuzionSDK-si-2b`'s **in the same run
    on the same platform**, so every one of the 833 was checked by the
    same rule.
- **A11b:** 398 Shader Info materials on Windows against 397 on both Linux
  suites. The extra one is not itemised either; it was checked by the
  same rule.
- **Base signature text:** in the 25 packaged reports, 382 signatures
  differ from Linux 4.4.0. All 382 become identical when the node-type
  token `CUSTOM` (the stand-in) is replaced by `SHADERINFO` (Goo's native
  node); nothing else differs.
  - **The `|fzgroups:` key itself is identical on Windows and Linux for all
    204 material signatures** in the 12 `fuzion` reports (the SDK that adds
    the key), whether the key is present or empty.
  - This is expected: signatures are compared within a platform, never
    across platforms.

### 3.2 C25 handler recursion: observed on Goo, absent from the Linux records

**Classification rule** (read-only tool `tbcount2.py`, §8):
- An **occurrence** is a traceback header, `Traceback (most recent call
  last):`, on its own line or at the end of another line (after a
  coloured warning ending in `ESC[0m`).
- After it, indented lines are skipped. A traceback is **complete** when
  the first non-indented line that follows at least one indented line
  names an exception (`…Error`, `…Exception`, `…Exit` or `…Interrupt`).
- Otherwise it is **incomplete**: mid-log, or at end of file (EOF).
- This rule is consistent in kind with D-12 Stage 0c's mid-log and EOF
  categories. It is not D-12's tooling, and its counts are not added to
  D-12's totals.

**Counts in the 25 packaged logs:**

| Logs | Header occurrences | Complete RecursionError | Incomplete, mid-log | Incomplete, EOF |
|---|---|---|---|---|
| 12 `fuzion` (`FuzionSDK-f3a`) | 358 | **259** | 95 | 4 |
| 12 `previous` (`FuzionSDK-si-2b`) | 358 | **259** | 95 | 4 |
| stock `f3_nested` | 11 | **8** | 3 | 0 |

- **Reconciliation:** in every log, occurrences = complete + incomplete.
  No complete traceback of any other exception type appears.
- **Per log:** header occurrences range from **4 to 71**; complete
  RecursionError tracebacks from **3 to 50**.
  - r1's "4 to 71 handler tracebacks per log" counted header occurrences,
    incomplete ones included. That wording is corrected here.
- **Per phase:** the two Fuzion SDKs agree in 11 of 12 phases exactly.
  In `f3_perf_groups`, the same 34 occurrences split differently between
  own-line and embedded headers (24/10 against 25/9); the complete and
  incomplete counts are the same.
- **EOF headers:** eight logs end with an incomplete header:
  `f3_batch_control`, `f3_batch_fresh`, `f3_perf_goofree` and
  `f3_perf_groups`, on both SDKs.
- **D-11 and H11 preserved:** the incomplete headers, mid-log and EOF,
  are counted separately. They are not attributed to C25 and not
  reclassified. The EOF headers stay in H11's separate tracking (D-11).
- **Linux:** the logs for the same phases have no line mentioning
  `depsgraph_update_post`. The only traceback is Armory's own
  `sdk_path_update` message at start-up.

**Interpretation:**
- **What was observed:** the F3 acceptance outcomes agree across the
  tested platforms. On Goo (Windows), handler recursion appears in every
  F3 phase on both SDKs; in the Linux records it is absent.
- **What the comparison does not show:** it does not isolate C25
  experimentally. The platforms differ in more than C25: Blender build,
  native Goo nodes against stand-ins, operating system and GPU.
  - It does not show that C25 had no effect on the exports.
  - It does not demonstrate that F3-A's behaviour is causally independent
    of C25.
- The equal counts on the two Fuzion SDKs are an observation about these
  logs, not a controlled measurement of how often C25 fires.
- C25, H11 and D29 stay open; nothing here resolves them.

### 3.3 Against the accepted Gate 2b R2 Windows run

The reference is
`docs/phase3/test-results/goo-4.4.3-windows-si-2b-r2/results.json`
(SHA-256 `02bc891c…71e5`): 5,359 pass, 0 fail, 1 skip, 136 info, 110 xfail,
5,606 cases.

**Same as Gate 2b:**
- **0 ids removed, and 0 status changes** on the 5,606 common ids.
- All 5,359 earlier passes still pass.
- The expected-failure id set is identical: 110 (headless 32, runtime 35,
  C10 43).

**New in F3-A: 590 ids.** All pass, apart from the INFO records among the
476 F3 checks.
- 476 F3 checks.
- 114 others:
  - 25 `export.*.references_complete`;
  - 11 `d13.*.max_lights` for the new phases;
  - per-phase export and regression checks for the F3 phases;
  - 40 new unit tests: `F3Key` 14, `C27Compare` 8, `F3AcceptanceGaps` 18.

## 4. Discrepancies and closure blockers

### 4.1 Discrepancies

**None in the results.** Every Windows–Linux difference is explained in
§3.1, and the Windows–Gate 2b comparison has no regression.

**Reporting errors in r1, corrected in r2:**

| r1 | r2 |
|---|---|
| A9 "no detail mentions an allowance" | Raw byte identity (9 of 147) kept apart from accepted identity under the existing stamp-metadata allowance (138) (§2.5) |
| C27 "lists C27-A, -B and -C"; "one of the three recognised kinds" | All three are reported; only A (1) and B (24) occur; C is 0 (§2.4) |
| "4 to 71 handler tracebacks per log" | 4–71 header occurrences; 3–50 complete RecursionError tracebacks; full reconciliation (§3.2) |
| "C25 did not change F3-A's outcome" | Outcomes agree across platforms; C25 not isolated; no claim of no effect or of independence (§3.2) |
| The 13 extra A8 signatures "come from Goo exporting more materials" | Differences of 13 and 12, not itemised, no cause attributed (§3.1) |
| One breakdown of the 54 details | Separate breakdowns for 4.4.0 and 4.5.17 (§3.1) |
| P1 fallback "uses dictionary-safe access" | The fallback added `-AsHashtable` only; Part B's handling kept separate (§5) |
| "Three procedure defects" | Four, P1–P4 (§0, §5) |
| Original-evidence verification not recorded | External verification recorded apart from my own (§1.3) |
| A15 "15.9 ms"; "generated the same output" | 102.476 and 86.642 ms, difference 15.834 ms; equal file counts, byte identity not established (§4.2) |
| Gate 2c: new SDK "only if an SDK patch is needed"; negative control "on `FuzionSDK-f3a`" | A successor build always in its own folder; the control isolates the `SET_OUTPUTS` omission with Self Shadows active (§7.2) |

### 4.2 A15: Goo-free 1.183 (informational, D-F3W-4)

**The record** (`f3.a15.f3_perf_goofree.batch_off`):

| | `FuzionSDK-f3a` | `FuzionSDK-si-2b` |
|---|---|---|
| Five timed runs (s) | 0.0962392, 0.1024759, 0.1113932, 0.1061973, 0.0967994 | 0.0988259, 0.0866421, 0.0879716, 0.0810196, 0.0807921 |
| Median | **102.476 ms** | **86.642 ms** |
| Range | 96.239–111.393 ms | 80.792–98.826 ms |

- **Difference of medians: 15.834 ms. Ratio 1.1827**, shown as 1.183.
- The two ranges overlap between 96.239 and 98.826 ms.
- **Hook cost** (new SDK, median): `material_signature` 0.076 ms over
  2 calls; no `material_recache` calls. This accounts for about 0.08 ms of
  the 15.834 ms. The rest is not attributed.

**Generated output — counts only:**
- Both SDKs recorded the same counts: 4 materials, 2 exported, 2 shader
  data files, 47 `.glsl` files.
- The timed exports' bytes were **not** compared, so equal counts do not
  establish byte identity of the timed exports. (A9 establishes accepted
  identity for the regression phases' own exports, not for these timed
  runs.)

**Limitations of the record:**
- The new SDK ran first, minutes before the previous one, with 1 warm-up
  and 5 timed runs, not interleaved.
- The procedure (item 8) states that this order cannot separate an SDK
  effect from order or conditions.
- The A15 record holds no power, thermal or background state for the
  laptop.
- It measures export time, not game performance, and it is not an F3
  acceptance criterion.

**Comparison with Linux, kept separate:**
- The uncontrolled Linux records for the same case were 1.017 (4.4.0) and
  2.028 (4.5.17).
- The controlled Linux study (A15-5, accepted) did not reproduce the
  4.5.17 ratios, and found no measurable total-time difference for
  Goo-free and Batch-off configurations.
- No controlled measurement exists on Windows. The controlled Linux
  result does not transfer to Windows.

**Disposition (D-F3W-4, approved):** an informational item, cause not
established. No further performance investigation is authorised or
required for F3's closure.

### 4.3 Dispositions recorded

1. **The procedure defects P1–P4** (§5): approved in principle (D-F3W-3);
   the exact text awaits your review. They affect the procedure only;
   every check they touch was carried out by other means.
2. **Documentation updates and the permanent evidence archive:** proposed
   in the integration plan; none made. The archive holds the sanitized
   derivative only (D-F3W-2).
3. **Limitations outside F3's scope (F3A-7, design §4.2),** unchanged:
   - the running game's live-patch reload (F3A-5);
   - light-mode signatures (§4.3);
   - F3A-9's identical-content rewrites (A6 shows one on Windows, as
     accepted).
4. **Separately tracked, unchanged:**
   - C27 and C28 (candidate stock defects);
   - C25, H11 (including the incomplete headers) and C26;
   - D29 and patch 0017 (reserved);
   - AV TEST checks (deferred, not waived);
   - the GPL provenance review: still a **release blocker**, now
     including patch 0018 and the F3-A engine code.

### 4.4 What the Windows results do not establish

- **The running game's reload after a live patch** (F3A-5). Only the
  export side was emulated.
- **Manual Krom viewing.** F3A-4 makes it unnecessary for byte-identical
  cases; none was done in this run.
- **A controlled Windows timing comparison**, or byte identity of the
  A15 timed exports (§4.2).
- **The original ZIP's hash and manifest**, verified externally but not by
  me (§1.3).
- **Which signatures make up A8's differences of 13 and 12, and the extra
  A11b material.** Their checks pass by the same rule (§3.1).
- **The effect of C25 on F3-A.** Every Goo export has C25 active, and
  the cross-platform comparison does not isolate it (§3.2).

## 5. Procedure defects in `WINDOWS_M2P2_F3A.md`

There are **four**, P1–P4. D-F3W-3 approves their correction in
principle; the exact proposed text is in the integration plan, and none
has been applied.

**Common cause of P1 and P2:**
- `results.json` from every archived Windows run since `m0-final` contains
  empty-string JSON keys: each `gpu_per_adapter[].other_pct` holds one,
  for a GPU engine that reports no type name. Checked with a JSON parser:

  | Run | Empty keys |
  |---|---|
  | m0-final, m1, m1b, m1c | 12 each |
  | m2, m2b, c18, c18b, toon | 18 each |
  | c20, c20b | 42 each |
  | si-2a, si-2a-r2 | 66 each |
  | si-2b-r2 | 78 |
  | F3-A run | 78 |

  The m0 run and the Linux runs have none.
- PowerShell 7.7.1's `ConvertFrom-Json` refuses such a file unless
  `-AsHashtable` is given. Python reads it without difficulty.

### P1. §6 structured-checks block (line 338)

- **Defect:** `$R = Get-Content … -Raw | ConvertFrom-Json` stops on this
  run's `results.json` with "The provided JSON includes a property whose
  name is an empty string, this is only supported using the -AsHashTable
  switch."
- **The committed block's own outcome (kept separate):** it stopped at
  the parse and checked nothing. Step 6's console output is not in the
  package; this outcome is established by:
  - the 78 empty-string keys in this `results.json`;
  - PowerShell 7.7.1 refusing such a file without `-AsHashtable` (Step 6
    offline tests);
  - Step 7's `PACKAGE-STATUS.txt`, which records the same parse
    expression failing on the same file on Windows.
- **Procedure accommodation (Step 6 Part A):**
  - `step6.ps1` runs a second copy of the committed block only when the
    committed block stops with this message.
  - That copy differs from the committed text **in one place only**: line
    4, `ConvertFrom-Json` became `ConvertFrom-Json -AsHashtable`. Every
    other line, field access, group definition, expected count and status
    is the committed text. (PowerShell's member access reads hashtable
    keys, so the committed `$R.cases`-style accesses work unchanged.)
  - That copy produced the result you accepted: 56 of 56 groups, and
    every check present, complete and passed. This review recomputed the
    same 56 groups in Python with the same result.
- **Separate from Part A:** Step 6 Part B is my own read-only
  investigation code. It parses with `ConvertFrom-Json -AsHashtable
  -DateKind String` and uses its own dictionary key handling. It is not a
  copy of the committed block, and its handling is not part of the
  accommodation above.
- **Proposed correction:** add `-AsHashtable` to the parse, exactly as in
  the Part A copy, which is the form that ran on Windows; add a sentence
  explaining why; change no check, count or status.

### P2. §7 packaging block (line 606)

- **Defect:** the same parse. The block catches the exception, writes the
  note, and continues with an empty case list. As a result **it silently
  skips the search for the export logs of failed A9 checks**.
- **Effect in this run:** none. All 147 A9 checks passed, so there were no
  failed-A9 logs to collect; the 25 required logs were packaged.
- **Latent gap:** in a run with a failed A9 check, those logs would be
  missing from the package with only the note to say so. Step 7's offline
  tests showed this (`a9_fail` case).
- **Proposed correction:**
  - the same `-AsHashtable` parse;
  - if the parse still fails, mark the package `INCOMPLETE` rather than
    `COMPLETE` with a note.
  - This changed block has not run on Windows; offline tests come first.

### P3. §7 "What to expect" (line 689)

- **Defect:** it says "`Additional files` is 0 for a clean run".
- **What actually happens:**
  - every `stderr.txt` under the results is added;
  - the stock side reproduces C10 by design in `gameplay_forward`,
    `gameplay_deferred` and `npr_twirl`;
  - a clean run therefore has **3** additional files.
- **Proposed correction:** "`Additional files` lists every `stderr.txt`. In
  a clean run these are the three stock C10 reproductions (stock
  `gameplay_forward`, `gameplay_deferred`, `npr_twirl`); any file under
  `fuzion` is a finding."

### P4. §1 "Update the Fuzion checkout" (Steps 1–2)

- **Defect:** §1 assumes that `git fetch origin` creates `origin/main` and
  that a local `main` exists or can be checked out from it.
- **What the Windows checkout had** (Step 1b):
  - a fetch refspec limited to
    `refs/heads/claude/gifted-franklin-lva7e6`;
  - a detached HEAD;
  - no local `main`.
- **Effect:** with those settings, §1's commands as written would not
  reach `b7584c2`.
- **What was used instead:** Step 2 used an explicit
  `fetch origin refs/heads/main:refs/remotes/origin/main`, created `main`
  with no upstream, and switched to it. The configuration was unchanged.
- **Proposed correction:** fetch `main` by explicit refspec. Then fail
  safely: refuse to continue if a local `main` differs from `origin/main`.
  Keep the fetch-refspec cleanup on Windows a separate maintenance item, as
  you decided.

### Also to update with the corrections

- **Status header** (line 3), "Status: proposed, not yet to be run.":
  replace with a dated record of the run and its acceptance.
- **§6 stderr one-liner:** it checks `fuzion` only, which matches
  acceptance item 1. Add a sentence that stock `stderr.txt` files are the
  C10 reproductions and are reviewed in Step 7's package.
- **§8 wording:** "until F3-A is accepted" and "F3 stays open until you
  accept this run" are now out of date.

## 6. Closure under F3A-7

**F3A-7:** "F3 closes only after the applicable criteria pass, the
remaining limitations are dispositioned and you accept the results."

1. **The applicable criteria pass.**
   - Linux: A1–A12 and A14, accepted (F3A-11).
   - Windows: A1–A11b, A13 and A14 pass (§2).
   - A15 is informational on both platforms.
2. **The remaining limitations are dispositioned:**

   | Limitation | Disposition |
   |---|---|
   | Live-patch reload in the running game (F3A-5) | Excluded from F3's scope; untested; later work (design §7.6) |
   | Light-mode signatures | Excluded; stock-shaped; not F3 |
   | F3A-9 identical-content rewrites | Accepted limitation, shown on Windows as on Linux |
   | A15 Goo-free 1.183 (Windows) | Informational, cause not established; export time only; no further investigation (D-F3W-4) |
   | A9 raw byte identity 9 of 147 on Windows | Accepted identity 147 of 147 under the existing stamp-metadata rule; recorded as two separate figures (§2.5) |
   | C27, C28 | Separately tracked candidate stock defects; F3A-10 conditions met on Windows |
   | C25, H11, C26, D29 | Open and separate. Recursion observed in every Windows F3 phase on both SDKs; its effect is not isolated (§3.2) |
   | Procedure defects P1–P4 | Approved in principle (D-F3W-3); exact text pending your review |
   | Documents and the permanent archive | Sanitized derivative only (D-F3W-2); to follow under a separate authorisation |
   | GPL provenance | Release blocker; now includes patch 0018 and the F3-A engine code |
   | AV TEST | Deferred, not waived |

3. **Your acceptance:** given on 19 December 2026 (D-F3W-1).

**Result:**
- **F3 is closed** under F3A-7, within its approved scope.
- **`FuzionSDK-f3a`** (0001–0016 plus 0018, from `b7584c2`) is the
  accepted SDK baseline.
- **`FuzionSDK-si-2b`** is preserved as the previous accepted baseline.
- As with earlier gates, the documentation and archive merge follows as
  its own authorised step.

**Still for you to decide:**
- the exact P1–P4 text, and the integration plan;
- authorisation for the archive and documentation commits;
- separate authorisation for Gate 2c.

## 7. Position in the six-phase plan and what Gate 2c requires

### 7.1 Where the project stands

| Phase | State |
|---|---|
| 1. Compatibility and feasibility | Complete (feasibility report reviewed) |
| 2. Fuzion 0.1 foundation | Validated on Windows; C13 still outstanding and tracked |
| **3. Fuzion 0.2 NPR lighting** | **In progress** (detail below) |
| 4. Fuzion 0.3 advanced NPR | Not started (Curvature, screen-space, depth, procedural nodes; Twirl was the Phase 2 proof node) |
| 5. Fuzion 0.4 rendering completion | Not started |
| 6. Fuzion 1.0 validation (OVRTEK) | Not started; AV TEST not yet created |

**Phase 3:**
- **Validated:**
  - M0, M1 and M2 Part 1;
  - in M2 Part 2: C18, Toon BSDF (D18) and C20 (orthographic, D19/D20);
  - Shader Info Gate 2a (four outputs) and Gate 2b (D26 light groups).
- **F3-A:** validated on Linux and Windows; **F3 closed** (D-F3W-1).
- **Remaining, as documented** (`PHASE3_PLAN.md` §5 and §9.8,
  `SHADER_INFO_PLAN.md`):
  1. **Gate 2c: Self Shadows,** without Shadow ID.
  2. **Shadow ID (D12)** and, with it, Self and Cast Shadows for Shadow-ID
     materials. In the milestone table this is M4; in §9.8 it is step 4,
     "last".
  3. **M3:** a material's own BSDF light-group masking (masks, shadow
     masks) and Light Info.
  4. **M5:** Phase 3 validation, with an NPR Antivirus-style rig (skinned,
     toon, moving lights), gameplay checks, and frame times at 1, 4 and
     16 lights.
- **Running alongside:**
  - D23 and D24 (pending);
  - C20's perspective-camera cases (open);
  - C25, H11, D29 and patch 0017;
  - C26, C27 and C28;
  - the GPL provenance review (release blocker).
- **What F3's closure changes:** it removes the only blocker on Gate 2c,
  and Shader Info results now hold for incremental and Batch Materials
  exports as well as fresh ones.

### 7.2 What Gate 2c requires

This records requirements; it is not a Gate 2c plan. Planning starts only
with your separate authorisation.

1. **Separate authorisation** (F3A-7: "Gate 2c then becomes eligible for
   separate authorisation").
2. **Baselines:**
   - **`FuzionSDK-f3a` stays unchanged** as the accepted baseline, and is
     the previous SDK for Gate 2c's identity comparisons.
   - **Gate 2c's candidate SDK is built into its own new folder**, even if
     Gate 2c changes only extension files and adds no numbered SDK patch.
   - Patch 0017 stays reserved for D29(b1).
3. **Self Shadows joins `SET_OUTPUTS`** in `nodes/shader_info.py` when it
   reads the shadow sets (design §5). The key and the generator then
   share it.
4. **One F3-style cache case** in Gate 2c's tests (design §5): a
   shadow-set change through the cached paths, Batch Materials included,
   checked by oracle and against a fresh export.
5. **A negative control that isolates the omission:** the Self Shadows
   implementation active, but Self Shadows left out of `SET_OUTPUTS`. The
   F3-style case must then go stale.
   - `FuzionSDK-f3a` cannot show this. Its D25 fallback returns `'1.0'`
     for a linked Self Shadows output, so the generated shader does not
     depend on shadow sets, and leaving them out of the key causes no
     stale shader there.
6. **D25 fallback removed for Self Shadows only.** Materials with Shadow
   ID on keep the warning for both shadow outputs until Shadow ID (D12).
7. **Acceptance** as in `SHADER_INFO_PLAN.md` §7: both Linux suites and a
   full Windows run with D21, each with 0 Fuzion failures, plus
   previous-SDK identity against `FuzionSDK-f3a` and the manual Krom
   record, as for Gates 2a and 2b.
8. **The P1–P3 corrections** would let Steps 6 and 7 of the Gate 2c
   Windows procedure run as committed, without a fallback copy.

## 8. Method and files

All in `/tmp/claude-0/s/417775232687/scratchpad/f3a-win/review/`:

| File | SHA-256 | Purpose |
|---|---|---|
| `analyse.py` | `c3e2e243…68ec` | Groups, totals, comparisons with Linux and Gate 2b (r1) |
| `analysis.txt` | `012deecc…a032` | Its output |
| `tools/tbcount2.py` | `6148a730bc463d470dc7c5e5e89f85f96f49522e002ac025fc621f41c73bf636` | Traceback classification (§3.2) |
| `tbcount.txt` | `9a8ec820a098fe745c6e3c2230f4a290b673ace89276848405836789d940bdbc` | Its output |
| `tools/detail_breakdown.py` | `b7fd56c6dc2b2d3021bfb7f801b53e426e1bc300d00d33ae6170a88ced7a5917` | Per-version breakdown of the 54 details (§3.1) |
| `detail-breakdown.txt` | `f9fa4b92843469d5003c0bfc3a3af54cfdc716b76a4888dc76c30cc7797a232b` | Its output |
| `tools/r2_checks.py` | see `SHA256SUMS-r2` | A9, C27, A8 and A15 figures (§2.5, §2.4, §3.1, §4.2) |
| `r2-checks.txt` | see `SHA256SUMS-r2` | Its output |
| `f3-cases.txt` | | Every F3, `sdk.*` and skip check with its text |
| `detail-diffs.txt` | | The 54 Windows–Linux detail differences |
| `rev/report-r1.md` | `de429076…6d8e` | r1, unchanged |
| `rev/report-r1-to-r2.diff` | see `SHA256SUMS-r2` | The revision diff |
| `in/` | | The extracted ZIP, treated as untrusted data |

- **Read-only:** the tools only read the extracted ZIP, the Linux results
  and the archived Gate 2b R2 results.
- **Repository:** `/home/user/Fuzion` stays on `main` at
  `b7584c2414b560efc45088c633f510880ce19a0f`, clean. No file was changed,
  staged or committed.
- **Evidence:** the uploaded ZIP and every earlier scratchpad record are
  kept.

## 9. Verification of the ten corrections

| # | Correction | Checked against | Result |
|---|---|---|---|
| 1 | A9: 138 with JPEG comment metadata differences, 9 with none | `r2-checks.txt` (every A9 record's `data`) | Confirmed: 9 and 138; 0 other kinds; Linux 147 raw identical |
| 2 | C27: A 1, B 24, C 0 in all 36 | `r2-checks.txt` (36 records on each run) | Confirmed on Windows and both Linux suites |
| 3 | C25: 4–71 occurrences; 3–50 complete; 259, 259, 8 | `tbcount.txt` (25 logs) | Confirmed; occurrences = complete + incomplete in every log |
| 4 | C25 interpretation | §3.2 text against the evidence | Applied; no causal claim remains |
| 5 | A8: 833, 820, 821; differences 13 and 12 | `r2-checks.txt` | Confirmed |
| 6 | Per-version breakdown; A15 flags | `detail-breakdown.txt` | Confirmed: 5/48/1 and 5/47/2 |
| 7 | Part A added `-AsHashtable` only; four defects | `step6.ps1` (line-by-line diff of the two copies) | Confirmed: one changed line; Part B separate |
| 8 | External verification of both packages | Your report | Recorded as externally supplied (§1.3) |
| 9 | A15: 102.476 and 86.642 ms, 15.834 ms | `r2-checks.txt` (recomputed medians) | Confirmed; equal counts kept apart from byte identity |
| 10 | Gate 2c: own SDK folder; isolating negative control | Design §5; Shader Info D25 fallback | Applied (§7.2) |
