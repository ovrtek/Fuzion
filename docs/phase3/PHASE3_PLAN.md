# Fuzion Engine — Phase 3 implementation plan (Fuzion 0.2: NPR lighting)

Status: **approved on 13 December 2026** (decisions D7–D12, §9, with the
conditions recorded there). **M0 is validated** (Windows retest: 0 failures on the
Fuzion SDK, `docs/phase3/M0_STATUS.md` §5). **M1 is validated** (§9.3).
**M2 part 1 is validated** (Windows rerun: 0 failures on the Fuzion SDK,
`docs/phase3/M2_STATUS.md` §11; §9.6 here). **M2 part 2 is authorised and in
progress**: Shader Info, Toon BSDF, per-node light groups, Self Shadows and
the C18 correction (§9.5). Closed so far in part 2, each by its own Windows
acceptance: the C18 correction (patch 0014), Toon BSDF (D18, patch 0015)
and the C20 World background for orthographic scene cameras (D19/D20,
patch 0016, under D21) (§9.11). Shader Info gates 2a (four outputs) and 2b
(light groups) are closed (§9.12–§9.14). **F3 is closed** (19 December
2026, §9.15): its correction F3-A (patch 0018) passed on Linux and Windows,
and **`FuzionSDK-f3a`** (built from `b7584c2`, patches 0001–0016 and 0018)
is the accepted SDK baseline, with `FuzionSDK-si-2b` the previous one.
**Next: Shader Info gate 2c (Self Shadows)**, eligible for separate
authorisation since F3's closure, not yet authorised. M3–M5 follow, each
only after the previous step's Windows run has 0 failures on the Fuzion
SDK. *(Updated 19 December 2026, at F3's closure. This read: "**Next:
Shader Info**, planned for review in `SHADER_INFO_PLAN.md`.")* Phase 2 is validated
(`docs/phase2/STATUS.md`); C13 stays outstanding and is tracked separately; it
does not block this phase (§8).

Phase 3 delivers, in this order:

1. **The NPR lighting infrastructure**: lighting results available inside
   the material graph, in Goo Engine's light units, in forward and deferred
   projects (D1).
2. **Shader to RGB.**
3. **Shader Info**: Diffuse Shading, Cast Shadows, Self Shadows, Ambient
   Lighting, Half-Lambert.
4. **Light Groups**: lighting masks, shadow masks and per-node groups.
5. Then **Light Info**, **Toon BSDF**, and **Shadow ID** (the separation of
   self-shadows), as in the Phase 1 roadmap.

Each feature gets a reference scene, a Goo Engine render, a Krom capture, a
parity measurement, a moving-light variant and a skinned variant before it is
called implemented. That is the same standard Twirl met in Phase 2.

Everything below comes from reading the sources: Goo Engine 4.4.3
(`source/blender/draw/engines/gooengine/`, `source/blender/gpu/shaders/material/`)
and Armory 26.02 (`armory/blender/arm/material/`, `armory/Shaders/std/`,
`armory/Sources/iron/`). File references are to those trees.

---

## 1. What the sources show

### 1.1 How Goo lights a material

Goo renders with EEVEE Legacy, a forward renderer. Every BSDF node evaluates
lighting where it sits in the graph, so a node's output already contains
light. That is what Shader to RGB and Shader Info read.

**Per-light data** (`eevee_lights.cc`, `eevee_light_setup`):

- `l_color` = light colour × energy × a *shape factor* that converts the
  light's power to radiance (`light_shape_radiance_get`):

  | Light | Shape factor |
  |---|---|
  | Point, spot | `1 / (4π r² · π)`, r = light radius |
  | Sun | `(1/π) · (1 + 1/r²)`, r = tan(angle / 2) |
  | Area | `(1/π) / area` |

- `l_diff`, `l_spec`: the light's Diffuse and Specular factors.
- `light_group_bits[4]`: the light's groups.
- Point and spot lights use **soft falloff by default** (`LA_USE_SOFT_FALLOFF`
  in `DNA_light_defaults.h`), which makes them disk lights.

**Diffuse term per light** (`lights_lib.glsl`, `light_diffuse`). With
`I(cosθ, f)` the horizon-clipped sphere integral (a lookup table in EEVEE)
and d the distance to the light, the diffuse radiance a light delivers is:

| Light | Diffuse radiance (before shadows) |
|---|---|
| Point/spot, soft falloff (default) | `C·E · I(N·L, r²/(d²+r²)) / (4π² (d² + r²))` |
| Point/spot, soft falloff off, outside the sphere | `C·E · I(N·L, r²/d²) / (4π² d²)` |
| Sun | `C·E · I(N·L, r²/(1+r²)) / π` |
| Area | LTC integral of the quad or disk |

For small lights `I(cosθ, f)` is close to `max(cosθ, 0)`.

**Visibility per light** (`light_attenuation`, `light_shadowing`):

- light-group test (none shared → 0)
- spot cone (`spot_attenuation`, a smoothstep on the cone ellipse)
- back side of spot and area lights
- a distance window (`distance_attenuation`, influence radius from the
  scene's light threshold, default 0.01)
- shadow map, gated by the material's shadow groups
- contact shadows (screen-space ray march), separately

**Shader to RGB** (`gpu_shader_material_shader_to_rgba.glsl`) returns the
closure's accumulated radiance and `1 − transmittance`. For a Diffuse BSDF
that radiance is
`albedo × (Σ l_color·l_diff·visibility·diffuse + world diffuse × AO)`
(`closure_eval_diffuse_lib.glsl`).

**Shader Info** (`closure_eval_surface_lib.glsl`, `calc_shader_info`) loops
over every light in its groups and returns:

| Output | Computed as | Notable |
|---|---|---|
| Diffuse Shading | `Σ l_color·l_diff·light_diffuse` | **No visibility at all**: no shadows, no spot cone, no distance window. Area lights are masked to their front side. |
| Cast Shadows | `1 − Σ(1 − vis·contact)·w / max(Σw, 1)`, `w = max(l_color)·l_diff` | `vis` includes the spot cone and distance window, so outside a spot's cone counts as shadow. Only lights in the shadow groups contribute. |
| Self Shadows | same weighting, shadow test with the Shadow ID check inverted | only shadows the object casts on itself |
| Ambient Lighting | world diffuse lighting at N | |
| Half-Lambert | `Σ (0.5·N·L + 0.5)` over the lights | a **sum**, not an average; no cone, no shadows |

These behaviours look like accidents but are what Goo renders, and toon
materials are tuned against them. Fuzion reproduces them as they are.

**Light groups** (`DNA_light_defaults.h`, `DNA_material_defaults.h`,
`rna_material.cc`, `rna_light.cc`, `rna_nodetree.cc`):

- `Light.light_group_bits`, `Material.light_group_bits`,
  `Material.light_group_shadow_bits` and, on a Shader Info node with
  `use_own_light_groups`, the node's own pair. All are four 32-bit integers,
  default `{0, 0, 0, 1}`, readable from Python.
- A light lights a material only when their bits share a bit. This applies
  to **all** lighting of the material, not only Shader Info.
- Shadows from a light reach a material only when the light shares a bit
  with the material's shadow groups.

### 1.2 How Armory lights a material

**After the graph, not inside it.** `cycles.parse_shader_input` reduces a
shader socket to eight GLSL expressions: base colour, roughness, metallic,
occlusion, specular, opacity, IOR and emission. `make_mesh.make_forward_base`
then writes the lighting code after the graph.

**Light sources**, three mutually exclusive modes (`make_renderpath.py`):

| Mode | When | Shader data |
|---|---|---|
| `_Sun` | a sun exists (one is used) | `sunCol`, `sunDir`, cascaded shadow map |
| `_SinglePoint` | exactly one point or spot light, no shadow atlas | `pointPos`, `pointCol`, spot uniforms |
| `_Clusters` | more than one, or atlas on | `lightsArray` (3 × vec4 per light), `clustersData` texture |

Clustered lights are culled per cluster at the radius
`sqrt(strength / 0.004)` (`LightObject.getRadius`), with no smooth window.

**Light units** (`exporter.py`, `export_light`; `light.glsl`, `math.glsl`):

| Light | Armory | Goo (same light, small radius) | Goo ÷ Armory |
|---|---|---|---|
| Sun | `C·E·0.325 · max(N·L,0)` | `C·E/π · I` | 0.979 |
| Point, spot | `C·E·0.01 · max(N·L,0) / d²` | `C·E · I / (4π² (d² + r²))` | **≈ 2.53** at d ≫ r |

So the same point light is about **2.5 times brighter** in Goo than in
Armory. Shader Info's Diffuse Shading is usually fed into a colour ramp with
fixed thresholds, so these numbers must match Goo's, not Armory's.

**Deferred is Armory's default renderer** (`props_renderpath.py`: `rp_renderer`
default `Deferred`). Blended materials already use forward shading in a
deferred project: `make_mesh.make` builds them with `make_forward`, and
`RenderPathDeferred.hx` draws the `blend` context into `tex` after the
lighting pass and the sky.

**Uniform hooks exist.** `iron.object.Uniforms` has `external*Links`
arrays, so new per-frame uniforms need no change to Iron's uniform code.
Light arrays are filled in `LightObject.updateLightsArray`.

**Colour output** (`compositor_pass.frag.glsl`): the "None" tonemapper applies
`pow(c, 1/2.2)`; with tonemapping Off the compositor applies no curve.
Blender's Standard view transform applies the piecewise sRGB curve. Twirl's exact parity in
Phase 2 only involved 0 and 1, where all three agree. **Mid-tones have not
been compared yet**, and lit features are mostly mid-tones (C9, §3.9).

---

## 2. Scope

**In Phase 3**

| Item | Target |
|---|---|
| Lit-node infrastructure | Forward projects and deferred projects (forward pass, D1); sun, single point/spot, clustered lights; Krom first (D4) |
| Shader to RGB | Exact for Diffuse, Emission, Toon (→ Diffuse) and their Mix/Add Shader combinations; approximate for specular; Transparent and Holdout classified from measurement |
| Shader Info | All five outputs, material and per-node light groups |
| Light Groups | Lighting and shadow masks on every material that needs them |
| Light Info | Colour, Power, Perceptual Power, updating with animated lights |
| Toon BSDF | Maps to Diffuse, as Goo does |
| Shadow ID and Self Shadows | ID layer in the shadow pass; last milestone, separate approval (D12) |
| Colour transfer (C9 part) | Exact sRGB output for the Standard view transform |
| Tests | Reference scenes, Goo renders, Krom captures, analytic references, moving-light and skinned variants, vsync-off frame times |

**Not in Phase 3**, kept in the compatibility matrix with their phase:

- several shadowed suns (C8, Phase 5); Fuzion uses Armory's one sun
- contact shadows (Goo's screen-space ray march); not implemented
- Goo's soft shadows (random sampling accumulated over many render samples);
  Armory's PCF is used, parity measured with shadow edges reported apart
- irradiance volumes and reflection probes inside Shader to RGB
- area lights in the light loop beyond Armory's own LTC area light
- Screenspace Info, Curvature, Set Depth, procedural nodes (Phase 4)
- outlines, transparency settings, compositing (Phase 5)

---

## 3. Design

### 3.1 Lit-node materials

The exporter marks a material **lit-node** when its graph contains Shader
to RGB or Shader Info, or when light groups change how it is lit (§3.6).
Every other material is exported exactly as today.

For a lit-node material:

- The graph is parsed as usual; the new nodes emit calls into the Fuzion
  light library (§3.2).
- Its surface output still gets lighting after the graph, but from the Fuzion
  light library instead of Armory's, so light groups and Goo's units apply to
  the whole material. A graph that ends in Emission (the usual toon setup)
  gets no lighting after the graph, as in Goo.
- In a deferred project it is drawn in a forward pass (§3.7).

Detection is a pure function of the material and the scene's lights, run
once per export, with a unit test per rule.

### 3.2 The Fuzion light library (`fz_lighting.glsl`)

A GLSL include, emitted only into lit-node materials. Planned interface:

```glsl
struct FzLight {          // one light, evaluated at a surface point
    vec3  L;              // direction to the light
    float dist;
    vec3  radiance;       // l_color * l_diff, Goo units
    float diffuse;        // light_diffuse(): Goo's per-type diffuse term
    float atten;          // cone, back side, distance window
    float shadow;         // shadow-map visibility, shadow groups applied
    float weight;         // max(l_color) * l_diff, for Cast Shadows
    bool  inGroups;       // light groups vs the material's or node's groups
};

int    fz_light_count();
FzLight fz_light(int i, vec3 P, vec3 N, ivec4 groups, ivec4 shadowGroups);
float  fz_sphere_integral(float cosTheta, float formFactor);
vec3   fz_ambient(vec3 N);
```

- **One loop over every light**, sun first, then point and spot lights,
  without cluster culling, capped at `rp_max_lights` (16 by default). That is
  Goo's behaviour: it evaluates every light. The cost is linear in the light
  count; it is measured in M5 (D8).
- **Light sources.** The loop reads Armory's existing data in all three modes
  (`_Sun`, `_SinglePoint`, `_Clusters`), plus a Fuzion array with the extra
  per-light values Goo needs (§3.3).
- **Shadows.** It calls Armory's own shadow functions (`std/shadows.glsl`:
  cascades, cube maps, the atlas variants) so shadow maps, bias and filtering
  stay Armory's. Only the place where the result is used changes.
- **Units.** `radiance` and `diffuse` follow Goo's formulas in §1.1.
- **Sphere integral.** `fz_sphere_integral` is the horizon-clipped sphere
  form factor, written from the published closed-form solution, not copied
  from EEVEE's code or table (D3, §11). **M0 measured it:**
  - Goo's 64 × 64 table holds this closed form at its nodes (within 1.9e-6).
  - But Goo reads the table with bilinear filtering, and between the nodes
    that differs from the exact curve by up to 2.0e-2.
  - Fuzion therefore evaluates the closed form at the same nodes and
    interpolates the same way. The result is within 2.7e-4 of Goo's lookup,
    executed on a GPU (target 1e-3).
  - It costs four closed-form evaluations per light. If M1 or M5 shows this
    is too slow, the same values can be computed once into a 64 × 64 texture
    at load time.
- **Ambient.** Armory's spherical-harmonic irradiance (`shIrradiance`), scaled
  so that a uniform world colour c gives c, as in Goo. The scale is measured,
  not assumed. **Moved from M0 to M1:** it needs a lit material under a
  uniform world in both engines, which only exists from M1.

### 3.3 Light data

**Exporter** (new fields in each light's data):

| Field | Source |
|---|---|
| `fz_color` | `color × energy × Goo shape factor` (§1.1) |
| `fz_diff`, `fz_spec` | `diffuse_factor`, `specular_factor` |
| `fz_radius`, `fz_soft_falloff`, `fz_type` | light radius or sun angle, `use_soft_falloff`, sphere/disk/sun/area |
| `fz_influence` | Goo's influence radius: custom distance, or from the light threshold |
| `fz_groups` | `light_group_bits` (four integers) |

Armory's own fields are unchanged, so stock materials see the same lights as
before.

**Runtime**: `LightObject.updateLightsArray` fills a parallel
`fzLightsArray` in the **same loop**, so both arrays always list the same
lights in the same order. The sun and the single point light get Fuzion
uniforms the same way. Animated lights (position, colour, energy) update every
frame, as Armory's do. This needs an SDK patch (§4); doing it from outside
`LightObject` would mean re-implementing its culling order, which is fragile.

**Scene format**: the new fields are optional in `TLightData`
(`SceneFormat.hx`) and in the C10 field table, and read from JSON and
ArmPack alike. Scenes without them load as before.

### 3.4 Shader to RGB

- **Parse.** The parser calls `cycles.parse_shader_input` on its Shader input,
  which returns the eight surface expressions of the incoming shader. That
  call overwrites the parser's current output state, so the Fuzion parser
  saves and restores `state.out_*` around it. Otherwise a Shader to RGB
  feeding, for example, a Principled BSDF's roughness would erase that
  Principled BSDF's colour.
- **Evaluate.** It emits `fz_shade(surface, P, N, V, groups, shadowGroups)`:
  - Diffuse: `albedo × (Σ radiance·diffuse·atten·shadow + ambient × AO)`,
    Goo's diffuse closure
  - Emission added unchanged
  - Specular: Armory's GGX (`specularBRDF`) scaled by Goo's units; close to
    Goo's, not identical
  - Alpha: the incoming opacity
- **Output** Color and Alpha, as ordinary RGB and float values the rest of
  the graph can use (ramps, maths, mix).

Exact for Diffuse, Emission, Toon (as Diffuse) and mixes of those. Specular
parts (Principled, Glossy) are approximate (D10). Transparent and Holdout
inputs are measured in M1 and classified from the result, because Armory
represents them differently from Goo's closures.

### 3.5 Shader Info

One parser emits a call to an `fz_shader_info(P, N, groups, shadowGroups)`
function that runs the light loop once and fills the five outputs, using the
formulas in §1.1 as they are, including:

- Diffuse Shading ignores shadows, spot cones and distance;
- Cast Shadows counts a spot's outside-cone area and the distance window as
  shadow;
- Half-Lambert is a sum over lights.

Inputs: Position and Normal sockets (defaults: world position and normal).
With `use_own_light_groups`, the node's bits are written as constants.

**Self Shadows before Shadow ID exists** (until M4): the output equals Cast
Shadows, and the exporter warns once per material. That matches Goo whenever
the object only shadows itself. *(Superseded on 14–15 December 2026, §9.8
and `SHADER_INFO_PLAN.md` §1.3, §5.3: without Goo's Shadow ID option, Goo's
Self Shadows is the shadow-map term alone, with no spot cone or distance
window, so Fuzion computes exactly that; materials with Shadow ID on are
reported for both shadow outputs until Shadow ID is built.)*

### 3.6 Light groups

- **Masking** happens in `fz_light`: `inGroups` and the shadow-group test,
  exactly as Goo's `light_attenuation` and `light_shadowing`.
- **Which materials need it.** A material needs masking when, for some light
  in the scene, its groups share no bit with the light's (the light must not
  light it) or its shadow groups share none with a shadow-casting light's. With
  the defaults (`{0,0,0,1}` everywhere) nothing changes and no material
  switches to lit-node mode.
- **A masked material is lit by the Fuzion library**, in Goo's units (D7, D11),
  including in deferred projects (forward pass). A deferred G-buffer cannot
  carry per-material masks, as the Phase 1 report noted.
- **Bits are static.** Goo stores them as plain properties, not animatable,
  so they are compile-time constants per material and per-light data per
  light.

### 3.7 Deferred projects (D1)

- Lit-node materials in a deferred project get a new mesh context,
  `fz_forward`, built with Armory's forward builder plus the Fuzion library.
  Their `shadowmap` context is unchanged, so they still cast shadows.
- `RenderPathDeferred.hx` draws `fz_forward` into `tex`, after the deferred
  lighting and the sky and before `blend`, with depth test and depth write on.
  This is the same place and target Armory already uses for blended materials.
  It needs an SDK patch, compiled in only when a project has lit-node
  materials (a khafile define, e.g. `rp_fuzion_forward`).
- **What those materials do not get in deferred**: screen-space effects that
  read the G-buffer (SSAO, SSR, SS shadows) do not see them. Goo's legacy
  engine is forward-only, so this matches the reference. It will be listed in
  the matrix.

### 3.8 Light Info and Toon BSDF

- **Light Info**: Goo captures the light's values when the shader compiles.
  Fuzion binds the light by name to a uniform updated every frame, so an
  animated light updates. Identical for constant lights; for animated lights
  it is an improvement, and the difference will be documented.
  Perceptual Power is computed as in Goo, from sRGB to CIE L*.
- **Toon BSDF**: parsed as a Diffuse BSDF, which is exactly what Goo's legacy
  engine does (`gpu_shader_material_toon.glsl`, "Fallback to diffuse").

### 3.9 Colour transfer (part of C9)

Without an exact output transfer, no lit feature can pass parity in
mid-tones. M0 adds:

- a Fuzion compositor option that applies the piecewise sRGB curve;
- a parity scene with a grey ramp from 0 to 1, rendered by Goo and captured in
  Krom, which must match within one 8-bit step.

**Changed during M0:** the option is a new tonemap choice, "Standard (sRGB)"
(SDK patch 0006). It is **not** selected automatically from the view
transform, as first planned. An automatic mapping would change the output of
every existing project that happens to use the Standard view transform. That
would contradict §3.10 (no change for projects without Goo nodes) and override
the tonemap the user chose. The Standard option is appended to the end of the
tonemap list, so the tonemap stored in existing `.blend` files is unchanged.
With Post Process enabled, Armory picks the tonemapper at run time, so the
exporter warns that Standard is not applied there. A later convenience (for
example, a warning when the view transform is Standard but the tonemap is not)
can be added without changing any output.

AgX and Filmic stay in Phase 5.

### 3.10 No change for projects without Goo nodes

Every addition is emitted only when used. A project with no lit-node material
compiles to byte-identical shaders and identical scene data, apart from the
optional new light fields; the existing `regression.identical_output` test
enforces that. The corpus grows to cover each light mode: sun only, one point,
several points, spot, shadow atlas on and off, forward and deferred.

**One documented exception (M0).** Armory copies its compositor shader source
into every build, so that file carries patch 0006's inactive
`#ifdef _CToneStandard` block in every project. The identity test accepts it
only if removing exactly that block gives the stock file byte for byte and
`_CToneStandard` is not defined. The preprocessor drops the block before
compilation, so it cannot change what the GPU runs; compiled GPU shader
binaries are not part of the comparison. Later patches that change shared
shader sources get the same kind of narrow, checked allowance or are emitted
only when used.

---

## 4. Planned SDK patches and Fuzion files

**SDK patches** (in the fork, D2; each one small, upstream-shaped, with its
touched files' upstream hashes pinned as today). They are lettered here and
get numbers after the existing series (0001–0005, and the C13 fix if it lands
first) when they are written:

| Patch | Files | Change |
|---|---|---|
| A | `LightObject.hx`, `SceneFormat.hx`, C10 field table | Parallel `fzLightsArray` and sun/single-light data, filled in the same loop; optional light fields |
| B | `make_mesh.py` | Two hook points: lit-node surface lighting, and the `fz_forward` context |
| C | `RenderPathDeferred.hx` | Draw `fz_forward` after deferred lighting, under `rp_fuzion_forward` |
| D | `compositor_pass.frag.glsl`, `make_renderpath.py` | sRGB output for the Standard view transform (C9 part) |
| E (M4, D12) | shadow-map pass and `make_depth.py` | Shadow ID layer |

**Fuzion package** (`engine/fuzion_armory`, installed into the SDK copy as
today):

- `nodes/shader_to_rgb.py`, `nodes/shader_info.py`, `nodes/light_info.py`,
  and a Toon BSDF mapping
- `lighting.py`: lit-node detection and light-group rules
- `export_lights.py`: the new light fields
- `glsl/fz_lighting.glsl`, `glsl/fz_shader_info.glsl`, `glsl/fz_shade.glsl`
- Haxe: `fuzion/LightLinks.hx` (uniform links), kept in the build only when
  lit-node materials exist

**As built in M1** (`M1_STATUS.md` §1): patch A is `0007` (it also carries the
exporter's light and world hooks and `Uniforms.hx`), B is `0008`, C is `0009`
and D is M0's `0006`. The Fuzion files are `litnodes.py` (detection),
`lights.py` (light fields and warnings), `worlds.py` (world fields),
`lighting.py` (the generated light library), `hooks.py` (hook registration
and defines), `glsl/fz_lighting.glsl`, `nodes/shader_to_rgb.py`, and the Haxe
class `fuzion.Lights` (`engine/Sources/fuzion/Lights.hx`) in place of
`LightLinks.hx`.

**Added by the M1 retest:** patch `0010` fixes stock Iron's cluster culling
for orthographic cameras (C14, `M1_RETEST_ANALYSIS.md` §2). It is a stock
defect fix, not one of the planned patches A–E.

---

## 5. Milestones

Each milestone ends with the full suite here (headless, Linux) and **one run on
your Windows machine** with the existing procedure. A milestone is complete
only when its Windows run has 0 Fuzion failures.

| # | Milestone | Main work | Size | Acceptance |
|---|---|---|---|---|
| **M0** | Lighting test foundation | Colour transfer (§3.9); Goo reference-render settings for lit scenes (§6.3); analytic light references; light-animation and fixed-pose capture in the probe; vsync-off timing phase; identity corpus for every light mode | M | Grey ramp: Krom = Goo within 1/255; `fz_sphere_integral` within 1e-3 of Goo's table; Goo-free corpus byte-identical |
| **M1** ✅ validated | Lit-node infrastructure + Shader to RGB | Patches A–C; light library; light export; Shader to RGB; `fz_forward` in deferred | L | Diffuse BSDF → Shader to RGB → Emission under sun, point and spot, forward and deferred, JSON and binary: Krom vs Goo within tolerance (§6.4), static, moving light and skinned |
| **M2** | Shader Info + Toon BSDF | Five outputs; per-node groups; Self Shadows provisional (§3.5); D13 (a) as patch 0012 (§9.1); Backface Culling → Two-Sided for lit-node materials (D15, patch 0013, §9.2); Goo's shadow bias (patch 0011, §9.4) | M | Each output as an image: Krom vs Goo and vs analytic; the Goo quirks in §1.1 reproduced; classic toon setups (Shader to RGB or Shader Info → constant ramp) within tolerance |
| **M3** | Light Groups + Light Info | Masks, shadow masks, masked materials lit by Fuzion; Light Info with animated light | M | Three lights × three materials with crossed groups; shadow-group scene; Light Info constant and animated |
| **M4** | Shadow ID + Self Shadows | Patch E; ID layer; 4-tap compare | L | Self-shadow scene: an object shadowing itself and another; Self Shadows vs Goo; feature off = byte-identical shadow pass. **Needs D12.** |
| **M5** | Phase 3 validation | NPR Antivirus-style test rig: skinned, toon material, moving sun and point light, gameplay checks still passing; frame times (vsync off) for stock vs lit-node materials at 1, 4 and 16 lights; matrix and docs | M | All lit scenes pass on Windows; gameplay phases still pass; frame-time report |

Sizes as in the Phase 1 report: S up to 3 days, M 1–2 weeks, L 2–4 weeks.

Running alongside, not blocking: §8.

---

## 6. Test plan

### 6.1 Scenes

Generated by the harness, like today's phases, each with a Goo render and a
Krom capture of the same camera and frame:

| Scene | Contents | Milestone |
|---|---|---|
| `lit_transfer` | Emission grey ramp, 0–1 in 32 steps | M0 |
| `lit_s2r_sun`, `lit_s2r_point`, `lit_s2r_spot` | Sphere and plane, Diffuse → Shader to RGB → Emission, uniform world colour | M1 |
| `lit_s2r_mix` | Diffuse/Emission/Transparent mixes, and a Principled for the approximate case | M1 |
| `lit_info_outputs` | One material per Shader Info output, sun + point + spot | M2 |
| `lit_shadows` | Cast Shadows from a sun (cascades) and a point light (cube map) | M2 |
| `lit_toon` | Shader to RGB → constant Color Ramp; Shader Info Half-Lambert → ramp; OKLab-free | M2 |
| `lit_groups` | Three lights in different groups, three materials with crossed lighting and shadow groups, one Shader Info with own groups | M3 |
| `lit_light_info` | Light Info driving an emission, constant and animated light | M3 |
| `lit_self_shadow` | A torus shadowing itself next to a box | M4 |
| `lit_rig` | Skinned rig with a toon material, playing an action, moving light | M1–M5 |

**Variants** for every lit scene: forward and deferred renderer; JSON and
binary scene data where loading differs; and three captures per scene:

- static
- with the light moved to three positions
- for `lit_rig` and the skinned variants, the action frozen at three fixed
  frames

The probe sets these states itself (new probe steps), and Goo renders the
same frames.

### 6.2 References

Three images per state, as for Twirl:

- **Goo render**: Goo Engine 4.4.3, legacy engine (`BLENDER_EEVEE`), the
  settings in §6.3;
- **Krom capture** on Direct3D 11;
- **analytic reference**: a NumPy evaluation of the §1.1 formulas for
  unshadowed scenes (sphere and plane, known normals). This tells which of
  the two renderers drifted when they disagree.

### 6.3 Goo reference-render settings

Approved as the definition of equivalent scene conditions, provided they are
documented, applied the same way every time and do not hide real differences.
`docs/phase3/REFERENCE_RENDER_SETTINGS.md` lists each setting with Goo's
default, the reason, and every deviation from Goo's default look; the suite
fails if a setting cannot be applied. Chosen so that Goo renders what Fuzion
is meant to reproduce, and recorded with each render:

- Standard view transform, Look None, exposure 0, gamma 1, dither 0
- render samples 1 and film filter size 0, so no accumulation or film filter
- soft shadows off (`use_soft_shadows`); contact shadows off on every light
- shadow cube and cascade sizes and cascade count equal to Armory's settings
- AO, SSR, bloom, motion blur and volumetrics off
- uniform world colour, so ambient lighting is exact on both sides

### 6.4 Metrics and tolerances

- Existing metrics: mean ΔE_OK × 100 ≤ 1.0, at most 1% of pixels over 2,
  SSIM reported.
- **Shadow edges** (from M2): a band of ±3 pixels around the shadow
  boundaries of **Goo's shadow model** (the analytic reference's hard
  shadows with Goo's bias, `references.s2r_shadow_edge_band`) is measured
  separately: at most 10 % of its pixels may be over ΔE_OK × 100 = 10
  (`run_tests.S2R_BAND_*`); outside it the tolerances above apply. The band
  comes from the scene description, never from the images being compared,
  so it cannot grow to hide a difference; `goo_vs_analytic` shows that Goo's
  own renders follow the same boundaries. Basis: Armory's 3×3 PCF against
  the hard analytic shadow puts 0.27–3.2 % of band pixels over 10, and at
  most 0.03 % of the pixels outside the band over 2 (15 states of four
  scenes: `shadows_forward`, `shadowspot`, `shadowpoint`, `cull`;
  `M2_STATUS.md` §2.3). Negative tests: a missing shadow, a shadow moved by
  8 pixels and an edge moved by 2 pixels all fail. Goo's model was also
  checked against real Goo renders (`M2_STATUS.md` §2.4).
- **Toon thresholds**: for constant ramps, the share of pixels on the wrong
  side of a threshold is reported; target below 0.5% outside shadow edges.
- **Frame times**: vsync off, at least 300 frames and 8 s after a 2 s
  warm-up; mean, p50, p95, p99 and max per phase; 1, 4 and 16 point lights
  plus a shadowed sun; stock in M0, stock vs lit-node material in M5. Each
  report names the GPU Krom used, sampled inside the timed window: the
  adapter that holds Krom's GPU memory, from Windows' per-process counters
  and the DXGI adapter list, with each adapter's engine load and memory,
  `nvidia-smi` and Krom's CPU load also recorded.
  Engine load never names the adapter: on the test laptop both GPUs' 3D
  engines work for Krom (`M0_STATUS.md` §5.2); when memory does not single
  out one adapter, the run is reported as not identified. The preferred
  target is the RTX 5070 Laptop GPU, which all six M0 frame-time runs used.

### 6.5 Regression

Unchanged and extended:

- Goo-free byte identity for every light mode (§3.10);
- the Phase 2 gameplay phases, Twirl and the C1/C2/C10/C12 checks on every
  run;
- unit tests for detection rules, light-field export, the parser
  state save/restore and the sphere integral.

---

## 7. Expected parity

| Feature | Expected | Why |
|---|---|---|
| Shader Info Diffuse Shading, Half-Lambert | **Exact** within float precision | Same formulas, same units; no shadows involved |
| Shader Info Ambient | **Exact** for uniform worlds; close otherwise | Armory's 9-coefficient SH vs EEVEE's world probe |
| Shader to RGB of Diffuse, Emission and mixes | **Exact** away from shadow edges | Same light model |
| Cast Shadows, shadowed Shader to RGB | **Close**; shadow edges differ | Armory's PCF vs EEVEE's hardware-compare filtering; bias differs |
| Light Groups | **Exact** | Bit tests |
| Light Info | **Exact** for constant lights | |
| Shader to RGB with specular | **Approximate** | Armory's GGX vs EEVEE's LTC-based specular |
| Self Shadows (M4) | **Close** | Shadow-map layout and bias differ from Goo's |
| Soft shadows, contact shadows | **Not reproduced** in Phase 3 | §2 |

The compatibility matrix will be updated from measured results, not from
this table.

---

## 8. Alongside Phase 3

- **AV TEST on the Fuzion SDK**: open a copy in the Fuzion profile, press
  Play, and run the C13 check (`WINDOWS_RETEST.md` §10). Before M1 if
  possible, so AV TEST's real content informs M1.
- **Gameplay scene**: add a navmesh and agent, a HUD, a character controller,
  audio playback and object removal, with probe checks. Independent of
  lighting.
- **C13**: the Kha patch recommended in `RUNTIME_ANALYSIS_ROUND4.md` §5,
  whenever you decide; Phase 3 does not need it, because the probe's captures already avoid the
  overrun.

---

## 9. Decisions (approved 13 December 2026)

All six were approved, with these conditions:

- **D7**: Goo's units; matching Goo's NPR look takes priority over consistency
  with stock materials.
- **D8**: up to 16 lights, measured at 1, 4 and 16. Lights past the cap must
  not be dropped silently: the exporter reports them (M1).
- **D9**: patches kept reproducible and documented; original installations
  untouched.
- **D10**: Diffuse and Emission must reach exact parity. Principled and Glossy
  approximations are interim and stay documented as limitations, never marked
  equivalent.
- **D11**: approved as recommended.
- **D12**: in Phase 3, implemented last, with regression tests and
  performance measurements.
- §6.3: approved as described there. GPU: RTX 5070 Laptop GPU (preferred
  target) and Intel Graphics.
- After each milestone: 0 failures on the Fuzion SDK; C13 tracked separately.

The table below is the original proposal.

| # | Decision | Recommendation | Benefits | Risks | Alternatives |
|---|---|---|---|---|---|
| **D7** | Light units in lit-node materials | **Goo's units** (§1.2) | Toon thresholds and Shader Info values match Goo; reference renders are comparable | A point light looks about 2.5× brighter on lit-node materials than on stock Armory materials in the same scene | (a) Armory's units: consistent with stock materials, but no Goo parity. (b) Goo's units for every material in a project via a project setting: consistent, but changes existing materials' look; could be added later as an option. |
| **D8** | Which lights a lit-node material evaluates | **Every light, no cluster culling**, up to `rp_max_lights` | Goo's behaviour; no light pops at cluster boundaries | Cost grows with the light count; measured in M5 | Armory's clusters: cheaper, but lights beyond Armory's cluster radius would be missing from Shader Info |
| **D9** | SDK patches A–D (§4) | **Approve** | Light data stays index-aligned; deferred pass and hooks are small and isolated | Four more patches to maintain against upstream | Do everything from the extension: re-implements Armory's light culling order and render path outside them; fragile |
| **D10** | Scope of Shader to RGB | **Exact for diffuse-type closures, approximate specular** | Covers the usual toon graphs exactly | Principled-based graphs differ in highlights | Port EEVEE's LTC specular clean-room: L effort; could follow in Phase 5 |
| **D11** | Materials with light groups but no Goo nodes | **Lit by the Fuzion library in a forward pass**, Goo's units | Goo semantics for light groups on any material | Such materials change look compared with stock Armory lighting (D7) | Mask Armory's own lighting instead: keeps Armory's units, but needs deeper changes to Armory's light loops and still no deferred support |
| **D12** | Shadow ID (M4) | **Approve now; implement last** | Completes Self Shadows | Changes the shadow pass for projects that use it (an extra R32F target); WebGL needs an extension (D4: HTML5 secondary) | Defer Shadow ID to Phase 5 and keep Self Shadows = Cast Shadows with a warning |

Also needed from you:

- whether the reference-render settings in §6.3 are acceptable as the
  definition of "equivalent scene conditions";
- your GPU model (the run showed a 128-byte row pitch, which suggests the
  vendor), for the performance report.

### 9.1 Proposed in M1: D13, reaching 16 lights without the shadow-map atlas

D8 approved evaluating up to 16 lights. In M1 I found that Armory lights at
most **4** point and spot lights in clustered mode unless the shadow-map atlas
is on: `write_data.py` writes `maxLights = 4` into `compiled.inc` and
`make_renderpath.py` defines `rp_max_lights` for Iron only with the atlas
(`M0_STATUS.md` §5.5). The Fuzion light loop reads Armory's light array, so
it has the same cap. M1 reports it (the exporter warns in every project with
more lights than the cap), but does not lift it.

| # | Decision | Recommendation | Benefits | Risks | Alternatives |
|---|---|---|---|---|---|
| **D13** | How a lit-node project gets up to 16 lights without the atlas | **(a) In projects with lit-node materials only, honour the render path's Max Lights whether or not the atlas is on**: a small exporter patch (built in M2 as patch 0012: 0010 became the C14 fix and 0011 the shadow values) behind an extension hook, as patches 0007–0008 do | D8 is met with or without the atlas; Goo-free projects stay byte-identical to stock (checked by the identity scenes); M5 measures 16 real lights | Stock materials in the *same* project are also lit by up to Max Lights (Armory's own data, one setting for the project); one more patch to maintain | (b) **Require the atlas** in lit-node projects (no patch; the M1 warning says so): changes the project's shadow-map layout and its limits. (c) **Honour Max Lights in every project**: the smallest patch, but changes the look and cost of existing Goo-free projects such as AV TEST if they have more than 4 lights, so it needs its own approval under requirement 12. |

**D13 option (a) was approved** after the first M1 Windows run, to be built
in M2 (as patch 0012, §9.4). Until then, M1's scenes stay within 4 point/spot lights
(the largest set, `lights`, has three plus a sun), and `perf_lights_16` is
described as 16 lights of which 4 are lit.

### 9.2 Decided after the first M1 Windows run (13 December 2026)

**D14: C15 in stock materials. No global patch.** Stock Armory forward
materials keep their current behaviour, including in AV TEST: the vertex
shader still reads `wposition` before writing it. Lit-node materials keep
their own per-fragment view vector, which avoids C15. C15 stays an
outstanding compatibility issue in the matrix. An explicitly opt-in
correction may be proposed later; it must not change stock projects by
default.

**D15: map Goo's Backface Culling to Armory's two-sided drawing, for
lit-node materials only. Approved; built in M2**, not in the M1 retest build.
Requirements:

- Only materials on Fuzion's lit-node path. Goo-free projects and every
  stock material are unchanged (identity scenes).
- The authored setting decides: Backface Culling off → both sides drawn;
  on → back faces culled.
- No global render setting changes (not the render path's culling switch,
  not other materials).
- Forward and deferred scenes (`fz_forward`) are tested.
- The frame-time cost is measured and documented.

Design for M2, from the sources:

- Goo's legacy EEVEE culls a material's back faces only when Backface
  Culling is on (`eevee_materials.cc`, `MA_BL_CULL_BACKFACE`; hair is never
  culled). Its shadow pass has no culling at all (`eevee_shadows.cc`), and it
  ignores Blender's separate shadow setting (`use_backface_culling_shadow`):
  objects cast shadows from both sides whatever the material says.
- Armory culls back faces in every context, the shadow map included, unless
  the material's Two-Sided is on (`exporter.py`: `override_context`
  `cull_mode: none` for all contexts).
- So for lit-node materials M2 will set the cull mode per context at export,
  without changing the material's stored Armory properties:
  - mesh and `fz_forward` contexts: `none` when Backface Culling is off,
    Armory's own cull mode otherwise;
  - shadow-map context: `none` always, to match Goo's shadow pass. This
    differs from stock Armory only for open meshes; it is listed separately
    in the matrix and measured.
  - Armory's Two-Sided, if the author turned it on, is kept (never removed);
    the exporter notes a conflict with Backface Culling on.
- The back-face normal flip before the node graph (M1 retest) already
  applies to any lit-node material drawn two-sided.
- Not in D15: Blender's Show Backface (`show_transparent_back`) for blended
  materials, which is a transparency setting, stays in the matrix (C.4).
- **Performance:** with culling off, back faces of closed meshes are
  rasterised and, where they are drawn before the front faces, shaded.
  Expected cost: up to about twice the vertex and rasterisation work for
  those meshes, and extra fragment shading on overdraw; the shadow map
  draws both sides. M2 adds a frame-time scene (lit-node meshes, Backface
  Culling on and off) and reports the difference.

**D15 shadow behaviour approved (13 December 2026).** For lit-node (Goo-node)
materials, Fuzion reproduces Goo:

- camera pass (mesh and `fz_forward` contexts): the authored Backface
  Culling setting decides;
- shadow pass: both sides drawn, whatever Backface Culling says.

Stock Armory materials keep their existing behaviour, and Goo-free projects,
AV TEST included, stay unchanged (identity scenes).

**M2 tests for D15**, each in forward and deferred projects:

| Scene | Content | Checks |
|---|---|---|
| open mesh | An open lit-node mesh (no cap), Backface Culling off and on, under a shadowed sun and a shadowed point or spot light | Export: context cull modes as above; Krom vs Goo, camera view and shadows |
| closed mesh | A closed lit-node mesh, Backface Culling off and on | Same; the shadow should not change with the setting, in Goo or Krom |
| mixed | Lit-node and stock materials in one scene, both settings, each casting onto the other | Stock materials' contexts byte-identical to stock Armory; lit-node materials as above; Krom vs Goo |

- **Goo vs Krom shadow comparisons:** `krom_vs_goo` with side-by-side
  images for every state. Shadow edges keep the M2 `lit_shadows` tolerances
  (PCF vs EEVEE filtering); the shadow's presence and shape must match.
- **Performance:** frame times (VSync off, the RTX 5070 Laptop GPU as in M0)
  for the same scene with Backface Culling on and off, forward and
  deferred, reporting the camera-pass and shadow-pass difference separately
  where the probe can time them, and the total otherwise.


### 9.3 M1 closed, M2 authorised (13 December 2026)

M1 is **validated**: the final Windows run (M1c) reported 0 failures on the
Fuzion SDK (`M1_STATUS.md` §11). M2 is authorised under the plan above:

- **D13 option (a):** up to 16 lights that are really lit, in lit-node
  projects without the shadow-map atlas. Goo-free projects behave as before.
- **D15:** automatic Two-Sided mapping for lit-node materials in the camera
  pass, and two-sided shadow rendering as in Goo.
- **Shadow parity:** implementation and validation, starting from the
  shadowed scenes that M1 only measured (INFO). Those comparisons are not
  treated as resolved.
- Shader Info and Toon BSDF, as in §5.

Requirements carried into every M2 test:

- forward and deferred scenes;
- mixed lit-node and stock scenes;
- checks that each light visibly contributes, not only that it was
  uploaded;
- frame times on the RTX 5070 Laptop GPU;
- AV TEST and other Goo-free projects unchanged (identity scenes).

C13, C15 and the shader licensing review stay tracked separately.

---

### 9.4 M2 built in two parts (14 December 2026)

M2 is built and validated in two parts, so that the shadow work is checked
on your machine before Shader Info builds on it (Shader Info's Cast Shadows
output is these shadows):

- **Part 1:** shadow parity (Goo's bias in lit-node materials; stock defects
  C16 and C17 and Fuzion's F1 worked around in the Fuzion light code), D13
  option (a) as SDK patch 0012 and D15 as SDK patch 0013, with patch 0011
  carrying the shadow values. Scenes: the four shadowed scenes (now with pass
  marks), `lit_s2r_many_*` (16 lights, D13), `lit_s2r_cull_*` (open, closed
  and mixed lit-node/stock objects, D15) and `perf_cull_*` (frame times).
  Details: `M2_STATUS.md`.
- **Part 2:** Shader Info (five outputs), Toon BSDF, per-node light groups,
  Self Shadows provisional, as in §5; and the C18 correction (SDK patch 0014,
  D16 and D17, §9.5) as its own commit.

M2 is complete only when both parts pass on Windows with 0 Fuzion failures.

### 9.5 D16 and D17: the C18 correction (approved 14 December 2026)

Approved on condition that M2 part 1 passes its Windows validation. Analysis
and design: `C18_PROPOSAL.md`. Nothing is built until part 1 has passed, and
part 1 is not changed before its validation.

**D16: orthographic near and far planes. Approved.**

- An opt-in Fuzion project setting, **off by default**.
- Effective only in projects that contain Goo-node materials.
- Goo-free projects stay byte-identical to stock Armory, **even with the
  setting on** (the exporter notes that it was not applied).
- Perspective cameras and the Play-in-viewport camera are unchanged.
- Documented clearly: correcting a camera's clip range also changes how that
  camera clips **stock materials** in the same project, not only Goo-node
  materials (the range belongs to the camera).

**D17: orthographic lens shift. Approved, as a separate setting.**

- Its own project setting, **off by default**, with the same Goo-node
  condition. Turning on D16 does not turn it on.
- Off: stock behaviour (a centred box).
- Its interaction with the stock **Get Camera Scale** logic node is tested.
  The node returns `ortho[1] × 2`, so with a shifted box it reports a wrong
  scale (scale 10 with shift X +0.2 gives 14; with −0.2 it gives 6). Set
  Camera Scale and Set Camera Type rebuild a centred box at run time and
  drop the shift. This tradeoff is documented, not fixed.
- Tested with positive and negative shifts, in X and Y.

**Timing:** M2 part 2, after part 1 has passed on Windows. SDK patch 0014
(the exporter hook) and the Fuzion settings and hook are one separate,
independently testable commit.

**Required tests:**

- forward and deferred orthographic rendering;
- authored near and far against the exported values;
- objects behind the camera, before the near plane, inside the clip range
  and beyond the far plane;
- lens shift on and off independently of D16 (all four combinations);
- Goo against Krom visual comparisons;
- shadows on surfaces visible in both configurations (Krom with the
  correction on against off);
- the Goo-free project identity checks and the AV TEST (gameplay)
  regression checks.

Not authorised: a fix for the candidate stock defect C19 (deferred lighting
with an orthographic camera), which stays an investigation item.

**Built (14 December 2026), waiting for its Windows run:** SDK patch 0014,
`engine/fuzion_armory/cameras.py` and the two settings, as one separate
commit, the first step of M2 part 2. What was built, how it is tested and
where it differs from the proposal: `C18_PROPOSAL.md` §10 and `M2_STATUS.md`
§13. Windows steps: `WINDOWS_M2P2_C18.md` (a new SDK folder,
`FuzionSDK-c18`).

### 9.6 M2 part 1 closed, part 2 authorised (14 December 2026)

M2 part 1 is **validated**: the Windows rerun (M2b) reported 0 failures on the
Fuzion SDK, with `FuzionSDK-m2` built from commit `713e3ef` and test code at
`0e55e1f` (`M2_STATUS.md` §11). Part 2 is authorised:

- Shader Info, Toon BSDF, per-node light groups and Self Shadows (§5; Self
  Shadows under D12);
- the C18 correction, SDK patch 0014, in its own commit that can be tested
  alone. D16 and D17 stay two separate project settings, both off by default
  and effective only in projects with Goo-node materials; Goo-free projects
  and AV TEST keep stock behaviour (§9.5);
- forward and deferred parity tests, stock-compatibility checks and the
  Windows acceptance gate, as for every milestone.

Still tracked separately: C13, C15, C16, C17, the candidate C19, and the GPL
shader-provenance review. A successful rendering milestone does not clear the
licensing review.

### 9.7 D18: Toon BSDF, restricted scope (approved 14 December 2026)

Stock Armory does not read the Toon BSDF: `parse_shader` dispatches a fixed
list of shader nodes, so a Toon BSDF leaves the surface at Armory's default
values. Goo's legacy engine draws it as a Diffuse BSDF with the node's colour
and normal (`gpu_shader_material_toon.glsl`, "Fallback to diffuse"; Size and
Smooth are ignored). Matching Goo needs an SDK patch that lets the Fuzion
extension parse it. Approved with a restricted scope:

- **Only in projects that already contain Goo-specific material nodes**
  (`litnodes.project_has_goo_nodes`, the same test as D16 and D17). A Toon
  BSDF does not by itself make a project eligible.
- **Not global.** Goo-free projects stay byte-identical to stock Armory,
  including projects that contain a Toon BSDF and no other Goo node. AV TEST
  keeps its existing behaviour whether or not it contains a Toon BSDF.
- **In eligible projects** a Toon BSDF matches Goo's Diffuse BSDF behaviour.
  The documentation says that Toon materials in those projects can look
  different from stock Armory.
- **Nothing else changes:** no material without a Toon BSDF, and no Toon
  BSDF outside an eligible project.
- **Tests:** forward and deferred Goo-versus-Krom parity, generated-shader
  checks and stock export-identity regressions, on four projects: Toon only
  (must stay stock), Toon with other Goo nodes, Goo nodes without Toon, and
  AV TEST (on your machine, exported with the stock and Fuzion SDKs and
  compared byte for byte).
- **Order:** its own SDK patch (0015) and its own commit, never combined
  with C18's patch 0014, and built only **after the C18 Windows run is
  accepted**. The validated `FuzionSDK-m2` stays unchanged; a new SDK folder
  is built for it.
- An explicit opt-in for Toon-only projects may be proposed separately. It
  is not implemented without approval.
- **Status (14 December 2026): built, not yet accepted.** SDK patch 0015
  lets an extension node type be registered with a condition, and puts the
  conditions that hold into the material signature so Armory's build cache
  follows them; Fuzion registers the Toon BSDF with `project_has_goo_nodes`. Tests and local
  results: `M2_STATUS.md` §14; Windows steps: `WINDOWS_M2P2_TOON.md`.

### 9.8 M2 part 2: order of the steps

*Order as you set it on 14 December 2026, after accepting C18:* C18; Toon
BSDF (0015); C20 (0016, §9.9); then step 2 below; Shadow ID last. 0015 and
0016 are never combined: each has its own implementation commit, regression
tests and Windows acceptance.

1. **C18** (patch 0014): **validated** on Windows (c18b, 14 December 2026;
   `M2_STATUS.md` §13.6). `FuzionSDK-m2` and `FuzionSDK-c18` are kept
   unchanged as baselines.
2. **Shader Info, per-node light groups, Self Shadows without Shadow ID.**
   Separate scoped work, each through its own acceptance gate, after Toon
   BSDF and C20 (your priority order, 14 December 2026). Dependencies: the validated M1/M2
   light library, light data and shadow code only; no part of C18 or of the
   Toon patch. Expected to need no new SDK patch: the node is parsed by the
   Fuzion extension, as Shader to RGB and Twirl are, and the lights' group
   bits travel in Fuzion's own light data. If an SDK patch turns out to be
   needed, it is proposed first. Tests: below, and §5 (M2).
3. **Toon BSDF** (D18, patch 0015): **closed**, automated Windows
   validation accepted (14 December 2026, `M2_STATUS.md` §14.8;
   `FuzionSDK-toon-0015` from `c310395`). AV TEST's own check is deferred,
   not waived.
   **C20** (D19, D20, patch 0016): **closed**, automated Windows validation
   accepted under D21 (15 December 2026, `M2_STATUS.md` §15.14;
   `FuzionSDK-c20-0016` from `35a7a07`, test code `2d70756`). Orthographic
   scene cameras only; C20's perspective-camera cases stay open.
4. **Shadow ID** (D12): Self Shadows for materials with Goo's per-material
   Shadow ID option, and the matching change to their cast shadows. Last.

**Step 2 in detail** (from Goo 4.4.3's `calc_shader_info`, read for its
behaviour; the Fuzion code is an independent rewrite, §11):

- **Outputs**, each over the lights that share a bit with the node's light
  groups (the material's, or the node's own with Use Own Light Groups):
  - Diffuse Shading: the lights' diffuse radiance with no visibility at all
    (no shadows, spot cone or distance window);
  - Cast Shadows: `1 − Σ(1 − visibility)·w / max(Σw, 1)` over the lights
    that also share a bit with the shadow groups, `w` = the brightest channel
    of the light's colour × its Diffuse factor; visibility includes the spot
    cone and the distance window;
  - Self Shadows: the same weighting, but the shadow-map term alone (no
    cone, no window). Without Goo's Shadow ID option this is exactly what
    Goo computes; materials with the option on are reported, not silently
    approximated, until step 4;
  - Ambient Lighting: the world's diffuse lighting at the normal;
  - Half-Lambert: `Σ (0.5·N·L + 0.5)`, a sum, not an average.
- **Per-node light groups:** the lights' group bits are exported with the
  Fuzion light data; the node's bits are compile-time constants. Lights and
  materials keep Goo's defaults (`{0,0,0,1}`) unless authored otherwise.
  Masking the material's own lighting by its groups (material light groups)
  stays M3; scenes for step 2 keep every light sharing a bit with the
  material's groups, so M3 behaviour is not needed to match Goo.
- **Tests**, forward and deferred, under sun, point and spot lights, with
  shadows and moving-light states: each output shown as an image through an
  Emission shader, against analytic references (GLSL, Krom, Goo) and Krom
  against Goo; Goo's quirks above exercised by the scenes (shadow, outside a
  spot cone, beyond the distance window, two lights for the Half-Lambert sum
  and the `max(Σw, 1)` weighting); per-node groups selecting a subset of the
  lights; a classic toon setup (Diffuse Shading and Shader to RGB through a
  constant Color Ramp); the Goo-free identity corpus and every earlier scene
  unchanged.

### 9.9 C20: D19 and D20 approved (14 December 2026)

You approved preparing a design for stock defect C20 (the World background
cannot fill an orthographic view), not implementing it. The proposal is
`docs/phase3/C20_PROPOSAL.md`:

- **D19 (approved):** approach A, a full-screen World-background pass for
  orthographic scene cameras, drawn at the far plane with the camera's
  forward axis as the world's direction, as Goo draws it.
- **D20 (approved):** a separate project setting, off by default, honoured
  only in projects containing Goo-specific material nodes and only for
  orthographic scene cameras.
- **Condition and timing:** approved on condition of C18's Windows
  acceptance, which came the same day. Built as SDK patch 0016 in its own
  commit, after Toon's 0015 and never combined with it, with its own
  regression tests and Windows acceptance. `FuzionSDK-c18` and the C18
  checkout are not changed for it.
- **Your requirements** (all in `C20_PROPOSAL.md` §13): byte-identical stock
  exports for Goo-free projects, AV TEST included; perspective cameras and
  Play in viewport unchanged; D16 and D17 unchanged and independent; the
  pass fills background pixels only, never overwriting geometry or depth;
  solid-colour, sky, image and transparent Worlds in forward and deferred;
  camera movement, lens shift, clip-range changes, world lighting, shadows
  and postprocessing; setting-on/off negative controls; GPU frame times;
  parity thresholds unchanged; C21 separate; the perspective-camera cases of
  C20 tracked as unresolved after 0016; provenance documented, the GPL
  release blocker not cleared.
- **AV TEST's camera:** whether its Clip End and orientation expose it to
  C20 is checked on your machine with
  `tools/investigations/c20_camera_check.py` (read-only;
  `WINDOWS_C20_AVTEST_CHECK.md`).
- **Built (14 December 2026):** `M2_STATUS.md` §15. Two differences from
  the proposal's outline, both narrower: no change to `SceneFormat.hx` or
  `Scene.hx` (the run-time class reads the flag and loads the context
  itself), and the world gains the pass's context only when an exported
  scene has an orthographic camera. The Film > Transparent scene is compared
  with Goo on the whole image, because Goo's reference render keeps the film
  opaque (`REFERENCE_RENDER_SETTINGS.md`). Shadows and post-processing are
  tested by two more scene pairs than the proposal listed: the shadowed
  sphere scene with the setting on (it must equal the scene with it off)
  and `orthofill` with Armory's Vignette (it must equal `orthofill` with the
  vignette applied, background included). Bloom, SSAO, SSR, fog, depth of
  field and motion blur are not tested (§8 of the proposal).

### 9.10 After C20 Windows run 1: D21 (approved) and D22 (proposal approved, not built)

**Decided on 14 December 2026:**

- **D21 option (a) is approved** for the C20 retest and every later Fuzion
  SDK acceptance run, with these requirements:
  1. OpenCL is switched off only inside the isolated Blender profile the
     harness creates for each export; your Goo Engine and Armory
     preferences are not read or changed.
  2. Radiance maps must be byte-identical. No tolerance is widened and no
     difference is accepted silently.
  3. The cmft mode is recorded in the reports.
  4. The CPU path's reproducibility is checked on Windows.
  5. Armory's default OpenCL path can still be tested separately.

  A pass under D21 establishes compatibility with cmft on the CPU; **it
  does not validate the default OpenCL path.** If radiance maps still
  differ with OpenCL off, that is investigated, not given a new exception.
  How the harness meets each requirement: `M2_STATUS.md` §15.12.
- **D22: the design proposal is approved; implementation is not.** The
  proposal is `C23_PROPOSAL.md` (written 14 December 2026); it asks for
  decisions D23 and D24 (§11 there). No SDK patch is made and no SDK behaviour
  changes until you approve a design. C23 stays tracked as an independent
  stock defect.

The options as proposed:


**D21: radiance maps in the acceptance runs.** cmft, run on the same input
with the same generator, wrote differing radiance maps in 5 of 65 identity
comparisons of the Toon run and 14 of 103 of C20 run 1, always in mip 0
(`M2_STATUS.md` §15.9). Three of them were outside H3's allowance (one JPEG
by 4 levels, two HDR maps the allowance never covered), and they fail. The
mechanism (OpenCL GPU and CPU threads sharing a mip's faces) is still not
experimentally confirmed.

- **(a) Recommended:** run the acceptance exports with Armory's preference
  *CMFT: Use OpenCL* off, set only in the isolated Blender profile the
  harness creates for each export (`run_tests.py --cmft-opencl-off`), and
  require every radiance map to be byte-identical. Cost: the acceptance
  runs test cmft's CPU path, not the OpenCL path Armory uses by default, and
  the exports take somewhat longer. It changes nothing in the SDK, in your
  Blender preferences or in any shipped project. If a difference still
  appears, cmft is nondeterministic on the CPU path too, and I report it.
- **(b)** A new allowance derived from the measured differences (at least 4
  levels, and HDR maps). Wider than the M1 allowance, with a larger blind
  spot.
- **(c)** No change: a run can fail on a radiance map by chance.

The option exists in the harness and is off by default; since (a) was
approved, the retest procedure and later acceptance runs use it, and with
it a differing radiance map always fails (`M2_STATUS.md` §15.12).

**D22: a design proposal for an SDK fix of stock defect C23** (Film >
Transparent with Radiance on names a radiance map that is never written,
and the game never finishes loading the world; `M2_STATUS.md` §15.8). Only
a proposal, as for C18 and C20, nothing built. It would compare at least:

- the exporter naming no radiance map when the world takes the `_EnvCol`
  path (the smallest change; it changes the scene file of Goo-free
  projects with a transparent film and Radiance on, which today cannot
  start, so stock byte identity would no longer hold for them);
- the same change scoped to Goo-node projects behind a setting, as for C18
  and C20 (keeps stock identity, leaves Goo-free projects broken);
- Iron tolerating a missing radiance map at load time (a run-time change
  in every project);
- no fix: the documented workaround, Radiance off, which changes nothing
  drawn in such a world.

### 9.11 Toon and C20 closed, D21 accepted, Shader Info next (15 December 2026)

**Decided on 15 December 2026**, after the C20 retest (3,943 passed, 0
failed, 0 failures on the Fuzion SDK; `M2_STATUS.md` §15.14):

- **Toon D18: closed** (automated Windows validation accepted). AV TEST's
  own check stays deferred, not waived, until AV TEST exists.
- **C20 D19/D20: closed** (automated Windows validation accepted under
  D21). This is not a resolution of every C20 issue: the perspective-camera
  cases outside patch 0016's scope stay open, and stock C20 remains
  wherever the setting is off or the project has no Goo nodes.
- **D21: accepted** for the deterministic CPU acceptance configuration.
  OpenCL was off in all 227 exports, 1,298 of 1,298 radiance maps were
  byte-identical in 122 export pairs, and both six-run CPU repeats were
  identical. This does not establish reproducibility under Armory's
  default OpenCL path. Later acceptance runs keep `--cmft-opencl-off`.
- **Baselines kept unchanged:** the original ArmorySDK, Goo Engine,
  `FuzionSDK-m2`, `FuzionSDK-c18`, `FuzionSDK-toon-0015` and
  `FuzionSDK-c20-0016`.
- **Still pending:** D23 and D24 (the C23 fix and its warning; not
  approved). C24 stays a candidate, with no fix authorised.
- **Next: Shader Info** (step 2 of §9.8), as its own implementation and
  commit, with its own tests and Windows procedure. Before any SDK change,
  its scope, acceptance criteria, compatibility requirements and relation to
  the lit-node pipeline are set out for review in `SHADER_INFO_PLAN.md`.
  Per-node light groups and Self Shadows follow, each through its own gate.

The GPL provenance review stays a release blocker; no rendering result
clears it.

### 9.12 Shader Info: D25 and D26 approved, gate 2a built (15 December 2026)

**Decided on 15 December 2026** (`SHADER_INFO_PLAN.md` §13):

- **D25 approved:** until their gates, a linked Self Shadows output gives no
  shadow and non-default light groups are not applied, each with an export
  warning naming the material and node; both stay *Not implemented* in the
  matrix and are never presented as parity. Each fallback and its warning
  is removed only after its own gate passes validation.
- **D26 approved, for gate 2b:** light-group bits derived from Goo's named
  groups in a fixed, documented order, the same mapping for lights,
  materials and nodes, a warning (mentioning Goo's session-dependent
  numbering) when stored bits disagree, the `.blend` never changed, and a
  test of identical exports across source numberings.
- **Gate 2a authorised and built** as its own commit: the four outputs with
  Goo's quirks, no SDK patch, every earlier scene byte-identical to
  `FuzionSDK-c20-0016`. Implemented and tested here; **not validated**
  until its Windows run is reviewed (`M2_STATUS.md` §16,
  `WINDOWS_M2P2_SI_2A.md`). Gate 2b waits for that.
- C21: the Shader Info scenes add a lit-node measurement at Strength 2;
  stock C21 stays unmeasured. D23 and D24 stay pending; C24 a candidate;
  AV TEST's checks deferred; C20's perspective cases open; the GPL review a
  release blocker.

**Gate 2a Windows run 1 (15 December 2026): not accepted** (15 failures on
the Fuzion SDK; `M2_STATUS.md` §16.9). Corrective work authorised the same
day, without broadening any check:

- the D25 light-group warning judged membership by stored bits, which your
  Goo build encodes differently from Goo's source; it now reads Goo's named
  groups (exporter fix `7094a92`, so a new SDK folder,
  `FuzionSDK-si-2a-r2`);
- the previous-SDK check of the node-coverage scene did not explain
  Armory's merging of an identical vertex shader into the new Shader Info
  material's file (H10; harness fix `6d0a772`);
- D26's design (gate 2b, not built) no longer keeps Goo's default-group
  bit, whose position differs between Goo builds
  (`SHADER_INFO_PLAN.md` §1.4, §5.2).

Retest: `WINDOWS_M2P2_SI_2A_R2.md`. Gates 2b and 2c still wait for gate 2a's
acceptance.

**Gate 2a Windows run 2 (R2, 15 December 2026): automated validation
accepted; formal closure pending** (`M2_STATUS.md` §16.12). With
`FuzionSDK-si-2a-r2` and test code at `94878f8`: 4,970 passed, 0 failed, 0
failures on the Fuzion SDK. Your decisions:

- **Accepted:** the Linux validation (Blender 4.4 and 4.5), the Windows R2
  automated validation, the D25 exporter correction, the H10 harness
  correction, all 105 previous-SDK comparisons, D21 (CPU cmft path only)
  and the Shader Info rendering comparisons. All 15 run 1 failures are
  resolved.
- **Confirmed:** your Goo Engine's light-group script has
  `mask = 1 << (bit % SIZEOF_INT)`, which explains the stored bits.
- **Pending:** the record of what the live Krom windows showed
  (`krom-notes.txt` was not in the package): an outstanding manual
  validation requirement, not a test failure. Procedure:
  `WINDOWS_M2P2_SI_2A_KROM_VIEW.md` (no rebuild, no rerun, no result
  changed). **Gate 2a is formally closed only when you accept that record.**
- **Gate 2b (D26) is not started until gate 2a is formally closed.** Gate
  2c, Shadow ID, D23 and D24 remain outside the current authorisation.
- `FuzionSDK-si-2a` and run 1's results stay as the failure baseline;
  `FuzionSDK-si-2a-r2` is the tested candidate; every validated SDK stays
  unchanged.

**Gate 2a CLOSED (15 December 2026).** You made the manual Krom record with
`WINDOWS_M2P2_SI_2A_KROM_VIEW.md`: all eight Shader Info scenes showed their
geometry, changed lighting and closed normally (exit code 0), with no error,
and the results and SDK preservation checks passed. You then formally
accepted and closed gate 2a (`M2_STATUS.md` §16.13). The D25 fallbacks stay
*Not implemented*.

**Gate 2b (D26) authorised** the same day, kept separate from gate 2a: its
implementation plan and acceptance criteria are written first, for your
review, before any code or SDK change (`SHADER_INFO_PLAN.md` §14). Gate 2c,
D23 and D24 stay on hold.

### 9.13 Shader Info gate 2b: plan approved, D26 to D28, built (15 December 2026)

**Decided on 15 December 2026** (`SHADER_INFO_PLAN.md` §14.8):

- **The gate 2b plan approved** (§14), with §14.4 and §14.5 as its tests
  and acceptance criteria, and the Windows procedure required to include
  the manual Krom record within the run.
- **D26's canonical mapping approved:** names from exported lights only,
  sorted by Unicode code point, bits 0 to 126, the default group at bit
  127, your build's bit formula, applied alike to lights, materials and
  nodes; the `.blend` never changed. Goo's rules 1 to 5 of §14.1 for
  Shader Info; the warning and the non-parity classification above 127
  names kept. Cross-session numberings are recorded, never assumed: if
  they coincide the check is reported as inconclusive (a failure), and the
  controlled permutations stay separate, mandatory evidence.
- **D27 approved:** warn, in every project including Goo-free ones, where a
  material's own BSDF lighting would differ from Goo because of groups,
  naming material and lights, separating excluded lighting from excluded
  shadows, marked Phase 3 M3; informational only, no exported file changes.
- **D28 approved:** the gate 2b commit removes the D25 light-group fallback
  and its warning; Self Shadows and Shadow ID keep theirs; light groups stay
  *Not implemented* in the matrix until gate 2b's Windows acceptance, and
  `FuzionSDK-si-2a-r2` stays the accepted baseline until then.
- If an SDK patch becomes necessary, I stop and ask first.

**Built** as its own commits, with no SDK patch (`M2_STATUS.md` §17):
the canonical mapping and D27 in the exporter, the group words in the
light data of Shader Info projects only, the group uniforms in
`fuzion.Lights`, and a group-aware `fz_shader_info_g` used only by nodes
whose groups leave a light out. Implemented and tested here (full Linux
suites on Blender 4.4.0 and 4.5.17: 3,894 and 3,891 passed, 0 failures,
all 135 previous-SDK comparisons identical); **not
validated** until its Windows run (`WINDOWS_M2P2_SI_2B.md`, new SDK folder
`C:\Fuzion\FuzionSDK-si-2b`, previous SDK `FuzionSDK-si-2a-r2`) has been
reviewed. Gate 2c, Shadow ID, D23 and D24 stay on hold; C24 a candidate;
C20's perspective cases open; AV TEST's checks deferred; the GPL review a
release blocker.

**Windows run 1 (15 December 2026): 3 failures, all in the test code; not
accepted** (`M2_STATUS.md` §17.9): GrpLost's solo state was expected to
change Krom's picture although Goo's rule 1 leaves it unchanged, and the
session comparison failed on Blender's per-session stamp in the world's
env map JPEG. Fixed in `f3c9c1c` (tools only); retest R2 reuses
`FuzionSDK-si-2b` (`WINDOWS_M2P2_SI_2B_R2.md`). Gate 2b stays open.

### 9.14 Shader Info gate 2b closed (15 December 2026)

**Shader Info gate 2b ACCEPTED and CLOSED, 15 December 2026**
(`M2_STATUS.md` §17.11).

- **Windows R2:** 5,359 passed, 0 failed, 0 failures on the Fuzion SDK,
  exit code 0.
  - SDK `FuzionSDK-si-2b`, built from `c341804` and reused.
  - Test code `97a69e5`, D21 on.
  - Your manual Krom record was made in the same procedure.
- **D26 accepted** for Shader Info light groups. Real Goo session
  numberings differed across the 3 export sessions, and their exports
  were byte-identical apart from Blender's JPEG stamp fields.
- **D27 and D28 accepted.**
- **Status:**
  - **Implemented and Windows-validated:** light groups in Shader Info.
  - **Still *Not implemented*:** a material's own BSDF light-group masking
    (M3), Self Shadows (gate 2c) and Shadow ID (step 4).
- **Baseline:** `FuzionSDK-si-2b` is the accepted baseline for later work.
- **Found while archiving:** new open defect H11. Goo Engine's own
  light-group script overflows Python's recursion limit in the export
  processes; no result was affected. *(Corrected 16 December 2026: this
  said "during the harness's scene builds", which the logs do not
  establish.)* Diagnostic proposal: `H11_DIAGNOSTIC_PLAN.md`
  (`M2_STATUS.md` §17.12).
- **H11 diagnostics (16 December 2026):** S0–S4 approved, no fix (D29 not
  authorised). S1 reproduced the loop on stock Blender with a stand-in
  for Goo's handler and Armory's real handler; Goo itself and the
  question of whether it occurs outside the harness wait for the Windows
  S0 scan and S2 (`H11_RESULTS.md`, `WINDOWS_H11_DIAG.md`,
  `M2_STATUS.md` §17.13). S1 was accepted for the stand-in only, and
  Windows S0 and S2 are authorised (§17.14). D29 is not authorised.
- **H11 Windows S0 and S2 (reviewed 16 December 2026):** the loop is
  confirmed with Goo Engine 4.4.3's real handler under both the stock SDK
  and `FuzionSDK-si-2b`, outside the harness and without light groups.
  It is proposed as stock defect **C25**, pending your approval; H11
  stays open as the harness item. Two gaps in my S2 tool leave the
  Armory-side remedy untested on Goo, so S2b is proposed and not yet
  authorised. A new Fuzion defect, **F3**, was found: baked Shader Info
  group constants survive an incremental export. Fresh exports, and so
  every accepted result, are unaffected; the workaround is Clean.
  Design only: `D29_DESIGN.md`. See `H11_RESULTS.md` §10–§12 and
  `M2_STATUS.md` §17.15.
- **Your decisions (16 December 2026)** (`M2_STATUS.md` §17.16):
  - **C25:** approved as a stock defect, and open.
  - **H11:** open until the log check is accepted.
  - **F3:** an open Fuzion defect. Gate 2c stays blocked until an F3
    correction is approved and validated.
  - **S2b and S0b:** authorised, as diagnostics only.
- **S2b on Linux** (`H11_RESULTS.md` §13), with the stand-in:
  - **Both remedies, on the stand-in:** G4, i.e. (b1), and G5 behave as
    S1 predicted under real group edits.
  - **Armory's own export clears every material's cache flag before
    writing.** On stock Blender, this kept F3 and C25's stale material
    flags out of every build.
  - **New stock candidate C26:** an exported object's size lags one
    export behind its mesh edits.
  - **Next:** the Windows steps are ready (`WINDOWS_H11_DIAG.md` §3b).
- **S2b on Windows** (`H11_RESULTS.md` §14), with Goo Engine 4.4.3,
  checkout `58f8bbe`, 246 cases:
  - **C25:** the same recursion on stock and Fuzion SDKs. (b1)'s
    substitution (G4) removed it and kept the edited data flagged; G5
    did not keep it flagged.
  - **Builds:** Play and Build cleared every material's flag before
    writing, as on Linux. F3's stale group constants did not appear
    (0 of 21 in 32 cases). Live patching was not tested.
  - **C26:** confirmed in the exported data on Goo; not yet shown in a
    running game.
  - **D29's V4 and V7:** revisions proposed in `D29_DESIGN.md` §7.1,
    not yet approved.
  - **Decisions D-1 to D-8:** listed in `H11_S2B_DECISION_MEMO.md`.
    D-2 is done: merged into `main` as `7a79f34`.
- **S0b** (`H11_RESULTS.md` §15): the 27 tracebacks outside handlers are
  incomplete end-of-file traceback headers, cause unknown. They are not
  defects, not C25, and not dismissed. The log check would record them
  as their own category, judged against a reviewed set. That design is
  approved (D-9, D-10 option (3)) and not built. D-11 is approved:
  they are tracked under H11 as a separately counted item
  (`H11_RESULTS.md` §15.6). D-12, a diagnostic for their cause, is
  proposed in `H11_D12_DIAGNOSTIC_PLAN.md`. Its read-only Stage 0
  (D-12a) is done and closed (17 December 2026): all 149 headers have
  the same shape (`H11_RESULTS.md` §15.8).
  - **D-12f (Stage 0b) and D-12g (Stage 0c): done and accepted
    (17 December 2026).** Your read-only readings of ten logs and then of
    all 2,257 in full (`H11_RESULTS.md` §15.9–§15.10). Of 3,086
    incomplete headers, 149 are at the end of a log and 2,937 in the
    middle, recorded separately.
  - **D-12's identification question: closed** by your decision. The
    149 carry the label "149 incomplete end-of-log traceback headers,
    structurally linked by log ordering and counts to earlier
    `depsgraph_update_post[0]` exception-print failures. The
    buffering/release mechanism remains inferred, not experimentally
    demonstrated." (`H11_RESULTS.md` §15.11.)
  - D-12b and D-12c are held in reserve. T-1, T-2, T-2b, T-3 and R-11
    stay formally inconclusive. H11, C25 and F3 stay open.
  - *(Updated 17 December 2026. This bullet ended: "The rest of D-12 is
    revised and not authorised." Its opening, "cause unknown", is D-6's
    classification of 16 December 2026, kept as written.)*
- **Not authorised:**
  - gate 2c and any new implementation;
  - D29's implementation, the production log check and SDK patch 0017;
  - any F3 fix;
  - D-12b to D-12e (D-12b and D-12c held in reserve).
- **Still pending:** D23 and D24.
- **Tracked separately:**
  - C24 and C26 are candidates;
  - C20's perspective cases are open;
  - AV TEST's checks are deferred, not waived;
  - the GPL review is a release blocker, including gate 2b's light-group
    code.

### 9.15 F3 closed; gate 2c eligible (19 December 2026)

**F3 CLOSED** under F3A-7, within its approved scope, by your decision
D-F3W-1 (`M2_STATUS.md` §17.27, `F3_A_DESIGN.md` §15).

- **F3-A (SDK patch 0018):** corrected Linux functional validation
  accepted on 18 December 2026; controlled A15 timing complete and
  informational on 19 December 2026; Windows validation accepted on 19
  December 2026: 5,845 passed, 0 failed, 0 failures on the Fuzion SDK,
  exit code 0, `FuzionSDK-f3a` built from `b7584c2`, D21 on.
- **Baseline:** `FuzionSDK-f3a` (0001–0016 and 0018) is the accepted SDK
  baseline; `FuzionSDK-si-2b` is the previous accepted baseline. Patch
  0017 stays reserved for D29(b1).
- **Decisions:** D-F3W-1 (F3 closed), D-F3W-2 (sanitized evidence only in
  the repository), D-F3W-3 (procedure corrections P1–P4), D-F3W-4 (the
  Windows Goo-free A15 ratio of 1.183 informational, cause not
  established).
- **Evidence:** `test-results/goo-4.4.3-windows-f3a/` (sanitized),
  `test-results/f3a-11-linux/` and `test-results/f3a-a15-linux/`.
- **Gate 2c (Self Shadows):** eligible for separate authorisation; not
  authorised, nothing started. Requirements stated at closure:
  `F3_A_DESIGN.md` §15.7 and `SHADER_INFO_PLAN.md`.
- **Unchanged:** gate 2b accepted; H11, C25, C26, C27, C28 and D29 keep
  their dispositions; D23 and D24 pending; C20's perspective cases open;
  AV TEST's checks deferred, not waived; the GPL review a release blocker,
  now including patch 0018 and the F3-A engine code.

## 10. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Armory's shadow functions differ by configuration (atlas, single atlas, cube, cascades) | Many code paths for `fz_light` | Each configuration in the identity corpus and in at least one lit scene; unsupported combinations rejected at export with a message |
| Uniform count limits with 16 lights and the extra array | Shader compile failures on some drivers | Two vec4 per light (32 for 16 lights); measured on your GPU in M1 |
| `fz_forward` pass ordering with blended and translucent materials | Sorting artefacts in deferred projects | Drawn before `blend`, depth written; a mixed scene in the M1 tests |
| Shader size and compile time | Build time | Library emitted only where used; compile times recorded per phase |
| Skinned meshes in the forward pass | Wrong pose or normals | `lit_rig` from M1 onward |
| Goo reference renders differ by settings not yet found | False failures | Analytic references show which side drifted; settings recorded with each render |
| GPL boundary (D3) | Licensing | §11 |

---

## 11. Licensing and provenance (D3)

- Goo's GLSL and C++ are GPL. **No Goo or EEVEE code is copied into runtime
  shaders.** The formulas in §1.1 are reimplemented from their mathematical
  description, and the sphere integral from its published closed form.
- The author of this plan **has read** the Goo and EEVEE sources it cites
  (that is where §1.1 comes from). The new GLSL will therefore be independent
  rewrites, not clean-room work, exactly as `docs/PROVENANCE.md` records for
  `fz_twirl.glsl`. Each new GLSL file gets its own provenance entry saying
  which Goo files were read, and goes into the legal review listed there.
- Armory's own shader functions (zlib) are called, not copied.
- Exporter code that reads Goo properties is part of the exporter, which is
  GPL like Armory's.
- As you noted, this does not on its own settle commercial licensing; the
  repository still has no LICENSE file (your decision).
