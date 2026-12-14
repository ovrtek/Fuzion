# C18: orthographic camera clip planes — analysis and proposed opt-in correction

**Status: D16 and D17 approved on 14 December 2026, on condition that M2
part 1 passes its Windows validation (§9). Not implemented yet.** No SDK
patch was written, the M2 SDK (`FuzionSDK-m2`, patches 0001–0013) is
unchanged, and no test scene was changed. The correction will be built in M2
part 2 as SDK patch 0014, in its own commit.

Evidence:

- `tools/investigations/c18_ortho_planes.py` runs the stock exporter's own
  `extract_ortho` and `extract_projection` (imported read-only from a stock
  SDK copy) on real Blender cameras, then computes the run-time effects with
  Iron's and Armory's formulas, transcribed from the 26.02 sources.
- Its outputs are in `docs/phase3/c18/`: `c18_ortho_planes.json` (every number
  in this document) and `c18_clipping_demo.png`. They come from Blender 4.4.0
  under Python, with the saved test scenes of the last local M2 suite run.
- Command (Blender as a Python module, or Goo with
  `--background --factory-startup --python <script> -- <args>`):
  `python tools/investigations/c18_ortho_planes.py --sdk <stock SDK copy> --out <dir> --blends <suite work folder>\<blender>\stock`

Not run here: Krom and Goo. The run-time effects in §2 are computed from the
source code, not captured. §5 proposes the Krom and Goo tests that would
measure them.

## 1. The defect

### 1.1 Code

Stock `armory/blender/arm/exporter.py:2125` (line 2195 in the Fuzion SDK copy):

```python
@staticmethod
def extract_ortho(o, proj):
    # left, right, bottom, top
    o['ortho'] = [-(1 + proj[3][0]) / proj[0][0], \
                   (1 - proj[3][0]) / proj[0][0], \
                  -(1 + proj[3][1]) / proj[1][1], \
                   (1 - proj[3][1]) / proj[1][1]]
    o['near_plane'] = (1 + proj[3][2]) / proj[2][2]
    o['far_plane'] = -(1 - proj[3][2]) / proj[2][2]
    o['near_plane'] *= 2
    o['far_plane'] *= 2
```

`export_camera` (stock line 2136) passes it the matrix from
`Object.calc_matrix_camera`. That is Blender's own orthographic matrix
(`blenkernel/intern/camera.cc`, `orthographic_m4` with the camera's
`clip_start` and `clip_end`, lines 365–366 and 500–520):

```
| 2/(r-l)    0         0         -(r+l)/(r-l) |
| 0          2/(t-b)   0         -(t+b)/(t-b) |
| 0          0        -2/(f-n)   -(f+n)/(f-n) |
| 0          0         0          1           |
```

Blender's `mathutils.Matrix` is indexed `[row][column]`. The translation
terms are in column 3 (`proj[0][3]`, `proj[1][3]`, `proj[2][3]`). `proj[3]` is
the bottom row, `(0, 0, 0, 1)`. So `proj[3][0]`, `proj[3][1]` and
`proj[3][2]` are always 0, and the function computes:

- near = 2 · 1/m22 = −(f − n), and far = +(f − n);
- a box of ±1/m00 by ±1/m11, centred on the camera, which drops the lens shift.

The correct reading is n = (1 + m23)/m22 and f = −(1 − m23)/m22, with no
factor 2. These are exactly the camera's `clip_start` and `clip_end`. The box
is l = −(1 + m03)/m00, r = (1 − m03)/m00, and the same for y with m13 and m11.
The perspective function, `extract_projection`, reads `proj[2][3]` correctly
and is not part of C18.

### 1.2 Expected and actual values

From the stock function on real cameras (`cases` in the JSON):

| Camera | clip start–end | Blender/Goo near, far | Stock near, far | Blender/Goo box (l, r, b, t) | Stock box |
|---|---|---|---|---|---|
| Blender default, scale 2, 512×512 | 0.1–1000 | 0.1, 1000 | **−999.9, +999.9** | −1, 1, −1, 1 | same |
| M2 shadowed test scenes | 0.1–7.0 | 0.1, 7.0 | **−6.9, +6.9** | −1, 1, −1, 1 | same |
| Top-down game, scale 12, 1920×1080 | 2–20 | 2, 20 | **−18, +18** | −6, 6, −3.375, 3.375 | same |
| Isometric with lens shift 0.2/−0.1, scale 10, 1920×1080 | 1–50 | 1, 50 | **−49, +49** | −3, 7, −3.8125, 1.8125 | **−5, 5, −2.8125, 2.8125** |
| Clip range away from the camera | 3.0–5.5 | 3.0, 5.5 | **−2.5, +2.5** | −1, 1, −1, 1 | same |

Notes:

- With the correct values, Iron's `Mat4.ortho` gives back Blender's matrix
  in all five cases (`corrected_matches_blender`).
- Read from the float32 matrix, the default camera's near plane comes out as
  0.09995, not 0.1. The proposed correction therefore takes near and far
  straight from `clip_start` and `clip_end`, which is what Blender and Goo
  use (§3.2). Only the box comes from the matrix.
- The real exports of the local stock runs agree: `lit_s2r_sun_forward` and
  `npr_twirl` write ±999.9, `lit_s2r_shadows_forward` writes ±6.9.
- Perspective cameras: clip 0.1–100 exports as near 0.1, far 100.00006 and
  the correct field of view (`perspective` in the JSON). This is unaffected
  and stays unchanged.

### 1.3 Two parts of the same defect

- **C18a, clip planes** (what you asked about): the depth range is symmetric
  about the camera and twice as deep as authored.
- **C18b, lens shift:** an orthographic camera's Shift X/Y is lost; the
  game's view is centred where Goo's is shifted. The matrix row listed this
  as "most likely, not measured"; it is now measured (row 4 above).

The Play-in-viewport camera (`create_default_camera`, stock line 2814) also
calls `extract_ortho`, with Blender's viewport matrix. Blender itself uses a
symmetric ±clip_end/2 range there (`camera.cc:405–412`); stock Armory writes
±clip_end. That path is outside this proposal and stays stock.

## 2. Effects

### 2.1 Clipping

Iron builds the camera's projection from the exported values
(`CameraObject.hx:64`, `Mat4.ortho`), and its frustum culling uses the same
matrix (`buildViewFrustum`). So stock Armory draws view distances from −(f − n)
to +(f − n), while Blender/Goo draw n to f:

1. **Geometry behind the camera** is drawn, up to f − n behind it.
2. **Geometry nearer than clip start** is drawn.
3. **Geometry between f − n and f is clipped.** The far plane moves in by
   the clip start: from 20 to 18 for a 2–20 camera.
4. **A clip range away from the camera draws nothing.** For 3.0–5.5, stock
   draws −2.5..+2.5, so everything Goo shows is clipped.

![C18 clipping demonstration](c18/c18_clipping_demo.png)

`c18_clipping_demo.png` draws a small scene with each projection: a top-down
camera, clip 2–20, scale 12, 1920×1080 drawn at 480×270. The scene has a
grey ground at 10 with a hole, a red pit floor at 19, a blue roof beam 1 behind
the camera, and a yellow lamp top at 1. The three panels are:

- **Left, Blender/Goo:** the ground, and the pit floor through the hole.
- **Middle, stock Armory:** the roof beam (behind the camera) and the lamp
  top (nearer than clip start) are drawn, and the pit floor at 19 is clipped
  (stock far is 18), leaving a black hole.
- **Right:** in magenta, the pixels that differ, 24.2 % of the image.

### 2.2 Depth precision

Orthographic depth is linear, so the stock range only doubles the depth step.
In a 24-bit depth buffer that is 0.119 mm instead of 0.060 mm for clip
0.1–1000, and 0.0008 mm instead of 0.0004 mm for 0.1–7.0. This is small: in
practice precision is not the problem, clipping is.

### 2.3 Other run-time users of the camera planes

Stock and corrected values for the 2–20 camera (`runtime` in the JSON):

| User | Source | Stock | Corrected | Note |
|---|---|---|---|---|
| `_cameraPlane` | `Uniforms.hx:597–600` | (−18, 18) | (2, 20) | Cluster slicing, `linearize` |
| `_cameraPlaneProj` | `Uniforms.hx:602–607` | (0.5, 9.0) | (1.111, −2.222) | Depth linearisation in the deferred light pass, SSAO, SSR, fog, volumetrics, depth of field |
| Deferred position reconstruction | `gbuffer.glsl getPos`, `pass_viewray.vert.glsl` | 22.5 m error | 7.1 m error | For a point 10 in front of the camera, 3 to the side. Perspective-only formulas; the same code is exact for a perspective camera (error 2·10⁻¹⁵). **Wrong with an orthographic camera either way**: candidate stock defect C19 (§6.2) |
| Picking ray | `RayCaster.getDirection` | from 18 behind the camera to 18 in front | from 2 to 20 in front | `PhysicsWorld.pickClosest` also casts from the camera centre, which is wrong for any orthographic camera; separate from C18 |
| Clustered lights (patch 0010) | `LightObject.updateClusters` | lights up to 18 behind the camera kept | lights wholly outside 2–20 culled | Stock materials only. Lit-node materials evaluate every light (D8) and do not use clusters |
| Sky dome | `Uniforms.hx:317` (far × 0.95) | 17.1 | 19.0 | |
| Probes, voxels, scene streaming | `ProbeObject.hx:65,96`, `Inc.hx:1051`, `SceneStream.hx:38` | use the camera far plane | | |

Lit-node materials are not affected by any of these: they shade in the
forward (`fz_forward`) pass from the interpolated world position, and the
Fuzion lighting code uses no camera planes. Their view vector already uses
the orthographic camera's axis (`lighting.py`, `fzProj[3][3]`).

### 2.4 Shadows

C18 does not change how shadows are rendered. It only changes which
receivers are visible.

- **Armory sun shadows:** for an orthographic camera, `LightObject.setCascade`
  fits each cascade to the camera's ortho box over the *light's* own near
  and far planes (`LightObject.hx:187` with cascades, `:204` without). The
  camera's near and far planes are not used. The script transcribes that
  construction: correcting only the planes gives the identical cascade volume
  (`shadow_cascades` in the JSON). Correcting the box (C18b) does move the
  cascades with the shifted view, which is what they should follow.
- **Point and spot shadows** do not depend on the camera.
- **Fuzion's lit-node shadows** (`fz_shadows.glsl`, `Lights.hx`) use Armory's
  light matrices and each light's own planes (`setLightProj`), not the
  camera's.
- **Goo** splits −clip_end..+clip_end of the camera into its sun cascades for
  an orthographic camera (`gooengine/eevee_shadows_cascade.cc:198–199`). It uses
  the authored clip end, so Goo's reference renders are unaffected by C18.
- **Indirectly:** a receiver that stock clips (between f − n and f) shows no
  shadow because it is not drawn. A caster outside the camera's range still
  casts, in both engines, because shadow maps are not clipped by the camera.

## 3. Scoping

### 3.1 What can be scoped

The planes belong to a camera, not to a material. Once a camera's planes are
corrected, everything that camera draws is clipped with them, stock
materials included. Per-material scoping is therefore impossible. The finest
practical scopes are per project and per camera.

### 3.2 Proposed mechanism

**One new SDK patch (proposed number 0014), exporter only.** In
`export_camera`, after `extract_ortho` in the orthographic branch only, call
an extension hook:

```python
if objref.type == 'PERSP':
    self.extract_projection(o, proj)
else:
    self.extract_ortho(o, proj)
    node_meta.call_extension_hook('export_ortho_camera', self, objref, proj, o)
```

`node_meta.call_extension_hook` already serves `export_light` and
`export_world` in the same file. With no extension installed, or when the
hook declines, `o` is untouched, so the output is the stock output, byte for
byte.

**Fuzion's hook** (in `engine/fuzion_armory/hooks.py`):

- It acts only when **both** of these hold:
  1. the project's Fuzion setting "Correct orthographic camera clipping
     (C18)" is on (default off);
  2. the project has Goo-node materials: at least one exported material uses a
     node the Fuzion extension translates (lit-node or procedural, such as
     Twirl).
- It then sets `near_plane` and `far_plane` to the camera's `clip_start` and
  `clip_end`. With C18b approved (§4), it also sets `ortho` from the
  matrix's column 3.
- It prints one `Fuzion: ` export note for each corrected camera.
- If the setting is on in a project without Goo-node materials, it changes
  nothing and prints a note saying the cameras were exported as stock. The
  setting is never ignored silently.

**Setting.** It would be stored in the `.blend` as a Fuzion property on
Armory's project world (proposed name `fz_correct_ortho_clip`) and shown in a
small Fuzion panel beside Armory's project settings. Adding the property
changes no exported file.

### 3.3 What stays byte-identical (requirements 4 and 5)

| Case | Result | Why |
|---|---|---|
| Goo-free projects, including AV TEST, setting off | Identical to stock | The hook declines |
| Goo-free projects, setting on | Identical to stock, plus a log note | The hook declines (Goo-node condition) |
| Goo-node projects, setting off | Camera data identical to stock (rest of the project as today) | The hook declines |
| Perspective cameras, any project | Identical to stock | The hook is called only in the orthographic branch |
| Play-in-viewport camera | Identical to stock | Separate code path, not hooked |

### 3.4 Alternatives

| Option | Scope | For | Against |
|---|---|---|---|
| **A (recommended)** | Opt-in setting, honoured only in Goo-node projects | Meets "opt-in" and "exclusively Goo-node"; Goo-free projects can never change | One more setting to remember in Goo-node projects |
| B | Automatic in every Goo-node project | Matches Goo by default | Not opt-in: existing Goo-node projects would change depth on update |
| C | Opt-in for any project | Goo-free orthographic projects could also use it | Not exclusive to Goo-node projects |
| D | Opt-in per camera | Finest control | More settings and tests; can be added to A later |
| E | Fix stock for everyone | Simplest code | Changes every orthographic project; against the D14 policy |
| F | Correct at load time in Iron | No exporter change | Needs a Haxe patch and a scene-file flag; larger and touches every game |

## 4. Lens shift (C18b)

The same misreading drops the shift. Correcting it is one more line in the
hook, but it interacts with stock logic nodes:

- **Set Camera Scale** and **Set Camera Type** rebuild a centred box at run
  time (`SetCameraScaleNode.hx:20–24`, `SetCameraTypeNode.hx:30–34`), so a
  game that calls them loses the shift again.
- **Get Camera Scale** returns `ortho[1] × 2` (`GetCameraScaleNode.hx:16`).
  With a shifted box that is wrong: 14 instead of 10 in the example above.
- Armory's sun cascades and patch 0010's cluster slices both read the box
  and handle an off-centre box correctly.

Because a gameplay value (Get Camera Scale) would change, I recommend making
C18b a second, separate setting (default off, same Goo-node condition), not
part of the planes correction. Option: leave C18b out for now and keep it in
the matrix.

## 5. Proposed tests

Every new runtime scene is built in both forward and deferred projects, and
compared Goo against Krom under the conditions in
`REFERENCE_RENDER_SETTINGS.md`. Goo renders the authored clip range natively.

### 5.1 Unit tests (no GPU, every run)

- **`C18Maths`:**
  - the corrected values equal Blender's matrix for the five cameras above;
  - also for vertical sensor fit and a pixel aspect other than 1;
  - the stock function reproduces the wrong values, which pins the defect.
- **`C18Hook`:**
  - declines with the setting off;
  - declines in a Goo-free project with the setting on, and logs it;
  - corrects in a Goo-node project;
  - is never called for a perspective camera;
  - is never called on the viewport path.

### 5.2 Export and identity checks (every run)

- All 45 existing `identical_output` checks stay as they are. They include
  the perspective gameplay and identity scenes, and the orthographic Twirl and
  lit-node scenes, which keep the setting off.
- New **`identity_ortho_forward`** and **`identity_ortho_deferred`**: a
  Goo-free orthographic scene with the setting **on**. Every exported file
  must be byte-identical to stock. This is the direct check of requirement 4.
- In the new scenes below: the exported near and far equal `clip_start` and
  `clip_end` exactly. The box equals Blender's with C18b on, and is stock with
  it off. A second, perspective camera in the same project exports exactly
  as stock.

### 5.3 New runtime scenes: `lit_s2r_orthoclip_forward` and `lit_s2r_orthoclip_deferred`

**Setup:**
- Setting on. Camera clip 2.0–6.0, so the stock planes would be ±4.0.
- Lit-node objects at five depths: a roof quad 1 behind the camera, a lamp
  quad at 1 (nearer than clip start), the usual sphere and ground layout
  between 3.4 and 4.6, a pit floor at 5.0–5.5 seen through a hole (between
  f − n and f), and a quad at 7 (beyond f).
- One stock-material object (the mixed-scene case).

**States:** as authored; the camera moved 1.5 along its view axis, so geometry
crosses the near plane at run time; and a point light behind the camera that
reaches the visible ground (patch 0010's culling for the stock object; lit-node
materials evaluate every light).

**Checks:**
- **Krom against Goo** in every state, with the unshadowed thresholds. Must pass.
- **Coverage:** which object is visible at each pixel, computed from the scene
  geometry. Must match exactly. This is the direct clipping check.
- **Probe:** the run-time `camera.P` equals Blender's matrix.
- **Negative control:** the same scene with the setting off,
  `lit_s2r_orthoclip_off_forward` and `lit_s2r_orthoclip_off_deferred`. Krom
  against Goo must fail, with the differing pixels where §2.1 predicts. It is
  recorded as an expected failure (known stock defect C18), which proves the
  test can see the defect.
- **Deferred:** lit-node pixels are compared; the stock object's pixels are
  reported for information, because of C19 (§6.2).

### 5.4 Shadowed variant: `lit_s2r_orthoclip_shadows_forward` and `_deferred`, with setting-off twins

**Setup:**
- A sun with four cascades and a shadowed spot light.
- Clip end 6.0, so Goo's last-cascade fade starts at 5.7, behind every
  receiver (ground at 5.0), as in the M2 scenes.

**Checks:**
- **Krom against Goo** within the M2 shadow tolerances.
- **Krom with the setting on against Krom with it off:** identical pixels
  wherever both draw the same surface. This directly shows that the
  correction does not change shadows.

### 5.5 Performance

The correction only changes exported numbers, so no frame-time cost is
expected. The new scenes record frame times on the RTX 5070 as usual, and the
on and off twins give a direct comparison.

### 5.6 The existing M2 scenes, once

Run the shadowed M2 scenes once with the setting on, as a check rather than
a scene change: Krom on against Krom off must be pixel-identical (§6.3).

## 6. Tradeoffs

### 6.1 For and against

**For:**
- Orthographic cameras clip as authored and as Goo does.
- Clip ranges away from the camera work.
- Nothing behind the camera appears.
- Picking rays start at the near plane.
- Test scenes and games no longer need clip ranges chosen to survive C18.

**Against:**
- **Project-wide:** every material drawn by a corrected camera is clipped
  with the corrected planes, stock materials included (§3.1). That is the
  intended effect, but it is not limited to Goo-node materials.
- **Changes on opt-in:** a Goo-node project that relies on the stock range
  (geometry visible behind or very close to the camera, or a large clip
  start) looks different once the setting is on. That is the reason for
  making it opt-in.
- **Depth-based stock effects stay wrong:** SSAO, SSR, fog, volumetrics,
  depth of field and the deferred light pass use perspective formulas, so
  they are wrong with an orthographic camera before and after; the correction
  only changes how (C19).
- **Maintenance:** one more SDK patch to carry. It is small and exporter-only.
- **Play in viewport** stays stock, so an orthographic viewport play-test can
  clip differently from the exported camera.
- C18b's logic-node interactions (§4).

### 6.2 Candidate stock defect C19

Armory's deferred light pass reconstructs each pixel's position with
perspective-only formulas: a ray from the eye through the far plane, and
perspective depth linearisation. For an orthographic camera both are wrong,
whatever the planes. The script computes 7.1 m of error for a point 10 in
front of a corrected 2–20 camera (22.5 m with the stock planes). Point and
spot lighting, shadows and screen-space effects of stock materials in
deferred orthographic projects are therefore misplaced.

Lit-node materials are not affected. This is not yet measured in Krom. I
propose recording it in the matrix as a candidate and measuring it with the
stock object in §5.3. It is not part of C18, and no fix is proposed here.

### 6.3 Effect on the current M2 shadow-reference scenes

**None, apart from depth precision.**

- **Geometry depths:** the script scanned all 21 saved orthographic test
  scenes of the last local run (`suite_scenes` in the JSON):

  | Scenes | Camera clip | Stock planes | Geometry depths from the camera | Objects where stock and Goo differ |
  |---|---|---|---|---|
  | `lit_s2r_{shadows,shadowspot}_forward`, `lit_s2r_{atlas,shadowpoint}_deferred` | 0.1–7.0 | ±6.9 | 4.4–5.6 | none |
  | `lit_s2r_cull_*` | 0.1–7.0 | ±6.9 | 3.95–5.0 | none |
  | other `lit_s2r_*`, `lit_transfer`, `npr_twirl` | 0.1–1000 | ±999.9 | 4.4–5.6 (5.0 flat) | none |

  The other test scenes (gameplay, identity, states, rig, frame time) use
  perspective cameras.
- **Clipping and shadows:** every object lies inside both the stock and the
  correct range, so clipping is identical. Armory's sun cascades do not use
  the camera planes (§2.4), and Goo uses its own, correct clip range.
- **Depth:** the remaining difference is the 2× depth step. These scenes use
  no depth-dependent effect: SSAO, SSR, volumetrics and motion blur are off,
  and lit-node shading uses the world position.
- **M2 part 1 results stand either way.** The clip range 0.1–7.0 was chosen
  with C18 in mind and stays necessary until a correction is approved.

A small documentation slip found in the scan: the comment in
`tools/baseline/fuzion_baseline.py` (above `S2R_SHADOW_CAMERA_CLIP`) gives the
sphere tops at 4.25 from the camera. They are at 4.4 (radius 0.6 at the ground).
The conclusions there are unchanged. I left the file alone because you asked
for no M2 scene changes; I'll correct the comment when the M2 scenes are next
edited.

## 7. If approved: implementation outline

1. SDK patch 0014: the hook call in `export_camera` (§3.2). Exporter only,
   about five lines.
2. Fuzion hook and project setting, plus the C18b setting if you approve it.
3. The tests in §5, and the docs (matrix, provenance, a Windows procedure).

**Timing:** after M2 part 1 passes on Windows, either with M2 part 2 or as its
own small step. It needs a new SDK folder for the Windows run, as every patch
does.

**Licensing:** the correction follows from Blender's matrix layout. No Goo or
other GPL shader code is involved, and the patch touches Armory's exporter,
which is GPL-2.0 as before (`docs/PROVENANCE.md`). The investigation script is
original Fuzion code.

## 8. Decisions requested (answered on 14 December 2026, §9)

- **D16, scope:** approve option A (opt-in setting, honoured only in Goo-node
  projects), or choose B–F (§3.4).
- **D17, lens shift:** a separate opt-in setting (recommended), the same
  setting as the planes, or not now (stays in the matrix).
- **Timing:** with M2 part 2, or as its own step after it.

## 9. Decisions (14 December 2026)

Approved on condition that M2 part 1 passes its Windows validation; recorded
in `PHASE3_PLAN.md` §9.5.

- **D16 approved: option A.** The planes correction is a Fuzion project
  setting, off by default, effective only in projects with Goo-node
  materials. Goo-free projects stay byte-identical to stock even with it on.
  Perspective cameras and the Play-in-viewport camera are unchanged. The
  documentation must say clearly that the corrected clip range applies to
  stock materials drawn by that camera too (§3.1, §6.1).
- **D17 approved: a separate setting** for the lens shift, off by default,
  never turned on by D16. Off means stock behaviour. Its interaction with Get
  Camera Scale is tested and the tradeoff documented (§4); positive and
  negative shifts are tested.
- **Timing: M2 part 2,** after part 1 has passed, as one separate commit
  (SDK patch 0014 plus the Fuzion settings and hook).

Tests added to §5 by the decision:

- all four combinations of the two settings (planes on/off × shift on/off),
  in forward and deferred scenes;
- shifts of +0.2 and −0.2 in X and +0.1 and −0.1 in Y, compared Goo against
  Krom and checked against Blender's matrix;
- Get Camera Scale read at run time by the probe in each combination: with
  the shift setting off it must return the authored scale; with it on, the
  documented value (scale 10, shift X +0.2 gives 14, −0.2 gives 6); Set
  Camera Scale then rebuilds a centred box (documented);
- the AV TEST gameplay regressions and every Goo-free identity check,
  unchanged.

C19 stays an investigation candidate; no fix is authorised.
