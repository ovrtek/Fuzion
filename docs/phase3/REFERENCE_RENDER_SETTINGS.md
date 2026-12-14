# Goo reference-render settings (Phase 3, plan §6.3)

Phase 3 compares Fuzion's Krom output with Goo Engine renders of the same
scene. You approved this on three conditions: the settings are documented,
applied the same way every time, and do not hide real rendering differences.
This file covers all three, and it flags every place where the parity render
departs from what Goo shows by default.

## How the settings are applied

- `tools/parity/goo_reference_render.py` sets every value below on the
  scene before rendering. This happens on every Goo render the suite makes
  (`--goo-render`), for every parity scene, so the settings are the same each
  time.
- Each render writes `<image>.json`. For each setting it records the value
  used, the value the scene had, Goo's default, and the reason.
- If this Goo build lacks a setting, the setting is listed under
  `settings_missing`, and the check `parity.goo_settings.<scene>` fails.
  It also fails if a pinned setting reads back with a different value than
  the one set. The suite also requires a uniform world colour (see the last
  table). So a deviation can never be skipped silently.
- The list holds only settings that exist in Goo 4.4.3 and that its legacy
  EEVEE reads. The first Windows run failed on `eevee.use_motion_blur`, which
  the list named by mistake: that setting was removed in Blender 4.2.
  Motion blur was already off through `render.use_motion_blur`, the switch
  Goo reads, so those renders were made under the documented conditions.
- Shadow-map sizes come from the scene's Armory render path. The harness saves
  them into the scene (`scene["fuzion_armory"]`), and the Goo render uses
  those values. Both sides then use the same shadow resolution, whatever the
  project sets.

## The settings

**Goo default** is Goo Engine 4.4.3's default for a new scene or light
(`DNA_scene_defaults.h`, `DNA_light_defaults.h`, and the colour-management
configuration). **Parity** is what the reference render uses.

| Setting | Goo default | Parity | Why | What Goo's default looks like | Does Fuzion reproduce Goo's default? |
|---|---|---|---|---|---|
| View transform | **AgX** | Standard | Fuzion's exact output transfer is Standard (C9, patch 0006) | AgX compresses highlights and desaturates bright colours | **No.** Standard only. AgX and Filmic are Phase 5 (C9). **Flagged:** a Goo project left on AgX will not match until then. |
| Look, exposure, gamma | None, 0, 1 | None, 0, 1 | — | — | Same as the default. Other looks and exposure are not implemented (C9, Phase 5). |
| Dither | **1.0** | 0 | Dither adds random noise of up to one 8-bit step. Near black that is a large perceptual difference, and neither Krom nor the analytic references dither. | Invisible noise that hides banding | **No.** Cosmetic; not planned unless you ask for it. **Flagged.** |
| Render samples | **64** | 1 | One sample: no temporal accumulation, so each pixel is computed once, as in Krom | Anti-aliased edges, smooth soft shadows and smooth ambient occlusion | **Partly.** Armory has its own anti-aliasing (FXAA, SMAA, TAA). It is not the same filter. **Flagged:** edges are compared without anti-aliasing on both sides. |
| Film filter size | **1.5 px** | 0 | No reconstruction blur | Slightly soft edges | **No.** **Flagged**, together with samples. |
| Soft shadows | **On** | Off | Armory and Fuzion draw shadow-map shadows with a fixed PCF filter | Penumbrae whose width grows with the light's radius | **No.** **Flagged.** Radius-based soft shadows are not implemented in Phase 3; this is a matrix row (not implemented, Phase 5 candidate). |
| Contact shadows (per light) | Off | Off | — | — | Same as the default. Contact shadows switched on in a project are not implemented (matrix row). |
| Shadow cube size | 512 | Armory's `rp_shadowmap_cube` (512 by default) | Same shadow resolution on both sides | — | Same as the default when Armory keeps its defaults. |
| Shadow cascade size | 1024 | Armory's `rp_shadowmap_cascade` (1024 by default; 4096 in the one-cascade M2 scene, below) | as above | — | as above |
| Sun cascade count | 4 | Armory's `rp_shadowmap_cascades` (4 by default; 1 in one M2 scene) | as above | — | as above. Cascade split distances still differ; measured in M1. The M2 scenes keep every shadow receiver inside one cascade and in front of Goo's last-cascade fade (below). |
| Ambient occlusion (GTAO) | Off | Off | — | — | Same as the default. Armory's SSAO is a different effect (Phase 5, compositing). |
| Bloom, SSR | Off | Off | — | — | Same as the default. If a project enables them, Armory's own versions are not exact (Phase 5). |
| Motion blur (`render.use_motion_blur`) | Off | Off | — | — | Same as the default. This is Goo 4.4.3's only motion-blur switch: its legacy EEVEE blurs only when it is on (`scene->r.mode & R_MBLUR` in `gooengine/eevee_engine.cc` and `eevee_motion_blur.cc`). Blender 4.2 removed `eevee.use_motion_blur` and moves its value into this switch when an older file loads (`versioning_400.cc`), so there is no separate EEVEE setting to pin. If a project enables it, Armory's motion blur is not exact (Phase 5). |
| Volumetric lights | **On** | Off | Parity scenes have no volumes; the setting only affects volumes | Lights scatter in volume materials | No volumes in Phase 3 (matrix row). |
| Transparent film | Off | Off | Krom draws an opaque frame | — | Same as the default. |
| Light threshold | 0.01 | **unchanged** | This setting is part of what Fuzion must reproduce: it sets each light's influence radius and smooth cut-off | Lights fade out smoothly at the distance where their power falls to the threshold | **Yes, from M1** (`fz_influence`). Recorded, not pinned. |
| High-bit-depth shadows | Off | **unchanged** | as authored | — | Recorded, not pinned. |

**World.** The suite requires a uniform world colour (a Background node with
nothing linked into it). Goo's default world is uniform grey (0.05), so this
matches Goo's default. With a uniform world, ambient light is exact on both
sides. Worlds lit by an HDRI or other texture are lit differently by Goo and
Armory (Armory uses spherical harmonics plus a radiance map). That is
measured and documented in M2, not hidden by the parity scenes.

*Exception (C20 run 1, H9):* the C20 open-view scenes `lit_s2r_orthosky_*`,
`_orthoenv_*` and `_orthoenvoff_*` have a Sky Texture or an Environment
Texture world by design, which they declare in their export report. Only
there, `parity.goo_settings` accepts that world, and only when the node
feeding the Background Color is that texture node and Strength is not
linked. Any other non-uniform world still fails the check.

## Summary of flagged deviations from Goo's default look

These are the ways a Goo scene left at its defaults will look different in
Fuzion. Each one stays in the compatibility matrix until it is implemented or
you accept it as a limitation.

1. **AgX view transform.** Fuzion reproduces Standard exactly; AgX is Phase 5.
2. **Anti-aliasing**: 64 samples and a 1.5 px filter. Fuzion uses Armory's own
   anti-aliasing options.
3. **Soft shadows** from the light radius. Fuzion has hard PCF shadows.
4. **Dither.** Fuzion does not dither its output.
5. Effects that are off by default but often used: AO, bloom, SSR, volumes,
   contact shadows. They are not part of Phase 3 and are listed in the matrix.
6. **Sun shadow fade at the far end of the cascade range** (Cascade Fade, on
   by default). Fuzion's sun shadows stay at full strength there (from M2;
   test-scene conditions below).

Everything else in a parity render is Goo's default behaviour, unchanged.

## Test-scene conditions (not render settings)

Some M1 scenes set up the *scene* so that both engines are asked the same
question. They change no render setting and are recorded in each harness
report (`report.json`, the `s2r` entry):

- **Skinned rig: Preserve Volume on.** Armory always skins with dual
  quaternions (`std/skinning.glsl`). Blender's matching option is the
  Armature modifier's Preserve Volume; Blender's default, off, blends
  linearly, and joints then bend differently. The `lit_s2r_rig_forward`
  scene turns it on. **Flagged Armory behaviour:** a Goo scene with Preserve
  Volume off will deform differently at the joints in Fuzion. It is listed in
  the compatibility matrix (section A).
- **Skinned rig: Armory's Two-Sided on** (from the M1 retest). Goo, like
  Blender, draws both sides of a face unless the material's Backface Culling
  is on (off by default); Armory culls back faces unless the material's
  Two-Sided is on (off by default). The rig's column is open at the top, so
  Goo shows its inside and Armory showed the background (2.2 % of the
  pixels in the first Windows run). The scene keeps Goo's default (Backface
  Culling off) and sets Armory's Two-Sided on, so both draw both sides.
  **Flagged:** Fuzion does not map Backface Culling to Two-Sided
  automatically yet; a Goo scene with an open mesh and default settings will
  look different in Fuzion unless Two-Sided is set. The exporter notes every
  lit-node material where the two disagree. Automatic mapping for lit-node
  materials is approved for M2 (`PHASE3_PLAN.md` §9.2, D15); this scene
  condition can then be dropped. The matrix lists it (section E).
  **M2 (D15, patch 0013):** lit-node materials now follow Goo's Backface
  Culling, and Armory's Two-Sided no longer decides for them. The rig keeps
  Two-Sided on only so that its export is unchanged from M1; with or without
  it, the material is drawn from both sides.
- **Shadowed scenes (M2): equal shadow depth ranges.** With an orthographic
  camera both engines fit the sun's shadow to a depth range that by default
  spans hundreds of units, which gives coarse shadow texels on both sides
  (M1's Goo renders, at the default clip end of 1000, had sun texels of
  about 0.54 m, so their sun shadows were coarse smears). The scenes set the
  camera's clip range to 0.1–7.0. Goo splits −7.0..+7.0 into its cascades:
  with four, the scene falls in the last one (−3.15..−7.0), with texels of
  about 4.7 mm at 1024, about one image pixel. The sun's Armory clip range is
  3.0–5.5 around the scene (Armory fits its cascades to the camera's
  orthographic box over that range; the camera's clip range does not enter
  them). A spot light's Armory shadow field of view is set to 1.1 × its
  cone, since Armory's default (0.84 rad) is narrower than the scenes' 0.9 rad
  cone and Goo's cube map covers any cone. These are scene values recorded in
  the report (`s2r.shadow_conditions`), not render settings. **Flagged, stock
  defect C18:** Armory's exporter writes an orthographic camera's near and
  far planes as −(end − start) and +(end − start), so 0.1–7.0 becomes
  −6.9..+6.9, which still holds the scenes; a camera clip range that does
  not start near 0 would draw nothing in Armory. C18 is not fixed (matrix,
  section B); an opt-in correction is proposed in `C18_PROPOSAL.md`.
- **Shadowed scenes (M2): every shadow receiver in front of Goo's cascade
  fade.** Goo fades its last sun cascade out towards the far end of its range
  (the light's Cascade Fade, 0.1 by default; `lights_lib.glsl`
  `sample_cascade_shadow`). The fade starts at 0.1 × the previous split +
  0.9 × (−clip end): −6.65 with four cascades and −5.6 with one, where the
  previous split is +clip end. The ground is 5.0 in front of the camera, so it
  is clear of the fade in both. With M2's first choice of clip end, 5.6, the
  one-cascade scene's fade would have started at −4.48 and left Goo's sun
  shadow on the ground only about 55 % dark. Armory has no such fade
  (`std/shadows.glsl` blends between cascades only). **Flagged:** a Goo scene
  whose shadows fall inside the fade range will have lighter sun shadows
  there than Fuzion draws; this is a matrix row (C.2, not implemented).
- **Shadowed scenes (M2): one-cascade scene at 4096.** One cascade spans the
  whole −7.0..+7.0 range (bounding radius about 7.1), so at 1024 Goo's texels
  would be about 14 mm, several image pixels. The one-cascade scene
  (`lit_s2r_shadowspot_forward`) sets Armory's Cascade Size to 4096; Goo's
  cascade size is pinned from it (table above), which gives about 3.5 mm.
  Armory also uses the cascade size for its spot shadow maps, so this scene's
  spot map is 4096 in Krom (Goo's spot uses its cube size, 512). The other
  shadowed scenes keep 1024.
- **Shadowed scenes (M2): Goo's hard shadows.** Soft shadows stay off (above)
  and each light's radius is small; the analytic reference has Goo's hard
  shadows with Goo's bias. Armory's 3 × 3 PCF softens each edge by about one
  texel, so a band of ±3 pixels around the analytic shadow boundaries has
  its own pass mark (plan §6.4). Cascade blending and EEVEE's shadow filter
  are not reproduced (matrix, C.2).
- **Culling scene (M2): objects float 0.15 above the plane.** An object
  touching the plane at one point lets light through around the contact in
  both engines, because the shadow bias is larger than the gap there; the
  result depends on each engine's bias and filter rather than on the
  feature tested. The stock-material ball's own pixels are left out of the
  comparisons (its shading is stock Armory's, unchanged by Fuzion); its
  shadow on the lit-node plane is compared.
- **Uniform world colour.** Every lit scene uses one world colour, so the
  ambient term is exact on both sides (plan §6.3). Fuzion handles any world;
  only uniform worlds are exact (matrix, C.2 Ambient).
- **Contact shadows off on every light** and, in the unshadowed scenes,
  shadows off on every light, so the scenes have an analytic reference.
- **C18 scenes: Armory's Clear background** (from the C18 Windows run). The
  eight C18 coverage scenes (`lit_s2r_orthoclip_*`, `_orthoshift_*`,
  `_orthoshiftonly_*`, `_orthooff_*`) set Render Path > Background to
  *Clear*; every other scene keeps Armory's default, *World*. Stock Armory's
  World background is a sky sphere that cannot fill an orthographic view
  (stock defect C20, matrix section B): forward keeps earlier frames where
  nothing is drawn and draws a ring of world colour, also over panels. The
  world itself, its lighting and its irradiance are unchanged (the setting
  only decides whether the sphere is drawn and whether forward clears
  colour). **Flagged difference from Goo's look:** where nothing is drawn,
  Goo shows the world colour; with Clear, Krom shows the world colour in
  forward and black in deferred. Those pixels are never compared with Goo;
  `empty_*` checks them on their own (one uniform colour, unlike any panel),
  so no difference in the panels can hide there. `lit_s2r_orthoworld_*` keeps
  the World background and measures C20 (`c20.*.sky_dome_as_documented`).
- **C20 scenes (patch 0016): Armory's World background, compared whole.**
  The C20 scenes (`lit_s2r_orthofill*`, `_orthoworld*`, `_orthosky_*`,
  `_orthoenv*`) keep the World background. With the C20 setting in effect
  Krom fills every empty pixel with the world along the camera's forward
  axis, as Goo does, so background pixels are compared with Goo
  (`krom_vs_goo`) and checked on their own (`background_*`, the world
  colour within 1 level). Stock-material panels are left out of the Goo
  comparison, as before.
  - **Film > Transparent** (`lit_s2r_orthofilltransparent_*`): Goo's render
    keeps the film opaque (the row above), so it draws the world colour,
    which is what Krom draws there (the camera clear colour, here the world
    colour). **Flagged difference from Goo's default:** Goo's own render of
    a transparent film has no background (alpha 0); a Krom window has none
    either way. **Radiance is off in these two scenes** (irradiance stays
    on), because of the stock defect C23: with Film > Transparent, Armory
    names a radiance map it never writes and the game never finishes
    loading the world. A transparent film's world takes Armory's
    background-colour path, whose shaders never sample a radiance map, so
    this changes nothing drawn; `c23.*.workaround` checks that, and the
    export-only scenes `identity_transparent_*` keep Radiance on to measure
    C23 itself.
  - **Sky Texture** (`lit_s2r_orthosky_*`): Armory's sky model is its own,
    so its colour against Goo is for information only; the scene checks
    that the background is one colour along the forward axis, equal to
    Krom's perspective view in that direction.
  - **Environment Texture** (`lit_s2r_orthoenv*`): an HDR image (linear, no
    8-bit step) of flat colour cells, so each direction's colour is exact
    and the view axis is kept at least a quarter cell from a cell edge.
    Since C20 run 1 (H7) the test writes this file itself as Radiance RGBE
    (`tools/baseline/rgbe.py`), with cell colours that RGBE stores exactly;
    Blender's `Image.save()` had stored them sRGB-encoded.
    `c20.*.env_fixture` checks every pixel of the exported file.
  - **Open views** (`orthosky`, `orthoenv`, `orthoenvoff`): the authored
    view shows only the background, so a one-colour authored frame is the
    expected image (accepted only with a passing read-back self-test), and
    moving the orthographic camera sideways must give the same image as
    the authored state (less than 0.1 % changed).
  - **Vignette** (`lit_s2r_orthofillpost_*`): the one parity scene with a
    post-process on, Armory's compositor Vignette. Goo's reference render
    has no equivalent, so this scene is not rendered in Goo: its Krom
    captures are compared with `lit_s2r_orthofill_*`'s (which are compared
    with Goo) with Armory's vignette formula applied.

## How the comparison avoids hiding differences

- The settings only remove effects that the Fuzion side does not compute at
  all (accumulation, film filter, dither, soft penumbrae), or set values that
  the two engines must share (shadow-map resolution). Lighting, light units,
  the light threshold, the world and materials stay as authored.
- Every reference render is also checked against the **analytic** reference
  where one exists. A setting that changed Goo's result would show up as a
  Goo-versus-analytic failure, not only as a Krom-versus-Goo difference.
- Deviations from Goo's defaults are listed in every render's JSON and in the
  `parity.goo_settings.*` results, which name each changed setting.

Provenance: original Fuzion documentation.
