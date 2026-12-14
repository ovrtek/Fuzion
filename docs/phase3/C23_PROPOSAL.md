# C23: a missing radiance map stops the world from loading — analysis and proposed opt-in correction

**Status (14 December 2026): design proposal only (D22). Nothing is
implemented.** No SDK patch exists for C23, no SDK or extension file has
changed, and no test scene changes. C23 stays tracked as an independent
stock defect in the compatibility matrix. The decisions this proposal asks
for are in §11.

Evidence for this document:

- `tools/investigations/c23_radiance_reference.py`, new, investigation
  only. It runs stock Armory's own `make_world.build()` and
  `ArmoryExporter.post_export_world()` from a stock SDK copy on 7 kinds of
  world × 5 render-path settings (35 cases), in Blender 4.4.0 and 4.5.17.
  Blender's world render and cmft are replaced by stubs that record
  Armory's arguments, so no SDK program runs and no SDK file changes.
  Results: `docs/phase3/c23/c23_radiance_reference_4.4.0.json` and
  `..._4.5.17.json` (identical apart from the version string).
- Your C20 Windows run 1: both transparent scenes stopped with "Could not
  load image(s)" and timed out after 120 s, on the stock and the Fuzion SDK
  (`M2_STATUS.md` §15.8).
- The suite's C23 checks, which passed locally with world probes on:
  `c23.identity_transparent_*.as_documented` on both SDKs, and the
  workaround in `lit_s2r_orthofilltransparent_*`.
- The Armory 26.02 and Kha sources (file and line references below are to
  the stock SDK).

## 1. The defect (requirement 1)

### 1.1 The chain

1. `make_world.build_node_tree` puts a world on the **colour-only path**
   (world define `_EnvCol`) in two places:
   - Film > Transparent is on (`make_world.py:175-180`): the world shader
     writes the background colour and returns early;
   - the world's node tree gives no surface (`make_world.py:191-205`): the
     world does not use nodes, has no World Output node, or its World
     Output's Surface input is not linked.
2. For a colour-only world, `make_world.build()` writes only a
   constant-colour irradiance file (`make_world.py:75-80`,
   `write_probes.write_color_irradiance`). It writes no radiance map, and it
   never adds `_Rad`. Only the other branch, which renders the world and
   runs cmft, writes `<map>_radiance.*` (`make_world.py:82-98`).
3. The exporter does not look at that path. Whenever Irradiance and
   Radiance are on and the material model is Full
   (`exporter.py:3560-3576`), it names `<world>_radiance.hdr` and
   `radiance_mipmaps` in the world's probe.
4. At run time Iron's `Probe` loads the irradiance, then calls
   `Data.getImage(raw.radiance)` because the name is set
   (`WorldData.hx:85-86`). The file does not exist. Kha reports "Could not
   load image(s)" and never calls back, so the probe, the world and the
   scene never finish loading.

### 1.2 When it happens (measured)

Stock Armory's own code, 35 cases, the same result in Blender 4.4.0 and
4.5.17:

| World | Defines (default settings) | Full, Irradiance and Radiance on (default) | Radiance off | Irradiance off | Mobile | Solid |
|---|---|---|---|---|---|---|
| Background node, linked (control) | `_Irr` | radiance named and written | — | — | — | — |
| Sky Texture (control) | `_EnvSky` | named and written | — | — | — | — |
| **Film > Transparent**, Background node | `_EnvCol` | **named, not written: C23** | — | — | — | — |
| **Film > Transparent**, Sky Texture | `_EnvCol` | **C23** | — | — | — | — |
| **No nodes** (`use_nodes` off) | `_Irr_EnvCol` | **C23** | — | — | — | — |
| **World Output not linked** | `_Irr_EnvCol` | **C23** | — | — | — | — |
| **No World Output node** | `_Irr_EnvCol` | **C23** | — | — | — | — |

"—": no radiance map is named and none is written; the world loads.

**C23 occurs exactly when** the world is on the colour-only path, Irradiance
and Radiance are on, and the material model is Full. In all 35 cases, "the
world is on the colour-only path" is exactly the difference between "a
radiance map is named" and "a radiance map is written" (the script's
`smallest_fix` check).

**This is wider than first reported.** Until now C23 was described as a Film
> Transparent defect. A world without a surface hits it too, with an opaque
film:

- `bpy.data.worlds.new()` creates a world with `use_nodes` off, so scripts,
  importers and add-ons can produce one;
- a world whose World Output node was deleted, or whose Surface link was
  removed, hits it as well;
- the default world of a new Blender file uses nodes and is not affected,
  and neither is any world of the current test scenes.

AV TEST does not exist yet. Once it does, the check is whether any exported
scene's world is on the colour-only path with Radiance on.

### 1.3 Candidate C24: Film > Transparent is read from the open scene

`build_node_tree` reads `bpy.context.scene.render.film_transparent`
(`make_world.py:176`): the scene open in Blender when exporting, not the
scene the world belongs to. Measured with two scenes, A (Film > Transparent,
Background-node world) and B (opaque, Sky Texture world):

| Open at export | A's world | B's world |
|---|---|---|
| A | `_EnvCol` | `_EnvCol`: B's sky is not drawn, and B hits C23 |
| B | `_Irr`: A's background is drawn, not transparent | `_EnvSky` |

So in a multi-scene project, whether a world is drawn, and whether C23
occurs, depends on which scene was open when the project was exported. This
is recorded as **candidate C24** (export-level only, from Armory's own code;
not measured in Krom). No fix is proposed here. A C23 fix keyed on the
world's defines (§3) follows whatever `build()` decided, so it stays correct
either way.

## 2. Effects in a running game

- **Forward and deferred alike:** the scene file names the map, and the
  render path is never reached. Krom shows nothing and keeps running (your
  run: a black window until the 120 s timeout).
- **Scene transitions:** a scene whose world hits C23 never finishes
  loading when the game switches to it.
- **What the radiance map would have been used for:** nothing, in a project
  where every world is on the colour-only path. No world shader of such a
  world samples a radiance map. No material samples one either, because
  `_Rad` is set only when a world writes a radiance map
  (`make_world.py:97`; materials sample `senvmapRadiance` only under `_Rad`,
  `material/make_mesh.py:649-654`). That is why the documented workaround,
  Radiance off, changes nothing that is drawn.

## 3. Approaches (requirement 1)

### 3.1 A: name no radiance map for a colour-only world (recommended)

Drop `radiance` and `radiance_mipmaps` from the world's probe when the
world's defines contain `_EnvCol`. This is exactly the missing condition: in
all 35 measured cases the probe then names a radiance map if and only if
`build()` writes one.

- **No SDK patch is needed.** Patch 0007 already calls the extension hook
  `export_world(exporter, world, out_world)` right after
  `post_export_world()` and before the scene is written, in every Fuzion
  project. The change would be a few lines in
  `engine/fuzion_armory/hooks.py`, plus the setting (§4). The stock
  exporter's code stays as it is.
- **What changes in an affected project:** two keys of one world's probe, in
  the scene file only (`.json`, or `.arm` with Minimize on). No shader,
  envmap, irradiance file, `khafile.js` define or `krom.js` changes, because
  nothing at run time changes. The scene file becomes byte-identical to the
  one Armory writes with Radiance off.
- **Cost:** none at run time; one dictionary lookup per world at export.

### 3.2 B: write a radiance map for colour-only worlds

Make `build()` write a constant-colour radiance map, with its mips, for
colour-only worlds.

- It needs cmft and kraffiti runs, or a new writer, for every colour-only
  world, and it changes the envmaps folder.
- To have any effect it would also have to add `_Rad`, which changes every
  material's shader in those projects (they would start sampling
  reflections of the background colour).
- That is a visible change, not just a fix for loading. It is the only
  approach that would give well-defined reflections in the mixed projects
  of §5, but it is not needed for C23 itself. Not recommended now.

### 3.3 C: let Iron continue when a radiance map is missing

Give `Probe` a failure path, so that a radiance map that fails to load is
treated as none.

- It is an SDK patch to Iron, compiled into every game, as patches 0004
  and 0010 are.
- It would also hide a radiance map that is genuinely missing for another
  reason, such as a failed cmft run or a deleted file. The game would then
  start without reflections instead of stopping.
- Not recommended.

### 3.4 D: an export-time warning only

Detect the C23 conditions at export and print a warning naming the world,
the cause and the two remedies, without changing any file. Projects still
fail to start, but no longer silently. This can be combined with A (§4.3).

### 3.5 E: no change

Keep the documented workaround (Radiance off in such projects) and the
compatibility-matrix entry.

| | A | B | C | D | E |
|---|---|---|---|---|---|
| Affected projects start | Yes | Yes | Yes | No | No |
| Files changed in an affected project | Two probe keys in the scene file | Envmaps, shaders | `krom.js` | None | None |
| Unaffected projects | Unchanged | Unchanged | `krom.js` changes | Unchanged | Unchanged |
| Hides other missing files | No | No | Yes | No | No |
| Needs an SDK patch | No (extension hook) | Yes | Yes | No | No |

## 4. Scope, setting and stock compatibility (requirements 2, 3 and 4)

### 4.1 Can it be opt-in and restricted to affected projects?

Yes, more narrowly than C18 and C20. Even with a setting on, approach A
changes only worlds that hit C23. In any project where no world hits C23,
the export is byte-identical with the setting on or off. Three scopes:

- **S1, unconditional:** no setting. Every affected project changes, and
  every one of them cannot start in stock Armory today.
- **S2, opt-in, honoured in every project (recommended):** a project
  setting, off by default, *Name no radiance map for colour-only worlds
  (C23)* (Render Properties > Armory Project > Fuzion, beside the C18 and
  C20 settings). It takes effect in Goo-free projects too, because C23 has
  nothing to do with Goo nodes.
- **S3, opt-in, honoured only in Goo-node projects:** the scope of C18 and
  C20. Goo-free projects that hit C23 would stay unable to start, even with
  the setting on.

### 4.2 Stock compatibility

- **Setting off (the default) in S2 and S3:** every project, Goo-free and
  AV TEST included, exports byte-identically to stock Armory, including
  projects that hit C23.
- **Setting on, project without C23:** byte-identical to stock.
- **Setting on, project with C23 (the only exception):** the probe of each
  affected world loses `radiance` and `radiance_mipmaps`, nothing else.

**Does making an otherwise unplayable stock project start justify that
exception?** In my assessment, yes, under S2:

- The stock-identity requirement exists so that Fuzion never changes how a
  working project behaves. A project that hits C23 does not work in stock
  Armory: its world never loads.
- The exception is opt-in, applies only to worlds that hit C23, and changes
  only two keys that point to a file that does not exist.
- The result equals what stock Armory writes with Radiance off, which can
  be checked byte for byte (§7.3).
- S1 would be simpler for users, but it makes the exception the default,
  which goes against your rule that stock compatibility is not broken by
  default. S3 keeps the C18/C20 pattern but leaves the stock defect unfixed
  where it matters most, in Goo-free projects.

### 4.3 Messages

- **Setting on, a world fixed:** one info line per world at export, naming
  the world and saying its radiance map was not named because the world is
  colour-only.
- **Setting on, a world declined (§5):** a warning naming the world, the
  reason and the remedies.
- **Setting off, C23 detected** (decision D24, separate): a warning naming
  the world, saying the game will not start, and naming the remedies (the
  setting, or Radiance off). It changes no file, but it does change the
  export log of affected stock projects, Goo-free ones included.

## 5. Projects with more than one kind of world

If a project also has a world with a radiance map (one rendered through
cmft, or a Hosek-Wilkie sky, which uses Armory's bundled map), `_Rad` is set
for the whole project, and every material samples `senvmapRadiance`. When the
colour-only world is active:

- its probe has no radiance image, so Iron skips binding the texture
  (`Uniforms.hx:104-109`; Kha's `setTexture` returns on null). The texture
  unit then keeps whatever was bound there before, or nothing;
- `envmapNumMipmaps` is computed from a missing value (`Uniforms.hx:724-726`).

Reflections in that scene would therefore be undefined, rather than stuck at
loading. This combination can only arise with an opaque film and a world
without a surface beside a normal world (§1.3: with a transparent scene
open, every world is colour-only and `_Rad` is never set). Two options:

- **(a) Decline there, with a warning (recommended):** apply A only when
  `_Rad` is not set. A mixed project then keeps stock behaviour and gets a
  warning that names the world and suggests giving it a Background node,
  which puts it on the normal path. With (a), approach A never changes what
  is drawn.
- **(b) Apply anyway:** the scene starts, but its reflections are
  undefined. That is an approximation presented as a fix, so I do not
  recommend it.

## 6. Forward and deferred rendering (requirement 5)

- **No shader changes** in either render path: the probe keys are read only
  by Iron's loader. Forward, deferred, and deferred with Fuzion's forward
  pass draw an affected scene exactly as with Radiance off.
- **C20 (patch 0016):** the orthographic World pass draws a colour-only
  world's shader like any other. The transparent C20 scenes, which now use
  the Radiance-off workaround, could test the fix with Radiance on.
- **Lit-node materials:** unaffected. Fuzion's world lighting
  (`fz_ambient_*`) is written by the same hook, independently of the probe.
- **Mobile and Solid** material models: C23 never occurs there (§1.2), and
  nothing changes.

## 7. Proposed tests (requirement 6)

### 7.1 Unit tests (every run, no GPU)

- The hook on probe dictionaries:
  - drops exactly the two keys for an `_EnvCol` world when the setting is
    on and `_Rad` is unset;
  - leaves the probe untouched when the setting is off, the world is not
    `_EnvCol`, the probe names no radiance map, or `_Rad` is set (then the
    warning is given).
- The setting is stored and read like the C18 and C20 settings, and
  defaults to off.
- `c23_radiance_reference.py`'s 35-case table as fixture data: the rule
  "named if and only if written" must hold with the fix and must fail
  without it.

### 7.2 Export and identity (every run)

New export-only scenes, forward and deferred, each exported with the setting
off and on:

| Scene | World | Expected |
|---|---|---|
| `identity_transparent_*` (exists) | Film > Transparent | Off: C23 as documented (`c23.*.as_documented`). On: probe without radiance keys, every reference present |
| `identity_c23_nonodes_*` (new) | `use_nodes` off, opaque | The same |
| `identity_c23_unlinked_*` (new) | World Output not linked, opaque | The same |

- **Setting off:** `regression.identical_output` byte-identical to stock
  for every scene.
- **Setting on:** the only differing file is the scene file, and in it only
  the affected world's `probe.radiance` and `probe.radiance_mipmaps`
  (a new allowance that names those two keys and nothing else).
- **JSON and binary scene formats:** both checked, with Minimize off and on.
- **Previous-SDK identity:** every scene with the setting off matches the
  previous validated SDK byte for byte.

### 7.3 Equivalence with the workaround (the strongest check)

For each affected scene with the setting on (each has one world), the whole
export must be byte-identical to the same scene exported with Radiance off.
Armory reads the Radiance setting only for the probe (`exporter.py`), in
`build()`'s render-and-cmft branch, and when it parses a world's Sky,
Environment or Image Texture node; a colour-only world reaches none of the
last two. The check covers the scene file,
shaders, envmaps and `khafile.js` defines. This proves the fix changes
nothing beyond what the documented workaround changes.

### 7.4 Runtime, forward and deferred

- **Headless** (every run): each affected scene with the setting on starts
  and runs its frames; with the setting off, the headless loader reports the
  missing image (as `c23.*.as_documented` does now).
- **Krom on Windows:** the same scenes start, report their probe states and
  capture. Each capture must equal the Radiance-off scene's capture (same
  pass marks as the identity captures).
- **A scene transition** into an affected scene: from `gameplay_forward` to
  a level whose world has no nodes, with the setting on (the transition
  completes) and off (documented as stuck loading, an expected stock
  failure).

### 7.5 Negative controls (setting on; each must be byte-identical to stock)

- Opaque worlds with a Background node, a Sky Texture and an Environment
  Texture.
- Radiance off; Irradiance off; Mobile; Solid.
- Every existing Goo-free and Goo-node identity scene.
- The mixed project of §5: two scenes, one with a Sky Texture world and one
  with a world without nodes. Declined, byte-identical to stock, and the
  warning is checked.
- AV TEST's export (`project_identity.py`), deferred until AV TEST exists.

### 7.6 D21

All of the above run with `--cmft-opencl-off`. Radiance maps of unaffected
worlds must stay byte-identical, so the fix must not touch them.

### 7.7 Performance

There is no run-time cost, and export time grows by one lookup per world.
No frame-time scenes are proposed; the existing ones must stay within their
current spread.

## 8. Side effects and risks

| Risk | Effect | Mitigation |
|---|---|---|
| A world is wrongly treated as colour-only | Its reflections are lost | The decision uses the world's own `_EnvCol` define, the same flag `build()` used to skip the radiance map; the equivalence check (§7.3) and negative controls (§7.5) |
| Mixed projects (§5) | Undefined reflections | Declined, with a warning (§5 a) |
| C24: the open scene decides | The same project exports differently depending on the open scene | Out of scope; recorded as a candidate. A, keyed on `build()`'s result, stays consistent |
| Kha or Iron behaviour changes in later Armory versions | The fix becomes unnecessary | Base versions are pinned; the test that C23 is as documented (setting off) would show it |
| A future Armory change writes radiance maps for colour-only worlds | A would drop a valid map | The rule "named if and only if written" would fail in §7.1's table test |

## 9. Licensing and provenance

- The change would be original Fuzion exporter-side code in
  `engine/fuzion_armory`, written from reading Armory's GPL-2.0 exporter
  and Iron's zlib sources. It is under the exporter-side licence recorded
  in `docs/PROVENANCE.md`.
- **No Goo Engine code is involved**, and nothing ships in games: there is
  no runtime code, and no shader changes.
- It adds nothing to the open GPL shader-provenance review, which stays a
  release blocker.

## 10. If approved: implementation outline

1. The setting and the hook branch in `engine/fuzion_armory`, in their own
   commit, with no SDK patch.
2. The extension is copied into each SDK (`make_fuzion_sdk.py`), so a new
   SDK copy is needed; the validated SDKs stay unchanged.
3. The tests of §7, local suites on Blender 4.4.0 and 4.5.17, then its own
   Windows acceptance run with D21.
4. Docs: the matrix row C23 (fixed where the setting is on), C24
   (candidate), and `REFERENCE_RENDER_SETTINGS.md`. The transparent C20
   scenes keep their workaround until you decide otherwise.

## 11. Decisions requested

- **D23 (recommended):** approach A in the Fuzion extension (no SDK patch),
  behind a project setting that is off by default and honoured in every
  project (scope S2), declining with a warning in mixed projects (§5 a).
  Alternatives: scope S1 (no setting) or S3 (Goo-node projects only);
  approach D or E (no fix).
- **D24 (separate):** an export-time warning when C23 is detected and the
  setting is off, in every Fuzion project (console only, no file changes).
- **C24** is recorded as a candidate stock defect, with no fix proposed.

C23 stays an independent stock defect in the compatibility matrix until a
fix is approved, built and accepted on Windows.

Provenance: original Fuzion analysis; see docs/PROVENANCE.md.
