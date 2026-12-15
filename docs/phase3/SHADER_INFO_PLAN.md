# Fuzion Engine — Shader Info implementation plan (M2 part 2, step 2)

Status: **reviewed; D25 and D26 approved, 15 December 2026. Gate 2a:
CLOSED** (15 December 2026; Windows R2 with 0 failures on the Fuzion SDK and
your manual Krom record; `M2_STATUS.md` §16.12, §16.13). Run 1 was not
accepted (15 failures: the D25 light-group warning and H10, both fixed and
resolved in R2; §16.9). As built: §5.5. **Gate 2b (D26) authorised; its
implementation plan and acceptance criteria are in §14, for your review
before any code or SDK change.** Gate 2c waits for gate 2b. No SDK patch has
been needed so far. Authorised on 15 December 2026 as the next Phase
3 task, after Toon BSDF (D18) and the C20 World background (D19/D20) were
closed (`PHASE3_PLAN.md` §9.11). Each step below is its own implementation
commit with its own tests and its own Windows acceptance run.

This plan reviews `PHASE3_PLAN.md` (§1.1, §3.5, §5, §6, §7, §9.8) against
Goo Engine 4.4.3's source and sets out, for your review:

- the exact scope (§2), split into three gates (§2.2);
- the relationship to the existing Goo-node material pipeline (§3);
- the compatibility requirements (§4);
- the design (§5), tests and negative controls (§6) and acceptance criteria
  (§7) of each gate;
- performance (§8), the Windows procedure outline (§9), limitations kept in
  the compatibility matrix (§10), provenance (§11) and risks (§12);
- the decisions needed (§13).

Two findings from this review change the earlier plan (§1.4, §1.5): Goo's
own light-group script rewrites every group bit on load, on render and on
each edit, and it numbers the groups in an order that changes between
Blender sessions.

---

## 1. What Goo Engine 4.4.3 does

Read for behaviour, not copied (§11). Files: `nodes/shader/nodes/
node_shader_shader_info.cc`, `gpu/shaders/material/gpu_shader_material_
shader_info.glsl`, `draw/engines/gooengine/shaders/closure_eval_surface_
lib.glsl` (`calc_shader_info`, `calc_self_shadows_only`), `lights_lib.glsl`
(`light_attenuation`, `light_shadowing`, `sample_cascade_shadow`,
`sample_cube_shadow`), `eevee_lights.cc`, `eevee_shaders.cc`,
`scripts/startup/goo_engine_light_groups.py`.

### 1.1 The node

`ShaderNodeShaderInfo` (legacy enum name `SHADERINFO`), an input node.

| | Socket | Type | Unlinked default |
|---|---|---|---|
| In | WorldPosition | vector | the shaded point's world position |
| In | Normal | vector | the shaded point's world normal |
| Out | Diffuse Shading | colour | |
| Out | Cast Shadows | float | |
| Out | Self Shadows | float | |
| Out | Ambient Lighting | colour | |
| Out | Half-lambert factor | float | |

Properties: `use_own_light_groups` (shown as "Light Groups"),
`light_group_bits` and `light_group_shadow_bits` (four 32-bit integers
each, default `(0, 0, 0, 1)`, not animatable). Without Use Own Light Groups
the node uses the material's `light_group_bits` and
`light_group_shadow_bits`.

### 1.2 The outputs

One loop over every light in the scene (Goo's legacy engine has no light
culling). A light is skipped entirely unless its groups share a bit with
the node's (or material's) light groups. For the lights that remain:

| Output | Goo computes | Notable |
|---|---|---|
| Diffuse Shading | `Σ l_color · l_diff · light_diffuse(N, L)` | **No visibility**: no shadow, no spot cone, no distance window. Area lights count only on their front side |
| Cast Shadows | `1 − Σ(1 − vis · contact) · w / max(Σw, 1)` | Only lights that also share a bit with the shadow groups enter the sums. `w = max(l_color) · l_diff`, where `l_color` already holds colour × power × shape factor, so `w` is in Goo's radiance units. `vis` includes the spot cone, the distance window and the shadow map, so the area outside a spot's cone counts as shadow. A light with no shadow map still contributes its cone and window |
| Self Shadows | `1 − Σ(1 − shadow) · w / max(Σw, 1)` | Same lights and weights as Cast Shadows, but the shadow-map term alone: no cone, no window, no contact shadow; 1 for a light without a shadow map |
| Ambient Lighting | the world's diffuse lighting at N | Not multiplied by albedo or AO |
| Half-lambert factor | `Σ (0.5 · N·L + 0.5)` | A **sum** over the lights in the light groups, not an average; no cone, no shadow, no window; the sun's L is its direction |

These look like accidents (the outside of a spot cone is "shadow", the
weighting floor of 1 dilutes dim lights' shadows, Half-Lambert exceeds 1
with two lights), but they are what Goo renders and what toon materials
are tuned against, so Fuzion reproduces them as they are (as
`PHASE3_PLAN.md` §1.1 already decided).

### 1.3 Shadow ID changes both shadow outputs

`Material.check_shadow_id` (Goo's per-material Shadow ID option) compiles
the material with `USE_SHADOW_ID`. Then each shadow-map lookup also reads
an ID layer: Cast Shadows ignores shadow the object casts on itself, and
Self Shadows keeps only that shadow. **Without the option, Self Shadows is
exactly the shadow-map term above**, so it can match Goo before Shadow ID
exists. With the option on, both Cast Shadows and Self Shadows differ until
Shadow ID is built (step 4, D12). (`PHASE3_PLAN.md` §3.5 said Self Shadows
would equal Cast Shadows until then; that is superseded, see §5.3.)

### 1.4 Goo's light-group script rewrites the bits

Users do not edit the bits. Goo's startup script
`goo_engine_light_groups.py` gives lights, materials and Shader Info nodes
named groups (`light_groups.groups`, each with Ignore Shadows; Use Default
Group; Ignore Default Group Shadows) and **recomputes every owner's bits
from the names** on file load, on render start and on every depsgraph edit
of a material or light (`load_post`, `render_init`,
`depsgraph_update_post`). The default group is bit 0 of the last word,
hence `(0, 0, 0, 1)`, in the script of the four Goo branches checked
(`goo-engine-v4.4-release`, `goo-engine-v4.3-release`, `goo-engine-main`,
`light_groups_fix_mac`: `mask = 1 << ((bit + 1) % 32)`, default group 127).

*Added after gate 2a's Windows run 1 (15 December 2026):* your Goo Engine
4.4.3 build stored the default group as `(0, 0, 0, -2147483648)` (bit 31 of
the last integer, read back signed) and the first named group as bit 0 of
the first integer, which is what `mask = 1 << (bit % 32)` gives. Its script
numbers bits one place lower: **confirmed in gate 2a R2**, where the script
your build loads (`4.4\scripts\startup\goo_engine_light_groups.py`) has
`SIZEOF_INT = 32` and `mask = 1 << (bit % SIZEOF_INT)` (`M2_STATUS.md`
§16.12). Inside Goo either form works, because its
shader only tests whether two owners share a bit. So **the stored bits
depend on the build** as well as on the session (§1.5), and only the named
groups and the two default-group settings are reliable. Gate 2a's D25
warning was corrected to read them (`M2_STATUS.md` §16.9).

Consequence for tests: bits written directly by a script (as the local
work-in-progress scenes do, §5.4) are overwritten in Goo as soon as Goo
syncs. The Goo reference renders would then use different groups from the
ones Fuzion exported. **Test scenes must author groups through Goo's named
groups**, and a check must confirm that the bits Goo rendered with share
bits exactly as the exported ones do.

### 1.5 The bit order changes between Blender sessions

The script numbers the distinct group names in the iteration order of a
Python `set`. Blender's embedded Python uses Python's default configuration
(`bpy_interface.cc`; no fixed hash seed), so string hashes, and with them
that order, change from one Blender session to the next. Five runs of the
same four-name set in Python gave five different numberings. Inside one
session every owner is renumbered consistently, so Goo's rendering is
unaffected; but the stored bits, and anything exported from them, can
differ between two exports of the same file. Read from the source and
shown in plain Python; not yet observed in a Goo session (gate 2b checks
it). Unless handled (D26), projects with named groups would not export
reproducibly, and their identity comparisons would fail at random.

---

## 2. Scope

### 2.1 In scope

- The Shader Info node in the Armory runtime, forward and deferred
  projects, all five outputs, with Goo's formulas and quirks (§1.2).
- Its light groups: the material's groups as the node's default, and the
  node's own groups with Use Own Light Groups, for lighting and for
  shadows. Lights' group bits are exported with the Fuzion light data.
- Self Shadows for materials without Shadow ID.
- Static, moving-light and skinned objects; JSON and binary scene data.

### 2.2 Three gates, in this order

Shader Info, per-node light groups and Self Shadows each pass their own
acceptance gate, as you set on 15 December 2026:

| Gate | Delivers | Interim behaviour until a later gate (D25) |
|---|---|---|
| **2a. Shader Info** | Diffuse Shading, Cast Shadows, Ambient Lighting, Half-lambert factor; every light in the scene counts (all in Goo's default group) | A linked **Self Shadows** output gives 1.0 (no shadow) and the export warns, naming the material, until 2c. **Non-default light groups** on a light, the material or the node (or Use Own Light Groups) are not applied: every light counts, and the export warns, naming them, until 2b. Both are listed as *Not implemented* in the matrix, never as approximations |
| **2b. Light groups in Shader Info** (per-node and material groups) | Lights' group bits in the light data; the material's groups as the node's default; Use Own Light Groups for light and shadow groups; deterministic bits (D26) | Material groups that should mask a material's **own** BSDF lighting and shadows stay M3: the export warns, naming the material and lights (`PHASE3_PLAN.md` §3.6) |
| **2c. Self Shadows** | Self Shadows exactly as Goo computes it without Shadow ID | Materials with Shadow ID on: both shadow outputs are reported, naming the material, until step 4 (D12) |

Shadow ID itself (step 4, `PHASE3_PLAN.md` §9.8) stays last and is not
part of this plan.

### 2.3 Out of scope here (stay in the compatibility matrix)

| Item | Status | Where |
|---|---|---|
| Material light groups masking a material's BSDF lighting and shadows (Light Groups rows) | Not implemented | M3 |
| Light Info | Not implemented | M3 |
| Shadow ID (and with it Self Shadows/Cast Shadows for Shadow-ID materials) | Not implemented | Step 4, D12 |
| More than one sun | Not implemented (C8; warned) | Optional later |
| Area lights | Approximated as point lights (warned) | 0.4 |
| Soft shadows, contact shadows | Not implemented; off in parity scenes | 0.4 |
| More than 16 lights | Limit of D8, warned | — |
| Ambient Lighting for non-uniform worlds | Close, not exact: Armory's 9-coefficient irradiance vs Goo's world probe | Measured, reported |
| Shader Info driving opacity in the shadow pass | Not implemented: outside lit passes the outputs are constants (§5.1) | Later |

Nothing is removed from the matrix; rows change only from measured
results.

---

## 3. Relationship to the existing Goo-node material pipeline

Shader Info joins the pipeline Shader to RGB built in M1, and every piece
it needs has already passed Windows acceptance:

| Stage | Existing piece (validated) | What Shader Info adds |
|---|---|---|
| Node translation | SDK patch 0003 (extension node table) and Fuzion's `nodes/` parsers (Twirl, Shader to RGB, Toon) | `nodes/shader_info.py`, registered for `SHADERINFO` |
| Material classification | `litnodes.py`: lit-node materials (Shader to RGB) are lit inside the graph; Goo-node projects contain any translated Goo node | `SHADERINFO` becomes a lit-node type and a Goo-node type (§3.1) |
| Lighting in the graph | `lighting.py` + `fz_lighting.glsl` (M1): Goo's light units (D7), the sphere integral, spot cone, distance window, every light up to 16 (D8, D13 patch 0012) | `fz_shader_info`, a second, smaller loop over the same lights, added only to materials with a Shader Info node |
| Shadows | M2 part 1: Armory's shadow maps with Goo's bias, per-light shadow data (patches 0011, 0013; `fz_shadows.glsl`, `fuzion.Lights`) | Read as they are for Cast Shadows and Self Shadows |
| World | `worlds.py` (M1): a uniform world's colour × Strength as `fz_ambient` | Ambient Lighting = `fz_ambient(N)` |
| Light data | patch 0007 (`export_light` hook, extra light fields), `fuzion.Lights` uniforms | 2b: each light's four group words (`fz_groups_0..3`, only when not Goo's default) and their uniforms |
| Forward drawing in deferred projects | patch 0008, 0009 (`fz_forward` pass) | Nothing new: Shader Info materials are lit-node materials |
| Culling | D15, patch 0013 | Nothing new |

### 3.1 What changes for a project that contains Shader Info

- Stock Armory today reports "material node type SHADERINFO not supported"
  and exports constant zeros for every output (`cycles.py`). So any project
  with Shader Info already exports differently from what Goo shows.
- With Fuzion, a material whose active output reaches a Shader Info node
  becomes a **lit-node material**: the whole material is lit by the Fuzion
  library in Goo's units (D7) and, in deferred projects, drawn in the
  forward pass (D1).
- The project becomes a **Goo-node project**: Toon BSDF materials in it are
  drawn as Goo draws them (D18), and the C18 and C20 settings become
  available (still off by default).
- Nothing changes in projects without a Shader Info node (or another Goo
  node): no new code, uniform or define is added to them.

No SDK patch is expected: the node is parsed through the existing
extension point, and the group words travel as extra light fields read by
Fuzion's own runtime code (the local prototype reads them without
declaring them in Iron). If a patch turns out to be needed, it is proposed
first, as its own decision.

---

## 4. Compatibility requirements

1. **Goo-free projects stay byte-identical to stock Armory**, AV TEST
   included (its own check stays deferred, not waived, until it exists).
   Checked by the identity corpus on every run.
2. **Existing Fuzion output does not move.** Every scene the suite already
   exports must be byte-identical between the new SDK and the last accepted
   one (`--previous-fuzion-sdk`; for 2a, `FuzionSDK-c20-0016`), including
   every existing lit-node, Toon, C18 and C20 scene. This proves that
   adding Shader Info changes nothing in materials that do not use it.
3. **Projects with light groups but no Goo-specific node stay stock** until
   M3 (D11 is M3's): a negative-control scene checks this in 2b.
4. Perspective and orthographic cameras, Play in viewport, gameplay
   checks, the C18 and C20 settings and D21 behave as accepted.
5. The original ArmorySDK, Goo Engine and the validated SDK folders
   (`FuzionSDK-m2`, `-c18`, `-toon-0015`, `-c20-0016`) are not modified;
   each gate builds a new SDK folder.
6. Desktop (Krom) first; HTML5 secondary (D4).

---

## 5. Design

### 5.1 Gate 2a: the node and four outputs

- `nodes/shader_info.py` parses the node. The first output parsed in a
  material writes one call to `fz_shader_info(P, N, ...)`; the other
  outputs read its results, so the loop runs once per node and pixel.
  WorldPosition and Normal default to the shaded point and normal; a
  linked normal is normalised, as in Goo.
- Outside the material's lit passes (shadow map, depth pre-pass, vertex
  shaders) the outputs are constants: no light, no shadow (1.0), no world
  light. Documented limitation (§2.3).
- `lighting.add_shader_info` generates `fz_shader_info` for the project's
  light mode (`_Sun`, `_SinglePoint`, `_Clusters`) and shadow layout, from
  the same pieces as `fz_direct`: `fz_sun_diffuse` / `fz_point_diffuse`
  (Diffuse Shading), `fz_spot_mask` and `fz_distance_window` (Cast
  Shadows' visibility), the M2 shadow lookups, and
  `w = max(colour in Goo's units)`.
- `litnodes.LIT_NODE_TYPES` and the node table gain `SHADERINFO`.
- Warnings (D25): Self Shadows linked; any non-default group or Use Own
  Light Groups.

### 5.2 Gate 2b: light groups in Shader Info

- **Data.** `lights.light_values` writes `fz_groups_0..3` (signed 32-bit
  integers, scalars so JSON and ArmPack both keep every bit) only when a
  light's groups differ from Goo's default; `fuzion.Lights` supplies them
  as `_fzSunGroups`, `_fzPointGroups` and `_fzLightGroups` (per clustered
  light, at Armory's light index), each word split into two exact 16-bit
  halves. A light without the fields is in the default group.
- **Shader.** The node's groups (its own, or the material's) are
  compile-time constants; `fz_in_groups` tests a light against them, and
  the shadow sums use the shadow groups, exactly as in §1.2.
- **Deterministic bits (D26).** In Goo, the exporter derives the bits from
  the named groups in a fixed order (sorted by name; the default group at a
  fixed bit of Fuzion's own choosing, not Goo's, whose position differs
  between builds, §1.4), not from the stored bits, whose numbering changes
  per session (§1.5). Only *which owners share a group* matters at run
  time, and that is unchanged. The check against the stored bits compares
  which owners share a bit, never bit positions. It then checks the result against the stored
  bits: if they share bits differently (bits not yet re-synced by Goo), it
  warns and uses the named groups, which is what Goo renders after its next
  sync. Where no named groups exist (stock Blender, or bits set by a
  script) the stored bits are used as they are.
- The warning for material groups that Goo would apply to the material's
  BSDF lighting (M3) is kept from the prototype.

### 5.3 Gate 2c: Self Shadows

- `selfSh = 1 − Σ(1 − shadow) · w / max(Σw, 1)` over the same lights and
  weights as Cast Shadows, the shadow-map lookup alone (§1.2).
- Materials with `check_shadow_id` on: a warning names the material and
  both shadow outputs, until step 4. This replaces `PHASE3_PLAN.md` §3.5's
  provisional rule (Self Shadows = Cast Shadows), which would have been an
  unreported approximation for spot lights and distance windows.

### 5.4 The local prototype

A local branch from before the Toon and C20 steps (`wip/shader-info-local`,
never pushed) holds a first version of all three gates: the parser, the
GLSL generator, the light-group data and runtime uniforms, unit tests and
scenes. It will be rebased onto `main`, reviewed and split into the three
gate commits. Nothing from it is on `main` or in any SDK. Two things in it
change: its scenes write group bits directly, which Goo would overwrite
(§1.4), and it reads stored bits, which are not reproducible (§1.5).

### 5.5 As built (gate 2a, 15 December 2026)

Gate 2a was written fresh on `main` (after Toon and C20), using the local
prototype only as a reference; the prototype's light-group data and
runtime uniforms are **not** in this commit (gate 2b).

- **As planned:** the four outputs and their rules (§1.2, §5.1), one
  `fz_shader_info` call per node, generated per light mode from `fz_direct`'s
  pieces, `fz_direct`'s own output unchanged (a unit test compares all 110
  light modes with the C20 version), no SDK patch.
- **D25 as approved:** each fallback gives an export warning naming the
  material and the Shader Info node, once per export. The light-group
  warning is **conservative**: gate 2a does not evaluate groups, so it
  appears for every Shader Info node that uses a light-loop output while
  the node, its material or any light has non-default group settings, and
  says the result "can differ from Goo", not that it does. It lists what is
  not applied (the node's own groups, the material's groups, each light
  with its named groups).
- **Scenes:** the plan's §6.1 scenes map to `lit_s2r_info`,
  `lit_s2r_infospot`, `lit_s2r_infowindow` (also the no-shadow case),
  `lit_s2r_infodim`, `lit_s2r_infomany` (forward and deferred; the deferred
  scenes are binary, the plan's binary variant), `lit_s2r_inforig_forward`,
  `lit_s2r_infoenv_forward` (measured only), four `info_fallback_*` export
  scenes and twelve `perf_info_*` scenes. Toon and ambient materials are
  inside `lit_s2r_info` rather than separate scenes; its world has Strength
  2 (C21 coverage, `M2_STATUS.md` §16.6).
- **Material scales** were lowered so that no material clips to white in
  any state (§6.1's comparisons would otherwise run partly on clipped
  pixels).
- **Negative controls:** the four rules of §6.1 plus a fifth, the World's
  Strength ignored.
- **Previous SDK:** every scene that existed before gate 2a is compared
  with `FuzionSDK-c20-0016` (105 scenes), with one narrow allowance in the
  node-coverage scene (`M2_STATUS.md` §16.3).

---

## 6. Tests and negative controls

All scenes run forward and deferred unless stated, with the parity
settings of `REFERENCE_RENDER_SETTINGS.md` (soft and contact shadows off,
uniform world) and D21 on. Each Shader Info output is shown as an image
through an Emission shader (an output × a fixed scale), the usual Goo
setup.

### 6.1 Gate 2a

| Scene | Contents | Checks |
|---|---|---|
| `lit_info_*` | Five spheres over a ground, one material per output, sun + point + spot, shadows on; states: authored, light moved, light recoloured, sun turned | Per output: GLSL vs analytic, Krom vs analytic, Goo vs analytic, Krom vs Goo |
| `lit_info_spot_*` | A spot whose cone covers half the ground | Outside the cone: Diffuse Shading lit, Cast Shadows dark (Goo's quirk) |
| `lit_info_window_*` | A point light with Custom Distance, the ground beyond it | Beyond the window: Diffuse Shading lit, Cast Shadows dark |
| `lit_info_dim_*` | Lights with total `w` below 1 | Cast Shadows never reaches 0 (the `max(Σw, 1)` floor) |
| `lit_info_noshadow_*` | One light without shadows | Cast Shadows from cone and window only |
| `lit_info_toon_*` | Half-lambert factor and Diffuse Shading → two-stop constant Color Ramp; also Shader to RGB in the same material | Share of pixels on the wrong side of the threshold |
| `lit_info_ambient_*` | Uniform world (gating); an environment-image world (measured, INFO) | Ambient Lighting |
| `lit_info_rig_forward` | The skinned rig with a Shader Info toon material; pose held, light moved | Krom vs Goo |
| `lit_info_binary` | One scene exported as binary (ArmPack) | Same image as JSON |
| `lit_info_many_*` | 16 point lights | Every light contributes to Diffuse Shading and Half-Lambert |

**Negative controls (must fail or must stay stock):**

- Stock Armory reports Shader Info as not supported and draws zeros
  (`shaderinfo.stock_rejects`; the stock runs are expected failures).
- Unit tests on the analytic reference: a version that shadows Diffuse
  Shading, ignores the spot cone in Cast Shadows, averages Half-Lambert,
  or divides by Σw instead of `max(Σw, 1)` must fail the comparison of the
  same scenes.
- A material without Shader Info in a Shader Info project: its generated
  shader contains no `fz_shader_info` (generated-shader check).
- Warnings: a linked Self Shadows output and a non-default group each
  produce the D25 warning, checked in the export log.
- Regression: the identity corpus (stock = Fuzion for Goo-free projects),
  every existing scene identical to `FuzionSDK-c20-0016`, all gameplay and
  runtime checks.

### 6.2 Gate 2b

| Scene | Contents | Checks |
|---|---|---|
| `lit_info_groups_*` | Sun, point, a second point and a spot in different named groups; materials with their own groups; one node with Use Own Light Groups (a subset of lights, and a different subset for shadows); one Ignore Shadows group; more than 32 named groups in all, so that some fall on a word's sign bit and in a second word | Krom vs Goo and vs analytic per output; each light appears exactly where its groups allow |
| `identity_groups_only_*` | Named light groups on lights and materials, no Goo-specific node | Byte-identical to stock (until M3) |
| Group bits in Goo | The bits Goo rendered with (recorded after Goo's own sync in the reference-render session) | They share bits exactly as the exported ones do |
| Reproducibility | The same scene exported twice, in two Blender sessions | Byte-identical (D26) |

Unit tests: the 16-bit split and the sign bit, default groups omitted from
the light data, the share test, canonical numbering independent of the
input numbering, the stale-bits warning, JSON and ArmPack round trips of
the group fields.

### 6.3 Gate 2c

| Scene | Contents | Checks |
|---|---|---|
| `lit_info_self_*` | An object that shadows itself (a torus or an L-shape) and a second object casting onto it; sun and spot, one light without shadows; a spot whose cone leaves part of the object | Self Shadows: Krom vs Goo and vs analytic; outside the cone Self Shadows stays lit while Cast Shadows is dark; the light without shadows gives 1 |
| `lit_info_shadowid_*` | A material with Shadow ID on | The export warns for both shadow outputs (not implemented until step 4); the image is measured and reported, not gated |

### 6.4 Local testing (Linux) and its limits

Stock Blender 4.4.0 and 4.5.17 have no Shader Info node and no light-group
properties, so the local suite uses a Python stand-in node with the same
sockets and stand-in group properties, as it does for Twirl, and sets the
bits directly. The GLSL checks, analytic references, generated-shader,
identity and unit checks run here. The Goo-side paths (named groups, Goo's
sync, Goo renders, Krom) run only on your machine.

---

## 7. Acceptance criteria (each gate)

A gate is accepted only on a full Windows run with:

1. **0 failures on the Fuzion SDK** and no unexpected stock failure.
2. Every gating image comparison within `PHASE3_PLAN.md` §6.4: mean ΔE_OK
   × 100 ≤ 1.0 and at most 1 % of pixels over 2; Cast Shadows and Self
   Shadows with the shadow-edge band rule. Expected: Diffuse Shading and
   Half-Lambert exact within float precision; Ambient exact for a uniform
   world; Cast and Self Shadows close (Armory's PCF), as `PHASE3_PLAN.md`
   §7 states.
3. Toon thresholds: fewer than 0.5 % of pixels on the wrong side of a
   constant ramp's threshold, outside shadow edges.
4. Every scene in forward and deferred; the skinned and binary variants
   passing.
5. The negative controls in §6 behaving as stated.
6. The identity corpus and every comparison with the previous SDK
   byte-identical; D21 checks passing (`sdk.cmft_mode`,
   `regression.radiance_maps_reproducible`).
7. The original and previous SDKs unchanged (`sdk.original_unchanged`,
   `sdk.previous_fuzion_unchanged`).
8. Frame times recorded on the RTX 5070 Laptop GPU, with the GPU Krom used
   identified (§8).

Measured but not gating, and listed as such: Ambient Lighting under a
non-uniform world; Shadow-ID materials.

---

## 8. Performance

Shader Info adds a second light loop to the materials that use it (one per
node). New `perf_info_*` scenes measure, forward and deferred, at 1, 4 and
16 lights with a shadowed sun: a Shader Info toon material against the
same scene with a Shader to RGB toon material (M1's loop only), vsync off,
with `perf.info_cost` reporting the difference and the GPU. No pass mark is
proposed; the numbers go into the performance record, as for D15 and C20.

---

## 9. Windows procedure (outline)

One run per gate, written out in full with each gate's commit
(`WINDOWS_M2P2_SI_2A.md` and so on), as before:

1. Merge the gate's commit into `main`.
2. Build a new SDK folder from it (`C:\Fuzion\FuzionSDK-si-2a`, then
   `-si-2b`, `-si-2c`); the existing SDK folders are left alone.
3. Run the full suite with `--cmft-opencl-off` (D21) and
   `--previous-fuzion-sdk` set to the last accepted SDK
   (`FuzionSDK-c20-0016` for 2a, then each accepted gate's folder), results
   to a new folder.
4. Send `RESULTS.md`, `results.json`, `junit.xml`, the Shader Info parity
   images and a note on the Krom windows.

---

## 10. Limitations that stay in the compatibility matrix

The rows `Shader Info (SHADERINFO)`, `Half-Lambert`, `Per-node light
groups`, `Self Shadows` and the Light Groups rows change only from measured
Windows results. Until their gates pass they stay *Not implemented*; the
interim behaviour of D25 is listed as such, never as an approximation that
counts as done. The limitations in §2.3 stay listed with their phases.

---

## 11. Provenance and licensing

- The Fuzion shader code (`fz_shader_info`, group tests) and runtime code
  are **independent rewrites, not clean-room**: I have read Goo's GPL
  `calc_shader_info`, `calc_self_shadows_only`, `light_attenuation`,
  `light_shadowing` and `goo_engine_light_groups.py`. Each new file gets a
  `docs/PROVENANCE.md` entry and is flagged for the legal review before any
  build that ships it. **The GPL provenance review stays a release
  blocker**; nothing in this plan clears it.
- The canonical group numbering (D26) is written from the behaviour
  described in §1.4, in the exporter extension, which is GPL-licensed like
  Armory's exporter; it does not ship in games.
- The tests call Goo's own operators and properties in the Goo session;
  they do not copy Goo's script.

---

## 12. Risks

| Risk | Mitigation |
|---|---|
| A second light loop costs frame time with many lights | Measured at 1, 4, 16 lights (§8); one loop per node, shared by all outputs |
| Goo's sync overwrites test bits (§1.4) | Scenes author named groups in Goo; a check compares Goo's rendered bits with the exported ones |
| Non-reproducible exports from per-session bit order (§1.5) | D26; a two-session export check |
| Changes to `lighting.py` alter existing lit-node shaders | Every existing scene must stay byte-identical to the previous SDK (§4.2) |
| Armory lights one sun only; Goo sums every sun | Existing warning (C8); multi-sun scenes stay out of the gating set |
| Ambient differs for non-uniform worlds | Measured and reported; exact case (uniform world) gates |

---

## 13. Decisions

**D25 and D26 approved on 15 December 2026**, as recommended below. D25 is
built in gate 2a (each fallback is removed only after its own gate passes
validation); D26 is built and validated in gate 2b, not before.

- **D25: interim behaviour between gates.** In 2a, a linked Self Shadows
  output gives 1.0 (no shadow) and non-default light groups are not applied
  (every light counts), each with an export warning naming the material,
  lights or node, until 2c and 2b; both stay *Not implemented* in the
  matrix. Recommended. Alternative: stop the export with an error for such
  materials until their gate (no wrong image, but a project with them
  cannot be built at all in between).
- **D26: deterministic light-group bits.** (a, recommended) derive the bits
  from Goo's named groups in a fixed order, check them against the stored
  bits and warn when they disagree; (b) export the stored bits as they are
  (exports can differ between sessions, and identity checks of group scenes
  can fail at random); (c) run Goo's own resync before reading (still
  session-dependent, and it edits the open file during export).

Nothing in this plan needs an SDK patch. If implementation finds that one
is needed, it is proposed to you before it is built.
