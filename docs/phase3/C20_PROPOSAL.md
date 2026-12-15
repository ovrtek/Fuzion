# C20: the World background with orthographic cameras — analysis and proposed opt-in correction

**Status (14 December 2026): D19 and D20 approved (§13); not implemented
yet.** You approved approach A and the scope in §6, conditional on C18's
Windows acceptance, which came the same day. It will be built as SDK patch
0016 in its own commit, after the Toon BSDF patch 0015 and never combined
with it, with its own tests and Windows acceptance. Until then nothing in
any SDK, test scene or acceptance threshold changes for C20. The text below
is the proposal as approved.

Evidence for this document:

- `tools/investigations/c20_world_background.py`, new, investigation only:
  - part 1 casts one ray per pixel against Iron's own sky-dome mesh for 11
    cameras and a sweep of clip ranges (`docs/phase3/c20/c20_coverage.json`,
    `c20_coverage.png`);
  - part 2 exports seven kinds of world through the stock exporter with
    Blender 4.4.0 and records the world shader Armory writes for each
    (`docs/phase3/c20/c20_worlds.json`).
- Your C18 Windows run: the captures match the predicted dome pixels exactly
  (24 images, 1 stray pixel; `M2_STATUS.md` §13.2,
  `tools/investigations/c20_sky_dome.py`). Part 1's ray caster agrees with
  the rasteriser used for that prediction on all 16,384 pixels of the C18
  test camera.
- The Armory 26.02 sources and Goo Engine 4.4.3's legacy-EEVEE sources (file
  and line given below; Goo's code was read for its behaviour only, §9).

## 1. The defect (requirement 1)

### 1.1 How stock Armory draws the World background

- **The world shader** (`make_world.py:103–163`, `create_world_shaders`):
  - vertex elements `pos` and `nor`; vertex shader `normal = nor;
    gl_Position = SMVP * vec4(pos, 1.0)` with `SMVP = _skydomeMatrix`;
  - pipeline: no depth write, depth test `less`, cull `clockwise` (only the
    sphere's inner faces are drawn), one colour target;
  - the fragment shader takes the world's direction from the dome's normal:
    `n = normalize(normal)`, `pos = -n`. The dome's normals point inwards
    (pos · nor = −1.000 for all 266 vertices, measured), so `pos` is the
    direction from the dome's centre to the surface point.
- **The dome** (`ConstData.hx`, `skydomePos`/`skydomeIndices`): a closed
  unit sphere, 266 vertices and 528 triangles (every edge is shared by two
  triangles, measured).
- **Its placement** (`Uniforms.hx:314–323`, `_skydomeMatrix`): centred
  3.5 below the camera, scaled to 0.95 × the camera's exported far plane,
  never rotated, then the camera's view and projection.
- **Drawing** (`RenderPath.hx:467`, `drawSkydome`): the dome mesh with the
  world's pipeline, into whatever target is bound.

### 1.2 Forward projects

- `RenderPathForward.hx:436–443`: with the World background the frame
  starts with `clearTarget(null, 1.0)`, which clears **depth only**. Only the
  Clear background clears colour.
- `RenderPathForward.hx:37–47` (`drawMeshes`): the meshes, then the dome,
  then blended and translucent meshes.
- So:
  1. Pixels the dome does not reach are never written. They keep the
     previous frame's colour: black in the first frame, then whatever was
     there before, so a moving camera leaves trails (your `camera_forward`
     captures: the grey disc from the previous state).
  2. The dome is depth-tested against the meshes and drawn wherever it is
     nearer than them (your `orthoclip` and `orthoshift` captures: the ring
     over the panels, 3,393 and 656 pixels).

### 1.3 Deferred projects

- `RenderPathDeferred.hx:452–459`: depth-only clear of the G-buffer.
- `RenderPathDeferred.hx:703–709`: the light pass (depth test `always`)
  writes every pixel of `tex`; an empty G-buffer pixel comes out black.
- `RenderPathDeferred.hx:750–757`: the dome is drawn into `tex` with the
  G-buffer's depth.
- In Fuzion's SDK, `fz_forward` (patch 0009, line 759 of the patched file)
  draws lit-node materials after it.
- So pixels the dome does not reach are black, the dome can cover stock
  G-buffer materials it is nearer than, and lit-node materials cover it.

### 1.4 When it happens (measured)

The dome's lowest point is 0.95 × far + 3.5 from the camera. Looking
straight down, that is beyond the far plane whenever the far plane is below
70 (0.05 × far < 3.5). An orthographic camera's rays are all parallel, so a
downward orthographic camera with a far plane below 70 sees at most a ring
near the sphere's rim. A perspective camera's rays spread, so only the part
of its view that looks down steeply is affected.

Share of the view the stock dome fills (`c20_coverage.json`; "D16" uses the
corrected planes, stock uses the planes stock Armory exports, C18):

| Camera | Type, clip | Stock planes | D16 planes | Unfilled because |
|---|---|---|---|---|
| C18 test scenes | ortho, 2–6, looking down | 1.6 % | 11.3 % | beyond the far plane, or outside the sphere |
| M2 shadow scenes | ortho, 0.1–7, looking down | 0 % | 0 % | beyond far (the ground covers the whole view, so nothing shows) |
| Top-down game | ortho, 2–20, looking down | 0 % | 0 % | beyond far |
| Blender's default camera made ortho | ortho, 0.1–1000 | 100 % | 100 % | — |
| Isometric game | ortho, 1–50, 54.7° / 45° | 100 % | 100 % | — |
| Side-scroller | ortho, 0.1–100, horizontal | 100 % | 100 % | — |
| Wide strategy map | ortho, 0.1–300, scale 400 | 100 % | 100 % | — |
| Gameplay test scenes | perspective, 0.1–1000, 27° down | 100 % | | — |
| C18 perspective camera | perspective, 0.5–40, 27° down | 100 % | | — |
| Third person, short far | perspective, 0.1–50, 30° down | 100 % | | — |
| **Top-down perspective** | **perspective, 0.1–30, looking down** | **15.4 %** | | beyond far |

Sweep, share filled at 1920 × 1080 (clip start 0.1; orthographic scale 10,
perspective lens 50 mm):

| Camera, direction | far 10 | 20 | 50 | 69 | 71 | 100 | 1000 |
|---|---|---|---|---|---|---|---|
| ortho (D16), down | 0 % | 0 % | 0 % | 99.2 % | 100 % | 100 % | 100 % |
| ortho (D16), 45° | 10.7 % | 0.3 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| ortho (D16), horizontal | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| ortho (stock planes), down | 0 % | 0 % | 0 % | 99.0 % | 100 % | 100 % | 100 % |
| perspective, down | 0 % | 0 % | 75.4 % | 99.97 % | 100 % | 100 % | 100 % |
| perspective, 45° | 0.1 % | 19.2 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| perspective, horizontal | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |

**Correction to my earlier statement.** I wrote that perspective cameras
are not affected. That is true of every perspective camera in the test
suite, but not in general: a perspective camera with a far plane below
about 70 that looks steeply down loses the background in that part of its
view (top-down perspective, far 30: 85 % unfilled). This proposal keeps
perspective cameras unchanged, as you require (§6). The perspective case is
recorded in the compatibility matrix as part of C20 and is not addressed
here. AV TEST is Goo-free and stays stock either way, but if its camera has
a short far plane and looks down, it may show this in its own build: please
check its camera's Clip End.

![Where the stock dome fills the background (blue-grey) and where nothing is drawn (magenta): C18 test camera, top-down game, isometric game, top-down perspective](c20/c20_coverage.png)

### 1.5 What Goo draws (the target)

Read from Goo Engine 4.4.3's legacy EEVEE (behaviour only, §9):

- The world background is one full-screen triangle at the far plane
  (`gooengine/shaders/world_vert.glsl`: `gl_Position = vec4(pos, 1.0, 1.0)`),
  so it fills every pixel no geometry covers, whatever the camera.
- The direction the world is evaluated in (`surface_lib.glsl`,
  `init_globals`, the `WORLD_BACKGROUND` branch) is the view ray. For an
  orthographic camera that is the camera's forward axis, the same for
  every pixel (`goo_common_view_lib.glsl`, `viewCameraVec`).
- So in an orthographic view a sky, an environment texture or any other
  direction-based world shows as **one uniform colour**: the world seen
  along the camera's forward axis. Only inputs that depend on the pixel's
  screen position (Texture Coordinate > Window) vary across the view.
- With Film > Transparent the background is drawn with alpha 0
  (`surface_frag.glsl`, `backgroundAlpha`).

### 1.6 What stock Armory's world shaders compute (measured)

Part 2 exported seven worlds through the stock exporter (Blender 4.4.0) and
recorded the world fragment shader for each (`c20_worlds.json`):

| World | World defines | What the shader draws | Direction used |
|---|---|---|---|
| No nodes, colour only | `_Irr_EnvCol` | `backgroundCol` (the camera's clear colour) | none |
| Background, colour, Strength 2 | `_Irr` | the colour as a constant, **without the Strength** | none |
| Environment Texture (Strength 1.5) | `_EnvTex_EnvLDR` | `texture(envmap, envMapEquirect(pos)) * envmapStrength` | `pos` |
| Sky Texture, Hosek-Wilkie | `_EnvSky` | `hosekWilkie(...)` of `pos` | `pos` |
| Sky Texture, Nishita | `_EnvSky` | `nishita_atmosphere(pos, ...)` | `pos` |
| Texture Coordinate > Window | (none) | `gl_FragCoord.xy / screenSize` | screen position |
| Film > Transparent | `_EnvCol` | `backgroundCol`, opaque (no alpha written) | none |

Two consequences for the fix: every direction-based world reads one
variable, `pos` (from the varying `normal`), so a different vertex shader
can give it the camera's forward axis without touching the fragment
shader; and the Background-Strength row is a separate stock difference,
recorded as candidate C21 (§10).

## 2. Effects

- **Forward, orthographic, far plane below about 70, looking down:** most
  or all of the background is never drawn. The first frame shows black;
  after that, moving the camera or an object leaves trails. Where the ring
  exists it can cover geometry.
- **Deferred, the same cameras:** the background is black, with the ring
  where it reaches; the ring can cover stock materials, not lit-node ones.
- **Every other camera in the table is unaffected**, including Blender's
  default clip range (0.1–1000).
- World lighting (irradiance, radiance), shadows and the depth buffer are
  not affected: the dome writes no depth and only colours empty pixels.

## 3. Approaches (requirement 2)

### 3.1 A: a full-screen world pass for orthographic cameras (recommended)

What it does:

- **Exporter.** Each world's shader data gets a second context,
  `World_<name>_fz_ortho`. It has the **same fragment shader** and a new
  vertex shader:
  - Iron's full-screen triangle (`ConstData.screenAlignedVB`, vertex
    element `pos`, two floats), placed at the far plane;
  - `normal = -cameraLook`, so the fragment shader's `pos` is the camera's
    forward axis, as in Goo. The same goes for `bposition`, `mposition`
    and `wposition` when the world uses them.
- **Pipeline:** no depth write; depth test `less_equal` against the far
  plane (or `less` a hair inside it; a test in §7.4 decides); no culling.
- **Run time.** Where the render paths call `drawSkydome`, an orthographic
  camera marked for the fix draws the new context with Iron's `drawShader`
  instead. Every other camera calls `drawSkydome` exactly as before.
  `Scene.setActive` loads and unloads the extra context together with the
  world's own.

Effect on:

- **The sky dome:** not drawn for a marked orthographic camera; unchanged
  for every other camera.
- **Clearing:** unchanged. Forward still clears depth only; no colour
  clear is needed, because every pixel whose depth is still the cleared
  value gets the world colour each frame. So no pixel can keep an earlier
  frame.
- **Depth buffer:** unchanged, because the pass writes no depth. Depth-based
  effects see the same depth as stock.
- **Colour buffer:** exactly the pixels no geometry covers get the world.
  Geometry is never covered, because the pass is at the far plane. The ring
  over the panels disappears.
- **Goo parity:** the same coverage and the same direction as Goo, so the
  same colour for every direction-based world, by construction.

Costs: a world-shader hook in the exporter, a camera flag (§6), and a
small runtime change in both render paths and `Scene.hx`. Roughly 60–100
lines across Armory, Iron and the Fuzion extension.

### 3.2 B: fit the dome to the orthographic view (matrix only)

For orthographic cameras, change `_skydomeMatrix` to flatten, rotate and
place the dome so its inner surface covers the whole view just inside the
far plane.

- For: one change in `Uniforms.hx`; no exporter change.
- Against:
  - The world's direction still comes from the dome's normals, which vary
    across the view. Goo uses one direction, so a sky or texture world
    would not match; only a plain colour would.
  - The shader uses the unrotated object-space normals, so rotating the
    dome to follow the camera would sample unrelated directions.
  - The dome must lie inside the clip range. It covers any geometry
    between itself and the far plane, as the perspective dome does today
    beyond 0.95 × far. It also costs depth precision.
  - It depends on the camera's planes and box, so it interacts with D16
    and D17 (§5).
- Not recommended.

### 3.3 C: clear to the world colour for orthographic cameras

For orthographic cameras, skip the dome and clear colour as Armory's Clear
background does (`clearTarget(-1, 1.0)`).

- For: forward needs only a few lines.
- Against:
  - Deferred's light pass overwrites every pixel with black, so deferred
    would need a full-screen pass anyway, which is approach A.
  - The clear colour is `world.raw.background_color`. For texture and sky
    worlds the export leaves it black (`arm_envtex_color` = (0, 0, 0),
    measured), so the background would be black where Goo shows the sky.
  - It is exact only for plain-colour worlds in forward projects.
- Not recommended. It is close to today's workaround (Render Path >
  Background: Clear), which is what the C18 test scenes now use.

### 3.4 D: no SDK change

Keep the workaround: the Clear background, or geometry behind everything
the camera sees. Deferred projects stay black where nothing is drawn.

### 3.5 Summary

| | A: full-screen pass | B: fitted dome | C: colour clear | D: no change |
|---|---|---|---|---|
| Fills every empty pixel, forward | yes | yes | yes | no |
| Fills every empty pixel, deferred | yes | yes | needs A's pass | no |
| Goo's colour for sky and texture worlds | yes (same direction) | no | no (black) | no |
| Never covers geometry | yes (far plane) | no (inside the range) | yes | no |
| Independent of D16 and D17 | yes | no | yes | — |
| Depth buffer unchanged | yes | yes | yes | yes |
| Size | moderate | small | small, plus A for deferred | none |

## 4. Expected behaviour with approach A (requirement 3)

For a marked orthographic camera in an opted-in Goo-node project:

| World | Every pixel no geometry covers shows | Compared with Goo |
|---|---|---|
| Plain colour (no nodes, or Background with an unlinked colour and Strength 1) | that colour | yes, at the existing tolerances |
| Plain colour with Strength ≠ 1 | the colour **without** the Strength, as stock Armory draws it today (C21, §10) | Goo applies the Strength: recorded as INFO, not part of C20 acceptance |
| Environment Texture | one colour: the texture along the camera's forward axis, × Strength | yes |
| Sky Texture (Hosek-Wilkie, Nishita) | one colour: Armory's sky model along the forward axis | coverage and uniformity checked against Krom's own sky value; the colour against Goo as INFO, because Armory's sky models are its own |
| Texture Coordinate > Window | per pixel, as stock Armory computes it (`gl_FragCoord`, whose axes differ between graphics APIs by Armory's own note) | INFO only |
| Film > Transparent | the colour stock Armory uses for a transparent film (the camera clear colour), opaque. A Krom window has no transparency, and stock writes no alpha. | Goo's background is transparent: only non-background pixels are compared; background pixels are checked against the clear colour. Flagged, unchanged from stock. |
| Armory clouds (`_EnvClouds`, no Goo equivalent) | uniform, like any direction-based world | INFO only |

Camera movement:

- **Moving the camera** (along its view axis, sideways or by any path)
  leaves the background unchanged, and no pixel keeps an earlier frame.
- **Rotating the camera** changes the background, uniformly, to the world
  along the new forward axis (Goo does the same).
- **Changing the orthographic scale** leaves it unchanged.
- **Switching the active camera** (Set Active Camera) to another marked
  orthographic camera keeps the fix; to any other camera gives stock
  behaviour.
- **Set Camera Type at run time:** a marked camera switched to perspective
  draws the stock dome. A perspective camera switched to orthographic is
  not marked, so it shows stock C20. This is a limitation of marking
  cameras at export (§6), and it is tested (§7.4).
- **Scene switches:** each scene's world loads and unloads both of its
  contexts.

## 5. Interaction with D16 and D17 (requirement 4)

Approach A does not read the camera's planes or box. It covers the whole
viewport in clip space at the far plane, and its direction is the camera's
forward axis.

- **D16 (clip planes) on or off** changes which geometry is drawn (C18),
  never whether the background fills the rest. With D16 off, stock planes
  can draw geometry behind the camera; the background still lies behind
  everything. With D16 on, the drawn geometry matches Goo's, so full
  Goo-vs-Krom images, background included, become comparable.
- **D17 (lens shift) on or off** moves the box, but the full-screen
  triangle covers the viewport either way. In both Goo and Krom an
  orthographic camera's direction does not depend on the shift.
- **Separate setting:** the C20 setting would not turn on D16 or D17, nor
  they it. All eight on/off combinations are tested (§7.3).
- **For comparison:** approach B would have to place its dome from the
  planes (D16) and centre it on the shifted box (D17), and C would need
  A's pass for deferred projects anyway.

## 6. Setting, scope and preserved behaviour (requirements 5 and 6)

- **Setting:** a new Fuzion project setting, "Fill the World background
  for orthographic cameras (C20)". It is **off by default** and sits in
  the Fuzion panel beside the D16 and D17 settings. It never turns them on.
- **Scope:** it takes effect only when it is on **and** the project has
  Goo-node materials, the same test as D16 and D17.
- **Mechanism, all of it inactive unless both conditions hold:**
  1. The `export_ortho_camera` hook of patch 0014 runs for orthographic
     scene cameras only. Through it, the extension adds
     `fz_ortho_world: true` to that camera's exported data.
  2. A new exporter hook in `create_world_shaders` lets the extension add
     the `_fz_ortho` context to each world's shader data.
  3. The khafile define `rp_fuzion_ortho_world` is set, and all run-time
     code sits under it. At run time the full-screen pass is used only
     when the active camera is orthographic (`data.raw.ortho != null`)
     **and** carries the flag.
- **Goo-free projects, including AV TEST:** the hooks decline, so there is
  no flag, no extra context and no define. The export is byte-identical to
  stock **even with the setting on**, and none of the patch's run-time code
  is compiled into the game, because all of it sits under the define. This
  is checked as for D16 and D17.
- **Goo-node projects with the setting off:** byte-identical to the same
  project built without the patch.
- **Perspective cameras:** never flagged, because the hook is not called
  for them, so they keep the stock dome. That includes the perspective part
  of C20 (§1.4).
- **Play in viewport:** the viewport camera is made by
  `create_default_camera`, which never passes through the hook, so it
  keeps the stock dome, as it keeps stock planes under D16 and D17.
- **Wider scope?** C20 is a stock defect and also affects Goo-free
  orthographic projects. That alone is not compelling evidence for a wider
  scope, because it would break the Goo-free identity you require.
  Goo-node scope is recommended; a project-wide opt-in could be proposed
  separately later.
- **Dependency and numbering:** it needs patch 0014's hook, so it is built
  only after C18 passes on Windows. It would be its own patch, the next
  free number after Toon's 0015 (so 0016), in its own commit.

## 7. Proposed tests (requirement 7)

No existing threshold changes. New checks use the existing tolerances.

### 7.1 Unit tests (no GPU, every run)

- **The hook:** off by default; declines for Goo-free projects, flagging
  nothing and adding nothing; flags only orthographic scene cameras in an
  opted-in Goo-node project.
- **The ortho vertex shader:** its text, including `normal = -cameraLook`,
  the far-plane position and the extra outputs when the world uses
  `bposition`, `mposition` or `wposition`.
- **The built SDK's source:** a parse that confirms the flag is written
  only on the hook path (never for perspective or viewport cameras), as
  `sdk.c18_hook_only_for_scene_ortho_cameras` does for C18.
- **Part 1's coverage maths** against the rasteriser (already 0 of 16,384
  pixels differ) and against your C18 captures (the existing `C20SkyDome`
  tests).

### 7.2 Export and identity (every run)

- **Goo-free, setting on:** `identity_ortho_forward` and
  `identity_ortho_deferred` with the C20 setting on stay byte-identical to
  stock, and so do the gameplay scenes standing in for AV TEST.
- **Goo-node, setting off:** each new runtime scene has an off twin that is
  byte-identical to the build without the patch.
- **Shader data:** with the setting on, only `World_*_data.arm` gains the
  `_fz_ortho` context, and only the flagged cameras gain the flag.

### 7.3 New runtime scenes, forward and deferred

- **`lit_s2r_orthofill_forward` and `_deferred`:** the C18 panel layout,
  the World background, a plain-colour world, D16 on.
  - States:
    - `authored`;
    - `camera_forward`: move along the view axis, as in C18;
    - `camera_pan`: sideways;
    - `camera_yaw`: rotate 30°;
    - `sun_turned`.
  - Checks in every state:
    - every empty pixel is the world colour (within 1/255);
    - no pixel keeps the previous state's frame;
    - no world colour over any panel;
    - `krom_vs_analytic` and `krom_vs_goo` on the whole image, background
      included.
- **`lit_s2r_orthofill_sky_*`:** a Nishita Sky Texture world.
  - In every state the background is one colour.
  - That colour is Krom's own sky value along the camera's forward axis,
    read back from a perspective probe pixel in the same direction.
  - `camera_yaw` changes it.
  - The colour against Goo is INFO only (§4).
- **`lit_s2r_orthofill_env_*`:** an Environment Texture world.
  - The background is one colour, compared with Goo.
- **The D16 and D17 matrix:** the plain-colour scene with all eight
  combinations of C20 × D16 × D17. The background must be identical
  wherever no geometry is drawn.
- **Film > Transparent variant:** the background must equal the camera
  clear colour; only non-background pixels are compared with Goo.

### 7.4 Negative controls

1. **The C20 setting off, same Goo-node scene:** C20 reproduces exactly as
   documented (`c20.*.sky_dome_as_documented` passes, as in
   `lit_s2r_orthoworld_*`).
2. **A Goo-free project with the setting on:** identical export, and C20
   as documented in Krom.
3. **A perspective camera in the opted-in project** (a state switches the
   active camera): the stock dome, matching part 1's prediction.
4. **Set Camera Type at run time:** the camera switched to perspective
   draws the stock dome.
5. **Overdraw:** a panel just inside the far plane (0.999 × far) stays
   visible, so the pass never covers geometry. This also decides between
   `less_equal` at the far plane and `less` just inside it (§3.1).
6. **The check itself:** a unit test where the fill is removed, or applied
   to a perspective camera, must fail.

### 7.5 Goo comparisons

The same `krom_vs_goo` method and tolerances as C18. Goo renders the same
scenes with the same worlds, and its background is the world along the
camera's forward axis (§1.5). Background pixels, which C18 leaves out of
`krom_vs_goo` today, become part of the comparison in the C20 scenes.

### 7.6 Performance

- **Where:** your RTX 5070 Laptop GPU, 1920 × 1080, 8-second timed runs,
  as M0–M2.
- **What:** stock dome against approach A, for:
  - forward and deferred;
  - an orthographic and a perspective camera;
  - a plain-colour world and a Nishita sky, the costliest world shader.
- **Expectation:** the perspective numbers must not change beyond noise.
- **What A will cost:** today an affected orthographic camera shades almost
  no background pixels, so A will cost more there. It shades the world in
  every empty pixel, which a perspective camera already pays.
- **Nishita:** if the sky's cost turns out significant, a later
  optimisation could evaluate the uniform colour once per frame. It is not
  proposed now.

## 8. Side effects (requirement 8)

| Area | Effect of approach A |
|---|---|
| World lighting (irradiance, radiance maps, `envmapStrength`) | None: computed at export from the world, independent of the camera and of how the background is drawn |
| Shadows | None: the world is not drawn in shadow passes, and the pass samples no shadow map |
| Depth-based effects (SSAO, SSR, fog, volumetric light, motion blur, depth of field) | None from the depth buffer, which is unchanged. They now see the world colour where they saw stale or black pixels, as with a perspective camera. C19 (perspective formulas in deferred) is unchanged. |
| Bloom, tonemapping, colour grading, compositor | Apply to the world colour as with a perspective camera |
| Anti-aliasing (TAA jitter) | The full-screen triangle ignores the projection jitter. The background is uniform, so jitter changes nothing except Window-coordinate worlds. |
| Blended and translucent meshes | Unchanged order: drawn over the background, as today |
| Render targets | The pass draws into the target the dome would have used (`lbuffer0`, plus `lbuffer1` and the refraction buffer when bound, in forward; `tex` in deferred), with the dome's single colour output |
| Render-to-texture cameras | Follow their camera: marked orthographic cameras get the pass |
| Scene switches, memory | One more small shader context per world, loaded and unloaded with it |
| HTML5 (secondary, D4) | The same shaders; WebGL's depth range gives the same far-plane depth. Tested only if HTML5 is in scope at that time. |

## 9. Licensing and provenance (requirement 9)

- **No GPL code is needed or would be copied:**
  - the full-screen triangle is Iron's own (`ConstData.screenAlignedVB`,
    zlib), already used by every Armory post-process pass;
  - the fragment shader stays the one Armory generates;
  - the new vertex shader is a few lines written for Fuzion: a position at
    the far plane and one uniform direction.
- **What came from reading Goo's GPL code:** that Goo uses the camera's
  forward axis as an orthographic background's direction, and that it
  draws the background at the far plane (§1.5). Fuzion's lit-node view
  vector already uses the same Blender convention (provenance row "M1
  retest: view vector"). Because I had read those files, the new code is
  an independent rewrite, not clean-room work. It would be recorded that
  way and flagged for the legal review, like the earlier shader code.
- **Licences of the parts:**
  - run-time changes to Iron and Armory (render paths, `Scene.hx`,
    `SceneFormat.hx`): zlib, as modifications of zlib code;
  - exporter hook and extension code: GPL-2.0-compatible, as for every
    exporter patch;
  - the new vertex shader text: proposed zlib, like the other emitted
    shaders.
- **Release blocker:** the GPL provenance review stays open. This design
  does not resolve or change it.

## 10. Side findings

- **C20 also affects perspective cameras** with a far plane below about 70
  that look steeply down (§1.4). It is recorded in the matrix as part of
  C20 and not addressed by this proposal. A later proposal could extend
  approach A to perspective cameras: Goo draws those with the same
  full-screen pass and a per-pixel view ray. But that changes every
  perspective background slightly, because the stock dome's centre sits
  3.5 below the camera, so it needs its own decision.
- **Candidate C21: the World's Background Strength is ignored for a plain
  colour** (measured at export, not yet in Krom).
  - With an unlinked colour, the world shader draws the colour without the
    Strength.
  - The probe's `strength` is set to 1.0 and the colour irradiance is
    written without it (`make_world.py`, `parse_surface`;
    `write_probes.write_color_irradiance`). So world lighting also ignores
    it, for stock materials. *(Corrected 15 December 2026: this note first
    said Fuzion's lit-node world term is affected too. It is not for an
    unlinked colour and Strength: in projects with lit-node materials the
    exporter writes colour × Strength into the world data (`fz_ambient_*`,
    `engine/fuzion_armory/worlds.py`), which `fz_ambient` uses in place of
    Armory's irradiance. See the C21 row of the compatibility matrix.)*
  - Only the camera clear colour applies it, clamped to 1
    (`exporter.py:2092`).
  - Goo applies the Strength to both.
  - The test scenes all use Strength 1, so nothing measured so far is
    affected.
  - Recorded as a candidate; no fix is authorised.
- **Harness note, H6 (Linux and macOS only):**
  - When the harness registers Armory, setting the add-on's SDK path
    starts Armory, which marks the SDK copy's bundled binaries executable
    (`chmod 777`). This happens before the harness switches that step off.
  - It never runs on Windows, so it has never affected your runs or any
    original installation. On Linux it changes only file modes in test
    copies, not contents.
  - The investigation script registers in the safe order.
  - The harness fix is left until after the C18 retest, so the retest's
    checkout stays as sent.

## 11. If approved: implementation outline

1. **Extension:** the setting, the panel row and the camera flag (through
   0014's hook); an exporter hook in `create_world_shaders` that adds the
   `_fz_ortho` context; the khafile define.
2. **SDK patch (0016), the runtime part:**
   - `SceneFormat.hx`: an optional `fz_ortho_world` field;
   - `RenderPathForward.hx` and `RenderPathDeferred.hx`: the choice
     between `drawShader` and `drawSkydome`, under the define;
   - `Scene.hx`: load and unload the extra context.
3. **Tests §7.1–7.6, local suites on Blender 4.4.0 and 4.5.17**, then a
   Windows procedure. It would build a new SDK copy and leave
   `FuzionSDK-c18` and `FuzionSDK-m2` untouched.

## 12. Decisions requested

- **D19, approach:** A, the full-screen world pass for orthographic cameras
  (recommended), or B, C or D (§3).
- **D20, scope and setting:** a separate project setting, off by default,
  effective only in Goo-node projects and only for orthographic scene
  cameras (recommended, §6); or another scope.
- **Timing:** after C18 passes on Windows, as its own patch and commit,
  separate from the Toon BSDF patch (D18), whose order you set.

Not requested now: the perspective part of C20 and candidate C21 (§10);
each would need its own proposal.

## 13. Decisions (14 December 2026)

**D19 and D20: approved, conditional on C18's Windows acceptance** (accepted
the same day, `M2_STATUS.md` §13.6): approach A, a full-screen
World-background pass for orthographic scene cameras, behind a separate
project setting that is off by default and honoured only in projects
containing Goo-specific material nodes. SDK patch 0016, its own commit.

Your requirements, each to be shown by a test or a documented measurement:

1. Byte-identical stock exports for Goo-free projects, AV TEST included
   (§7.2), even with the setting on.
2. Perspective cameras and Play in viewport unchanged (§7.4 negative
   controls; the hook is reached from the orthographic branch of
   `export_camera` only, as patch 0014's is).
3. D16 and D17 keep their functionality and independence (§5; the D16 × D17
   matrix of §7.3 with the new setting on and off).
4. The pass fills background pixels only: no depth write, and depth-tested
   so geometry and its depth are never overwritten (§7.1, §7.3).
5. Solid-colour, sky, image and transparent Worlds, forward and deferred
   (§4, §7.3).
6. Camera movement, lens shift, clip-range changes, world lighting, shadows
   and postprocessing (§7.3, §8).
7. Setting-on/off negative controls (§7.4) and GPU frame times on the RTX
   5070 Laptop GPU (§7.6).
8. Existing parity thresholds unchanged.
9. C21 (Background Strength) kept separate: 0016 does not change how
   Strength is handled, and its scenes keep Strength 1.
10. The perspective-camera cases of C20 stay recorded as unresolved after
    patch 0016 (§10; compatibility matrix, C20 row).
11. Provenance documented (§9); the GPL legal-review release blocker stays
    open.

You also asked whether AV TEST's camera (its Clip End and orientation) is
exposed to C20, without changing AV TEST. AV TEST is not reachable from this
session, so `tools/investigations/c20_camera_check.py` answers it on your
machine, read-only (`WINDOWS_C20_AVTEST_CHECK.md`). It also reports which
Goo-specific nodes AV TEST's materials use: if none, patch 0016 does not
apply to AV TEST at all, setting on or off, and any C20 exposure it finds
stays as in stock Armory (with Armory's Clear background as the workaround).
