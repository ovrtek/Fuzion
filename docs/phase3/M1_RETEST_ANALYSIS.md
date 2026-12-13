# Fuzion Engine — Phase 3 M1: analysis of the first Windows run

Date: 13 December 2026. Input: your first M1 Windows run (Goo Engine 4.4.3,
`FuzionSDK-m1`, RTX 5070 Laptop GPU), archived in
`docs/phase3/test-results/goo-4.4.3-windows-m1/`, plus the phase folders
`lit_s2r_atlas_deferred` and `lit_s2r_rig_forward` and the `s2r` comparison
folder you sent.

That run reported 1,072 passed, 4 failed, 79 expected stock failures and
31 informational results. All 4 failures were on the Fuzion SDK. M1 stays
provisional until a Windows retest reports 0 failures on the Fuzion SDK.

## 1. Summary

| Finding | Kind | Cause | Fixed by | Changes the SDK? |
|---|---|---|---|---|
| `lit_s2r_atlas_deferred`: three changed states captured identical to the authored state; 20.6 mean ΔE_OK against Goo | **Runtime defect in stock Iron (new C14)**, not the test scene or the probe | `LightObject.updateClusters` computes cluster bounds from the camera's field of view. An orthographic camera has none, so every point and spot light was marked culled. With the shadow-map atlas, culled lights are removed from the light array: only the sun lit the scene, and none of the three changed lights reached the shaders | SDK patch **0010** | **Yes** (Iron runtime) |
| `lit_s2r_rig_forward`: 5.25–5.50 % of pixels over threshold against Goo (limit 1 %) | **Fuzion shading differences** (2) plus **one test-scene setting** | (a) Goo shades a flat mesh with the face normals of the *deformed* mesh; GPU skinning rotated the rest normals per vertex. (b) Goo draws both sides of a face; Armory culls back faces by default, and the rig's open column shows its inside | Extension (`lighting.py`) and the rig scene (Two-Sided on); a new exporter notice | No (extension only) |
| A generated vertex shader reads `wposition` before writing it (your ChatGPT lead) | **Genuine stock Armory defect (new C15)** | `make_mesh` writes `eyeDir = eye - wposition;` before `wposition = …` in every forward material's vertex shader | Avoided in lit-node materials (extension). **Not** patched for stock materials: needs your decision (§5) | No |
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
  Goo's Backface Culling to Armory's Two-Sided automatically (§5).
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
  existing projects, AV TEST included, so it needs your approval (§5). Until
  then, the suite reports the affected shaders as informational
  (`c15.<side>.<scene>`), and C15 is tracked in the matrix.

## 5. Decisions for you

1. **Fix C15 in stock materials** (an SDK patch that writes `wposition`
   before `eyeDir` in `make_mesh` and `make_finalize`)?
   - Benefit: correct specular, Fresnel and reflections in forward
     materials.
   - Cost: AV TEST's forward materials would look different (their
     highlights move). Goo-free projects would no longer be byte-identical to
     stock in forward mode; the identity check would accept exactly that
     reordering.
   - Alternative: leave stock as it is and keep C15 tracked.
2. **Map Goo's Backface Culling to Armory's Two-Sided automatically** for
   lit-node materials (an exporter hook)?
   - Benefit: open meshes look as in Goo without a manual setting.
   - Cost: two-sided materials turn off back-face culling, which costs some
     fill rate; it changes nothing for Goo-free projects.
   - Alternative: keep the notice and set Two-Sided by hand.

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

Provenance: original Fuzion analysis; see docs/PROVENANCE.md.
