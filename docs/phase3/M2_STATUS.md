# Fuzion Engine — Phase 3 milestone M2 status (part 1: shadows, D13, D15)

Status: **part 1 VALIDATED** (14 December 2026). The Windows rerun reported
1422 passed, 0 failed, 0 failures on the Fuzion SDK, and you approved part 1's
closure (§11). Validated with `FuzionSDK-m2` built from commit `713e3ef`,
test code at commit `0e55e1f`. **Part 2 is authorised** and in progress (§12).
Its first step, **the C18 correction (SDK patch 0014), is VALIDATED** (14
December 2026): the Windows retest reported 2,105 passed, 0 failed, 0
failures on the Fuzion SDK, with `FuzionSDK-c18` built from commit `35b97e6`
and test code at commit `7a88bc7`, and you approved C18's closure (§13.6).
**Toon BSDF (D18, patch 0015): CLOSED, automated Windows validation
accepted** (14 December 2026; 2,266 passed, 0 failures on the Fuzion SDK,
§14.8). AV TEST's own check is **deferred, not waived**, until AV TEST
exists. **The C20 World background for orthographic scene cameras (D19,
D20, patch 0016): CLOSED, automated Windows validation accepted under D21**
(15 December 2026, §15.14): the retest reported 3,943 passed, 0 failed, 0
failures on the Fuzion SDK, with `FuzionSDK-c20-0016` built from `35a7a07`,
test code at `2d70756`, and cmft's OpenCL off in all 227 exports. This
closes patch 0016's scope only: **C20's perspective-camera cases stay
open**, and so does stock C20 wherever the setting is off. Under D21 the
radiance maps were byte-identical; that does not validate Armory's default
OpenCL path. D22 was a design proposal only (`C23_PROPOSAL.md`); D23 and
D24 are not approved, so nothing is built for C23. **Shader Info gate 2a
(four outputs, D25): CLOSED, accepted on 15 December 2026** (§16.13): the
automated Windows validation (R2, §16.12) and your manual Krom record.
Windows run 1 (`FuzionSDK-si-2a`) was not accepted: 15 failures on the
Fuzion SDK, 14 from a defect in the D25 light-group warning (fixed in the
exporter, `7094a92`) and 1 from a gap in the previous-SDK identity check
(H10, fixed in the harness, `6d0a772`) (§16.9). Run 2 (R2), with
`FuzionSDK-si-2a-r2` built from `94878f8` and test code `94878f8`, reported
4,970 passed, 0 failed, 0 failures on the Fuzion SDK; all 15 run 1 failures
are resolved, and you accepted the D25 correction, H10, the 105
previous-SDK comparisons, D21 and the Shader Info rendering comparisons.
The record of the live Krom windows, missing from the R2 package, was made
with `WINDOWS_M2P2_SI_2A_KROM_VIEW.md`: all eight scenes showed their
geometry, changed lighting and closed normally (exit code 0), with no error
reported. **Shader Info gate 2b (light groups; D26, D27, D28): CLOSED,
accepted on 15 December 2026** (§17.11). Windows run 1 had 3 failures, all
in the test code (fixed in `f3c9c1c`, §17.9). R2, on the same
`FuzionSDK-si-2b` (built from `c341804`) with test code `97a69e5`, reported
5,359 passed, 0 failed, 0 failures on the Fuzion SDK. Your manual Krom
record was made in the same procedure. Light groups in Shader Info are
implemented and Windows-validated; `FuzionSDK-si-2b` was the accepted
baseline until F3's closure and is now the previous accepted baseline
(§17.27). A material's own BSDF light-group masking (M3), Self Shadows
(gate 2c, eligible for separate authorisation since F3's closure, not yet
authorised) and Shadow ID stay *Not implemented*, each with its warning.
*(Updated 19 December 2026, at F3's closure. This read: "`FuzionSDK-si-2b`
is the accepted baseline." and "Self Shadows (gate 2c, not authorised)".)* New open defect H11 (Goo's own light-group script overflows
Python's recursion limit in the export processes; no result affected).
Its diagnostics (S0–S4, no fix) are approved: S1 reproduced the loop with
a stand-in for Goo's handler and Armory's real one, and S2 confirmed it on
your Goo Engine under both SDKs (§17.13–§17.15, `H11_RESULTS.md`). On 16
December 2026 you approved its cause as stock defect **C25** (open), kept
H11 open until the Python-error log check is accepted, recorded **F3** as
an open Fuzion defect with **gate 2c blocked** until an F3 correction is
approved and validated, and authorised S2b and S0b as diagnostics only.
S2b's Linux part is done (§17.16), and its Windows run is reviewed
(§17.17): C25 confirmed on Goo under both SDKs, (b1)'s substitution
removes it, F3 not reproduced through Play and Build (live patching
untested), and candidate stock defect C26 confirmed in the exported data
on Goo, with its reclassification proposed. The decisions it raises are
in `H11_S2B_DECISION_MEMO.md`. S0b's 27 tracebacks outside handlers
were classified on 16 December 2026 as incomplete end-of-file traceback
headers, cause unknown (§17.18; their current tracking label, after
D-12, is in §17.22); the log-check design for them is approved, judged
against a reviewed set, and not built (§17.19). They are tracked under
H11 as a separately counted item (D-11), and a diagnostic for their
cause is proposed (D-12, §17.20). Its read-only Stage 0 is done and
closed (D-12a): all 149 headers in seven results folders have the same
shape, and the timing reading is corrected (§17.21). Stages 0b (D-12f)
and 0c (D-12g), read-only readings of ten logs and then of all 2,257 in
full, are accepted, and D-12's identification question is closed: all
149 are structurally linked, by log ordering and counts, to earlier
`depsgraph_update_post[0]` exception-print failures, with the
buffering/release mechanism inferred, not experimentally demonstrated
(§17.22). D-12b
and D-12c are held in reserve; T-1, T-2, T-2b, T-3 and R-11 stay
formally inconclusive. *(Updated 17 December 2026. This sentence ended:
"the rest of D-12 is revised and not authorised (§17.21).")* D29, the
log check and SDK patch 0017 are not authorised. D23 and D24 stay
pending. The F3 correction, **F3-A (SDK patch 0018), is validated, and
F3 is CLOSED** under F3A-7, within its approved scope (19 December 2026,
decision D-F3W-1; §17.27): its corrected Linux functional validation was
accepted on 18 December 2026, its controlled A15 timing (informational)
on 19 December 2026, and its Windows validation (5,845 passed, 0 failed,
0 failures on the Fuzion SDK) on 19 December 2026. **`FuzionSDK-f3a`**,
built from `b7584c2` with patches 0001–0016 and 0018, is the accepted SDK
baseline; `FuzionSDK-si-2b` is the previous accepted baseline. **Gate 2c
is eligible for separate authorisation**; nothing for it has started
(§17.23–§17.27). *(Updated 19 December 2026. This read: "D29, the log
check, SDK patch 0017 and any F3 fix are not authorised. D23 and D24 stay
pending. Still no SDK patch beyond the 16.")* *(Updated again 19 December
2026, at F3's closure. This read: "The F3 correction, F3-A (SDK patch
0018), is implemented: its corrected Linux functional validation was
accepted on 18 December 2026, and its controlled A15 timing
(informational) on 19 December 2026; the Windows run is pending and F3
stays open (§17.23–§17.26).")*

M2 is built in two parts (`PHASE3_PLAN.md` §9.4), so the shadow work is
checked on your machine before Shader Info builds on it (Shader Info's Cast
Shadows output is these shadows):

- **Part 1 (this document):** shadow parity in lit-node materials, D13
  option (a) and D15.
- **Part 2:** Shader Info (five outputs), Toon BSDF, per-node light groups,
  Self Shadows (plan §5), and the C18 correction (SDK patch 0014, D16 and
  D17) as its own commit. Authorised on 14 December 2026, after part 1
  passed.

M2 is complete only when both parts pass on Windows with 0 failures on the
Fuzion SDK. Remaining in part 2: Shader Info, per-node light groups and
Self Shadows, each with its own Windows acceptance. Still tracked
separately: C13, C15, C16, C17, the candidate C19, C20's perspective-camera
cases and stock C20 (patch 0016, validated, covers orthographic scene
cameras only, where its setting is on), the candidate C21, the candidate
C22, the stock defect C23 (§15.8; design proposal in `C23_PROPOSAL.md`,
§15.13; D23 and D24 not approved), the candidate C24, harness defect H6,
AV TEST's own checks (deferred, not waived) and the shader licensing
review, which is a release blocker that no rendering result clears. C18 is
fixed by patch 0014 where its settings are on (§13.6). The M1 shadow
comparisons are resolved by part 1's validation (§11).

## 1. What part 1 delivers

| Item | Files | Plan |
|---|---|---|
| **SDK patch 0011**: Iron declares two optional light fields, `fz_shadow_bias` (Goo's bias in world units, 0.05 × the light's Bias) and `fz_shadow_near` (the light's shadow clip start) | `sdk/patches/0011-*.patch` | §9.4 |
| **SDK patch 0012** (D13 option (a)): an exporter hook `max_lights`; projects with lit-node materials use the render path's Max Lights (16 by default) with or without the shadow-map atlas; the Max Lights field can be edited without the atlas in those projects | `sdk/patches/0012-*.patch` | §9.1 |
| **SDK patch 0013** (D15): an exporter hook `cull_modes(material)` that sets a material's camera and shadow-map cull modes separately, and `make_mesh.draws_back_faces()` | `sdk/patches/0013-*.patch` | §9.2 |
| **Goo's shadow test in lit-node materials**: a sun's shadow is compared at the shaded point moved towards the sun by Goo's bias; a point or spot light's at the point's largest coordinate in the light's own axes minus the bias, no nearer than its clip start; Armory's shadow maps and 3×3 PCF | `engine/fuzion_armory/glsl/fz_shadows.glsl`, `engine/fuzion_armory/lighting.py` | §9.4 |
| **Each light's own shadow data**: `fuzion.Lights` uploads each light's shadow-map slot and depth range (`_fzPointShadow`), the sun's own matrix (`_fzSunShadowMatrix`, with Iron's atlas tile) and the spot's own matrix (`_fzSpotShadowMatrix`); it logs when a fifth shadowed light of a kind is lit without shadows | `engine/Sources/fuzion/Lights.hx` | §8 below |
| **Light values**: the exporter writes Goo's bias and clip start per light | `engine/fuzion_armory/lights.py` | |
| **D13 and D15 hooks**, registered only in projects with lit-node materials | `engine/fuzion_armory/hooks.py` | §9.1, §9.2 |
| **F2 fix**: lit-node materials that draw back faces flip the normal before the node graph | `engine/fuzion_armory/lighting.py` | §8 below |
| **Test scenes**: the four shadowed scenes with pass marks, `lit_s2r_many_*` (16 lights), `lit_s2r_cull_*` (D15) and `perf_cull_*` (frame times) | `tools/baseline/fuzion_baseline.py` | §5 below |
| **Local shadow maps**: the GL check draws Armory's shadow maps itself (sun cascades, point cube maps, spot maps) from the uploaded matrices | `tools/tests/shadow_maps.py`, `tools/tests/lit_scene_check.py`, `tools/tests/headless_krom/headless_krom.js` | |
| **References**: Goo's shadow model, the shadow-edge band, the culling scene's geometry and the stock-object mask | `tools/parity/references.py`, `tools/parity/parity_lib.py` | §6.4 |
| **Goo model check** against real Goo renders | `tools/parity/goo_shadow_model_check.py` | §2.4 below |
| **Suite checks**: `d13.*`, `d15.*`, band pass marks in `parity.s2r.*`, `perf.d15_cost`; unit tests for all of the above | `tools/tests/run_tests.py`, `tools/tests/unit_tests.py` | |

Patches 0001–0010 are unchanged. Projects without lit-node materials do not
register the hooks, so their exports stay byte-identical to stock (identity
scenes, checked on every run).

## 2. Shadow parity

### 2.1 What the M1 comparisons showed

Your M1 runs measured the shadowed scenes against Goo as INFO: up to 63.0 %
of pixels over threshold in `shadows_forward`, 11.3 % in `atlas`, 8.4 % in
`shadowspot` and 8.2 % in `shadowpoint`. The side-by-side images of the M1
retest showed four causes:

- **Shadow acne.** Armory offsets the shadow-map depth by a small constant;
  Goo moves the shaded point towards the light by its bias (0.05 world units
  at the default Bias of 1). Armory's lit-node shadows had acne where Goo had
  none.
- **Stock defect C16.** Without the atlas, a light can read another light's
  shadow map or depth range (§8).
- **Stock defect C17.** A single spot light's shadow matrix is never uploaded
  (§8).
- **Fuzion defect F1.** The sun's shadow used the matrix of the last light
  drawn (§8).

There was also a fifth cause, on Goo's side: see §2.4.

### 2.2 Goo's shadow model, as built

Read from Goo Engine 4.4.3's legacy EEVEE (`gooengine/` draw engine):

- **Sun:** `eevee_shadows_cascade.cc` fits each cascade to a bounding sphere
  of its slice of the camera frustum, snaps it to texels and sets the bias to
  0.05 × Bias world units; `lights_lib.glsl` compares the depth at the shaded
  point moved towards the sun by that bias.
- **Point and spot:** `eevee_shadows_cube.cc` renders a cube map (a spot
  whose cone fits one face renders only that face), with near = the light's
  clip start and bias = 0.05 × Bias; the test compares
  `max(near, largest |coordinate| in the light's own axes − bias)`.
- **Filtering:** hardware bilinear comparison (the shadow pools are created
  with `DRW_TEX_COMPARE`).

Fuzion reproduces the first two in its own code (`fz_shadows.glsl`) and keeps
Armory's 3×3 PCF for filtering. The analytic reference
(`references.goo_shadow_visibility`) draws Goo's hard shadows with the same
model.

### 2.3 Pass marks for shadow edges

Armory's PCF and Goo's filter soften an edge differently, so a band of ±3
pixels around the analytic shadow boundaries is judged separately: at most
10 % of its pixels may be over ΔE_OK × 100 = 10; outside it the usual
tolerances apply (mean ΔE_OK × 100 ≤ 1, at most 1 % of pixels over 2). The
band comes from the scene description, never from the images, so it cannot
grow to hide a difference (plan §6.4).

Basis, measured here (generated shaders with the uploaded uniforms against
the analytic reference, Mesa llvmpipe):

| Scene | States | Band pixels over 10 | Outside the band, pixels over 2 | Worst mean ΔE_OK × 100 |
|---|---|---|---|---|
| `lit_s2r_shadows_forward` (4 cascades, 2 points, spot) | 4 | 0.27–0.59 % | ≤ 0.030 % | 0.014 |
| `lit_s2r_shadowspot_forward` (1 cascade at 4096, spot) | 4 | 0.64–0.85 % | ≤ 0.012 % | 0.013 |
| `lit_s2r_shadowpoint_deferred` (point cube map) | 4 | 1.1–3.2 % | ≤ 0.030 % | 0.010 |
| `lit_s2r_cull_forward` and `_deferred` (D15) | 3 each | 2.2–3.1 % | ≤ 0.010 % | 0.004 |

Negative tests (unit tests): a missing shadow, a shadow moved by 8 pixels and
an edge moved by 2 pixels along its whole length all fail.

### 2.4 Goo's model against real Goo renders

`tools/parity/goo_shadow_model_check.py` compares Goo's own renders with the
analytic model, using the suite's comparison and pass marks. Run on the 16
side-by-side images of your M1 retest (archived in
`docs/phase3/test-results/m2-goo-model-check/m1b-sbs/`, with the summaries
next to them):

- **As is:** `shadowpoint` passes in all 4 states. `shadows_forward`,
  `atlas` and `shadowspot` fail (about 8–10 % and 1.3 % of pixels over
  threshold).
- **Why:** M1's scenes used the camera's default clip end (1000). With an
  orthographic camera Goo spreads its sun cascades over −clip end..+clip end,
  so its sun shadow texels were about 0.54 m: Goo's sun shadow was a coarse,
  bilinearly filtered smear (absent in `shadowspot`, a partial gradient band
  in `shadows_forward`). Without the sun's shadow, Goo's `shadowspot` render
  matches the model (0.019 % over threshold).
- **With the sun's shadow taken out of the model and the plane pixels it
  could reach left out** (`--coarse-sun-texel 0.537`: within the sphere's
  radius plus two texels of the sun ray through the sphere's centre, on the
  shadow side), **all 16 states pass**: worst mean ΔE_OK × 100 0.026, at most
  0.029 % of pixels over threshold, band at most 3.4 % over 10. That leaves
  out 94,014 of 262,144 pixels (36 %) in each sun scene, none in
  `shadowpoint`; everything else is compared.

So the point and spot shadow models, Goo's bias and the light units match
real Goo renders. **Goo's sun shadow is not yet confirmed:** the M2 scenes
set the camera's clip end to 7.0 (and the one-cascade scene a cascade size
of 4096), so Goo's sun shadows become about one pixel sharp, and your
Windows run's `goo_vs_analytic` checks measure them. The unit test
`GooShadowModelCheck` checks that the left-out zone covers every pixel the
sun's shadow changes and nothing far from it.

### 2.5 Scene conditions changed for this

Recorded in `REFERENCE_RENDER_SETTINGS.md` (test-scene conditions) and in
every report (`s2r.shadow_conditions`, `s2r.shadows`):

- Camera clip range 0.1–7.0 in the shadowed scenes. With four cascades the
  scene falls in Goo's last cascade (−3.15..−7.0), texels about 4.7 mm.
- Goo fades its last cascade out towards the far end (Cascade Fade 0.1): the
  fade starts at −6.65 with four cascades and at −5.6 with one, both behind
  the ground (−5.0). My first choice, clip end 5.6, would have started the
  one-cascade fade at −4.48 and left Goo's sun shadow on the ground only
  about 55 % dark. Armory has no such fade: it is a new matrix row (C.2, not
  implemented), flagged as a deviation from Goo's default look.
- `lit_s2r_shadowspot_forward` uses a cascade size of 4096 in Armory and Goo
  (one cascade spans −7..+7; texels about 3.5 mm). Armory also uses that size
  for its spot maps in that scene.
- Stock defect C18 (§8) is why the clip range starts at 0.1: Armory writes it
  as −6.9..+6.9, which still holds the scene.

## 3. D13 option (a): Max Lights without the atlas

- Projects with lit-node materials: `maxLights` and `maxLightsCluster` in
  `compiled.inc` are the render path's Max Lights and Max Lights Shadows
  (16 each by default), and Iron gets `rp_max_lights`, as Armory already does
  with the atlas.
- Goo-free projects: Armory's 4 without the atlas, byte-identical to stock.
- Checks: `d13.fuzion.<scene>.max_lights` reads both values from the compiled
  shaders and the Iron define. Locally: every Goo-free scene 4/4/none; every
  lit-node scene, and the `materials` coverage scene (which contains a
  Shader to RGB material), 16/16/16.
- `lit_s2r_many_forward` and `_deferred`: 16 point lights in a ring, moved
  and recoloured. `every_light_visible` shows each light changes at least
  5.7 % of the pixels, so a dropped light fails; the generated shaders match
  the analytic reference (worst mean ΔE_OK × 100 0.022, 0.04 % of pixels
  over threshold).

**Limitations** (also in the matrix):

- Without the atlas Armory binds only 4 point and 4 spot shadow maps; a
  fifth shadowed light of a kind is lit without shadows, and the game logs
  it.
- Max Lights is one setting per project, so stock materials in a lit-node
  project are lit by up to Max Lights too.
- Blender greys out Max Lights when the render path's Shadows are off, but
  the value still applies.

## 4. D15: Backface Culling and two-sided shadows

For lit-node materials only:

- **Camera pass:** the authored Backface Culling decides (off: both sides;
  on: back faces culled). Armory's Two-Sided no longer decides for them.
- **Shadow pass:** always both sides, as Goo's shadow pass.
- **Back faces** get the flipped normal before the node graph (F2).

Stock materials keep Armory's Two-Sided and Cull Mode, no global render
setting changes, and with the render path's culling off Armory's own settings
apply unchanged. Goo-free projects, AV TEST included, do not register the
hook.

Checks: `d15.fuzion.<scene>.cull_modes` reads every material's camera and
shadow cull modes from the exported data and the normal flip from the
generated shaders; it passes in all five D15 scenes here.

**Scenes** `lit_s2r_cull_forward` and `_deferred`: an open bowl and a closed
ball with Backface Culling off, the same with it on, and a stock-material
ball, under a shadowed sun and a shadowed point light (authored, sun turned,
point moved). The open bowl's inside is seen only with culling off; both
bowls cast shadows from both sides; the closed balls' shadows are the same
either way. The stock ball's own pixels are left out of the comparison (the
reference does not model stock shading; 6,318 pixels), but its shadow on the
lit-node plane is compared. Locally both pass (§2.3).

**Frame times** (`perf_cull_off`, `perf_cull_on`, `perf_cull_stockshadow`):
36 open and closed meshes, about 440k triangles, deferred, 1920×1080, VSync
off, shadowed sun and point light. `perf.d15_cost` reports the camera pass's
share (off − on) and the two-sided shadow maps' share (on − stockshadow).
The numbers here come from the headless runner's synthetic timing and mean
nothing; the RTX 5070 numbers come from your run. The probe cannot time the
camera and shadow passes separately, so these are whole-frame differences
between otherwise identical scenes.

Not covered: a non-default Armory Cull Mode on a lit-node material.

## 5. Test scenes added or changed in part 1

| Scene | Lights | Reference | Covers |
|---|---|---|---|
| `lit_s2r_shadows_forward` | sun (4 cascades), 2 points, spot | analytic + Goo | clustered shadow maps without the atlas (C16, F1) |
| `lit_s2r_atlas_deferred` | as above | Goo, analytic in Krom only | the shadow-map atlas |
| `lit_s2r_shadowspot_forward` | sun (1 cascade, 4096), spot | analytic + Goo | `_SinglePoint` spot (C17), single-cascade sun |
| `lit_s2r_shadowpoint_deferred` | point (cube map) | analytic + Goo | single point light |
| `lit_s2r_many_forward`, `_deferred` | 16 points, no shadows | analytic + Goo | D13 |
| `lit_s2r_cull_forward`, `_deferred` | sun, point, both shadowed | analytic + Goo | D15, open/closed/mixed |
| `perf_cull_off`, `_on`, `_stockshadow` | sun, point | frame times | D15 cost |

All shadowed scenes now have pass marks (`krom_vs_analytic`,
`goo_vs_analytic`, `krom_vs_goo`); in M1 they were INFO. The Principled
scene stays INFO (D10).

## 6. Results here (Linux, no GPU)

Headless runner in place of Krom, Mesa llvmpipe for the GL checks, SDK built
from this commit's patches 0001–0013:

- Shadowed scenes with the final scene conditions: 292 passed, 0 failed,
  0 failures on the Fuzion SDK.
- Full suite, Blender 4.4.0: two failures in the first run, both from the
  harness, not the SDK: the `materials` coverage scene contains a Shader to
  RGB material, so D13 correctly applies there, but the harness expected
  Armory's 4. The harness now treats any project with a lit-node material as
  lit-node (`lit_project`); both checks pass on the same data.
- Full suite, Blender 4.5.17: the only failures were the two SDK-currency
  checks, because I edited two comments after building that SDK. Rebuilt.
- Final full runs on both Blender versions with the rebuilt SDK: §6.1.

### 6.1 Final local runs

Full suites with the SDK rebuilt from commit `0cf69e6`'s patches, extension
and runtime sources (headless runner, `--skip-world-probes`):

| Blender | Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK |
|---|---|---|---|---|---|---|
| 4.4.0 | 986 | 0 | 45 | 44 | 5 | 0 |
| 4.5.17 | 983 | 0 | 48 | 44 | 5 | 0 |

- All 45 `regression.identical_output.*` checks pass on both, including the
  Goo-free identity scenes (byte-identical to stock apart from the
  documented exceptions).
- Skipped: 22 Goo comparisons (no Goo Engine here), 20 Krom captures (no
  Krom here), the atlas scene's GL check (not modelled locally), the
  original-SDK check and the real Krom run; on 4.5.17 also the three C1
  checks, which apply to Blender 4.4 only.
- The expected stock failures are the stock copy's C10 and C12, as before.

## 7. Windows run 1 (FuzionSDK-m2) and harness defect H4

Your first Windows run of part 1 (14 December 2026): Goo Engine 4.4.3,
`C:\Fuzion\FuzionSDK-m2` built from commit `713e3ef`, with
`--compile --run --headless --goo-render --goo-source`. Results archived in
`test-results/goo-4.4.3-windows-m2/`.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 1413 | 2 | 1 | 81 | 40 | 2 | 0 |

### 7.1 What passed

- **D13:** every lit-node project used 16 lights without the atlas, and every
  Goo-free project kept Armory's 4 (`d13.*.max_lights`). In the 16-light
  scenes, forward and deferred, every light changed the image visibly.
- **D15:** the camera and shadow-map cull modes of every material, the open
  bowl seen and shadowed from both sides, and the mixed scenes with stock
  materials (`d15.*`, `parity.s2r.lit_s2r_cull_*`).
- **Identity:** all 45 `regression.identical_output.*` checks, including the
  Goo-free identity scenes.
- **Shadow parity in Krom:** in all six shadowed scenes (`shadows_forward`,
  `atlas_deferred`, `shadowspot_forward`, `shadowpoint_deferred`,
  `cull_forward`, `cull_deferred`), Krom vs Goo, Krom vs analytic and Goo vs
  analytic all passed their pass marks (§2.3). These are the comparisons that
  were informational in M1. They count as resolved only when part 1 is
  accepted on a run with 0 Fuzion failures.
- **Frame times on the RTX 5070 Laptop GPU** (8 s per run, VSync off,
  1920×1080; the GPU was sampled during the timed frames):

  | Run | Mean | p50 | p95 | p99 |
  |---|---|---|---|---|
  | `perf_cull_off` (Backface Culling off) | 1.770 ms | 1.639 | 3.094 | 3.970 |
  | `perf_cull_on` (Backface Culling on) | 1.745 ms | 1.610 | 2.958 | 3.819 |
  | `perf_cull_stockshadow` (stock-style culled shadow maps) | 1.627 ms | 1.511 | 2.753 | 3.490 |

  D15's cost (`perf.d15_cost`): drawing back faces in the camera pass adds
  0.025 ms mean (0.029 ms median); two-sided shadow maps add 0.118 ms mean
  (0.099 ms median) over stock-style culled ones. Every run where the
  adapter was identified rendered on the RTX 5070; the three stock gameplay
  runs were not identified, as in earlier rounds.
- **Skipped (1):** the atlas scene's GLSL check, which the GLSL check does
  not model (documented); the atlas scene's Krom comparisons passed.
- **Informational, unchanged:** the Principled scene's Krom vs Goo, 3.24 %
  of pixels over the threshold (D10 approximation, measured only), and the
  stock C15 notes.

### 7.2 The two failures

`parity.s2r.lit_s2r_shadows_forward.glsl_vs_analytic` failed in 3 of 4
states (`spot_moved` passed) and
`parity.s2r.lit_s2r_shadowspot_forward.glsl_vs_analytic` in all 4: up to
42.7 % of pixels outside the shadow-edge band over the threshold, with
displaced, wrongly shaped shadows. The same scenes passed Krom vs Goo,
Krom vs analytic and Goo vs analytic.

**Cause: harness defect H4. The generated GLSL is correct; the GLSL check
gave it shadow maps upside down relative to the matrices it was given.**

- Armory's `Uniforms.biasMat` (`Sources/iron/object/Uniforms.hx:25-37`)
  turns a light's clip coordinates into shadow-map coordinates. Its v row is
  0.5y + 0.5w on OpenGL and −0.5y + 0.5w on Direct3D 11 without the atlas,
  because a Direct3D render target's first row is its top.
- Krom on Windows is a Direct3D 11 build. Every shadow matrix your games
  uploaded carries the Direct3D bias: `LWVPSpotArray`, `LWVPSpot`, `casData`,
  and Fuzion's `fzSunShadowMatrix` and `fzSpotShadowMatrix` (`fuzion/Lights.hx`
  multiplies by `Uniforms.biasMat`). That is right for Krom, which also draws
  its maps on Direct3D, and its images match Goo.
- The GLSL check re-renders each state through OpenGL with the generated
  GLSL and the uniforms the compiled game uploaded. On Windows those come
  from the Windows-built `krom.js` (`--headless`). The check drew its own
  shadow maps, assuming the OpenGL bias in two places: it recovered each
  light's view-projection with the inverse of the OpenGL bias, and it
  uploaded the maps in OpenGL row order. With Direct3D matrices, the spot
  maps were therefore sampled mirrored in v.
- Sun cascades (`casData`) stayed consistent by coincidence: the inverse
  OpenGL bias applied to a Direct3D-biased matrix gives the light's
  view-projection mirrored in y, so the map drawn with it is mirrored the
  same way the lookup is. Point lights use cube maps looked up by direction,
  so they were unaffected. That is why `shadowpoint_deferred` and the cull
  scenes passed. In `shadows_forward`, `spot_moved` passed because the moved
  spot's cone no longer reaches the sphere.

**Evidence:**

1. Your run's `fzSpotShadowMatrix` (spot scene, authored state) equals the
   Direct3D bias times the spot's view-projection to within 6.3e-8. With the
   OpenGL bias it is off by up to 1.59. The clustered `LWVPSpotArray` matrix
   of the four-light scene gives the same result.
2. Converting this build's light matrices to the Direct3D bias and running
   the **unchanged** GLSL check here (Mesa, not your GPU) reproduces your
   run's GLSL images: in the authored state of both scenes, only 0.002 % of
   pixels differ by more than 2 levels (at most 24, on shadow edges).
3. So the GPU that ran the GLSL check (your Intel Graphics, OpenGL 4.5) is
   not the cause, and neither is Krom: the same images come out of Mesa.

`evidence/h4_before_after.png` in the archive shows the analytic reference,
your run's GLSL render and the GLSL render after the fix, side by side.

Checked and not affected: Iron's cube-face flips (`LightObject.setCubeFace`
flips ±Y on Direct3D) are not used by the GLSL check, which builds its own
OpenGL cube faces from the light positions; the atlas tile flips belong to
the atlas, which the GLSL check does not model.

### 7.3 The fix (test harness only)

- `shadow_maps.compiled_bias` reads `iron_object_Uniforms.biasMat` from the
  build's own `krom.js` (OpenGL or Direct3D). The light matrices are
  recovered with that bias, and the maps are uploaded in the row order it
  addresses (`orient_rows`).
- `shadow_maps.verify_bias` checks the uploaded `fzSunShadowMatrix`,
  `fzSpotShadowMatrix` and `LWVPSpotArray` against that bias and the
  probe's light matrices. If a matrix fits only the other convention, the
  check stops with an error rather than drawing mirrored maps.
- Each GLSL render's record (`*.glsl.ppm.json`) now has `shadows.bias`
  (convention and what confirmed it), and the `glsl_vs_analytic` line in
  `RESULTS.md` names the bias, for example "shadow maps for the direct3d
  bias compiled into the game (confirmed by fzSpotShadowMatrix,
  fzSunShadowMatrix)".
- **Nothing else changed:** no pass mark, no threshold, no skip and no test
  downgraded. The GLSL check still compares against the analytic reference
  with the same limits. No file that goes into the SDK changed (patches,
  extension or runtime sources), so `C:\Fuzion\FuzionSDK-m2` is reused
  without a rebuild; the SDK currency checks confirm this on the rerun.

**Regression tests** (`unit_tests.ShadowBiasConvention`, 7 tests, and the new
GPU check `tools/tests/shadow_bias_gl_check.py`):

- the bias is read from a `krom.js` for both conventions, and an unknown
  matrix or missing `krom.js` is an error;
- maps drawn for each bias put a quad in the upper half of clip space on the
  correct rows, and the Direct3D bias on unreversed rows (the pre-fix
  behaviour) mirrors it;
- the light matrix is recovered with the compiled bias, and the pre-fix
  recovery is pinned as a mirrored matrix;
- your run's recorded `fzSpotShadowMatrix` and `LWVPSpotArray` (stored in
  the test) are confirmed as Direct3D, and reading them as OpenGL raises;
- on the GPU, a `sampler2DShadow` lookup through each bias finds the quad
  where it should, and the pre-fix case finds it on the wrong side;
- the `RESULTS.md` text names the bias and the confirming matrices.

### 7.4 Results here after the fix

- Unit tests: 142 passed on both Blender 4.4.0 and 4.5.17 (2 skipped each,
  as before).
- The 8 states of the two failing scenes: the OpenGL path gives images
  byte-identical to before the fix. With the light matrices converted to the
  Direct3D bias, the fixed check gives the same images as OpenGL (at most 1
  level apart).
- The six shadowed scenes, Blender 4.4.0, headless: 299 passed, 0 failed,
  0 failures on the Fuzion SDK. All five GLSL checks it models pass, with the
  bias confirmed where the scene has a single sun or spot shadow matrix.

The rerun on your machine (`WINDOWS_M2_RETEST.md`) must show both
`glsl_vs_analytic` checks passing with "direct3d" in their result line, and
0 failures on the Fuzion SDK.

## 8. What only the Windows run can verify

Run 1 measured all of these and they passed (§7.1); the rerun must show them
again on a run with 0 Fuzion failures.

- Krom on Direct3D 11: the shadow lookups after krafix's HLSL translation,
  the atlas scene (not modelled here), every shadowed scene's
  `krom_vs_analytic` and `krom_vs_goo`.
- Goo's sun shadows with the M2 scene conditions (`goo_vs_analytic`).
- D13 and D15 in Krom: 16 lights lit; open meshes drawn from both sides.
- Frame times on the RTX 5070 Laptop GPU: `perf_cull_*` and `perf.d15_cost`.
- That the Goo-free identity scenes stay byte-identical with real Goo.

## 9. Defects found in part 1

Rows in the compatibility matrix, section B:

- **C16 (stock):** without the atlas, shadow-map slots are assigned in drawing
  order per kind, but the stock clustered shaders index them by cluster
  index; every point light shares one depth range. Worked around in lit-node
  materials; stock materials unchanged (as for C15).
- **C17 (stock):** with one point or spot light and no clusters, the forward
  shader's spot shadow matrix is never uploaded (`make_mesh.py:772`,
  `Uniforms.hx:922`). Worked around in lit-node materials; stock unchanged.
- **C18 (stock):** `extract_ortho` (`exporter.py:2125`) uses transposed
  indices, so an orthographic camera's near and far planes are written as
  −(far − near) and +(far − near), and its lens shift is dropped. Not fixed.
  An opt-in correction, scoped to Goo-node projects, is designed in
  `C18_PROPOSAL.md`. D16 (planes) and D17 (lens shift, separate setting) were
  approved for part 2 on condition that part 1 passes on Windows; not
  implemented. The analysis confirms it does not affect any M2 scene (§6.3
  there).
- **C19 (stock, candidate):** Armory's deferred light pass reconstructs
  positions with perspective-only formulas, so stock materials in deferred
  orthographic projects are lit at the wrong positions (computed, not yet
  measured in Krom; `C18_PROPOSAL.md` §6.2). Lit-node materials are not
  affected.
- **F1 (Fuzion, from M1):** the sun used the last drawn light's matrix, and
  point lights the last drawn light's depth range. Fixed.
- **F2 (Fuzion):** back faces of two-sided lit-node materials were lit with
  the front normal. Fixed.
- **H4 (test harness, Windows run 1):** the GLSL check drew its 2D shadow
  maps for Armory's OpenGL bias, but a Windows build's light matrices carry
  the Direct3D bias, so spot shadows were sampled mirrored. Fixed in the
  harness (§7.3); not an Armory or Fuzion defect, and the SDK is unchanged.

## 10. Licensing

`fz_shadows.glsl` and the shadow lines the light library emits are an
independent rewrite from Goo's behaviour, not clean-room: I had read Goo's GPL
shadow code. No code is copied. They are flagged for legal review before any
game with lit-node shadows is distributed (`docs/PROVENANCE.md`). No licence
has been chosen for the repository yet.

## 11. Part 1 validated (Windows run 2, M2b)

Your rerun (14 December 2026), results archived in
`test-results/goo-4.4.3-windows-m2b/`:

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 1422 | 0 | 1 | 81 | 40 | 0 | 0 |

**Validated configuration** (the references to keep):

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-m2`, built from Fuzion commit `713e3ef` (patches 0001–0013, extension and runtime sources at that commit) |
| Test code | Fuzion commit `0e55e1f` (`713e3ef` plus the H4 harness fix, `49a8e6a`) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU |
| SDK integrity | `sdk.fuzion_built_from_these_patches`, `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.original_unchanged` (14180 files unchanged): all PASS |

- **H4 confirmed fixed:** both `glsl_vs_analytic` checks pass, and every
  shadowed scene's GLSL check reports "shadow maps for the direct3d bias
  compiled into the game". The spot scene's bias is confirmed by
  `fzSpotShadowMatrix` and `fzSunShadowMatrix`, the four-light scene's by
  `LWVPSpotArray[2]`.
- **Unchanged from run 1 and passing:** D13, D15, all 45 identity checks,
  and Krom vs Goo, Krom vs analytic and Goo vs analytic in every shadowed
  scene. The Krom vs Goo numbers equal run 1's.
- **The M1 shadow comparisons are resolved:** the shadowed scenes that M1
  only measured (INFO) now pass their pass marks in Krom and against Goo.
- **Skipped (1):** the atlas scene's GLSL check, which does not model the
  atlas; the atlas scene's Krom comparisons pass.
- **Informational:** the Principled scene's Krom vs Goo stays at 3.24 % of
  pixels over the threshold (D10 approximation, measured only).

**Frame times of D15, both runs** (RTX 5070 Laptop GPU, means in ms):

| Run | Culling off | Culling on | Stock-style shadow maps | Camera pass (off − on) | Shadow maps (on − stock) | D15 in total (off − stock) |
|---|---|---|---|---|---|---|
| 1 | 1.770 | 1.745 | 1.627 | +0.025 | +0.118 | +0.143 |
| 2 | 1.835 | 1.725 | 1.693 | +0.110 | +0.032 | +0.142 |

D15's total cost, with Backface Culling off and two-sided shadow maps against
stock Armory's culled maps, came out at **0.14 ms in both runs**. How that
splits between the camera pass and the shadow maps is **not resolved** by
these measurements: the split swapped between runs, so it is within the
run-to-run variation of whole-frame timing (about 0.1 ms). The probe times
whole frames only: Kha's graphics API in this SDK has no GPU query functions,
so a Krom game cannot time its passes separately on the GPU. Both runs are recorded as measured;
neither split is quoted as D15's cost.

## 12. Next: part 2

Authorised on 14 December 2026, under the decisions already approved:

1. **The C18 correction**, SDK patch 0014, in its own commit that can be
   tested alone: D16 (orthographic near and far planes) and D17 (lens
   shift) as two separate project settings, both off by default and
   effective only in projects with Goo-node materials. Goo-free projects,
   AV TEST included, keep stock behaviour byte for byte, even with the
   settings on (`PHASE3_PLAN.md` §9.5, `C18_PROPOSAL.md` §9).
2. **Shader Info** (five outputs), **Toon BSDF**, **per-node light groups**
   and **Self Shadows** (Shadow ID, D12), as planned in `PHASE3_PLAN.md` §5,
   with forward and deferred tests, stock-compatibility checks and the
   Windows acceptance gate.

Part 2, and so M2, is complete only when its Windows run reports 0 failures
on the Fuzion SDK.

**Order of the part 2 steps** (`PHASE3_PLAN.md` §9.8 and §9.9, as you set it
on 14 December 2026): C18 (validated, §13.6); Toon BSDF under D18
(`PHASE3_PLAN.md` §9.7: only in projects that already contain Goo-specific
material nodes; SDK patch 0015, its own commit and Windows acceptance); the
C20 orthographic World background under D19 and D20 (SDK patch 0016, its
own commit and Windows acceptance, never combined with 0015); then Shader
Info, per-node light groups and Self Shadows, each through its own
acceptance gate; Shadow ID (D12), last.

## 13. Part 2, step 1: the C18 correction (SDK patch 0014)

Built on 14 December 2026 as one separate commit, under D16 and D17
(`PHASE3_PLAN.md` §9.5). Design and the full list of tests:
`C18_PROPOSAL.md` §10. Windows steps: `WINDOWS_M2P2_C18.md`, with a new SDK
folder (`FuzionSDK-c18`), because patch 0014 changes the exporter.

**What changes for a project:**

- Two Fuzion project settings, Render Properties > Armory Project > Fuzion,
  both **off by default**:
  - **Correct Orthographic Clipping (C18)** (D16): orthographic cameras are
    exported with their Clip Start and Clip End as near and far planes, as
    Goo renders them. The camera then also clips **stock materials** at that
    range.
  - **Correct Orthographic Lens Shift (C18)** (D17): the view box keeps the
    lens shift. Turning on D16 does not turn this on. The stock Get Camera
    Scale node then returns 2 × the shifted box's right edge (scale 10 gives
    14 for shift X +0.2, 6 for −0.2), and Set Camera Scale and Set Camera
    Type rebuild a centred box. Documented, not fixed.
- Both apply only in projects with Goo-node materials. In a Goo-free project,
  AV TEST included, the export stays byte-identical to stock with either
  setting on, and the export log says the settings were not applied.
- Perspective cameras and the Play-in-viewport camera never reach the hook.

**New test scenes** (all orthographic, forward and deferred): the four
setting combinations (`lit_s2r_orthoclip_*`, `_orthoshift_*`,
`_orthoshiftonly_*`, `_orthooff_*`) with panels behind the camera, nearer
than Clip Start, inside the range and beyond Clip End, a stock-material
panel, a perspective second camera, and three states (authored, the sun
turned, the camera moved forward at run time); the shadowed M2 scene with
D16 on and off (`_orthoshadow_*`, `_orthoshadowoff_*`); and a Goo-free
project with both settings on (`identity_ortho_*`).

**Checks** (`c18.*`, `parity.c18.*`, `sdk.c18_hook_only_for_scene_ortho_cameras`,
`unit.C18*`):

- the settings and the panel are registered;
- the exported near, far and box against the authored values, in every
  combination; the stock copy exports C18's values; the perspective camera
  exports as stock; the right note is logged;
- at run time (headless and Krom), Iron uses the exported values, and Get
  Camera Scale returns 10, 14 or 6 as documented;
- per state, GLSL, Krom and Goo images against references drawn for the
  expected export and for Blender's camera; empty pixels show the
  background; the stock panel is drawn or clipped as predicted;
- Krom vs Goo: equal with both settings on; with a setting off, it must
  differ where stock's planes or box show (the negative control);
- a wrong export would change enough pixels to fail
  (`scene_detects_wrong_export`: 25–88 % of pixels here);
- the shadowed scene gives the same images with D16 on and off;
- the hook is called only in `export_camera`'s orthographic branch of the
  built SDK (fails on an unpatched SDK);
- the camera maths against Blender's own cameras (seven cameras; on Windows
  with your Goo Engine).

**Results here (Linux, no GPU; headless runs, GLSL drawn with Mesa):**

- C18 scenes with a regression subset (the shadowed and multi-light M2
  scenes, `gameplay_forward`, `npr_twirl`): 655 passed, 0 failed, 0 failures
  on the Fuzion SDK. Every GLSL image matched its reference exactly (mean
  ΔE_OK 0.0, 100 % identical pixels), in every state; D16 on and off gave
  identical shadowed images.
- The Krom and Goo checks need your machine. Their code was exercised here
  with reference images standing in for the captures: correct images pass,
  including the negative control (Krom and Goo differ where predicted, at
  5–28 % of the pixels both draw); a Krom image with a setting ignored, or
  applied when off, fails `krom_vs_analytic`, `empty_krom` and `krom_vs_goo`.
- Full suites on Blender 4.4.0 and 4.5.17: see §13.1.

**Not changed:** every M2 part 1 scene, its pass marks and its checks. The
only part 1 file edits are the probe's camera record (new fields; nothing
reads them in part 1 scenes), the GLSL check's moved-camera view (used only
when a state moves the camera) and a corrected comment.

**Still tracked separately:** C13, C15, C16, C17, C19 (candidate; no fix
authorised), and the GPL shader-provenance review, a release blocker that no
rendering result clears. C18 itself stays the default behaviour (settings
off) and the stock behaviour.

### 13.1 Full suites here

Full headless suites with the C18 SDK (`fuzion-sdk-c18`: patches 0001–0014),
every phase, Krom and Goo not available (Linux, no GPU):

| Blender | Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK |
|---|---|---|---|---|---|---|
| 4.4.0 | 1,385 | 0 | 71 | 50 | 5 | **0** |
| 4.5.17 | 1,382 | 0 | 74 | 50 | 5 | **0** |

- Against the M2 part 1 suites (986 and 983 passed), the new passes are the
  C18 checks (120 per Blender version: `c18.*`, `parity.c18.*`,
  `sdk.c18_hook_only_for_scene_ortho_cameras`, `unit.C18*`) and the new
  scenes' standard checks (export, identity, GLSL, headless gameplay probe).
- The six new expected stock failures are stock defect C10 in the six new
  forward scenes (`c10.loader.stock.scenes.lit_s2r_ortho*_forward`), as in
  every other forward scene. No other expected failure changed.
- The skips are the Krom and Goo checks (18 of them C18 checks) and the
  checks that need your original SDK; 4.5.17 skips three more, as before:
  stock defect C1 affects Blender 4.4 only, so it cannot be reproduced there.
- Every C18 GLSL image matched its reference exactly (mean ΔE_OK 0.0), in
  every state and scene. Get Camera Scale read 10, 14 or 6 at run time as
  documented. A wrong export would change 28–88 % of the pixels
  (`scene_detects_wrong_export`).
- Every M2 part 1 check still passes, with unchanged pass marks.

Unit tests: 151 on each Blender version, all passed, including `C18Maths`,
`C18Hook` and `C18Blender`.

### 13.2 Windows run 1 (FuzionSDK-c18): 14 failures, two causes

Your run: `FuzionSDK-c18` (patches 0001–0014), checkout `35b97e6`, Goo
Engine 4.4.3, Krom on Direct3D 11. 2,000 passed, 14 failed, 1 documented
skip, 87 expected stock failures, 52 informational; 14 failures on the
Fuzion SDK, 0 unexpected stock failures. Archived in
`test-results/goo-4.4.3-windows-c18/`. Every M2 part 1 check passed.

**What passed in real Krom and Goo:** the exported near, far and box in all
14 C18 scenes; Iron used them at run time (12 scenes, Krom and headless);
Get Camera Scale returned 10, 14 or 6 as documented (8 scenes); the
perspective camera exported as stock; GLSL vs analytic, Goo vs analytic and
Goo's empty pixels in all 8 coverage scenes; Krom vs analytic and Krom vs
Goo in 6 of 8 (including the negative control: with a setting off, Krom and
Goo differ where predicted); the shadowed scene with D16 on and off gave the
same images in GLSL and Krom; the hook scope check; and `C18Blender` with
your Goo Engine's cameras.

**Group 1, `c18.identity_ortho_*.runtime_camera_krom` (2): test-harness
defect H5.** The identity scenes are export-only (`EXPORT_ONLY_PHASES`: no
build, no Krom or headless run). `check_c18` still asked for Krom records in
every C18 scene when the suite ran with `--run`. Here the suite never runs
Krom, so it never showed. Fixed: export-only phases get no run-time camera
checks. A unit test (`C20SkyDome.test_export_only_phases_need_no_runtime_records`)
covers it, and also checks that a scene that is run still fails without
Krom records.

**Groups 2 and 3, the 8 `empty_krom` and 4 `camera_forward` failures: stock
Armory defect C20, not C18.** It shows with both settings off
(`orthooff_*`), so the correction is not its cause.

- Armory draws the World background as a sphere, the sky dome
  (`ConstData.skydomePos`, 528 triangles), centred 3.5 below the camera with
  a radius of 0.95 × the camera's far plane (`Uniforms.hx`,
  `_skydomeMatrix`), inner faces only, depth-tested, no depth write.
- Around a perspective camera the sphere encloses the view, unless the far
  plane is below about 70 and the camera looks steeply down (corrected
  14 December 2026, `C20_PROPOSAL.md` §1.4; every perspective camera in the
  suite is fully covered). An orthographic camera looks along parallel
  rays. It sees only the part of the sphere's
  lower inner surface inside its clip range: a ring just inside the
  sphere's radius (5.04–5.69 units here with the corrected far plane of 6,
  3.70–3.80 with stock's 4). A 10 × 10 view's corners reach 7.07 units, so
  the ring crosses the view and the rest of it is never covered.
- **Forward:** under the World background the forward path clears only
  depth, never colour (`RenderPathForward.hx`, `clearTarget(null, 1.0)`), and
  draws the dome after the meshes. Pixels where nothing is drawn keep
  whatever the previous frame left: black at first, and after the camera
  moves, the ground from the previous state. That is the grey disc you saw
  in `camera_forward`. Where the ring is nearer than a panel it is drawn
  over the panel: the 3,393 and 656 pixels behind the two `krom_vs_analytic`
  and `krom_vs_goo` failures.
- **Deferred:** the light pass writes every pixel, and an empty G-buffer
  pixel comes out black (zero albedo, zero occlusion and specular). The dome
  is drawn after the light pass and before the `fz_forward` pass (patch
  0003), so lit-node panels cover it and the ring shows only in empty
  pixels. That is why the deferred images passed the main comparison but
  failed `empty_krom`.

**The evidence** (`tools/investigations/c20_sky_dome.py`, on your 24 Krom
captures of the 8 coverage scenes):

- Predicted from Iron's own dome mesh and transform, the dome covers 196–25,682
  pixels per image. Your captures have the world colour at exactly those
  pixels: 0 predicted pixels missing and 1 extra pixel in all 24 images
  together.
- In forward, every other empty pixel holds exactly the previous state's
  capture (e.g. 146,582 of 146,582 in `orthoclip_forward` `camera_forward`).
- With only the predicted dome pixels set aside, all 24 images pass
  `krom_vs_analytic` and `empty_krom` at the unchanged pass marks. So no
  pixel shows a panel drawn or clipped wrongly, and no failure comes from
  rasterisation at panel edges, anti-aliasing (it is off) or the reference.

| Failure | Pixels off | All of them |
|---|---|---|
| `empty_krom`, forward, authored and sun_turned | 196–1,550 per image | the dome ring |
| `empty_krom`, forward, camera_forward | 177–25,027 | the dome ring; the grey disc is the previous frame |
| `empty_krom`, deferred | 354–21,262 | the dome ring |
| "stock panel predicted clipped … 5.6 % look drawn" | 334–335 per image | the dome ring inside the panel's rectangle |
| `krom_vs_analytic`/`krom_vs_goo`, forward camera_forward | 3,393 and 656 | the dome ring drawn over the yellow and blue panels |

### 13.3 The fix: test harness only (reuse `FuzionSDK-c18`)

- **C18 scenes:** the eight coverage scenes now use Armory's **Clear**
  background (Render Path > Background), recorded in the scene report and
  checked (`c18.<scene>.background`). Forward then clears to the world's
  colour every frame; deferred stays black where nothing is drawn. No dome
  is drawn, so C20 stays out of the C18 images. Nothing else changes: the
  world, its lighting and irradiance, the panels, the cameras and every pass
  mark are as before.
- This is a scene condition, not an exclusion: no pixels are set aside. The
  empty pixels were never compared with Goo (`empty_*` checks them on their
  own: one uniform colour, unlike any panel). Goo shows the world colour
  there; Krom shows the world colour in forward and black in deferred. It is
  recorded in `REFERENCE_RENDER_SETTINGS.md`.
- **C20 stays measured:** a new pair of scenes, `lit_s2r_orthoworld_forward`
  and `_deferred`, is `orthoclip` with the World background. Check
  `c20.<scene>.sky_dome_as_documented`: Krom's world-colour pixels must match
  the dome predicted from Iron's mesh (at most 1 % of its pixels differ), and
  in forward every other empty pixel must hold the previous state's frame.
  A pass means the stock behaviour is as documented. If Armory's behaviour
  changes, the check fails and says how. Unit tests run it on your captures
  (pass), with the dome removed (fail) and with forward's colour cleared
  (fail).
- **Group 1:** the H5 fix above.
- Nothing that goes into the SDK changed: no patch, no extension file, no
  probe change. `FuzionSDK-c18` is reused as built. Windows steps:
  `WINDOWS_M2P2_C18_RETEST.md`.

**C20 is not fixed** in the Fuzion SDK. It affects any stock or Fuzion
project whose orthographic camera sees empty space under the World
background. Fixing it would mean an SDK patch to Armory's render path (for
example, filling an orthographic view's background with a full-screen world
pass and clearing forward's colour), which needs your approval. C18 does not
depend on it.

### 13.4 Results here after the fix

Headless runs with `fuzion-sdk-c18` (the same SDK as your run), the 16 C18
scenes, the 2 new C20 scenes and a regression subset (`lit_s2r_lights_deferred`,
`gameplay_forward`); Krom and Goo not available (Linux, no GPU):

| Blender | Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK |
|---|---|---|---|---|---|---|
| 4.4.0 | 681 | 0 | 32 | 21 | 3 | **0** |
| 4.5.17 | 680 | 0 | 33 | 21 | 3 | **0** |

- C18 and C20 checks: 149 passed on each version, 0 failed. The 20 skips
  are the Krom and Goo checks (`krom_vs_analytic`, `krom_vs_goo`,
  `same_as_setting_off_krom`, `sky_dome_as_documented`).
- `c18.<scene>.background`: Clear in the eight C18 scenes, World in
  `orthoworld`. Every C18 GLSL image still matches its reference exactly
  (mean ΔE_OK 0.0) in every state.
- No run-time camera checks for `identity_ortho_*`, whose export checks
  and byte identity with stock still pass.
- Unit tests: 155 passed, 0 failed, 2 skipped (they need Goo's source),
  including `C20SkyDome` (6 tests: the dome mesh, the prediction against
  your 6 `orthoclip` captures, `check_c20` passing on them and failing with
  the dome removed or with forward's colour cleared, H5, and the scenes'
  background settings).
- Only your machine can run the Krom checks of the C18 scenes with the
  Clear background, and `c20.*` on fresh captures.

### 13.5 C20 design proposal (14 December 2026)

You approved preparing a C20 design, not implementing it.
`docs/phase3/C20_PROPOSAL.md` recommends a full-screen world pass for
orthographic scene cameras, behind a project setting that is off by default
and honoured only in Goo-node projects (decisions D19 and D20 pending). It
would be built only after C18 passes on Windows, as its own patch. Nothing
in the SDK, the test scenes or the C18 thresholds changed. Its measurements
correct one statement in §13.2: perspective cameras with a far plane below
about 70 that look steeply down are affected too (none in the suite). It
also records candidate C21 (Background Strength ignored for a plain-colour
world) and harness defect H6 (Linux and macOS only).

**Decided on 14 December 2026:** D19 (approach A, a full-screen World pass for
orthographic scene cameras) and D20 (a setting off by default, honoured only
in Goo-node projects) are approved, conditional on C18's Windows acceptance,
which came the same day (§13.6). See `C20_PROPOSAL.md` §13 and
`PHASE3_PLAN.md` §9.9. You also asked whether AV TEST's camera is exposed to
C20; that needs AV TEST's `.blend`, which this session cannot reach, so a
read-only check is provided for your machine (§13.7).

### 13.6 C18 validated (Windows run 2, c18b)

Your retest (14 December 2026), results archived in
`test-results/goo-4.4.3-windows-c18b/`:

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 2,105 | 0 | 1 | 88 | 54 | 0 | 0 |

**Validated configuration** (the references to keep):

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-c18`, built from Fuzion commit `35b97e6` (patches 0001–0014, extension and runtime sources at that commit) |
| Test code | Fuzion commit `7a88bc7` (`35b97e6` plus the H5/C20 harness fix `1b7b873` and the D18 record `b7f6f67`; nothing under `sdk/` or `engine/` changed) |
| Goo Engine | 4.4.3 |
| Runtime | Krom, Direct3D 11, NVIDIA GeForce RTX 5070 Laptop GPU |
| SDK integrity | `sdk.fuzion_built_from_these_patches` (14 patches), `sdk.fuzion_extension_current`, `sdk.fuzion_runtime_sources_current`, `sdk.c18_hook_only_for_scene_ortho_cameras`, `sdk.original_unchanged` (14180 files unchanged): all PASS |

Kept unchanged as validated baselines: `FuzionSDK-m2` (part 1) and
`FuzionSDK-c18` (C18). Neither is rebuilt for the next steps; each new
patch gets a new SDK folder.

- **D16 and D17:** all four setting combinations export and run with the
  expected planes and box (`exported_camera`, `runtime_camera_krom`), Get
  Camera Scale returns the documented values in Krom (10 with D17 off; 14
  with shift +0.2/+0.1 and D17 on), and perspective cameras export
  unchanged. Forward and deferred `krom_vs_goo` pass where the clip setting
  is on (`orthoclip`, D16 alone; `orthoshift`, D16 and D17): worst mean
  ΔE_OK 0.13, 0.0 % of pixels over the threshold. Where a setting is off
  (`orthoshiftonly`, `orthooff`) the comparison checks the predicted stock
  difference, and passes.
  The orthographic shadow scenes pass.
- **Empty regions:** all 24 `empty_*` checks pass (Krom, Goo and GLSL, both
  renderers); the clipped stock panel is clipped where predicted.
- **Goo-free projects:** `identity_ortho_*` export byte for byte as stock
  with both settings on, and log the declined note. All other identity
  checks pass.
- **H5 resolved:** the export-only phases need no run-time records.
- **C20 reproduced in Windows Krom:** `c20.lit_s2r_orthoworld_*.
  sky_dome_as_documented` passes in forward and deferred: the World
  colour covers exactly the predicted ring (forward 1328 px, deferred 1170
  px in the authored state), and in forward the rest of the view keeps an
  earlier frame. **C20 stays an open stock defect**: this run confirms the
  defect, it does not fix it.
- **Skipped (1):** the atlas scene's GLSL check (not modelled; its Krom
  comparisons pass).
- **Informational:** the six C18 frame-time runs are vsync-limited (about
  16.6 ms) and only recorded.

### 13.7 Is AV TEST's camera exposed to C20?

Not answered yet: AV TEST is on your machine, and no folder of it is shared
with this session. `tools/investigations/c20_camera_check.py` answers it
there without changing AV TEST: it copies the `.blend` into an output
folder outside the project, opens only the copy (scripts in it not run),
never saves, and fails if the original's size, time or SHA-256 changed.
It reports for every camera of every scene the type, Clip Start and End,
orthographic scale or focal length, orientation (pitch below the horizon),
parent, constraints, animation and Armory traits; the render path's
renderer and background; the World; and which materials use Goo-specific
nodes, Shader to RGB or a Toon BSDF. For each camera it ray casts Iron's
sky dome with the planes stock Armory's own exporter functions give, at
the authored pose (and how much of any gap no geometry covers) and over
pitches from straight up to straight down, since a trait can turn the
camera. Steps: `docs/phase3/WINDOWS_C20_AVTEST_CHECK.md`.

Tested here on five synthetic projects (Blender 4.4.0): an orthographic
top-down camera with clip end 20 is reported as susceptible at its pose; a
perspective camera with clip end 50 at 30° down as not susceptible at its
pose but from 55° down; a Clear background as not susceptible; a scene
without a World separately (same symptom, not the dome); a camera in a
library linked by a relative path is found. The original files were
unchanged in every run.

## 14. Part 2, step 2: Toon BSDF (D18, SDK patch 0015)

Built on 14 December 2026, after C18's acceptance, as one separate commit
under D18 (`PHASE3_PLAN.md` §9.7). It contains no part of the C20 fix (patch
0016), which follows as its own commit. Windows steps:
`WINDOWS_M2P2_TOON.md`, with a new SDK folder (`FuzionSDK-toon`), because
patch 0015 changes the exporter. `FuzionSDK-m2` and `FuzionSDK-c18` stay
unchanged as validated baselines.

### 14.1 What changes for a project

- **Only in a project that already contains Goo-specific material nodes**
  (`litnodes.project_has_goo_nodes`, the test D16 and D17 use: a material in
  use whose output is fed, directly or through node groups, by a node type
  Fuzion translates, such as Twirl or Shader to RGB) is a Toon BSDF drawn by
  Fuzion. A Toon BSDF does not by itself make
  a project eligible.
- There it is drawn as Goo draws it: as a **Diffuse BSDF** with the node's
  colour, clamped to non-negative values, and its normal. Size, Smooth and
  the Diffuse/Glossy component are ignored, as in Goo
  (`gpu_shader_material_toon.glsl`: "Fallback to diffuse"). This holds on
  Armory's own path (forward and deferred) and inside Fuzion's Shader to RGB,
  where it is lit by Goo's light model exactly as a Diffuse BSDF is.
- **Toon materials in such projects can look different from stock Armory.**
  Stock Armory does not read the node: it warns "material node type
  BSDF_TOON not supported" and leaves the surface at its default values
  (base colour 0.8 grey, roughness 0, metallic 0, specular 1). In an eligible
  project the surface takes the Toon BSDF's colour and normal, with specular
  0, as a Diffuse BSDF has.
- **Everywhere else nothing changes:** Goo-free projects, including projects
  with Toon BSDFs and no other Goo node, export byte for byte as stock, with
  stock's warning; no material without a Toon BSDF changes in any project.
- AV TEST keeps its behaviour provided it has no Goo-node materials, which is
  what every check so far assumed. Whether that is so is checked on your
  machine by `tools/investigations/project_identity.py` (§14.4). If AV TEST
  did have Goo-node materials and a Toon BSDF, D18 would change that
  material, against requirement 3: the tool reports it, and it would need
  your decision.
- An opt-in for Toon-only projects is not implemented; it may be proposed
  separately.

### 14.2 How it is built

- **SDK patch 0015** (`node_meta.py` and one line of `exporter.py`, +47/−3):
  an extension node type can be registered with a condition. Where the
  condition declines a node, `is_extension_node` answers False and
  `get_node_meta` raises the same `KeyError` as for a type Armory does not
  know, so the node takes exactly stock Armory's path. Unconditional
  registrations (Twirl, Shader to RGB) behave as before.
- **The build cache follows the condition.** Armory keeps a material's
  shaders from the previous export when the material's signature (a string
  built from its node tree) is unchanged and the material is not flagged as
  edited. Armory clears that flag only for materials the user edits (its
  depsgraph handler) or when the project is cleaned. The Toon BSDF's
  condition depends on the rest of the project, so before this was found, an
  untouched Toon material in an interactive session kept its stock shader
  after a Shader to RGB material was added elsewhere, with the build cache on
  (Armory's default). Reproduced on the SDK as first built; background
  exports hide it, because there the flag is already clear for every
  material before the exporter runs. The patch now appends the conditional
  node types whose condition holds to the signature (`|ext:BSDF_TOON`), so a
  change of eligibility rebuilds the material. Where no condition holds, the
  signature is exactly stock's, and an unchanged project still uses the
  cache. The new check `toon.identity_toon_forward.cache_follows_eligibility`
  (§14.3) covers it.
- **`engine/fuzion_armory/nodes/toon.py`**: the condition
  (`project_has_goo_nodes`) and the parser. The parser calls Armory's own
  helpers to write exactly the surface Armory's Diffuse BSDF parser writes
  (normal, base colour, roughness 0, specular 0), with the colour wrapped in
  `max(colour, vec3(0.0))`.
- The Toon BSDF is kept out of the set of Goo node types, so it never makes a
  project eligible for D13, D15, D16, D17 or D18 itself.
- The extension registers the Toon BSDF only on an SDK that has patch 0015;
  on an older SDK it does not register it at all (no global change).

### 14.3 Tests

New scenes, forward and deferred:

| Scene | Project | Must show |
|---|---|---|
| `identity_toon_*` | **Toon only**: two Toon BSDF materials (Diffuse and Glossy components, one mixed with an emission), no other Goo node | Byte-identical to stock (`regression.identical_output`); every Toon BSDF left to stock (`toon.*.left_to_stock`); stock's own warning on both SDKs (`toon.*.stock_warns`) |
| `lit_s2r_toon_*` | **Toon with Goo nodes**: the `lit_s2r_lights_*` scene (sphere and ground, four lights, four light states) with a Toon BSDF inside each Shader to RGB, plus, out of view, a Toon BSDF material on Armory's own path and its Diffuse BSDF twin | Every Toon BSDF drawn by Fuzion (`parsed_in_goo_project`); the Armory-path material's shader data and shaders equal its Diffuse twin's except the clamp (`armory_path_shaders_equal_diffuse`); the Shader to RGB materials' shaders equal `lit_s2r_lights_*`'s except the clamp (`lit_node_shaders_equal_diffuse`); every other file as stock; GLSL, Krom and Goo images against the exact Diffuse reference in every state (`parity.s2r.lit_s2r_toon_*`, the same pass marks as `lit_s2r_lights_*`) |

- **Goo projects without Toon:** every earlier scene. Fourteen of them are
  also exported with the validated `FuzionSDK-c18` (`--previous-fuzion-sdk`)
  and must be byte-identical to the new SDK's export
  (`regression.previous_fuzion_identical.*`): `npr_twirl`, the M1 and M2
  lit-node scenes (lights, mix, Principled, shadows, atlas, many lights,
  culling, rig, C18 shift) and `perf_cull_on`. The suite checks that it left
  `FuzionSDK-c18` unchanged.
- **Material coverage:** the materials scene is a Goo-node project (it
  contains a Shader to RGB coverage material), so its Toon BSDF coverage
  material is now drawn; `regression.material_coverage` reports
  `ShaderNodeBsdfToon: unsupported -> accepted` and no node losing support.
- **Build cache** (`toon.identity_toon_forward.cache_follows_eligibility`):
  on a copy of the Toon-only project, with the build cache on and world
  probes off, six exports into one build folder. The Toon material's cache
  flag is set at the exporter's entry each time, as an interactive session
  leaves it for a material nobody edited. Expected: fresh export, stock
  shader written; no change, shader kept (the cache is in use); a Shader to
  RGB material added, Fuzion's shader written; removed again, stock shader
  written; **control**, patch 0015's signature term disabled and the Shader
  to RGB material added, the stale stock shader kept (so the check can
  fail); signature term back, Fuzion's shader written. Runs on the Fuzion
  SDK only.
- **AV TEST:** `project_identity.py` (§14.4).
- **Unit tests:** `Patch0015` (7: the patch's files and removed lines,
  including the exporter's signature line; the unconditional path is
  unchanged; a declining condition gives Armory's `KeyError`; re-registering
  clears a condition; unknown, stock and custom node types; the signature
  term in every registration state; node groups, nested and repeated),
  `ToonBsdf` (3: the parser writes Armory's Diffuse surface plus
  the clamp and nothing outside the surface pass; the condition across seven
  material sets; Toon is not a Goo node type),
  `ExtensionPackage.test_register_conditional_nodes_with_patch_0015`, and
  `ShaderText` (6: the clamp stripping; the twin comparison, including
  Armory's reuse of an identical vertex shader under another material's name;
  the identity explanation below, including that it rejects any other
  change).
- **One new identity explanation.** Armory reuses an identical vertex shader
  under the name of the first material that wrote it. In `lit_s2r_toon_*`,
  stock's Diffuse twin names the ground's vertex shader, Fuzion's names the
  Toon material's, with the same text. `check_identical` accepts a
  `<material>_data` file that differs from stock only in such a name: every
  other field of the data must be equal and every shader each context uses
  must have the same text; it is reported in the check's text.

### 14.4 AV TEST: `project_identity.py`

AV TEST is not reachable from this session. `tools/investigations/project_identity.py`
exports a project with the stock copy and with a Fuzion SDK and compares
every generated file (`compiled/` and `Sources/`). It copies the whole
project folder (without `build_*` and `.git`) to a folder outside it and
exports only the copies, points paths that leave the folder back at the
originals in memory only, fingerprints the project folder before and after
and fails if anything changed. It accepts only the differences the suite
accepts for Goo-free projects (patch 0006's inactive Standard-tonemap block;
Blender's JPEG comment stamps and cmft's jitter in radiance maps), and
reports the Goo-node materials, the Toon BSDFs and which of them Fuzion
draws. Tested here on two synthetic projects (Blender 4.4.0, a Haxe
`Sources` folder and an image linked from outside the project folder): a
project with a Toon BSDF and no Goo node is reported **IDENTICAL** apart from
the Standard-tonemap block, with the same warnings on both SDKs; with a Shader
to RGB material added, the report says the project has Goo-node materials and
lists the Toon material Fuzion now draws. Both project folders were
unchanged.

### 14.5 Results here (Linux, no GPU)

Full suites, headless, with `--previous-fuzion-sdk` set to a copy of the
C18 SDK (patches 0001–0014):

| Blender | Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures |
|---|---|---|---|---|---|---|
| 4.4.0 | 1,589 | 0 | 77 | 52 | 5 | 0 |
| 4.5.17 | 1,586 | 0 | 80 | 52 | 5 | 0 |

- **Toon checks:** all 13 `toon.*` checks pass on both versions, including
  `toon.identity_toon_forward.cache_follows_eligibility`.
- **Previous SDK:** all 14 `regression.previous_fuzion_identical.*` checks
  pass: the Goo-node scenes without a Toon BSDF export byte for byte as
  they do on the C18 SDK.
- **Skips:** the Krom captures and Goo renders, which need your machine,
  and checks that need world probes, which are off here.

**A defect found and fixed before this commit.** With Armory's build cache
on (Armory's own default when you press Play), a Toon material compiled
before the project gained its first Goo node kept its stale stock shader:
nothing in the material itself had changed, so Armory reused the cached
shader file. Background exports clear the cache flag for every material,
which hid it from the earlier runs. The patch now adds the eligibility to
the material's shader signature (`extension_condition_signature`, §14.2),
so a change of eligibility rebuilds the material and nothing else. The
build-cache check replays the six steps with the cache on: a fresh export,
an unchanged one (kept), gaining a Goo node (rebuilt as Fuzion's Diffuse),
losing it (rebuilt as stock), and two controls.

### 14.6 What only the Windows run can verify

- Krom captures and Goo renders of `lit_s2r_toon_*` against the exact Diffuse
  reference and against each other, in every light state.
- The previous-SDK comparison with your `FuzionSDK-c18`, including the
  radiance maps world probes produce on your machine.
- AV TEST itself, with `project_identity.py` (`WINDOWS_M2P2_TOON.md` step 9).

### 14.7 Still tracked separately

C13, C15, C16, C17, the candidate C19, C20 (patch 0016 next, its own commit;
its perspective-camera cases stay open after it), the candidate C21, harness
defect H6, and the GPL shader-provenance review, a release blocker that this
step does not clear (`docs/PROVENANCE.md`, Open items).

### 14.8 Windows run (14 December 2026): passed; automated validation accepted

Run on `FuzionSDK-toon-0015`, built from commit `c310395` (patches
0001–0015, no part of patch 0016), test code at the same commit, Goo Engine
4.4.3, Windows Krom (Direct3D 11) on the RTX 5070 Laptop GPU, previous SDK
`FuzionSDK-c18`:

| Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 2,266 | 0 | 1 | 89 | 61 | 0 | 0 |

- All 13 `toon.*` checks pass: the Toon-only project (`identity_toon_*`)
  declines every Toon BSDF and keeps stock's warning; in the Goo-node
  project every Toon BSDF goes to the extension; the Toon shaders equal
  their Diffuse twins' except the clamp; the build cache follows
  eligibility.
- `lit_s2r_toon_{forward,deferred}`: Krom vs Goo worst mean ΔE_OK 0.0402,
  0.0 % of pixels over threshold; Krom vs analytic 0.0491 and 0.0214 %; Goo
  vs analytic 0.0227 and 0.0206 %; GLSL vs analytic 0.0189 and 0.0214 %;
  every light visible.
- All 14 `regression.previous_fuzion_identical.*` comparisons with
  `FuzionSDK-c18` pass: those scenes export byte for byte as on the
  validated C18 SDK (environment JPEGs differ only in Blender's comment
  metadata).
- D15 on this run: +0.056 ms (camera back faces), +0.022 ms (two-sided
  shadow maps).
- The one skip is the documented GLSL atlas limitation.
- Five identity comparisons used the M1 radiance-map allowance (672 pixels,
  at most 1 level); see §15.9 for what that means now.
- AV TEST's own export check (`WINDOWS_M2P2_TOON.md` step 9) stays deferred:
  AV TEST does not exist yet.

Results: `test-results/goo-4.4.3-windows-toon/`.

**Decision (14 December 2026): the Toon D18 automated Windows-validation
milestone is ACCEPTED and closed**, with `FuzionSDK-toon-0015` built from
commit `c310395` (patches 0001–0015) and test code at the same commit.
`FuzionSDK-toon-0015` is kept unchanged as a validated baseline, as are
`FuzionSDK-c18` and `FuzionSDK-m2`. **AV TEST's compatibility check is
deferred, not waived:** it runs (`project_identity.py`,
`WINDOWS_M2P2_TOON.md` step 9) once AV TEST exists, and a difference there
is a finding to resolve, not something this acceptance covers. An opt-in
for Toon-only projects remains unbuilt and needs its own approval.

## 15. Part 2, step 3: the C20 World background (D19, D20, SDK patch 0016)

Built on 14 December 2026, after C18's acceptance, as one separate commit
under D19 and D20 (`C20_PROPOSAL.md` §13). It contains no part of the Toon
BSDF step (patch 0015, previous commit), which keeps its own Windows run.
Windows steps: `WINDOWS_M2P2_C20.md`, with a new SDK folder
(`FuzionSDK-c20`), because patch 0016 changes the exporter and the render
paths. `FuzionSDK-m2`, `FuzionSDK-c18` and `FuzionSDK-toon` stay unchanged.

### 15.1 What changes for a project

- **A new project setting, off by default:** *Fill the World Background for
  Orthographic Cameras (C20)*, in Render Properties > Armory Project >
  Fuzion, next to the two C18 settings. It neither needs nor changes D16 or
  D17.
- **It takes effect only when all of these hold:** the project has Goo-node
  materials; the render path's Background is World; an exported scene has
  an orthographic camera. Otherwise the export is stock's, byte for byte.
  When the setting is on but the first two do not hold, a note says why
  (once per export). A project whose cameras are all perspective exports as
  with the setting off, without a note: there is nothing to fill.
- **Where it takes effect:** every orthographic scene camera is marked
  (`fz_ortho_world`), and the world's shader data gains one context,
  `World_<world>_fz_ortho`. For a marked camera that is orthographic at run
  time, the render path draws that context in place of the sky dome: the
  world's own fragment shader on a full-screen triangle at the far plane,
  depth-tested less-or-equal and writing no depth, so it fills exactly the
  pixels no geometry covers and leaves geometry and the depth buffer alone.
  Its direction is the camera's forward axis, the same for every pixel.
- **What the background shows** (`C20_PROPOSAL.md` §4): a plain world, its
  colour; an Environment Texture, the image along the forward axis; a Sky
  Texture, Armory's sky model along the forward axis; Film > Transparent,
  the camera clear colour (opaque, as stock). Moving the camera keeps it;
  turning the camera changes it.
- **Unchanged:** perspective cameras (they keep the stock dome, including
  the perspective cases of C20, which stay open); the Play-in-viewport
  camera; a marked camera switched to perspective at run time (stock dome);
  a perspective camera switched to orthographic at run time (it is not
  marked, so it shows stock C20, a limitation of marking at export);
  Goo-free projects, AV TEST included.

### 15.2 How it is built

- **SDK patch 0016** (4 files, +23/−3):
  - `make_world.py`: `create_world_shaders` asks a new extension hook,
    `world_contexts`, for contexts to add after the world's own; with no
    extension, or when it adds none, the world data are as before;
  - `node_meta.py`: the hook's documentation;
  - `RenderPathForward.hx` and `RenderPathDeferred.hx`: under the khafile
    define `rp_fuzion_ortho_world`, `if (!fuzion.OrthoWorld.draw(path))`
    before the existing `drawSkydome` call, which stays as it was.
- **Extension:** `engine/fuzion_armory/orthoworld.py` (the setting, the
  vertex shader, the context) and three hooks in `hooks.py`: the camera flag
  through patch 0014's `export_ortho_camera`, `world_contexts` (the context,
  its vertex shader file, the define and the world define `_FzOrthoWorld`,
  which makes Armory rewrite `shader_datas` when the setting changes).
- **Run time:** `engine/Sources/fuzion/OrthoWorld.hx`, installed into the
  SDK copy with the other Fuzion run-time sources. It reads the flag from
  the camera's data and loads the world's `_fz_ortho` context the first
  time it is needed (and the new world's after a scene switch). If the
  context is not there, the sky dome is drawn, as stock.
- **Three differences from the proposal's outline (§11):**
  - no change to `SceneFormat.hx` or `Scene.hx`: the flag is read with
    `Reflect` and the context is loaded by `OrthoWorld`, so patch 0016
    touches four files instead of six;
  - the World pass context is added only when an exported scene has an
    orthographic camera (found while testing: a perspective-only Goo-node
    project would otherwise have carried an unused context);
  - the Film > Transparent scene is compared with Goo on the whole image,
    not only on drawn pixels (§7.3 of the proposal): Goo's reference render
    keeps the film opaque in every scene (`REFERENCE_RENDER_SETTINGS.md`),
    so it draws the world colour there too, which is what Krom draws. Goo's
    own default for a transparent film (no background, alpha 0) is not
    reproduced: a Krom window has no transparency, as before.

### 15.3 Tests

New scenes (each forward and deferred), all with the World background:

| Scene | Settings | Must show |
|---|---|---|
| `lit_s2r_orthofill_*` | C20 on; D16 on | The C18 panels plus a **stock-material panel just inside Clip End** (0.999 × far). In every state (`authored`, `sun_turned`, `camera_forward`, `camera_pan`, `camera_yaw` 30°): the world colour exactly where nothing is drawn (±1 level), on no drawn pixel, never on the far panel; GLSL, Krom and Goo against the analytic reference, and Krom against Goo, background included |
| `lit_s2r_orthofillshift_*`, `_orthofillshiftonly_*`, `_orthofilloff_*` | C20 on; the other three D16/D17 combinations | As above, in `authored`, `sun_turned`, `camera_forward` |
| `lit_s2r_orthoworld_*`, `_orthoworldshift_*`, `_orthoworldshiftonly_*`, `_orthoworldoff_*` | C20 **off**, all four D16/D17 combinations | Stock C20 exactly as documented (`c20.*.sky_dome_as_documented`): the negative control |
| `lit_s2r_orthofilltransparent_*` | C20 on, Film > Transparent | As `orthofillshift` and the others: the background is the camera clear colour, which for this world (Strength 1) is the world colour |
| `lit_s2r_orthoenv_*` | C20 on, an Environment Texture (an HDR image of 8 × 4 flat colour cells), an open view | Orthographic states (`authored`, `camera_moved`, `camera_turned`): one colour, the cell along the forward axis (±1), unchanged by moving, changed by turning; compared with Goo (pass/fail). `camera_perspective` (Set Camera Type at run time): the stock dome, predicted per pixel from Iron's dome mesh |
| `lit_s2r_orthoenvoff_*` | C20 **off**, the same world | Stock C20; no pixel with the World pass's colour |
| `lit_s2r_orthosky_*` | C20 on, a Nishita Sky Texture | One colour in each orthographic state, equal (±4) to the centre of the perspective state, which looks the same way; against Goo for information only (Armory's sky model is its own) |
| `lit_s2r_orthofillpost_*` | `orthofill` with Armory's **Vignette** post-process (compositor, strength 0.7) | **Post-processing:** in `authored`, `sun_turned` and `camera_forward`, each Krom capture equals the same state of `lit_s2r_orthofill_*` with the vignette applied to every pixel (±2 levels on at most 0.1 % of pixels), the World pass's pixels included; the vignette must visibly change at least 25 % of the background, and the capture without it must fail the same comparison (`parity.c20.*.vignette_krom`). No GLSL or Goo comparison: neither has Armory's compositor, and `orthofill` already has both |
| `lit_s2r_orthofillshadow_*` | The shadowed sphere scene `orthoshadow` (sun, point, second point and spot lights, all shadowed; D16 on) with C20 **on** | **Shadows:** the ground covers the view, so the pass must change no pixel. In forward it is drawn after the meshes; in deferred before the lit-node materials (fz_forward), which then draw over it with their shadows. Every light state must give `orthoshadow`'s image, exactly (`c20.*.same_as_setting_off_glsl` and `_krom`), and the scene keeps the shadowed scenes' own checks against the analytic reference and Goo |

- **Both settings' combinations:** C20 × D16 × D17, all eight, across the
  fill and world scenes above.
- **What else each requirement is tested by:** camera movement and turning
  (`camera_forward`, `camera_pan`, `camera_yaw`, `camera_moved`,
  `camera_turned`); lens shift and clip-range changes (the eight
  combinations); world lighting (the lit-node ground in every panel scene is
  lit by the sun and the world, compared with the analytic reference and
  Goo with the pass on); the Standard output transform (every C20 scene's
  background is compared after Armory's compositor). Other post-processes
  (bloom, SSAO, SSR, fog, depth of field, motion blur) are not tested: they
  are off in every parity scene because Goo's versions differ from Armory's,
  and they read the colour and depth buffers the World pass leaves as a
  perspective camera's dome does (`C20_PROPOSAL.md` §8).
- **The perspective state** must give the same image with the setting on
  and off (`c20.lit_s2r_orthoenv_<r>.perspective_same_on_and_off`).
- **Export checks** for every C20 scene (`c20.<scene>.*`): the setting
  registered and read; the camera flag exactly where expected; the context's
  fields, constants, vertex shader text and define, or none when off; the
  note; the flag at run time in both the headless and the Krom run.
- **Identity:** with the setting in effect, `check_identical` accepts only
  the camera flag, the one extra context (in the world's data and in
  `shader_datas`), its vertex shader file and the `_FzOrthoWorld` define,
  each checked to be exactly that; every other file must equal stock's. With
  the setting off, the C20 scenes are ordinary lit-node scenes; three of
  them are also exported with your `FuzionSDK-toon` and must be
  byte-identical to the new SDK's export (`regression.previous_fuzion_identical.*`).
  Goo-free projects (`identity_*`) export byte for byte as stock.
- **Frame times** (`perf_world_*`, 12 scenes): an orthographic camera with a
  plain world and with a Nishita sky, and a perspective camera with the sky;
  forward and deferred; setting off and on; 1920 × 1080, nine lit-node
  spheres. `perf.c20_cost` reports on − off (information, like every frame
  time in Phase 3); `c20.perf_world_*.camera_flag` checks that only the
  orthographic camera with the setting on is marked and has the context.
- **Unit tests:** `C20Post` (4: Armory's vignette factor; a vignetted
  capture passes; four negative controls that must fail: no vignette, the
  vignette everywhere but on the World pass's pixels, the wrong strength, 3
  levels off; the check reading the reports), `C20Fill` (9: the vertex shader text and its outputs; the
  context; off by default; a Goo-free project, with its note once; a
  Background other than World; a Goo-node project with the World
  background; no orthographic camera; an unknown world output, which keeps
  the dome with a warning; patch 0016's files, removed lines and guards),
  `C20OpenView` (3: the equirectangular cell lookup; the open-view check on
  synthetic captures, which must pass; four negative controls that must
  fail: nothing drawn behind the orthographic camera, the World pass drawn
  for the perspective camera, a turned camera keeping its colour, a colour
  2 levels off), and the phase lists.

**Harness changes found while building this:**

- `lit_scene_check.py` used a state's recorded view matrix only when the
  camera had moved; a camera turned in place (`camera_yaw`) was drawn
  unturned. It now compares the whole view matrix. No earlier scene turns
  its camera, so no earlier result changes.
- The C18 run-time camera check now expects the perspective planes in a
  state that switches the camera to perspective.
- "Fuzion light and world fields exported" now expects no ambient colour
  for the sky and image worlds: only a uniform world exports one; the others
  keep Armory's harmonics.
- **Local runs only:** with world probes off (`--skip-world-probes`, never
  on your machine), Armory still runs its image tools for an Environment
  Texture. The harness then writes a stand-in irradiance file (the image's
  mean colour) first, and says so in the report. In a JSON project
  (forward) it also writes it under the `.arm` name, because Armory's
  cache check looks for that name whatever the format (found by the full
  local runs: the forward environment-image scenes failed there before).

### 15.4 Results here (Linux, no GPU)

Full suites, headless, with `--previous-fuzion-sdk` set to a copy of the
Toon SDK (patches 0001–0015):

| Blender | Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures |
|---|---|---|---|---|---|---|
| 4.4.0 | 2,737 | 0 | 117 | 65 | 5 | 0 |
| 4.5.17 | 2,734 | 0 | 120 | 65 | 5 | 0 |

- **C20 checks** (both versions alike): 164 `c20.*` checks pass and 16
  skip; 36 `parity.c20.*` pass and 22 skip. Every skip is a Krom capture or
  a Goo render, which need your machine. The GLSL images of every
  orthographic state match their references, the background included, and
  `orthofillshadow` gives `orthoshadow`'s images exactly in every light
  state.
- **Identity:** all 103 `regression.identical_output.*` checks pass,
  including the Goo-free scenes exported with the C20 setting switched on,
  and all 17 `regression.previous_fuzion_identical.*` checks: the scenes
  without the setting in effect export byte for byte as on the Toon SDK.
- **Earlier work:** the 314 `c18.*` and 13 `toon.*` checks that run here
  pass.
- **Skips:** besides the Krom and Goo checks, those that need world probes
  (off here) and, on 4.5.17, the three C1 checks, which apply to Blender
  4.4 only.

**A harness change these runs called for (radiance maps).** The M1
radiance-map comparison (`M1_RETEST_ANALYSIS.md` §9) accepts cmft's run-to-run
jitter only when the map generator is the same in both SDKs, and counts
Armory's `make_world.py` as part of it. Patch 0016 changes that file, so on
your machine every radiance map would again have had to match byte for
byte, as in M1b, where two such differences failed the run. The patch
changes only `create_world_shaders`, after the world's shaders are written:
it collects the shader-data contexts and asks the extension hook for more.
The probe code in the same file, `write_probes.py` and `nodes_texture.py`
are unchanged. `envmap_compare.generator_identical` now still counts the
generator as the same when undoing exactly patch 0016's hunk, read from
`sdk/patches/`, gives the other SDK's file. Any other difference, in or
outside that hunk, still counts. The other three conditions, identical cmft
inputs included, are unchanged. Unit tests check both directions, CRLF line
endings and five negative cases (`EnvmapCmftJitter`). On your machine,
`sdk.envmap_generator_identical` should begin with `identical:` and name
`make_world.py differs only by patch 0016`.

### 15.5 What only the Windows run can verify

- Krom captures of every C20 scene: the background fill, the far panel, the
  camera moving and turning, the perspective state, and the forward and
  deferred differences (in deferred, the far panel is in the G-buffer when
  the World pass runs; the lit-node panels are drawn after it).
- The vignette over the World pass, and the shadowed scene with the pass on
  against the one with it off (both compare Krom captures).
- Goo renders and Krom vs Goo with the background included.
- Frame times on the RTX 5070 Laptop GPU (`perf.c20_cost`).
- The previous-SDK comparison with your `FuzionSDK-toon`.

### 15.6 Licensing

No GPL code was copied. The full-screen triangle is Iron's own; the
fragment shader is the one Armory generates for the world; the new vertex
shader (`orthoworld.vertex_shader`) and `OrthoWorld.hx` were written for
Fuzion. That Goo uses the camera's forward axis as an orthographic
background's direction and draws the background at the far plane was
learnt from reading Goo's GPL code, so both are independent rewrites, not
clean-room work, and are flagged for the legal review
(`docs/PROVENANCE.md`). The GPL provenance review stays open as a release
blocker.

### 15.7 Still tracked separately

C13, C15, C16, C17, the candidate C19, **the perspective-camera cases of
C20** (unchanged by patch 0016), the candidates C21 (Background Strength)
and C22 (8-bit environment images, new, below), harness defect H6, and the
GPL shader-provenance review.

**New candidate C22 (measured at export only).** For an environment image
Armory stores as 8-bit (`disable_hdr`, the JPEG target), the world shader
raises the sampled colour to the power 2.2 and then, under `_EnvLDR`, to
1/2.2 (`make_world.py`), so the two cancel and the image's sRGB-encoded
values reach the output as if they were linear. Whether the rest of the
pipeline compensates was not measured in Krom; the C20 scenes use an HDR
image, so no result here depends on it. No fix is proposed.

### 15.8 Windows run 1 (14 December 2026): 78 failures, none caused by patch 0016

Run on `FuzionSDK-c20-0016`, built from commit `35a7a07` (the merge of
`4532a48`, 16 patches), test code at the same commit, previous SDK
`FuzionSDK-toon-0015`, Goo Engine 4.4.3, Windows Krom (Direct3D 11) on the
RTX 5070 Laptop GPU, world probes on:

| Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures | Stock failures |
|---|---|---|---|---|---|---|
| 3,801 | 78 | 1 | 102 | 108 | 76 | 2 |

The SDK checks passed: 16 patches match `sdk/patches`, the extension and
run-time sources are current, the original SDK (14,180 files) and
`FuzionSDK-toon-0015` (15,413 files) are unchanged, and
`sdk.envmap_generator_identical` reported `make_world.py differs only by
patch 0016, outside the radiance-map code`. Of the C20 checks that ran,
202 `c20.*` and 114 `parity.c20.*` passed, among them the far-plane panel,
the Krom and Goo background checks, shadow invariance, the vignette and the
perspective on/off comparisons; all 17 previous-SDK comparisons and all 13
`toon.*` checks passed.

The 78 failures have three independent causes, and most of them are
consequences of the first:

| Group | Failures | Cause | Where it is |
|---|---|---|---|
| A. The transparent World scenes (`lit_s2r_orthofilltransparent_*`) | 32 (30 Fuzion, 2 stock) | **C23**, a stock defect (below). The game never finishes loading the world, so nothing after it runs | Stock Armory exporter; the test scene |
| B. Identity (`regression.identical_output.*`) | 24 | **H8**: `compiled.inc` has Windows line endings (22 cases). Separately, 3 radiance maps differ (§15.9) | Test harness; cmft |
| C. The open views (`orthosky`, `orthoenv`, `orthoenvoff`) | 22 | **H7**: the environment image the test wrote was sRGB-encoded (4). **H9**: three test assumptions that do not hold for these scenes (18) | Test fixture and checks |

**A. Stock defect C23: Film > Transparent names a radiance map that is
never written.** With Film > Transparent, `make_world.build_node_tree`
(`make_world.py:175-180`) gives the world Armory's `_EnvCol` path (the
background colour) and returns before anything else; `build()` then writes
only a constant-colour irradiance (`write_probes.write_color_irradiance`)
and no radiance map. The exporter does not know this: `arm_radiance` is on
by default, so the world's probe still names `<world>_radiance.hdr` with
its mip count (`exporter.py:3570-3576`). Iron's `WorldData` loads the
irradiance and then `Data.getImage(raw.radiance)` (`WorldData.hx:85-86`),
which fails ("Could not load image(s)" on your run), so the world, and with
it the scene, never finishes loading. Stock Armory behaves the same:
`export.stock.*.references_complete` failed with the same missing file, and
these Iron lines are unchanged in the Fuzion SDK. Patch 0016 has no part in
it (the C20 setting draws the background, it does not write probes).

Of the 32 failures, 4 are the missing reference itself (2 on each SDK).
The other 28 are its consequences on the Fuzion SDK: the headless runs
stopped after 1,800 frames and Krom was stopped after its 120 s timeout,
so there were no draws, probe records or captures, and every check that
needs them failed (game start, draw calls, uniforms, states, frame
capture, exit code, the C18 and C20 run-time camera checks, and the three
image comparisons per scene).

No shader of an `_EnvCol` world samples a radiance map (`_Rad` is never
defined for it), so turning Radiance off changes nothing drawn. The two
transparent C20 scenes now turn Radiance off (irradiance stays on); this is
a recorded scene condition (`REFERENCE_RENDER_SETTINGS.md`). C23 itself
stays measured by two new Goo-free, export-only scenes,
`identity_transparent_{forward,deferred}` (Film > Transparent, Radiance on):

- `c23.<side>.identity_transparent_*.as_documented` passes, on either SDK,
  only while the defect is as described: the background-colour world, the
  irradiance file present, the probe naming a radiance map that does not
  exist, and no `_Rad` define. It fails if Armory's behaviour changes.
- `export.<side>.identity_transparent_*.references_complete` accepts exactly
  one missing reference there: the radiance map the world's probe names.
  Any other missing file still fails.
- `c23.<side>.lit_s2r_orthofilltransparent_*.workaround`: the probe names no
  radiance map, every reference exists, no `_Rad` define, the background
  colour path.

A fix in the SDK was proposed for your decision (**D22**, §15.11); you approved a
design proposal only (`C23_PROPOSAL.md`). Nothing is built.

**B. Identity: H8 and three radiance maps.** Armory writes `compiled.inc` in
text mode, so on Windows its lines end in CRLF. The C20 check that accepts
the `#define _FzOrthoWorld` line patch 0016 adds matched only `\n`, so every
scene with the setting in effect failed on that file (22 of the 24). Every
other line of those files was already accepted by the existing rules. The
other C9 and D13 rules already accepted CRLF; this one now does too
(`run_tests.C20_WORLD_DEFINE`), with a unit test for both line endings.
The radiance maps that differed are in §15.9: one JPEG by 4 levels, over
the M1 limit of 2 (`perf_world_ortho_sky_forward_on`, which also had the
CRLF failure), and the HDR radiance map of `orthoenvoff`, forward and
deferred, where the setting is off and patch 0016 does nothing.

**C. The open views.**

- **H7, the environment image (4 failures, `c20.*.open_view` in
  `orthoenv` and `orthoenvoff`).** The test wrote its 8 × 4-cell HDR image
  with Blender's `Image.save()`, which stored the cells sRGB-encoded, not
  as the linear values the checks predicted. Krom and Goo both drew the
  file correctly (`krom_vs_goo` passed in every state); the prediction was
  wrong. Your numbers are the sRGB encoding applied twice: the cell
  predicted as [193, 207, 177] was seen as [225, 232, 217], and
  [71, 137, 165] as [143, 193, 210]; both follow exactly from encoding the
  linear cell colours twice. Not C22, which concerns 8-bit images. The
  test now writes the file itself (`tools/baseline/rgbe.py`, a Radiance
  RGBE writer, with cell colours on a 1/64 grid that RGBE stores exactly),
  and a new check, `c20.*.env_fixture`, decodes every pixel of the exported
  file and compares all 32 cells exactly, as Krom will read them (the
  decoder rule of `stb_image`, which Krom uses) and as Blender read them.
  Here: 0 mismatches.
- **H9, three test assumptions (18 failures).**
  - `frame_captured` (6) rejected a frame of one colour as "nothing
    rendered". In `orthosky`, `orthoenv` and `orthoenvoff` the authored
    view shows only the background, so one colour is the right image. The
    open layouts now declare it; such a frame passes only when the probe's
    read-back self-test returned its colour exactly (your run: expected
    [32, 96, 160, 255], got the same). Every other scene still rejects a
    uniform frame.
  - `state_camera_moved` (6) required at least 0.1 % of pixels to change.
    Moving an orthographic camera sideways does not change its viewing
    direction, so the World pass, and the stock dome, give the same image;
    your captures were identical (0.000 %). These scenes now declare
    `same_as_authored` for that state and require less than 0.1 %. A state
    without a declaration still requires a change, and an unknown
    declaration is an error.
  - `parity.goo_settings` (6) required a world of one colour, the rule for
    every comparison scene, and these scenes have a Sky Texture or an
    Environment Texture world by design. A sky or environment world is now
    accepted only in a scene whose report declares it, and only when the
    node feeding the Background Color is that texture node with an
    unlinked Strength; any other non-uniform world still fails.

No pass mark changed and no pixel is excluded from any comparison.

### 15.9 Radiance maps: cmft gives different maps for identical input

H3 (M1) accepted a differing radiance map only with identical generator and
inputs, and at most 2 levels per channel. Your two runs on 14 December
give the clearest evidence so far that cmft, run twice on the same input,
can write different maps:

| Run | Identity comparisons | With a differing radiance map | What differed |
|---|---|---|---|
| Toon (`c310395`) | 65 | 5 | `env_World_radiance_0.jpg`: 672 pixels, at most 1 level (5×) |
| C20 run 1 (`35a7a07`) | 103 | 14 | `env_World_radiance_0.jpg`: 672 pixels, at most 1 level (8×); 1,024 pixels, at most 2 levels (3×); `env_C20_Sky_World_radiance_0.jpg`: 806 pixels, **4 levels** (1×); `c20_env_radiance_0.hdr` (2×, not compared by value then) |

Every difference is in mip 0, with the same generator and the same cmft
input on both sides; each JPEG difference lies inside one region of the
map. The same inputs give a
few distinct outputs: the 672-pixel variant appears in 13 comparisons over
both runs. This is cmft's run-to-run variation, now seen within single
runs. **The mechanism is still not experimentally confirmed:** M1c's
repeat tool ran cmft 12 times on your machine and saw no variation, with
every mip-0 face filtered on the CPU.

What changed in the check:

- HDR radiance maps were compared only as bytes. They are now decoded
  (`envmap_compare.compare_hdrs`) and reported with pixel counts and the
  largest difference, but **never accepted**: the M1 allowance was set for
  JPEG maps only, and widening it is your decision (D21).
- The 4-level JPEG difference still fails. I did not widen the M1 limit.
- The generator safeguard is unchanged: `make_world.py` still counts as
  identical only when undoing exactly patch 0016's lines gives stock's
  file.

**D21 (proposed here, approved on 14 December 2026, §15.11–15.12):** run
cmft without OpenCL in the test exports, so radiance maps can be required
byte for byte again. The harness option
`--cmft-opencl-off` does this: it switches off Armory's own preference
*CMFT: Use OpenCL* (`armory.py`, read by `write_probes.py`) in the isolated
Blender profile of each test export, and records the setting in each
report. When both sides of a comparison ran that way, a differing
radiance map, JPEG or HDR, fails with "byte identity is required". It is
off by default and changes nothing in the SDK or your Blender preferences.

### 15.10 Results here after the fix

No SDK file changed (`git diff 35a7a07 -- sdk engine` is empty), so the
same `FuzionSDK-c20-0016` is reused. Full suites, headless, previous SDK a
copy of the Toon SDK, world probes off (cmft and kraffiti run only on your
machine):

| Blender | Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures |
|---|---|---|---|---|---|---|
| 4.4.0 | 2,769 | 0 | 120 | 65 | 5 | 0 |
| 4.5.17 | 2,766 | 0 | 123 | 65 | 5 | 0 |

- All 105 `regression.identical_output.*` checks pass, including the new
  `identity_transparent_*`, and all 17 previous-SDK comparisons.
- `c20.*`: 168 pass, 16 skip (Krom captures); `parity.c20.*`: 36 pass, 22
  skip (Krom and Goo); `c18.*` 314 pass; `toon.*` 13 pass.
- `c20.lit_s2r_orthoenv*.env_fixture`: all 32 cells exact in the four
  scenes, as Krom's decoder reads them and as Blender read them.
- `c23.*.workaround` passes on both SDKs; `c23.*.as_documented` skips here
  because Radiance is off with world probes off.

A second run with **world probes on** and `--cmft-opencl-off`, for the
scenes that need no image tools here (`identity_transparent_*`,
`lit_s2r_orthofilltransparent_*`): `c23.*.as_documented` passes on both
SDKs ("the probe names World_radiance.hdr, which does not exist, and no
shader samples it"); the missing radiance map is accepted as that one file;
the workaround scenes have every reference and start headless (152 frames);
both identity checks pass; and both exports recorded *CMFT: Use OpenCL*
off, which `RESULTS.md` names in its header. The scenes with environment
maps could not export in that run, because Armory then runs kraffiti and
cmft, which run only on your machine.

Unit tests: 203 (9 skipped on 4.4.0, 12 on 4.5.17), including the 12 new
`C20WindowsRound2` tests; each of the five code commits below passes them
and pyflakes on its own.

| Commit | Fix |
|---|---|
| `b28a181` | H8: `compiled.inc` read with CRLF line ends |
| `f8c28f2` | C23: workaround in the transparent C20 scenes; `identity_transparent_*` and the `c23.*` checks |
| `c233084` | H7: `rgbe.py`, the environment image written as linear RGBE, `c20.*.env_fixture` |
| `686b781` | H9: the open views' declared expectations |
| `de3195c` | Radiance maps: HDR mips decoded, never accepted; `--cmft-opencl-off` (for D21) |

### 15.11 Decisions (asked after run 1, decided 14 December 2026)

**Decided:** D21 option (a) approved, with the five requirements in
`PHASE3_PLAN.md` §9.10; D22 approved as a design proposal only
(`C23_PROPOSAL.md`; no SDK patch, no change to SDK behaviour, C23 tracked
as an independent stock defect); the seven test-fix commits merged into
`main` (`9edea38`); the C20 retest authorised on `FuzionSDK-c20-0016`,
results to `C:\Fuzion\TestResults-c20-0016b`.

The questions as asked:

- **D21: cmft without OpenCL in the acceptance runs.** (a, recommended)
  run the acceptance runs with `--cmft-opencl-off` and require every
  radiance map to be byte-identical; (b) a new allowance derived from the
  measured differences (it would have to accept the 4-level case and HDR
  maps); (c) no change, and accept that a run can fail on a radiance map by
  chance. Option (a) tests cmft's CPU path, not the OpenCL path Armory uses
  by default; the variation itself stays documented in H3. Details:
  `PHASE3_PLAN.md` §9.10.
- **D22: a proposal for an SDK fix of C23.** I would write a design
  proposal, as for C18 and C20, without building anything: the smallest
  change is for the exporter not to name a radiance map when the world
  takes the `_EnvCol` path. That changes the scene file of every Goo-free
  project with Film > Transparent and Radiance on, but those projects
  cannot start today. The proposal would weigh this against scoping the
  fix to Goo-node projects, as for C18 and C20. The workaround until then:
  Radiance off in such projects.

C20 stays **not validated** until a Windows run reports 0 failures on the
Fuzion SDK (`WINDOWS_M2P2_C20_RETEST.md`). Results of run 1:
`test-results/goo-4.4.3-windows-c20/`. Still tracked separately: C13, C15,
C16, C17, C19, C21, C22, C23, the perspective-camera cases of C20, H6 and
the GPL provenance review (a release blocker).

### 15.12 D21 in the harness (commit `9bd7cad`)

`--cmft-opencl-off` already switched the preference off in each test
export's own Blender profile (`fuzion_baseline.py --cmft-opencl off`, which
sets `prefs.cmft_use_opencl` there and records `cmft_opencl` in the export's
report). Before D21, byte identity was required only for a comparison whose
two reports both recorded it off. With D21 approved, giving the option now
makes the whole run an acceptance run under D21:

| D21 requirement | How the harness meets it |
|---|---|
| 1. OpenCL off only in the isolated profile | Unchanged: the preference is set in the Blender profile the harness creates under the results folder for each export; your Goo Engine and Armory preferences are never opened. `sdk.original_unchanged` still checks your ArmorySDK |
| 2. Byte-identical radiance maps, no wider tolerance | With the option, every stock/Fuzion and previous/Fuzion comparison requires byte identity for every radiance map (JPEG and HDR, every mip), whatever a report says; the M1 allowance is not applied and no `regression.envmap_cmft_jitter` line can appear. `regression.radiance_maps_reproducible` counts every compared map and fails naming any that differs |
| 3. cmft mode in the reports | `RESULTS.md`'s header names the mode; `sdk.cmft_mode` lists every export's recorded mode and, with the option, fails if any export recorded OpenCL on or no mode at all |
| 4. CPU path reproducible on Windows | `regression.radiance_maps_reproducible` (independent exports of the same world) and the retest's step 6: `envmap_repeat.py --modes cpu --runs 6` on the gameplay world and on the Nishita sky world that differed by 4 levels in run 1 |
| 5. OpenCL path still testable | Without the option nothing changes: the M1 allowance applies, `sdk.cmft_mode` and `regression.radiance_maps_reproducible` are INFO, and the retest's optional step 9 shows the command. Such a run is information, not acceptance |

Unit tests (`D21CmftMode`, and `test_opencl_off_requires_byte_identity`
extended): the mode check passes only when every export recorded OpenCL
off; with the option, the M1b `gameplay_forward` maps (1,024 pixels, at
most 2 levels, inside the M1 allowance) are rejected even when a report
records OpenCL on or no mode; the reproducibility count finds 8 of 8 maps in 2
pairs, and names the map when one differs. An end-to-end run here with the
option (two phases, both SDKs) passed with `sdk.cmft_mode` "recorded off in
all 4 exports"; the reproducibility check skipped there, because world
probes are off in this container.

**What a pass will and will not mean.** A C20 acceptance under D21
establishes compatibility with cmft on the CPU. It does not validate
Armory's default OpenCL path, and it does not confirm H3's suspected
mechanism (GPU and CPU work sharing a mip's faces): that stays documented
as not yet experimentally confirmed. If maps still differ with OpenCL off,
cmft's CPU path is nondeterministic too; that is a finding to investigate,
not a reason for an exception.

### 15.13 C23 design proposal (D22, 14 December 2026; nothing built)

`C23_PROPOSAL.md`, with evidence from a new investigation script that runs
stock Armory's own world build and probe export on 35 cases, in Blender
4.4.0 and 4.5.17 (`tools/investigations/c23_radiance_reference.py`,
`docs/phase3/c23/`). Findings:

- **C23 is wider than first reported.** Besides Film > Transparent, any
  world without a surface (nodes off, which is what `bpy.data.worlds.new()`
  creates; no World Output node; or its Surface not linked) takes the same
  colour-only path with an opaque film, and the game cannot start. C23
  occurs exactly when a colour-only world meets Irradiance and Radiance on
  and the Full material model. No current test scene and no default
  Blender world is affected.
- **The smallest correction needs no SDK patch:** the existing
  `export_world` extension hook (patch 0007) can drop the probe's two
  radiance keys for colour-only worlds. That rule matches "a map is named
  if and only if one is written" in all 35 cases.
- **Candidate C24:** Armory reads Film > Transparent from the scene open
  at export, for every world, so multi-scene projects export differently
  depending on the open scene.

Proposed (not approved): D23, the fix behind a default-off setting
honoured in every project, declined with a warning where another world
sets `_Rad`; D24, an export-time warning when the setting is off. C23
stays an independent stock defect until a fix is approved, built and
accepted on Windows.

### 15.14 C20 validated (Windows run 2, c20b, 15 December 2026)

You ran `WINDOWS_M2P2_C20_RETEST.md` with D21 on and accepted the result:
**the D19/D20 milestone is closed** (automated Windows validation, under
D21). Archive: `test-results/goo-4.4.3-windows-c20b/`.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 3,943 | 0 | 1 (documented) | 102 | 99 | 0 | 0 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-c20-0016`, built from Fuzion commit `35a7a07` (patches 0001–0016; patch 0016 itself is commit `4532a48`), reused unchanged from run 1 |
| Test code | `2d70756` (`2d707564cad5edfb1de87a55b4b325fb32f9f9cf`), `main`: the run-1 fixes (`b28a181` … `cea7629`, merged as `9edea38`) and the D21 check `9bd7cad` |
| Previous SDK | `C:\Fuzion\FuzionSDK-toon-0015`, built from `c310395`: unchanged (`sdk.previous_fuzion_unchanged`, 15,413 files); 17 of 17 `regression.previous_fuzion_identical.*` PASS |
| Original SDK | unchanged (`sdk.original_unchanged`, 14,180 files) |
| Runtime | Goo Engine 4.4.3, Windows Krom, Direct3D 11; every run whose adapter was identified rendered on the NVIDIA GeForce RTX 5070 Laptop GPU |

**D21 configuration and reproducibility.**

| Check | Result |
|---|---|
| `sdk.cmft_mode` | PASS: cmft's OpenCL recorded off in all 227 exports, set only in the harness's own Blender profile |
| `regression.radiance_maps_reproducible` | PASS: 1,298 of 1,298 radiance maps byte-identical, in 122 compared export pairs (stock/Fuzion and previous/Fuzion) |
| `regression.envmap_cmft_jitter` | none: the M1 allowance was never applied |
| CPU repeat, gameplay world (step 6) | cmft's `.hdr` output identical in 6 of 6 runs; radiance JPEGs identical; all six mip-0 faces filtered on the CPU in every run; both exports' maps reproduced by every run |
| CPU repeat, Nishita sky world (the map that differed by 4 levels in run 1) | identical in 6 of 6 runs, as above |
| kraffiti | deterministic: the same `.hdr` gave the same `.jpg` 5 times, in both repeats |
| `sdk.envmap_generator_identical` (INFO) | identical: 2 Armory probe scripts, 4 cmft files, 3 kraffiti binaries; `make_world.py` differs only by patch 0016, outside the radiance-map code |

What this does and does not establish: compatibility, and byte-identical
radiance maps, with cmft on the CPU. It does not validate Armory's default
OpenCL path, and it does not confirm H3's suspected mechanism (GPU and CPU
work sharing a mip's faces): that stays documented as not yet
experimentally confirmed. Run 1's OpenCL-on variation stays recorded in
§15.9 and in H3.

**What passed.** The 214 `c20.*` checks and the 126 gating
`parity.c20.*` checks, including:

- the World pass for solid-colour, Nishita sky and environment-image
  Worlds, in forward and deferred projects, with the camera authored,
  moved, turned and switched to perspective;
- far-plane panels still drawn over the World (6 of 6), background-only
  coverage, shadows unchanged by the setting (4 of 4), vignette after the
  World pass (2 of 2);
- perspective cameras identical with the setting on and off (2 of 2);
- D16 and D17 together with the World pass (`orthofillshift`,
  `orthofillshiftonly`);
- Film > Transparent (`lit_s2r_orthofilltransparent_*`, with the C23
  workaround: Radiance off in that scene, checked by `c23.*`, 8 PASS);
- the environment-image fixture checks (H7) and the setting-off negative
  controls, which must show stock C20.

The INFO comparisons are by design: the setting-off scenes
(`orthoenvoff`, worst mean ΔE_OK 83.7, stock C20 as documented) and the
Nishita sky scenes (Armory draws its own sky model, worst mean ΔE_OK 43.8;
their `world_pass` and `open_view` checks gate and pass). The only skip is
`parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic` (the GLSL check does
not model the atlas; that scene's Krom vs Goo comparison passes).

**Frame times** (`perf.c20_cost`, RTX 5070 Laptop GPU, 1920×1080, VSync
off; setting off → on, same scene):

| Case | Mean change | Median change | Frame mean off → on |
|---|---|---|---|
| Orthographic, plain colour, forward | +0.000 ms | +0.006 ms | 0.965 → 0.966 ms |
| **Orthographic, plain colour, deferred** | **+0.270 ms** | **+0.175 ms** | 1.052 → 1.322 ms |
| Orthographic, Nishita sky, forward | +0.002 ms | +0.003 ms | 0.970 → 0.972 ms |
| **Orthographic, Nishita sky, deferred** | **+0.134 ms** | **+0.135 ms** | 1.238 → 1.372 ms |
| Perspective, Nishita sky, forward | −0.150 ms | −0.103 ms | 1.124 → 0.974 ms |
| Perspective, Nishita sky, deferred | +0.012 ms | +0.001 ms | 1.410 → 1.422 ms |

The setting does nothing for perspective cameras, so the perspective rows
measure run-to-run noise: up to about 0.15 ms between two runs of the same
work. In forward projects the World pass costs nothing measurable. **In
deferred projects it costs a measurable 0.13–0.27 ms a frame (mean;
0.14–0.18 ms median)**, about 11–26 % of these small scenes' frame time.
The pass is drawn where Armory draws its sky dome, as one full-screen
triangle at the far plane, depth-tested and writing no depth; why it costs
more in deferred projects than in forward ones has not been measured
pass by pass. Its cost depends on the screen resolution, not on how much
the scene holds, and only orthographic scene cameras in projects with the
setting on pay it.

Other frame times in this run (same GPU): D15 costs +0.034 ms (mean;
+0.033 median) for drawing back faces and +0.098 ms (mean; +0.084 median)
for two-sided shadow maps (frame means 1.764 / 1.730 / 1.632 ms); 1, 4 and
16 lights: Fuzion 1.298 / 3.461 / 3.623 ms, stock 1.311 / 3.458 / 3.594
ms.

**Not resolved by this milestone.** C20's perspective-camera cases
(outside patch 0016's scope), and stock C20 wherever the setting is off or
the project has no Goo nodes; the candidates C21 and C22; C23 (D23 and
D24 not approved; the test scenes keep their workaround); the candidate
C24; C13, C15, C16, C17, the candidate C19, H6; AV TEST's own checks
(deferred, not waived); and the GPL provenance review, which stays a
release blocker (the World pass is an independent rewrite, not
clean-room; `docs/PROVENANCE.md`).

## 16. Part 2, step 4: Shader Info gate 2a (four outputs; D25)

Built on 15 December 2026 under your gate 2a authorisation, as one
separate commit (`SHADER_INFO_PLAN.md` §2.2, §5.1). D25 is approved and
built in; D26 is approved for gate 2b and **not** part of this commit.
**Status: implemented and tested here; not validated** until its Windows
run has been reviewed. Windows steps: `WINDOWS_M2P2_SI_2A.md`.

**No SDK patch.** The 16 patches are those of `FuzionSDK-c20-0016`
(`git diff 35a7a07 -- sdk` is empty). Only the Fuzion extension changed
(`engine/fuzion_armory`), so the Windows run builds a new SDK folder,
`C:\Fuzion\FuzionSDK-si-2a`, and reads `FuzionSDK-c20-0016` as its previous
SDK. The validated SDK folders stay unchanged.

### 16.1 What changes for a project

- **Only projects with Goo-specific nodes change.** Shader Info is a Goo
  node, so a material with one is a lit-node material, exactly as one with
  Shader to RGB: drawn in a forward pass (D1, also in deferred projects),
  with D13 and D15 as for every lit-node material. Projects without Goo
  nodes, AV TEST included, export byte for byte as before (the identity
  corpus checks this on every run).
- **The four outputs follow Goo's rules, quirks kept** (plan §1.2):
  - *Diffuse Shading*: the sum of every light's diffuse light in Goo's
    units, with **no** shadow, spot cone or distance window;
  - *Cast Shadows*: `1 − Σ(1 − window·cone·shadow)·w / max(Σw, 1)`, with
    `w` the brightest channel of the light's colour in Goo's units. The
    area outside a spot's cone and beyond a light's Custom Distance counts
    as shadow, a bright sun dominates, and dim lights (Σw < 1) never darken
    it fully;
  - *Half-lambert factor*: a **sum** of `0.5·N·L + 0.5` over the lights,
    not an average;
  - *Ambient Lighting*: the world's light, `fz_ambient` (a uniform world's
    colour × Strength, exact; other worlds Armory's irradiance, measured).
- The WorldPosition and Normal inputs default to the shaded point and
  normal; a linked normal is normalised, as in Goo. Outside a material's lit
  passes (shadow maps, depth, vertex shaders) the outputs are constants: no
  light, no shadow (1.0), no world light.
- **D25 fallbacks, each with an export warning** naming the material and
  the Shader Info node, once per export, and listed as *Not implemented* in
  the compatibility matrix (never as parity):
  - a linked **Self Shadows** output gives 1.0 (no shadow), until gate 2c;
  - **light groups are not applied** (every light counts, as in Goo's
    default group), until gate 2b. The warning lists what is not applied:
    the node's own groups (Use Own Light Groups), the material's groups,
    and every light with non-default groups. Gate 2a does not evaluate
    groups, so it cannot tell whether they would change a given node's
    result: the warning appears for every Shader Info node that uses a
    light-loop output while any of these exist, even where Goo would light
    the node the same way. It says "can differ from Goo". Membership is
    judged by Goo's named groups and its Use Default / Ignore Default
    Shadows settings, not by the stored bits, whose encoding differs
    between Goo builds (§16.9; corrected after Windows run 1);
  - **Shadow ID** on a material is ignored by Cast Shadows (Goo leaves the
    object's shadow on itself out of it), until step 4 (D12).
- Materials without Shader Info are unchanged: `fz_direct`, the light loop
  of every Shader to RGB material, is generated exactly as before for all
  110 light modes the unit tests build (fixture `fz_direct_c20.json`), and
  every earlier scene must export as on `FuzionSDK-c20-0016` (§16.3).
- Stock Armory still rejects the node ("material node type SHADERINFO not
  supported"), as before.

### 16.2 How it is built

- `lighting.py`: `add_shader_info` adds `fz_shader_info(P, N, out diffuse,
  out castSh, out halfLambert)`, generated for the project's light mode
  (one sun, one point, or clustered lights) and shadow layout from the same
  pieces as `fz_direct` (the sphere and disk form factors, `fz_spot_mask`,
  `fz_distance_window`, the M2 shadow lookups). The helpers `fz_direct`
  uses were factored out; its output is unchanged.
- `nodes/shader_info.py`: the node parser. The first light-loop output a
  node uses writes one `fz_shader_info` call; the others read its results,
  so the loop runs once per node and pixel. Ambient Lighting alone needs no
  loop and writes none. The D25 warnings are given here.
- `nodes/__init__.py` registers the node; `litnodes.LIT_NODE_TYPES` gains
  `SHADERINFO`.

### 16.3 Tests

Scenes (the plan's §6.1 names in brackets), each forward and deferred
unless stated; the deferred scenes are exported as binary ArmPack, so they
cover the plan's binary variant:

| Scene | Contents |
|---|---|
| `lit_s2r_info_*` (`lit_info`, `lit_info_toon`, `lit_info_ambient`) | Six spheres and a ground split in two (Cast Shadows ×1 and Diffuse Shading), one material per output: Diffuse Shading, Half-lambert factor, Ambient Lighting, two toon materials (Half-lambert and Diffuse Shading's red channel through two-stop constant ramps), and Shader to RGB × Cast Shadows in one material; a plain Shader to RGB sphere as control (no Shader Info). Sun, two points and a spot, shadowed; states authored, point moved, spot moved, point recoloured, sun turned. A uniform world of **Strength 2** |
| `lit_s2r_infospot_*` (`lit_info_spot`) | A sun dimmed so that its weight is about the spot's, and a spot whose cone covers part of the ground: outside the cone Diffuse Shading is lit and Cast Shadows about 0.5 |
| `lit_s2r_infowindow_*` (`lit_info_window`, `lit_info_noshadow`) | One point light with a Custom Distance and no shadows: Cast Shadows from the distance window alone |
| `lit_s2r_infodim_*` (`lit_info_dim`) | Two dim points, Σw < 1: the `max(Σw, 1)` floor |
| `lit_s2r_infomany_*` (`lit_info_many`) | 16 points: each contributes to Diffuse Shading and Half-lambert (`every_light_visible`) |
| `lit_s2r_inforig_forward` (`lit_info_rig_forward`) | The skinned rig with a Shader Info toon material, pose held, lights moved (Krom vs Goo gates) |
| `lit_s2r_infoenv_forward` | An environment-image world: Ambient Lighting from Armory's irradiance, measured (INFO), as the plan states |
| `info_fallback_*` (export only) | The four D25 fallbacks, each next to a twin without the setting |
| `perf_info_*` (12) | A Shader Info toon material against the same scene with a Shader to RGB toon material, at 1, 4 and 16 lights, forward and deferred |

The material scales keep every material's 99.5th percentile below about
0.85 (linear) in every state, so that no comparison runs on clipped white;
the first draft clipped 19–55 % of three materials' pixels, which would
have hidden errors there. A unit test holds this.

Checks:

- `parity.s2r.<scene>.glsl_vs_analytic`, `krom_vs_analytic`,
  `goo_vs_analytic`, `krom_vs_goo`, `every_light_visible`: as for every
  Shader to RGB scene (the shadow-edge band in shadowed scenes); a new
  analytic reference, `references.lit_info`, restates the rules in NumPy.
- `shaderinfo.<scene>.fuzion_translates` (one `fz_shader_info` call per
  node using a light-loop output, none in the other materials, including
  the plain Shader to RGB control and Ambient alone), `stock_rejects`,
  `no_fallback_warnings`.
- `shaderinfo.<scene>.toon_threshold`: under 0.5 % of each constant ramp's
  pixels on the wrong side of its threshold, per image source (glsl, krom,
  goo), silhouettes and inputs within 0.001 of the threshold left out.
- **Negative controls** (`shaderinfo.<scene>.negative_controls`): the
  reference with one rule broken must fail the same comparison wherever it
  changes the image (more than 1 % of pixels by more than ΔE_OK 2): Diffuse
  Shading shadowed, the spot cone and window ignored in Cast Shadows,
  Half-lambert averaged, Σw in place of `max(Σw, 1)`, and the World's
  Strength ignored (C21's stock behaviour, §16.6).
  `shaderinfo.negative_controls_cover_every_rule` requires each to change
  at least one state of the gating scenes.
- `shaderinfo.info_fallback_<r>.d25_fallbacks`: each fallback's warning,
  once, naming material and node and what is not applied; each material's
  generated shaders identical to its twin's (for Self Shadows, once its 1.0
  is written in place of the output).
- `perf.info_cost` (information): Shader Info's second light loop,
  per light count.
- **Previous SDK: every earlier scene.** `regression.previous_fuzion_identical.*`
  now covers every scene that existed before gate 2a, 105 of them (17
  before), as requirement 5 asks. The only allowance is in `materials`
  (the node-coverage scene): a node the previous SDK rejected and this SDK
  translates (Shader Info, on Goo) may change its own coverage material's
  shader files and scene entry, nothing else.
- Unit tests (`ShaderInfoParser`, `ShaderInfoLibrary`, `ShaderInfoChecks`):
  the parser, the generated GLSL per light mode, `fz_direct` unchanged, the
  D25 warnings, each broken rule changing a state of the committed fixture
  scenes, the toon check accepting the reference and catching swapped
  ramp colours, the Self Shadows twin comparison being exact (anything but
  1.0 fails), the material-entry allowance, the phase lists and the
  frame-time report.

### 16.4 Results here (Linux, no GPU)

Full local suites at the gate 2a commit `dba54e7`, with D21 on
(`--cmft-opencl-off`), headless Krom stand-in, world probes off, and the
sources of `FuzionSDK-c20-0016` (`35a7a07`) as the previous SDK:

| Blender | Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures |
|---|---:|---:|---:|---:|---:|---:|
| 4.4.0 | 3,571 | 0 | 145 | 72 | 7 | **0** |
| 4.5.17 | 3,568 | 0 | 148 | 72 | 7 | **0** |

(The last full run before gate 2a, on `main`, had 2,772 and 2,769 passed.)
In both:

- **Previous SDK:** `regression.previous_fuzion_identical.*` 105 of 105
  PASS. Here `materials` was identical file for file (352 files), because
  the stand-in node is untranslated by both SDKs; on Goo the allowance for
  the Shader Info coverage material is exercised for the first time.
- **Shader Info:** `glsl_vs_analytic` 10 of 10 PASS (for example
  `infowindow` worst mean ΔE_OK 0.0054, `infomany` 0.0035);
  `every_light_visible` 10 PASS; `toon_threshold` 8 PASS (the glsl images);
  `negative_controls` 10 PASS and `negative_controls_cover_every_rule` PASS
  (averaged Half-lambert 30 states, cone ignored 32, shadowed Diffuse 32,
  Σw denominator 6, World Strength ignored 10); `fuzion_translates`,
  `stock_rejects` and `no_fallback_warnings` 12 each PASS;
  `d25_fallbacks` 2 PASS.
- `sdk.cmft_mode` PASS (OpenCL recorded off in all 367 exports);
  `regression.radiance_maps_reproducible` skipped (no radiance maps with
  world probes off).
- The skips are the checks that need Krom captures (72), Goo renders (60),
  world probes (7), the two-scene images (4), the documented atlas GLSL
  limit (1), the real Krom run (1) and, on 4.5 only, C1's three
  Blender-4.4-only checks.

### 16.5 What only the Windows run can verify

- Krom vs Goo and Goo vs analytic for every Shader Info scene, and the toon
  check on Krom's and Goo's images. Here the scenes use a stand-in Python
  node with the Goo node's sockets (WorldPosition, Normal; Diffuse Shading,
  Cast Shadows, Self Shadows, Ambient Lighting, Half-lambert factor, as in
  Goo's `node_shader_shader_info.cc`); in Goo they use Goo's own node.
- The D25 fallback scene with Goo's named light groups (here, the stand-in
  properties).
- Radiance maps and the previous-SDK identity with world probes on (they
  are off here), under D21.
- Frame times on the RTX 5070 Laptop GPU.

### 16.6 C21 and the World's Strength

The Shader Info scenes use a uniform world of Strength 2 (colour halved,
so the product is the earlier scenes' world). Their Krom and Goo
comparisons are the first runtime measurement of the lit-node world term
with a Strength other than 1 (Ambient Lighting, and the world term of the
Shader to RGB materials); the negative control above shows the comparisons
would catch a lost Strength. The ground fills the view, so no background is
drawn. **Stock C21 stays an unmeasured candidate**: stock materials' world
lighting and the background are not in these scenes, and no fix is
proposed.

### 16.7 Licensing

`fz_shader_info` and its parser are independent rewrites, not clean-room
work: their author read Goo's GPL `calc_shader_info` to learn the rules. No
code is copied. The function ships in games whose materials use a Shader
Info light-loop output and is flagged for the legal review
(`docs/PROVENANCE.md`). **The GPL provenance review stays a release
blocker.**

### 16.8 Still tracked separately

Gate 2b (light groups, D26) and gate 2c (Self Shadows) wait for gate 2a's
Windows acceptance; Shadow ID (step 4, D12) after them. C13, C15, C16,
C17, the candidate C19, C20's perspective-camera cases, the candidates C21,
C22 and C24, C23 (D23 and D24 not approved), H6; AV TEST's checks
(deferred, not waived); the GPL provenance review (release blocker).

### 16.9 Windows run 1 (15 December 2026): 15 failures; not accepted

Your run with `FuzionSDK-si-2a` (built from `e4b8e89`) and test code
`e4b8e89`, D21 on, `FuzionSDK-c20-0016` as the previous SDK: 4,948 passed,
**15 failed (all on the Fuzion SDK)**, 1 skipped (the documented atlas GLSL
limit), 109 expected stock failures, 127 informational, 0 failures on the
stock copy. Archived as the failure baseline in
`test-results/goo-4.4.3-windows-si-2a/`. Shader Info's rendering passed
everywhere it gates: Krom vs Goo, Krom and Goo vs the analytic reference and
the generated GLSL vs the analytic reference in every gate 2a scene, the
toon thresholds, the negative controls, and the Strength-2 world (§16.6;
the first runtime measurement of the lit-node world term with a Strength
other than 1, passed). `sdk.cmft_mode` and
`regression.radiance_maps_reproducible` (2,508 of 2,508 maps
byte-identical) passed, and so did 104 of the 105 previous-SDK comparisons
and the SDK integrity checks. Shader Info toon cost against Shader to RGB
toon on the RTX 5070 Laptop GPU (`perf.info_cost`): between −0.146 and
+0.037 ms mean at 1, 4 and 16 lights, forward and deferred, that is, not
measurable in these scenes. `krom-notes.txt` was not in the zip, so what
the Krom windows showed is not recorded.

The failures fall into two independent groups; neither is caused by the
other, and neither comes from the shaders.

**Group 1: the D25 light-group warning (14 failures; an exporter defect,
fixed in commit `7094a92`).** `shaderinfo.<scene>.no_fallback_warnings`
failed in all 12 ordinary Shader Info scenes, and
`shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks` failed because
the light-group warning of materials without groups named material groups.

- *What the exporter did.* `group_settings` decided whether a material, a
  Shader Info node or a light was outside Goo's default light group by
  comparing its four stored group integers with `(0, 0, 0, 1)`, the default
  in Goo's source (`DNA_light_defaults.h`, `DNA_material_defaults.h`, the
  node's init) and what the light-group script writes for the default group
  in Goo's v4.4 release branch (`goo_engine_light_groups.py` at `745be868`:
  `mask = 1 << ((bit + 1) % 32)`, default group `127` → `(0, 0, 0, 1)`).
- *What your Goo Engine 4.4.3 stored.* Every material and light in the
  default group only: `(0, 0, 0, -2147483648)`; the light `Key` in the named
  group `Fuzion Rim` and the default group: `(1, 0, 0, -2147483648)`
  (recorded by the scene builder after Goo's sync). `-2147483648` is bit 31
  of the last integer read back as a signed 32-bit value. Both values are
  exactly what `mask = 1 << (bit % 32)` gives: group 127 → bit 31 of the
  fourth integer, named group 0 → bit 0 of the first. So the light-group
  script in your build numbers bits one place lower than the four branches
  of Goo's repository checked (`goo-engine-v4.4-release`, `goo-engine-main`,
  `goo-engine-v4.3-release`, `light_groups_fix_mac` all have `(bit + 1)`;
  their history was not inspected, so which builds use which form is not
  known).
  This explains the numbers. **Confirmed from your build by R2** (§16.12):
  the script your Goo Engine 4.4.3 loads (`4.4\scripts\startup\goo_engine_light_groups.py`
  in its folder) has `SIZEOF_INT = 32`,
  `MAX_LIGHT_GROUP_BIT = 127` and `mask = 1 << (bit % SIZEOF_INT)` (lines
  16, 17 and 22). Inside Goo either form works (its shader only
  tests whether a light and a material share any bit), so this is not a Goo
  defect; it means the stored bits depend on the build.
- *Why the warning was wrong.* With the stored bits compared to `(0, 0, 0,
  1)`, every owner looked non-default, and every Shader Info node got a
  warning listing all materials and lights as having groups. The genuine
  part (light `Key`, named group `Fuzion Rim`) was there, but buried in
  wrong claims.
- *The fix.* Goo's named groups decide, as they do in Goo, whose script
  rebuilds the bits from them on load, render and edit (§1.4 of the plan).
  An owner that has Goo's `light_groups` property is in the default group
  only when it has no named group, Use Default Light Group is on and (for
  materials and nodes) Ignore Default Light Group Shadows is off; its
  stored bits are not read. Only an owner without named groups (no
  light-group script, for example stock Blender) is judged by its bits,
  against the DNA default, and then any other value, in either sign, is
  reported. A Shader Info node with Use Own Light Groups whose own groups
  are the default group only is no longer reported: it lights the node
  exactly as gate 2a does. Genuine cases are still reported, with the
  material and the node named: named groups on a material, a node or a
  light, Use Default off, Ignore Default Shadows on. The warning names the
  groups, not bits. No group mapping is built (D26 stays for gate 2b), no
  warning is suppressed, no negative control is removed, and the `.blend`
  is not changed.
- *Tests.* Unit tests in `ShaderInfoParser`: the default group in both
  encodings (source `(0, 0, 0, 1)`, your build `(0, 0, 0, -2147483648)`)
  gives no warning; your run's scene (four lights and three materials in
  the default group) gives none; a named group with the default group
  still gives the warning, naming the group; each non-default setting
  alone, and named plus default together; bits alone (no named groups):
  the DNA default gives none, `-2147483648` and its unsigned form are
  reported; Use Own Light Groups in the default group gives none. Six fail
  without the fix. The stand-in scenes on Linux now store your build's
  bits, so the local suites run the case that failed on Windows, and
  `d25_fallbacks` also requires that the warning names neither the light
  `Sun` (default group) nor any bits. Reproduced here first: the gate 2a
  SDK gave exactly your failures in the four scenes run (plus the expected
  `sdk.fuzion_extension_current`, as its extension is older than the
  checkout); the rebuilt SDK gave none (322 passed, 0 failed).

**Group 2: `regression.previous_fuzion_identical.materials` (1 failure; a
harness gap, H10, fixed in commit `6d0a772`).** The one unexplained
difference was that `cov_ShaderNodeShaderToRGB_mesh.vert.glsl` is no longer
written.

- *Cause.* Armory writes one file per identical shader text: when a
  material's shader equals one already written, `assets.shader_equal`
  points the material at the existing file and `make_shader.write_shader`
  skips writing its own. Materials are exported in name order, so the
  newly translated `cov_ShaderNodeShaderInfo` comes before
  `cov_ShaderNodeShaderToRGB`. Their vertex shaders came out identical
  (both are lit-node materials), so Shader to RGB's data now names
  `cov_ShaderNodeShaderInfo_mesh.vert`, and its own file is not written.
- *Evidence from your run.* The check had already compared Shader to RGB's
  shader data and the texts behind both names (`shared_shader_names`):
  every field equal except that file name, and the old and new vertex
  shaders identical in content. That is why `cov_ShaderNodeShaderToRGB_data.json`
  was explained. Its fragment shader was identical file for file. Only the
  absent old file was left over. Local builds show the same behaviour for
  every pair of materials with identical shaders.
- *The fix.* An old shader file is explained only when all of these hold:
  its material's data differs only in that file's name and both texts are
  identical; the new name belongs to a material this SDK newly translates;
  and the old file is absent, not changed. Nothing else about Shader to RGB
  or any other existing material is accepted.
- *Tests.* `ShaderText.test_previous_sdk_materials_merged_shader_file`
  builds your run's file set and passes; it fails if the new name is
  another material's (for example Emission's identical shader), if the
  texts differ, if the old file is still written but changed, if another
  Shader to RGB file differs, if the old file is gone while the data still
  names it, or if any other context field changed. It fails without the
  fix.
- *Why Linux did not catch it.* On stock Blender the coverage scene's
  Shader Info node is a stand-in that neither SDK translates, so both
  exports were identical (352 files). Only Goo has the real node.

**The radiance map in that comparison** (`env_World.jpg`) differed in
Blender's JPEG comment only, which the check explains; its pixels are
identical.

**SDK.** The exporter changed (`engine/fuzion_armory/nodes/shader_info.py`),
so the retest builds a new SDK folder, `C:\Fuzion\FuzionSDK-si-2a-r2`.
`FuzionSDK-si-2a` stays as it is, with run 1 as the failure baseline. Still
no SDK patch: `sdk/` is unchanged since `35a7a07`. The previous SDK is still
`FuzionSDK-c20-0016`.

### 16.10 Results here after the fixes

Full local suites with the fixed exporter (an SDK built from `7094a92`)
and the test code at `6d0a772`, D21 on, headless Krom stand-in, world
probes off, the sources of `FuzionSDK-c20-0016` as the previous SDK:

| Blender | Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures |
|---|---:|---:|---:|---:|---:|---:|
| 4.4.0 | 3,577 | 0 | 146 | 72 | 7 | **0** |
| 4.5.17 | 3,574 | 0 | 149 | 72 | 7 | **0** |

Compared with the gate 2a runs of §16.4, check by check:

- **New:** the seven unit tests of §16.9 (six in `ShaderInfoParser`, one in
  `ShaderText`), all PASS.
- **One more skip:** `unit.C18Blender.test_against_blender` was skipped
  inside the suites because they were started with a Python that has no
  Blender module (an invocation detail here, not a code change). It was run
  separately under both Blender versions: PASS, and all 236 unit tests
  pass under each (9 and 12 skips, the documented ones).
- **Every other check has the same result as before**, including
  `no_fallback_warnings` (12 PASS), `d25_fallbacks` (2 PASS; now with the
  Windows bits stored in the stand-in scene, and requiring that the warning
  names neither the light `Sun` nor bits), every
  `regression.previous_fuzion_identical.*` (105 PASS) and `sdk.cmft_mode`.
- **No exported file changed:** every Fuzion export, all 131 scenes on each
  Blender version, is byte for byte the same before and after the fix
  (`output_hashes` of each scene's report). The fix changes the warnings
  only, never a shader or a scene file, so the Shader Info rendering
  results of Windows run 1 are expected to repeat.

What still only Windows can show: the corrected warning with Goo's own
node and named groups (here a stand-in), the `materials` comparison with
the real Shader Info node (here the stand-in is untranslated by both SDKs,
so H10 is exercised by its unit test only), and everything of §16.5.

### 16.11 The retest

`docs/phase3/WINDOWS_M2P2_SI_2A_R2.md`. Run on 15 December 2026 (R2,
§16.12): 0 failures on the Fuzion SDK, automated validation accepted.
**Correction to its step 5:** it said the lights in the Shader Info windows
change "every few seconds". They do not: in the automated run the probe
applies each state 3 frames after the previous one (`settle_frames: 3` in
each scene's `fuzion_states.json`), so each window shows all its states and
closes after about 1.5 seconds. It also said "large areas of pure white
would be wrong", which is wrong for the Cast Shadows half of the ground:
that half is white wherever it is lit. Run 1's procedure
(`WINDOWS_M2P2_SI_2A.md` step 5) had the same two errors. The viewing
procedure (§16.12) has the corrected descriptions.

### 16.12 Windows run 2 (R2, 15 December 2026): automated validation accepted; closure pending the manual Krom record

Your run with `FuzionSDK-si-2a-r2` (built from `94878f8`, patches 0001–0016
unchanged since `35a7a07`, extension with the D25 fix) and test code
`94878f8`, D21 on, `FuzionSDK-c20-0016` (built from `35a7a07`) as the
previous SDK. Archived in `test-results/goo-4.4.3-windows-si-2a-r2/`.

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures |
|---|---|---|---|---|---|---|
| 4,970 | 0 | 1 (documented atlas GLSL limit) | 109 | 127 | **0** | 0 |

**Your decisions:**

- **Accepted:** the Linux validation on Blender 4.4 and 4.5 (§16.10); the
  Windows R2 automated validation; the D25 exporter correction; the H10
  harness correction; all 105 previous-SDK comparisons; D21 (cmft OpenCL
  off in 367 of 367 exports; 2,508 of 2,508 radiance maps byte-identical in
  236 pairs); the Shader Info rendering comparisons.
- **All 15 run 1 failures: resolved.**
- **Pending:** the manual Krom observation record, and with it the formal
  closure of gate 2a. Gate 2b (D26) is not started until then; gate 2c,
  Shadow ID, D23 and D24 are outside the current authorisation.

**What R2 showed:**

- *The 15 checks of run 1.* `shaderinfo.<scene>.no_fallback_warnings`: 12
  of 12 PASS. `shaderinfo.info_fallback_{forward,deferred}.d25_fallbacks`:
  PASS, each of the four fallback materials warned, naming the material and
  the node, with shaders equal to its twin's. The legitimate warning for
  the light `Key` in the named group `Fuzion Rim` is still given.
  `regression.previous_fuzion_identical.materials`: PASS, 404 files
  identical, with H10's single allowance
  (`cov_ShaderNodeShaderToRGB_mesh.vert.glsl` → the identical
  `cov_ShaderNodeShaderInfo_mesh.vert.glsl`).
- *Your Goo Engine's light-group encoding, confirmed.* The step 3 record
  (archived with the user-profile part of the path replaced) shows
  `mask = 1 << (bit % SIZEOF_INT)` with `SIZEOF_INT = 32`. The stored bits
  were again `Key (1, 0, 0, -2147483648)` and `Sun (0, 0, 0, -2147483648)`,
  recorded as information only: the exporter decides from the named groups
  (§16.9). This is the encoding gate 2b's D26 must handle; D26 still
  assigns its own fixed bits (`SHADER_INFO_PLAN.md` §1.4, D26).
- *Shader Info rendering.* `parity.s2r.lit_s2r_info*`: 63 PASS, 1 INFO
  (`lit_s2r_infoenv_forward`, by design). Krom vs Goo, worst mean ΔE_OK:
  `info` 0.0404, `infospot` 0.0231, `infowindow` 0.0252, `infodim` 0.0258,
  `infomany` 0.0267, `inforig` 0.0525, forward and deferred alike.
  `shaderinfo.*`: 57 PASS. The Strength-2 world passed again (C21, lit-node
  path only).
- *Earlier milestones.* Toon, C18, C20, D13, D15, the identity checks and
  the SDK integrity checks all pass (`sdk.original_unchanged` 14,180 files;
  `sdk.previous_fuzion_unchanged` 15,430 files, git status clean;
  `sdk.fuzion_built_from_these_patches` 16 patches).
- *GPU.* Every run whose adapter was identified (39) used the NVIDIA
  GeForce RTX 5070 Laptop GPU.
- *Performance* (`perf.info_cost`, INFO; Shader Info toon vs Shader to RGB
  toon, mean frame time):

  | Lights | Forward | Deferred |
  |---|---|---|
  | 1 | +0.003 ms | −0.019 ms |
  | 4 | +0.103 ms | +0.082 ms |
  | 16 | +0.016 ms | −0.021 ms |

  Run 1 measured between −0.146 and +0.037 ms. In both runs the four
  outputs cost at most about 0.1 ms in these scenes.

**The outstanding manual record.** `krom-notes.txt` was not in the package,
so nothing records what the live Krom windows showed. It is not
reconstructed here from the captures. Part of the cause was my procedure:
the automated run shows each Shader Info window for about 1.5 seconds
(§16.11). `docs/phase3/WINDOWS_M2P2_SI_2A_KROM_VIEW.md` lets you view the
eight Shader Info scenes R2 already built, without rebuilding anything or
touching any result:

- each built game is copied from `C:\Fuzion\TestResults-si-2a-r2` into a
  new folder, `C:\Fuzion\KromView-si-2a-r2`;
- the copy gets an extra states file that holds each state for 300 frames
  (about 5 seconds);
- Krom from `FuzionSDK-si-2a-r2` runs the copy, from a working folder inside
  it, so `stderr.txt` and the probe's files land there;
- a fingerprint of the results folder and `make_fuzion_sdk.py --verify` on
  the SDK, before and after, show that nothing changed.

Tested here: the PowerShell blocks in PowerShell 7.4 against a mock folder
layout, and a real local build of `lit_s2r_info_forward` under the headless
stand-in for Krom with the extra states file (all five states recorded, 300
frames each, then the game quit by itself). Real Krom and Windows
PowerShell 5.1 were not available.

Gate 2a is formally closed when you have sent and accepted the notes. No
new SDK build and no full regression run are needed for this.

**Approved on 15 December 2026,** with the R2 records merged into `main` as
`5566599` (`55665998a49a6a18a6b43e464b6a6f9ab95c2eea`). Your conditions for
the viewing:

1. No compiled game inside the R2 results folder is modified.
2. Every modified copy stays inside the viewing folder.
3. No shader, lighting calculation or SDK code changes.
4. Any Krom runtime error or unexpected rendering is recorded.
5. Observed behaviour is kept apart from what the automated captures show.
6. The SDK and results preservation checks (procedure step 5) must pass.
7. Windows PowerShell 5.1 compatibility is not claimed until it is tested.

The hold is a number of frames (`$HoldFrames`, 300 by default); how long a
state stays on screen depends on Krom's frame rate. The notes template asks
for the PowerShell version and the rough seconds per state, so the record
shows both.

Status at that point: automated Windows validation **accepted**; manual
Krom visual inspection **pending**; formal gate 2a closure **pending**.
Both were completed on the same day (§16.13).

**SDK folders.** `FuzionSDK-si-2a` and run 1's results stay as the failure
baseline; `FuzionSDK-si-2a-r2` is the tested candidate. `FuzionSDK-c20-0016`,
`FuzionSDK-toon-0015`, `FuzionSDK-c18` and `FuzionSDK-m2` stay as validated
baselines. None was changed.

**Still tracked separately:** C13, C15, C16, C17, C19 (candidate), C21
(stock path unmeasured), C22, C23 (D23 and D24 pending), C24 (candidate),
C20's perspective-camera cases, H6. AV TEST's checks are deferred, not
waived. The GPL provenance review stays a release blocker, including the
independently rewritten Shader Info shader code (`docs/PROVENANCE.md`).

### 16.13 Gate 2a closed (15 December 2026)

You ran `WINDOWS_M2P2_SI_2A_KROM_VIEW.md` and sent the record
(`krom-notes-si-2a-r2.txt`, archived as written in
`test-results/goo-4.4.3-windows-si-2a-r2/`). Then you **formally accepted
and closed Shader Info gate 2a**.

**What the record says** (your observations of the live windows, PowerShell
7.7.1, 300-frame hold, about 6 seconds per state as observed):

- all eight scenes (`lit_s2r_info_forward`, `_info_deferred`,
  `_infospot_forward`, `_infowindow_forward`, `_infodim_forward`,
  `_infomany_forward`, `_inforig_forward`, `_infoenv_forward`) showed their
  geometry: spheres and a ground, one large grey sphere in `infomany`, the
  test rig in `inforig`;
- the lighting changed in every scene;
- every window closed normally, Krom exit code 0;
- no black screen, artefact or error;
- preservation: the R2 results fingerprint was unchanged before and after
  (48,702 files), `SDK copy intact: YES` for `FuzionSDK-si-2a-r2`, and no
  `stderr.txt`.

**What it does and does not add.** The record confirms that the built games
run in real Krom on your machine, show the scenes, step through the light
states and quit cleanly, and that the viewing changed nothing. Visual
parity with Goo rests on the automated comparisons of R2 (§16.12); the
notes do not describe the per-output detail (for example the Cast Shadows
half of the ground), and nothing here adds to them from the captures.
Windows PowerShell 5.1 remains untested.

**Gate 2a scope, closed:**

- Shader Info's Diffuse Shading, Cast Shadows, Half-lambert factor and
  Ambient Lighting outputs, with Goo's quirks, in forward and deferred
  projects and on the skinned rig, without an SDK patch;
- the D25 fallbacks and their warnings: Self Shadows gives no shadow, light
  groups are not applied, Shadow ID is not honoured in Cast Shadows. These
  stay **Not implemented** in the matrix and are never presented as parity.
  Each fallback and its warning is removed only when its own gate passes.

**References:** `FuzionSDK-si-2a-r2` built from `94878f8`; test code
`94878f8`; records merged into `main` as `5566599` and `e43cf80`. The
validated SDK folders stay as they are: `FuzionSDK-si-2a-r2` (gate 2a),
`FuzionSDK-c20-0016`, `FuzionSDK-toon-0015`, `FuzionSDK-c18`,
`FuzionSDK-m2`; `FuzionSDK-si-2a` stays as run 1's failure baseline.

**Next: gate 2b (D26, light groups in Shader Info), authorised.** Its plan
and acceptance criteria are written for your review before any code or SDK
change (`SHADER_INFO_PLAN.md` §14); it needs your approval and two decisions,
D27 (scope of the M3 material-groups warning) and D28 (when the D25
light-group fallback is removed), §14.8. Gate 2c, D23 and D24 stay on hold; C24
a candidate; C20's perspective-camera cases open; AV TEST's checks
deferred; the GPL provenance review a release blocker.

## 17. Part 2, step 5: Shader Info gate 2b (light groups; D26, D27, D28)

Built on 15 December 2026 under your gate 2b authorisation, kept separate
from gate 2a. **Status: ACCEPTED and CLOSED (15 December 2026)** after
Windows R2 and your manual Krom record (§17.11). Windows steps:
`WINDOWS_M2P2_SI_2B.md` (run 1), `WINDOWS_M2P2_SI_2B_R2.md` (R2).
The plan (`SHADER_INFO_PLAN.md` §14) was merged into `main` as `8e08ac2`;
what the build changes from it is in §14.9.

**No SDK patch.** The 16 patches are those of `FuzionSDK-c20-0016` and
`FuzionSDK-si-2a-r2` (`git diff 35a7a07 -- sdk` is empty). The Fuzion
extension and its run-time library changed, so the Windows run builds a new
SDK folder, `C:\Fuzion\FuzionSDK-si-2b`, and reads `FuzionSDK-si-2a-r2` as
its previous SDK. **`FuzionSDK-si-2a-r2` stays the accepted baseline** until
gate 2b is accepted; every validated SDK folder stays unchanged.

### 17.1 Your decisions (15 December 2026)

- **The gate 2b plan approved**, with §14.4 and §14.5 as its tests and
  acceptance criteria; the Windows procedure includes the manual Krom
  record within the run.
- **D26's canonical mapping approved:** names from exported lights only,
  sorted by Unicode code point, bits 0–126, the default group at bit 127,
  your build's bit formula, applied alike to lights, materials and nodes,
  the `.blend` never modified. Goo's rules for Shader Info (§14.1): no
  shared light group, no contribution; a shared light group without a
  shared shadow group, Diffuse Shading and Half-lambert only; both shared,
  gate 2a's formulas; Ambient Lighting unaffected; Use Own Light Groups
  gives the node its own sets. More than 127 names keep their warning and
  no parity is claimed. Cross-session numberings are recorded, never
  assumed; identical numberings make the check inconclusive (a failure),
  and the controlled permutations stay separate, mandatory evidence.
- **D27 approved:** warn, in every project including Goo-free ones, where a
  material's own BSDF lighting would differ from Goo because of groups,
  naming the material and the lights, separating excluded lighting from
  excluded shadows, marked Phase 3 M3, only where a difference is expected,
  without duplicates; informational only: no shader, scene data or
  material behaviour changes. Normal Goo-free projects get nothing new.
- **D28 approved:** the gate 2b commit removes the D25 light-group fallback
  and its warning; the Self Shadows warning stays until gate 2c and the
  Shadow ID warning until its step; no other warning is removed; light
  groups stay *Not implemented* in the matrix until gate 2b's Windows
  acceptance.
- **Compatibility:** gate 2a's shader code where every light passes a
  node's tests; every one of the 131 scenes of `FuzionSDK-si-2a-r2`
  identical with it except the documented `info_fallback_*` allowance;
  Goo-free exports stock-identical; BSDF lighting unchanged until M3; Toon
  and C20 unchanged; no unnecessary SDK patch. **If an SDK patch becomes
  necessary, I stop and ask first** (none was).

### 17.2 What changes for a project

- **Only projects with a Shader Info node change what they export.** In
  such a project, a Shader Info node follows Goo's light groups: its
  material's groups, or its own with Use Own Light Groups on.
  - A light that shares **no light group** with the node's light set gives
    it nothing: no Diffuse Shading, no Half-lambert, no Cast Shadows weight.
  - A light that shares a light group but **no shadow group** lights
    Diffuse Shading and the Half-lambert factor, and is **left out of both
    sums of Cast Shadows** (Goo's quirk: neither shadowed nor counted as
    lit there).
  - A light sharing both counts as in gate 2a. Ambient Lighting has no
    groups.
- **Bits are Fuzion's own numbering (D26).** The named groups of the
  exported lights, sorted by Unicode code point, take bits 0–126; the
  default group is bit 127; bit *b* is `1 << (b % 32)` in word `b // 32`.
  Lights outside the default-only set carry four signed 32-bit words,
  `fz_groups_0` … `fz_groups_3`, in their scene data (JSON numbers, ArmPack
  `int32`), only in projects with a Shader Info node. The same file
  therefore always exports the same bits, whatever order Goo numbered the
  groups in during the session.
- **Shaders.** A node whose groups admit every exported light keeps gate
  2a's `fz_shader_info` call, byte for byte. A node that leaves a light
  out calls `fz_shader_info_g`, with its light and shadow sets as
  constants; the export log names which lights give it no light and which
  no shadow weight.
- **Warnings and notes:**
  - **Stale stored bits (D26):** where the bits Goo stored for a light and
    a material or node disagree with their named groups, the export warns
    once, naming them and the group, and says this usually means the bits
    were not re-synced yet (Goo numbers groups differently in each
    session), not a wrong setup. Fuzion uses the named groups, which is
    what Goo renders.
  - **More than 127 names (D26):** Goo's rule applied to the sorted order,
    with a warning naming the names affected; no parity claimed (new
    matrix row).
  - **D27 (M3):** one warning per material and scene where the material's
    BSDFs would be lit differently from Goo: "excluded lighting" (lights it
    shares no light group with: Goo does not light it with them, Fuzion
    does) and "excluded shadows" (shadow-casting lights it shares a light
    group but no shadow group with: Goo lights it without their shadows,
    Fuzion draws them). In every project, Goo-free ones included; nothing
    exported changes.
  - **D28:** the D25 light-group warning is gone. Self Shadows and Shadow
    ID keep theirs.
- **Projects without groups or without Shader Info** export exactly as on
  `FuzionSDK-si-2a-r2` (the previous-SDK comparisons), and Goo-free
  projects exactly as stock (the identity corpus).
- **Run time:** `fuzion.Lights` uploads each light's group words as eight
  exact 16-bit halves (`_fzSunGroups`, `_fzPointGroups`, `_fzLightGroups`),
  linked only by shaders that declare them.

### 17.3 How it is built

- `engine/fuzion_armory/groups.py` (new): the canonical mapping, the sets
  of lights, materials and nodes, the stale-bits and more-than-127
  warnings, and D27's warning.
- `engine/fuzion_armory/glsl/fz_groups.glsl` (new): `fz_in_groups`, the
  share test on two `ivec4` constants and a light's eight halves.
- `lighting.py`: `fz_shader_info_g`, gate 2a's loop with the two group
  tests; `fz_shader_info` itself is unchanged (fixture
  `fz_shader_info_si2a.json`).
- `nodes/shader_info.py`: the grouped call where a light is left out, the
  notes, the D25 light-group fallback removed (D28).
- `lights.py` (`group_values`) and `hooks.py`: the group words in the light
  data of Shader Info projects; D27 per scene; the D26 project warnings and
  the log of the stored bits read, once per project. D27 counts the
  Diffuse BSDF under both of its type names (C7).
- `engine/Sources/fuzion/Lights.hx`: the three group uniforms.

### 17.4 Tests

| Scene | Contents | Checks |
|---|---|---|
| `lit_s2r_infogroups_*` (forward JSON, deferred binary) | Five shadowed lights (Sun, GrpPoint, GrpPoint2, GrpSpot; GrpLost in no group at all) and seven columns of cases: default groups; a named group only; Use Default off with two names; Ignore Shadows on one group; Ignore Default Group Shadows; Use Own Light Groups with a different light and shadow subset; a material group name no light has. Each column: a Diffuse Shading, a Half-lambert and a Cast Shadows sphere over a Cast Shadows strip. 78 filler names on the Sun put the tested names on bit 31 (word 0's sign bit), in word 1 and in word 2's high half; the default group is bit 127. States: a point moved, the sun turned, then each light recoloured on its own | `parity.s2r.*` (GLSL, Krom and Goo vs the analytic reference; Krom vs Goo), `every_light_visible`; `infogroups.<scene>.reference_sets_match_expected`, `.exported_bits`, `.generated_sets`, `.properties_unchanged`, `.stale_bits_warning`, `.contribution` (each solo light changes the Diffuse Shading spheres that take it, at least 20 % of their pixels, and changes nothing a node leaves it out of, nor a Cast Shadows surface that takes it without its shadows, at most 1 %), `.goo_session_sets` (Goo's own stored bits share as the exported ones do); `shaderinfo.*.negative_controls` |
| `info_session_b`, `info_session_c` (export only) | The forward scene exported in two more sessions; here with other stand-in numberings (seeded shuffles, both encodings) and, in `_c`, stale stored bits on one material | `infogroups.sessions.identical_exports` (every compiled file byte for byte as the forward scene's), `infogroups.sessions.numberings_differ` (each session's numbering recorded; identical numberings fail as INCONCLUSIVE), `.stale_bits_warning` (warned exactly for the stale material) |
| `groups_s2r_*` (export only) | A Goo-node project: Shader to RGB materials with material groups (one excluded from a light, one taking it without shadows, one admitting every light) | `groups.<scene>.m3_warnings` (one D27 warning per affected material, the right lights in each part, none for the third), previous-SDK identity |
| `identity_groups_*` (export only, Goo-free) | Named groups on lights and BSDF materials, no Goo node | stock-identical exports; `groups.<scene>.m3_warnings` |
| `info_fallback_*` (existing) | The D25 fallback scene | `d25_fallbacks`: the light-group warning gone (D28), Self Shadows and Shadow ID still warned; previous-SDK identity with the `fz_groups_*` allowance |
| `perf_info_{1,4,16}_{forward,deferred}_groups` | `perf_info_*`'s Shader Info scene with every other light in a named group taken without shadows | `perf.info_groups_cost` (information) |

- **Negative controls** (`shaderinfo.<scene>.negative_controls`; each must
  be rejected wherever it changes the image): groups ignored; the light set
  used for shadows; lights outside the shadow set kept in Cast Shadows'
  sums; the material's set for a node with its own groups; Ignore Shadows
  ignored; Ignore Default Group Shadows ignored; the sign bit dropped; the
  upper words dropped. `shaderinfo.negative_controls_cover_every_rule`
  requires each to change a state of the gating scenes.
- **Previous SDK:** 135 comparisons, the 131 scenes of
  `FuzionSDK-si-2a-r2` and the 4 new export-only scenes; the one
  allowance is `info_fallback_*`'s scene file differing only by the added
  `fz_groups_*` fields (`group_fields_only`; its unit test has one positive
  and seven negative cases).
- **`no_fallback_warnings`** now matches the D25 texts only (Self Shadows,
  Shadow ID, and the removed light-group text, which must not come back),
  so D27's M3 warning cannot be mistaken for one.
- **Unit tests:** `LightGroups` (12: canonical order by code point; your
  build's encoding; meet and halves; light and owner sets; more than 127
  names; excluded lights; one canonical result for all twelve numberings
  of three names in both encodings; stale bits warned with the cause, and
  only where both bit properties exist; JSON and ArmPack round trips of
  signed words; the M3 warning's wording; `fz_in_groups` on a real OpenGL
  4.5 GPU at every word and half-word boundary, with a mutation that must
  be caught), `ShaderInfoParser` (grouped call, sets, own groups, stored
  bits never used for shading, Ambient ignoring groups),
  `ShaderInfoLibrary` (`fz_shader_info` unchanged for every light mode;
  `fz_shader_info_g` in every mode), `ShaderInfoChecks` (phase lists,
  `group_fields_only`, the frame-time report).

### 17.5 Results here (Linux, no GPU)

Full local suites with a local SDK built from the gate 2b extension
(`67b9536`) and the test code of `2d4a84e`, D21 on, headless Krom
stand-in, world probes off, the sources of `FuzionSDK-si-2a-r2` as the
previous SDK:

| Blender | Passed | Failed | Skipped | Expected stock failures | Info | Fuzion failures |
|---|---:|---:|---:|---:|---:|---:|
| 4.4.0 | 3,894 | 0 | 152 | 73 | 7 | **0** |
| 4.5.17 | 3,891 | 0 | 155 | 73 | 7 | **0** |

Compared with the gate 2a R2 runs of §16.10, check by check (the same on
both versions):

- **Added: 333 checks**, 326 PASS, 6 SKIP and 1 XFAIL. The skips are
  `krom_vs_analytic`, `krom_vs_goo` and `goo_session_sets` of the two group
  scenes (no Krom or Goo Engine here); the expected failure is stock
  defect C10 on the new forward scene's JSON data
  (`c10.loader.stock.scenes.lit_s2r_infogroups_forward`).
- **No check changed status.**
- **Removed: 9 unit tests**, those of the D25 light-group fallback (run 1's
  fix, `7094a92`), because D28 removed the fallback they tested. Two of
  them guarded run 1's failure and are ported to gate 2b's rules (below).
- **Key results:**
  - `regression.previous_fuzion_identical.*`: **135 of 135 PASS**, the
    only allowance used being `info_fallback_*`'s `fz_groups_*` fields;
    `regression.identical_output.*`: 145 of 145 PASS (stock identity).
  - `parity.s2r.lit_s2r_infogroups_{forward,deferred}.glsl_vs_analytic`
    and `.every_light_visible` PASS; `negative_controls` PASS (80
    comparisons each, every one rejected) and
    `negative_controls_cover_every_rule` PASS.
  - `infogroups.*`: `reference_sets_match_expected`, `exported_bits`,
    `properties_unchanged` and `stale_bits_warning` PASS in all four group
    scenes; `generated_sets` (21 of 21 nodes) and `contribution` (sources
    analytic and GLSL) PASS forward and deferred.
  - `infogroups.sessions.identical_exports` PASS (109 compiled files byte
    for byte) and `numberings_differ` PASS: 3 different numberings among 3
    export sessions. **Here these are the stand-in's numberings**, set by
    the test (§17.4); Goo's own session numberings are recorded only in the
    Windows run.
  - `groups.*.m3_warnings` PASS in all four D27 scenes;
    `shaderinfo.info_fallback_*.d25_fallbacks` and every
    `no_fallback_warnings` PASS.
  - `sdk.cmft_mode` PASS (OpenCL off in all 425 exports);
    `regression.radiance_maps_reproducible` skipped, as in every local run
    (world probes off here, so no radiance maps).
  - The SDK checks PASS, `sdk.previous_fuzion_unchanged` included.
- `unit.C18Blender` (skipped inside the suites, which start from a Python
  without a Blender module) PASS when run separately with Blender 4.4.0
  and 4.5.17.

**After the suites** (test code only, `tools/`; nothing exported changes):

- Two unit tests ported from the removed ones:
  `ShaderInfoParser.test_windows_run_1_scene_keeps_gate_2a_without_messages`
  (run 1's scenes: every owner and light in the default group, stored as
  `(0, 0, 0, -2147483648)`, `(0, 0, 0, 2147483648)` or stale `(2, 0, 0, 1)`:
  gate 2a's call, no warning, no note) and
  `test_fallback_scene_named_group_light` (the "Fuzion Rim" light: the
  grouped call and one note naming it, no warning). The whole unit module:
  256 tests OK.
- The pass text of `shaderinfo.*.fuzion_translates` named only
  `fz_shader_info` although it counts both calls; it now says "fz_shader_info
  or fz_shader_info_g". Confirmed by a rerun of `lit_s2r_infogroups_forward`
  (312 passed, 0 failed).
- The Windows run will therefore show two more unit tests than these
  tables.

### 17.6 What only the Windows run can verify

- Krom vs Goo and Goo vs the analytic reference for the group scenes, and
  the contribution check on Krom's and Goo's images.
- Goo's own named-group properties and its own sync: its stored bits at
  render time (`goo_session_sets`), its session numberings (two export
  sessions and the render sessions), and that its handlers leave the group
  properties as they were during the export.
- Direct3D's translation of the integer group test (`ivec4 &`); if it
  fails, I propose a float-only test before using it (§14.7).
- Frame times on the RTX 5070 Laptop GPU.
- Your manual Krom record of the group scenes, within the run (step 6 of
  the procedure).

### 17.7 Licensing

`groups.py`, `fz_in_groups`, `fz_shader_info_g` and the `Lights.hx`
additions are independent rewrites, not clean-room work: their author read
Goo's GPL light-group script and shaders to learn the rules. No code is
copied, and Fuzion numbers the groups its own way. The group test ships in
games whose Shader Info materials have groups that leave a light out and
is flagged for the legal review (`docs/PROVENANCE.md`). **The GPL
provenance review stays a release blocker.**

### 17.8 Still tracked separately

Gate 2c (Self Shadows) and Shadow ID (step 4, D12) are not authorised; M3
(light groups on BSDF lighting) is warned by D27. C13, C15, C16, C17, the
candidate C19, C20's perspective-camera cases, the candidates C21, C22 and
C24, C23 (D23 and D24 pending), H6; AV TEST's checks (deferred, not
waived); the GPL provenance review (release blocker).

### 17.9 Windows run 1 (15 December 2026): 3 failures, all in the test code; not accepted

Your first Windows run (`C:\Fuzion\TestResults-si-2b`, `FuzionSDK-si-2b`
built from `main` at `c341804`, previous SDK `FuzionSDK-si-2a-r2`, D21 on):
**5,354 passed, 3 failed, 1 skipped, 110 expected stock failures, 136
informational**, exit code 1. The summary and your diagnosis are recorded in
`test-results/goo-4.4.3-windows-si-2b/README.md`; the run's files stay on
your machine as the diagnostic evidence (not sent here).

- **`runtime.fuzion.lit_s2r_infogroups_{forward,deferred}.state_solo_grplost`.**
  The state that recolours `GrpLost` left Krom's picture unchanged (0.000 %
  of pixels), and the state check required every state to change it.
  `GrpLost` shares a light group with no Shader Info node (it is in no
  group), so by Goo's rule 1 it lights no output and its shadow counts in
  none, and nothing else in the scene is lit: unchanged is correct. The
  per-pixel `infogroups.<scene>.contribution` checks passed in both paths
  with all four sources (analytic, GLSL, Goo, Krom). Cause: a wrong
  expectation in the test scene.
- **`infogroups.sessions.identical_exports`.** Sessions B and C differed
  from the forward scene only in the world's env map
  `env_S2R_World.jpg`, and only in Blender's comment fields (B:
  `Blender:Date`, `Blender:File`; C: also `Blender:RenderTime` and the two
  Cycles render-time fields), with the image data equal, as your own
  `envmap_metadata_only()` run showed. Blender stamps that JPEG with the
  `.blend` it rendered from and the time; every session exports its own
  `.blend`, so with world probes on this byte comparison could never pass
  (local runs switch probes off). Reproduced here: with probes on, the
  three sessions' JPEGs had equal image data and differed in the same kind
  of fields. Cause: the check compared a stamped file byte for byte.

**Fix: `f3c9c1c`, test code only** (`tools/`; nothing under `engine/` or
`sdk/` changed since `c341804`):

- The infogroups scene declares the solo state of every light that no
  case's light set contains as "same image as authored", with its reason;
  the set is derived from `INFO_GROUP_EXPECTED` (today exactly
  `GrpLost`). The check then **fails if the picture changes**, so it is a
  Krom-side negative control for Goo's rule 1; every other state keeps the
  default "must change". The existing `same_as_authored` mechanism (C20's
  open views) takes the scene's reason text.
- `infogroups.sessions.identical_exports` applies the existing
  `envmap_metadata_only()` rule to the world's env map JPEG only: the
  image data (all but its comment segments) byte for byte, and only
  Blender's per-run stamp fields (`VOLATILE_STAMP`: file name, date, host
  name, render times and memory figures) may differ. Radiance maps, including JPEG mips, get
  no allowance (D21), and every other compiled file stays byte for byte.
  The pass text names the allowed fields per session.
- Unit tests: `EnvmapMetadata.test_session_exports_allow_only_stamp_fields`
  (session B's and C's fields accepted; rejected: other image data,
  another comment field, a radiance map differing in comments only, a
  shader, a file on one side only, a missing file);
  `ShaderInfoChecks.test_infogroups_solo_states_and_the_unseen_light` (only
  `GrpLost` declared, every other solo state must change, and the set is
  derived: dropping the Sun from every case would declare it too);
  `test_state_image_verdict` (a scene's own reason; a changed picture
  still fails).

**SDK:** `FuzionSDK-si-2b` is reused for the retest, not rebuilt. Its
patches, extension and run-time library are those of `c341804`, which is
what the fix's tree still holds (`git diff c341804 -- engine sdk` is
empty), and the run checks it again (`sdk.fuzion_extension_current`,
`sdk.fuzion_built_from_these_patches`). Retest steps:
`WINDOWS_M2P2_SI_2B_R2.md` (new results folder
`C:\Fuzion\TestResults-si-2b-r2`, viewing folder
`C:\Fuzion\KromView-si-2b-r2`, package `C:\Fuzion\si-2b-r2-validation.zip`;
run 1's folders untouched).

### 17.10 Results here after the fix

Full suites on `f3c9c1c`'s test code with the local gate 2b SDK (built
from `c341804`'s `engine/` and `sdk/`, which the fix does not change), D21
on, world probes off (kraffiti does not run here), stand-ins for Krom's
tools:

| Blender | Passed | Failed | Skipped | Expected stock failures | Informational | Fuzion failures |
|---|---:|---:|---:|---:|---:|---:|
| 4.4.0 | 3,898 | 0 | 152 | 73 | 7 | **0** |
| 4.5.17 | 3,895 | 0 | 155 | 73 | 7 | **0** |

- Against the suites before the fix (§17.5), on both versions: 4 checks
  added, none removed, **none changed status**. The 4 added are unit tests:
  the two ported in `ed6c722` (which the §17.5 runs predate) and the two
  new ones above.
- `regression.previous_fuzion_identical.*` 135/135, identity corpus
  145/145, `sdk.cmft_mode` passes; `regression.radiance_maps_reproducible`
  skips here as before (no radiance maps with world probes off).
- `infogroups.sessions.identical_exports` passes (109 files byte for
  byte); with world probes off there is no env map JPEG here, so the new
  allowance is exercised by its unit test and by the probes-on
  reproduction above, and on Windows by R2.
  `infogroups.sessions.numberings_differ` passes with the 3 numberings
  the test sets up.
- The `state_solo_grplost` image comparison needs Krom captures, so it runs
  only on Windows; here the headless state checks pass as before.
- `unit.C18Blender` (skipped in the suites' Python) passes with Blender 4.4
  and 4.5.

Gate 2b stays open until a Windows run reports 0 Fuzion failures and you
have reviewed it with your manual Krom record. Gate 2c, D23 and D24 stay on
hold; no SDK patch was needed or made.

### 17.11 Windows R2 (15 December 2026): accepted; gate 2b CLOSED

You ran `WINDOWS_M2P2_SI_2B_R2.md` (results `C:\Fuzion\TestResults-si-2b-r2`,
Krom viewing copies `C:\Fuzion\KromView-si-2b-r2`, package
`si-2b-r2-validation.zip`), reviewed the package and **formally accepted
and closed Shader Info gate 2b**. Archive, unchanged reports and evidence:
`test-results/goo-4.4.3-windows-si-2b-r2/` (README there).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Unexpected stock failures | Exit code |
|---|---|---|---|---|---|---|---|
| 5,359 | 0 | 1 (documented atlas GLSL limit) | 110 | 136 | **0** | 0 | 0 |

**References:**

- **SDK:** `FuzionSDK-si-2b`, built for run 1 from `c341804`
  (`c34180451758c8ba6effe52ec1536d7683a3b8fb`), reused unchanged;
  16 patches, unchanged since `35a7a07`.
- **Test code:** `97a69e5` (`97a69e5c01a89a46102ca1242afb3da4840710ac`),
  with the run 1 fix `f3c9c1c`.
- **Previous SDK:** `FuzionSDK-si-2a-r2`, only read.
- **Goo Engine:** 4.4.3. **GPU:** NVIDIA GeForce RTX 5070 Laptop GPU
  (46 runs identified, all on it).
- **D21:** OpenCL off in all 425 exports; 2,992 of 2,992 radiance maps
  byte-identical in 280 export pairs. This covers the CPU path only.

**Accepted (your review, confirmed against `results.json`):**

- **Run 1's failures:** both `state_solo_grplost` checks pass ("0.000 %
  of pixels changed: the same image as authored, as expected").
  `infogroups.sessions.identical_exports` passes: 122 files byte for byte,
  and the world's env map JPEG differs only in Blender's stamp fields
  (session B: Date and File; C: also the render times).
- **D26, light groups in Shader Info:**
  - `parity.s2r.lit_s2r_infogroups_*`: 12 of 12 PASS, forward (JSON) and
    deferred (binary), 8 states each. Krom vs Goo: worst mean ΔE_OK
    0.6791, worst 0.8358 % of pixels over threshold (limits 1.0 and 1 %).
    Goo vs the analytic reference: worst mean 0.0017.
  - `contribution`: PASS with all four sources (analytic, GLSL, Goo,
    Krom).
  - `goo_session_sets`: PASS. The bits Goo used for its own renders give
    the canonical sets for 25 owners and 5 lights.
  - `numberings_differ`: PASS. Goo itself stored 3 different numberings in
    the 3 export sessions (`g031`/`g040`/`g080` at 31/5/17, 23/54/31,
    5/26/72), so exports are shown independent of **real** Goo numberings.
    The controlled permutations of the unit test stay separate evidence.
  - `stale_bits_warning` and `properties_unchanged`: PASS in all four
    group scenes. The stored bits agree with the names, and the `.blend`
    files are unchanged.
  - Negative controls: 160 per scene, every one rejected; every rule is
    covered.
- **D27:** 2 warnings per scene in all four D27 scenes, naming excluded
  lighting and excluded shadows separately. The Goo-free
  `identity_groups_*` exports are still stock-identical.
- **D28:** the light-group materials of `info_fallback_*` get no fallback
  warning. Self Shadows and Shadow ID are still warned.
- **Compatibility:** 135 of 135 previous-SDK comparisons; 145 of 145
  stock identity; SDK integrity (original 14,180 files, previous SDK
  15,432 files, the copy intact).
- **`perf.info_groups_cost`** (INFO): +0.004 / +0.002 ms with 1 light,
  +0.112 / −0.020 ms with 4, +0.186 / +0.170 ms with 16 (forward /
  deferred, mean), against Shader Info without light groups.

**Manual Krom record** (`krom-notes-si-2b-r2.txt`, made in step 6 of the
same procedure, archived as written with LF line endings):

- PowerShell 7.7.1, 300-frame hold, about 8 seconds per state;
- `lit_s2r_infogroups_forward` and `_deferred` showed seven lighting-group
  columns, and `lit_s2r_info_forward` spheres and a ground lit by several
  lights;
- the lighting changed as expected;
- each window closed by itself, with exit code 0;
- no black screen, artefact or error;
- the results folder's fingerprint was unchanged (56,825 files),
  `SDK copy intact: YES`, and no `stderr.txt` was found.

**Two things found in the package while archiving it:**

- **The smallest margin.** In the light-group scenes, Krom vs Goo reaches
  0.8358 % of pixels over threshold against a 1 % limit (`sun_turned`).
  - The differing pixels are mostly on sphere edges, strongest in the
    first column.
  - The generated shaders give the same numbers against the analytic
    reference, in R2 (0.6687, 0.8365 %) and in the local runs (0.6686,
    0.8365 %). So Krom draws what Armory's generated shaders compute, and
    the remaining difference is between those shaders and Goo.
  - It passes; nothing was changed, and it was not investigated further.
- **H11 (new, open): Goo Engine's light-group script overflows Python's
  recursion limit in the export processes.**
  - **What:** the ten export logs show Goo's own `goo_engine_light_groups.py`
    handler failing with `RecursionError`, then `MemoryError` and `lost
    sys.stderr`. In the `identity_groups` logs, Armory's own handler fails
    too.
  - **When:** not established from the logs (§17.12 corrects the closure's
    "while the harness builds the group scenes").
  - **Effect:** none found. Afterwards the stored bits agree with the
    names, and Goo's render bits give the canonical sets.
  - **Lost messages:** some error messages are lost entirely (§17.12), so
    a clean log is not proof that no Python error occurred.
  - **Not investigated** under this documentation-only closure. Details:
    the archive README, the matrix's B table and §17.12.

**Gate 2b scope, closed:**

- **Implemented and Windows-validated:**
  - light groups in Shader Info: the material's groups or the node's own,
    rules 1 to 6 of `SHADER_INFO_PLAN.md` §14.1, in forward and deferred
    projects;
  - D26's canonical numbering;
  - the stale-bits warning;
  - the D27 warnings.
- **Removed:** the D25 light-group fallback (D28).
- **Still *Not implemented*:**
  - a material's own BSDF light-group masking (Phase 3 M3);
  - Self Shadows (gate 2c, not authorised);
  - Shadow ID (step 4).

  Each keeps its warning.

**Baselines:**

- `FuzionSDK-si-2b` is now the accepted gate 2b baseline for later work.
- `FuzionSDK-si-2a-r2` (gate 2a), `FuzionSDK-c20-0016`,
  `FuzionSDK-toon-0015`, `FuzionSDK-c18` and `FuzionSDK-m2` stay as they
  are.
- `FuzionSDK-si-2a` stays gate 2a run 1's failure baseline.
- Gate 2b run 1's results stay as its diagnostic evidence.

**Still open and tracked separately:**

- gate 2c (not authorised);
- D23 and D24 (pending);
- C13, C15, C16, C17, C19, C21, C22, C23 and C24, and C20's
  perspective-camera cases;
- H6 and H11;
- AV TEST's checks (deferred, not waived);
- the GPL provenance review: a release blocker, now including gate 2b's
  light-group code.

### 17.12 Closure merge and H11 (16 December 2026)

**Merge:** you approved merging the closure commit `a61556d`; your pull
request 22 had already merged it, so `main` is `6413591` with no further
merge commit. It changed no file under `engine/`, `sdk/` or `tools/`, and
no earlier test archive.

**Your decisions:**

- **Gate 2b stays accepted and closed.** No exported or rendered result has
  been shown to be wrong.
- **The margin is a regression reference.** Krom vs Goo in the light-group
  scenes reached 0.8358 % of pixels over threshold (limit 1 %). It stays
  recorded; the tolerance is not to be changed for future results without
  your review, and no shader correction is authorised.
- **H11 is open, with a diagnostic investigation as priority.** The
  absence of `stderr.txt` must not be read as proof that no Python
  exception occurred. Only a diagnostic proposal was authorised; no
  engine, SDK or harness fix.

**Corrections to the closure's H11 notes** (in this section, §17.11, the
archive README and the matrix), found while preparing the proposal:

- **When it happens is not established.** The closure said "while the
  harness builds the group scenes, before the export". The log's line
  order is not the order of events: the harness's own prints are buffered
  and appear in one block, after errors and export output.
- **Armory's handler fails too.** In each `identity_groups` log, Armory's
  `on_depsgraph_update_post` (`depsgraph_update_post[1]`) fails 4 times,
  with no traceback.
- **Lost messages:** `lost sys.stderr` is not permanent; full tracebacks
  follow it in the infogroups logs. But in each `identity_groups` log, 4
  error headers have nothing after them. The closure only said later
  errors "might not be printed".
- **Counts:** the closure gave 9, 4 and 2 errors per log, which counted
  only `RecursionError`s. The handler errors are 16, 10 and 2.

**Leading hypothesis (from source reading; unconfirmed):** Goo's handler
rewrites the light-group bits of every material and light on every
Material or Light update, which tags them for update. Armory's handler
then calls `bpy.context.evaluated_depsgraph_get()` inside the same
callbacks, which evaluates the tagged datablocks and runs the callbacks
again. Neither handler loops on its own. If this is right, H11 is not
specific to the harness: it would occur in any Goo Engine session with the
Armory add-on enabled, including projects without light groups and
interactive edits.

**Proposal:** `H11_DIAGNOSTIC_PLAN.md`, for review. It proposes:

- a read-only scan of your existing Windows logs (S0);
- a local reproduction with a behavioural stand-in for Goo's handler and
  Armory's real handler (S1);
- a confirmation with your Goo Engine in an isolated profile (S2);
- an optional interactive check (S3);
- a log check designed but not built (S4).

Fix options are listed for a later decision, D29. Nothing was run, and no
file under `engine/`, `sdk/` or `tools/` changed.

### 17.13 H11 diagnostics: S0 (local part) and S1 (16 December 2026)

**Your decision:** merge `37dc3e6` and run diagnostic steps S0–S4, with
no fix. D29 (the fix) is not authorised; S2 waits for your review of S1;
S3 is optional; S4 is a design only. H11 stays open, and is not moved to
the stock-defect list (C25) until the evidence shows it occurs without
the harness.

**Merge:** `main` is `7a476ab`, a merge of `37dc3e6`. Its tree equals
`37dc3e6`'s. It changed the five intended documentation files and no
file under `engine/`, `sdk/` or `tools/`; the only test archive file it
changed is the gate 2b R2 README's corrected H11 note.

**Results:** `H11_RESULTS.md`. Evidence is marked Confirmed, Refuted or
Inconclusive, with the cause kept apart from its effects.

- **S0 here:** the only Goo Engine logs available here are the 10 gate 2b
  R2 export logs. All 92 handler errors in them are H11; none is
  unknown. Whether stock and group-free phases, Goo renders and gate 2a
  show it needs your results folders (Windows S0).
- **S1, on stock Blender 4.4.0 and 4.5.17, with a stand-in for Goo's
  handler (written from its behaviour, not its code) and Armory's real
  handler:**
  - **Confirmed (stand-in):** the two handlers re-enter each other to
    Python's recursion limit (332 levels) on any Material or Light edit.
    Neither loops alone. With Armory's handler first, or with a handler
    that writes only on change, or with Armory reading the depsgraph
    Blender passes, there is no loop.
  - **Refuted as a remedy:** a re-entry guard on Armory's handler stops
    the loop but leaves Armory's cache flags set on edited data.
  - **Effects (stand-in):** the innermost failed write is left half done
    (a value cleared and not set); Armory's cache flag can stay set on
    the edited data; the `MemoryError` is a relabelled recursion failure;
    `lost sys.stderr` is one failed print, and later errors print in
    full; some failures print only a header and are invisible inside the
    process.
  - **Inconclusive:** the same with Goo's real handler, and whether it
    happens outside the harness (it needs no harness code, no light
    groups and no Fuzion code in S1). S2 and Windows S0 settle these.
- **Effect on accepted results:** none found. Fuzion's exports read group
  names, not stored bits (D26), and every harness build uses new folders,
  so no stale cache can have been used.
- **S4 (design only):** a log check, `logs.python_errors`, that would
  report H11 as INFO and fail on any other Python error, with exact
  allowlist signatures (H6 is needed on Linux). Tried on the 10 Windows
  logs and the 850 logs of the last Linux suites; not added to the test
  suite.
- **D29 options:** listed in `H11_RESULTS.md` §7, with the leaning to be
  settled after S2.

**Windows procedure:** `WINDOWS_H11_DIAG.md`. S0 is read only and can run
now. S2 runs your Goo Engine in `C:\Fuzion\H11Diag` with a separate
profile, the SDKs read only and fingerprinted, only after your review of
S1.

**Tools (diagnostic only, not part of the test suite):**
`tools/investigations/h11_handler_loop.py` and
`tools/investigations/h11_log_scan.py`. No file under `engine/`, `sdk/`,
`tools/tests/` or `tools/baseline/` changed, and no SDK was rebuilt.

### 17.14 H11: S1 accepted, Windows S0 and S2 authorised (16 December 2026)

**Merge:** you approved merging `3e5752f`, so `main` is `4b5e959`. Its
tree equals `3e5752f`'s. It changed the eight intended files: six
documents, plus `h11_handler_loop.py` and `h11_log_scan.py` under
`tools/investigations/`. No file under `engine/`, `sdk/`, `tools/tests/`,
`tools/baseline/` or any test archive changed. `engine/` and `sdk/` are
still identical to `c341804`, from which `FuzionSDK-si-2b` was built.

**Your decisions:**

- **S1:** accepted for the stand-in only. It does not show that Goo
  Engine 4.4.3's own handler behaves the same way.
- **S0:** accepted as partial. Your results folders are needed for the
  open questions.
- **Windows S0 and S2:** authorised, one step at a time, with PowerShell
  7.7.1, in `C:\Fuzion\H11Diag`.
- **S3:** optional. **S4:** design only.
- **D29:** not authorised. After S2, a decision document compares the
  remedies.
- **H11** stays open and is not moved to C25 without evidence.

**S2 safeguards** (in the diagnostic tool only, before S2 runs):

- **Memory cap on Windows:** each case's process goes into a Job Object.
  It caps committed memory at 8 GB, ends the process at the time limit
  and suppresses Windows' crash dialog. Peak memory is recorded.
- **Temporary files:** Blender's temporary files and crash log go into
  the case's folder.
- **Stopping:** the run stops after the first case that crashes, times
  out, nears the cap, cannot run, or changes the SDK. The SDK is now
  fingerprinted after every case.
- **New cases:** G0, Armory's handler alone on Goo Engine (your
  question 2).
- **Order:** the tool records the order Armory's registration gives (your
  question 3).
- **Provenance:** each summary records the tool's commit and SHA-256, and
  the package gets a manifest.

**Checks here:**

- **S1 rerun:** with the new runner, both Blender versions gave the same
  results as before, case for case (peak 238–263 MB).
- **Stop rules:** each was triggered once: time limit, memory cap, a case
  that cannot run, and a crash with its crash log kept.
- **Not testable here:** the Job Object code cannot run on Linux; only
  its data layout was checked. The procedure's first S2 step (§3.2 of
  `WINDOWS_H11_DIAG.md`) runs two cases to show it works on your
  machine.
- **Mock run:** the procedure's PowerShell blocks ran with PowerShell 7.4
  against the mock layout. Without Goo, every Goo case stopped there
  with its message, as intended.

### 17.15 H11: Windows S0 and S2 reviewed; C25 proposed; new F3 (16 December 2026)

**Merge:** you merged `88f1b7e` through PR #23, so `main` is `a2bd28f`.
Its tree equals `88f1b7e`'s.

**Your package:**

- `h11-diag-sanitized.zip` and your own review. The package is archived
  unchanged in `test-results/h11-s2-windows/`.
- The manifest's tool hashes equal the committed tools with CRLF line
  ends, so the run used them unmodified.

**My review** (`H11_RESULTS.md` §10):

- **Confirmed with Goo Engine 4.4.3's real handler, under both SDKs:**
  - the loop (332 levels);
  - neither handler alone loops;
  - Armory's first, no loop;
  - it happens outside the harness, in a scene without light groups, in
    the natural order;
  - one owner's stored bits zeroed until a render;
  - Armory's cache flags left set, or all reset, by stack-depth parity;
  - later errors still print;
  - 0.036–0.068 s per edit.
- **S0:** every export log since Phase 2 has it, under all three SDK
  kinds; none of the 656 Goo-only render logs does.
- **Tracebacks outside handlers** in 9 environment and transparent
  phases are not H11. They are still unclassified; S0b extracts them,
  read only (`WINDOWS_H11_DIAG.md` §2.1).
- **Two defects in my S2 tool** (§10.4):
  - Its light-group change starts no update, so G4 and G5, and half of
    the sweep, ran no handler.
  - The Goo cases had no initial sync.

  The remedy in which Armory reads the depsgraph it is passed is
  therefore still untested on Goo.
- **Recommended:** classify the cause as stock defect **C25**. H11 stays
  open as the harness item until the log check exists.

**New Fuzion defect F3** (`H11_RESULTS.md` §11):

- **What it is:** Shader Info's grouped light and shadow sets are baked
  into shaders. Armory's build cache does not see the mapping they come
  from.
- **Reproduced** on Blender 4.4.0 and 4.5.17 with the gate 2b SDK copy
  (`tools/investigations/f3_group_cache.py`). After one light gains a
  group name that sorts first, an incremental export keeps stale
  constants in 18 of 21 grouped materials. Clearing the flags rewrites
  all 21.
- **Corrected in §17.16:** the flags were forced at the exporter's
  entry. Armory's own export clears them, so F3 was not reproduced
  through Play or Build on stock Blender.
- **Scope:** every acceptance run was a fresh export, so no accepted
  result changes.
- **Workaround:** Armory's Clean. The fix is to be proposed separately.

**D29:** `D29_DESIGN.md` is design only:

- requirements;
- options (a), (b1), (b2), (c), (d), (e), (f);
- S2b, which closes the gaps;
- the recommendation: (a), then (b1) as SDK patch 0017 after S2b
  confirms it on Goo, and a report to Goo's maintainers;
- a validation plan V1–V10.

**Nothing implemented:** no fix, SDK patch or harness check. Nothing
under `engine/`, `sdk/`, `tools/tests/` or `tools/baseline/` changed.

### 17.16 C25 approved; S2b authorised and run on Linux (16 December 2026)

**Merge:** you merged `e579811` through PR #24, so `main` is `be38f71`.

- **Its tree equals `e579811`'s.**
- **What changed:** documentation and diagnostics only. Nothing changed
  under `engine/`, `sdk/`, `tools/tests/` or `tools/baseline/`.
- **No archive was touched:** no accepted test result was changed or
  removed.

**Your decisions:**

- **C25:** approved as a stock compatibility defect. It stays open.
- **H11:** open until the Python-error log check is implemented,
  validated and accepted.
- **S2b:** authorised as diagnostics only (`D29_DESIGN.md` §5), with
  S2's safeguards. S0b falls under S0's scope.
- **F3:** an open Fuzion defect. Gate 2c stays blocked until an F3
  correction is separately approved and validated.
- **Not authorised:**
  - D29's implementation;
  - the production log check;
  - SDK patch 0017;
  - any F3 fix;
  - gate 2c;
  - any change to accepted SDKs or results.

**S2b, Linux part** (`H11_RESULTS.md` §13). Stock Blender 4.4.0 and
4.5.17, with the stand-in for Goo's handler: a check of the tools, not
of Goo.

- **Tools:**
  - `h11_handler_loop.py` gains steps 1, 2, 3, 5 and 6: the sync
    baseline, real group edits, G4 and G5 with them, scene size, and
    stack headroom.
  - The new `h11_incremental_export.py` adds step 4: real incremental
    builds.
- **Real group edits:** Goo's operator path starts updates. A rename
  through Goo's name field starts none.
- **G4 (b1) and G5 (guard):** as S1 predicted, under real edits and at
  every limit. G4 flags the edited data, and also every other material
  (over-invalidation).
- **Finding, stock Armory:**
  - Every export clears every material's cache flag before writing. It
    links a temporary collection, and its own handler sees every
    material.
  - So on stock Blender neither F3 nor C25's stale material flags reached
    a build, in any arrangement or parity: 21 of 21 grouped shaders were
    right after every mapping shift.
  - The F3 reproduction of §17.15 set the flags at the exporter's entry,
    a state this path does not leave. The record is corrected.
  - F3 stays open and gate 2c blocked. On Goo it waits for Windows.
- **New candidate stock defect C26:**
  - After a mesh edit, the next export writes the object's old size:
    culling bounds and rigid-body shapes. The export after that is
    right.
  - It does not depend on Goo or the cache, and Clean does not help.
  - Fresh exports are not affected.
  - It is measured in the exported data only. No fix is proposed.
- **Scene size:** the C25 loop with the stand-in grows linearly with the number of owners (5.2–5.4 s per edit with 500 materials, against 0.04 s for G4).
- **Versions:** both Blender versions agree in every recorded outcome,
  apart from times, memory and the type of one lost exception.
- **SDKs:** the two SDK copies agree, and both were unchanged after
  every case.

**Windows:**

- **The steps:** `WINDOWS_H11_DIAG.md` §3b, packaged by §5.1 into
  `C:\Fuzion\h11-s2b.zip`.
- **Mock test:** every block of §3b and §5.1 was run here with
  PowerShell 7.4 against a mock folder layout. A stand-in was launched in
  place of Goo Engine, with no Goo script. It checks the commands and the
  package step, not Goo.
  - **The handler-tool blocks:** each stopped at its first Goo case,
    with the tool's message that this Blender has no Goo handler.
  - **The incremental-tool blocks** (with the stand-in added): they ran
    through, 107 cases, with the same outcomes as the Linux runs.
  - **The checks:** the SDK verify printed `SDK copy intact: YES` before
    and after.
  - **The package:** it built, with its manifest and the kept files.
- **Untested on Windows:** the incremental tool's file handling.
  §3b.2 runs one case of it first.

**Archived:** the Linux S2b summaries, in
`docs/phase3/test-results/h11-s2b-linux/`.

**Nothing implemented:** no fix, SDK patch or harness check. Nothing
under `engine/`, `sdk/`, `tools/tests/` or `tools/baseline/` changed.

### 17.17 H11 S2b on Windows reviewed; decision memo (16 December 2026)

**Merge:** you merged `88dcc02` through PR #25, so `main` is
`58f8bbe5dc6356028c0aac6b4b1777aa46276939`.

- **Its parents:** `be38f71` and `88dcc02`. Its tree equals `88dcc02`'s.
- **What changed:** `docs/` and `tools/investigations/` only. Nothing
  changed under `engine/`, `sdk/`, `tools/tests/`, `tools/baseline/` or
  `tools/sdk/`.
- **Archives:** only the new `h11-s2b-linux/` folder was added.

**Your Windows run** (`H11_RESULTS.md` §14): Goo Engine 4.4.3, checkout
`58f8bbe`, PowerShell 7.7.1. Ten result sets, 246 cases, every case
finished with return code 0, no stop condition, and the SDK copies were
unchanged before and after every set. The tool hashes in the manifest
match the files at `58f8bbe`. I agree with every count in your review.

- **C25:** the same recursion under the stock and Fuzion SDKs, 331–332
  levels deep. Its outcome follows the parity of the free stack, which
  also explains S2's two patterns. Per edit, at 5, 50 and 500 owners:
  54 ms, 297 ms and 3.3 s with both handlers, against 2.9 ms, 3.2 ms and
  21 ms with (b1)'s substitution (G4). One run each.
- **G4, i.e. (b1):** no recursion, no lost errors, no wrong stored
  values, and the edited data flagged, at every limit tried. Like on
  Linux, a material or light edit flags every material.
- **G5, the guard:** no recursion, but the edited data is not flagged.
  It stays rejected.
- **Builds:** Play and Build cleared every material's flag before
  writing, as on Linux. F3's stale group constants did not appear (0 of
  21 in 32 cases).
- **Not tested:** Armory's live patching. It exports without that
  clearing step, so it is now the most likely real path for F3 and for
  C25's stale flags (`H11_RESULTS.md` §14.7).
- **C26:** confirmed on Goo in the exported data: in 36 cases the
  object's size in `Scene.arm` was one export behind. Its effect in a
  running game is not shown.
- **Rename:** the 5 of 5 "wrong" values after a rename without Armory's
  handler are a consistent swap of two bits, likely Goo's set-order
  numbering. The meaning of the groups was unchanged.

**Proposals, not approved:**

- **D29's V4 and V7** (`D29_DESIGN.md` §7.1). V4's stock negative
  control cannot fail on Goo, so stock becomes a reference and a forced
  flag case becomes the sensitivity control. V7's "under 1 ms" had no
  basis, because the measured time includes Goo's own sync; the revised
  limits are set from these measurements. New V11 covers live patching,
  V12 Armory's per-call work.
- **Decisions D-1 to D-8:** `H11_S2B_DECISION_MEMO.md` §5.

**Archived:** your package, unchanged, in
`docs/phase3/test-results/h11-s2b-windows/`, with a README. S0b's
`excerpts.txt` was not in the package and has not been received.

**Status:** C25, H11 and F3 stay open. Gate 2c stays blocked. Gate 2b
stays accepted with `FuzionSDK-si-2b`. Nothing was implemented, no SDK
was built and no accepted result was changed. *(This commit was local
when written. You approved D-2, and it was pushed and merged into
`main` as `7a79f3405ea89ecda5a7fc39dd467f1b03ccfdbc`, §17.18.)*

### 17.18 S2b review merged; S0b classified (D-6, 16 December 2026)

**Merge (D-2, approved):** `c47e618` was pushed to the working branch
and merged into `main` as `7a79f3405ea89ecda5a7fc39dd467f1b03ccfdbc`.

- **Its parents:** `58f8bbe` and `c47e618`. Its tree equals
  `c47e618`'s.
- **What changed:** `docs/` only. 832 new files under
  `docs/phase3/test-results/h11-s2b-windows/`, the new memo, and seven
  updated documents. No earlier archive changed.

**S0b (D-6):** you sent `h11-s0b-excerpts-sanitized.txt` and checked
all 27 entries against the original logs in
`C:\Fuzion\TestResults-si-2b-r2`:

- 27 logs, with 27 matching headers;
- 27 at the end of the file, with 0 lines after them;
- 0 missing or mismatched.

**Your classification:** incomplete end-of-file traceback headers,
cause unknown. They are not 27 confirmed defects, not attributed to
C25, and not dismissed as harmless.

**Review** (`H11_RESULTS.md` §15; nothing was run):

- **Shape:** each is a lone `Traceback (most recent call last):` line,
  right after the harness's `report:` line.
- **Where:** in nine phases with an environment-image World or Film >
  Transparent, once per log, under all three SDK copies. That is 149 of
  149 runs of those phases in your archived results, and none in any
  other phase or any Goo render.
- **Not on Linux:** the Linux suites with stock Blender do not show it
  in the same phases. *(Corrected 16 December 2026: those suites ran
  with World probes off; §17.20.)*
- **Not C25:** C25's errors are in every export log, so they do not set
  these phases apart.
- **What the code shows:** the harness ends each phase with
  `os._exit`, and the test runner does not record Blender's exit code.
- **Hypotheses T-1 to T-3:** recorded, not tested.

**Proposed, not approved** *(approved since, §17.19)*:

- **The log check (a)** keeps three categories apart: complete
  exceptions, known C25 handler exceptions, and incomplete traceback
  headers (`H11_RESULTS.md` §6.8; `D29_DESIGN.md` §7.2, V1, V6 and the
  new V6b for exit codes).
- **Decisions D-9 to D-12:** `H11_S2B_DECISION_MEMO.md` §7. D-10, how
  (a) judges the headers, is yours. I recommend a reviewed set that
  fails on anything outside it.

**Archived:** your excerpts, unchanged, in
`docs/phase3/test-results/h11-s0b-windows/`.

**Also corrected:** the compatibility matrix's per-node light-group row
still said F3 on Goo waited for the Windows S2b run. It now gives that
run's result.

**Status:** C25, H11 and F3 stay open. Gate 2c stays blocked. Gate 2b
stays accepted. Nothing was implemented, run or built. This commit is
local and not pushed.

### 17.19 D-9 and D-10 approved (16 December 2026)

**Your decisions:**

- **D-9, approved:** the S0b classification record, and the design
  text that keeps three categories apart in the log check (a). The
  categories are complete exceptions, known C25 handler exceptions, and
  incomplete traceback headers (`H11_RESULTS.md` §6.8,
  `D29_DESIGN.md` §7.2).
- **D-10, option (3):** incomplete headers are judged against a
  reviewed set.
  - **The set:** the nine phases of `H11_RESULTS.md` §15, under the
    Fuzion, previous and stock SDK kinds, with one header per log, as
    its last line, after the `report:` line.
  - **What fails:** a header anywhere else, a second header in one log,
    or one that is not the last line. Once exit codes are recorded, an
    unexpected exit code fails too.
  - **What is only reported:** a reviewed header that disappears.
  - **Wording:** every report lists them as "incomplete, cause unknown,
    tracked under H11".

**Recorded in:** `H11_RESULTS.md` §6.8 (now the design text, replacing
§6.2 and §6.3 where they differ), `D29_DESIGN.md` §7.2 (V1's log-check
part, V6 and V6b), the memo's §7, the matrix's H11 row, and
`PHASE3_PLAN.md`.

**One detail left for when (a) is built:** the set was reviewed on
Windows with Goo Engine 4.4.3 only. My recommendation is that it applies
there only, so a header in these phases elsewhere fails until you review
it.

**Still open:**

- **D-11:** where the headers' cause is tracked. My recommendation is
  under H11, as a separately counted item.
- **D-12:** a diagnostic for T-1 to T-3.
- The earlier memo decisions D-1 and D-3 to D-5, D-7 and D-8.

**Not authorised:** the log check's implementation, D29 (b1), SDK patch
0017, any F3 or C26 fix, and gate 2c. Gate 2b stays accepted. C25, H11
and F3 stay open. This documentation commit is local and not pushed.

### 17.20 D-11 approved; D-12 proposed (16 December 2026)

**Merged:** §17.18 and §17.19 were merged into `main` as `2b2cd56`.

**D-11, approved:** the 27 incomplete end-of-file traceback headers are
tracked under H11 as a separately counted investigation item, not as a
new defect.

- **Record:** `H11_RESULTS.md` §15.6.
- **What it keeps:**
  - the classification: incomplete end-of-file traceback headers, cause
    unknown;
  - the 27 verified entries and their nine phases;
  - the scope: Windows with Goo Engine 4.4.3, the results in
    `TestResults-si-2b-r2`, under the Fuzion (`FuzionSDK-si-2b`),
    previous (`FuzionSDK-si-2a-r2`) and stock SDK copies;
  - the distinction from C25 and C23;
  - T-1, T-2 and T-3, untested.
- **D-10's reviewed set:** unchanged.

**D-12, proposal for review:** `H11_D12_DIAGNOSTIC_PLAN.md`. Its
execution is not authorised.

- **Reading first (no run), its §2:**
  - Matched pairs already exist in the archive. For example,
    `identity_transparent_forward` has a header in 14 of 14 runs, and
    `identity_sun_forward`, which differs only in Film > Transparent,
    in 0 of 38. *(17 December 2026: 0 of 38 is the 22-folder S0 scan's
    count; Stage 0's seven folders have 0 of 18. See §17.21.)*
  - In Armory 26.02's code, the affected phases are those whose World
    export skips the Cycles World render.
  - The header reached the log in the process's last steps.
    *(Withdrawn 17 December 2026: this read the time the line reached
    the log as the time it was written; see §17.21.)*
- **Proposed stages:**
  - **Stage 0:** a read-only scan of your existing results.
  - **Stages A and B:** 16 Goo Engine processes, export only, with the
    stock SDK copy.
    - Stage A uses the unmodified harness, with exit codes recorded.
    - Stage B uses an isolated wrapper that records exceptions, threads
      and the exit.
  - **Stage C:** optional, with a stock Blender for Windows.
- **Safeguards:** S2's Job Object memory cap, a time limit, fingerprints
  before and after, and stop rules.
- **What it would need:** two new files in `tools/investigations/` only.
  Nothing in the harness, the test runner, `engine/` or `sdk/`.
- **Decisions D-12a to D-12d:** in its §11.

**Corrected:**

- **The Linux comparison (T-O6) was incomplete.** Both Linux suites ran
  with World probes off (`--skip-world-probes`).
  - So they cannot rule out a cause in Armory's World-probe export.
  - The corrected record is in `H11_RESULTS.md` T-O6 and T-3, the
    memo's §7, §17.18 above and the matrix's H11 row.
  - One local Linux run with World probes on (14 December 2026, for
    C23) showed no header in the four transparent phases. *(Archived
    17 December 2026; see §17.21.)*
- **The memo's status block** said §7 was not pushed. It now records
  the merge.

**Unchanged:**

- Gate 2b stays accepted with `FuzionSDK-si-2b`. Gate 2c stays blocked.
- C25, H11 and F3 stay open.
- D-1, D-3 to D-5, D-7 and D-8 stay open.
- Not authorised: D29 (a) and (b1), the log check's implementation, SDK
  patch 0017, and any F3 or C26 fix.
- Nothing was implemented, run or built.

### 17.21 D-12a closed; D-12 plan revised (17 December 2026)

**Merged before this:** §17.20 was merged into `main` as `5922849`.

**D-12a, Stage 0: done and closed** by your decision. It was your
read-only PowerShell inspection on Windows; no Blender, Krom or exporter
ran.

- **Read:** 2,257 export logs and their reports, in seven results
  folders.
- **Evidence archived:** `test-results/h11-d12-stage0-windows/`, your
  five CSV files byte for byte, with a README and a `SHA256SUMS` file.
- **Commands archived** in its `commands/` folder, as you supplied them:
  - **transcriptions** from your conversation with another assistant,
    not an execution record; Step 1's original text is unavailable;
  - 19 used commands in `used/`, 2 superseded ones in `superseded/`,
    their errors in `ERRORS.txt`;
  - every file byte for byte; an updated `INDEX.md` maps each step to
    what it produced;
  - step 8A's separate re-read confirms the 149 headers on the same
    lines, including the 27 R2 rows built by the superseded step 4.
- **The 149 headers:** all tracked under H11, separately counted (D-11).
  Each is the last line of its log and the only line after `report:`;
  the 122 not read at D-11 have the same shape as the 27.
- **Fingerprints:** all seven folders unchanged before and after.
- **Limitations kept:**
  - Blender's exit codes are unknown; no report has `fatal`, so 0 was
    expected;
  - the fingerprints are aggregate, not hashes per file;
  - the commands are transcriptions, not an execution record.
- **Hypotheses:** T-1, T-2 and T-3 stay Inconclusive. T-2b is added,
  untested.
- **Record:** `H11_RESULTS.md` §15.8, and R-9 in the plan.

**What Stage 0 corrects:**

- **Confirmed:** 957 logs end with C25's handler pair after `report:`.
- **Inferred, from reading the harness and Blender's code:** nothing at
  that point runs a handler, so those lines were most likely produced
  earlier and reached the log later. A line's place after `report:`
  therefore does not show when it was written.
- **Hypothesis:** how a line could be held back. R-11 proposes a
  mechanism from reading CPython's source; it has not been observed.
- The plan's R-3 to R-6 are corrected:
  - the headers' write time is unknown;
  - the 16 December reading, "written in the process's last steps", is
    withdrawn, here (§17.20) and in `H11_RESULTS.md` §15.7.

**The plan, revised** (`H11_D12_DIAGNOSTIC_PLAN.md`): a proposal, not
authorised.

- **New reading:**
  - R-9 (Stage 0);
  - R-10 (858 Linux logs, none past `report:`): supporting evidence
    outside the seven Windows datasets, archived with a per-log
    manifest in `test-results/h11-d12-linux-logs/`;
  - R-11 (a hypothesis from reading CPython 3.11's source: a print
    failing at one call depth would hold its line back instead of
    losing it). Never observed.
- **T-2b (untested):** the print failed earlier and its first line was
  held back until the final flush.
- **Stage 0b (D-12f):** read the middle of ten existing logs, read only.
- **Stage A:** 5 runs. Two affected phases, the type-B controls
  `identity_sun_forward` and `lit_s2r_orthosky_forward`, and the type-A
  control `lit_s2r_sun_forward`.
- **Stage B:** a setup script before the unchanged harness, so the
  harness's stack depth is unchanged. The first version's wrapper is
  dropped.
  - **R:** every thread's stack at the exit (2 runs).
  - **U:** a standard error designed to hold nothing back (5 runs).
    Its expected behaviour rests on R-11 and is itself a hypothesis
    until the self-test and R's stream record check it. Its possible
    effects on what it measures are evaluated in the plan; its exports
    and report checks must equal Stage A's.
  - **H:** exception hooks (4 runs), only if U leaves the source open.
- **Size:** 12 Goo Engine processes required, 16 with H. Stage C stays
  optional.
- **Safeguards:** all kept, plus a 50 MB cap on the side log.
- **D-12e:** a proposed rewording of T-3, dropping "near the end of the
  process". Not decided; until then D-11's wording stands.

**Unchanged:**

- Gate 2b stays accepted with `FuzionSDK-si-2b`. Gate 2c stays blocked.
- C25, H11 and F3 stay open.
- D-1, D-3 to D-5, D-7 and D-8 stay open.
- Not authorised: D-12b to D-12f, D29 (a) and (b1), the log check's
  implementation, SDK patch 0017, and any F3 or C26 fix.
- Nothing was implemented, run or built. This documentation revision is
  local, not committed.
  - *(Updated 17 December 2026: true when written. With your approval,
    the revision was committed as `6d5a2ff` and merged into `main` as
    `2abc274` (§17.22). Since then D-12f and D-12g have been
    authorised, run and accepted; the "Not authorised" line above is
    kept as it stood then.)*

**Your review (17 December 2026):** the revision is approved in
principle; commit, push and merge wait for your approval of the final
diff. Four requests before that:

- **Commands:** archived on 17 December 2026, when you supplied them
  (see above).
- **Hypothesis labels:** R-11, the recursion-depth explanation and U's
  expected behaviour are labelled as hypotheses throughout. The
  retained-output mechanism is not presented as confirmed.
- **Linux logs:** archived with their provenance and labelled as
  supporting evidence outside the seven Windows datasets.
- **Final diff:** with the file inventory and the CSVs' SHA-256 check.

### 17.22 D-12f and D-12g accepted; D-12's identification question closed (17 December 2026)

**Merged before this:** §17.21's revision was committed as `6d5a2ff` and
merged into `main` as `2abc274`, with your approval.

**D-12f, Stage 0b: done and accepted.** Your read-only PowerShell
reading, on Windows, of ten export logs in full: the stock and Fuzion
logs of five phases in `C:\Fuzion\TestResults-si-2b-r2`.

- 38 complete tracebacks and 44 fallback object dumps, all after
  `depsgraph_update_post` handler lines.
- 20 incomplete headers: 4 at the end of a log (4 of the 149) and 16 in
  the middle. They match the 20
  `MemoryError("couldn't create BPy_rna object")` dumps one for one, by
  order and count.
- No exception type unique to the C logs.
- **Erratum:** its statement that no handler error occurs during or
  after the World render holds for its ten logs only (Stage 0c below).
- **Evidence:** `docs/phase3/test-results/h11-d12-stage0b-windows/`.
- **Record:** `H11_RESULTS.md` §15.9, and R-12 in the plan.

**D-12g, Stage 0c: done, accepted and complete.** Your read-only
PowerShell audit, on Windows, of all 2,257 export logs in Stage 0's seven
results folders, in full.

- **Headers:** 3,086 incomplete headers, kept apart by position:
  - **149 at the end of a log:** the 149 tracked under H11;
  - **2,937 in the middle of a log,** in 1,377 logs; recorded
    separately, not part of the 149.
- **Link:** each header follows its own
  `MemoryError("couldn't create BPy_rna object")` dump after a CRLF
  `depsgraph_update_post[0]` line, one for one; none unlinked. This is a
  correlation of line order and counts.
- **Rules:** in 2,257 of 2,257 logs, the last handler event before
  `report:` predicts the end state (A 1,151, B 957, C 149), and no World
  render goes with end state C.
- **Every exception print** belongs to a handler error: 8,300 complete
  tracebacks, all `RecursionError`, and 7,650 dumps.
- **After the World render:** 676 handler lines, in 114 logs (A 70,
  B 44). A further 320 follow cmft in 85 C logs with no World render,
  counted apart.
- **The `materials` phase:** 18 `Error: Node type ShaderNode undefined`
  lines from the harness's node-type probe. Blender report lines, not
  Python exceptions; no defect ID.
- **SDK pairs:** 44 of 1,394 differ in their handler events, in four
  phases; stock's events are a prefix in all 44. 33 change the end state
  from A to B in the gameplay phases. Why the extra events occur is not
  established; the exports are accounted for by gate 2b's record.
- **Integrity:** every log kept its Step 2 SHA-256 and metadata, and all
  seven fingerprints equal Stage 0's.
- **Erratum:** the accepted report says that in every C log the last
  handler event is 18 to 35 lines before `report:`. That holds for the
  56 stock-side C logs; across all 149 it is 18 to 58. The conclusion is
  unchanged, and the report is archived unchanged (`H11_RESULTS.md`
  §15.10).
- **Evidence:** `docs/phase3/test-results/h11-d12-stage0c-windows/`.
- **Record:** `H11_RESULTS.md` §15.10, and R-13 in the plan.

**Your decision:** D-12's identification question is **closed**, with
this conclusion:

> All 149 incomplete end-of-log traceback headers are structurally
> linked, by log ordering and counts, to earlier
> `depsgraph_update_post[0]` exception-print failures. The
> buffering/release mechanism remains inferred rather than
> experimentally demonstrated.

**Your final decisions:**

- D-12's identification question: **closed**.
- D-12g Stage 0c: **accepted and complete**.
- D-12b and D-12c: **held in reserve**.
- T-1, T-2, T-2b, T-3 and R-11: **formally inconclusive**.
- H11, C25 and F3: **open**.
- Gate 2b: **accepted**. Gate 2c: **blocked**.

**Your decisions on the record:**

- **Tracking label:** "149 incomplete end-of-log traceback headers,
  structurally linked by log ordering and counts to earlier
  `depsgraph_update_post[0]` exception-print failures. The
  buffering/release mechanism remains inferred, not experimentally
  demonstrated."
- **Mid-log headers:** the 2,937 are reported separately.
- **The 18 `ShaderNode` lines:** no defect ID.
- **Provenance:**
  - Stage 0b: user-provided PowerShell console records exist for
    Steps 1 to 5 (you report). Only Step 3's has reached me, and it
    shows reformatted commands. The exact bytes executed are
    unverified, and the differences from the supplied scripts are not
    fully established.
  - Stage 0c Steps 1 and 2: the recovered console records document
    differences from the supplied scripts in layout, comments, message
    wording, helper variables and error-handling arguments. They
    corroborate the recorded evidence but do not establish the exact
    bytes executed.
  - The supplied scripts' hashes are not hashes of the commands
    executed.
  - Your console records and summaries are user-provided execution
    records, not independently captured terminal transcripts. None is
    archived.
  - The archived Stage 0b report is unchanged; its exact accepted
    version is not independently verified.
- **Evidence:** the 27 Windows files archived byte for byte, not the two
  zip files that carried them; the zips' SHA-256 values are recorded in
  the archive READMEs.

**Archives** (added in this documentation update):

- `docs/phase3/test-results/h11-d12-stage0b-windows/`: 20 files;
- `docs/phase3/test-results/h11-d12-stage0c-windows/`: 27 files.

Each holds the Windows files byte for byte with their Windows
`SHA256SUMS`, the completion report unchanged, the step scripts as I
supplied them, the packaging script, a README and a repository manifest.

**Unchanged:**

- H11 stays open until the Python-error log check (D29(a)) is
  implemented, validated and accepted.
- The headers stay counted separately under H11 (D-11). They are not
  reclassified as C25 defects shown by a run.
- The approved D-10 reviewed set is unchanged.
- D-1, D-3 to D-5, D-7 and D-8 stay open.
- Not authorised: D-12b to D-12e, D29 (a) and (b1), the log check's
  implementation, SDK patch 0017, any F3 or C26 fix, and gate 2c.
- Nothing was implemented, run or built. No Blender or Krom process ran.

### 17.23 F3-A implemented and validated on Linux (18 December 2026)

**Merged before this:** §17.22's evidence and documents, as `b3ab454` on
`main` (your L7 acceptance). Since then, with your approval: the six-phase
assessment, and the F3-A design (`F3_A_DESIGN.md`) through R1, R2 and R3,
with decisions F3A-1 to F3A-9.

**Authorised (18 December 2026):** F3-A implementation, tests and Linux
validation, on a dedicated local branch, uncommitted. Not authorised:
commits, push, merge, the Windows run, gate 2c, Self Shadows, M3, M4,
D29, patch 0017, C25 or C26 fixes, further D-12 stages.

**Built** (branch `claude/f3a-implementation`, from `main` `b3ab454`):

- **SDK patch 0018** (3 files, +35/−1): `material_signature`, appended
  last to both of Armory's material signatures, and `material_recache`,
  asked before `mat_batch.build` when Batch Materials is on. Without an
  extension answer both signatures are stock's. The series is 0001–0016
  plus 0018; 0017 stays reserved for D29(b1).
- **Engine:** `nodes/shader_info.py` computes, for each material, a
  SHA-256 key over its Shader Info instances' effective light and shadow
  sets, keyed by structural node paths; `''` when every instance is
  ungrouped. Only node groups holding a Shader Info node are walked, with
  no depth limit. `hooks.py` registers both hooks.
- **Tests:** twelve export-only F3 phases (`tools/baseline/f3_checks.py`),
  `check_f3` in `run_tests.py` (A1–A11b, A15), 14 `F3Key` unit tests.
- **SDK copy:** `FuzionSDK-f3a` built here from 0001–0016 and 0018.

**Linux results** (`FuzionSDK-f3a` against `FuzionSDK-si-2b`,
`--cmft-opencl-off`):

| Blender | Passed | Failed | Skipped | XFAIL | INFO | Fuzion failures | Stock failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4.4.0 | 4,223 | 37 | 152 | 73 | 34 | 37 | 0 |
| 4.5.17 | 4,220 | 37 | 155 | 73 | 34 | 37 | 0 |

- **Correctness:** 21 of 21 (24 of 24 in the change scene) correct by the
  independent oracle and by fresh export in every cached, changed and
  live-patch step, in JSON and binary scene data.
- **Reproduction and controls:** 18 of 21 stale on `FuzionSDK-si-2b`
  (A1, and B-2 in A10b), in the hook-off control from a new project (A3)
  and with the key on but the recheck off (A10b-ctl). So the key fixes
  the ordinary cached path, and the recheck is what fixes Batch
  Materials.
- **Batch Materials:** B-1 corrected (two shaders where
  `FuzionSDK-si-2b` shared one with the wrong constants; differences
  limited to the explicit list); B-2 corrected.
- **Clean:** verified as a workaround on Linux, without batching (A1)
  and with it (A10c).
- **Live patch** (export side): retained-cache behaviour exercised in all
  three edits (flags still set at the signature check for 18, 12 and 15
  materials); correct and equal to fresh within its scope.
- **Rewrites:** the predicted 18-and-3 target was met as measured.
  Correctness, content changed and files written are recorded separately
  in all 72 steps.
- **Identity:** 147 of 147 previous-SDK comparisons, strict, no new
  allowance; 820 (4.4.0) and 821 (4.5.17) signatures equal to
  `FuzionSDK-si-2b`'s, the 176 grouped ones plus the key.
- **Preservation:** the original SDK, all earlier SDK copies and both
  test-result archives unchanged (paths, sizes, times, SHA-256).
- **Performance (INFO):** hook cost 1.6–3.5 ms per export of 21 grouped
  materials, under 0.1 ms Goo-free. One ratio was flagged in the 4.4.0
  suite (Batch Materials on, 1.198, both suites running at once); quiet
  reruns gave 0.910 (4.4.0) and 0.923 (4.5.17).

**The 37 failures, and decision F3A-10:**

- Each suite's 37 are the strict A4 comparison (36: 18 steps × 2
  formats) and A6 `again_cached` (1).
- All come from a stock behaviour found by these tests, **candidate stock
  defect C27**: in a cached export Armory fails to merge identical vertex
  shaders (`Shader.is_equal` fills only the new shader's inputs), so it
  writes duplicates and renames references.
- Measured on stock Armory 26.02 in a Goo-free scene, and identically on
  `FuzionSDK-si-2b`. With shader names resolved to their text, every
  failing export equals the fresh one and every difference is
  classified.
- **Decision F3A-10 (open):** (a), recommended: a narrower, evidence-
  backed comparison in the manner of H10, every difference classified or
  fail, the strict result kept as INFO, C27 recorded as a candidate;
  (b) keep A4 and A6 strict, so F3 cannot close; (c) patch C27, which is
  outside F3-A. `F3_A_DESIGN.md` §11.3.

**Also found:** candidate stock defect **C28**. Batch Materials' batch
signature ignores linked output sockets, node properties and group
contents, so materials differing only in those share a shader. Measured
as signature sharing; wrong output inferred, not shown. Not fixed.
`F3_A_DESIGN.md` §11.4.

**Windows procedure (proposed, not to be run before F3A-10):**
`WINDOWS_M2P2_F3A.md`.

*(Decision F3A-10 was approved with conditions later on 18 December
2026; implemented and rerun in §17.24.)*

**Unchanged:**

- F3 open; gate 2c blocked until F3 is accepted.
- H11 and C25 open; C26 tracked separately; D-12's identification
  question closed.
- Patch 0017 reserved for D29(b1); D29 (a) and (b1) not authorised.
- The GPL provenance review remains a release blocker; it now includes
  patch 0018 and the key code (`docs/PROVENANCE.md`).
- Nothing committed, pushed or merged. No Windows run.

### 17.24 F3A-10: C27 in A4 and A6; Linux rerun (18 December 2026)

**Decision F3A-10 (18 December 2026): approved with conditions, option
(a).** A narrowly scoped test-harness change for C27's duplicate vertex
shaders, in A4 and A6 only. Not authorised: a C27 or C28 fix, any change
to patch 0018 or the engine, the Windows run, commits, push, merge, gate
2c, D29, another investigation.

**Changed (test harness and documents only):**

- New `tools/baseline/c27_compare.py`: compares a cached export with the
  fresh one (`compiled/Assets`, `compiled/Shaders`) and keeps four
  results apart: the raw byte-for-byte result, the recognised C27
  differences, shader-content equality at every shader reference, and
  every unexpected difference.
- Three C27 kinds, each with all of its conditions (`F3_A_DESIGN.md`
  §12.2):
  - **C27-A**, unmerged duplicate: a new `<M>_<C>.vert.glsl` that
    material `M` names for context `C`, byte-identical to the file the
    fresh export names at every position;
  - **C27-B**, redirected reference: shader data differing only in
    `vertex_shader` values naming a C27-A duplicate and its original;
    byte-identical once those values are replaced;
  - **C27-C**, orphan: a duplicate left by an earlier cached export,
    named by nothing, not written now, unchanged since the export
    before, byte-identical to its context's fresh vertex shader.
- Examples (both Blender versions): `S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl`
  = `S2R_GrpDefaultCast_Mat_mesh.vert.glsl` (C27-A, named at 20
  positions); `S2R_GrpDefaultDiffuse_Mat_data.json`, `vertex_shader`
  `S2R_GrpDefaultDiffuse_Mat_mesh.vert` / `S2R_GrpDefaultCast_Mat_mesh.vert`
  (C27-B); the same duplicate left after `shift_cleared` (C27-C).
- A4: `identical_to_fresh` replaced by `raw_byte_identity` and
  `c27_recognised` (INFO) and `shader_content` and
  `no_unexpected_difference` (checks). A6: only recognised new C27-A
  vertex shaders allowed, in `again_cached` only; two repeated no-edit
  cached exports and `f3.a6.c27_stability`. New `check_f3_c27`: C27
  evidence on all three SDKs, 12 negative controls on real exports, and
  every stale step on `FuzionSDK-si-2b` still rejected.
- 8 `C27Compare` unit tests (positive per kind, every negative case, JSON
  and ArmPack).
- A9 and every other criterion unchanged. Patch 0018, `hooks.py` and
  `shader_info.py` have the same SHA-256 as in §17.23.

**Linux rerun**, suites one after the other, `FuzionSDK-f3a` against
`FuzionSDK-si-2b`, `--cmft-opencl-off`:

| Blender | Passed | Failed | Skipped | XFAIL | INFO | Fuzion failures | Stock failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4.4.0 (§17.23) | 4,223 | 37 | 152 | 73 | 34 | 37 | 0 |
| 4.4.0 | **4,320** | **0** | 152 | 73 | 111 | **0** | 0 |
| 4.5.17 (§17.23) | 4,220 | 37 | 155 | 73 | 34 | 37 | 0 |
| 4.5.17 | **4,317** | **0** | 155 | 73 | 111 | **0** | 0 |

- **Raw comparison kept:** all 36 A4 cached steps per suite are recorded
  as NOT byte-identical; each holds one C27-A and 24 C27-B files and
  nothing else; all 102 shader references resolve to the same bytes.
- **A6:** `again_cached` writes only two recognised C27-A duplicates; the
  repeated exports write no material shader. Stable: the same two
  duplicates in all three exports, none written again or added. Files
  written 63, 61, 61; content changed 25, 0, 0; the same on
  `FuzionSDK-si-2b`.
- **Negative controls:** every applicable mutation rejected and every
  unmutated pair accepted, in 11 checks per suite; all 12 cases covered.
  All 37 stale steps on `FuzionSDK-si-2b` rejected with unexpected
  fragment-shader differences.
- **A9:** 147 of 147, strict. Only one existing check changed status:
  `f3.a6.again_cached.no_shader_rewrite`, FAIL to PASS.
- **Performance (INFO):** the original 1.198 stays on record, measured
  with both suites running at once. In the sequential 4.4.0 suite: Batch
  Materials on 1.019, off 0.910, and Goo-free **1.187, flagged** (3.3 ms
  apart, hook 0.074 ms; run spreads overlap). In the 4.5.17 suite: on
  0.849, off 0.966, Goo-free **1.228, flagged** (2.9 ms apart, hook
  0.078 ms; here the run spreads do not overlap; not investigated, as
  agreed). No speed-up
  is claimed from ratios below 1.
- **Preservation:** the original ArmorySDK, the stock copy and ten
  earlier Fuzion SDK copies (`FuzionSDK-si-2b` included) and both accepted
  archive folders have the same paths, sizes, times and SHA-256 after both
  suites; the first run's failing results are kept separately (2,070
  files, manifest verifies).

**C27 and C28:** C27 stays a separately tracked candidate stock defect
(reproduced on stock Armory 26.02 Goo-free and on `FuzionSDK-si-2b`;
consequence: extra vertex-shader files and renamed references, the same
shader texts). C28 stays a candidate: batch-signature sharing observed;
wrong rendering not demonstrated. Neither is fixed.

**Unchanged:** F3 open until you accept the results (F3A-7); gate 2c
blocked; H11 and C25 open; C26 tracked separately; patch 0017 reserved;
the GPL provenance review remains a release blocker. Nothing committed,
pushed or merged. No Windows run. Details: `F3_A_DESIGN.md` §12.

*(After your review of F3A-10 on 18 December 2026, A4's and A6's checks
were corrected and the suites rerun: §17.25.)*

### 17.25 F3A-10 review: A4 and A6 acceptance corrections; Linux rerun (18 December 2026)

**Your review (18 December 2026):** the F3A-10 evidence package was
verified and accepted, and the Linux results and the F3A-10 comparison
were reviewed independently. That review found that A6's checks could
still pass with a missing comparison in the final repeated export, an
unexpected asset in the second cached export (`equivalent` and
`no_unexpected` both false), or a duplicate set that shrank in the third
export; and that A4's no-change fixtures were checked with
`oc is not None`, with no check that every step was present exactly once
in both runs. The real records contained none of these. Authorised: the
targeted harness corrections, their regression tests, the Linux
validation and the documents. Not authorised: any change to patch 0018,
`hooks.py` or `shader_info.py`; a broader C27 allowance; a C27 or C28 fix;
commits, push, merge; the Windows run.

**Changed (`tools/tests/run_tests.py`, `tools/tests/unit_tests.py`
only; `F3_A_DESIGN.md` §13):**

- A comparison counts only if it is **present, complete and
  equivalent**: all seven fields recorded and consistent (counts match
  the recognised list; every raw difference recognised and every
  recognised file a raw difference), `no_unexpected` true with no
  unexpected entry, shader content equal, verdict equivalent.
- **A6:** `f3.a6.steps` (8 steps, each once, in order);
  `f3.a6.<step>.comparison` for all 7 cached steps; the first cached
  export's C27-A allowance needs a verified comparison;
  `f3.a6.c27_stability` requires, in all three no-edit cached exports,
  one complete, equivalent comparison each, the same duplicates (file
  and kind; none added, none gone), the same classification, and no
  duplicate written again.
- **A4:** `f3.a4.<json|binary>.steps` (19 steps, each once, in order,
  in both runs; a missing run fails); `f3.a4.<format>.<case>.comparison`;
  the fixture must be a list, with 0 changed entries in the four
  no-change cases and at least 1 in every other case.
- **Tests:** new class `F3AcceptanceGaps`, 18 tests; one `C27Compare`
  test updated for the new record. On the harness as F3A-10 left it, the
  26 tests gave 9 ok, 11 FAIL and 6 ERROR; on the corrected harness, 26
  ok. Of the 18 new tests, 2 passed on the old harness (it already
  rejected those cases), 11 failed and 5 errored. Of the 16 that did not
  pass, 6 show the weakness directly (the old check ran and passed the
  bad record), 8 are negative tests whose check did not exist (so
  nothing failed), and 2 are positive controls whose check did not
  exist. The sixth ERROR is the updated `C27Compare` test. The real
  Linux records of both versions, modified in memory: every modification
  fails the new checks. All passed the old checks except two: an A4
  change case recording no change (the old fixture check already failed
  it) and an A6 comparison with fields dropped (the old stability check
  already failed it). The unmodified records pass both. *(Corrected 19
  December 2026, `F3_A_DESIGN.md` §14.11. This read: "the 26 tests gave
  9 ok, 11 FAIL (the weaknesses) and 6 ERROR (checks that did not
  exist)" and "every modification above passed the old checks and fails
  the new ones".)*
- **Unchanged:** `c27_compare.py`, `f3_checks.py`, `fuzion_baseline.py`;
  patch 0018, `hooks.py`, `shader_info.py` (same SHA-256 as §17.23); A9
  strict; every other criterion.

**Linux rerun,** suites one after the other with the final test files
(`run_tests.py` `8ec5b328…`, `unit_tests.py` `308c2d3e…`):

| Blender | Passed | Failed | Skipped | XFAIL | INFO | Fuzion failures | Stock failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4.4.0 (§17.24) | 4,320 | 0 | 152 | 73 | 111 | 0 | 0 |
| 4.4.0 | **4,384** | **0** | 152 | 73 | 111 | **0** | 0 |
| 4.5.17 (§17.24) | 4,317 | 0 | 155 | 73 | 111 | 0 | 0 |
| 4.5.17 | **4,381** | **0** | 155 | 73 | 111 | **0** | 0 |

- **Differences, each suite:** 64 checks added, all PASS (`f3.a6.steps`,
  7 `f3.a6.<step>.comparison`, 2 `f3.a4.<format>.steps`, 36
  `f3.a4.<format>.<case>.comparison`, 18 unit tests); none removed; no
  status changed. Changed texts, same status: the 8 no-change fixtures
  ("0 changed oracle entries"), `c27_stability`, and timings, paths and
  per-run `.blend` hashes elsewhere.
- **Real exports:** every A6 and A4 cached comparison complete and
  equivalent; all 8 A6 and 19 + 19 A4 steps recorded once, in order; the
  same two C27-A duplicates in all three no-edit cached exports, none
  added, gone or written again; no-change fixtures 0 changed entries,
  change cases 1 to 21.
- **Still strict:** A9 147 of 147; raw A4 records NOT byte-identical in
  all 36 steps, as recorded before; every C27 negative control and
  `previous_stale_detected` PASS.

**Performance (INFO; not investigated, as agreed):** the earlier flags
stay on record (1.198; Goo-free 1.187 and 1.228). This round: full
4.4.0 suite 1.017 (Goo-free), 0.997 and 0.895 (groups, Batch Materials
off and on), none flagged; full 4.5.17 suite **2.028, 1.298 and 1.533,
all flagged**, the two group scenes with run spreads that do not overlap
(60–100 ms apart, while the measured hook cost is under 4 ms; this SDK's
phases ran nine minutes before `FuzionSDK-si-2b`'s); focused 4.4.0 run
1.61, 1.261 and 1.11, flagged. The cause of the flagged differences is
not established. No speed-up is claimed from ratios below 1. *(The
controlled timing run that followed is in §17.26.)*

**Disk space (approved 18 December 2026):** to make room for the two
suites, the exported projects and compiled files (`project/`,
`headless/`) of three older Linux runs were deleted: the gate 2b R2
suites and the H11 S2b run, whose results are archived in the
repository. 76,537 files, 15.9 GB. Their result records (RESULTS.md,
results.json, junit.xml, report.json, logs) and every other file were
kept and verified unchanged (22,565 files, same SHA-256 before and
after). No F3-A evidence was touched.

**Preservation (35 read-only checks after both suites, all PASS):**
patch 0018, `hooks.py`, `shader_info.py` and their installed copies in
`FuzionSDK-f3a` unchanged; `FuzionSDK-f3a` unchanged during both suites;
the original ArmorySDK, the stock copy, ten earlier Fuzion SDK copies and
both accepted archive folders as after the F3A-10 suites; the evidence
package (`c8b8f774…`, 35,083,158 bytes) and all 4,253 source files it
copied unchanged; `main` at `b3ab454`, nothing staged.

**Unchanged:** F3 open until you accept the results (F3A-7); gate 2b
accepted; gate 2c blocked; H11 and C25 open; C26 and C27 tracked
separately; C28 a candidate; patch 0017 reserved; the GPL provenance
review remains a release blocker. On 18 December 2026 nothing was
staged, committed, pushed or merged, and there was no Windows run.
Details: `F3_A_DESIGN.md` §13.

### 17.26 Linux validation accepted; controlled A15 timing (18–19 December 2026)

**Corrected Linux functional validation: accepted** (18 December 2026),
within its tested scope. Your review verified both evidence packages,
rebuilt the corrected harness from the diff (its hashes match both
suites' records) and tested the corrected A4 and A6 checks against
modified copies of both suites' records: all 12 introduced problems,
including the original three A6 weaknesses, were rejected on both
versions, and the unmodified records gave all 346 applicable results per
version.

**A15 controlled timing (A15-1 to A15-5): complete and accepted** (19
December 2026), informational. Procedure r3, approved stage by stage:
the export time of `FuzionSDK-f3a` against `FuzionSDK-si-2b` on bpy
4.4.0 and 4.5.17, per version 16 paired blocks (8 AB, 8 BA) and 4
same-SDK control blocks, 2 warm-up and 9 timed exports per mode: 160
processes and 2,160 timed exports, all passed, with the call counts equal
to the pilot's (1,440 exact; 240 `write_shader` counts above zero).

| Blender | Configuration | R (f3a / si-2b) | 95% t-interval | Median d (ms) | Verdict |
|---|---|---:|---|---:|---|
| 4.4.0 | Goo-free | 1.0022 | [0.9667, 1.0391] | +0.16 | no measurable difference |
| 4.4.0 | groups, Batch Materials off | 1.0192 | [0.9880, 1.0514] | +4.13 | no measurable difference |
| 4.4.0 | groups, Batch Materials on | 1.0624 | [1.0378, 1.0876] | +13.39 | measured difference |
| 4.5.17 | Goo-free | 1.0197 | [0.9829, 1.0580] | +0.12 | no measurable difference |
| 4.5.17 | groups, Batch Materials off | 0.9929 | [0.9669, 1.0196] | +1.61 | no measurable difference |
| 4.5.17 | groups, Batch Materials on | 1.0435 | [1.0270, 1.0602] | +9.27 | measured difference |

- **Accepted conclusions:** the earlier 4.5.17 ratios 2.028, 1.298 and
  1.533 did not reproduce. Goo-free and Batch Materials off show no
  measurable total-time difference. Batch Materials on shows measured
  differences of about +6.24% (4.4.0) and +4.35% (4.5.17). No total-time
  estimate exceeds 1.10. Neither version establishes an unexplained
  remainder after the measured intended shader work (6 shader data
  instead of 1) and the hooks (about 3.4 ms per export). The measurements
  do not establish the cause of the earlier large differences.
- **Component items** (exclusive times, each below 0.5 ms in median,
  source not established): `export_materials` with Batch Materials on in
  both versions and off in 4.5.17; `mat_batch_build` with it on in both;
  `make_material_parse` with it on in 4.4.0. 42 component-level
  estimates exceed 1.10, most on the intended-work components.
- **Supplementary sensitivity observation (post hoc, outside the primary
  analysis):** your descriptive calculation leaving out the first paired
  block gives Batch-on ratios of about 1.05777 (4.4.0) and 1.03935
  (4.5.17); the 4.4.0 result would then no longer clear the same-SDK
  control-noise criterion. All 16 blocks stay in the official results;
  the method, verdicts and evidence are unchanged.
- **Restart:** observed, the container restarted shortly before the
  stage (uptime 370 s at the first preflight), and the first process of
  each version is in its block 1. Inferred, not measured: that caches
  were cold.
- **Export, not game performance:** A15 measures Blender's export time
  only, not frame time, Krom's shader compilation or loading, or draw
  cost. With Batch Materials on, F3-A exports more shader data, so such a
  project may compile and load more shaders when the game starts; that
  was not measured.
- **Limitations:** a shared virtualised Linux container; incremental
  export with cache flags cleared, not a first export or a game; two
  fixtures on bpy, not Goo Engine on Windows; arithmetic decompositions;
  nothing below the wrapped functions profiled.
- **Corrections:** the unit-test counts, the regression-record wording
  and one time in §17.25 and `F3_A_DESIGN.md` §13 are corrected
  (`F3_A_DESIGN.md` §14.11).
- **Evidence:** outside the repository; `F3A-A15-Main-Evidence.zip`
  (SHA-256 `26a5de201ec6f22d47022be063e538251a1df0a4136cbb186ad03aeb62fc05fd`)
  and the other packages listed in `F3_A_DESIGN.md` §14.12.

**Pre-commit corrections (19 December 2026), documentation only:** the
Windows procedure's result checks (step 6, now structured checks of
`results.json`, with exact counts where the test design fixes them)
and its packaging (step 7, no
deletion or overwriting, 53 required files checked by path, verified
zip) were rewritten and tested offline. The status wording was dated.
Patch 0018's seven context-line whitespace warnings are recorded
(`F3_A_DESIGN.md` §14.14).

**Unchanged:** no production, SDK, harness or test change; F3 open
pending the Windows validation and your acceptance; gate 2b accepted;
gate 2c blocked; H11, C25, C27 and C28 open; C26 tracked separately;
patch 0017 reserved; the GPL provenance review remains a release
blocker. The Windows run had not been made when this section was
written (19 December 2026). Details: `F3_A_DESIGN.md` §14.

### 17.27 F3-A Windows validation accepted; F3 closed (19 December 2026)

**F3 is CLOSED** under F3A-7, within its approved scope, by your decision
D-F3W-1 (19 December 2026). You accepted revision 2 of the F3-A Windows
completion report as the technical closure record; it is archived
unchanged in `test-results/goo-4.4.3-windows-f3a/`.

**The Windows run** (acceptance item A13), made with
`WINDOWS_M2P2_F3A.md` Steps 1–7 on Goo Engine 4.4.3, Krom on the NVIDIA
GeForce RTX 5070 Laptop GPU:

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy | Exit code |
|---|---|---|---|---|---|---|---|
| 5,845 | 0 | 1 (documented) | 110 | 240 | 0 | 0 | 0 |

- **SDKs:** `FuzionSDK-f3a`, built from `main` at `b7584c2` with patches
  0001–0016 and 0018 (17 patches); previous SDK `FuzionSDK-si-2b`; test
  code `b7584c2`. Patch 0017 stays reserved for D29(b1).
- **Checks:** the committed §6 required groups, 56 of 56 (recomputed
  independently in Python). The 476 F3 checks have the same ids and
  statuses as in both accepted Linux suites. All 5,359 checks that passed
  in gate 2b R2 still pass, none removed, the same 110 expected-failure
  ids. The one skip is the documented
  `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic`.
- **D21:** cmft's OpenCL recorded off in all 450 exports; 3,135 of 3,135
  radiance maps byte-identical in 293 export pairs.
- **A9 (previous-SDK identity):** 147 of 147 pass under the existing
  rules. **Raw byte identity holds for 9 of 147;** the other 138 differ
  only in JPEG comment (stamp) metadata of one env-map file, which the
  existing allowance accepts. The two figures are kept apart.
- **C27:** all 36 A4 cached comparisons record C27-A 1, C27-B 24 and
  C27-C 0. All three classes are reported; only A and B occur. The
  F3A-10 conditions are met.
- **A8:** 833 material signatures on Windows, against 820 (Linux 4.4.0)
  and 821 (Linux 4.5.17): differences of 13 and 12. The check passes by
  the same rule on all three.
- **C25:** handler recursion was observed on Goo in every packaged F3
  export log, on both SDKs. Complete `RecursionError` tracebacks: 259 in
  the 12 `FuzionSDK-f3a` logs, 259 in the 12 `FuzionSDK-si-2b` logs and
  8 in the stock `f3_nested` log (3 to 50 per log). Traceback header
  occurrences, incomplete ones included, number 4 to 71 per log. The
  Linux records have none. The F3 acceptance outcomes agree across the
  tested platforms; the comparison does not isolate C25 experimentally,
  and no claim is made that C25 had no effect. D-11 and H11's
  classification of the incomplete headers are unchanged
  (`H11_RESULTS.md` §16).
- **A15 (informational, D-F3W-4):** the Windows Goo-free total-export
  medians are about 102.476 ms (`FuzionSDK-f3a`) and 86.642 ms
  (`FuzionSDK-si-2b`), 15.834 ms apart, a ratio of 1.183 over the 1.10
  review flag; cause not established. The two SDKs wrote the same file
  counts, but the timed exports were not byte-compared. The A15 record
  holds no power, thermal or background state. The controlled Linux A15
  results (§17.26) do not transfer to Windows. No further performance
  investigation is authorised or required for F3's closure.

**Your decisions (19 December 2026):**

| Decision | Outcome |
|---|---|
| **D-F3W-1** | **Approved.** F3-A technical validation accepted; F3 closed under F3A-7 with the documented scope limitations. `FuzionSDK-f3a` is the accepted SDK baseline; `FuzionSDK-si-2b` is kept as the previous accepted baseline; the stable AV TEST installation is unchanged |
| **D-F3W-2** | **Option (a):** sanitized evidence only in the repository; the original Windows ZIP kept privately; both hashes and the sanitization provenance recorded separately |
| **D-F3W-3** | P1–P4 approved in principle; the exact text was reviewed and amended before it was applied (below) |
| **D-F3W-4** | **Approved.** The Windows Goo-free ratio of 1.183 is an informational item, cause not established |

**F3A-7's limitations, as dispositioned at closure:** the running game's
reload after a live patch (F3A-5) and light-mode signatures stay outside
F3's scope and untested; F3A-9's identical-content rewrites are an
accepted limitation (A6 shows one on Windows, as on Linux). Manual Krom
viewing was not needed (F3A-4) and not done.

**How the run was made** (your reports; the scripts as supplied are in
the archive's `procedure-scripts/`, with their provenance):
- Step 1 checked the machine. Step 1b found the Windows checkout with a
  fetch refspec limited to `claude/gifted-franklin-lva7e6`, a detached
  HEAD and no local `main`.
- Step 2 fetched `main` by explicit refspec, created `main` with no
  upstream and switched to it; the configuration was unchanged.
- Step 3 built `FuzionSDK-f3a` and verified it; Step 4 checked the
  prerequisites; Step 5 ran the suite (exit code 0, 1 h 29 min).
- Step 6: the committed §6 block stopped on `results.json`'s empty-string
  keys; a copy differing only by `-AsHashtable` gave 56 of 56. Step 7
  packaged the evidence (COMPLETE, 53 of 53).
- No executed script bytes or complete console transcripts were returned;
  the supplied hashes do not establish exactly what ran.

**Procedure corrections P1–P4** (D-F3W-3; `WINDOWS_M2P2_F3A.md`; the
corrected text is delivered in its own commit, after this one): P1, the §6
parse with `-AsHashtable`; P2, §7 keeps `results.json`'s top-level JSON
type, checks each case's `id` and `status`, and marks the package
`INCOMPLETE` when the file or a case is unusable, when an `id` repeats,
when a failed A9 check's scene name is not a simple file name, or when a
failed A9 check's export logs are missing, and lists them; the logs of
valid failed A9 checks are still packaged, and every copy stays inside the
results and staging folders; P3, three stock C10 `stderr.txt` files are
the expected additional records for this validated configuration, the
count covers every additional record, and any other `stderr.txt` needs
review against its contents and location; P4, one fail-safe block that
fetches `main` by explicit refspec with `--refmap=`, refuses refs that
differ from `main` or `origin/main` only in letter case and ignored files
in the way of local `main`'s or the target's tree, compares ref
identities case-sensitively, and only fast-forwards.

Where they ran: the corrected §6 block (P1) appears verbatim in the
supplied Step 6 script as its `-AsHashtable` fallback, which you reported
running on Windows with the accepted result (56 of 56 groups). That is a
user-reported execution, not verified executed bytes. The revised
procedure as a whole, and P2–P4, were tested offline only (K1 and K1a,
PowerShell 7.7.1 and Git 2.43.0 on Linux) and have not run on Windows.

Offline results: P1, the committed block stops on the archived Windows
`results.json`, the corrected block reads it (56 of 56 groups, required
checks passed), and on the three result files both can read their output
is byte-identical. P2/P3: 46 of 46 packaging cases behaved as expected:
two clean folders, nine unusable-`results.json` cases (a one-element
top-level array included), thirteen with unusable or repeated case
records, four unsafe A9 scene names, three failed-A9 cases, three with a
malformed or unsafe record beside a valid failed A9 case (its logs still
packaged), a mutation in which the containment check alone stopped a path
traversal, the existing zip refused, nine negative-control runs of the
committed and K1 blocks, and the committed block on a clean folder. The
corrected block repackages the 56 archived evidence files byte for byte.
P4: 47 of 47 cases behaved as expected, covering a local `main` absent,
equal, behind, ahead or diverged, failed and ineffective switches (one
landing on a branch named `Main`), a failed fetch, a wrong or rewritten
remote target, dirty and busy checkouts, configured fetch mappings, refs
differing only in letter case, twelve ignored-file cases (exact,
file-to-folder and folder-to-file collisions in local `main`'s tree and
the target's, a letter-case collision, Unicode and spaces, and two with
no collision), and the unmodified block on a clone of this repository.
44 of the 47 cases record their ignored files and work tree; the other
three (a folder that is not a repository, an unset `$Repo`, and the
unmodified block on this repository's history) have no such record. In
all 44, every ignored file was unchanged byte for byte, and in all 30 of
them that stopped, the whole work tree was unchanged. The four commands
first proposed reproduce both issues you first reported. The review of
the K1 text (ChatGPT, as you reported) found further gaps; the K1 text,
run on the same inputs, shows each one in 17 negative controls: it
destroyed ignored files (five cases), let a configured mapping move
another ref (three), moved a branch named `Main` (two), accepted a
`Main` branch, reported COMPLETE for three unusable records and a
repeated `id`, dropped a valid failed A9 check's logs, and copied a file
outside the staging folder. V10 found two defects in the new P4 text,
both corrected before this record: symbolic refs were compared by target
object, and a stop message was misworded.

**Evidence:**
- `test-results/goo-4.4.3-windows-f3a/`: the sanitized derivative's 58
  files unchanged (ZIP SHA-256
  `816f6335966dc1cbfe2773df91001572ab5bd403c70d63135f23498facfbc6e3`,
  1,560,045 bytes), the accepted report, the review's tools and outputs,
  and the Step 1–7 scripts. ChatGPT produced the derivative from your
  original Windows ZIP, as you reported, replacing 1,928 occurrences of
  the Windows profile path with `%USERPROFILE%` in 50 files.
- The original Windows ZIP (SHA-256
  `e1ed1243a16c3f82f1f060a853010360f450dec7ecd5905d91d28f76ac89cb56`,
  1,716,397 bytes) is kept privately. Its hash, its manifest and the
  seven unaffected files' identity were verified externally (ChatGPT, as
  you reported), not by Claude.
- `test-results/f3a-11-linux/`: the two accepted corrected Linux suites'
  `results.json`, `RESULTS.md` and `junit.xml` (§17.25, §17.26).
- `test-results/f3a-a15-linux/`: the A15 report r3, its tables, the
  analysis and the run summaries (§17.26).
- Each of the three folders has `.gitattributes` (`* -text`), so a
  checkout with `core.autocrlf=true` keeps the archived bytes. The larger
  raw packages stay outside the repository (`F3_A_DESIGN.md` §14.12).

**What the Windows results do not establish:** the running game's reload
after a live patch; a controlled Windows timing comparison or byte
identity of the A15 timed exports; which signatures make up A8's
differences of 13 and 12 (and the extra A11b material); the effect of C25
on F3-A.

**Gate 2c:** eligible for separate authorisation; not authorised, and
nothing for it has started. Requirements stated at closure (not a Gate
2c plan) are in `SHADER_INFO_PLAN.md` and `F3_A_DESIGN.md` §15.7.

**Unchanged:** gate 2b accepted; H11, C25, C26, C27, C28 and D29 keep
their dispositions (C27 tracked separately, C28 a candidate); patch 0017
reserved for D29(b1); D23 and D24 pending; C20's perspective-camera cases
open; AV TEST deferred, not waived; the GPL provenance review a release
blocker, now including patch 0018 and the F3-A engine code. Details:
`F3_A_DESIGN.md` §15.
