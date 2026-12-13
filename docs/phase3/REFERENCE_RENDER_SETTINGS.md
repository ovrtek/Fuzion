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
| Shadow cascade size | 1024 | Armory's `rp_shadowmap_cascade` (1024 by default) | as above | — | as above |
| Sun cascade count | 4 | Armory's `rp_shadowmap_cascades` (4 by default) | as above | — | as above. Cascade split distances still differ; measured in M1. |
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
- **Uniform world colour.** Every lit scene uses one world colour, so the
  ambient term is exact on both sides (plan §6.3). Fuzion handles any world;
  only uniform worlds are exact (matrix, C.2 Ambient).
- **Contact shadows off on every light** and, in the unshadowed scenes,
  shadows off on every light, so the scenes have an analytic reference.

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
