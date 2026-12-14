# Fuzion Engine — Phase 3 M1: analysis of the first Windows run

Date: 13 December 2026. Input: your first M1 Windows run (Goo Engine 4.4.3,
`FuzionSDK-m1`, RTX 5070 Laptop GPU), archived in
`docs/phase3/test-results/goo-4.4.3-windows-m1/`, plus the phase folders
`lit_s2r_atlas_deferred` and `lit_s2r_rig_forward` and the `s2r` comparison
folder you sent.

That run reported 1,072 passed, 4 failed, 79 expected stock failures and
31 informational results. All 4 failures were on the Fuzion SDK. M1 stays
provisional until a Windows retest reports 0 failures on the Fuzion SDK.

§9 covers the retest (`FuzionSDK-m1b`): the four failures above are fixed,
and the two that remained are explained there.

## 1. Summary

| Finding | Kind | Cause | Fixed by | Changes the SDK? |
|---|---|---|---|---|
| `lit_s2r_atlas_deferred`: three changed states captured identical to the authored state; 20.6 mean ΔE_OK against Goo | **Runtime defect in stock Iron (new C14)**, not the test scene or the probe | `LightObject.updateClusters` computes cluster bounds from the camera's field of view. An orthographic camera has none, so every point and spot light was marked culled. With the shadow-map atlas, culled lights are removed from the light array: only the sun lit the scene, and none of the three changed lights reached the shaders | SDK patch **0010** | **Yes** (Iron runtime) |
| `lit_s2r_rig_forward`: 5.25–5.50 % of pixels over threshold against Goo (limit 1 %) | **Fuzion shading differences** (2) plus **one test-scene setting** | (a) Goo shades a flat mesh with the face normals of the *deformed* mesh; GPU skinning rotated the rest normals per vertex. (b) Goo draws both sides of a face; Armory culls back faces by default, and the rig's open column shows its inside | Extension (`lighting.py`) and the rig scene (Two-Sided on); a new exporter notice | No (extension only) |
| A generated vertex shader reads `wposition` before writing it (your ChatGPT lead) | **Genuine stock Armory defect (new C15)** | `make_mesh` writes `eyeDir = eye - wposition;` before `wposition = …` in every forward material's vertex shader | Avoided in lit-node materials (extension). **Not** patched for stock materials (decided, §5) | No |
| Shadowed scenes, INFO only (`shadows_forward` up to 63 % over threshold, `shadowspot` 8.4 %, `shadowpoint` 8.2 %) | Not yet explained | — | The harness now writes Goo, Krom and difference side by side, so the next run shows where they differ | No |

The rig failures and the atlas failures have different causes. Neither one
comes from compositing, the colour transform, the captures or the probe.

## 2. Atlas scene: C14, a stock Iron defect

### 2.1 Evidence

- **The probe was right.** It recorded each state, and Krom drew each state
  (no script exception, normal exit). But every capture was pixel-identical
  to the authored one, and the three states change only point and spot
  lights.
- **The uploaded light data was empty.** The headless report you sent
  records the uniforms the compiled game uploaded for each state: the light
  count `fzLightCount` was **0** and `lightsArray` was all zeros in all four
  states. Your other clustered scenes uploaded 3 lights.
- **Traced in Iron:** I ran the same build here with a trace in
  `LightObject.updateClusters`. Every point and spot light came out with
  `minX = 17 > maxX = 16`, so `culledLight = true` for all three.
- **Why only this scene:**
  - All `lit_s2r_*` scenes use an orthographic camera, so that the analytic
    references are exact.
  - `updateClusters` builds its slice planes from `camera.data.raw.fov`. An
    orthographic camera has no `fov` (Armory's exporter doesn't write one,
    and the Set Camera Type logic node sets it to null), so the planes are
    NaN.
  - **With the shadow-map atlas** (only `lit_s2r_atlas_deferred`),
    `discardLightCulled` removes culled lights from the light array, so no
    point or spot light reached the shaders, and no atlas tile was drawn
    for them.
  - **Without the atlas,** the lights stay in the array but mark no cluster.
    Lit-node materials loop over the array directly, so the other scenes
    were unaffected.
- **Not caused by Fuzion.** Patch 0007 changes `updateLightsArray`, not
  `updateClusters`. The same code is in stock Armory 26.02.
- The 20.6 mean ΔE_OK against Goo follows directly: Goo's render has the
  point and spot lights; Krom's had only the sun.

### 2.2 Fix: SDK patch 0010

`sdk/patches/0010-Cull-clustered-lights-for-orthographic-cameras-Fuzion-C14.patch`
changes only `armory/Sources/iron/object/LightObject.hx`:

- For an orthographic camera, the x and y slices are spaced evenly across
  the camera's ortho extents.
- Every depth slice is marked unless the light lies wholly outside the near
  and far planes. The shaders compute a pixel's depth slice with the
  perspective formula, so no tighter range can be predicted.
- Perspective cameras run the original code, unchanged (a unit test checks
  that every removed line reappears with only one more tab).

With the patch, the atlas scene uploads 3 lights in every state, and the
arrays change with each state.

### 2.3 What C14 leaves unfixed in stock Armory

Stock Armory has no orthographic path in its shaders. In particular, the
GLSL that looks a pixel up in the cluster texture uses the perspective depth
formula. With the near and far planes Armory exports for an orthographic
camera (−999.9 and 999.9, see below), that slice can fall outside the
texture, so **stock** materials in an orthographic clustered scene can still
miss point and spot lights after patch 0010. Fuzion's lit-node materials do
not use the cluster texture, so they are not affected. This is listed in the
matrix (C14, remainder) and was not changed: changing it alters stock
shaders, and AV TEST does not use an orthographic camera.

A related exporter quirk, also unchanged: `extract_ortho` reads the
clip planes from the wrong matrix element, so an orthographic camera exports
near −(far − near) and far +(far − near).

### 2.4 Checks added

- `headless.fuzion.<scene>.uploaded_light_uniforms_match_every_state_c14`:
  in every lit-node scene and state, the uploaded light count equals the
  number of point and spot lights with energy, and each light's position
  and colour × strength match the authored state. It fails on your M1
  report and passes on every scene with patch 0010.
- `unit.LightUniformCheck` (5 tests), `unit.PatchSeries.test_c14_patch_adds_an_orthographic_branch_only`.

## 3. Rig scene: normals and back faces

### 3.1 Evidence

- The ground and the lighting were exact: no pixel over threshold on the
  plane in any state. Only the body differed.
- `tools/parity/rig_normal_model.py` ray-traces the posed rig from the
  phase's `.blend` and shades it with Goo's light model twice:
  - **goo**: flat face normals of the deformed mesh (what Blender shades
    with);
  - **armory**: each vertex normal rotated by its blended bone rotation and
    interpolated (what GPU skinning gives).
- Compared with your Krom captures (640 × 360 = 230,400 pixels):

  | State | Krom vs your Goo render | Krom vs goo model | Krom vs armory model |
  |---|---|---|---|
  | `pose_held` | 5.4093 % | 5.4102 % | 2.1801 % |
  | `pose_held_point_moved` | 5.5009 % | 5.5009 % | 2.1801 % |
  | `pose_held_sun_turned` | 5.2461 % | 5.2461 % | 2.1797 % |

  The goo model reproduces your Goo render's numbers, so the model is
  faithful.
- **By region, `pose_held`:**
  - Krom vs goo model: 7,447 body front-face pixels (3.2 %) and 5,018 body
    back-face pixels (2.2 %) over threshold.
  - Krom vs armory model: 5 front-face pixels and the same 5,018 back-face
    pixels.
- **Conclusion:**
  - Geometry, animation and bone transforms agree. Front faces match the
    armory model to within 5 pixels, and the silhouettes are the same.
  - The front-face difference is the normals.
  - The back-face difference is culling. The column's top is open; Goo
    (Backface Culling off, the Blender default) shows its inside, and Krom
    (Armory's Two-Sided off, the Armory default) shows the background.
  - No compositing difference: the background and the ground are exact.

### 3.2 Fixes

- **Normals** (extension, `lighting.py`): when every skinned user of a
  lit-node material is flat-shaded (`normals_domain` FACE), the material
  takes the face normal of the deformed triangle from screen-space
  derivatives of the world position, as Goo does, and faces it towards the
  viewer. Smooth-shaded skinned meshes keep the interpolated skinned
  normals, which is what Goo gives them too (within interpolation).
- **Two-sided order** (extension): Armory flips the normal of back faces
  after the node graph runs, so nodes inside the graph (Shader to RGB) saw
  the unflipped normal. Lit-node materials now flip it before the graph and
  undo Armory's later flip.
- **The rig scene** now sets the body material's Armory Two-Sided on, to
  match Goo's Backface Culling off. This is a **test-scene condition**,
  documented in `REFERENCE_RENDER_SETTINGS.md`: Fuzion does not yet map
  Goo's Backface Culling to Armory's Two-Sided automatically; that mapping
  is approved for M2 (§5).
- **Exporter notice:** when a lit-node material's Backface Culling and
  Two-Sided disagree, the export log says so once and names the setting to
  change.

### 3.3 Checks added

- `npr.s2r.lit_s2r_rig_forward.skinned_face_normals`: the skinned shaders
  use derivative face normals, the two-sided flip happens before the graph,
  and the mesh is flat-shaded.
- `npr.s2r.<scene>.view_vector` (every lit-node scene): §4.
- `unit.ForwardLighting` (3 tests).
- `parity.s2r.lit_s2r_rig_forward.krom_vs_goo` keeps its threshold (1 % of
  pixels over ΔE_OK 2). It can be measured only on Windows.

## 4. `wposition` read before it is written: C15, a stock defect

Your lead was right. Stock Armory's `make_mesh.make_forward_base` (and
`make_finalize`) write:

```glsl
eyeDir = eye - wposition;          // reads the output…
...
wposition = vec4(W * spos).xyz;    // …before it is written
```

- GLSL leaves an output read before it is written undefined. SPIRV-Cross's
  HLSL outputs start at zero, so on Direct3D 11 `eyeDir` is very likely
  `eye`, and the view vector is wrong for every pixel not near the origin.
- It affects specular highlights, Fresnel and reflections in **every stock
  forward material**. Diffuse is unaffected.
- **Measured** with the new scanner (`tools/baseline/glsl_checks.py`), on
  stock and Fuzion alike: `gameplay_forward` and `gameplay_binary` have three
  affected shaders (`armdefault_mesh`, `AV_Frame_Mat_armskin_mesh`,
  `Bullet_Mat_mesh`). Deferred projects have none (their view vector is
  computed in the lighting pass).
- **Lit-node materials** no longer use `eyeDir`. The fragment shader now
  computes the view vector itself, the way Goo does: towards the camera for
  a perspective camera, the camera's forward direction for an orthographic
  one. `npr.s2r.<scene>.view_vector` checks that in every lit-node scene.
  M1's Diffuse-only scenes were not affected by C15, but the Principled scene
  and every future Shader Info material would have been.
- **Stock materials are not patched.** A fix changes the forward shaders of
  existing projects, AV TEST included. **Decided: no global stock patch**
  (§5). The suite reports the affected shaders as informational
  (`c15.<side>.<scene>`), and C15 is tracked in the matrix.

## 5. Decisions (made 13 December 2026)

1. **C15 in stock materials: no global patch** (plan §9.2, D14). Stock
   forward materials, AV TEST's included, keep their current behaviour. The
   lit-node correction stays. C15 stays an outstanding issue in the matrix;
   an opt-in correction may be proposed later, never on by default.
2. **Backface Culling → two-sided drawing for lit-node materials: approved
   for M2** (plan §9.2, D15), not part of this retest. Scope: lit-node
   materials only; the authored setting decides; no global render setting
   changes; tested in forward and deferred; frame-time cost measured. Until
   then the rig scene sets Two-Sided itself and the exporter notes the
   mismatch.

## 6. Shadowed scenes (INFO): not yet explained

The shadowed scenes are informational in M1: their pass marks come with
`lit_shadows` in M2. Their numbers are larger than the plan's expectation
("close; shadow edges differ"), especially `lit_s2r_shadows_forward`
(up to 63 % of pixels over threshold, with a broad ring on the plane and a
fine pattern on the sphere in the heat map).

- Not explained yet. A fine pattern on a curved receiver is typical of
  shadow acne (depth-bias self-shadowing), but that is a hypothesis, not a
  finding.
- I ruled out one candidate: shadow maps assigned to the wrong light by
  Iron's light sort. That sort is unstable in Node 10's V8 (the headless
  runner), but Krom bundles V8 10.8, whose sort keeps the order, so it does
  not apply in real Krom.
- **Harness change:** every `krom_vs_goo` comparison now also writes
  `<name>.sbs.png` (Goo | Krom | difference). The next run's `parity\s2r`
  folder will show where the shadowed scenes differ. I'll diagnose them from
  that, before M2's shadow work.

## 7. Does `FuzionSDK-m1` need to be rebuilt?

**Yes.** Patch 0010 changes Iron's runtime code, and the extension changed
(lit-node lighting and the exporter notice). The retest builds a new SDK
folder, `C:\Fuzion\FuzionSDK-m1b`, and leaves `FuzionSDK-m1` untouched
(`docs/phase3/WINDOWS_M1_RETEST.md`).

## 8. Verified here, and what only Windows can verify

Here (Linux, no GPU; official Haxe 4.2.5 and Node 10.13.0; pinned Kha; the
SDK's own toolchain binaries not run):

- the new Fuzion SDK builds reproducibly from the ten patches;
- C14: with patch 0010 the atlas scene uploads 3 lights in every state and
  the arrays follow the states; the new check fails on your M1 report and
  passes here;
- the rig and every other lit-node shader compile (moderngl, GL 4.5) and
  pass `glsl_vs_analytic` on Mesa llvmpipe;
- the rig model above, on your captures;
- unit tests and the full headless suites (numbers in `M1_STATUS.md` §3).

Only your Windows run can verify:

- Krom's captures of the atlas scene against Goo;
- the rig's `krom_vs_goo` with the new normals and Two-Sided;
- the shadowed scenes' side-by-side images.

## 9. Retest: `env_World_radiance_0.jpg` differs in two scenes

### 9.1 Retest results

Your retest (`FuzionSDK-m1b`, test code `fe65b64`; archived in
`docs/phase3/test-results/goo-4.4.3-windows-m1b/`) reported 1,114 passed,
2 failed, 0 skipped, 79 expected stock failures and 35 informational
results. Every Krom window looked correct.

- All four failures of the first run are fixed:
  - the atlas scene uploads 3 point and spot lights in every state, and
    its captures change by 89.4 %, 71.7 % and 63.5 %;
  - the rig matches Goo with a worst mean ΔE_OK of 0.0507 and 0.033 % of
    pixels over threshold.
- The two failures left are `regression.identical_output.gameplay_forward`
  and `regression.identical_output.lit_states`. In both, the stock and
  Fuzion exports differ in one file only:
  `compiled/Assets/envmaps/env_World_radiance_0.jpg`.

### 9.2 What differs

The four files (stock and Fuzion, each of the two scenes), decoded with the
suite's own baseline JPEG decoder (`tools/parity/jpeg_baseline.py`). It
gives exactly Pillow's pixels on these files, and your numbers:

| Pair | Pixels that differ | Largest difference | Mean | Where (x, y in the 512 × 256 map) |
|---|---|---|---|---|
| `gameplay_forward` stock vs Fuzion | 1,024 (0.78 %) | 2 levels | 0.0079 levels | x 0–63 and 456–511, y 64–183 |
| `lit_states` stock vs Fuzion | 768 (0.59 %) | 1 level | 0.0059 levels | x 204–317, y 80–191 |

- `gameplay_forward` stock and `lit_states` Fuzion are byte-identical. So
  the four exports give three different files. The odd file is the Fuzion
  one in one scene and the stock one in the other. Each differs from the
  common file in a different single horizontal cube face of the
  latitude-longitude map: the face that wraps round the map's left and
  right edges, and the face in the middle of the map.
- The difference is in whole 8 × 8 blocks inside that one face.
- Every JPEG header segment is identical: quantisation and Huffman tables,
  frame header (4:2:0) and scan header. Only the coded image data differs,
  so it is neither metadata nor a different JPEG setting.
- Everything before this file is identical in the same run:
  - the world render `env_World.jpg`, apart from Blender's comment stamps,
    as before;
  - cmft's input map `env_World_radiance.jpg`, byte for byte;
  - the irradiance `env_World_irradiance.json`, byte for byte. cmft
    computes it with a separate filter that runs on the CPU only.

### 9.3 Suspected cause: cmft splits the radiance filter between the GPU and CPU threads

**Status after the M1 final run: suspected, not experimentally confirmed**
(§9.7).

Armory's `write_probes.py` makes the radiance mips with cmft:
`--filter radiance --useOpenCL true --numCpuProcessingThreads <physical cores>`.
OpenCL is Armory's default (preference `cmft_use_opencl`), and the suite's
isolated Blender profile keeps the default. kraffiti then converts each mip
to JPEG.

cmft's source (`src/cmft/cubemapfilter.cpp`, BSD-2-Clause, read, not copied)
shares the work out as follows:

- one task per mip and cube face;
- the OpenCL device takes tasks from the largest mip down
  (`RadianceFilterTaskList::getFromTop`);
- the CPU threads take tasks from the smallest mip up (`getFromBottom`).

The CPU threads finish the small mips quickly and then compete with the GPU
for mip 0's six faces. Which device filters which face of mip 0 therefore
depends on timing. The GPU kernel and the CPU code compute the same filter
with different floating-point arithmetic, so a face filtered on the other
device comes out slightly different. After conversion to 8 bits, that is a
level or two in some pixels.

This would explain everything in §9.2:

1. The differences are confined to one cube face per file.
2. They are at most 2 levels.
3. They are intermittent. All 76 earlier identity comparisons on your
   machine had byte-identical radiance maps (M0 first run 20, M0 final run
   20, M1 first run 36). In this run, 34 of 36 did.
4. They are not tied to an SDK. The stock export of one scene equals the
   Fuzion export of the other, and the odd file is stock's in one scene and
   Fuzion's in the other.
5. cmft's input and the irradiance (computed on the CPU only) are
   identical.

It is not JPEG encoding:

- kraffiti is the same binary in both SDKs, with identical headers and
  tables;
- a change in the encoder would not stay inside one cube face.

It is not Fuzion code:

- none of the ten SDK patches touches `write_probes.py`, `make_world.py`,
  `nodes_texture.py`, cmft or kraffiti;
- both scenes are Goo-free, so the Fuzion extension registers no hooks
  in them.

**Verified and inferred.**

- The task split is read from cmft's source.
- That it happened on your machine was inferred from the pattern above. The
  repeat experiment (§9.7) did not reproduce it.
  `tools/baseline/envmap_repeat.py` (§9.6) checks it directly. It reruns
  cmft and kraffiti several times on the same input, with OpenCL on and
  off, and logs which device filtered each face.

### 9.4 The fix: test harness only

Every generated file is still compared byte for byte, with one exception:
cmft's radiance mips (`compiled/Assets/envmaps/<world>_radiance_<n>.jpg`).
A radiance mip that differs is accepted as cmft's run-to-run difference
only when all four of these hold (`tools/baseline/envmap_compare.py`):

1. **Same generator.** These files are byte-identical in the stock and
   Fuzion SDKs:
   - Armory's `write_probes.py`, which builds cmft's command line;
   - its callers `make_world.py` and `nodes_texture.py`;
   - every cmft file;
   - the kraffiti binaries.

   The new INFO line `sdk.envmap_generator_identical` reports this. If any
   of these files differs, or kraffiti is missing, every radiance mip must
   match byte for byte.

   *Added with C20 (patch 0016):* a script that differs only by a Fuzion
   patch hunk listed in `KNOWN_SCRIPT_CHANGES` still counts as the same,
   when undoing exactly that hunk gives the other SDK's file. The one entry
   is patch 0016's change to `make_world.create_world_shaders`, which
   touches the world's shader data, not its probes (`M2_STATUS.md` §15.4).
2. **Same inputs.** cmft's input map and the irradiance are byte-identical
   in the two exports.
3. **Same JPEG coding.** Every header segment is identical.
4. **Small pixel difference.** Decoded, no channel differs by more than
   2 levels, and the mean difference over the whole map is at most
   0.1 levels.

An accepted difference is reported as INFO
`regression.envmap_cmft_jitter.<scene>`, with the pixel count, the largest
and mean difference, and the region. The identity check's detail names it.
Any other difference fails, with the reason (for example "cmft input map
differs" or "mean difference 1.02 levels (limit 0.1)").

**Why the check still detects real regressions.**

- A real change to the world reaches cmft's input map or the irradiance,
  which stay strict. That covers its colour, its strength, the world
  render, the colour transform and the scaling.
- A change to the generator is covered by condition 1.
- With the same generator and the same input, cmft's output can differ
  only by the device split. The tolerance therefore covers nothing that
  Fuzion's code can produce.
- **What it cannot see:** with all of conditions 1–3 met, a change of at
  most 2 levels over at most about 5 % of one radiance map. A unit test
  pins this bound (`EnvmapCmftJitter.test_documented_blind_spot`).

**Tests** (`tools/tests/unit_tests.py`, `JpegBaseline` and
`EnvmapCmftJitter`). The image changes are made to your
`gameplay_forward` stock map and written with its own JPEG tables, so the
change is the only difference:

| Change | Pixels that differ | Largest | Mean | Result |
|---|---|---|---|---|
| Your `gameplay_forward` pair | 1,024 | 2 | 0.0079 | accepted |
| Your `lit_states` pair | 768 | 1 | 0.0059 | accepted |
| 16 random 16 × 16 blocks of one face ±1 | >0, inside that face | ≤2 | <0.1 | accepted |
| Whole map 1 % brighter | 131,072 | 2 | 1.015 | **rejected** (mean) |
| Whole map 1 level darker | 131,008 | 2 | 1.015 | **rejected** (mean) |
| Tint: red +2, blue −2 | 131,072 | 2 | 1.038 | **rejected** (mean) |
| One whole face +1 | 16,384 | 2 | 0.126 | **rejected** (mean) |
| 16 × 16 patch +3 | 320 | 4 | 0.006 | **rejected** (largest) |
| 4 × 4 bright spot | 52 | 120 | 0.015 | **rejected** (largest) |
| JPEG quality 90 vs 95 | — | — | — | **rejected** (coding) |
| Different size | — | — | — | **rejected** |
| cmft input map, irradiance or generator differs, or inputs not exported | — | — | — | **rejected** |
| 64 × 64 block +2 (the blind spot) | 4,096 | 2 | 0.062 | accepted |

An end-to-end test runs the suite's identity check on your files. It passes
with an INFO line, and fails when the generator differs or the map is 1 %
brighter.

**Alternatives not taken.**

- Excluding the radiance maps from the comparison: it would hide any change
  to them.
- Changing Armory or cmft: the renderer is not changed to satisfy a test.
- Running cmft without OpenCL in the tests. This would probably make the
  maps byte-identical again, but the tests would no longer use Armory's
  default setting. It also needs §9.6's measurement first. It stays an
  option if the measurement shows larger jitter than the bounds allow.

### 9.5 Does `FuzionSDK-m1b` need to be rebuilt?

**No.** Only test tools changed:

- `envmap_compare.py`, `jpeg_baseline.py`, `envmap_repeat.py`;
- `run_tests.py` and the unit tests and fixtures.

No SDK patch, extension file or runtime file changed. The suite's SDK
checks (`sdk.fuzion_built_from_these_patches`, `sdk.fuzion_extension_current`)
compare the SDK against the patches and extension in the checkout, which are
unchanged.

**A full Windows rerun is needed.** M1 is accepted on one complete run with
0 failures on the Fuzion SDK, and the new comparison runs inside the suite.
Procedure: `docs/phase3/WINDOWS_M1_ENVMAP.md`.

### 9.6 Checking the cause on Windows: `envmap_repeat.py`

This tool repeats Armory's radiance step outside Blender. It uses the SDK's
own cmft and kraffiti, Armory's exact arguments and your exported input map.
It runs 6 times with OpenCL on (Armory's default) and 6 times with it off,
and also converts one `.hdr` again with kraffiti 5 times. It writes only to
its own output folder.

What its verdict means:

| Result | Meaning |
|---|---|
| OpenCL on: `.hdr` varies with the mip-0 device split; OpenCL off: identical; kraffiti recodes identical | Cause confirmed: cmft's device split. JPEG coding is deterministic. |
| OpenCL off varies too | cmft's CPU threads also differ run to run. Still cmft, but §9.3's mechanism is incomplete: I revisit it. |
| `.hdr` identical but `.jpg` differ, or recodes differ | kraffiti is not deterministic: the diagnosis is wrong and the rule must change. |
| Nothing varies in 6 runs | Not a contradiction (the effect is intermittent), but no confirmation. Rerun with `--runs 20`. |

It also says whether each of the stock and Fuzion exports' radiance JPEGs
was reproduced byte for byte by one of its runs, and how large the `.hdr`
differences are (pixels, largest relative difference, region). If the
measured jitter exceeds 2 levels or a mean of 0.1, I will report it and
propose new bounds from the measurement, not widen them silently.

### 9.7 Result of the repeat experiment (M1 final run)

`envmap_repeat.py` ran on your machine with `FuzionSDK-m1b` and the
retest's `gameplay_forward` export (archived in
`docs/phase3/test-results/goo-4.4.3-windows-m1c/envmap-repeat/`):

| Measured | Result |
|---|---|
| cmft `.hdr`, 6 runs with OpenCL on (RTX 5070 found) | identical in every mip |
| cmft `.hdr`, 6 runs with OpenCL off | identical, and identical to the OpenCL runs |
| mip-0 faces per OpenCL run (GPU, CPU) | (0, 6) in all 6 runs |
| kraffiti, the same `.hdr` converted 5 times | identical |
| stock export's radiance JPEGs | reproduced by every run |
| Fuzion export's mip 0 (the odd file) | not reproduced by any run |
| cmft threads | 24 (Armory's fallback: `wmic` is not installed, so the logical count is used, as in the suite) |

What this shows:

- JPEG encoding is ruled out: kraffiti is deterministic, and a run's JPEG
  always followed its `.hdr`.
- cmft is deterministic when the CPU threads filter every face.
- The GPU/CPU split could not be observed. In these runs the CPU threads
  (24 of them, on 0.4 s of work) took all of mip 0 before the GPU took any
  face. During an export, Blender and other processes share the CPU, which
  could leave a face to the GPU. That is plausible, but **not
  experimentally confirmed**. The odd file shows that something other than
  these 12 runs' conditions produced it.

Decision (yours, 13 December 2026): document the cause as suspected, and
keep the comparison and its regression tests as they are. The
preconditions do not depend on the cause. The comparison accepts a
difference only with the same generator, inputs and JPEG coding, within
2 levels and a mean of 0.1. In the M1 final run every radiance map was
byte-identical, so the tolerance was not used.

To confirm the cause later, the tool would need to run while the CPU is
loaded, for example during an export. This is not scheduled.

**Update (14 December 2026, C20 Windows run 1).** Within single suite runs,
identical generator and cmft input gave differing radiance maps in 5 of 65
identity comparisons (Toon run) and 14 of 103 (C20 run 1), always in mip 0.
Three were outside this allowance (one JPEG by 4 levels, two HDR maps,
which it never covered) and failed; the allowance was not widened. HDR
radiance maps are now decoded and reported, never accepted. The mechanism
is still not experimentally confirmed. Decision D21 (approved 14 December
2026): the acceptance exports run cmft with OpenCL off and require byte
identity, with no tolerance; this allowance then no longer applies to them,
and stays only for runs on Armory's default OpenCL path, which D21 does not
validate (`M2_STATUS.md` §15.9 and §15.12, `PHASE3_PLAN.md` §9.10).

Provenance: original Fuzion analysis; see docs/PROVENANCE.md.
