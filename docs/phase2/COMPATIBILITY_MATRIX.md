# Fuzion Engine — compatibility matrix (revised after the Phase 2 Windows validation)

This revision replaces the planning matrix in the Phase 1 report (§7). It covers:

- every Goo Engine 4.4.3 NPR feature found in the source inventory (Phase 1 §5)
- the Armory compatibility issues C1–C28 (C19, C21, C22, C24, C26, C27 and C28
  candidates; C27: a cached export writes duplicate vertex shaders, found by
  F3-A's tests, not fixed; F3-A's A4 and A6 accept only its recognised
  differences, by decision F3A-10; C28: Batch Materials shares shaders between materials whose
  node outputs or properties differ;
  C25 approved and open: Goo Engine's and Armory's handlers re-enter each other,
  reproduced with Goo Engine 4.4.3 and the stock SDK outside the harness; C26: an
  exported object's size lags one export behind its mesh, confirmed in the exported
  data on Goo, its reclassification proposed in `docs/phase3/H11_S2B_DECISION_MEMO.md`),
  the Fuzion defects F1–F3 (F3 CLOSED on 19 December 2026 under F3A-7, within its
  approved scope (decision D-F3W-1): Shader Info light-group constants could outlive
  Armory's build cache. Its correction, F3-A, SDK patch 0018, passed on Linux (Blender
  4.4.0 and 4.5.17, accepted 18 December 2026) and on Windows (Goo Engine 4.4.3: 5,845
  passed, 0 failed, 0 failures on the Fuzion SDK, accepted 19 December 2026);
  `FuzionSDK-f3a` is the accepted SDK. Outside F3's scope and untested: the running
  game's reload after a live patch. *(Updated 19 December 2026, at F3's closure. This
  item read "F3 open: Shader Info light-group constants can outlive Armory's build
  cache; not reproduced through Armory's own export, on stock Blender or on Goo; live
  patching untested. Its correction, F3-A, SDK patch 0018, is implemented; with
  decision F3A-10 (option (a), approved with conditions 18 December 2026) the Linux
  rerun has 0 Fuzion failures on Blender 4.4.0 and 4.5.17; after your review of
  F3A-10, A4's and A6's checks were corrected and the rerun again has 0 Fuzion
  failures on both; that corrected Linux functional validation was accepted on 18
  December 2026, and the controlled A15 timing, informational, on 19 December 2026;
  the Windows run and your acceptance are pending".)*)
  and the harness defects H1–H11 (H11: the harness
  cannot yet see Python errors in Blender logs; its cause is C25. Also under it, as a
  separately counted item (D-11), the headers S0b found in nine phases: "149
  incomplete end-of-log traceback headers, structurally linked by log ordering and
  counts to earlier `depsgraph_update_post[0]` exception-print failures. The
  buffering/release mechanism remains inferred, not experimentally demonstrated."
  The 2,937 mid-log incomplete headers of the same form are recorded separately.
  *(Updated 17 December 2026, after D-12f and D-12g. This item read "the
  incomplete end-of-file traceback headers S0b found in nine phases, 149 in all
  after D-12a's read-only Stage 0, cause unknown".)*)
- the gameplay systems that must keep working

**No feature has been dropped.** Anything not yet built stays listed as *Not
implemented*, with its planned phase.

**Phase 3 M0 update (13 December 2026).** Decisions D7–D12 are approved and
milestone M0 (the lighting test foundation) is implemented. Rows changed by M0
are C9, the new C.2 rows for the sphere integral, light count, influence
radius, soft and contact shadows, and the colour-management, anti-aliasing and
dither rows in C.4. M0 counts as complete only after a Windows run with 0
failures on the Fuzion SDK (`docs/phase3/M0_STATUS.md`).

**M0 validated (13 December 2026).** The Windows retest on the same SDK
reported 526 passed, 0 failed, 0 skipped, 0 failures on the Fuzion SDK, and
you approved M0 as validated. The colour transfer (C9 Standard) and the
sphere integral passed on your GPU; the six frame-time runs rendered on the
RTX 5070 Laptop GPU. Results: `docs/phase3/test-results/goo-4.4.3-windows-m0-final/`;
details: `docs/phase3/M0_STATUS.md` §5. M1 has started.

**Phase 3 M1 update (13 December 2026): implemented, waiting for its Windows
run.** M1 adds the lit-node lighting infrastructure and the Shader to RGB node
(SDK patches 0007–0009, `fuzion.Lights`, `fz_lighting.glsl`). Rows changed by
M1: C.2 (lit-node infrastructure, Shader to RGB, light units, influence radius,
number of lights, ambient, area lights, multiple suns), A (skinning, Preserve
Volume), D (Shader to RGB) and E (forward pass in deferred projects, skinned
lit-node scene, the 16-light frame-time correction). Every changed row stays
*Partially implemented* until the Windows run measures Krom and Goo
(`docs/phase3/M1_STATUS.md`). M1 found that Armory lights at most 4 point and
spot lights without the shadow-map atlas; decision **D13** option (a) is
approved for M2 (`docs/phase3/PHASE3_PLAN.md` §9.1).

**M1 first Windows run (13 December 2026): 4 failures, fixed, waiting for
the retest.** 1,072 passed, 4 failed, 79 expected stock failures. Every
unshadowed Shader to RGB scene matched Goo in Krom, forward and deferred. The
failures: the shadow-map atlas scene lit no point or spot light (new stock
Iron defect **C14**, fixed by SDK patch 0010), and the skinned rig differed
from Goo by 5.4 % of pixels (face normals of the deformed mesh, and back
faces; fixed in the extension and the scene). A third finding, **C15**, is a
stock forward-shader defect avoided in lit-node materials; by your decision
D14 it is not patched in stock materials. The Backface Culling → Two-Sided
mapping for lit-node materials (D15) is approved for M2. Rows changed: B
(C14, C15), C.2 (Shader to RGB, shadows, view vector), E (skinned meshes,
two-sided materials). Details: `docs/phase3/M1_RETEST_ANALYSIS.md`; the
retest builds `FuzionSDK-m1b` (`docs/phase3/WINDOWS_M1_RETEST.md`).

**M1 Windows retest (13 December 2026): the 4 failures are fixed; 2
explained identity failures; waiting for one more run.** 1,114 passed,
2 failed, 79 expected stock failures, 35 informational.
- The atlas scene now lights all its point and spot lights in every state.
- The skinned rig matches Goo: 0.033 % of pixels over threshold.
- The 2 failures are cmft's radiance maps, which differ between exports by
  at most 2 levels inside one cube face. cmft shares the faces between the
  GPU and the CPU threads by timing. This is a harness defect (**H3**),
  corrected in the test harness only, so `FuzionSDK-m1b` is reused.

**M1 final Windows run (M1c, 13 December 2026): 0 Fuzion failures; M1
VALIDATED and closed on your approval.** 1,130 passed, 0 failed, 0 skipped,
79 expected stock failures, 36 informational, 0 unexpected stock failures
(SDK `FuzionSDK-m1b` built from Fuzion commit `fe65b64`; test harness at
`28f6511`; `docs/phase3/M1_STATUS.md` §11).
- Every unshadowed Shader to RGB scene and the skinned rig match Goo in
  Krom (worst mean ΔE_OK 0.127, at most 0.033 % of pixels over threshold).
- All 36 identity comparisons were byte-identical, radiance maps included.
- Rows validated by this run are marked *Implemented* below. Rows that still
  have open parts stay *Partially implemented*, with what is missing.
- **Still open, not resolved by M1:** the shadowed scenes' Goo comparisons
  (INFO, M2) and the Principled scene (D10).
- H3's suspected cause (cmft's GPU/CPU split) is **not experimentally
  confirmed**: 12 repeat runs on your machine gave identical output.

**M2 authorised (13 December 2026):** D13 option (a), D15 (camera culling
and two-sided shadows) and shadow parity, with Shader Info and Toon BSDF as
planned (`docs/phase3/PHASE3_PLAN.md` §5, §9).

**M2 part 1 (14 December 2026): implemented, waiting for its Windows run.**
M2 is built in two parts (`PHASE3_PLAN.md` §9.4), so the shadow work is
checked on your machine before Shader Info builds on it. Part 1 adds:
- shadow parity in lit-node materials: Goo's shadow bias (patch 0011 and
  `fz_shadows.glsl`), with the stock defects C16 and C17 and the Fuzion
  defect F1 worked around in the Fuzion light code;
- D13 option (a) as SDK patch 0012 (Max Lights without the atlas in
  lit-node projects);
- D15 as SDK patch 0013 (Backface Culling decides the camera pass; the
  shadow pass draws both sides), and the fix for the new defect F2.

Rows changed: B (new C16, C17, C18, F1, F2), C.2 (shadows, number of
lights; new row for Goo's sun cascade fade) and E (two-sided materials,
frame times). Goo's shadow model was checked against the real Goo renders of
your M1 retest: the point and spot shadows match it, and the sun's could not
be judged there because M1's Goo sun shadows were coarse (`M2_STATUS.md`
§2.4). Every changed row stays
*Partially implemented* until the Windows run measures Krom and Goo
(`docs/phase3/M2_STATUS.md`). **The M1 shadow comparisons are not treated as
resolved:** the shadowed scenes now have pass marks, and only the Windows run
can show that Krom matches Goo. Part 2 (Shader Info, Toon BSDF, per-node
light groups, Self Shadows provisional) follows; M2 is complete only when
both parts pass on Windows with 0 Fuzion failures.

**C18 proposal (14 December 2026), documentation only.** Stock defect C18
(orthographic clip planes) is analysed in `docs/phase3/C18_PROPOSAL.md`, with
a demonstration script (`tools/investigations/c18_ortho_planes.py`). Its lens
shift part is now measured, and a candidate stock defect C19 (deferred
lighting with an orthographic camera) is recorded. Nothing was implemented: no
SDK patch, no change to the M2 SDK or the test scenes. Rows changed: B (C18
updated, C19 added). The correction (D16, with the lens shift as the separate
D17) was approved the same day for M2 part 2, on condition that part 1 passes
on Windows.

**M2 part 1 validated (14 December 2026).** The rerun on the same SDK
(M2b) reported 1422 passed, 0 failed, 1 skipped (the documented atlas
limitation of the GLSL check), 81 expected stock failures, 40 informational,
0 failures on the Fuzion SDK, and you approved part 1's closure. Validated
configuration: `FuzionSDK-m2` built from commit `713e3ef`, test code at
commit `0e55e1f`, Goo Engine 4.4.3, Krom on Direct3D 11 on the RTX 5070
Laptop GPU. H4 is confirmed fixed. Rows changed: H4, shadows and two-sided
materials (now *Implemented*, with the shadow-edge approximation kept as a
documented limitation) and the number of lights (D13 validated; still
*Partially implemented* against Goo's 128). Results:
`docs/phase3/test-results/goo-4.4.3-windows-m2b/`; details:
`docs/phase3/M2_STATUS.md` §11. **Part 2 is authorised:** Shader Info, Toon
BSDF, per-node light groups, Self Shadows and the C18 correction (patch
0014). The licensing review stays a release blocker.

**M2 part 2, step 1: the C18 correction (14 December 2026), implemented,
waiting for its Windows run.** SDK patch 0014 and Fuzion's two opt-in
project settings (D16 orthographic clipping, D17 lens shift) are built as one
separate commit, with fourteen new test scenes. Rows changed: B (C18). C18
stays *Outstanding* for stock Armory and for Fuzion projects with the
settings off (the default) or without Goo-node materials. Details:
`docs/phase3/M2_STATUS.md` §13; Windows steps:
`docs/phase3/WINDOWS_M2P2_C18.md`. Shader Info, Toon BSDF, per-node light
groups and Self Shadows follow. C19 stays a candidate; no fix is authorised.

**D18, Toon BSDF (14 December 2026), approved with a restricted scope, not
implemented.** Drawn as Goo's Diffuse BSDF only in projects that already
contain Goo-specific material nodes; Goo-free projects, Toon-only projects
and AV TEST stay byte-identical to stock. Its own SDK patch (0015) and
commit, built after the C18 Windows run is accepted. Row changed: C.2 (Toon
BSDF). Part 2's next step, Shader Info with per-node light groups and Self
Shadows without Shadow ID, proceeds separately (`PHASE3_PLAN.md` §9.8).

**C18 Windows run 1 (14 December 2026): 14 failures, fixed in the test
harness; C18 still provisional.** 2,000 passed, 14 failed, 1 documented
skip, 87 expected stock failures, 52 informational on `FuzionSDK-c18`
(checkout `35b97e6`). The exported and run-time camera values, Get Camera
Scale, the Goo renders and the shadow twins passed in real Krom and Goo.
Two failures were harness defect H5 (run-time checks asked of export-only
scenes). The other twelve were a stock defect, C20: Armory's World
background (a sky sphere) cannot fill an orthographic view, so forward
images kept earlier frames and a ring of world colour showed, also over
panels. Predicted from Iron's own mesh, the ring matches your captures to
the pixel. Fix (harness only, `FuzionSDK-c18` reused): the C18 scenes use
Armory's Clear background, and a new scene pair measures C20. Rows changed:
B (C18 status, new C20, new H5). Toon BSDF, Shader Info, per-node light
groups and Self Shadows wait for the C18 retest. Results:
`docs/phase3/test-results/goo-4.4.3-windows-c18/`; details:
`docs/phase3/M2_STATUS.md` §13.2–13.3.

**C20 design proposal (14 December 2026): proposal only, nothing
implemented.** `docs/phase3/C20_PROPOSAL.md` recommends a full-screen world
pass for orthographic scene cameras (approach A), behind a project setting
that is off by default and honoured only in Goo-node projects (decisions
D19 and D20 pending). New measurements (`tools/investigations/c20_world_background.py`)
correct the C20 row: perspective cameras with a short far plane that look
down are affected too. Rows changed: B (C20 corrected, new candidate C21,
new harness defect H6).

**C18 validated (14 December 2026).** Your retest on the same SDK
(`FuzionSDK-c18` from `35b97e6`, test code `7a88bc7`): 2,105 passed, 0
failed, 1 documented skip, 88 expected stock failures, 0 failures on the
Fuzion SDK, 0 unexpected stock failures. You approved C18's closure. H5 is
confirmed fixed, and C20 is reproduced in forward and deferred Krom (it stays
an open stock defect). `FuzionSDK-m2` and `FuzionSDK-c18` are kept unchanged
as validated baselines. D19 and D20 (C20, patch 0016) are approved; Toon
BSDF (patch 0015) and C20 (patch 0016) come next, each in its own commit
with its own Windows acceptance. Rows changed: B (C18 validated, C20
reproduced and fix approved, H5 confirmed, H6 timing). Results:
`docs/phase3/test-results/goo-4.4.3-windows-c18b/`; details:
`docs/phase3/M2_STATUS.md` §13.6–13.7.

**Toon BSDF built (D18, SDK patch 0015; 14 December 2026), awaiting Windows
acceptance.** In projects that already contain Goo-specific material nodes,
a Toon BSDF is drawn as Goo draws it (a Diffuse BSDF with the node's colour,
clamped to ≥ 0, and normal); such Toon materials can look different from
stock Armory. Goo-free projects, Toon-only projects included, stay
byte-identical to stock. Patch 0015 changes `node_meta.py` and the
material-signature line of `exporter.py` (so Armory's build cache rebuilds a
Toon material when the project gains or loses Goo-node materials); it is its
own commit, with no part of the C20 fix (patch 0016, next). New scenes
`identity_toon_*` and `lit_s2r_toon_*`; fourteen earlier scenes are compared
byte for byte with the validated `FuzionSDK-c18`; AV TEST is checked on your
machine with `tools/investigations/project_identity.py`. Rows changed: C.2
(Toon BSDF), D. Details: `docs/phase3/M2_STATUS.md` §14; Windows steps:
`docs/phase3/WINDOWS_M2P2_TOON.md`.

**C20 World background built (D19, D20, SDK patch 0016; 14 December 2026),
awaiting Windows acceptance.** A new Fuzion project setting, off by default,
*Fill the World Background for Orthographic Cameras (C20)*: in a project
with Goo-node materials, the World background and an orthographic camera,
orthographic scene cameras draw the World with a full-screen pass at the far
plane that fills only the pixels no geometry covers (no depth write). Its
own commit, after the Toon step and with no part of it; the Toon step keeps
its own Windows run (from the Toon commit). Goo-free projects, AV TEST
included, perspective cameras and Play in viewport keep stock behaviour;
**the perspective-camera cases of C20 stay open.** New scenes
`lit_s2r_orthofill*` (including a vignette post-process and a shadowed
scene), `_orthoworld{shift,shiftonly,off}_*`, `_orthosky_*`, `_orthoenv*`
and the frame-time scenes `perf_world_*`; three setting-off
scenes are compared byte for byte with `FuzionSDK-toon`. Rows changed: B
(C20, new candidate C22). Details: `docs/phase3/M2_STATUS.md` §15; Windows
steps: `docs/phase3/WINDOWS_M2P2_C20.md`.

**Decisions after C20 run 1 (14 December 2026).** Toon BSDF (D18): the
automated Windows validation is **accepted and closed**; AV TEST's own check
is **deferred, not waived**, until AV TEST exists. **D21 approved:** the C20
retest and later acceptance runs export with cmft's OpenCL off in the test's
own Blender profile and require every radiance map byte-identical; a pass
establishes compatibility with cmft on the CPU, not with Armory's default
OpenCL path (`docs/phase3/M2_STATUS.md` §15.12). **D22:** a design proposal
for C23 is approved, its implementation is not
(`docs/phase3/C23_PROPOSAL.md`); C23 stays an independent stock defect. C20
retest authorised on `FuzionSDK-c20-0016`. Rows changed: B (H3, C23), C.2
(Toon BSDF).

**Toon BSDF Windows run (14 December 2026): passed, awaiting your closure
decision.** On `FuzionSDK-toon-0015` (commit `c310395`): 2,266 passed, 0
failed, 1 skipped, 89 expected stock failures, 0 failures on the Fuzion SDK.
All 13 `toon.*` checks, the Krom and Goo comparisons of `lit_s2r_toon_*`
(Krom vs Goo worst mean ΔE_OK 0.0402, 0.0 % over threshold) and all 14
comparisons with `FuzionSDK-c18` passed. *(Accepted and closed on 14
December 2026, see above.)* Results:
`docs/phase3/test-results/goo-4.4.3-windows-toon/`; `M2_STATUS.md` §14.8.

**C20 Windows run 1 (14 December 2026): 78 failures, none caused by patch
0016; fixed in the test code, retest pending.** On `FuzionSDK-c20-0016`
(commit `35a7a07`): 3,801 passed, 78 failed (76 on the Fuzion SDK, 2 on the
stock copy). Three causes: the new stock defect **C23** (Film > Transparent
names a radiance map that is never written, so the world never loads; 32
failures, 28 of them consequences), the harness defect **H8** (`compiled.inc`
with Windows line endings; 22 identity failures) and three radiance maps
that cmft wrote differently for identical input (H3, decision **D21**
proposed), and in the open-view scenes the fixture defect **H7** (the
environment image was written sRGB-encoded; 4) and the harness defect **H9**
(three assumptions that do not hold for those scenes; 18). The retest
reuses `FuzionSDK-c20-0016` (`docs/phase3/WINDOWS_M2P2_C20_RETEST.md`). Rows
changed: B (C20, new C23, H3, new H7–H9). C20 stays *awaiting acceptance*.
Results: `docs/phase3/test-results/goo-4.4.3-windows-c20/`; `M2_STATUS.md`
§15.8–15.11.

**C20 Windows run 2 (c20b, 15 December 2026): passed; D19/D20 CLOSED
under D21, on your approval.** On `FuzionSDK-c20-0016` (built from
`35a7a07`, reused unchanged), test code `2d70756`, with cmft's OpenCL off:
3,943 passed, 0 failed, 1 skipped (documented), 102 expected stock
failures, 99 informational, 0 failures on the Fuzion SDK, 0 unexpected
stock failures. **D21 accepted** for the deterministic CPU configuration:
OpenCL off in all 227 exports, 1,298 of 1,298 radiance maps byte-identical
in 122 export pairs, both six-run CPU repeats identical, kraffiti
deterministic. It does not establish reproducibility under Armory's
default OpenCL path. **Toon D18 is closed** as well. Not resolved by this:
C20's perspective-camera cases, and stock C20 wherever the setting is off;
C21, C22, C23 (D23 and D24 not approved), C24; AV TEST's checks (deferred,
not waived); the GPL provenance review (a release blocker). Next: Shader
Info (`docs/phase3/SHADER_INFO_PLAN.md`, for review). Rows changed: B (C20,
H3), C.2 (Toon BSDF). Results:
`docs/phase3/test-results/goo-4.4.3-windows-c20b/`; `M2_STATUS.md` §15.14.

**Shader Info gate 2a (15 December 2026): implemented, tested here, not
validated.** D25 and D26 approved; D26 is for gate 2b. Gate 2a builds four
of Shader Info's five outputs (Diffuse Shading, Cast Shadows, Half-lambert
factor, Ambient Lighting) with Goo's quirks, in the Fuzion extension only:
**no SDK patch** (still 16), so the Windows run builds a new SDK folder,
`FuzionSDK-si-2a`. The D25 fallbacks (Self Shadows → no shadow; light
groups not applied; Shadow ID ignored by Cast Shadows) each give an export
warning naming the material and the node, and stay *Not implemented*.
Every scene that existed before gate 2a (105) must export byte for byte as
on `FuzionSDK-c20-0016`. Rows changed: C.1 (Shader Info), C.2 (Half-Lambert,
custom toon lighting, cast/self shadows, Shadow ID, per-node light groups,
ambient), B (C21). Details: `M2_STATUS.md` §16; Windows steps:
`docs/phase3/WINDOWS_M2P2_SI_2A.md`.

**Shader Info gate 2a, Windows run 1 (15 December 2026): not accepted.**
4,948 passed, 15 failed (all on the Fuzion SDK), 1 documented skip, 109
expected stock failures, on `FuzionSDK-si-2a` (`e4b8e89`), D21 on. Every
Shader Info rendering comparison that gates passed (Krom vs Goo, Krom and
Goo vs the analytic reference, GLSL vs the analytic reference, toon
thresholds, negative controls), as did 104 of 105 previous-SDK comparisons,
D21 and the radiance maps. 14 failures came from the D25 light-group
warning: the exporter compared stored group bits with Goo's source default
`(0, 0, 0, 1)`, and your Goo Engine 4.4.3 stores the default group as
`(0, 0, 0, -2147483648)`. Fixed in the exporter (`7094a92`): Goo's named
groups decide. 1 failure was a harness gap, new **H10**, fixed in the
harness (`6d0a772`). The retest needs a new SDK folder,
`FuzionSDK-si-2a-r2` (`docs/phase3/WINDOWS_M2P2_SI_2A_R2.md`). Rows changed:
B (new H10, C21), C.1 (Shader Info), C.2 (per-node light groups). Results:
`docs/phase3/test-results/goo-4.4.3-windows-si-2a/`; `M2_STATUS.md` §16.9.

**Shader Info gate 2a, Windows run 2 (R2, 15 December 2026): automated
validation accepted; formal closure pending the manual Krom record.** 4,970
passed, 0 failed, 1 documented skip, 109 expected stock failures, 0
failures on the Fuzion SDK, on `FuzionSDK-si-2a-r2` (`94878f8`), D21 on,
`FuzionSDK-c20-0016` as the previous SDK. All 15 run 1 failures are
resolved. You accepted the D25 exporter correction, H10, all 105
previous-SDK comparisons, D21 (CPU cmft path only) and the Shader Info
rendering comparisons. Your Goo Engine's light-group script was confirmed to
use `mask = 1 << (bit % SIZEOF_INT)`. **Gate 2a is not formally closed:**
`krom-notes.txt`, the record of what the live Krom windows showed, was not
in the package. That is an outstanding manual validation requirement, not
a test failure (`docs/phase3/WINDOWS_M2P2_SI_2A_KROM_VIEW.md`). Gate 2b
(D26) is not started until gate 2a is closed. Rows changed: B (H10, C21),
C.1 (Shader Info), C.2 (Half-Lambert, toon lighting, cast/self shadows,
per-node light groups, ambient). Results:
`docs/phase3/test-results/goo-4.4.3-windows-si-2a-r2/`; `M2_STATUS.md` §16.12.

**Shader Info gate 2a CLOSED (15 December 2026).** Your manual Krom record
(`krom-notes-si-2a-r2.txt`, made with `WINDOWS_M2P2_SI_2A_KROM_VIEW.md`): all
eight Shader Info scenes showed their geometry, changed lighting and closed
normally with exit code 0, with no error; the results and SDK preservation
checks passed. You formally accepted and closed gate 2a. Visual parity
rests on R2's automated comparisons. The D25 fallbacks stay **Not
implemented**. Gate 2b (D26) authorised; its plan comes first
(`SHADER_INFO_PLAN.md` §14). Rows changed: C.1 (Shader Info), C.2
(Half-Lambert, toon lighting, cast/self shadows, ambient, per-node light
groups). `M2_STATUS.md` §16.13.

**Shader Info gate 2b (15 December 2026): plan approved with D26, D27 and
D28; implemented and tested here; not validated.** Shader Info nodes follow
Goo's light groups (`SHADER_INFO_PLAN.md` §14.1 rules 1 to 6): a light
outside the node's light groups gives it nothing; one in its light groups
but not its shadow groups lights Diffuse Shading and Half-lambert factor
and is left out of both sums of Cast Shadows. Group bits are Fuzion's own
canonical numbering (D26: names of exported lights sorted by Unicode code
point, default group at bit 127, your build's bit formula), so exports do
not depend on Goo's session-dependent numbering; stale stored bits get a
warning. A material's own BSDF lighting does not follow its groups yet
(Phase 3 M3): the export log says where Goo would differ, in every project
(D27; no exported file changes). The D25 light-group fallback and its
warning are removed (D28); Self Shadows and Shadow ID keep theirs. **No SDK
patch** (still 16): new SDK folder `FuzionSDK-si-2b`, with
`FuzionSDK-si-2a-r2` (the accepted baseline until gate 2b is accepted) as the
previous SDK. **Light groups stay *Not implemented* in the rows below until
gate 2b's Windows acceptance.** **Windows run 1 (15 December 2026): 3
failures, all in the test code; not accepted.** A state check expected the
light in no group to change Krom's picture (unchanged is Goo's rule 1), and
the session comparison compared the world's env map JPEG byte for byte
although Blender stamps it per session; fixed in `f3c9c1c` (tools only),
retest R2 with the same SDK (`M2_STATUS.md` §17.9). Rows changed: C.1 (Shader Info), C.2
(per-node light groups, the light-group rows, Half-Lambert, custom toon
lighting; new row: more than 127 named groups), B (C7). Details:
`M2_STATUS.md` §17; Windows steps: `docs/phase3/WINDOWS_M2P2_SI_2B.md`.

**Shader Info gate 2b, Windows R2 (15 December 2026): accepted; gate 2b
CLOSED.** 5,359 passed, 0 failed, 1 documented skip, 110 expected stock
failures, 136 informational, 0 failures on the Fuzion SDK, exit code 0, on
`FuzionSDK-si-2b` (built from `c341804`, reused), test code `97a69e5`, D21
on, `FuzionSDK-si-2a-r2` as the previous SDK. The 3 run 1 failures are
resolved, and so are the following:

- the light-group comparisons, forward and deferred (Krom vs Goo worst
  mean ΔE_OK 0.6791 and worst 0.8358 % of pixels over threshold, limits
  1.0 and 1 %; the smallest margin of the gate, matched by the generated
  shaders themselves);
- the per-light contributions with all four sources;
- Goo's own session bits;
- 3 different real Goo numberings across export sessions with
  byte-identical exports (Blender's JPEG stamp fields allowed);
- the stale-bits checks, the negative controls, D27 and D28;
- 135 of 135 previous-SDK and 145 of 145 stock-identity comparisons;
- D21: 2,992 of 2,992 radiance maps.

Your manual Krom record (three scenes, 300-frame hold, about 8 seconds
per state, exit code 0, no artefact or error) was made in the same
procedure, and the results folder was unchanged. You formally accepted
and closed gate 2b.

- **Implemented and Windows-validated:** light groups in Shader Info.
- **Still *Not implemented*:** a material's own BSDF light-group masking
  (Phase 3 M3; the D27 warning is validated), Self Shadows (gate 2c, not
  authorised) and Shadow ID.

New defect **H11** (open): the export logs show Goo Engine's own
light-group script overflowing Python's recursion limit in the export
processes; no result was affected. *(Corrected 16 December 2026: this said
"while the harness builds the group scenes", which the logs do not
establish.)* `FuzionSDK-si-2b` is the
accepted gate 2b baseline.

- **Rows changed:** C.1 (Shader Info), C.2 (per-node light groups, the
  light-group rows, Half-Lambert, custom toon lighting, cast/self
  shadows), B (H11).
- **Results:** `docs/phase3/test-results/goo-4.4.3-windows-si-2b-r2/`;
  `M2_STATUS.md` §17.11.

**H11 diagnostics, S0 (local part) and S1 (16 December 2026).** You
approved diagnostics S0–S4 with no fix (D29 not authorised). S1, on stock
Blender 4.4.0 and 4.5.17, with a stand-in for Goo's handler written from
its behaviour and Armory's real handler:

- **Confirmed (stand-in):** the two `depsgraph_update_post` handlers
  re-enter each other to Python's recursion limit on any Material or
  Light edit. Neither loops alone.
- **Confirmed effects (stand-in):** the innermost failed write is left
  half done; Armory's cache flag can stay set on edited data; some
  failures print only a header.
- **Inconclusive:** the same with Goo's real handler, and whether it
  happens outside the harness. Your Windows S0 and S2 settle these.
- **No accepted result changed.** No file under `engine/` or `sdk/`
  changed.

Row changed: B (H11). Details: `docs/phase3/H11_RESULTS.md`;
`M2_STATUS.md` §17.13; Windows steps: `docs/phase3/WINDOWS_H11_DIAG.md`.

**H11, S1 accepted (16 December 2026):** you accepted S1 for the stand-in
only, and authorised Windows S0 and S2. Before S2, the diagnostic tool
gained Windows safeguards: a memory cap per case, stopping on the first
unexpected outcome, and crash logs kept. It also gained Armory-alone
cases. Row B (H11) status updated; `M2_STATUS.md` §17.14.

**H11 S0 and S2 on Windows, reviewed (16 December 2026):**

- **Your run:** Goo Engine 4.4.3 with its real handler. Under both the
  stock SDK and `FuzionSDK-si-2b`, the loop reaches 332 levels:
  - in a scene without light groups;
  - outside the harness;
  - in the order every session has;
  - and neither handler loops alone.
- **S0:** every export log since Phase 2 has it (stock, Fuzion and
  previous SDK); no Goo-only render log does.
- **Proposed:** classify the cause as stock defect **C25**, pending your
  approval. H11 stays open as the harness item.
- **Two defects in my S2 tool** are disclosed. G4 and G5 never ran a
  handler, so the remedy that has Armory read the depsgraph it is passed
  is still untested on Goo.
- **New Fuzion defect F3** (open, workaround: Armory's Clean). It was
  reproduced on Blender 4.4.0 and 4.5.17 with the gate 2b SDK copy.
  - A change that moves the canonical light-group bits leaves 18 of 21
    grouped Shader Info materials with stale baked constants in an
    incremental build.
  - Every accepted result is a fresh export and is unaffected.
- **Rows changed:** B (H11, new C25 and F3) and C.2 (per-node light
  groups: F3 noted).
- **Details:** `docs/phase3/H11_RESULTS.md` §10–§12;
  `docs/phase3/D29_DESIGN.md`; `M2_STATUS.md` §17.15.

**H11: D-12f and D-12g accepted; D-12's identification question closed
(17 December 2026):**

- **Your read-only readings on Windows:** Stage 0b (D-12f), ten logs in
  full, and Stage 0c (D-12g), all 2,257 export logs in full. No Blender
  or Krom process ran.
- **Found:** every exception print in the 2,257 logs is a
  `depsgraph_update_post` handler error. Of 3,086 incomplete headers,
  149 are at the end of a log and 2,937 in the middle; each follows its
  own failed `[0]` handler print, one for one, by line order and count.
- **Your decision:** the identification question is closed. The 149
  carry the label "149 incomplete end-of-log traceback headers,
  structurally linked by log ordering and counts to earlier
  `depsgraph_update_post[0]` exception-print failures. The
  buffering/release mechanism remains inferred, not experimentally
  demonstrated." The 2,937 mid-log headers are recorded separately.
- **Unchanged:** H11, C25 and F3 open; T-1, T-2, T-2b, T-3 and R-11
  formally inconclusive; D-12b and D-12c held in reserve; gate 2b
  accepted, gate 2c blocked. No feature row changes.
- **Rows changed:** B (H11), and H11's entry in the list at the top.
- **Details:** `docs/phase3/H11_RESULTS.md` §15.9–§15.11;
  `docs/phase3/H11_D12_DIAGNOSTIC_PLAN.md` R-12, R-13 and §12;
  `M2_STATUS.md` §17.22; evidence in
  `docs/phase3/test-results/h11-d12-stage0b-windows/` and
  `docs/phase3/test-results/h11-d12-stage0c-windows/`.

**F3-A Windows validation accepted; F3 closed (19 December 2026):**

- **Windows run** (Goo Engine 4.4.3, `FuzionSDK-f3a` built from `b7584c2`
  with patches 0001–0016 and 0018, D21 on): 5,845 passed, 0 failed, 1
  documented skip, 110 expected stock failures, 240 informational; 0
  failures on the Fuzion SDK and 0 unexpected stock failures. All 56
  required check groups passed, including the 476 F3 checks, all 147
  previous-SDK identity comparisons (accepted under the existing rule; 9
  byte-identical, 138 differing only in JPEG comment metadata) and every
  negative control.
- **Decisions:** D-F3W-1, F3-A's technical validation accepted and **F3
  closed** under F3A-7, within its approved scope; `FuzionSDK-f3a` the
  accepted SDK baseline and `FuzionSDK-si-2b` the previous one. D-F3W-2:
  only the sanitized evidence in the repository. D-F3W-3: procedure
  corrections P1–P4. D-F3W-4: the Windows Goo-free A15 ratio of 1.183 is
  informational, cause not established.
- **Outside F3's scope and untested:** the running game's reload after a
  live patch; light-mode signatures. F3A-9's identical-content rewrites
  stay an accepted limitation.
- **Unchanged:** gate 2b accepted; gate 2c eligible for separate
  authorisation, not authorised; H11, C25, C26, C27, C28 and D29 keep
  their dispositions; AV TEST deferred, not waived; the GPL provenance
  review a release blocker, now including patch 0018 and the F3-A engine
  code.
- **Rows changed:** F3; per-node light groups; Shader Info and cast and
  self shadows (gate 2c eligible); F3's entry in the list at the top.
- **Details:** `docs/phase3/F3_A_DESIGN.md` §15; `M2_STATUS.md` §17.27;
  evidence in `docs/phase3/test-results/goo-4.4.3-windows-f3a/`,
  `docs/phase3/test-results/f3a-11-linux/` and
  `docs/phase3/test-results/f3a-a15-linux/`.

**F3-A Linux validation accepted; controlled A15 timing (18–19 December 2026):**

- **Corrected Linux functional validation: accepted** (18 December
  2026), within its tested scope. Your review found that the corrected A4
  and A6 checks reject all 12 problems introduced into copies of both
  suites' records.
- **A15 controlled timing: complete and accepted** (19 December 2026),
  informational. 160 processes, 16 paired blocks and 4 same-SDK control
  blocks per Blender version. Goo-free and Batch Materials off: no
  measurable total-time difference. Batch Materials on: about +6.24%
  (4.4.0) and +4.35% (4.5.17), the intended extra shader work (6 shader
  data instead of 1) and the hooks, with no unexplained remainder
  established. No total-time estimate exceeds 1.10. The earlier 4.5.17
  ratios 2.028, 1.298 and 1.533 did not reproduce; their cause is not
  established. A post-hoc sensitivity observation (first block left out)
  is recorded outside the primary analysis. A15 measures export time,
  not game performance.
- **Corrected wording:** the unit-test counts in the entry below; see
  `F3_A_DESIGN.md` §14.11.
- **Unchanged status:** F3 open, pending the Windows run and your
  acceptance; gate 2b accepted; gate 2c blocked; H11, C25, C27 and C28
  open; no production, SDK or test change.
- **Rows changed:** F3, and F3's entry in the list at the top.
- **Details:** `docs/phase3/F3_A_DESIGN.md` §14; `M2_STATUS.md` §17.26.

**F3A-10 review: A4 and A6 acceptance corrections; Linux rerun (18 December 2026):**

- **Your review of F3A-10** found that A6 could pass with a missing or
  non-equivalent comparison in a cached export, or a duplicate set that
  shrank, and that A4 checked neither the no-change fixtures' 0 changed
  entries nor each step's presence exactly once in the JSON and binary
  runs. The real Linux records contained none of these.
- **Corrected, test harness only** (`run_tests.py`, `unit_tests.py`):
  every A4 and A6 cached comparison must be present, complete and
  equivalent; every A4 and A6 step recorded exactly once, in order, both
  A4 runs present; no-change fixtures 0 changed entries, change cases at
  least 1; the duplicates the same in all three no-edit cached exports
  (none added, none gone, none written again); the first export's C27-A
  allowance only with a verified comparison. 18 new unit tests
  (`F3AcceptanceGaps`): on the old harness 11 failed, 5 errored and 2
  passed (cases it already rejected); all pass now *(corrected 19
  December 2026; this read "11 failed and 6 errored")*. The C27 allowance
  is not broadened.
- **Unchanged:** patch 0018, `hooks.py`, `shader_info.py` (same
  SHA-256); `c27_compare.py`, `f3_checks.py`; A9 strict.
- **Linux suites, run one after the other,** `FuzionSDK-f3a` against
  `FuzionSDK-si-2b`, `--cmft-opencl-off`:
  - Blender 4.4.0: 4,384 passed, 0 failed, 152 skipped, 73 XFAIL,
    111 INFO;
  - Blender 4.5.17: 4,381 passed, 0 failed, 155 skipped, 73 XFAIL,
    111 INFO;
  - 0 Fuzion failures and 0 stock failures in both; against the F3A-10
    reruns, 64 checks added (all PASS), none removed, no status changed;
  - A9 147 of 147, strict; the raw A4 records still NOT byte-identical in
    all 36 steps; the same two C27-A duplicates in all three no-edit
    cached exports.
- **Performance (INFO, not investigated):** the earlier flags (1.198,
  1.187, 1.228) stay on record; this round 4.4.0 1.017, 0.997, 0.895;
  4.5.17 2.028, 1.298, 1.533, flagged (`F3_A_DESIGN.md` §13.5).
- **Unchanged status:** F3 open until you accept the results; gate 2c
  blocked; C27 tracked separately, C28 a candidate; H11 and C25 open; the
  Windows run (`docs/phase3/WINDOWS_M2P2_F3A.md`, now listing the new
  checks) awaits your authorisation.
- **Details:** `docs/phase3/F3_A_DESIGN.md` §13; `M2_STATUS.md` §17.25.

**F3A-10: C27 in F3-A's A4 and A6; Linux rerun (18 December 2026):**

- **Decision F3A-10, option (a), approved with conditions:** a test-harness
  change in A4 and A6 only. No C27 or C28 fix; patch 0018, `hooks.py` and
  `shader_info.py` unchanged (same SHA-256).
- **Changed:** new `tools/baseline/c27_compare.py`, `f3_checks.py`,
  `run_tests.py`, 8 new unit tests. Each A4 step now records the strict
  raw comparison (INFO, never reported as identical when it is not), the
  recognised C27 differences (INFO), shader-content equality at every
  reference and "no unexpected difference" (checks). Three C27 kinds,
  each with all its conditions: C27-A an unmerged duplicate vertex shader,
  C27-B a shader-data reference renamed to one, C27-C one left behind by
  an earlier cached export. A6 allows only new C27-A files, in its first
  cached export, and two repeated no-edit exports check that duplication
  does not grow. 12 negative controls run on real exports.
- **Linux suites, run one after the other,** `FuzionSDK-f3a` against
  `FuzionSDK-si-2b`, `--cmft-opencl-off`:
  - Blender 4.4.0: 4,320 passed, 0 failed, 152 skipped, 73 XFAIL,
    111 INFO;
  - Blender 4.5.17: 4,317 passed, 0 failed, 155 skipped, 73 XFAIL,
    111 INFO;
  - 0 Fuzion failures and 0 stock failures in both.
- **Raw comparison:** all 36 A4 cached steps per suite NOT byte-identical;
  each holds 1 C27-A and 24 C27-B files only; all 102 references resolve to
  the same bytes. A6: the same 2 duplicates in all three cached exports,
  none written again; files written 63, 61, 61; content changed 25, 0, 0.
- **Still strict:** A9 (147 of 147), A5, A1–A3, A8, A10, A11 and every
  other check. Every applicable negative control rejected; all 37 stale
  steps on `FuzionSDK-si-2b` still rejected.
- **Unchanged:** F3 open until you accept the results; gate 2c blocked;
  C27 tracked separately, C28 a candidate; H11 and C25 open; the Windows
  run (`docs/phase3/WINDOWS_M2P2_F3A.md`) awaits your authorisation.
- **Details:** `docs/phase3/F3_A_DESIGN.md` §12; `M2_STATUS.md` §17.24.

**F3-A implemented; Linux validation (18 December 2026).
First run, superseded for A4 and A6 by the F3A-10 rerun above:**

- **Built:** SDK patch 0018 (the `material_signature` and
  `material_recache` hooks; 3 files, +35/−1; 0017 stays reserved for
  D29(b1)) and Fuzion's light-group key in `nodes/shader_info.py`, on the
  branch `claude/f3a-implementation` from `main` `b3ab454`.
- **Linux suites,** `FuzionSDK-f3a` against `FuzionSDK-si-2b`:
  - Blender 4.4.0: 4,223 passed, 37 failed, 152 skipped, 73 XFAIL,
    34 INFO;
  - Blender 4.5.17: 4,220 passed, 37 failed, 155 skipped, 73 XFAIL,
    34 INFO;
  - 0 stock failures in both.
- **Passed in both:** 21 of 21 correct in every cached, changed (19
  steps, JSON and binary) and live-patch step; the reproduction on
  `FuzionSDK-si-2b` and in the clean-start controls (18 of 21 stale);
  B-1 and B-2 corrected with Batch Materials, and the recheck shown
  necessary (key on, recheck off: 18 stale); Clean verified with and
  without Batch Materials; 147 of 147 previous-SDK identity checks;
  signature identity and key-to-shader consistency in every phase;
  preservation of every SDK and archive.
- **The 37 failures** in each suite are the strict A4 comparison (36)
  and A6's first cached step (1). All come from new candidate stock
  defect **C27**: a cached export writes duplicate vertex shaders. It is
  measured on stock Armory in a Goo-free scene; with shader names
  resolved to their text every export equals the fresh one. **Decision
  F3A-10** (how A4 and A6 treat it) was open; approved later the same day
  (above).
- **Also found:** candidate stock defect **C28**, Batch Materials sharing
  shaders between materials whose linked outputs or node properties
  differ. Not fixed.
- **Unchanged:** F3 open; gate 2c blocked; H11 and C25 open; C26 tracked
  separately; the Windows run (`docs/phase3/WINDOWS_M2P2_F3A.md`) not
  yet run.
- **Rows changed:** B (new C27 and C28; F3) and C.2 (per-node light
  groups), and the list at the top.
- **Details:** `docs/phase3/F3_A_DESIGN.md` §11; `M2_STATUS.md` §17.23.

**M2 part 1, Windows run 1 (14 December 2026), superseded by the rerun above.** 1413 passed, 2 failed, 1
skipped, 81 expected stock failures, 40 informational, on `FuzionSDK-m2`
(commit `713e3ef`). D13, D15, the 45 identity checks and every Krom and Goo
shadow comparison passed; D15 measured 0.025 ms (camera back faces) and
0.118 ms (two-sided shadow maps) on the RTX 5070 Laptop GPU, a split the rerun
did not reproduce (total 0.14 ms in both). Both failures were the
GLSL check's, from the new harness defect H4 (section B), fixed in the
harness. Rows changed: B (new H4) and the light-count, shadow and two-sided
rows, which stay *Partially implemented* until the rerun on the same SDK
(`docs/phase3/WINDOWS_M2_RETEST.md`) reports 0 Fuzion failures. Results:
`docs/phase3/test-results/goo-4.4.3-windows-m2/`. Part 2, including the C18
correction, waits for that rerun.

**First M0 Windows run (13 December 2026), superseded by the retest above.** 510 passed, 3 failed.
The colour transfer, the light states, the identity corpus and every Phase 2
check passed in real Krom. The 3 failures had one cause: the reference-render
check asked for `eevee.use_motion_blur`, which Blender 4.2 removed. Motion
blur was already off through `render.use_motion_blur`, the switch Goo reads.
The GPU attribution of the frame-time runs was also wrong (busiest-engine rule
on a hybrid laptop). Both are fixed in the test harness, and the retest
reuses `FuzionSDK-m0` (`docs/phase3/WINDOWS_M0_RETEST.md`).

## Legend

**Status**

| Status | Meaning |
|---|---|
| **Implemented** | Code complete *and* verified in the running Krom game, with visual parity measured against a Goo Engine render where that applies. |
| **Partially implemented** | Some Fuzion code exists. The row says what is missing, including missing verification. |
| **Not implemented** | No Fuzion code yet. The row gives the planned phase. |
| **Technically blocked** | Cannot be reproduced exactly in a real-time Armory runtime with any known approach. The row gives the closest achievable approximation. Needs your acceptance as a documented limitation. |

**Verification levels.** Each level is recorded separately; ✅ means done, ⏳ pending, — not applicable.

| Level | What it checks |
|---|---|
| **E** (export) | Armory's exporter accepts the scene and generates GLSL, data and Haxe without errors. Automated (`tools/tests/run_tests.py`). |
| **G** (GLSL executed) | The generated shaders were compiled and drawn on a GPU and compared with a reference image. In Phase 2 this ran on Mesa llvmpipe, a software OpenGL 4.5 driver (`tools/tests/glsl_exec_check.py`). This tests the shader code, not the game runtime. |
| **H** (headless) | The compiled game (`krom.js`) run under Node.js with a stand-in Krom (`--headless`, `tools/tests/headless_krom`). Scene loading, traits, logic nodes, injected input, physics, animation, the scene switch and file loading run for real; graphics and audio calls are only counted, so no image is checked. |
| **R** (runtime) | Running inside a Krom build of the game (`--compile --run` with the probe). |
| **P** (parity) | Compared with a Goo Engine 4.4.3 render of the same scene (`tools/parity`). |
| **S** (skinned) | Also verified on an animated, skinned mesh. |

Builds used in Phase 2:

- **E, R and P on your machine:** Goo Engine 4.4.3 on Windows, the Fuzion SDK
  built from your ArmorySDK-2026-2, Krom on Direct3D 11. Fourth run: 265
  passed, 0 failed (`docs/phase2/test-results/goo-4.4.3-windows-round4/`).
- **E, G and H here:** `bpy` 4.4.0 and 4.5.17 (PyPI), Goo Engine's own node
  GLSL from its source tag at commit `745be86`, Mesa llvmpipe.

## A. Engine foundation and gameplay (must not regress)

| System | Status | E | G | H | R | Evidence / notes |
|---|---|---|---|---|---|---|
| Armory export stage on Blender/Goo 4.4 | **Implemented (export)** | ✅ | — | — | — | Exports succeed on both SDKs, in every phase, on 4.4.0, 4.5.17 and Goo 4.4.3. Every referenced file is written. Outputs are byte-identical to stock Armory, except for the C2 and C12 fixes and cmft's run-to-run radiance-map jitter (H3). |
| Armory player UI (play/stop panel) on 4.4 | **Implemented** (C1 fixed) | ✅ | — | — | ⏳ GUI | The headless draw check passes, on your Goo 4.4.3 too. Confirming it visually in Goo's UI needs your machine. |
| Haxe traits (bundled `SimpleRotateObject`) | **Verified in Krom** | ✅ | — | ✅ | ✅ | Probe check `traits_keyboard` passes in the compiled game. |
| Logic nodes (On Init, Print, Keyboard, Mouse, Gamepad, Spawn, Apply Impulse, Translate Object, Play Action, Set Scene) | **Verified in Krom** | ✅ | — | ✅ | ✅ | Every logic-node path the probe drives passes in the compiled game. |
| Keyboard, mouse and gamepad input | **Verified in Krom** (injected input) | ✅ | — | ✅ | ✅ | The probe injects input through Iron's own listeners, in Krom on your machine. Physical devices need a manual check. |
| Character movement | **Verified in Krom** | ✅ | — | ✅ | ✅ | W held → Translate Object on `AV_Rig` (probe check `character_movement`). The AV TEST character controller itself is not yet in the test scene. |
| Rigid-body physics and collision | **Verified in Krom** | ✅ | — | ✅ | ✅ | `physics_fall` (from the authored height) and `logic_gamepad_impulse` pass. Needed C12 for correct start positions. |
| Object animation | **Verified in Krom** | ✅ | — | ✅ | ✅ | Probe check `object_animation`. |
| Skeletal animation and skinning | **Verified in Krom** | ✅ | — | ✅ | ✅ | Bone actions bake with their authored angles (C2 fixed). Probe check `skeletal_animation`. Armory always skins with dual quaternions; Blender's Armature modifier uses linear blending unless Preserve Volume is on, so a bent joint can differ in shape between Goo and the game. Parity scenes with rigs turn Preserve Volume on (`REFERENCE_RENDER_SETTINGS.md`, test-scene conditions). **Flagged Armory behaviour**, not a Fuzion change. |
| Slotted actions (Blender 4.4+) | **Implemented** (C2 fixed) | ✅ | — | ✅ | ✅ | Shared action authored on another rig: baked peak −0.9 rad, as authored. Stock bakes 0.0. |
| Object placement next to animated rigs | **Implemented** (C12 fixed) | ✅ | — | ✅ | ✅ | Stock exports objects after an animated armature at its last baked frame. Patch 0005. |
| Object spawning and removal | **Verified in Krom** (spawning); removal not tested | ✅ | — | ✅ | ✅ | Probe check `logic_keyboard_spawn`. Removal is not yet tested. |
| Scene transitions | **Verified in Krom** | ✅ | — | ✅ | ✅ | N → Set Scene: the probe instance in Level2 reports. |
| Runtime audio | Export-only | ✅ | — | — | ⏳ | A speaker with a sound is exported and loaded. No playback check yet. |
| Enemy AI and navigation | **Not covered yet** | ⏳ | — | ⏳ | ⏳ | Not in the test scene. To be added with navmesh and agents alongside Phase 3 (STATUS §11). |
| UI and HUD (Zui / Armory2D canvas) | **Not covered yet** | ⏳ | — | ⏳ | ⏳ | Not in the test scene. To be added alongside Phase 3. |
| Krom desktop build (D4) | **Implemented** (Windows, Direct3D 11) | ✅ | — | ✅ | ✅ | Fourth run: all four Fuzion phases compile, start, pass every check and quit with exit code 0. Earlier runs hit C10, H1 and H2, all fixed (`RUNTIME_ANALYSIS_ROUND4.md`). Other desktop targets (OpenGL, Vulkan, macOS, Linux) not tested. |
| Binary scene data (Armory's default) | **Verified in Krom** | ✅ | — | ✅ | ✅ | `gameplay_binary`: every check passes on Fuzion; stock passes too, except physics (C12). |
| JSON scene data ("Binary Scene Data" off) | **Implemented** (C10 fixed) | ✅ | — | ✅ | ✅ | Stock Iron cannot load it in Krom or HTML5 (C10); the stock headless runs crash with it. Fuzion's start and pass. |
| HTML5 build | Not tested | ⏳ | — | — | ⏳ | Secondary (D4). The harness accepts `--target html5`. |
| Frame-time measurement | Ready; vsync-limited | — | — | — | ✅ | Fourth run, mean 16.7–16.9 ms and p95 18.9–20.6 ms in every phase; stock and Fuzion `gameplay_binary` within 0.03 ms. Vsync hides rendering cost; Phase 3 adds a vsync-off measurement for lighting features. |

## B. Armory compatibility issues found in Phase 1

| ID | Issue | Status | Verification |
|---|---|---|---|
| C1 | Wrong icon name breaks the play/stop panel on 4.4 | **Fixed**: patch 0001 | Reproduced on stock 4.4.0 and Goo 4.4.3 (`SEQUENCE_COLOR_01` not found) and fixed in Fuzion: the panel's draw code runs without the error. Not applicable on 4.5. E ✅, visual check in Goo's UI ⏳ |
| C2 | Actions bake from the wrong slot, giving frozen poses (4.4, 4.5) | **Fixed**: patch 0002 | Reproduced on stock 4.4.0, 4.5.17 and Goo 4.4.3 and fixed in Fuzion. Only that action file changes. E ✅, H ✅, R ✅ (`skeletal_animation` in Krom) |
| C3 | Goo's restored EEVEE Legacy settings are ignored | Not implemented | Phase 5 settings mapping |
| C4 | All 13 Goo nodes rejected | **Partially implemented** | Extension point (patch 0003) plus 1 of 13 nodes (Twirl, validated in Krom) |
| C5 | Armory chmods SDK binaries and fails if any is missing | Not changed | The harness disables the chmod in its own process. Change Armory only if it causes problems on a complete SDK. |
| C6 | Stale library paths `iron` and `lib/zui` | **Harmless** (`iron`); `lib/zui` unverified | Armory's khafile adds `<SDK>/iron`, which does not exist in 26.02. Iron is bundled in `armory/Sources/iron`. khamake only adds a nonexistent classpath; your Windows compile succeeded with it. `sdk.iron_source_compiled` now checks where Iron comes from. |
| C7 | bpy 4.4.0 Diffuse BSDF type name | Not applicable to Goo | — *(Gate 2b, 15 December 2026: the D27 warning (`engine/fuzion_armory/groups.py`) counts the node by both type names, `DIFFUSE_BSDF` (bpy 4.4.0) and `BSDF_DIFFUSE` (Goo Engine 4.4.3, Blender 4.5), so it behaves the same on every Blender used for the tests. Armory's own handling of the node is unchanged.)* |
| C8 | One shadowed sun in Armory, many in Goo | Not implemented | Documented. Optional in Phase 5. |
| C9 | Colour management differs | **Partially implemented** | **M0:** SDK patch 0006 adds a tonemap option "Standard (sRGB)". It applies the exact piecewise sRGB curve of Blender's Standard view transform. Armory's "None" uses `pow(c, 1/2.2)`, which is up to 9 8-bit steps off near black; "Off" writes linear values. The option is chosen in the render path, not mapped automatically from the view transform: an automatic mapping would change how existing projects look and break the byte-identity guarantee for Goo-free projects (plan §3.9, as amended). Verified here: export, define and shader compile (headless), and the reference maths (unit tests). Goo-free projects still export byte-identically, except that the compositor shader source carries the inactive `#ifdef _CToneStandard` block; the identity test accepts only that block (`docs/phase3/M0_STATUS.md` §3). **Verified on Windows (M0 final run):** the `lit_transfer` grey ramp in Krom is within one 8-bit step of the analytic Standard values on all 64 patches and of Goo's render; Goo's render is exact (`parity.transfer.*`). AgX, Filmic and looks are not implemented (Phase 5). |
| C10 | JSON scene data crashes Krom and HTML5: `irradianceParsed.irradiance.getFloat32 is not a function` | **Fixed: patch 0004** | Found by your Windows run, on stock and Fuzion alike. Cause: `Json.parse` gives plain arrays where Iron expects Kha typed arrays. Every typed field fails, not only irradiance. Still present in upstream `main`. Reproduced and fixed by running Iron's own loaders compiled from each SDK. Stock stays XFAIL. See `RUNTIME_FAILURE_ANALYSIS.md`. E ✅, H ✅, R ✅ (fourth run: stock JSON builds crash in Krom, Fuzion's start and pass every check) |
| C11 | Test harness on Windows: empty Krom log (Kinc's `WriteConsoleW`), `stderr.txt` written into SDK copies, timeouts hiding exceptions | **Fixed in the harness** | Krom runs in a per-phase `krom-cwd`. The probe writes everything the game logs to its own log. Exceptions are reported. Your second run used it: no `stderr.txt` in the SDK copies. |
| C12 | Objects exported after an animated armature are written at its last baked frame (rigid bodies, animated or constrained objects start in the wrong place) | **Fixed: patch 0005** | Found through your second run. `write_bone_matrices()` steps the scene frame; stock restores it only after the whole scene. Test scene: a box authored at z = 4 is exported at z = 0.94 by stock and at 4 by Fuzion. Reproduced and fixed in every gameplay phase, on 4.4.0 and 4.5.17; affects AV TEST on the original SDK. Stock physics check stays XFAIL. See `RUNTIME_ANALYSIS_ROUND3.md` §4. E ✅, H ✅, R ✅ (`physics_fall` in Krom) |
| C13 | *(Stock Kha/Kinc, Direct3D 11.)* `kha.Image.getPixels()` on a render target allocates `width × 4` bytes per row, but Kinc's Direct3D 11 read copies the driver's padded `RowPitch` per row. When the driver pads, the copy overruns the buffer and corrupts Krom's heap; Krom crashes later with no script exception. Affects the stock logic nodes Get Image Color, Write Image and Draw To Image. | **Confirmed on your GPU; outstanding (not fixed in the SDK)** | Found through your third run (see H2). Traced in the Kha, armorcore and Kinc sources Kha pins; reproduced under the headless runner's Direct3D 11 model. **Fourth run:** your driver copies 128 bytes per row for a 4-pixel-wide target (16 tight), so any render-target width whose `width × 4` is not a multiple of 128 overruns. OpenGL builds are not affected. Fix options (Kha patch 0006 recommended) in `RUNTIME_ANALYSIS_ROUND4.md` §5. |
| C14 | *(Stock Iron, found by the M1 Windows run.)* `LightObject.updateClusters` builds cluster bounds from the camera's field of view. An orthographic camera has none, so every point and spot light is marked culled. With the shadow-map atlas, culled lights are removed from the light array: only the sun lights the scene and no atlas tile is drawn. Without the atlas, the lights mark no cluster, so stock clustered materials miss them. | **Partially fixed: patch 0010** | Patch 0010 adds an orthographic branch (perspective unchanged). Reproduced from your M1 report (0 lights uploaded in every state) and fixed: the atlas scene uploads 3 lights per state (`headless.fuzion.*.uploaded_light_uniforms_match_every_state_c14`, every lit-node scene). **Not fixed (stock shaders):** the GLSL cluster lookup computes the depth slice with the perspective formula, and Armory's exporter writes an orthographic camera's near and far planes wrongly (−(f−n), +(f−n)), so stock materials in orthographic clustered scenes can still miss point and spot lights. Lit-node materials do not use the cluster texture. Krom verification: Windows retest. |
| C15 | *(Stock Armory, found from your M1 review.)* `make_mesh` (forward) and `make_finalize` write `eyeDir = eye - wposition;` before `wposition` is written in the vertex shader, so the view vector reads an undefined output (zero on Direct3D 11 with SPIRV-Cross, most likely). Specular, Fresnel and reflections of every stock forward material are affected; diffuse is not. | **Outstanding (stock); avoided in lit-node materials** | Measured: 3 of 13 vertex shaders in `gameplay_forward` (stock and Fuzion alike; also `gameplay_binary`), none in deferred projects (informational check `c15.<side>.<scene>`, scanner `tools/baseline/glsl_checks.py`). Lit-node materials compute the view vector per fragment (`npr.s2r.*.view_vector`). **Decided (D14, 13 December 2026): no global stock patch.** Stock forward materials, AV TEST's included, keep their behaviour; an explicitly opt-in correction may be proposed later, never on by default (`docs/phase3/PHASE3_PLAN.md` §9.2). |
| C16 | *(Stock Iron and Armory shaders, found in M2.)* Without the shadow-map atlas, `Inc.drawShadowMap` fills `shadowMapPoint[]` and `shadowMapSpot[]` in drawing order (visible lights; point lights and spot/area lights counted separately). The stock clustered shaders (`Shaders/std/light.glsl`) index both arrays by the light's cluster index, which counts point and spot lights together. Every point light also uses one depth range, `_lightPlaneProj`, which holds that of the last light drawn. So in a scene that mixes point and spot lights, or point lights with different clip ranges, a light can read another light's shadow map or the wrong depth range. | **Outstanding (stock); worked around in lit-node materials** | Found while diagnosing the M1 shadowed-scene comparisons. `fuzion.Lights` uploads each light's own slot and depth range (`_fzPointShadow`), and lit-node materials use them. Stock materials are unchanged, as decided for C15 (no stock-material patch without your decision). Local check: the shadowed scenes match the analytic reference (`parity.s2r.*.glsl_vs_analytic`, M2_STATUS.md §2). Krom: the M2 Windows run. |
| C17 | *(Stock Armory and Iron, found in M2.)* In a project with one point or spot light and no light clusters (`_SinglePoint`), the forward material shader declares the spot shadow matrix as `mat4 LWVPSpot[1]` linked to `_biasLightViewProjectionMatrixSpotArray` (`make_mesh.py:772`). Iron uploads that link only in clustered projects; its single-spot handler (`Uniforms.hx:922`) reads the link's last character as a light index (`y`), finds no light and uploads nothing. The matrix stays zero, so the shadow test reads undefined coordinates and the spot's shadow is wrong or missing. | **Outstanding (stock); worked around in lit-node materials** | Confirmed in the 26.02 sources. Lit-node materials use Fuzion's own link `_fzSpotShadowMatrix` (the spot light's own view-projection). Stock materials are unchanged. The deferred light shader looks similar for a single shadowed spot light (its `LWVPSpot` links exist only with area lights, `_LTC`); not measured. |
| C18 | *(Stock Armory exporter, found in M1, recorded separately in M2, analysed in `docs/phase3/C18_PROPOSAL.md`.)* `extract_ortho` (`exporter.py:2125`) reads the projection matrix's bottom row where the translation column is meant, so an orthographic camera's near and far planes are written as −(far − near) and +(far − near) (clip 0.1–1000 becomes −999.9..+999.9; 2–20 becomes −18..+18), and Iron builds the camera's projection from them. Armory then draws geometry behind the camera and nearer than clip start, clips at far − near instead of far, and draws nothing for a clip range away from the camera (3.0–5.5 becomes −2.5..+2.5). The same misreading drops the lens shift (C18b, now measured: shift 0.2/−0.1 at scale 10 should give a box of −3..7 by −3.81..1.81; stock writes −5..5 by −2.81..2.81). Armory's sun cascades for an orthographic camera use the light's own planes, so shadow rendering is unchanged. | **Outstanding in stock Armory; opt-in fix VALIDATED in the Fuzion SDK (patch 0014, D16 and D17), 14 December 2026** (Windows retest c18b: 2,105 passed, 0 failed, 0 Fuzion failures, `FuzionSDK-c18` from `35b97e6`, test code `7a88bc7`; all four setting combinations, Get Camera Scale, forward and deferred Krom vs Goo, the orthographic shadow scenes and Goo-free identity passed; `M2_STATUS.md` §13.6. Run 1's 14 failures were C20 and H5, `M2_STATUS.md` §13.2–13.3) | Affects every orthographic camera, stock and Fuzion alike; lit-node shading does not depend on it. SDK patch 0014 adds an exporter hook in `export_camera`'s orthographic branch only (perspective cameras and the Play-in-viewport camera never reach it) and two hooks for extension project settings. Fuzion's two settings, Render Properties > Armory Project > Fuzion, are **off by default** and honoured only in projects with Goo-node materials: **Correct Orthographic Clipping** (D16: near/far = Clip Start/End) and **Correct Orthographic Lens Shift** (D17: the box keeps the shift; separate, never turned on by D16). Without Goo-node materials the export stays byte-identical to stock even with both on, and a note says so (`identity_ortho_*`). Tradeoffs, documented in the settings' descriptions and the panel: a corrected camera also clips **stock materials** with the corrected range; with D17 on, the stock Get Camera Scale node returns 2 × the shifted box's right edge (scale 10: 14 for shift X +0.2, 6 for −0.2) and Set Camera Scale / Set Camera Type rebuild a centred box. Tested in forward and deferred scenes with all four setting combinations, shifts ±0.2/±0.1, a camera moved at run time, and shadows with D16 on and off (`M2_STATUS.md` §13). The stock C18 behaviour stays the default; the fix is not applied to Goo-free projects (D16). |
| C19 | *(Candidate stock defect, found while analysing C18; not yet measured in Krom.)* Armory's deferred light pass reconstructs each pixel's position with perspective-only formulas (`gbuffer.glsl getPos`, a view ray from the eye in `pass_viewray.vert.glsl`, perspective depth linearisation through `_cameraPlaneProj`). With an orthographic camera both are wrong whatever the clip planes: 7.1 m of error for a point 10 in front of a 2–20 camera (22.5 m with C18's planes; computed, `C18_PROPOSAL.md` §6.2). Point and spot lighting, shadows and screen-space effects of stock materials in deferred orthographic projects are misplaced. | **Candidate (stock); not confirmed; investigation only, no fix authorised** | Lit-node materials are not affected (they shade in the forward `fz_forward` pass from the interpolated position). The C18 proposal's deferred scene would measure it with a stock object. No fix proposed. |
| C20 | *(Stock Armory and Iron, found in the C18 Windows run.)* Armory draws the World background as a unit sphere (`ConstData.skydomePos`) centred 3.5 below the camera with a radius of 0.95 × the camera's far plane (`Uniforms.hx`, `_skydomeMatrix`), inner faces only, depth-tested. Its lowest point is 0.95 × far + 3.5 from the camera, beyond the far plane whenever the far plane is below 70. An orthographic camera looking down with such a far plane sees only the part of the sphere's lower inner surface inside its clip range: a ring of world colour at most, and the rest of the background is never filled. A perspective camera with such a far plane loses the background only where it looks steeply down. Forward projects clear only depth under the World background (`RenderPathForward.hx`, `clearTarget(null, 1.0)`), so empty pixels keep earlier frames (black at first, then whatever was drawn before the camera moved), and the ring is drawn over geometry it is nearer than. Deferred projects show black where nothing is drawn, with the ring there; lit-node materials (drawn after the sky) cover it. | **Outstanding in stock Armory; opt-in fix for orthographic scene cameras VALIDATED in the Fuzion SDK (SDK patch 0016, D19, D20; Windows run c20b, 15 December 2026, under D21; closed on your approval); the perspective-camera cases stay open** | Affects cameras with a far plane below about 70 that look down and see empty space under the World background, stock and Fuzion alike, with C18's settings on or off. Measured coverage (`docs/phase3/C20_PROPOSAL.md` §1.4): a top-down orthographic camera (clip 2–20) gets no background at all, a top-down perspective camera (clip 0.1–30) 15 %; the default clip range (0.1–1000), the isometric and side-on cameras tried, and every perspective camera in the test suite are fully covered. *(Corrected 14 December 2026: this row first said perspective cameras are never affected.)* Measured on your C18 run: predicted from Iron's dome mesh, the world colour appears at exactly the predicted pixels (24 captures, 1 stray pixel in all), and every other empty forward pixel holds the previous state's frame (`M2_STATUS.md` §13.2, `tools/investigations/c20_sky_dome.py`). It caused all 12 C18 image failures of that run. The C18 scenes now use Armory's Clear background (a recorded scene condition, `REFERENCE_RENDER_SETTINGS.md`); `lit_s2r_orthoworld_*` keeps the World background and `c20.*.sky_dome_as_documented` checks the behaviour as described. Workaround in a project: the Clear background (Render Path > Background), or geometry behind everything the camera sees. **Reproduced on Windows (c18b, 14 December 2026):** `c20.lit_s2r_orthoworld_{forward,deferred}.sky_dome_as_documented` passed on fresh Krom captures (the world colour covers exactly the predicted ring; forward keeps earlier frames elsewhere; `test-results/goo-4.4.3-windows-c18b/evidence/c20/`). **Approved fix (14 December 2026, D19 and D20; not implemented yet):** SDK patch 0016, its own commit and Windows acceptance, never combined with Toon's 0015: a full-screen World pass for orthographic scene cameras that fills only background pixels (no depth write, no change to geometry), behind a project setting that is off by default and honoured only in Goo-node projects (`docs/phase3/C20_PROPOSAL.md` §13). Goo-free projects, AV TEST included, perspective cameras and Play in viewport keep stock behaviour. **The perspective-camera cases of C20 stay unresolved after patch 0016** and stay in this row. Whether AV TEST's own camera is exposed is checked by `tools/investigations/c20_camera_check.py` on your machine (`M2_STATUS.md` §13.7); not yet known, because AV TEST does not exist yet (deferred, not waived). **Built (14 December 2026):** the setting *Fill the World Background for Orthographic Cameras (C20)* (Render Properties > Armory Project > Fuzion), off by default, takes effect only with Goo-node materials, the World background and an orthographic camera in an exported scene; otherwise the export is stock's (a note says why when the setting is on). Where it takes effect, orthographic scene cameras are marked and the world gains one context, `World_<world>_fz_ortho`, drawn by `fuzion.OrthoWorld` in place of the dome for a marked camera that is orthographic at run time: the world's own fragment shader on a full-screen triangle at the far plane, less-or-equal depth test, no depth write, direction = the camera's forward axis. Tested forward and deferred: all eight C20 × D16 × D17 combinations; a stock-material panel at 0.999 × Clip End that must stay visible; camera moved, panned, turned and switched to perspective at run time; plain, Film > Transparent, Nishita sky and HDR image worlds; Goo vs Krom with the background included; frame times (`perf_world_*`). Limitation: a perspective camera switched to orthographic at run time is not marked and shows stock C20. `M2_STATUS.md` §15. **Windows run 1 (14 December 2026): not validated, 78 failures, none caused by patch 0016** (C23, H7, H8, H9 and cmft's radiance maps; `M2_STATUS.md` §15.8). The checks of the fill itself passed there: the far-plane panel, the Krom and Goo background checks, shadow invariance, the vignette and the perspective on/off comparisons. Measured cost on the RTX 5070 Laptop GPU, setting on minus off (`perf.c20_cost`): orthographic plain-colour world +0.030 ms (forward and deferred); orthographic sky −0.091 ms forward, +0.206 ms deferred; perspective sky +0.041 ms forward, −0.140 ms deferred (median +0.000 ms, noise; the setting does nothing there). Retest with the same SDK: `WINDOWS_M2P2_C20_RETEST.md`. **Windows run 2 (c20b, 15 December 2026): accepted, 0 failures on the Fuzion SDK** (3,943 passed; `FuzionSDK-c20-0016` from `35a7a07`, test code `2d70756`, D21 on; `M2_STATUS.md` §15.14). Every `c20.*` check (214) and every gating `parity.c20.*` check passed: solid-colour, sky and image worlds, forward and deferred, camera moved, turned and switched to perspective, the far-plane panel (6 of 6), shadows unchanged by the setting (4 of 4), the vignette (2 of 2), perspective identical with the setting on and off (2 of 2), D16 and D17 with the fill, Film > Transparent (with the C23 workaround) and the setting-off negative controls. Measured cost on the RTX 5070 Laptop GPU, setting on minus off (`perf.c20_cost`, mean / median): orthographic plain colour +0.000 / +0.006 ms forward, **+0.270 / +0.175 ms deferred**; orthographic sky +0.002 / +0.003 ms forward, **+0.134 / +0.135 ms deferred**; perspective sky −0.150 / −0.103 ms forward and +0.012 / +0.001 ms deferred (noise: the setting does nothing there). **The overhead is measurable in deferred projects only** (about 11–26 % of these small scenes' frame time). Still open in this row: the perspective-camera cases, stock C20 wherever the setting is off or the project has no Goo nodes, and a perspective camera switched to orthographic at run time. |
| C21 | *(Candidate stock difference, found while preparing the C20 proposal; measured at export only.)* With an unlinked Background colour, the World's Background Strength is ignored: the world shader draws the colour without it, the probe's strength is exported as 1.0 and the colour irradiance is written without it (`make_world.py` `parse_surface`, `write_probes.write_color_irradiance`). Only the camera clear colour applies it, clamped to 1 (`exporter.py:2092`). Goo applies it to the background and to world lighting. | **Candidate; not measured in Krom; no fix authorised** | Affects stock materials whenever a plain-colour world has a Strength other than 1, in their world lighting and in the background. Every test scene uses Strength 1, so no measurement so far is affected. Evidence: `docs/phase3/c20/c20_worlds.json` (`background_strength_2`). *(Corrected 15 December 2026, while planning Shader Info: this row first said C21 also affects the world term of Fuzion's lit-node materials. It does not for this case: in projects with lit-node materials the exporter writes a uniform world's colour × Strength into the world data (`fz_ambient_*`, `engine/fuzion_armory/worlds.py`, M1), and `fz_ambient` uses that in place of Armory's irradiance (read from the code; every Krom measurement so far used Strength 1, so this is not yet measured either). Lit-node materials still read Armory's irradiance, and so could inherit C21, only when the colour or Strength is linked to other nodes; not measured. The background drawn behind them is still stock's, so C21 still applies there.)* *(Gate 2a, 15 December 2026: the Shader Info scenes use a uniform world of Strength 2, so their Krom and Goo comparisons will measure the lit-node world term with a Strength other than 1; a negative control shows they would catch a lost Strength. Pending the Windows run. Stock C21 (stock materials and the background) stays unmeasured.)* *(Gate 2a Windows run 1, 15 December 2026: Krom vs Goo passed in every Strength-2 Shader Info scene, so the lit-node world term follows Strength in Krom as in Goo. Recorded as evidence; gate 2a is not accepted yet. Stock C21 still unmeasured.)* *(Gate 2a R2, 15 December 2026: passed again in every Strength-2 Shader Info scene; the R2 automated validation is accepted. This measures the lit-node path only; stock C21 (stock materials and the background) still has no runtime test with a Strength other than 1.)* |
| C22 | *(Candidate stock difference, found while building the C20 fix; measured at export only.)* For an environment image Armory stores as 8-bit (`disable_hdr`, the JPEG target, `nodes_texture.py`), the world shader raises the sampled colour to the power 2.2 and then, under `_EnvLDR`, to 1/2.2 (`make_world.py`): the two cancel, so the image's sRGB-encoded values reach the output as if they were linear. | **Candidate; not measured in Krom; no fix proposed** | Would make an 8-bit environment background brighter and less saturated than Goo's. The C20 scenes use an HDR image (linear), so no result depends on it. World lighting is a separate path (the irradiance), where Fuzion's lit-node world term follows Armory's own `_EnvLDR` handling (`lighting.py`); this row is about the background only. |
| C23 | *(Stock Armory exporter, found in the C20 Windows run; confirmed.)* With Film > Transparent, `make_world.build_node_tree` gives the world the `_EnvCol` path (the background colour) and returns early (`make_world.py:175-180`), and `build()` writes only a constant-colour irradiance, no radiance map. **The same happens, with an opaque film, to a world without a surface** (`use_nodes` off, as `bpy.data.worlds.new()` creates it; no World Output node; or its Surface not linked; `make_world.py:191-205`), measured with Armory's own code in 35 cases on Blender 4.4.0 and 4.5.17 (`tools/investigations/c23_radiance_reference.py`, `docs/phase3/c23/`; added 14 December 2026). The exporter still names `<world>_radiance.hdr` in the world's probe whenever Radiance is on, the default (`exporter.py:3570-3576`). Iron's `WorldData` loads the irradiance, then fails on `Data.getImage(raw.radiance)` (`WorldData.hx:85-86`): the world, and the scene, never finish loading. | **Outstanding in stock Armory; workaround in the test scenes; design proposal approved (D22, `docs/phase3/C23_PROPOSAL.md`), implementation not authorised** | Affects every project with a colour-only world (Film > Transparent, or a world without a surface), Radiance and Irradiance on and the Full material model, stock and Fuzion alike: the game does not start (Krom shows nothing and keeps running; your C20 run: "Could not load image(s)", stopped at the 120 s timeout). No shader of an `_EnvCol` world samples a radiance map (`_Rad` is never defined there), so **Radiance off is a workaround that changes nothing drawn**; the transparent C20 scenes use it (a recorded scene condition, `REFERENCE_RENDER_SETTINGS.md`). Measured by the Goo-free export-only scenes `identity_transparent_*` (`c23.*.as_documented`, on both SDKs; their one missing reference is accepted only if it is that radiance map) and `c23.*.lit_s2r_orthofilltransparent_*.workaround`. Reproduced here with world probes on, on both SDKs. AV TEST: not affected unless one of its worlds is colour-only with Radiance on (to check when it exists). Proposal (`C23_PROPOSAL.md`, not approved): drop the two probe keys for colour-only worlds in the existing `export_world` extension hook (no SDK patch), behind a default-off setting honoured in every project, declined with a warning where another world sets `_Rad` (D23); an export-time warning when the setting is off (D24). `M2_STATUS.md` §15.8. |
| C24 | *(Candidate stock difference, found while writing the C23 proposal; measured at export only.)* `make_world.build_node_tree` reads Film > Transparent from `bpy.context.scene` (`make_world.py:176`), the scene open in Blender at export, for every world, not from the scene the world belongs to. Measured with Armory's own code (`c23_radiance_reference.py`, two scenes): with the transparent scene open, the other scene's Sky Texture world is also colour-only (its sky is not drawn, and it hits C23); with the opaque scene open, the transparent scene's world is drawn. | **Candidate; not measured in Krom; no fix proposed** | Affects multi-scene projects whose scenes differ in Film > Transparent: the result depends on which scene was open at export. Single-scene projects and all current test scenes are not affected. `C23_PROPOSAL.md` §1.3. |
| C25 | *(Approved as a stock compatibility defect on 16 December 2026; the cause of H11.)* Goo Engine 4.4.3's `goo_engine_light_groups.sync_dg_handler` rewrites every light-group owner's stored bits on each Material or Light update. Armory 26.02's `arm.handlers.on_depsgraph_update_post`, registered after it, calls `bpy.context.evaluated_depsgraph_get()` inside the callback. The two re-enter each other until Python's recursion limit: 332 levels, each handler called 332 times. Measured with Goo Engine 4.4.3 (build `7a0e01b766a9`) and the **stock** SDK, outside the harness, in a scene without light groups or Shader Info. Neither handler loops alone; with Armory's first there is no loop. | **Stock defect, approved 16 December 2026; open; no fix authorised (D29 pending; S2b diagnostics authorised)** | Every Material or Light edit in a Goo Engine session with Armory, and every top-level evaluation after one: 0.036–0.068 s per edit on a 5-object scene; 2–7 handler errors, some printing only a header; one owner's stored group bits zeroed until Goo's next sync (a render repairs them); Armory's cache flags either left set on edited data or reset for everything, depending on stack-depth parity, so an incremental build may reuse an old shader or mesh. *(S2b, 16 December 2026, on Linux with the stand-in and on Windows with Goo Engine 4.4.3: Armory's own export (Play, Build) clears every material's flag before writing, so stale flags did not reach a build: no stale output apart from C26 in 107 incremental cases on Goo, in every arrangement and at both parities. Live patching re-exports without that step and is untested. On Goo the cost grows with the number of materials: 54 ms, 0.30 s and 3.3 s per edit at 5, 50 and 500. Armory reading the depsgraph Blender passes ((b1), as a diagnostic substitute) stopped the loop with correct values and flags at every limit. `H11_RESULTS.md` §13–§14.)* Fresh exports, as in every acceptance run, showed no wrong output. Present in every stock-SDK export log since Phase 2; in no Goo-only render log. Workaround for stale builds: Armory's Clean. Options and validation plan: `docs/phase3/D29_DESIGN.md` (V4 and V7 revisions proposed, §7.1); evidence: `docs/phase3/H11_RESULTS.md` §10 and §14, `docs/phase3/test-results/h11-s2-windows/`, `docs/phase3/test-results/h11-s2b-windows/`. |
| C26 | *(Candidate stock defect, found 16 December 2026 during H11 S2b; Armory alone, independent of Goo, C25 and Fuzion.)* When an object is exported, its `dimensions` are copied from `Mesh.arm_aabb` (`exporter.py:1008–1011`), which is recomputed only when the mesh itself is exported (`calc_aabb`, `exporter.py:1940`, `exporter_opt.py:208`), after all objects; it is computed at the object only while it is all zeros. So after a mesh edit that changes its bounds, the next export writes the new mesh with the old size. Measured with `tools/investigations/h11_incremental_export.py` (stock and gate 2b SDK copies, Blender 4.4.0 and 4.5.17): a vertex edit raising a quad's height from 0 to 0.5 left `dimensions[2] = 0.0` in the next export's scene file and 0.5 in the one after, in every handler arrangement and also with Armory's Clean before the export. **Windows S2b (16 December 2026), Goo Engine 4.4.3, both SDK copies: the same, in all 36 mesh-edit cases at every limit; the kept `Scene.arm` pairs differ in exactly that value.** | **Candidate; confirmed in the exported data on stock Blender and on Goo; reclassification as a confirmed stock defect in exported data is proposed (`H11_S2B_DECISION_MEMO.md` D-4); effect in the game (Krom) not shown; no workaround validated (Clean does not help); no fix proposed or authorised** | Iron scales `dimensions` into `transform.dim` (`Transform.hx:259`), whose length is the frustum-culling radius, and Bullet's `RigidBody` sizes its box, sphere, capsule, cylinder and cone shapes from it (`RigidBody.hx:177–205`). After a bounds-changing mesh edit, the next Play would cull and collide with the old bounds, and the Play after that would be right. That follows from the code; no Krom run has shown it. Fresh exports, so every acceptance run, are not affected. Relevant to AV TEST (rigid bodies); its checks stay deferred. `docs/phase3/H11_RESULTS.md` §13.7. |
| C27 | *(Candidate stock defect, found 18 December 2026 by F3-A's tests; Armory alone, independent of Goo, light groups and Fuzion.)* In a cached export Armory does not merge a vertex shader with an identical earlier one. `Shader.is_equal` (`shader.py` 367–373) fills the vertex inputs of the new shader only; a stored shader's inputs are filled only by `Shader.get()`, which `make_shader.write_shader` calls only when it writes the file (`make_shader.py` 162–164). In a cached export the first material's vertex shader is not written, so no later identical one matches it: the later material writes its own `_mesh.vert.glsl` and `_shadowmap.vert.glsl` and its shader data names them. Measured on stock Armory 26.02, `FuzionSDK-si-2b` and `FuzionSDK-f3a`, Blender 4.4.0 and 4.5.17: in a Goo-free scene with no Fuzion node, the cached export wrote `F3_Plain2_Mat_mesh.vert.glsl` and `_shadowmap.vert.glsl` and changed both materials' data files (`f3.c27.*`); in `infogroups` both SDKs wrote the same two duplicates in the same step. With shader file names resolved to their text, every such export equals the fresh one. | **Candidate; measured in exported files on stock Blender; no fix proposed or authorised. Decision F3A-10 (approved with conditions, 18 December 2026, option (a)): F3-A's A4 and A6 keep the strict raw comparison on record and accept only its three recognised kinds of difference (C27-A duplicate, C27-B renamed reference, C27-C left-over duplicate), each with all its conditions** | No change in the shader texts or constants the game uses; extra vertex-shader files to compile and different shader names in data files. Repeated no-edit cached exports: the same duplicates, none added or rewritten (A6, measured). Fresh exports, so every acceptance run before F3-A, are not affected. It caused all 37 Fuzion failures of each first F3-A Linux suite (36 strict A4 comparisons, A6 `again_cached`); in the rerun those comparisons are recorded as NOT byte-identical and pass only as recognised C27 differences. `docs/phase3/F3_A_DESIGN.md` §11.3, §12. |
| C28 | *(Candidate stock defect, found 18 December 2026 during F3-A; Armory alone, independent of light groups.)* With Batch Materials on, `mat_batch.traverse_tree` (`mat_batch.py` 22–29) builds the batch signature from node types and which inputs are linked only. It does not record which output socket is linked, node properties (a Math node's operation, a Shader Info node's own settings) or node-group contents (`# TODO: handle groups`, line 16); unlinked values become uniforms. Materials sharing a signature are built from the first (`mat_batch.build`, 129–140). Measured: on `FuzionSDK-si-2b` all 21 `infogroups` materials share one batch signature (one shader data file); on `FuzionSDK-f3a` F3-A's key separates them by light-group sets (six), but each case's Diffuse, Half-lambert and Cast materials, which differ only in the linked Shader Info output, still share one. | **Candidate; signature sharing measured; wrong output inferred from the code, not shown in an image; no fix proposed or authorised** | Only projects that turn on Batch Materials (no accepted scene does). Such materials would show the first material's output. F3-A's own fixtures avoid it by distinct layouts (fixture isolation). Workaround: leave Batch Materials off. `docs/phase3/F3_A_DESIGN.md` §11.4. |
| F1 | *(Fuzion defect from M1, fixed in M2.)* Lit-node materials in projects without cascaded sun shadows read the sun's shadow matrix through `_biasLightViewProjectionMatrix`, which holds the matrix of the last light drawn, and read every point light's depth range through `_lightPlaneProj` (the last light drawn). With a shadowed point or spot light drawn after the sun, the sun's shadow used that light's matrix. | **Fixed (extension, M2 part 1)** | Fuzion uploads the sun's own matrix (`_fzSunShadowMatrix`, with Iron's atlas tile when the atlas is on) and each light's own depth range. One cause of the M1 `shadows_forward` comparison (63 % of pixels over threshold), with shadow acne from Armory's small bias (now Goo's bias). Local check passes; Krom: the M2 Windows run. |
| F2 | *(Fuzion defect, found in M2.)* A lit-node material drawn two-sided got Armory's back-face normal flip only after its node graph: Armory writes `if (!gl_FrontFacing) n *= -1;` in the shader body, after the node graph that calls `fz_shade`. M1 flipped the normal first only for Armory's Two-Sided, so materials made two-sided by D15 lit the inside of an open mesh with the outside normal. | **Fixed (extension, M2 part 1)** | `lighting.py` now asks the SDK (`make_mesh.draws_back_faces()`, patch 0013) whether a material draws back faces. Checked by `d15.fuzion.*.cull_modes` (`back_face_normal_before_node_graph`) and the cull scenes' analytic comparison. Stock trait, not changed: normal-dependent stock nodes in a two-sided stock material also see the unflipped normal (not measured). |
| F3 | *(Fuzion defect, found 16 December 2026 while reviewing H11 S2; closed 19 December 2026. Updated at F3's closure; this read "open".)* Each Shader Info node whose light groups leave out a light gets its light and shadow sets baked into the fragment shader as `ivec4` constants, from the export's canonical mapping (D26). Armory rewrites a material's shader only when its `arm_cached` flag is clear; the flag follows the material's signature, Armory's depsgraph handler and Clean, none of which include the mapping. So in an incremental build, a change that moves the mapping leaves the shader testing old bit positions while the lights' exported sets use new ones. Examples: a group name added, removed or renamed on an exported light; a light deleted, or moved into or out of an exported scene. | **Closed 19 December 2026 under F3A-7, within its approved scope (decision D-F3W-1).** Correction F3-A (SDK patch 0018 and the engine key) passed on Linux (Blender 4.4.0 and 4.5.17: 4,384 and 4,381 passed, 0 Fuzion failures; accepted 18 December 2026; `F3_A_DESIGN.md` §12–§14) and on Windows (Goo Engine 4.4.3, `FuzionSDK-f3a`: 5,845 passed, 0 failed, 0 Fuzion failures; every applicable F3 criterion passed, the cached and Batch Materials paths included; `F3_A_DESIGN.md` §15). Outside F3's scope and untested: the running game's reload after a live patch, and light-mode signatures; F3A-9's identical-content rewrites are an accepted limitation. *(Updated 19 December 2026, at F3's closure. This cell read: "Open. Correction F3-A (design R3 approved 18 December 2026; SDK patch 0018 and the engine key) implemented and Linux-validated: every correctness criterion passes on Blender 4.4.0 and 4.5.17 (21 of 21 correct in every cached, changed and live-patch step; B-1 and B-2 corrected with Batch Materials; 147 of 147 previous-SDK identity checks), the first suites had 37 Fuzion failures each, all from candidate stock defect C27; with decision F3A-10 (option (a), approved with conditions) the rerun has 0 Fuzion failures on Blender 4.4.0 and 4.5.17 (`F3_A_DESIGN.md` §12); after your review of F3A-10, A4's and A6's checks were corrected (every cached comparison complete and equivalent, every step recorded once, no-change fixtures 0 changed entries, the same duplicates in all three no-edit cached exports) and the rerun again has 0 Fuzion failures on both (4,384 and 4,381 passed; `F3_A_DESIGN.md` §13). That corrected Linux functional validation was accepted on 18 December 2026, and the controlled A15 timing (informational; export time only) on 19 December 2026 (`F3_A_DESIGN.md` §14). The Windows validation and your acceptance pending. Workaround until accepted: Armory's Clean, verified on Linux with and without Batch Materials. Gate 2c stays blocked until F3 is accepted (your decision, 16 December 2026)".)* | *(Corrected by S2b, 16 December 2026: the reproduction below set the flags at the exporter's entry. Armory's own export (`make.export_data`, used by Play and Build) clears every material's flag before writing, so on stock Blender with the stand-in F3 did not occur through it: after Goo's operator path, a rename or a Python add moved the mapping, 21 of 21 grouped shaders had the new constants, in every handler arrangement and at every recursion limit 990–1009, on Blender 4.4.0 and 4.5.17. On Goo (Windows S2b): not reproduced either, 0 of 21 stale constants in all 32 F3 cases. Untested: live patching, which re-exports through `export_scene` without clearing flags and is now the most likely path for F3 (`H11_RESULTS.md` §14.7). `H11_RESULTS.md` §13.6, §14.4.)* Reproduced, with forced flags, on Blender 4.4.0 and 4.5.17 with the gate 2b SDK copy, the Shader Info and group stand-ins and Armory's real exporter (`tools/investigations/f3_group_cache.py`): after one light gains a name that sorts first, 18 of 21 grouped materials keep stale constants with flags set; with flags clear all 21 are rewritten; signatures unchanged. Goo Engine: through Play and Build, not reproduced (S2b). Not caught by any acceptance run (all fresh exports); no accepted result changes. Goo-free projects are not affected. Self Shadows (gate 2c) would share it. `docs/phase3/H11_RESULTS.md` §11. |
| H1 | *(Harness defect, not Armory.)* The test harness exported without Armory's build guard, so Armory's shader-cache invalidation deleted the exported material shader data and world shaders. Games hung while loading; the Twirl game drew nothing. | **Fixed in the harness** | Armory's own Play, Build and Publish set the guard, so AV TEST was not affected. New checks: every referenced file exists after export; headless runs report missing files and whether the render path draws. See `RUNTIME_ANALYSIS_ROUND3.md` §2–3. |
| H2 | *(Probe defect, not Armory.)* Round 3 added a read-back self-test to the test probe that read a 4×4 render target with `getPixels()`, which triggers C13 (448 bytes past the buffer with your driver's 128-byte rows). Krom then died without a script exception: the gameplay runs before the mouse step, the Twirl and stock binary runs before writing the capture. | **Fixed in the probe and harness; confirmed** | Fourth run: every Krom run reaches its end and quits with exit code 0. The probe now reads render targets into buffers with room for any padding, measures Krom's row size, and writes a progress file. The harness decodes Krom's exit code, lists every probe check with how far the run got, and has a new step that fails unless Krom quit by itself. The headless runner models Direct3D 11's padded rows. See `RUNTIME_ANALYSIS_ROUND4.md`. |
| H3 | *(Harness defect, not Armory or Fuzion.)* The identity check required cmft's radiance maps (`<world>_radiance_<n>.jpg`) to be byte-identical between stock and Fuzion exports. cmft's radiance filter shares each mip's cube faces between the OpenCL GPU and CPU threads by timing, and the two round differently. In the M1 retest, 2 of 36 scenes differed by at most 2 levels inside one cube face, with identical inputs, and the stock export of one scene equalled the Fuzion export of the other. | **Fixed in the harness; validated (M1 final run); cause suspected, not confirmed; D21 (CPU cmft, byte identity) validated on Windows and accepted for acceptance runs (c20b, 15 December 2026)** | A differing radiance map is accepted only with the same generator (Armory's probe scripts, cmft, kraffiti), the same cmft input and irradiance, the same JPEG coding, at most 2 levels per channel and a mean of at most 0.1 levels. It is reported as INFO `regression.envmap_cmft_jitter`. Every other file is still compared byte for byte. Negative tests and the documented blind spot (at most 2 levels over about 5 % of one map): `M1_RETEST_ANALYSIS.md` §9. `tools/baseline/envmap_repeat.py` tested the cause on your machine: 12 runs (6 with OpenCL, 6 without) gave identical output, with every mip-0 face filtered on the CPU, and kraffiti was deterministic. So the GPU/CPU split is **suspected but not experimentally confirmed**. The comparison and its tests stay as they are. In the M1 final run all 36 identity comparisons were byte-identical, so the tolerance was not used. **New evidence (14 December 2026):** within single runs, identical generator and cmft input gave differing maps in 5 of 65 identity comparisons (Toon run) and 14 of 103 (C20 run 1), always in mip 0: 11 within the allowance (at most 2 levels), one JPEG by 4 levels and two HDR maps, which the allowance never covered. Those three failed and still fail; the limit was not widened. HDR radiance maps are now decoded and reported (`envmap_compare.compare_hdrs`), never accepted. The mechanism is still not experimentally confirmed. **D21 option (a) approved (14 December 2026):** acceptance runs export with Armory's *CMFT: Use OpenCL* off in the test's own Blender profile only (`run_tests.py --cmft-opencl-off`) and require byte identity for every radiance map, JPEG and HDR, with no tolerance (`sdk.cmft_mode`, `regression.radiance_maps_reproducible`; `M2_STATUS.md` §15.12, `PHASE3_PLAN.md` §9.10). Such a run establishes compatibility with cmft on the CPU only; Armory's default OpenCL path is not validated by it and stays testable without the option, where the M1 allowance above still applies, as information. If maps still differ with OpenCL off, that is investigated, not excepted. The suspected mechanism stays **not experimentally confirmed**. **D21 on Windows (c20b, 15 December 2026): passed and accepted.** `sdk.cmft_mode`: OpenCL recorded off in all 227 exports; `regression.radiance_maps_reproducible`: 1,298 of 1,298 maps byte-identical in 122 export pairs; no `regression.envmap_cmft_jitter` line; `envmap_repeat.py --modes cpu --runs 6` identical in 6 of 6 runs for the gameplay world and for the Nishita sky world that differed by 4 levels in run 1, every mip-0 face filtered on the CPU, kraffiti deterministic (`M2_STATUS.md` §15.14). This establishes byte-identical radiance maps with cmft on the CPU only; the default OpenCL path remains unvalidated, and later acceptance runs keep `--cmft-opencl-off`. |
| H4 | *(Harness defect, not Armory or Fuzion; found in M2 Windows run 1.)* The GLSL check (`lit_scene_check`, `shadow_maps.py`) draws its own 2D shadow maps and assumed Armory's OpenGL shadow bias. Krom on Windows is a Direct3D 11 build, whose `Uniforms.biasMat` maps v = −0.5y + 0.5w (`Uniforms.hx:25-37`), so every light matrix the game uploaded carries the Direct3D bias. The check recovered the light's view-projection with the wrong bias and uploaded its maps in OpenGL row order, so spot shadows were sampled mirrored: `glsl_vs_analytic` failed in `lit_s2r_shadows_forward` (3 of 4 states) and `lit_s2r_shadowspot_forward` (4 of 4), while Krom vs Goo passed. Sun cascades stayed consistent by coincidence and cube maps are looked up by direction. | **Fixed in the harness; validated (M2 rerun)** | The check reads the bias compiled into the build's `krom.js`, recovers the light matrices and orders the map rows with it, verifies the uploaded `fzSunShadowMatrix`, `fzSpotShadowMatrix` and `LWVPSpotArray` against it (an error if only the other bias fits), and names the bias in `RESULTS.md`. Evidence: your run's `fzSpotShadowMatrix` equals the Direct3D bias times the spot's view-projection to 6.3e-8; converting this build's matrices to the Direct3D bias reproduces your run's GLSL images here, except for 0.002 % of pixels. No pass mark changed and nothing was skipped; no SDK file changed, so `FuzionSDK-m2` is reused. Regression tests: `unit_tests.ShadowBiasConvention`, `tools/tests/shadow_bias_gl_check.py`. See `docs/phase3/M2_STATUS.md` §7. |
| H5 | *(Harness defect, not Armory or Fuzion; found in the C18 Windows run.)* `check_c18` asked for Krom probe records from every C18 scene when the suite ran Krom, including the export-only Goo-free identity scenes (`identity_ortho_*`), which are never built or run. `c18.identity_ortho_*.runtime_camera_krom` failed with "no probe state records". Local runs never run Krom, so it did not show there. | **Fixed in the harness; confirmed by the Windows retest (c18b, 14 December 2026)** | Export-only phases (`EXPORT_ONLY_PHASES`) get no run-time camera checks; a scene that is run still fails without Krom's records. Unit test `C20SkyDome.test_export_only_phases_need_no_runtime_records`. |
| H6 | *(Harness defect, not Armory or Fuzion; Linux and macOS only.)* When the harness registers Armory, setting the add-on's SDK path starts Armory, whose start-up marks the SDK copy's bundled binaries executable (`chmod 777`, `armory.py` `apply_unix_permissions`) before the harness switches that step off. | **Open; to fix in the harness (the C18 retest is done)** | Never runs on Windows, so it has not affected any of your runs or any original installation. On Linux it changes only the file modes of the test copies' binaries, not their contents (the intactness checks compare paths, sizes and modification times, which a mode change leaves alone). `tools/investigations/c20_world_background.py` registers in the safe order; the harness is left unchanged until the C18 retest, so that run uses the checkout as sent. |
| H7 | *(Test-fixture defect, not Armory or Fuzion; found in the C20 Windows run.)* The C20 environment scenes (`lit_s2r_orthoenv*`) wrote their 8 × 4-cell HDR image with Blender's `Image.save()`, which stored the cells sRGB-encoded instead of as the linear colours the checks predicted. Krom and Goo drew the file correctly (Krom vs Goo passed); `c20.*.open_view` failed in `orthoenv` and `orthoenvoff` (4) because the prediction was wrong: your run saw [225, 232, 217] where [193, 207, 177] was predicted, which is the sRGB encoding applied twice. Not C22. | **Fixed in the test code; awaiting the Windows retest** | The test writes the image itself (`tools/baseline/rgbe.py`, Radiance RGBE, cell colours on a 1/64 grid stored exactly). New check `c20.*.env_fixture` decodes every pixel of the exported file and requires all 32 cells exactly, with Krom's decoding rule (`stb_image`) and as Blender read them; 0 mismatches here. Unit tests `C20WindowsRound2`. `M2_STATUS.md` §15.8. |
| H8 | *(Harness defect, not Armory or Fuzion; found in the C20 Windows run.)* Armory writes `compiled.inc` in text mode, so on Windows its lines end in CRLF. The identity rule that accepts patch 0016's `#define _FzOrthoWorld` line matched only `\n`, so all 22 scenes with the C20 setting in effect failed on that file. | **Fixed in the harness; awaiting the Windows retest** | `run_tests.C20_WORLD_DEFINE` accepts `\r?\n`, as the C9 and D13 rules already did; nothing else in those files is accepted that was not before. Unit test with both line endings. |
| H9 | *(Harness defect, not Armory or Fuzion; found in the C20 Windows run.)* Three checks assumed what does not hold in the open-view C20 scenes (`orthosky`, `orthoenv`, `orthoenvoff`), where the camera sees only the World: `frame_captured` rejected a one-colour frame as "nothing rendered" (6); `state_camera_moved` required a visible change, but moving an orthographic camera sideways keeps its viewing direction and so its background (6; your captures were identical); `parity.goo_settings` required a one-colour world in every comparison scene (6). | **Fixed in the harness; awaiting the Windows retest** | The open layouts declare a uniform authored frame, which then passes only if the probe's read-back self-test returned its colour (your run: [32, 96, 160, 255] as expected), and declare `camera_moved` as the same image as authored (less than 0.1 % changed). Goo's settings check accepts a Sky or Environment Texture world only where the scene declares it and the texture node feeds the Background Color with Strength unlinked. Every other scene keeps the old rules; an unknown declaration is an error. `krom_runner.frame_captured_verdict`, `state_image_verdict`; unit tests `C20WindowsRound2`. |
| H10 | *(Harness defect, not Armory or Fuzion; found in the Shader Info gate 2a Windows run 1.)* The previous-SDK identity check of the node-coverage scene (`regression.previous_fuzion_identical.materials`) allowed the newly translated Shader Info coverage material's own files and the renamed shader references of other materials, but not the consequence of Armory's shader merging: Armory writes one file per identical shader text (`assets.shader_equal`, `make_shader.write_shader`), and the new material, exported first by name, wrote a vertex shader identical to Shader to RGB's. Shader to RGB's data then named `cov_ShaderNodeShaderInfo_mesh.vert`, and `cov_ShaderNodeShaderToRGB_mesh.vert.glsl` was no longer written: that absent file failed the check. The texts were already shown identical in that run. | **Fixed in the harness; validated (gate 2a R2, 15 December 2026)** | R2: `regression.previous_fuzion_identical.materials` PASS with the real Shader Info node, 404 files identical, the one allowance being `cov_ShaderNodeShaderToRGB_mesh.vert.glsl` → `cov_ShaderNodeShaderInfo_mesh.vert.glsl`; 105 of 105 previous-SDK comparisons PASS. An old shader file is explained only when its material's data differs only in that name with identical texts, the new name belongs to a newly translated material, and the old file is absent, not changed. Unit test with your run's file set and six negative cases (another material's file, differing texts, the old file changed, another Shader to RGB file changed, the data still naming the absent file, other context data changed); it fails without the fix. Linux could not show it: there the node is a stand-in that neither SDK translates. `M2_STATUS.md` §16.9. |
| H11 | *(Found in the Shader Info gate 2b Windows R2 export logs; errors inside Goo Engine's own startup script and, in some logs, Armory's add-on handler. Whether it is specific to the harness is under investigation.)* In the Goo Engine 4.4.3 export processes, Goo's `goo_engine_light_groups.py` (its `depsgraph_update_post` handler, `sync_light_groups` → `map_bits`) fails with `RecursionError: maximum recursion depth exceeded`, with `MemoryError("couldn't create BPy_rna object")` and `lost sys.stderr`. Handler errors per log: 16 in each infogroups and session log, 10 in each `identity_groups` log (4 of them in Armory's `on_depsgraph_update_post`, none with a traceback), 2 in each `groups_s2r` and `info_fallback` log. No check reports it. When it happens is not established: the log's line order is not the order of events. *(Corrected 16 December 2026: this row said "while the harness builds the light-group scenes", counted only `RecursionError`s, and did not mention Armory's handler.)* Leading hypothesis, from source reading: Goo's handler rewrites every material's and light's group bits on each Material or Light update, and Armory's handler then calls `evaluated_depsgraph_get()` inside the same callbacks, so the two re-enter each other until the recursion limit. **S1 (16 December 2026), stock Blender 4.4.0 and 4.5.17 with a stand-in for Goo's handler (from its behaviour, not its code) and Armory's real handler:** confirmed for the stand-in (332 levels; no loop with either handler alone, with Armory's first, with writes only on change, or with Armory reading the depsgraph Blender passes; a re-entry guard stops it but leaves Armory's cache stale). Inconclusive for Goo's real handler and outside the harness until S2 and the Windows S0 scan. | **Open; no fix authorised (D29 pending, `docs/phase3/D29_DESIGN.md`).** S1 accepted for the stand-in. **Windows S0 and S2 run (16 December 2026): confirmed with Goo Engine 4.4.3's real handler, under the stock SDK, outside the harness (`H11_RESULTS.md` §10); cause approved as stock defect C25 (16 December 2026).** S2b authorised (diagnostics only) and run: Linux (`H11_RESULTS.md` §13) and Windows (§14, your package `test-results/h11-s2b-windows/`). S0b run on Windows and its excerpts read (`H11_RESULTS.md` §15, `test-results/h11-s0b-windows/`): the 27 tracebacks outside handlers in gate 2b R2 are **incomplete end-of-file traceback headers, cause unknown** (your classification, 16 December 2026): each a lone `Traceback (most recent call last):` line, the last line of its log, in nine environment-image or transparent-film phases under all three SDK copies (149 of 149 runs of those phases in the archived results; none elsewhere; none in the Linux suites, which ran with World probes off, so Linux does not rule out a World-probe cause). Not counted as defects, not attributed to C25, not dismissed; the log check would record them as their own category, judged against a reviewed set (design approved 16 December 2026 as D-9 and D-10 option 3, `H11_RESULTS.md` §6.8; not built). **D-11 (approved 16 December 2026):** they are tracked under H11 as a separately counted investigation item, not as a defect (`H11_RESULTS.md` §15.6). *(Updated 17 December 2026, after D-12f and D-12g. This cell read "Their cause is unknown. Hypotheses T-1 to T-3, and T-2b (added 17 December 2026), are untested." and, below, "The rest of D-12 is revised and not authorised.")* **Tracking label (your decision, 17 December 2026):** "149 incomplete end-of-log traceback headers, structurally linked by log ordering and counts to earlier `depsgraph_update_post[0]` exception-print failures. The buffering/release mechanism remains inferred, not experimentally demonstrated." Hypotheses T-1, T-2, T-2b, T-3 and R-11 stay formally inconclusive: no run has tested them. D-12, a diagnostic to tell them apart, is proposed in `docs/phase3/H11_D12_DIAGNOSTIC_PLAN.md`. Its read-only Stage 0 (D-12a) is done and closed (17 December 2026): all 149 headers in seven Windows results folders have the same shape, each the last line of its log and the only line after the harness's `report:` line; the Cycles World render is absent in exactly those logs (`H11_RESULTS.md` §15.8). A line's place after `report:` does not show when it was written (C25's handler lines also appear there, although most likely produced earlier: inferred from the code; how a line could be held back is a hypothesis, R-11), so when the headers were written is unknown. **Stages 0b (D-12f) and 0c (D-12g), done and accepted (17 December 2026):** your read-only readings of ten logs and then of all 2,257 in full (`H11_RESULTS.md` §15.9–§15.10; evidence `docs/phase3/test-results/h11-d12-stage0b-windows/` and `docs/phase3/test-results/h11-d12-stage0c-windows/`). Every exception print in the 2,257 logs is a `depsgraph_update_post` handler error. Of 3,086 incomplete headers, 149 are at the end of a log (the 149 above) and 2,937 in the middle of a log (in 1,377 logs, recorded separately); each follows its own `MemoryError("couldn't create BPy_rna object")` dump after a `[0]` handler line, one for one, a correlation of line order and counts. In 2,257 of 2,257 logs the last handler event before `report:` predicts the end state. 676 handler lines follow the World render, in 114 logs; a further 320 follow cmft in 85 logs with no World render, counted apart. The 18 `Error: Node type ShaderNode undefined` lines in the `materials` phase are Blender report lines from the harness's node probe, with no defect ID. **D-12's identification question: closed by your decision (17 December 2026)** (`H11_RESULTS.md` §15.11). D-12b and D-12c are held in reserve; none of D-12b to D-12e is authorised. H11 stays open as the harness item: the harness cannot yet see Python errors in Blender logs (S4 designed, not built) | No result was affected: afterwards the stored bits agree with the names in every session (`stale_bits_warning`), the bits Goo used for its renders give the canonical sets (`goo_session_sets`), and the exporter reads named groups, not stored bits (D26). Lost messages: `lost sys.stderr` is not permanent (full tracebacks follow it), but some error messages are lost entirely (4 headers with nothing after them in each `identity_groups` log), so a clean log or a missing `stderr.txt` is not proof that no Python error occurred. S1 effects (stand-in): the innermost failed write is left half done, Armory's cache flag can stay set on edited data, and some failures print only a header; a later error still prints in full. Never seen in the Linux test suites (stand-in properties, no Goo script); the `info_fallback` scenes existed in gate 2a, so it probably occurred there unnoticed (no logs were packaged). Logs: `docs/phase3/test-results/goo-4.4.3-windows-si-2b-r2/export-logs/`; `M2_STATUS.md` §17.11–§17.12. |

Other findings:

- **Goo render vs analytic (Windows, 20.58% of pixels over threshold).**
  Blender's render dithering. Measured: dither 1.0 reproduces the numbers,
  dither 0 matches exactly. The reference render now sets dither 0
  (`RUNTIME_ANALYSIS_ROUND3.md` §5).
- **Iron's first frame after loading** has a time delta equal to the whole
  loading time, so physics catches up in one go (stock behaviour, not
  changed). The probe allows for it.

- **`env_World.jpg` byte differences** between stock and Fuzion builds (Windows run).
  - Cause: Blender writes the `.blend` path, the date and render timings into
    every rendered JPEG as comments.
  - The image data is identical.
  - The regression test now allows only those per-run fields to differ, and
    still requires every other byte to be identical (`RUNTIME_FAILURE_ANALYSIS.md` §5).
- **`env_World_radiance_<n>.jpg` differences** between stock and Fuzion builds
  (M1 Windows retest). These are cmft's radiance maps.
  - Cause: cmft filters the cube faces on the GPU or on CPU threads, decided
    by timing, so two exports can differ by a level or two inside a face.
  - cmft's input and the irradiance are identical.
  - The identity check accepts this only under strict preconditions (H3).
- **Haxe 4.3.3** compiles `ArmPack.readMap` into a double read that corrupts
  binary decoding. The SDK's pinned Haxe and Haxe 4.2.5 are correct. This
  matters for any future Haxe upgrade (not authorised).

- Armory's stock `tex_checker` applies its edge epsilon differently from Blender's (`(co + 1e-6) * scale` instead of `(co * scale + 1e-6) * 0.999999`). The result differs only when a coordinate lies within about 1e-5 of a cell edge. No pixel differed in the 512×512 parity scene. Not a Fuzion change; noted for exact-parity work.

## C. Goo Engine NPR features

### C.1 Shader nodes (13)

| Node | Status | E | G | R | P | S | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|---|---|---|---|---|
| **Twirl** (`TWIRL`) | **Implemented** | ✅ | ✅ | ✅ | ✅ | — | None for Krom. HTML5 untested (D4). Skinned variant not applicable: a pure UV function. Fourth run: the Krom capture (Direct3D 11, 512×512), the Goo Engine 4.4.3 render and the analytic reference are 100% identical (ΔE_OK 0, SSIM 1.0). | 0.1 (done early as the architecture test) | **Exact, measured** |
| Hex Grid Texture (`TEX_HEXAGON`) | Not implemented | | | | | | Port; match Blender's hash functions | 0.3 | Exact if hashes match |
| Water Ripples (`WATER_RIPPLES`) | Not implemented | | | | | | Port; map animated Time to a runtime uniform | 0.3 | Exact maths; animation mapping needed |
| SDF Primitive (`SDF_PRIMITIVE`) | Not implemented | | | | | | Port from the MIT originals (44 primitives) | 0.3 | Exact |
| SDF Operator (`SDF_OP`) | Not implemented | | | | | | Port from the MIT originals (about 33 operations) | 0.3 | Exact |
| SDF Vector Operator (`SDF_VECTOR_OP`) | Not implemented | | | | | | Port from the MIT originals (about 23 operations) | 0.3 | Exact |
| SDF Noise (`SDF_NOISE`) | Not implemented | | | | | | Port | 0.3 | Exact if hashes match |
| OKLab Color Ramp (`OKLAB_COLOR_RAMP`) | Not implemented | | | | | | GLSL for few stops; 1-D texture for many | 0.3 | Exact for computed stops; texture sampling within 1/256 |
| Shader Info (`SHADERINFO`) | **Partially implemented (gate 2a CLOSED, 15 December 2026: four outputs validated; gate 2b CLOSED, 15 December 2026: light groups validated; Self Shadows and Shadow ID not implemented)** | ✅ | ✅ | ✅ | ✅ | ✅ | Gate 2a (15 December 2026): Diffuse Shading, Cast Shadows, Half-lambert factor and Ambient Lighting, with Goo's quirks (no shadow in Diffuse Shading; the spot cone and distance window count as shadow and `max(Σw, 1)` in Cast Shadows; Half-lambert a sum), in the Fuzion extension, no SDK patch; E and G checked here with a stand-in node (`M2_STATUS.md` §16). **Not implemented, each with an export warning (D25):** Self Shadows (gives 1.0, gate 2c), light groups (not applied, gate 2b with D26), Shadow ID in Cast Shadows (step 4). **Windows run 1 (15 December 2026):** R and P passed for every gating scene (Krom vs Goo, Krom and Goo vs the analytic reference, GLSL vs the analytic reference, toon thresholds, negative controls); not accepted because of 14 wrong D25 light-group warnings (stored bits compared with Goo's source default; fixed, `7094a92`) and H10. **Windows R2 (15 December 2026): 0 failures on the Fuzion SDK, accepted** (D25 correction, H10, 105 previous-SDK comparisons, D21, rendering comparisons; Krom vs Goo worst mean ΔE_OK 0.0404 in `lit_s2r_info_*`). Manual Krom record made (`WINDOWS_M2P2_SI_2A_KROM_VIEW.md`: all eight scenes ran, changed lighting and closed normally) and gate 2a closed. The D25 fallbacks are still **Not implemented**: Self Shadows, light groups and Shadow ID in Cast Shadows each keep their warning until their own gate passes. **Gate 2b (15 December 2026): light groups built, tested here, not validated** (`M2_STATUS.md` §17): the light-group fallback and its warning are removed (D28); until gate 2b's Windows acceptance, light groups in Shader Info stay **Not implemented** in this matrix. Self Shadows and Shadow ID keep their warnings. **Gate 2b Windows R2 (15 December 2026): 0 failures on the Fuzion SDK; accepted and CLOSED.** Light groups in Shader Info are implemented and validated (Krom vs Goo, the per-light contributions with four sources, Goo's own session bits, real cross-session numberings, negative controls; see *Per-node light groups*). Self Shadows (gate 2c) and Shadow ID stay **Not implemented**, each with its warning. Since F3's closure (19 December 2026) gate 2c is eligible for separate authorisation; not yet authorised (`F3_A_DESIGN.md` §15.7). | 0.2 | Diffuse Shading, Half-Lambert: exact; Ambient: exact for uniform worlds; Cast Shadows: close (PCF vs EEVEE filtering) |
| Light Info (`LIGHT_INFO`) | Not implemented | | | | | | Phase 3 plan M3: bind to runtime light data, updated per frame | 0.2 | Exact for constant lights |
| Screenspace Info (`SCREENSPACEINFO`) | Not implemented | | | | | | Depth copy and scene-colour copy | 0.3 | Close; draw order must match |
| Set Depth (`SET_DEPTH`) | Not implemented | | | | | | `gl_FragDepth` in mesh and shadow contexts; check krafix → HLSL | 0.3 | Exact |
| Curvature (`CURVATURE`) | Not implemented | | | | | | Port sampling over the depth copy | 0.3 | Approximate: Goo jitters per TAA sample and accumulates; Armory renders single frames |

### C.2 Lighting and shading features

Planned in `docs/phase3/PHASE3_PLAN.md` (milestones M0–M5). Decisions D7–D12
were approved on 13 December 2026. M0 (test foundation) and M1 (lit-node
infrastructure, Shader to RGB) are validated on Windows. M2 part 1 (shadows,
D13, D15) is implemented and waits for its Windows run; M2 part 2 and M3–M5
follow, each after the previous step's Windows run has 0 Fuzion failures.

M1 verification levels so far (`docs/phase3/M1_STATUS.md`): **E** and **H** on
4.4.0 and 4.5.17, Fuzion and stock; **G** on Mesa llvmpipe against the
analytic reference. **R** and **P** (Krom on Direct3D 11 and Goo 4.4.3
renders of the same states) passed for the unshadowed scenes in the first
Windows run; the atlas and rig scenes need the retest.

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Lit-node infrastructure (lighting results inside the node graph, D1) | **Implemented (M1, validated)** | Done: a material with a lit node is detected at export and lit by Fuzion's light library (`fz_direct`, `fz_ambient`, `fz_shade`), generated for the project's light mode (sun, single point, clusters) and shadow layout; light data in Goo's units uploaded each frame by `fuzion.Lights` (patch 0007); exporter hooks (patch 0008); a forward `fz_forward` pass in deferred projects (patch 0009). Goo-free projects export byte-identically to stock (identity scenes). Verified E, G, H, and R and P on Windows (M1 final run). Shader Info (M2) and Light Groups (M3) build on it. | 0.2 | — |
| Shader to RGB | **Partially implemented (M1 validated for diffuse and emission)** | Translates the incoming closure into the light loop's radiance. Level G: Diffuse, Emission, Mix and Add of them match the analytic reference on llvmpipe (worst mean ΔE_OK 0.019, at most 0.021 % of pixels over threshold) in forward and deferred projects, with a sun, point and spot lights moved, turned and recoloured. Principled and Glossy highlights are an approximation (D10, **documented limitation, not equivalent**); their scenes are only measured against Goo. Transparent and Holdout closures inside Shader to RGB are **not exact**: Armory reduces them to an opacity, so their colour term is not Goo's (open item). **First Windows run:** R and P passed for every unshadowed scene (sun, point, spot, all lights, mixes; forward and deferred; worst mean ΔE_OK ≤ 0.13 against Goo, no pixel over threshold). Since the retest the view vector is computed per fragment as in Goo (perspective: towards the camera; orthographic: the camera's forward axis), avoiding stock C15. **Validated on Windows (M1 final run):** every Diffuse/Emission scene and their mixes, forward and deferred, and the skinned rig match Goo (worst mean ΔE_OK 0.127, at most 0.033 % of pixels over threshold). Still open: Principled/Glossy specular (approximate, D10; the Principled scene measured 0.336 mean ΔE_OK, 3.2 % over threshold, INFO) and Transparent/Holdout inputs. | 0.2 | Exact for Diffuse/Emission and their mixes and sums (level G so far); specular approximate (D10); Transparent/Holdout inputs not exact |
| Half-Lambert (Shader Info output) | **Implemented, with light groups (gate 2a closed and gate 2b closed, 15 December 2026)** | A sum over the lights of `0.5·N·L + 0.5`, as in Goo (`fz_shader_info`). Tested against the analytic reference, with a negative control for an average; Krom vs Goo passed on Windows (gate 2a R2). Gate 2b: lights outside the node's light groups are left out of the sum, lights outside only its shadow groups stay in it (rule 6); validated on Windows (gate 2b R2: Krom vs Goo and the per-light contributions, forward and deferred) | 0.2 | Exact |
| Custom toon lighting (Shader Info / Shader to RGB → ramp) | **Implemented (gate 2a closed, 15 December 2026); light groups through Shader Info validated (gate 2b closed, 15 December 2026); through Shader to RGB not implemented (M3)** | Toon materials in the Shader Info scenes (Half-lambert and Diffuse Shading through constant two-stop ramps) and the skinned rig; `toon_threshold` requires under 0.5 % of pixels on the wrong side of the threshold, per source (GLSL here; Krom and Goo on Windows, passed in R2; rig Krom vs Goo worst mean ΔE_OK 0.0525). Light groups: through Shader Info, gate 2b (validated on Windows, R2); through Shader to RGB, M3 (D27 warning) | 0.2 | Exact away from shadow edges |
| Cast shadows and self-shadows as separate outputs | **Partially implemented (Cast Shadows validated, gate 2a closed 15 December 2026; Self Shadows not implemented, gate 2c)** | Cast Shadows built (gate 2a), Goo's weighted average with the cone and window as shadow; Krom vs Goo passed on Windows (R2). **Self Shadows not implemented:** a linked output gives 1.0 (no shadow) with an export warning (D25); gate 2c builds it for materials without Shadow ID, step 4 with Shadow ID (gate 2c eligible for separate authorisation since F3's closure, 19 December 2026; not yet authorised). Gate 2b (validated, R2): a light outside the node's shadow groups is left out of both sums of Cast Shadows | 0.2 | Close; shadow edges differ (PCF vs EEVEE filtering) |
| Shadow ID filtering (Check Self Shadowing) | Not implemented | M4: ID layer in the shadow-map pass; 4-tap compare (D12). Gate 2a: a material with Shadow ID on that uses Cast Shadows gets an export warning (D25); Cast Shadows then still includes the object's shadow on itself | 0.2 | Close; atlas layout and bias differ |
| Light Groups (lighting mask) | Not implemented | M3: export the packed bits; masked materials lit by the Fuzion library (D11). **Gate 2b (15 December 2026, D27; the warning validated on Windows, gate 2b R2):** where a material's BSDF lighting would differ from Goo's because it shares no light group with a light, the export warns, naming the material and the lights ("excluded lighting"), marked Phase 3 M3, in every project including Goo-free ones; nothing exported changes (`groups.<scene>.m3_warnings`, `identity_groups_*` stock-identical). The canonical bits gate 2b exports with Shader Info's light data are the data M3 will use | 0.2 | Exact |
| Light Groups (shadow mask) | Not implemented | M3: same data; gate shadow lookups. **Gate 2b (D27; the warning validated on Windows, gate 2b R2):** where a material shares a light group but no shadow group with a shadow-casting light, the export warns ("excluded shadows": Goo lights it without that light's shadows, Fuzion draws them), marked Phase 3 M3; nothing exported changes | 0.2 | Exact |
| Per-node light groups | **Implemented and Windows-validated (gate 2b CLOSED, 15 December 2026)** for fresh exports. **F3 open (16 December 2026):** an incremental build can keep stale group constants after the light-group mapping changes; workaround: Armory's Clean. S2b on stock Blender did not reproduce it through Armory's own export, which clears every material's flag first; on Goo (Windows S2b) not reproduced either, 0 of 21 stale constants in 32 cases; live patching untested (`H11_RESULTS.md` §14.4, §14.7). **F3-A (18 December 2026), implemented, Linux-validated:** SDK patch 0018 appends a light-group key to the material signature of materials with grouped Shader Info nodes, and with Batch Materials on rechecks it before batching; Goo-free and ungrouped materials keep stock signatures. With decision F3A-10 (C27 handled in A4 and A6 only), the Linux rerun has 0 Fuzion failures on Blender 4.4.0 and 4.5.17; after your review of F3A-10, A4's and A6's checks were corrected and the rerun again has 0 Fuzion failures on both. That Linux validation was accepted on 18 December 2026 (`F3_A_DESIGN.md` §11–§14). **F3 CLOSED (19 December 2026)** after F3-A's Windows validation (5,845 passed, 0 Fuzion failures; `F3_A_DESIGN.md` §15): F3's stale group constants are corrected in incremental exports, with and without Batch Materials (C28 aside); the running game's reload after a live patch is outside F3's scope and untested. *(Updated 19 December 2026, at F3's closure. This read: "Pending: your review of those results and the Windows run (`F3_A_DESIGN.md` §11, §12, §13)".)* | **Windows R2 (15 December 2026), accepted:** forward and deferred light-group scenes, 8 light states each: Krom vs Goo (worst mean ΔE_OK 0.6791, worst 0.8358 % over threshold; limits 1.0 and 1 %), Goo vs the analytic reference (worst mean 0.0017), GLSL vs the analytic reference; `contribution` with analytic, GLSL, Goo and Krom; `goo_session_sets` (Goo's own render bits give the canonical sets, 25 owners, 5 lights); `numberings_differ` with 3 different numberings Goo itself stored in 3 export sessions, whose exports are byte-identical but for Blender's JPEG stamp fields; `stale_bits_warning` and `properties_unchanged` in all four group scenes; negative controls (160 per scene) and every rule covered; the light in no group leaves Krom's picture unchanged; 135 of 135 previous-SDK comparisons; manual Krom record. Not part of this row: a material's own BSDF lighting (M3) and Shadow ID. History: Gate 2b of `docs/phase3/SHADER_INFO_PLAN.md`, with **D26 approved** (15 December 2026): group bits from Goo's named groups in a fixed, documented order, the same for lights, materials and nodes, a warning when stored bits disagree, the `.blend` never changed. Gate 2a closed on 15 December 2026. **Gate 2b plan approved with D26, D27 and D28 (15 December 2026) and built** (`M2_STATUS.md` §17): a Shader Info node takes its material's groups, or its own with Use Own Light Groups; a light it shares no light group with gives it nothing, one it shares a light group but no shadow group with lights Diffuse Shading and Half-lambert factor and is left out of both sums of Cast Shadows, Ambient Lighting ignores groups (rules 1 to 6 of §14.1). Bits: the names of exported lights sorted by Unicode code point to bits 0–126, the default group at bit 127, your build's `1 << (bit % 32)`; exported as `fz_groups_0..3` only in Shader Info projects and only for lights outside the default-only set; nodes whose groups admit every light keep gate 2a's shader byte for byte. Tested here with stand-in group properties: byte-identical exports of one file under three stored numberings in both encodings (`infogroups.sessions.*`), one canonical result for all twelve numberings of a unit test, stale bits warned and named, group properties and `.blend` unchanged, a GPU test of the group test at every word and half-word boundary (sign bits included), negative controls for each rule, GLSL vs the analytic reference and the per-light contribution check. Goo's own sync, its renders, two Goo sessions' numberings and Krom run only on Windows. The D25 light-group fallback and its warning are removed (D28). Before gate 2b (D25) groups were not applied in Shader Info and an export warning named the material, the node and what was not applied. Found while planning: Goo's script recomputes the bits from named groups on load, render and edit, in an order that changes between Blender sessions. **Found in gate 2a's Windows run 1:** the bit Goo writes for a group also depends on the build. Your Goo Engine 4.4.3 stored the default group as `(0, 0, 0, -2147483648)` and the first named group as bit 0, consistent with `1 << (bit % 32)`, while the four Goo branches checked (v4.3 and v4.4 release, main, light_groups_fix_mac) write `1 << ((bit + 1) % 32)` (default `(0, 0, 0, 1)`). **Confirmed in gate 2a R2:** your build's `goo_engine_light_groups.py` has `mask = 1 << (bit % SIZEOF_INT)` with `SIZEOF_INT = 32`. Gate 2a's D25 warning now judges membership by the named groups, and D26's canonical bits must not assume Goo's encoding (`SHADER_INFO_PLAN.md` §5.2) | 0.2 | Exact |
| Light groups with more than 127 named groups | **Documented limitation; no parity claimed** | Goo numbers at most 127 names; the name at index 127 then shares the default group's bit and later names get none, and which names those are depends on Goo's session-dependent order. Fuzion applies the same rule to its sorted order (D26), so the export stays reproducible, and warns, naming the names affected (gate 2b, 15 December 2026; unit test `LightGroups.test_more_than_127_names_follow_goos_rule`). Goo's own result then changes between sessions, so no Goo comparison is meaningful | 0.2 | — (Goo itself is not reproducible) |
| Ambient lighting (Shader Info output) | **Partially implemented (M1; output validated in gate 2a, closed 15 December 2026; exact for uniform worlds only)** | `fz_ambient`: a uniform world's colour × strength, exact (level G, used by every Shader to RGB scene). Other worlds use Armory's irradiance SH, without Goo's calibration yet. Gate 2a adds the Shader Info output: a uniform world of Strength 2 in the gating scenes, an environment-image world measured only (`lit_s2r_infoenv_forward`; INFO in R2, worst mean ΔE_OK 0.1626, Armory's harmonics, not Goo's probe) | 0.2 | Exact for uniform worlds; close otherwise |
| Area lights in lit-node materials and Shader Info | Not implemented | M1: an area light is lit like a point light of the same power in lit-node materials, and the exporter warns, naming each one. Goo's LTC area lighting is not in Phase 3 (plan §2). | 0.4 | Approximate |
| Toon BSDF (falls back to Diffuse in Goo) | **Implemented in eligible projects (D18); automated Windows validation ACCEPTED and milestone CLOSED (14 December 2026, 0 Fuzion failures; `FuzionSDK-toon-0015`, commit `c310395`; in the C20 run, c20b, all 17 export comparisons of `FuzionSDK-c20-0016` against it were identical, so patch 0016 changed no export it covers). AV TEST check deferred, not waived.** Not implemented elsewhere, by decision | D18 (`PHASE3_PLAN.md` §9.7): drawn as Goo draws it, as a Diffuse BSDF with the node's colour (clamped to ≥ 0) and normal, Size, Smooth and the component ignored, **only in projects that already contain Goo-specific material nodes**, on Armory's own path (forward and deferred) and inside Shader to RGB. **Toon materials in those projects can look different from stock Armory**, which ignores the node and keeps the surface at its defaults (0.8 grey, specular 1). Goo-free projects, Toon-only projects included, and AV TEST (if it has no Goo-node materials) stay byte-identical to stock, with stock's "not supported" warning. SDK patch 0015 (conditional extension nodes) and `engine/fuzion_armory/nodes/toon.py`. Tested here: Toon-only project identical to stock; Toon shaders equal to their Diffuse twins' except the clamp; GLSL images exact against the Diffuse reference in four light states, forward and deferred (`M2_STATUS.md` §14). Windows (`M2_STATUS.md` §14.8): Krom vs Goo worst mean ΔE_OK 0.0402 with 0.0 % over threshold, Krom vs analytic 0.0491, every light visible, all 14 comparisons with `FuzionSDK-c18` identical. AV TEST's own export check (`project_identity.py`) is deferred, not waived: it runs once AV TEST exists, and a difference there is a finding, not covered by this acceptance. An opt-in for Toon-only projects may be proposed separately; not implemented | 0.2 | Exact (same fallback), in eligible projects |
| Multiple shadowed suns | Not implemented | Optional second cascaded sun. M1: the exporter warns when a scene has more than one sun, since Armory and Fuzion light only one | 0.4 | Limited by Armory's single-sun design (C8) |
| Soft-falloff sphere integral (`fz_sphere_integral`) | Partially implemented (M0) | GLSL written from the published closed form, sampled at Goo's 64 × 64 nodes. Level G: on Mesa llvmpipe it is within 2.7e-4 of Goo's own table lookup (M0 target 1e-3); the same check passed on your GPU in the final M0 run. The exact curve would differ from Goo by up to 2e-2. Used by every lit-node material from M1 for soft-falloff lights. Legal review flagged in `docs/PROVENANCE.md`. | 0.2 | Exact (within 3e-4) |
| Light units and per-type diffuse terms (sun, point, spot; soft falloff on and off) | **Implemented (M1, validated)** | The exporter writes Goo's units per light (`fz_diff`, `fz_spec`, `fz_radius`, `fz_soft`, `fz_spot_blend`; unit-tested against `tools/parity/light_model.py`), and lit-node materials use them (D7: point and spot lights 2.533 times brighter than in stock Armory materials, a sun 0.979 times). Colour and strength changed at run time keep the right brightness. Level G: matches the analytic reference with a sun, point and spot light. Windows (M1 final run): R and P pass for sun, point and spot, moved, turned and recoloured. | 0.2 | Exact |
| Light influence radius (light threshold, custom distance) and its smooth cut-off | **Implemented (M1, validated)** | `fz_influence` with the scene's light threshold and each light's custom distance (`fz_infl`, `fz_cutoff`). Level G in the light-state scenes. Stock Armory materials keep their hard cluster radius. Windows (M1 final run): R and P pass in the light-state scenes. | 0.2 | Exact |
| Number of lights | **Partially implemented: D13 validated in M2 part 1 (16 lights in lit-node projects); Goo allows 128** | Goo evaluates up to 128 lights; lit-node materials read Armory's light array, so they light as many as Armory does. **Found in M1:** without the shadow-map atlas Armory lights at most **4** point and spot lights (`write_data.py`, `getMaxLights`), whatever Max Lights says; with the atlas, Max Lights (16 by default). The exporter warns in every project that has more lights than its cap, with the count and the fix, and the game logs a warning when more lights are on than are lit, so no light is dropped silently (stock Armory drops them without a message). **D13 option (a), SDK patch 0012 (M2 part 1):** projects with lit-node materials use the render path's Max Lights with or without the atlas; Goo-free projects keep Armory's 4 and stay byte-identical to stock (identity scenes; `d13.*` checks: 16 lights uploaded in the lit-node scenes, 4 in Goo-free ones). `lit_s2r_many_forward` and `lit_s2r_many_deferred` light 16 point lights and match the analytic reference locally. **Limitations (documented):** without the atlas Armory binds only 4 point and 4 spot shadow maps, so a fifth shadowed light of a kind is lit without shadows (the game logs it); stock materials in a lit-node project are also lit by up to Max Lights (one setting per project); Blender greys out Max Lights when the render path's Shadows are off, but the value still applies. **M2 Windows run 1 (Krom, RTX 5070):** every lit-node project used 16 lights and every Goo-free project 4; in the 16-light scenes, forward and deferred, every light changed the image visibly. Validated by the rerun (M2b, 0 Fuzion failures). Still partial against Goo: 16 lights instead of Goo's 128, and at most 4 shadowed point and 4 shadowed spot lights without the atlas. | 0.2 | Max Lights (16 by default) in lit-node projects after D13; at most 4 shadowed point and 4 shadowed spot lights without the atlas; frame times at 1, 4 and 16 lights in M5 |
| Soft shadows from the light radius (`use_soft_shadows`, on by default in Goo) | Not implemented | Armory draws PCF shadows with a fixed kernel. Parity renders turn Goo's soft shadows off (`docs/phase3/REFERENCE_RENDER_SETTINGS.md`). **Flagged deviation from Goo's default look.** | 0.4 (candidate) | Approximate (radius-dependent PCF kernel) |
| Sun shadow fade at the far end of the cascade range (the light's Cascade Fade, 0.1 by default) | Not implemented | Goo fades its last sun cascade out towards the far end of its range (`lights_lib.glsl` `sample_cascade_shadow`); Armory blends only between cascades, so Fuzion's sun shadows keep full strength there. With an orthographic camera Goo's cascades span −clip end..+clip end, so the fade can reach shadows near the far clip. Found in M2; the shadowed test scenes keep every shadow receiver in front of the fade (`docs/phase3/REFERENCE_RENDER_SETTINGS.md`, test-scene conditions). **Flagged deviation from Goo's default look.** | 0.4 (candidate) | Exact (a weight on the last cascade) |
| Contact shadows (per light, off by default) | Not implemented | Screen-space ray march against depth. Parity scenes keep them off (test-scene conditions) | 0.4 | Close |
| Screen-space effects on lit-node materials (SSAO, SSR, SSRS, voxel AO/GI) | Not implemented | Lit-node materials draw in the `fz_forward` pass after Armory's deferred G-buffer, so Armory's screen-space passes do not see them. Goo applies its own GTAO and SSR to them. Planned with C.4's AO and refraction rows. | 0.4 | Close |
| Shadows in lit-node materials (sun, point and spot; atlas and separate maps) | **Implemented, validated in M2 part 1; shadow edges approximate (documented)** | Lit-node materials read Armory's shadow maps and honour the material's Receive Shadow setting and each light's shadow flag, as stock Armory does. **M1 Windows runs (INFO, not resolved by M1):** `shadows_forward` up to 63.0 %, `atlas` 11.3 %, `shadowspot` 8.4 %, `shadowpoint` 8.2 % of pixels over threshold against Goo. **Diagnosed in M2:** shadow acne from Armory's small depth bias where Goo offsets the shaded point towards the light, plus the stock defects C16 (wrong shadow-map slot and depth range) and C17 (spot matrix never uploaded) and the Fuzion defect F1 (sun matrix of the last light drawn). **M2 part 1:** Goo's shadow model in lit-node materials (`fz_shadows.glsl`: the point moved towards the sun by Goo's bias; for point and spot lights, Goo's distance along the light's own axes, with Armory's PCF), Goo's bias and clip start exported per light (patch 0011), and each light's own slot, depth range and matrix uploaded by `fuzion.Lights` (C16, C17 and F1 worked around). The shadowed scenes now have pass marks: outside a ±3 px band around the shadow edges of Goo's model, the usual tolerances; inside it, at most 10 % of pixels over ΔE_OK 10 (PHASE3_PLAN.md §6.4). Local result (Mesa llvmpipe against the analytic reference): `shadows_forward`, `shadowspot`, `shadowpoint` and the culling scenes pass with at most 0.03 % of pixels over threshold outside the band and 0.27–3.2 % of band pixels over 10. The atlas scene is not modelled locally and is checked in Krom only. **Goo's model against real Goo renders** (`tools/parity/goo_shadow_model_check.py` on your M1 retest's images, `M2_STATUS.md` §2.4): all 16 states of the four shadowed scenes pass the same pass marks once the sun's shadow is left out (worst mean ΔE_OK × 100 0.026, at most 0.029 % of pixels over threshold, band at most 3.4 %), so the point and spot shadow models and light units match Goo. M1's Goo sun shadows could not be judged: with the camera's default clip end (1000), Goo's sun cascades had texels of about 0.54 m. The M2 scenes set the clip end to 7.0, and the one-cascade scene a cascade size of 4096, so Goo's sun shadows are about one pixel sharp (test-scene conditions, `REFERENCE_RENDER_SETTINGS.md`). **M2 Windows run 1 (Krom on Direct3D 11, FuzionSDK-m2):** in all six shadowed scenes Krom vs Goo, Krom vs analytic and Goo vs analytic passed these pass marks (Krom vs Goo: at most 0.021 % of pixels over threshold outside the band, band at most 1.9 %), including Goo's sun shadows. The two `glsl_vs_analytic` failures of the spot scenes were the harness defect H4 (section B), not the shaders. **Validated by the rerun (M2b, 14 December 2026):** 0 Fuzion failures, the same Krom vs Goo numbers, and the GLSL checks pass with the Direct3D bias confirmed. The M1 shadow comparisons are resolved. Remaining differences, kept as limitations: shadow edges (Armory's 3×3 PCF against EEVEE's filtering, within the ±3 px band pass mark), and Goo's sun cascade fade (its own row, not implemented). | 0.2 | Close: shadow edges differ (3×3 PCF against EEVEE's filtering); interiors exact |

### C.3 Depth and screen space

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Scene depth sampling | Not implemented | Screenspace Info | 0.3 | Close |
| Scene colour sampling | Not implemented | Screenspace Info, refraction copy | 0.3 | Close |
| Depth-based effects (soft intersections, fog, edges) | Not implemented | Built from the two rows above | 0.3 | Close |
| Programmable depth (Set Depth) | Not implemented | See C.1 | 0.3 | Exact |

### C.4 Transparency, masking, outlines and compositing

| Feature | Status | Remaining work | Phase | Exact-parity outlook |
|---|---|---|---|---|
| Blend modes Opaque, Clip, Blend; alpha threshold | Not implemented | Map to `arm_blending` and `arm_discard` | 0.4 | Exact for Opaque, Clip, Blend |
| Blend mode Hashed | Not implemented | Clip plus dither | 0.4 | Approximate: needs EEVEE's temporal accumulation |
| `shadow_method`, `show_transparent_back` | Not implemented | Map to `arm_cast_shadow` and cull mode | 0.4 | Exact |
| Screen refraction | Not implemented | Enable the refraction parser; map settings | 0.4 | Close |
| Holdout and custom holdout | Not implemented | Write alpha 0 and colour 0; define composition | 0.4 | Close |
| Material-specific masking (mask IDs for outlines and effects) | Not implemented | Per-material mask ID target | 0.4 | — |
| Outlines: inverted hull (D5) | Not implemented | Fuzion outline option generating a `next_pass` shell, including skinned meshes | 0.4 (may move earlier) | Exact for a modelled hull |
| Outlines: screen-space edges (D5) | Not implemented | Post pass on depth and normals with mask IDs | 0.4 | Approximate (Goo users build these in material graphs) |
| Line Art / Freestyle lines | **Technically blocked (exact)** | Approximations: bake Line Art to meshes at export (static geometry only), or runtime silhouette and crease extraction. Both are large. | 0.4 (investigate) | Blender computes these lines offline from the whole scene's geometry; a game cannot reproduce that exactly per frame |
| Grease Pencil objects in game | Not implemented | Investigate converting strokes to mesh ribbons at export | 0.4 (investigate) | Approximate |
| Bloom (restored EEVEE settings) | Not implemented | Map `eevee.bloom_*` to Armory bloom (C3) | 0.4 | Approximate (different kernel) |
| Ambient Occlusion node and GTAO | Not implemented | Map to Armory SSAO | 0.4 | Approximate |
| Render passes (bloom pass, AOVs, cryptomatte) and the compositor | **Technically blocked (as offline passes)** | Reproduce chosen effects as Armory post-process passes instead | 0.4 (document) | Blender's compositor runs after rendering on finished passes; Armory has no runtime compositor graph |
| Colour management: Standard | Partially implemented (M0) | Tonemap "Standard (sRGB)" (patch 0006, see C9). Krom and Goo grey ramp within one 8-bit step on Windows (M0 final run). Not chosen automatically from the view transform. | 0.2 | Exact (within one 8-bit step) |
| Colour management: Filmic, AgX, looks | Not implemented | LUT or new operator. AgX is Goo's **default** view transform, so a Goo scene left at its defaults will not match until this is done (**flagged deviation**). | 0.4 | Close with a LUT |
| Render anti-aliasing (64 samples and a 1.5 px film filter by default) | Not implemented | Armory has its own FXAA, SMAA and TAA; none is the same filter. Parity renders use one sample and no filter on both sides. **Flagged deviation from Goo's default look.** | 0.4 | Approximate |
| Output dither (on by default in Goo) | Not implemented | Cosmetic noise of up to one 8-bit step. Not planned unless requested. **Flagged deviation.** | — | Exact if added (noise pattern aside) |

### C.5 Engine-level Goo features

| Feature | Status | Notes |
|---|---|---|
| Restored EEVEE Legacy settings (scene, light and material) | Not implemented | Settings mapping (C3), phases 0.2–0.4 |
| Colour-band OKLab interpolation (stock Color Ramp) | Not implemented | Phase 0.3 |
| Goo authoring tweaks (texture modifier random UV, auto-close strokes, Geometry Nodes camera override, constraint invert) | Not applicable at runtime | These are evaluated in Blender before export; the exporter sees their results |

## D. Stock-node gaps relevant to NPR (unchanged from Phase 1 §8)

Float Curve, White Noise, AO (colour), Refraction BSDF, Metallic BSDF,
Gabor, legacy MixRGB: all **Not implemented**, phases 0.2–0.4. Toon BSDF:
**implemented in projects with Goo-specific material nodes only** (D18, M2
part 2; see C.2), not implemented elsewhere by decision. Shader to RGB:
**Partially implemented** in M1 (see C.2).

The coverage regression test confirms Fuzion supports every node stock Armory
supports. On 4.4.0: 66 accepted, 2 accepted with warnings, 26 unsupported.

## E. Cross-cutting

| Requirement | Status | Notes |
|---|---|---|
| Frame-time measurement (VSync off) | Implemented in the harness (M0) | `perf_lights_1`, `perf_lights_4`, `perf_lights_16`: a deferred 1920×1080 scene with a shadowed sun and 1, 4 or 16 point lights, stock vs Fuzion; mean, p50, p95, p99 and max frame time over at least 300 frames and 8 s after a 2 s warm-up. The report records which GPU Krom used, sampled inside the timed window and decided by which adapter holds Krom's GPU memory (`runtime.gpu`). **Final M0 run, RTX 5070 Laptop GPU:** means of 1.315, 3.369 and 3.571 ms (Fuzion SDK) against 1.325, 3.397 and 3.576 ms (stock). The step from 1 to 4 lights is CPU-bound: Armory switches from its single-light path to light clusters rebuilt on the CPU every frame (Krom used over one full core, the RTX's 3D engine 27–29 % busy). The rendering adapter is named only when the memory counters single it out. Lit-node materials are added in M5. **Correction found in M1:** the scene had no shadow-map atlas, so Armory lit 4 of the 16 point lights (`M0_STATUS.md` §5.5). The 16-light figure therefore measures a 16-light scene with 4 lit, and the "nearly flat" 4-to-16 step is withdrawn. M5 measures 16 lit lights under D13. **M2 part 1** adds `perf_cull_*` (D15's cost, above); the timed scenes now include lit-node materials. |
| Skinned and animated meshes with NPR materials | Partially implemented (M1) | `lit_s2r_rig_forward`: a skinned, animated rig with a Shader to RGB material under moving lights. Exported, compiled and run headless here: the skinned lit-node shader is built, and each light state is captured with the arm held at its posed angle (1.2 rad). It has no analytic reference; the Windows run compares Krom with Goo for the posed states. **First Windows run:** pose and light states correct, but 5.2–5.5 % of pixels over threshold (limit 1 %): Goo shades the flat rig with the deformed mesh's face normals, and draws the open column's back faces. **Fixed:** flat-shaded skinned lit-node materials now use the deformed face normals (screen-space derivatives), and the rig scene sets Two-Sided (next row). A model of both effects matches your Krom capture to within 5 front-face pixels. **Validated on Windows (M1 final run):** the rig matches Goo (worst mean ΔE_OK 0.0507, 0.033 % of pixels over threshold). Still open: smooth-shaded skinned meshes use GPU-skinned vertex normals, which can differ slightly from Goo's recomputed ones (not measured yet). Every later lit-node and depth feature also needs a skinned variant (S column). |
| Two-sided materials (Goo's Backface Culling off vs Armory's Two-Sided) | **Implemented (D15), validated in M2 part 1** | Blender, and so Goo, draws both sides of a face unless Backface Culling is on; Armory culls back faces unless the material's Two-Sided is on. **D15, SDK patch 0013 (approved 13 December 2026):** for lit-node materials only, the authored Backface Culling decides the camera pass (off: both sides; on: back faces culled), and the shadow pass always draws both sides, as Goo's legacy shadow pass does. Stock materials keep Armory's Two-Sided and Cull Mode; no global render setting changes; with the render path's culling off, Armory's settings apply unchanged. Lit-node materials that draw back faces flip the normal before the node graph (Fuzion defect F2, fixed). Checks: `d15.fuzion.<scene>.cull_modes` reads every material's camera and shadow cull modes from the exported data and the flip from the generated shaders; Goo-free identity scenes stay byte-identical to stock. Scenes `lit_s2r_cull_forward` and `lit_s2r_cull_deferred`: an open bowl and a closed ball with Backface Culling off and on, and a stock-material ball, under a shadowed sun and a shadowed point light, moved and turned. Locally they match the analytic reference (open bowls' insides seen only with culling off; both bowls cast shadows from both sides; the stock ball's own pixels are left out of the comparison because the reference does not model stock shading, but its shadow is compared). Frame-time cost: `perf_cull_off`, `perf_cull_on` and `perf_cull_stockshadow` (36 open and closed meshes, 1920×1080, shadowed sun and point light) give the camera pass's and the shadow pass's share of D15 (`perf.d15_cost`). **M2 Windows run 1:** the cull-mode checks and both culling scenes passed in Krom and against Goo, forward and deferred. Frame times on the RTX 5070 Laptop GPU: Backface Culling off 1.770 ms, on 1.745 ms, stock-style culled shadow maps 1.627 ms (means), and in the rerun 1.835, 1.725 and 1.693 ms. D15's total cost against stock culling is 0.14 ms in both runs; its split between the camera pass (0.025 then 0.110 ms) and the shadow maps (0.118 then 0.032 ms) is within run-to-run variation and not resolved (`M2_STATUS.md` §11). Validated by the rerun (M2b). Not covered: a non-default Armory Cull Mode on a lit-node material. Design: `docs/phase3/PHASE3_PLAN.md` §9.2. |
| Animated node inputs (keyframes or drivers on node sockets) | Not implemented | Needed for Water Ripples Time and similar; phase 0.3 |
| Forward NPR pass in deferred projects (D1) | **Implemented (M1, validated)** | Patch 0009: deferred render paths draw extension forward contexts (`fz_forward`) after the deferred light pass, into the same HDR target and depth. Deferred Shader to RGB scenes match the forward ones and the analytic reference at level G, and Goo in Krom on Windows (M1 final run). |
| Direct support for Goo materials (no manual shader recreation) | **Architecture in place and validated** | The extension point routes Goo node types to Fuzion parsers. Twirl is the first, with exact parity in Krom. |
