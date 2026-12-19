# F3-A design: the light-group key in Armory's material signature

**Status:**
- Final design, revision R3 (18 December 2026). All design decisions,
  F3A-1 to F3A-9, are resolved, subject to the validation conditions in
  §8.
- History:
  - R1 was reviewed on 18 December 2026. F3A-1, F3A-2 and F3A-4 to
    F3A-6 were approved, F3A-3 and F3A-7 were approved with conditions,
    and eight corrections were requested.
  - R2 made those corrections (table below).
  - R3 records the approval of F3A-8 option (iii) and F3A-9, and six
    implementation requirements (§8.2).
- **Implemented and Linux-validated (18 December 2026)**, on the
  branch `claude/f3a-implementation`, as authorised on 18
  December 2026. What was built and what the Linux suites measured are in
  §11. Sections 0–10 are the accepted design, R3, and are not rewritten:
  where they say *predicted*, §11 gives the measurement.
- **First Linux result (§11):** every F3-A correctness criterion passed
  on Blender 4.4.0 and 4.5.17, but each suite had **37 Fuzion
  failures**: the strict A4 byte comparison (36) and A6's first step
  (1). All 37 came from a stock Armory behaviour found during
  implementation, candidate stock defect **C27** (§11.3).
- **Decision F3A-10** (18 December 2026): approved with conditions,
  option (a), a narrowly scoped test-harness change for A4 and A6 only
  (§8.1). Implemented, with its tests (§12). Patch 0018 and
  the engine are unchanged.
- **Linux rerun after F3A-10 (§12.4):** 0 Fuzion failures on both
  Blender versions, the suites run one after the other. The strict
  byte comparison is still run and recorded in every step.
- **F3A-10 review (18 December 2026):** your review found that A6 could
  pass with a missing or non-equivalent comparison or a shrinking
  duplicate set, and that A4 did not check the no-change fixtures or
  each step's presence properly. The checks are corrected, test harness
  only, with negative tests shown failing before and passing after. The
  Linux suites, rerun with the final test files, have 0 Fuzion failures
  on Blender 4.4.0 (4,384 passed) and 4.5.17 (4,381 passed): 64 new
  passing checks each, no status changed (§13). Patch 0018 and the
  engine are unchanged.
- **Corrected Linux functional validation: accepted** (18 December
  2026), within its tested scope (§13). Your independent review rebuilt
  the corrected harness from the diff (its hashes match both suites'
  records) and found that the corrected A4 and A6 checks reject all 12
  problems introduced into copies of both suites' records.
- **A15 controlled timing (A15-1 to A15-5): complete and accepted** (19
  December 2026), informational (§14). The earlier 4.5.17 ratios of
  2.028, 1.298 and 1.533 did not reproduce. With Batch Materials on the
  measured total difference is about +6.24% (4.4.0) and +4.35% (4.5.17);
  no total-time estimate exceeds the 1.10 review flag. A15 measures
  Blender export time, not game performance. No performance fix or
  further timing run is authorised.
- **Windows validation: accepted** (19 December 2026, §15). Run with
  `WINDOWS_M2P2_F3A.md` on Goo Engine 4.4.3, `FuzionSDK-f3a` built from
  `b7584c2`: 5,845 passed, 0 failed, 0 failures on the Fuzion SDK; every
  Windows-applicable criterion passes.
- **F3 is CLOSED** under F3A-7, within its approved scope, by your
  decision D-F3W-1 (19 December 2026, §15.5). `FuzionSDK-f3a` is the
  accepted SDK baseline and `FuzionSDK-si-2b` the previous one. **Gate 2c
  is eligible for separate authorisation**; nothing for it has started
  (§15.7).
  *(Updated 19 December 2026, at F3's closure. These two items read:
  "Windows validation: not run. Procedure proposed in
  `WINDOWS_M2P2_F3A.md`, updated for F3A-10; not to be run until you
  authorise it." and "F3 stays open pending the Windows validation and
  your acceptance; gate 2c stays blocked.")*
- Sections 0–10 were written without running an experiment. There, every
  statement about behaviour comes either from reading the source (marked
  *code*) or from earlier, accepted evidence (marked *measured*, with its
  reference). Counts marked *predicted* were predictions; §11 has the
  measurements.

**Baseline:**
- Repository `main` at `b3ab4547a1f997012d766a9ea7ce6dac932e6db6`.
- Stock Armory 26.02 (tag 26.02, commit `36cb9e3e`). Its `exporter.py` and
  `mat_batch.py` match the hashes in `sdk/BASE.json`.
- SDK series 0001–0016. The accepted gate 2b SDK is `FuzionSDK-si-2b`.

**Unchanged by this note:**
- Gate 2b is accepted.
- Gate 2c is eligible for separate authorisation since F3's closure; not
  yet authorised.
- H11 and C25 are open. F3 is closed (§15).
- C26 and the D29 decisions are tracked separately.
- D-12's identification question stays closed.

*(Updated 19 December 2026, at F3's closure. The second and third items
read: "Gate 2c stays blocked until F3 is accepted." and "F3, H11 and C25
are open. F3 stays open until the acceptance criteria pass and you accept
the results.")*

Stock Armory line numbers below are those of the unpatched 26.02 files.

## Changes in R3

| Item | Change | Where |
|---|---|---|
| F3A-8 approved, option (iii) | The batch recheck is part of the design, no longer conditional. F4 is not created. If validation shows B-2 cannot be corrected within this architecture, that finding comes back for review | §0, §2.1, §4.2, §5, §7, §8 |
| F3A-9 approved | Conservative invalidation recorded as an accepted limitation | §2.2, §8 |
| Requirement 1: isolate B-1 and B-2 | A10b checks that its state is correct before the edit and that no two materials share a batch signature. New control A10b-ctl: key on, recheck off. A10c verifies Clean in its own run | A10b, A10b-ctl, A10c |
| Requirement 2: deep nesting | The fixed depth limit is removed. A relevance pass, once per export, finds the groups holding Shader Info; only those are walked. Irrelevant groups can never fail an export | §2.2, §2.3, A8, A11 |
| Requirement 3: A6 and A11 | A11b separates instances emitted into shader code (each in the key and checked against the oracle) from conservative entries (allowed only when they emit nothing) | A11b |
| Requirement 4: strict comparisons | An unexpected object-dimension difference fails A4 or A9 and is reported for investigation, never attributed to C26 or exempted without evidence | §4.3, A4, A9 |
| Requirement 5: independence | Restated unchanged: oracle, fresh comparisons, clean-start controls, three separate measurements, 21 of 21 as the pass condition, the 18-and-3 split as a target | §6.1, A2, A3 |
| Requirement 6: accuracy | "Four options" corrected to five. Results of tests not yet run are worded as conditions | Changes in R2, §2.4, §4, §6.3, §7.5 |

## Changes in R2

| Correction requested | Resolution | Where |
|---|---|---|
| 1. Cached Batch Materials (B-2) | Five options compared. Recommended, and since approved (F3A-8): a targeted, extension-scoped recheck before `mat_batch.build`. It is two SDK lines and a second hook, and adds no new behaviour to Goo-free projects or to exports without Batch Materials. Also added: a cached-batch reproduction, verification of Clean, and F3's closure scope for either choice | §2.1, §4.2, §6 (A1, A10), F3A-8 |
| 2. Unnecessary regeneration | Conservative invalidation kept, and documented as a limitation: narrowing the key to the parser's reachability risks leaving out a node the shader uses. §3 is corrected. Regression case added | §2.2, §3, A6, F3A-9 |
| 3. Node identity and nested groups | Entries are keyed by a structural path of node names from the material's tree. Datablock names, pointers and session data never enter the key. Repeated group instances get separate entries, as the parser gives them separate variables | §2.2, §2.3, A4, A11 |
| 4. A4 scene file | A4 compares the full `compiled/Assets` and `compiled/Shaders` inventories, scene file included (`<Scene>.json` or the binary `<Scene>.arm`), in both scene-data formats. A missing or extra file fails | A4 |
| 5. A9 and A10 | A9 stays strict on the existing corpus, which never turns on Batch Materials. A10 uses separate fixtures with an explicit, constant-backed list of expected differences. No identity exemption is added | A9, A10 |
| 6. Correctness and rewrites | Three separate measurements: correctness, content changed, files physically written. S2b's measured numbers are cited. 21 of 21 is the pass condition. The 18-and-3 split is an optimisation target, predicted | §6.1, A2 |
| 7. Independent validation | Constants are checked against a test-side oracle that does not import the generator's code, besides fresh-export equality. A3 starts from a clean project with the hook off from the first export. A5 records flags at entry and at the check, and reports when retained-cache behaviour was not exercised | §6.1, A2, A3, A5 |
| 8. Performance | A15 stays INFO, with a 1.10 times review threshold that belongs to F3-A alone. Hook cost and total export cost are reported separately. D29's proposed thresholds remain unapproved | A15 |

## 0. Summary

**The defect (F3):**
- A Shader Info node bakes its light and shadow sets into the fragment
  shader as constants. The sets come from the export's canonical mapping
  (D26).
- Armory rewrites a material's shader only when its cache flag is clear.
  The material signature, Armory's depsgraph handler and Clean clear
  that flag. None of them sees light groups.

**Exposure today:**
- **Play and Build:** not exposed in practice. Armory's export clears
  every material's flag first (*measured*: `H11_RESULTS.md` §13.6, and 0
  of 21 stale in 32 Goo cases on Windows, §14.4).
- **Live patching:** exposed. It re-exports without that clearing (*code*,
  untested, §14.7).
- **Any cached export:** exposed. With the flags forced set, 18 of 21
  grouped shaders kept stale constants (*measured*, Linux stand-in, §11).

**Design:**
- **SDK patch 0018** adds a generic hook, `extension_signature(material)`.
  Its result is appended last to both of Armory's signature strings. It
  is `''` when no extension contributes.
- **Batch recheck** (approved, F3A-8 option (iii)): a second hook,
  called only with Batch Materials on, before batch grouping and shader
  generation. It clears a material's flag only where the extension's
  own part of its signature has changed.
- **Fuzion's contribution** is a digest of each Shader Info node's
  effective light-group input to the shader text, keyed by structural
  path. Materials with no grouped Shader Info node contribute `''`, so
  their signatures do not change.
- **When an effective input changes**, the signature changes, and Armory's
  own check (`exporter.py` 2279–2283) clears the flag.

**Decisions:** all resolved (§8). F3 stays open until the acceptance
criteria pass and you accept the results, and gate 2c stays blocked
until then. Implementation is the next step, once authorised (§10).
*(19 December 2026: the criteria passed and F3 is closed; gate 2c is
eligible for separate authorisation, §15. This summary is the R3 design
text and is kept as written.)*

## 1. Root cause and correction

### 1.1 What the generated shader depends on

`engine/fuzion_armory/nodes/shader_info.py` `parse_shader_info`
(138–186):

- **Which outputs read the sets:**
  - In lit fragment contexts, the first loop output parsed calls
    `node_sets(node, material)` (98–104). The loop outputs are Diffuse
    Shading, Cast Shadows and Half-lambert factor (`LOOP_OUTPUTS`, 62).
  - Ambient Lighting, the non-lit contexts and Self Shadows do not read
    the sets. Until gate 2c, Self Shadows returns `'1.0'` under D25.
- **How `node_sets` works:**
  - It reads `groups.current()`, the mapping and each exported light's
    set.
  - It takes the owner's sets: the node itself with Use Own Light Groups
    on, otherwise the material being parsed (`groups.node_owner`,
    210–213).
  - It returns the light set `ls`, the shadow set `ss`, and the lights
    those sets leave out.
- **The grouped flag:** `grouped = bool(unlit or unshadowed)`.
  - **When grouped:** the shader calls `fz_shader_info_g(...)` with the
    two sets as `ivec4` constants (`groups.glsl_set`).
  - **When not grouped:** the shader calls `fz_shader_info(...)` with no
    set constants.
  - `lighting.add_shader_info(frag, grouped)` also depends on the flag.
- **What does not reach the shader:** the names of excluded lights.
  They go only to the log (`_note_groups`).
- **Variable names:** they come from `c.node_name(node.name)`
  (`_var_name`, 130–135). Inside node groups, Armory prefixes the
  enclosing group nodes' names (`cycles.py` `node_name`, 807–815). So each
  group instance gets its own variables and its own loop.

**So the light-group input to a material's shader text is, for each
parsed Shader Info instance with a loop output in use:**

- `(grouped, ls, ss)` when grouped;
- `(ungrouped)` otherwise.

Each instance is identified by its path of node names.

### 1.2 Where the signatures omit it

**Path 1 — `ArmoryExporter.get_signature` (`exporter.py` 2239–2245),**
built by `signature_traverse` (2220–2237).

- **It records:**
  - the type of each node reached from the Material Output;
  - the file path of Image Texture nodes;
  - the default values of unlinked input sockets.
- **It does not record:**
  - node properties that are not sockets, so a Shader Info node's own
    groups and Use Own Light Groups are not seen;
  - material properties, so the material's `light_groups` are not seen;
  - the contents of node groups;
  - any scene-level data: exported lights, their groups, which scenes
    are exported, the mapping.
- **Existing suffixes:** patches 0013 and 0015 append
  `extension_cull_signature(mat)` and `extension_condition_signature(mat)`
  to it.

**Path 2 — `mat_batch.get_signature(mat, object)` (`mat_batch.py` 31–63).**
It is used only with World > Batch Materials on (`props.py` 294; off by
default).

- **It records:**
  - the node types;
  - an `o` for each unlinked socket (not its value);
  - a fixed list of material flags, skinning and morphing.
- **Existing suffixes:** patch 0013 inserts `extension_cull_signature`
  after the cull flags. Patch 0015 does not add to it.
- **It has the same omissions as path 1.**

**There are no other signature generators** (*code*, a search of stock
`arm/` for `.signature`). Other writers only reset the signature:

- `make.py` `clean()` sets `''` (1053).
- `props_ui.py` sets `''` (342).
- `mat_batch.build()` stores path 2's value (113–114).

### 1.3 How the omission produces stale constants

`make_shader.write_shaders` (133–139) and `write_shader` (142–162) always
generate the shader text. They write it to disk only
`if not os.path.isfile(shader_path) or not keep_cache`, where
`keep_cache = material.arm_cached`.

**What clears the flag:**
- **Exporter signature mismatch:** `exporter.py` 2279–2283, before the
  material is parsed.
- **Armory's depsgraph handler** (`handlers.py` 35–64): for each updated
  Mesh, Curve, MetaBall, Armature, Material, or node group from
  `bpy.data.node_groups`. A node group's update clears the node group's
  flag, not the flags of the materials that use it.
- **Clean** (`make.py` 1016–1055).
- **A few UI and tilesheet paths.**

**What sets it:** `export_materials` sets the flag again at the end of
each material (2366).

**How the stale constant arises:** a change that moves a node's
effective input without being a material update. Examples:

- a group name added, renamed or removed on an exported light;
- a light deleted;
- a scene's Export setting changed;
- an edit to a Shader Info node's own groups inside a node group.

None of these changes the signature. So whenever the flag is still set
at export, the old file stays on disk.

### 1.4 Where that happens today

| Path | Flag at export | F3 today | Evidence |
|---|---|---|---|
| Play, Build, Publish (`make.export_data`, 182–270) | Cleared for every material: the temporary `export_coll` and `evaluated_depsgraph_get()` make Armory's handler see every material updated | Not occurring | *Measured:* 0 of 23 flags set at `export_scene` entry, in every arrangement, Blender 4.4.0 and 4.5.17 (`H11_RESULTS.md` §13.6). On Goo, Windows: 0 of 21 stale in 32 cases; 29 edited cases each changed 18 fragment shaders and `compiled/Assets/LitS2R.json`; every second export physically rewrote 79 files (§14.4; `test-results/h11-s2b-windows/inc-f3`, `inc-sweep`) |
| Live patching (`live_patch.patch_export`, 68–96) | Not bulk-cleared. The handler clears only what it saw updated | Expected for light-side and scene-side changes. On Goo, Goo's resync rewrites materials' stored bits after a light edit, which may clear their flags, depending on handler order and C25 (`D29_DESIGN.md` §4). Deleting a light or changing exported scenes gives no such update | *Code* (§14.7). Untested |
| Flags forced set at the exporter's entry (the reproduction) | Set | 18 of 21 stale | *Measured* (`tools/investigations/f3_group_cache.py`, `H11_RESULTS.md` §11) |
| Batch Materials | See §4.2 | See §4.2 | *Code*. Untested |

The protection of Play and Build is a side effect of stock code.
- **D29(b1) does not remove it:** the tool's (b1) arrangement also
  showed 0 of 23 (§13.6).
- **F3-A makes correctness depend on the signature instead.**

### 1.5 When the canonical mapping is available

- **Set before any signature is computed:** `arm.exporter.current_output`
  is set in `ArmoryExporter.__init__` (line 135), before `execute()`
  (2610) runs.
- **Inside `execute()`:** objects, lights included, are exported before
  `export_materials()`. That function runs `mat_batch.build` (2258–2261)
  and then the per-material check (2279–2283).
- **Mapping cache:** `groups.current()` (`groups.py` 200–207) caches the
  mapping per `current_output`. Whichever caller asks first computes it,
  the light hook or the signature, and both get the same result.
- **Source of the mapping:** it is drawn from the lights of every scene
  with Export on (`exported_lights`, 123), not from the scene being
  exported. So it is identical:
  - in every scene of a multi-scene export;
  - in live patching, which exports only the current scene.
- **No side effects:** calling `current()` at signature time logs
  nothing. The D26 project warnings are emitted from the light hook,
  once per project (`hooks.py` 63–70).

## 2. Architecture

### 2.1 SDK side (patch 0018)

In `armory/blender/arm/material/node_meta.py`, next to the 0013 and 0015
helpers, with both hooks listed in the hook table:

```python
def extension_signature(material) -> str:
    """Appended last to a material's shader signatures (exporter and batch):
    what an extension's generated shader text depends on beyond the node
    tree ('' where no extension contributes, as without one)."""
    if material is None:
        return ''
    sign = call_extension_hook('material_signature', material, default='')
    if not isinstance(sign, str):
        raise TypeError(f'material_signature hook returned {type(sign).__name__}, not str')
    return sign


def extension_recache(material) -> bool:          # F3A-8 option (iii)
    """True where the extension's part of the material's stored signature
    no longer matches its inputs. Batch Materials builds shaders before
    Armory's own signature check, so it asks this first."""
    return material is not None and bool(call_extension_hook('material_recache', material, default=False))
```

**Exporter signature** (`exporter.py`, the `get_signature` return line
already changed by 0013 and 0015). The new part goes last:

```python
return (sign + node_meta.extension_cull_signature(mat)
        + node_meta.extension_condition_signature(mat) + node_meta.extension_signature(mat))
```

**Batch signature** (`mat_batch.py`, just before `get_signature` returns,
after the `_skin` and `_morph` flags). It is also last, so both signature
formats end with the contribution:

```python
sign += extension_signature(mat)  # Extension signature (Fuzion)
```

**Batch recheck** (approved, F3A-8 option (iii); `exporter.py`
2258–2261, inside `if wrd.arm_batch_materials:`, before
`mat_batch.build`, so before batch grouping and shader generation):

```python
for mat in self.material_array:
    if node_meta.extension_recache(mat):
        mat.arm_cached = False  # Extension inputs changed (Fuzion)
```

The recheck clears a flag only where the extension reports that its own
contribution changed. Every other material keeps its signature and its
caching exactly as today.

**Exceptions propagate.** A broken hook fails the export loudly. It does
not silently fall back to a signature that could hide stale output.

### 2.2 Engine side (Fuzion)

`nodes/shader_info.py`, beside `node_sets`. The key and the generator
call the same function:

```python
SET_OUTPUTS = LOOP_OUTPUTS            # outputs whose code reads node_sets; gate 2c extends it
KEY_PREFIX = '|fzgroups:'             # followed by 64 hex digits, always last in a signature

def info_groups() -> set:
    """The shader node groups holding a Shader Info node at any depth.
    Computed once per export (cached like groups.current()), in memory
    only; it never enters a signature, and a cycle cannot stop it."""
    trees = [g for g in bpy.data.node_groups if g.bl_idname == 'ShaderNodeTree']
    held = {g for g in trees if any(_is_info(n) for n in g.nodes)}
    grown = True
    while grown:
        grown = False
        for g in trees:
            if g not in held and any(n.type == 'GROUP' and n.node_tree in held for n in g.nodes):
                held.add(g)
                grown = True
    return held

def group_entries(material) -> list:
    """[(path, value)] for each Shader Info instance in the material's
    tree and its node groups with a set-reading output linked; path is
    the node names from the material's tree down to the node."""
    relevant = info_groups()
    out = []
    def walk(tree, prefix, on_path):
        for node in tree.nodes:
            if node.type == 'GROUP' and node.node_tree is not None:
                if node.node_tree not in relevant:        # never walked
                    continue
                if node.node_tree in on_path:             # corrupt data only: Blender refuses it
                    raise RuntimeError(f'node group "{node.node_tree.name}" contains itself and holds '
                                       f'a Shader Info node (material "{material.name}")')
                walk(node.node_tree, prefix + [node.name], on_path + [node.node_tree])
            elif _is_info(node) and any(o.is_linked for o in node.outputs if _output_name(o) in SET_OUTPUTS):
                ls, ss, unlit, unshadowed = node_sets(node, material)
                out.append((prefix + [node.name],
                            list(ls) + list(ss) if (unlit or unshadowed) else 'all'))
    if material is not None and material.node_tree is not None:
        walk(material.node_tree, [], [])
    return sorted(out, key=lambda e: e[0])

def group_signature(material) -> str:            # hook 'material_signature'
    entries = group_entries(material)
    if all(v == 'all' for _, v in entries):
        return ''
    blob = json.dumps(entries, separators=(',', ':'), ensure_ascii=True)
    return KEY_PREFIX + hashlib.sha256(blob.encode('ascii')).hexdigest()

def group_recache(material) -> bool:              # hook 'material_recache' (F3A-8)
    return group_signature(material) != stored_group_key(material.signature)

def stored_group_key(signature: str) -> str:
    """The key at the end of a stored signature (either format), or ''."""
    tail = signature[-74:] if signature else ''
    return tail if tail.startswith(KEY_PREFIX) and _is_hex64(tail[10:]) else ''
```

This sketch is illustrative; the implementation will follow the
repository's style. `hooks.register` (`hooks.py` 208–214) gains
`material_signature` and `material_recache`.

**Design points:**

- **`''` unless something is grouped:**
  - Materials whose Shader Info nodes are all ungrouped keep their
    current signature exactly.
  - Any flip changes the key:
    - ungrouped to grouped: `''` becomes a digest;
    - grouped to ungrouped: a digest becomes `''`;
    - another instance of a grouped material flips: its `'all'` entry
      changes the digest.
- **Conservative node filter (correction 2):**
  - An instance counts when a set-reading output is linked, whether or
    not the consumer is reachable from the Material Output.
  - The key must never be narrower than what the parser reads. A
    reachability walk would have to follow the cycles parser's own rules
    exactly: which inputs each node parses, group inputs and outputs,
    reroutes, muting, contexts. Any miss would leave a used node out of
    the key, and that is stale output, the failure F3-A exists to
    prevent.
  - Counting a linked but unreachable node costs at most extra rewrites
    of that material's files, with identical content. It never hides a
    change.
  - This is an accepted limitation (F3A-9, approved), with its own
    regression case (A6). `litnodes._upstream_has_lit_nodes` is not
    reused for the key, for this reason.
- **Traversal (requirement 2):**
  - A relevance pass finds, once per export, the node groups that hold a
    Shader Info node at any depth. Its result is cached in memory, as
    `groups.current()` is, and never enters a signature.
  - The walk descends only into those groups. A material with no
    relevant instance, Goo-free materials included, costs one scan of its
    own tree, however deep or repeated its other groups are, and cannot
    fail here.
  - There is no fixed depth limit. Relevant groups are walked as deep as
    they are nested, as the parser inlines them, so nothing relevant is
    truncated.
  - Blender refuses a node group that contains itself. In corrupt data
    the relevance pass still ends, and the walk raises only when a
    relevant group lies on its own path, naming the group and the
    material.
- **Digest:** full SHA-256 over canonical JSON. The suffix is always 74
  characters. The harness reads `group_entries` directly for diagnosis
  (§7.2). The exporter logs nothing extra, so export logs stay identical
  to `FuzionSDK-si-2b`'s.

### 2.3 Node identity, nested groups and libraries (correction 3)

- **The key is a structural path:**
  - Each entry's identity is the list of node names from the material's
    own tree down to the Shader Info node, for example `["Shader Info"]`
    or `["Outer", "Inner", "Shader Info"]`.
  - Blender keeps node names unique within one tree, so two entries of a
    material never share a path. No entry can overwrite another; the
    list has no keys to collide.
- **Same-named node-group datablocks:** for example, a local group and a
  group linked from a library, both named `G`.
  - Datablock names never enter the key.
  - The two groups are reached through different group nodes, whose
    names differ within the parent tree, so their entries have different
    paths.
- **Repeated instances of one group:** each instance has its own path,
  so it has its own entry. This matches the parser, which gives each
  instance its own variables and loop (§1.1).
- **Nested groups:** the path grows by one node name per level, with no
  fixed depth limit. Groups holding no Shader Info node are not walked
  (§2.2, traversal).
- **Collision:** the serialisation is unambiguous, because paths are JSON
  lists of strings. Two different entry lists can share a digest only
  through a SHA-256 collision.
- **Nothing session-specific:**
  - no `as_pointer()` (R1's deduplication by pointer is removed);
  - no memory addresses or session identifiers;
  - no Python set order.
- **Linked libraries:**
  - Node names in a linked group are read like any other.
  - Linked *materials* follow stock Armory's handling of their stored
    signature, which F3-A does not change.
  - Tests: a local material using a linked node group of the same name
    as a local one (A4), and fake-tree unit tests (A11).

### 2.4 Properties the requirements ask to preserve

| Requirement | How |
|---|---|
| Stock behaviour when no extension contributes | `extension_signature` returns `''` and `extension_recache` returns `False` when no hook is registered or nothing applies. The signature strings are then byte-identical to series 0001–0016's, and the batch recheck clears nothing |
| Existing non-grouped material signatures | `''` for materials without Shader Info, without a linked set-reading output, or with every instance ungrouped. Goo-free projects therefore keep stock signatures |
| Determinism across equivalent exports | The key uses structural paths, integers and fixed strings only, sorted, through canonical JSON and SHA-256 |
| Existing Fuzion projects | A grouped material's stored signature differs once, so its shaders are rewritten on the first export with the new SDK. Play and Build already do this. Nothing exported is expected to change (to be shown by A9). The same holds when going back to `FuzionSDK-si-2b` |
| Multiple exported scenes | The mapping is export-wide (§1.5), so a material used in several scenes gets the same key in each. It is written once and kept for the later scenes |

## 3. Cache-invalidation granularity

| | (A) Hash of the complete canonical mapping | (B) Effective per-material key (approved, F3A-1) |
|---|---|---|
| What is hashed | The mapping, plus every exported light's set and the material's or node's own sets, which (A) also needs in order to be correct | Per Shader Info instance: grouped or not, and `ls` and `ss` when grouped |
| Correctness | Correct only with those additions | Exact for every parsed instance: it calls the generator's own `node_sets` |
| Complexity | About the same | About 50 lines, reusing `node_sets` |
| Performance | One hash per export plus a traversal per material | One `owner_sets` and one `excluded_lights` pass per instance. Not measured yet (A15) |
| Unnecessary regeneration | Every Shader Info material is rebuilt after any group or light edit | None for reachable instances: a material is rebuilt only when its text would change. **One conservative exception:** a linked instance not reachable from the Material Output can cause a rewrite with identical content (§2.2, F3A-9) |
| F3 fixture, one name added that sorts first (*predicted*) | 21 of 21 rewritten | 18 rewritten. The 3 default-only materials keep `(0,0,0,-2147483648)` and are not rewritten. 21 of 21 correct |

No unrelated grouped material is rebuilt under (B), apart from the
conservative exception.

## 4. Export-path coverage

### 4.1 Paths

| Path | Today | With F3-A |
|---|---|---|
| **Play** (`make.play`, 639) and **Build/Publish** (`make.build`, 500), via `export_data` | Every material flag cleared, then the check | Covered twice. No change in what is written |
| **Incremental export** (Cache Build on, the default) | As Play and Build. Cache Build off only deletes the compiled `krom-resources` (`make.py` 197–205) | Same |
| **Clean** (`make.clean`, 1016–1055) | Signature `''`, flags clear, build folder removed (*code*). Expected to work as a workaround, but not yet verified by a run: A1 tests it without batching, A10c with batching | Same |
| **Live patching** (`patch_export`, 68–96, after most operators through `on_operator`, 340–361, or `send_event`) | `export_scene` runs directly, with no bulk clearing | The check runs here, so the key is the protection. The running game's reload stays untested (F3A-5) |
| Group created, renamed or deleted; light deleted or moved; exported scenes changed; node or material sets changed | Not in the signature | In the key, where they change an instance's input |
| **Batch Materials**, fresh and cached | See §4.2 | See §4.2 |

### 4.2 Batch Materials (correction 1)

**B-1, fresh export** (*code*, unreproduced):
- The batch signature has no light-group input, so two materials with
  the same layout but different sets share one shader (`mat_batch.py`
  130–140). The second material would get the first one's constants.
- The key at the end of the batch signature (§2.1) separates them.
- Approved as mandatory (F3A-3): A10a.

**B-2, cached export** (*code*, unreproduced):
- `mat_batch.build` runs before the exporter's check (`exporter.py`
  2258–2261 against 2279–2283). It writes shaders with the flag as it
  stands, and recomputes the batch signature only where the flag is
  already clear (113–114).
- With the flag set, as in live patching:
  - the key cannot make batch mode rewrite the shader in that export;
  - in the next export the stored signature already holds the new key,
    so the material stays cached.
- Stock Armory marks this ordering `# TODO: handle cached shaders`
  (`mat_batch.py` 17).

**Options compared (five):**

| Option | Change | Fixes B-2 | Effect on Goo-free projects and exports without batching | Complexity and risk |
|---|---|---|---|---|
| (i) Documented limitation | None | No. The workaround is Clean, to be verified by A10c | None | Lowest. F3 would then close only for exports without Batch Materials, and B-2 would need its own tracking entry. Not chosen |
| (ii) Generic pre-batch recheck: `self.get_signature(mat) != mat.signature` clears the flag before `mat_batch.build` | 2 SDK lines | Yes, and also for every other batched-material change | **Changes stock behaviour** in cached batch exports of every project, Goo-free ones included (it fixes stock's TODO in general) | Low code, but outside F3's scope and the Goo-free guarantee. Not chosen |
| **(iii) Extension-scoped recheck — approved** (§2.1, §2.2): before `mat_batch.build`, Fuzion clears the flag only where its own key differs from the key stored at the end of the signature | 2 SDK lines and a hook (`extension_recache`), about 10 engine lines | Yes, for every change F3-A covers | **None.** It runs only with Batch Materials on. It returns `False` wherever no key exists now or is stored, which covers every Goo-free material. In exports via `export_data` all flags are already clear, so it changes nothing | Small. It relies on the key being the last 74 characters of both signature formats: 0018 places it there, and a unit test asserts it. A stock string-socket value ending in a lookalike suffix could only cause an extra rewrite, never a missed one |
| (iv) Move Armory's own check before `mat_batch.build` | Restructures `export_materials` | Yes | Changes stock ordering for all projects | A rewrite of stock batch handling. Excluded by your instruction |
| (v) Clear flags from Fuzion's existing light hook, which runs before materials | Engine only | Partly | None | **Not reliable.** The hook runs only when the exported scene has lights, so a live patch of a scene without lights would be missed. It also depends on `execute()`'s internal order. Rejected |

**Decision: (iii)** (F3A-8, approved 18 December 2026).
- It is the smallest reliable fix, and it adds no new behaviour outside
  projects with grouped Shader Info and Batch Materials on.
- That it corrects B-2 is a *code* conclusion until A10b and A10b-ctl
  measure it.
- F4 is not created. If validation shows B-2 cannot be corrected within
  this architecture, that finding comes back for review.

**F3's closure scope (F3A-7)**, if the acceptance criteria pass and you
accept the results:
- **Covered:** Play, Build, Publish, incremental exports, Clean, the
  export side of live patching, and Batch Materials fresh (B-1) and
  cached (B-2).
- **Excluded:**
  - the running game's live-patch reload (F3A-5);
  - light-mode signatures, which are stock-shaped and not F3 (§4.3);
  - the conservative extra rewrites accepted in F3A-9, which are a
    limitation, not a defect.

### 4.3 Other paths and related items

- **No other path writes material shaders by the flag** (*code*:
  `keep_cache` appears only in `make_shader.py` 133–162).
- **Light mode (not F3):** Fuzion's lighting code branches on the world's
  light mode (`_Sun`, `_SinglePoint`, `_Clusters`), as stock `make_mesh`
  does. The stock signature does not include that either.
- **Live-patch reload:** after a live-patch export the running game
  reloads (`patch_done`). That step is untested for any Fuzion feature.
- **Object dimensions (requirement 4):** no A-case edits a mesh. An
  unexpected difference in object dimensions fails the comparison that
  finds it (A4, A9) and is reported for investigation. It is not
  attributed to C26, or exempted, without evidence.

## 5. Patch numbering, dependencies and ordering

- **Numbers:**
  - 0017 stays reserved for D29(b1). F3-A takes **0018**.
  - The SDK builder applies `sorted(*.patch)`
    (`tools/sdk/make_fuzion_sdk.py` 184) with no contiguity check.
- **0018's content:**
  - `node_meta.py`: both hooks;
  - `exporter.py`: the signature line and the two-line batch recheck;
  - `mat_batch.py`: the signature line.

  Its context includes 0013's, 0015's and 0016's lines, so it applies
  only on top of them.
- **D29(b1), as designed,** touches only `arm/handlers.py`
  (`D29_DESIGN.md` §3). The files are disjoint, so adding 0017 later
  changes neither 0018's diff nor its application.
- **No dependency on D29, C25 or C26.** The key works whatever the
  handlers clear, and nothing here touches `handlers.py`, the export
  collection or the recursion.
- **SDKs:**
  - `C:\Fuzion\FuzionSDK-f3a` is 0001–0016 plus 0018 (approved name;
    building it is not yet authorised).
  - An SDK that later adds 0017 is a new SDK with its own validation.
- **Gate 2c:** Self Shadows joins `SET_OUTPUTS` when it reads the shadow
  sets. Gate 2c's tests must include one F3-style cache case.
- **M3:** if M3 bakes sets into BSDF shading, those inputs must join the
  same key. M3's design must state that.
- **`sdk/BASE.json`** is unchanged. **Provenance:** original Fuzion code,
  with no Goo Engine code.

## 6. Acceptance criteria

### 6.1 Measurements (corrections 6 and 7)

Every cache step reports three things separately:

1. **Correctness.** Each grouped material's set constants, decoded from
   the written fragment shader's text, are compared with:
   - **an independent oracle:** code in the test that does not import
     `groups.py` or `shader_info.py`. It derives D26's canonical sets
     from the fixture's declared group names and assignments (sorted by
     code point, bit *i*, default bit 127, word formula), together with
     the fixture's known expectations for each step;
   - **the output of a fresh export of the same state** into an empty
     build folder.

   Both must agree. A key computed with the generator's own wrong
   calculation would therefore still fail on the oracle.
2. **Content changed:** files whose SHA-256 differs from the previous
   export's.
3. **Files physically written:** before each incremental export, every
   file under `compiled/` gets one fixed past modification time. Files
   whose time changed count as written.

For reference, on the `export_data` path S2b measured 79 files written
and 19 changed in content per edited case (18 fragment shaders and
`LitS2R.json`), with 0 stale (§1.4).

### 6.2 Setup

- **Fixture:** the `infogroups` scene (phase
  `lit_s2r_infogroups_forward`), with:
  - 23 materials, 21 of them grouped;
  - `NEW_NAME = '!F3 first'`.
- **Export conditions:**
  - Exports go into one build folder with the cache on, as in
    `f3_group_cache.py` and the D18 `toon_cache_check`
    (`tools/baseline/fuzion_baseline.py` 2342).
  - "Flags forced" means the grouped materials' flags are set at the
    exporter's entry.
- **Where the tests run:**
  - **Linux:** Blender 4.4.0 and 4.5.17, with the Shader Info and
    light-group stand-ins.
  - **Windows:** Goo Engine 4.4.3, with Goo's real nodes and light
    groups.

### 6.3 Criteria

| ID | Criterion | Where | Pass |
|---|---|---|---|
| A1 | Baseline on `FuzionSDK-si-2b`, flags forced: `fresh`, `again_cached`, `shift_cached`, then Armory's Clean (`arm.make.clean()`) and export | L, W | `shift_cached` stale: Linux the measured 18 of 21; Windows count recorded. **0 stale on Windows stops the run for review**, because the test could not fail there. After Clean, 21 of 21 correct. Only then is Clean described as a verified workaround without batching |
| A2 | New SDK, flags forced: `fresh`, `again_cached`, `shift_cached`, `shift_cleared`, `unshift_cached` | L, W | **Pass condition:** 21 of 21 correct in every step (oracle and fresh export). **Optimisation target**, *predicted*, reported against measurement: material shader files written: `again_cached` none; `shift_cached` and `unshift_cached` those of the 18 named-group materials only, none of the 3 default-only; `shift_cleared` all 21. Content changed: 18 fragment shaders in `shift_cached` and `unshift_cached`. A missed target is reported for review, not hidden |
| A3 | Negative control, new SDK, hook unregistered **before the first export** in a newly created project and build folder, with every signature reset to `''` and every flag cleared at the start; then the A1 steps | L, W | Stale as in A1. Stored signatures checked at each step to contain no `\|fzgroups:`, so no leftover key can trigger a rewrite and hide the defect |
| A4 | Change cases, flags forced, each compared with a fresh export of the same state: group added, renamed (order kept, order changed), deleted; light deleted; light moved between groups; a light's Use Default toggled; scene Export toggled; light moved between two exported scenes; node Use Own Light Groups toggled; node's own groups changed; material's groups changed; grouped to ungrouped and back; an instance inside a nested group; two instances of one group; a local and a linked node group with the same name. **Both scene-data formats:** JSON (`compiled/Assets/<Scene>.json`, as in the S2b evidence) and binary (`<Scene>.arm`, the harness's binary setting) | L, W | The complete inventories of `compiled/Assets` and `compiled/Shaders` (names and bytes) equal the fresh export's. The expected scene file for the format must exist in both: **a missing, extra or empty expected file fails.** Binary scene data is compared byte for byte and decoded with the harness's ArmPack reader for the report. Correctness by oracle for every grouped material. Any object-dimension difference fails and is reported for investigation (§4.3) |
| A5 | Live-patch emulation: after an edit, `ArmoryExporter.export_scene(bpy.context, path, scene=scene)` is called directly, as `patch_export` does (no `export_data`, `assets.invalidate_enabled = False`, handlers as installed, flags not forced). Edits: a light's group change, a light deletion, a scene's Export toggle | L, W | New SDK: equal to fresh, and correct by oracle. **Recorded:** each grouped material's flag at exporter entry and at the signature check (test-side wrapper on `get_signature`). Where no grouped material whose key changed reached the check with its flag set, the result states **"retained-cache behaviour not exercised"**, and that case does not count as evidence for that platform. `FuzionSDK-si-2b`: recorded, not a pass condition. Export side only (F3A-5) |
| A6 | No unnecessary rewrites: `again_cached`; an order-keeping rename; a light edit that changes no instance's input; an unrelated material edit. **Conservative case (F3A-9):** a material whose Shader Info loop output feeds a node not reachable from the Material Output, plus a control with only Ambient Lighting linked | L, W | First four: no material shader file written except the edited material's. Conservative case: key non-empty; after a shift its files are written with **identical content**, as F3A-9 accepts; recorded. Control: key `''`, not written |
| A7 | The three measurements of §6.1 reported per step | L, W | All three present |
| A8 | Signature identity: every material of every scene the suite exports, plus one Goo-free material using deeply nested and repeated node groups (requirement 2) | L, W | Equal to `FuzionSDK-si-2b`'s, except materials with a grouped instance, whose signature is `FuzionSDK-si-2b`'s plus `\|fzgroups:` and 64 hex digits at the end. The deeply nested Goo-free material exports without error |
| A9 | Fresh exports of the **existing accepted corpus** (no corpus scene turns on Batch Materials) | L, W | `regression.previous_fuzion_identical.<phase>` passes for every phase against `FuzionSDK-si-2b`, with strict inventory and byte comparison and **no new allowance**. An unexpected object-dimension difference fails (§4.3). Stock and Fuzion identity for Goo-free scenes unchanged |
| A10a | **B-1, mandatory.** Separate fixture, not part of A9's corpus: two materials, same layout, different group sets, Batch Materials on, fresh export | L, W | New SDK: two shaders, each correct by oracle. `FuzionSDK-si-2b`: recorded; the *predicted* sharing must appear, or the run stops for review. **SDK-to-SDK differences are limited to an explicit list** (the second material's shader files and the references to them), each explained by decoded constants. Everything else in the fixture is byte-identical |
| A10b | **B-2, isolated from B-1 (requirement 1).** Fixture: `infogroups` with Batch Materials on, arranged so that no two materials share a batch signature on either SDK (checked and recorded; the implementation chooses how, for example distinct layouts). Steps: `fresh`; then the pre-edit state is checked by oracle on each SDK; then `shift_cached` (flags forced) and the A5 light-group edit | L, W | Pre-edit: 21 of 21 correct on each SDK, or the run stops, because B-1 or another fault would contaminate the reproduction. `FuzionSDK-si-2b`: stale recorded (the reproduction; 0 stale on Windows stops for review). New SDK: 21 of 21 correct; otherwise the finding returns for review (F3A-8) |
| A10b-ctl | **Recheck control:** new SDK with `material_signature` registered and `material_recache` unregistered, in a newly created project and build folder; the A10b steps | L, W | Stale, as on `FuzionSDK-si-2b` (*predicted*). This establishes that the recheck itself, not the key alone, prevents the cached failure |
| A10c | **Clean, independently:** a separate run that reaches A10b's stale state on `FuzionSDK-si-2b`, then `arm.make.clean()` and an export | L, W | 21 of 21 correct. Clean is described as an experimentally verified workaround for cached Batch Materials only after this passes |
| A11 | Unit tests | L | Covers: `''` cases (no Shader Info; no linked set-reading output; all ungrouped). Determinism (two sessions, either scene order). Bit shift changes the key; default-only does not. Flips in both directions. Swapping two instances' sets. Structural paths: same-named groups, repeated instances, nesting. Traversal: deeply nested and repeated groups without Shader Info are not walked and never raise; a group that contains itself (built from fake trees) ends the relevance pass, and raises in the walk only when it holds a Shader Info node. `stored_group_key` on both signature formats, on `''` and on a lookalike. `extension_signature` returns `''` with no hook and raises on a non-string. `extension_recache` returns `False` with no hook |
| A11b | **Key-to-shader consistency (requirement 3)**, for every material in the suites | L, W | Every Shader Info instance emitted into a written shader has an entry (none missing), and its value equals both the oracle's and the decoded constants. An entry with no emitted instance is allowed only for the documented conservative case (linked, not reachable from the Material Output, F3A-9), and it must produce no constants |
| A12 | Complete suites, Linux, Blender 4.4.0 and 4.5.17 | L | 0 Fuzion failures. Everything that passed on `main` still passes |
| A13 | Complete suite, Windows, Goo Engine 4.4.3, `FuzionSDK-f3a` against `FuzionSDK-si-2b`, D21 (`--cmft-opencl-off`) | W | 0 Fuzion failures, 0 unexpected stock failures. D21 checks pass |
| A14 | Preservation | L, W | The original ArmorySDK, `FuzionSDK-si-2b` and every earlier SDK folder have the same fingerprints before and after. Accepted result folders and archives unchanged |
| A15 | Performance (INFO): hook cost per export (time inside `material_signature` and `material_recache` calls, reported separately) and total export time, both median of 5, new SDK against `FuzionSDK-si-2b`, on `infogroups` (batch off and on) and one Goo-free scene | L, W | Recorded. Total export time above 1.10 times is flagged for review. This threshold is F3-A's own; D29's proposed thresholds remain unapproved |

**Frame time:** no runtime measurement is planned, on two conditions:
- A9 shows the fresh shader text unchanged;
- A2, A4 and A5 show incremental output equal to fresh output.

### 6.4 Manual Krom viewing

Not required for the byte-identical cases, provided the automated
runtime checks in A12 and A13 pass (F3A-4). The optional live-patch
observation stays deferred.

## 7. Implementation boundaries (for the later, separately authorised step)

### 7.1 Files and functions

| File | Change |
|---|---|
| `sdk/patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch` (new) | `node_meta.extension_signature` and `extension_recache`, and their hook table entries. One line each in `ArmoryExporter.get_signature` and `mat_batch.get_signature`. The two-line recheck before `mat_batch.build` |
| `engine/fuzion_armory/nodes/shader_info.py` | `SET_OUTPUTS`, `info_groups`, `group_entries`, `group_signature`, `stored_group_key` and `group_recache`. The parser uses `SET_OUTPUTS` |
| `engine/fuzion_armory/hooks.py` | Register `material_signature` and `material_recache` |
| `engine/fuzion_armory/groups.py` | No change expected |

### 7.2 Tests

| File | Change |
|---|---|
| `tools/baseline/fuzion_baseline.py` | `f3_cache_check` (A1–A7, A10a–A10c, A11b), in the style of `toon_cache_check`. The clean-start controls (A3, A10b-ctl). The B-1 fixture and the batch, nested, repeated, linked-group and deeply nested Goo-free fixtures. The test-side oracle and constant decoder. The signature dump (A8). The flag wrapper (A5). The timing wrapper (A15) |
| `tools/tests/run_tests.py` | Expectations and checks, the A8 comparison against the previous SDK's dump, A15 recording |
| `tools/tests/unit_tests.py` | A11 |
| `tools/investigations/f3_group_cache.py` | Not changed. It stays the record of the reproduction |

### 7.3 Documents (at implementation)

- the F3 rows and the per-node light-group rows of
  `COMPATIBILITY_MATRIX.md`;
- `M2_STATUS.md`;
- `SHADER_INFO_PLAN.md` §14;
- `D29_DESIGN.md` §4 (F3-A chosen; F3-B and F3-C not pursued);
- `PROVENANCE.md`;
- `sdk/README.md`;
- a Windows procedure.

### 7.4 Risks

| Risk | Mitigation |
|---|---|
| The key and the generator diverge later (a new set-reading output, M3) | One `SET_OUTPUTS` constant shared by both. A11b's key-to-shader consistency check and A2's oracle |
| The hook raises and every export fails, Goo-free ones included | Materials without a Shader Info node never call `node_sets`, and groups without one are never walked (§2.2). Unit tests and A8's deeply nested Goo-free material cover this |
| A batch-mode problem unrelated to F3 (lit-node materials may never have been exported with Batch Materials on) | A10 reports it. If such a problem blocks A10a, it comes back to you, because F3A-3 made A10a mandatory |
| The stored-key parse (batch recheck) | The key is always last in both formats (0018) and a unit test asserts it. A lookalike can only add a rewrite |
| The recheck does not correct B-2 in practice | A10b and A10b-ctl measure it. A failure comes back for review (F3A-8); F4 is not created in advance |
| Windows differs from Linux with Goo's real nodes | A1, A10a and A10b stop for review if the baseline does not reproduce |

### 7.5 Rollback

1. Revert the implementation commits: the patch file, the hook
   registrations and the tests.
2. The series is then 0001–0016 again. An SDK rebuilt from it is
   expected to match `FuzionSDK-si-2b`'s patched files.
3. Existing SDK folders are never modified.

In projects, grouped materials' stored signatures differ once more and
their shaders are rewritten once. Clean remains the user-side
workaround, once A1 and A10c have verified it.

### 7.6 Essential for F3, and later work

**Essential:**
- the hook and its two signature call sites;
- the effective key;
- the batch recheck (F3A-8);
- A1–A15;
- the documents;
- Linux and Windows validation.

**Later, not in F3-A:**
- Self Shadows joining `SET_OUTPUTS` (gate 2c);
- M3's baked inputs, if any;
- the live-patch reload test;
- light-mode signatures;
- D29, C25 and C26.

## 8. Decisions

### 8.1 Decisions (18 December 2026)

| ID | Decision |
|---|---|
| F3A-1 | Approved: the effective per-material key. It shares `node_sets` with the generator, uses deterministic serialisation and the full SHA-256, and contributes `''` for unaffected materials |
| F3A-2 | Approved: patch 0018. 0017 stays reserved for D29(b1). No dependency on D29, C25 or C26 |
| F3A-3 | Approved with conditions: the contribution goes into both signature paths, and A10a (B-1) is mandatory. B-2 is resolved by F3A-8. The design-level conditions are satisfied, subject to implementation and validation |
| F3A-4 | Approved: no manual Krom viewing for the byte-identical cases if the automated runtime checks pass. The live-patch observation is deferred |
| F3A-5 | Approved: the emulated live patch is export-side validation only. The running game's reload stays explicitly untested |
| F3A-6 | Approved: `C:\Fuzion\FuzionSDK-f3a`, compared with `C:\Fuzion\FuzionSDK-si-2b`. Naming and comparison only; no build is authorised |
| F3A-7 | Approved with conditions: F3 closes only after the applicable criteria pass, the remaining limitations are dispositioned and you accept the results. Gate 2c then becomes eligible for separate authorisation. The design-level conditions are satisfied; F3 stays open until then |
| F3A-8 | **Approved, option (iii):** the extension-scoped `material_recache` recheck before `mat_batch.build`, beside the existing `material_signature` hook. It clears a flag only where the extension's contribution changed, and preserves unaffected signatures and caching. Patch 0018; 0017 stays reserved. B-1 and B-2 are both in F3-A's scope. F4 is not created; if B-2 cannot be corrected within this architecture, the finding returns for review |
| F3A-9 | **Approved:** conservative invalidation for linked Shader Info instances not reachable from the Material Output. An occasional rewrite with identical content is accepted. A6 keeps its regression case |
| F3A-10 | **Approved with conditions, option (a)** (18 December 2026, after §11): a narrowly scoped test-harness change for C27's duplicate vertex shaders, in A4 and A6 only. C27 is not patched; the production implementation is not changed to compensate. Conditions: the strict comparison keeps running and stays visible, never reported as identity for a C27 difference; the three C27 kinds defined precisely, each with an example; the adjustment limited to the `vertex_shader` reference fields C27 changes; A6 admits only demonstrated new duplicates, and two repeated no-edit exports check stability; mandatory negative and positive tests; A9 and every other criterion unchanged; C27 and C28 tracked separately; A15 keeps the 1.198 with its workload. Implemented in §12 |

### 8.2 Implementation requirements (R3)

These do not need another design proposal. They are carried into the
implementation and its tests:

| # | Requirement | Where |
|---|---|---|
| 1 | Isolate B-1 and B-2. A10b's state must be correct before the cache-changing edit, with no shared batch signatures. A10b-ctl (key on, recheck off) shows whether the recheck itself prevents the cached failure. Clean is verified in its own run (A10c) before it is called a verified workaround | A10b, A10b-ctl, A10c |
| 2 | No avoidable export failure from nesting. No fixed depth limit; groups without Shader Info are never walked; deterministic structural paths; no silent truncation of relevant inputs | §2.2, §2.3, A8, A11 |
| 3 | A11b distinguishes emitted instances (each checked against the oracle, none missing from the key) from conservative entries (allowed only when they emit nothing) | A11b |
| 4 | A4 and A9 keep strict inventory and byte comparisons. An unexpected object-dimension difference is reported for investigation, not attributed to C26 or exempted | §4.3, A4, A9 |
| 5 | Keep the independent oracle, fresh-export comparisons, clean-start controls and the three separate measurements. 21 of 21 correct is the pass condition; the 18-and-3 split is an optimisation target | §6.1, A2, A3 |
| 6 | Five B-2 options, not four. Results of tests not yet run are stated as conditions | Throughout |

## 9. Sources read for this note

**Stock Armory 26.02** (`armory/blender/arm/`):
- `exporter.py`: 126–135, 2220–2245, 2247–2366, 2610 onward;
- `material/mat_batch.py`: 17, 31–63, 105–142;
- `material/make_shader.py`: 49–58, 120–175;
- `material/make.py`: 36–100;
- `material/cycles.py`: 807–815;
- `make.py`: 182–300, 500, 639–660, 1016–1060;
- `live_patch.py`: 60–105, 128–180, 336–370;
- `handlers.py`: 28–75;
- `props.py`: 294, 298, 566;
- `props_ui.py`: 342.

**Fuzion:**
- `engine/fuzion_armory/nodes/shader_info.py` (62, 90–186);
- `engine/fuzion_armory/groups.py` (1–76, 123–221, 248–285);
- `engine/fuzion_armory/hooks.py` (53–80, 208–214);
- `engine/fuzion_armory/litnodes.py` (15–95);
- `sdk/patches/0007-*.patch`, `0013-*.patch` and `0015-*.patch`;
- `sdk/BASE.json`;
- `tools/sdk/make_fuzion_sdk.py` (184);
- `tools/investigations/f3_group_cache.py`;
- `tools/baseline/fuzion_baseline.py` (738, 2342);
- `tools/tests/run_tests.py` (168–185, 1323–1336, 1423).

**Evidence:**
- `docs/phase3/test-results/h11-s2b-windows/inc-f3` and `inc-sweep`: 32
  `result.json` records, read only.

**Documents:**
- `H11_RESULTS.md` §11, §13.6, §14.4, §14.7;
- `D29_DESIGN.md` §3, §4;
- `COMPATIBILITY_MATRIX.md`: the F3 row and the per-node light-group row;
- `SHADER_INFO_PLAN.md` §14.

## 10. Implementation readiness

- **Design:** complete. Every decision is resolved (§8.1), and the
  implementation requirements are recorded (§8.2).
- **Technical blockers found:** none. Three questions can only be
  settled by validation, and each has a stop or review rule:
  - whether B-2 reproduces on `FuzionSDK-si-2b` and the recheck corrects
    it (A10b, A10b-ctl);
  - whether lit-node materials export with Batch Materials on at all
    (A10a, §7.4);
  - the measured rewrite counts against the 18-and-3 target (A2).
- **Proposed sequence, once authorised:**
  1. SDK patch 0018 and the engine hooks, in one commit.
  2. The tests (A1–A15), in a second commit.
  3. The Linux suites on Blender 4.4.0 and 4.5.17, their results, the
     documents and the Windows procedure for `FuzionSDK-f3a`, in a third
     commit.
  4. Your Windows run, then review.
- **Unchanged until then:**
  - F3 open, and gate 2c blocked;
  - H11 and C25 open, and C26 tracked separately;
  - patch 0017 reserved for D29(b1).

*(19 December 2026: the sequence is complete, F3 is closed and gate 2c is
eligible for separate authorisation, §15. This section is the R3 design
text and is kept as written.)*

## 11. As built and Linux results (18 December 2026)

Implemented as authorised on 18 December 2026, on the branch
`claude/f3a-implementation` from `main` at `b3ab454`, uncommitted at
that time.
Validated on Linux only. Every figure below is *measured* unless marked
otherwise.

### 11.1 What was built

**SDK patch 0018** (`sdk/patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch`;
3 files, +35/−1). As §2.1, with no other exporter change:
- `node_meta.py`: `extension_signature` and `extension_recache`, and both
  hooks in the hook table.
- `exporter.py`: `extension_signature(mat)` appended last to
  `get_signature`; in `export_materials`, inside
  `if wrd.arm_batch_materials:` and before `mat_batch.build`, the recheck
  loop that clears `arm_cached` where `extension_recache` answers True.
- `mat_batch.py`: `extension_signature(mat)` appended last to
  `get_signature`.
- Without the extension, or where it returns `''`, both signatures are
  stock's (A8, A9). Patch 0017 is not in the series: the SDK is 0001–0016
  plus 0018 (`sdk.fuzion_built_from_these_patches`: 17 patches).

**Engine** (`engine/fuzion_armory/nodes/shader_info.py`, `hooks.py`). As
§2.2, with these differences from the sketch:
- **The walk uses an explicit stack**, not recursion, so neither a depth
  limit nor Python's recursion limit applies.
- **The relevance pass** (`relevant_groups`) runs once per export and is
  cached on the export's key, as `groups.current()` is. It is in memory
  only.
- **`reads_sets(node)`** decides whether an instance counts: an output in
  `SET_OUTPUTS` is linked, reachable or not (F3A-9).
- **`stored_group_key`** accepts only the prefix followed by 64
  lower-case hex digits in the last 74 characters (`KEY_LENGTH`).
- **The parser** now writes the light loop under
  `if name in SET_OUTPUTS`, so the key and the generator share one
  definition. For every output that reaches that line the condition was
  already true, and A9 shows the generated text unchanged.
- `hooks.register` adds `material_signature` → `group_signature` and
  `material_recache` → `group_recache`.

**Tests:**
- `tools/baseline/f3_checks.py` (new): twelve export-only phases, each
  with its own project and build folders for the sub-runs, the
  independent oracle (it imports neither `groups.py` nor
  `shader_info.py`), constant decoding, the three measurements, the
  fixtures and the controls.
- `tools/baseline/fuzion_baseline.py`: the F3 phases; in every phase, the
  stored signatures (A8) and the key-to-shader record (A11b).
- `tools/tests/run_tests.py`: `check_f3` (A1–A11b, A15, the C27 record).
- `tools/tests/unit_tests.py`: class `F3Key`, 14 tests (A11).

| Phase | Criteria | Fixture |
|---|---|---|
| `f3_cache` | A1 (previous SDK), A2, A6, A7 | `infogroups`, 21 grouped materials; A6 adds `F3_Unreached_Mat`, `F3_AmbientOnly_Mat`, `F3_Unrelated_Mat` |
| `f3_control` | A3 | the same, hooks unregistered before the first export, new project |
| `f3_changes_json`, `f3_changes_binary` | A4 | 24 Shader Info materials (21 plus nested, repeated, and a local group beside a linked group of the same name), a deep Goo-free material, a second scene; JSON and binary scene data |
| `f3_live` | A5 | `infogroups` and a second scene; `export_scene` called directly |
| `f3_batch_fresh` | A10a | two materials, one layout, different groups |
| `f3_batch_cached`, `f3_batch_control`, `f3_batch_clean` | A10b, A10b-ctl, A10c | `infogroups` with Batch Materials, layouts made distinct (fixture isolation only) |
| `f3_nested` | A8 (deep Goo-free), C27 record | Goo-free: 72 levels of nested groups, 12 repeated instances |
| `f3_perf_groups`, `f3_perf_goofree` | A15 | `infogroups`, batch off and on; a Goo-free identity scene |

### 11.2 Linux results by criterion

Both full suites ran on `FuzionSDK-f3a` (0001–0016 + 0018, built here)
against `FuzionSDK-si-2b`, with `--cmft-opencl-off`, on Blender 4.4.0 and
4.5.17. The F3 results were the same on both, apart from A8's count and
A15's times.

| Suite | Passed | Failed | Skipped | XFAIL | INFO | Fuzion failures | Stock failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| Blender 4.4.0 | 4,223 | 37 | 152 | 73 | 34 | 37 | 0 |
| Blender 4.5.17 | 4,220 | 37 | 155 | 73 | 34 | 37 | 0 |

The 37 failures in each are 36 `f3.a4.<format>.<step>.identical_to_fresh`
(18 steps in each format) and `f3.a6.again_cached.no_shader_rewrite`, all
explained by C27 (§11.3). No other check failed.

| ID | Result (both versions unless stated) |
|---|---|
| A1 | `FuzionSDK-si-2b`, flags forced: `shift_cached` **18 of 21 stale** (the reproduction); `fresh` and `again_cached` 21 of 21; after `arm.make.clean()` 21 of 21. Clean verified as a workaround without batching, on Linux |
| A2 | **21 of 21 correct in every step** (`fresh`, `again_cached`, `shift_cached`, `shift_cleared`, `unshift_cached`, `reshift_cached`, `clean`), by oracle and by fresh export. Optimisation target **met as measured**: `again_cached` wrote no fragment shader; `shift_cached` and `unshift_cached` wrote and changed exactly the 18 named-group fragment shaders, not the 3 default-only ones; `shift_cleared` wrote all 21. Strict equality with the fresh export is not an A2 condition; it was recorded (INFO) and differs only by C27 |
| A3 | Hooks unregistered before the first export, new project: **18 of 21 stale**, as A1; no stored signature holds `\|fzgroups:` in the main export or any step; after Clean 21 of 21 |
| A4 | 2 formats × 19 steps (`fresh`, `again_cached`, 17 changes). **Correct by oracle and equal to fresh constants: 24 of 24 in all 38.** Expected scene file (`LitS2R.json`, `LitS2R.arm`) present and non-empty in all; no object-dimension difference; every edit changed the fixture's expected sets as designed. **Strict inventory comparison: fails in 36 of 36 incremental steps** (C27, §11.3). With shader file names resolved to their text, all 36 are equal and every difference is classified as C27; non-shader files are equal. `FuzionSDK-si-2b` recorded: 17–22 of 24 stale in each change step (cumulative: a stale material stays stale) |
| A5 | Three live-patch edits: 21 of 21 correct; within what live patching rewrites (the current scene and its materials, 46 files), equal to fresh byte for byte; no dimension difference. **Retained-cache behaviour exercised** in all three: flag set at entry and at the signature check for 18 of 18, 12 of 12 and 15 of 15 materials whose sets changed. `FuzionSDK-si-2b` recorded: 18 stale in each. Export side only (F3A-5) |
| A6 | Order-keeping rename, a light edit with no input change, an unrelated material edit: **no material shader written** except the edited material's (render-path `compositor_pass` shaders are written on every export by stock Armory, and reported). Conservative case: `F3_Unreached_Mat` key non-empty, rewritten after the shift with identical content (F3A-9). Control `F3_AmbientOnly_Mat`: key `''`, not written. **`again_cached` fails:** two vertex shaders written, each new and identical in text to another material's (C27) |
| A7 | The three measurements present in all 72 sub-run steps |
| A8 | 820 signatures (4.4.0) / 821 (4.5.17) in 147 phases: 644 / 645 equal to `FuzionSDK-si-2b`'s, 176 equal plus `\|fzgroups:` and 64 hex digits. Deep Goo-free material (72 levels, 12 repeats): exported, key `''`, 0.047 ms, no group walked |
| A9 | `regression.previous_fuzion_identical.*`: **147 of 147 pass**, strict inventory and bytes, no new allowance (`materials`: 352 files identical) |
| A10a | This SDK: two mesh fragment shaders, both correct. `FuzionSDK-si-2b`: the predicted sharing appeared (`F3_BatchB_Mat` used `F3_BatchA_Mat`'s data and constants). SDK-to-SDK differences limited to the explicit list (`F3_BatchB_Mat`'s data and fragment shader, and its reference in `F3Batch.json`), explained by decoded constants; 52 other files byte-identical |
| A10b | Pre-edit 21 of 21 correct and no shared batch signature, on both SDKs. `FuzionSDK-si-2b`: **18 of 21 stale** (B-2 reproduced). This SDK: `shift_cached` 21 of 21; live edit 21 of 21, flag set at entry for 18 and at the check for 0 (the recheck runs between the two) |
| A10b-ctl | Key registered, recheck unregistered, new project: **18 of 21 stale**; after the live edit 18 stale. The recheck itself, not the key alone, prevents the cached failure |
| A10c | `FuzionSDK-si-2b` 18 of 21 stale, then Clean: 21 of 21. **Clean verified as a workaround for cached Batch Materials, on Linux.** This SDK 21 of 21 throughout |
| A11 | Unit suite, 272 tests (258 earlier + 14 `F3Key`): in each suite 271 pass and `C18Blender` skips, because it needs Blender; run separately with each Blender version, it passes |
| A11b | Main exports: 397 Shader Info materials in 157 phases, every emitted instance in the key with the oracle's and the decoded constants' value; ungrouped materials keep `''`. Sub-runs: 1,556 records in 72 steps consistent; the 54 stale records are in the controls (hooks off), each differing from an oracle-equal entry |
| A12 | 0 Fuzion failures **not met**: 37 in each suite, all C27. Everything that passed on `main` still passes |
| A14 | Linux: the original SDK, all 11 earlier SDK copies (including `FuzionSDK-si-2b`) and the stock copy, and `docs/phase2/test-results` and `docs/phase3/test-results`, have the same paths, sizes, modification times and SHA-256 before and after (14 of 14 trees). `git status` shows no change under either archive |
| A15 | §11.5 |

### 11.3 C27: candidate stock defect (blocks strict A4 and A6)

**What:** in a cached export, Armory fails to merge a vertex shader with
an identical earlier one, so it writes an extra copy under the later
material's name and points that material's shader data at it.

**Mechanism** (*code*, stock 26.02):
- `make_mesh.py` 94 and `make_depth.py` 200 call `assets.vs_equal`,
  which calls `shader_equal` (`assets.py` 192–205), which calls
  `Shader.is_equal` (`shader.py` 367–373).
- `is_equal` fills the vertex inputs (`vstruct_to_vsin`) of the new
  shader only. A stored shader's inputs are filled only by `Shader.get()`
  (`shader.py` 397), which `make_shader.write_shader` calls only when it
  writes the file (`make_shader.py` 162–164).
- In a cached export the first material's vertex shader is not written,
  so its inputs stay empty and no later identical shader matches it. In a
  fresh export it is written, so the later ones merge.

**Measured:**
- On **stock Armory 26.02**, in a Goo-free scene with no Fuzion node
  (`f3_nested`, `F3_Plain_Mat` and `F3_Plain2_Mat`): the cached export
  writes `F3_Plain2_Mat_mesh.vert.glsl` and `_shadowmap.vert.glsl` and
  changes both materials' data files. The same on `FuzionSDK-si-2b` and
  on this SDK (`f3.c27.*`, INFO).
- In every failing A4 step and in A6: with shader names resolved to their
  text the export equals the fresh one, and each difference is one of
  three kinds: a vertex shader identical to one in the fresh export under
  another name; shader data equal once names are resolved; a duplicate
  left from an earlier cached export that nothing references.
- `FuzionSDK-si-2b` does the same: besides the Goo-free record, its
  `again_cached` step of `f3_cache` writes the same two duplicates
  (`S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl` and
  `_shadowmap.vert.glsl`) as this SDK's. It does not depend on light
  groups, the key or the recheck.

**Effect:** extra vertex-shader files and different shader names in data
files. The game gets the same shader texts and constants (A4 `.correct`
and the resolved comparison); each duplicate is one more file for the
build to compile (*code*). Fresh exports, so
every acceptance run before F3-A, are not affected; F3-A's A4 and A6 are
the first criteria to compare cached exports with fresh ones byte for
byte.

**Decision F3A-10: how A4 and A6 treat C27.** *(Decided 18 December
2026: option (a), with conditions; implemented and rerun in §12. The
options as presented:)*

| Option | What | Effect |
|---|---|---|
| **(a) Recommended** | A narrower, evidence-backed comparison, in the manner of H10: the strict comparison still runs and is kept as an INFO record; A4 passes only if, with `.glsl` names resolved to their text, the inventories are equal, and **every** strict difference is classified as one of the three C27 kinds above, with all other files byte-identical; anything unclassified fails. A6's `again_cached` admits only new vertex shaders whose text is identical to another material's in the same export. C27 is recorded as a candidate stock defect, with the Goo-free stock record as evidence | F3 can close on its own criteria. No threshold is widened for fragment shaders, constants, scene files or non-shader files. Needs a small harness change, its negative tests, and a Linux rerun before Windows |
| (b) | Keep A4 and A6 strict | F3 cannot close while C27 exists |
| (c) | Patch C27 in the SDK (fill stored vertex inputs before comparing) | An exporter change unrelated to F3-A, outside the authorised scope; changes stock cached-export behaviour for every project |

### 11.4 Batch Materials finding (candidate stock defect C28)

**What:** stock `mat_batch.traverse_tree` (`mat_batch.py` 22–29) records
only each node's type and which inputs are linked. It does not record
which output socket is linked, node properties (for example a Math
node's operation, or a Shader Info node's own settings), or the contents
of node groups (line 16: `# TODO: handle groups`). Unlinked values are
handled separately, as uniforms (`mark_uniforms`, 81–104).

**Measured:**
- On `FuzionSDK-si-2b` all 21 `infogroups` materials share one batch
  signature: one shader data file for 21 materials (36 `.glsl` files).
- On this SDK the key separates them by their sets: six shader data
  files (41 `.glsl`). The Diffuse, Half-lambert and Cast materials of
  each case column still share one, because they differ only in the
  linked Shader Info output, which `traverse_tree` does not record.

**Inferred, not measured:** materials sharing a batch signature are
built from the first one (`mat_batch.build`, 129–140), so with Batch
Materials on, those materials would show the first one's output. No
image or decoded output was compared.

**Scope:** stock, independent of light groups. F3-A's own fixtures avoid
it by giving each material a distinct layout (`chain_layouts`, fixture
isolation only, as requirement 1 allows). F3-A neither causes nor fixes
it. **Not fixed; no fix proposed.** It would need a broader change to
stock batching, outside F3-A.

**Related F3-A limitation:** paths contain node names, so two materials
identical but for their Shader Info nodes' names get different keys and,
with Batch Materials on, separate shaders. Conservative: an extra shader,
never wrong constants.

### 11.5 Performance (A15, INFO)

Median of 5 export times, this SDK against `FuzionSDK-si-2b`; hook time
measured inside the hook calls.

| Run | Scene, mode | Ratio | Hook cost (this SDK) |
|---|---|---:|---|
| 4.4.0 full suite | groups, batch off | 1.090 | signature 1.98 ms, 21 calls |
| | groups, batch on | **1.198, flagged (above 1.10)** | recache 1.23 ms, 21 calls; signature 2.22 ms, 42 calls |
| | Goo-free | 0.776 | 0.07 ms, 2 calls |
| 4.5.17 full suite | groups, batch off | 1.006 | 1.94 ms |
| | groups, batch on | 1.091 | 1.21 ms + 2.11 ms |
| | Goo-free | 0.778 | 0.09 ms |
| 4.4.0 quiet rerun | groups, batch off | 0.998 | 1.87 ms |
| | groups, batch on | 0.910 | 0.99 ms + 1.74 ms |
| | Goo-free | 0.860 | 0.06 ms |
| 4.5.17 quiet rerun | groups, batch off | 0.954 | 1.90 ms |
| | groups, batch on | 0.923 | 0.99 ms + 1.62 ms |
| | Goo-free | 0.771 | 0.07 ms |

- **Hook cost** is 1.6–3.5 ms per export of 21 grouped materials (about
  1–2 % of a 0.2 s export) and under 0.1 ms for the Goo-free scene.
- **The flagged 1.198** was measured while both full suites ran at once
  on four cores. Its run spreads overlapped (this SDK 0.222–0.251 s,
  previous 0.191–0.245 s). The quiet reruns, one suite at a time, gave
  0.910 and 0.923. Per A15 it is reported for review, not hidden.
- **With Batch Materials on this SDK generates more shaders** (6 shader
  data files against 1) because the key separates materials whose
  constants differ. That is correct output and costs generation time; it
  did not show above noise here.
- **Ratios below 1** (Goo-free 0.77–0.86) cannot come from the hooks,
  which only add work. They show the size of run-to-run and ordering
  effects at this scale, and are not a speed-up.
- The quiet rerun ran only the two performance phases. Five checks whose
  phases were not in it failed closed (`f3.a10b.previous`,
  `f3.a10b_ctl.previous`, `f3.a10c.previous`, `f3.a7.measurements`,
  `f3.a11b.subruns`, each "not run" or empty); that run is not a suite
  result.

### 11.6 Remaining limitations and status

- **C27** (decision F3A-10) blocks A4 and A6 as written, and so A12.
  *(Resolved in the harness by F3A-10 option (a): §12.)*
- **C28** is a stock Batch Materials limitation outside F3-A.
- **Conservative invalidation** (F3A-9) measured as designed.
- **Node-name keys** in Batch Materials: extra shaders, never wrong ones.
- **Live patching:** export side only (F3A-5). The running game's reload
  is untested.
- **Windows:** A1–A15 on Goo Engine 4.4.3 are not run. Goo's real nodes,
  its light-group sync and C25's handler are only there.
- **Unchanged:** F3 open; gate 2c blocked; H11 and C25 open; C26 tracked
  separately; patch 0017 reserved for D29(b1); the GPL provenance review
  remains a release blocker and now includes patch 0018 and the key code.

## 12. Decision F3A-10: C27 in A4 and A6 (18 December 2026)

**Decision:** F3A-10 was approved on 18 December 2026 with conditions,
option (a): a narrowly scoped test-harness change for C27's duplicate
vertex shaders, applied to A4 and A6 only. C27 is not patched; patch 0018
and the engine are not changed to compensate for it. §11 records the
run before this decision and is kept as it was. §13 corrects A4's and
A6's checks after your review of this decision; where its description of
those checks differs from §12.1, §12.3 or §12.4, §13 applies.

### 12.1 What changed (test harness only)

- **New `tools/baseline/c27_compare.py`.** Compares a cached export's
  `compiled/Assets` and `compiled/Shaders` with the fresh export's, the
  same scope as A4's strict comparison, and keeps four results apart:
  - **raw:** the byte-for-byte comparison, names and bytes. It reports
    "byte-identical" only when every file is; a recognised C27
    difference is never reported as raw identity;
  - **recognised:** each raw difference shown to be one of the three
    C27 kinds (§12.2), with its evidence;
  - **shader content:** every reference of every shader data file (each
    material's shader data, pass and context, every stage) resolves in
    both exports, and the cached and fresh files it names have the same
    bytes;
  - **unexpected:** every other difference, every empty file and every
    unresolved reference.
- **`tools/baseline/f3_checks.py`:** each cached step with a fresh
  export runs the comparison (with the files the step wrote and the
  export before it, for C27-C). `again_cached` in A6's sub-run of
  `f3_cache`, in `f3_changes_json`, `f3_changes_binary` and `f3_nested`,
  and `shift_cleared` in `f3_cache`, also run the negative controls on
  the real pair (§12.3). A6's
  sub-run adds two more no-edit cached exports, `again_cached_2` and
  `again_cached_3` (requirement 3).
- **`tools/tests/run_tests.py`:**
  - **A4:** `identical_to_fresh` is replaced by four records per cached
    step:
    `raw_byte_identity` (INFO, the strict result), `c27_recognised`
    (INFO, the kinds and an example of each), and two checks,
    `shader_content` and `no_unexpected_difference`.
  - **A6:** in `again_cached` only, a written file passes if it is a new
    `.vert.glsl` file the step's comparison recognised as C27-A and the
    comparison found nothing unexpected. The repeated exports and every
    other A6 step keep no allowance. New: `f3.a6.c27_stability` (the
    duplicates must neither grow nor be written again; otherwise "STOP
    FOR REVIEW") and `f3.a6.c27_repeat_writes` (INFO).
  - **New `check_f3_c27`:** the C27 evidence (INFO) on stock Armory,
    `FuzionSDK-si-2b` and this SDK; the negative controls
    (`f3.c27.controls.*`, `f3.c27.controls.coverage`); and
    `f3.c27.previous_stale_detected`, which requires every stale step on
    `FuzionSDK-si-2b` to be rejected, with unexpected fragment-shader
    differences.
  - **Unchanged:** A1–A3, A5, A7–A11b keep their criteria. A5 still
    requires strict equality with the fresh export within what live
    patching rewrites. A9 (`regression.previous_fuzion_identical.*`)
    still requires strict inventory and bytes, with no new allowance.
    A2 and A10 still record the strict comparison as INFO.
- **`tools/tests/unit_tests.py`:** new class `C27Compare`, 8 tests on
  synthetic exports in JSON and ArmPack (§12.3).
- **Production code unchanged:** patch 0018, `hooks.py` and
  `shader_info.py` have the same SHA-256 as before this decision
  (§12.5).

### 12.2 The three C27 kinds

Each kind requires all of its conditions. Anything else is unexpected and
fails: a fragment, geometry or tessellation shader that differs; scene
data or any other asset; any other shader-data field; an empty file; a
file missing from the cached export.

| Kind | Conditions | Example from the Linux results (both versions) |
|---|---|---|
| **C27-A** unmerged duplicate vertex shader | A `Shaders/<M>_<C>.vert.glsl` file only in the cached export; context `<C>` of `<M>_data` names it (it is that material's own shader for that context); at every position the cached export names it, the fresh export names one other file, which is in both exports with the same bytes, and whose bytes equal the duplicate's | `f3_cache`, `again_cached`: `S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl`, byte for byte `S2R_GrpDefaultCast_Mat_mesh.vert.glsl` (SHA-256 `7fe872fe…`), owner `S2R_GrpDefaultDiffuse_Mat_data.json` context `mesh`, named at 20 positions. Binary: `f3_changes_binary`, `F3_Linked_Mat_shadowmap.vert.glsl` = `F3_Deep_Mat_shadowmap.vert.glsl` |
| **C27-B** redirected vertex-shader reference | A `Shaders/*_data.(json\|arm)` file in both exports whose bytes differ only in `vertex_shader` values, each naming a C27-A duplicate in the cached export and its original in the fresh one; with those values replaced by the fresh ones, the file's bytes equal the fresh file's exactly. No other field is compared through resolved content | `S2R_GrpDefaultDiffuse_Mat_data.json`: `vertex_shader` `S2R_GrpDefaultDiffuse_Mat_mesh.vert` (cached) / `S2R_GrpDefaultCast_Mat_mesh.vert` (fresh), and the same for `shadowmap`; binary: `F3_Linked_Mat_data.arm`, `F3_Linked_Mat_shadowmap.vert` / `F3_Deep_Mat_shadowmap.vert` |
| **C27-C** orphaned duplicate | A `Shaders/<M>_<C>.vert.glsl` file only in the cached export, named by no shader data, not written by this export, present with the same bytes in the export before it; `<M>_data` has a context `<C>`, and the fresh export's vertex shader for it has the same bytes | `f3_cache`, `shift_cleared`: `S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl` left by `again_cached`; nothing names it after the shift rewrote the materials |

**C27 on stock Armory, Goo-free:** `f3_nested`, no Fuzion node, stock
Armory 26.02: `again_cached` gives C27-A 2 (`F3_Plain2_Mat_mesh.vert.glsl`
= `F3_Deep_Mat_mesh.vert.glsl`, and the `shadowmap` pair) and C27-B 2;
`again_cleared` gives C27-C 2. The same on `FuzionSDK-si-2b` and this SDK.
On `FuzionSDK-si-2b` the light-group scene's `again_cached` gives the same
two C27-A files and 20 C27-B files as this SDK.

### 12.3 Positive and negative tests

**Unit tests** (`C27Compare`, 8 tests, synthetic exports in JSON and
ArmPack, including an ArmPack string longer than 31 bytes):
- **Positive:** identical exports (raw identical, nothing recognised);
  C27-A with two C27-B files, in JSON and ArmPack; C27-C with all of its
  conditions.
- **C27-C rejected** without a record of the export before, without the
  list of written files, when this export wrote the file, when the
  export before had other bytes, and when the bytes differ from the
  context's fresh vertex shader.
- **Negative, each rejected (both formats):** a duplicate that differs
  by one byte; a fragment shader changed; a stale light-group constant
  (`ivec4(3,` to `ivec4(1,`); an unresolved reference; a reference to an
  existing shader with other content; a scene file changed; an extra
  fragment shader; an extra non-shader asset; shader metadata changed
  (`compare_mode`) in a C27-B file, in an untouched data file, and with
  no C27 duplicate anywhere; an expected file missing; an expected file
  empty (and an empty file present in both exports: the raw result stays
  identical and the comparison still rejects it); the original a
  duplicate stands for missing; a duplicate not named after the material
  and context that use it; a duplicate named after a material that does
  not use it; an unreferenced copy named after no material context.
- **Negative controls on a synthetic pair:** all 12 apply and are
  rejected; the unmutated pair is accepted.
- **Reporting:** a C27 pair is recorded as `NOT byte-identical` and
  passes the two checks; an identical pair is recorded as
  `byte-identical`; a rejected pair fails; a step with no comparison
  fails both checks.
- **A6:** the first cached export may write a recognised duplicate; a
  fragment shader written with it fails; the duplicate written again in a
  repeated export fails, with "no C27 allowance" and "STOP FOR REVIEW";
  growth across the repeated exports fails; a written file the
  comparison did not recognise fails; a duplicate that is not a new file
  fails.
- **Previous SDK:** a stale step rejected with an unexpected
  fragment-shader difference passes `previous_stale_detected`; a stale
  step the comparison accepted fails it.

**Negative controls on real exports** (`c27_compare.negative_controls`,
in every suite): each control mutates the cached export of a real pair
and must be rejected, and the unmutated pair must be accepted. Cases
(F3A-10 requirement 4):

| Case | Mutation |
|---|---|
| `duplicate_differs_by_one_byte` | The last byte of a C27-A or C27-C duplicate |
| `fragment_shader_changed` | The last byte of a fragment shader equal in both exports |
| `light_group_constant_stale` | The first `ivec4(` constant of a fragment shader, plus or minus 1 |
| `shader_reference_unresolved` | A redirected `vertex_shader` value pointed at a missing file |
| `reference_to_different_content` | A redirected value pointed at an existing vertex shader with other bytes |
| `scene_file_changed` | The last byte of a scene data file |
| `unexpected_file` | A new `Shaders/F3_Unexpected_mesh.frag.glsl` |
| `shader_metadata_changed` | One letter of `compare_mode` in a shader data file |
| `expected_file_missing` | A fragment shader removed |
| `expected_file_empty` | An asset emptied |
| `duplicate_not_attributable` | A C27-A duplicate renamed `F3_NotAMaterial_mesh.vert`, with its references |
| `unreferenced_copy_not_attributable` | A copy of a vertex shader named `F3_NotAMaterial_shadowmap.vert.glsl` |

They run in `again_cached` of `f3_cache` (A6's sub-run),
`f3_changes_json`, `f3_changes_binary` and `f3_nested`, and in
`shift_cleared` of `f3_cache` (C27-C), on this SDK, `FuzionSDK-si-2b`
and (Goo-free) stock Armory: 11 checks per suite. Not applicable where
there is nothing to mutate: at `shift_cleared` (no C27-B file, no C27-A
duplicate) the two reference cases and `duplicate_not_attributable`; in
the Goo-free scene `light_group_constant_stale`.
`f3.c27.controls.coverage` requires every case applied and rejected at
least once on this SDK.

**The comparison does not hide F3** (`f3.c27.previous_stale_detected`):
on `FuzionSDK-si-2b`, every cached step with stale materials in
`f3_cache` and both change phases (37 steps) must be rejected, each with
unexpected fragment-shader differences.

### 12.4 Linux rerun (18 December 2026)

Both complete suites ran **one after the other** (requirement 8), on
`FuzionSDK-f3a` (0001–0016 + 0018, the same SDK as §11) against
`FuzionSDK-si-2b`, with `--cmft-opencl-off`, into new work folders. The
original failing results (§11.2) are preserved separately and unchanged.
A focused run of the four C27 phases on Blender 4.4.0 came first (595
passed; its only 3 failures were A10b, A10b-ctl and A10c's
previous-SDK checks, whose phases that run did not include).

| Suite | Passed | Failed | Skipped | XFAIL | INFO | Fuzion failures | Stock failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| Blender 4.4.0, before F3A-10 (§11.2) | 4,223 | 37 | 152 | 73 | 34 | 37 | 0 |
| Blender 4.4.0, after | **4,320** | **0** | 152 | 73 | 111 | **0** | 0 |
| Blender 4.5.17, before F3A-10 (§11.2) | 4,220 | 37 | 155 | 73 | 34 | 37 | 0 |
| Blender 4.5.17, after | **4,317** | **0** | 155 | 73 | 111 | **0** | 0 |

**Reconciliation, each suite:** removed: the 36
`f3.a4.<format>.<step>.identical_to_fresh` failures and the 3
`f3.c27.<side>.goo_free_cached_export` INFO records. Added: for each of
the 36 cached A4 steps (18 per format), `raw_byte_identity` and
`c27_recognised` (INFO) and
`shader_content` and `no_unexpected_difference` (PASS), so 72 INFO and 72
PASS; A6 `again_cached_2` and `again_cached_3` (PASS),
`c27_stability` (PASS) and `c27_repeat_writes` (INFO); 7 C27 evidence
records (INFO); 11 control checks, `coverage` and
`previous_stale_detected` (PASS); 8 `C27Compare` unit tests (PASS).
Changed status: `f3.a6.again_cached.no_shader_rewrite`, FAIL to PASS.
No other check changed status.

**Raw and adjusted comparisons:**
- **A4,** 36 steps per suite (18 per format): the raw result is **NOT
  byte-identical in all 36**, and is recorded as such. In every step the
  differences are one C27-A duplicate (`F3_Linked_Mat_shadowmap.vert.glsl`)
  and 24 C27-B shader data files, nothing unexpected, all 102 shader
  references resolving to files with the same bytes. Correctness (24 of
  24 by oracle and equal to fresh constants), the scene file and the
  object dimensions pass as before.
- **A6,** `again_cached`: 2 material shader files written, both new
  C27-A duplicates (`F3_Unreached_Mat_shadowmap.vert.glsl`,
  `S2R_GrpDefaultCast_Mat_mesh.vert.glsl`); 0 fragment shaders written.
  `again_cached_2` and `again_cached_3`: no material shader file written.
- **Repeated no-edit cached exports** (requirement 3): the same two
  duplicates in all three exports, neither written again, none added
  (`c27_stability` PASS: stable). Files physically written per export:
  63, 61, 61; files whose content changed: 25, 0, 0. The 61 are stock
  Armory's rewrites on every export (the scene file, 31 mesh files, 26
  shader data files, `compiled.inc` and the two `compositor_pass`
  shaders); `FuzionSDK-si-2b` writes the same 63, 61, 61 with the same
  0 changes. The duplication does not grow.
- **A9** (`regression.previous_fuzion_identical.*`): **147 of 147 pass**,
  strict inventory and bytes, no allowance (the C27 comparison is not
  used there).
- **A5:** unchanged, strict: within what live patching rewrites, 46 files
  equal to the fresh export's in all three cases.

**Updated acceptance table** (Linux; both versions unless stated):

| ID | Result |
|---|---|
| A1 | PASS: `FuzionSDK-si-2b` `shift_cached` 18 of 21 stale; 21 of 21 after Clean |
| A2 | PASS: 21 of 21 correct in every step. Optimisation target met as measured (18 named-group fragment shaders written and changed in `shift_cached` and `unshift_cached`, the 3 default-only kept; none in `again_cached`). The strict comparison is recorded as INFO, as before, not a pass condition and with no C27 allowance |
| A3 | PASS: 18 of 21 stale with both hooks off; no stored key; 21 of 21 after Clean |
| A4 | **PASS (was FAIL):** 38 of 38 correct; raw NOT byte-identical in 36 of 36 cached steps (recorded); every difference a recognised C27 kind (C27-A 1, C27-B 24 per step); shader content equal; scene file and dimensions pass |
| A5 | PASS, strict, unchanged |
| A6 | **PASS (was FAIL):** `again_cached` writes only 2 recognised C27-A duplicates; the repeated exports, rename, light edit and unrelated edit write no material shader; stable; conservative case and control as before |
| A7 | PASS: the three measurements in all 74 sub-run steps (72 plus the two repeated exports) |
| A8 | PASS: 4.4.0, 820 signatures in 147 phases, 644 equal to `FuzionSDK-si-2b`'s and 176 equal plus the key; 4.5.17, 821 (645 and 176), as in §11; the deep Goo-free material exports, key `''` |
| A9 | PASS: 147 of 147, strict |
| A10a, A10b, A10b-ctl, A10c | PASS, unchanged (§11.2): B-1 and B-2 corrected; recheck control 18 stale; Clean verified with Batch Materials |
| A11 | PASS: 280 unit tests (272 + 8 `C27Compare`); 279 pass and `C18Blender` skips (needs Blender), as before |
| A11b | PASS: 397 Shader Info materials in 157 phases; 1,602 records in 74 sub-run steps |
| A12 | **PASS (was FAIL): 0 Fuzion failures in both suites** |
| A14 | PASS: §12.5 |
| A15 | INFO: §12.6 |
| C27 | 11 control checks, coverage and `previous_stale_detected` PASS (37 stale steps rejected); 7 evidence records (INFO) |

### 12.5 Production code and preservation

- **Unchanged since §11:** SHA-256 of
  `sdk/patches/0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch`
  `8f583846af03501a8b65928568fef644e4feebf3c78bc7531e589306b4d66203`,
  `engine/fuzion_armory/hooks.py`
  `39d70225d03f836a431c4f953a6e5753254f680191d3779543679cf37ac1f419`,
  `engine/fuzion_armory/nodes/shader_info.py`
  `8fadca381da4b3b0118ade732fe6b203e18dadcb148507c82038d47a8b368b28`.
  `sdk.fuzion_extension_current` and `sdk.fuzion_built_from_these_patches`
  pass: `FuzionSDK-f3a` holds that code and 17 patches.
- **Preservation (A14):** the original ArmorySDK (`armory_legacy-26.02`), the
  stock copy and the ten earlier Fuzion SDK copies (`FuzionSDK-si-2b`
  included), 12 trees, and the two accepted archive folders
  (`docs/phase2/test-results`, 19 files; `docs/phase3/test-results`,
  1,421 files) have the same paths, sizes, modification times and SHA-256
  after both suites as when F3-A's work began (fingerprints taken at
  01:03 and 05:19 UTC). In both suites `sdk.original_unchanged`,
  `sdk.previous_fuzion_intact_before_run`, `sdk.previous_fuzion_unchanged`,
  `sdk.fuzion_copy_intact_after_run` and `sdk.stock_copy_intact_after_run`
  pass. The first run's failing results (§11.2) are kept separately and
  unchanged (2,070 files; their SHA-256 manifest verifies). Nothing under
  either archive folder is modified in the working tree.

### 12.6 Performance (A15, INFO; requirement 7)

| Run | Scene, mode | Ratio | Hook cost (this SDK) |
|---|---|---:|---|
| §11: 4.4.0 suite, both suites at once | groups, batch on | **1.198, flagged** | recache 1.23 ms, signature 2.22 ms |
| §12: 4.4.0 suite, alone | groups, batch off | 0.910 | signature 1.71 ms, 21 calls |
| | groups, batch on | 1.019 | recache 1.18 ms, 21 calls; signature 1.77 ms, 42 calls |
| | Goo-free | **1.187, flagged** | signature 0.074 ms, 2 calls |
| §12: 4.5.17 suite, alone | groups, batch off | 0.966 | signature 1.69 ms, 21 calls |
| | groups, batch on | 0.849 | recache 1.03 ms, 21 calls; signature 1.73 ms, 42 calls |
| | Goo-free | **1.228, flagged** | signature 0.078 ms, 2 calls |

- **The original 1.198** stays on record (§11.5): it was measured while
  both full suites ran at once on four cores, with overlapping run
  spreads.
- **The new flags, Goo-free:** 4.4.0, 1.187: 0.0212 s against 0.0179 s,
  3.3 ms apart, while the hook took 0.074 ms in that scene; the run
  spreads overlap (this SDK 0.0150–0.0235 s, previous 0.0148–0.0263 s).
  4.5.17, 1.228: 0.0160 s against 0.0131 s, 2.9 ms apart, hook 0.078 ms;
  here the run spreads **do not overlap** (this SDK 0.0143–0.0163 s,
  previous 0.0115–0.0134 s). The measured hook cost accounts for under
  0.1 ms of the 2.9–3.3 ms; the rest is not explained by these
  measurements. In §11 the same scene measured 0.77–0.86. Reported for
  review, as A15 requires; not investigated further (requirement 7).
- **No claim of a speed-up** is made from ratios below 1.0 (batch off
  0.910 and 0.966, batch on 0.849, here; Goo-free 0.77–0.86 in §11). The hooks only add work; the
  hook cost, measured inside the calls, is the figure for F3-A's own
  cost: 1.0–2.2 ms per export of 21 grouped materials, under 0.1 ms in
  the Goo-free scene.

### 12.7 C27 and C28 classification (requirement 6)

- **C27** stays a separately tracked **candidate stock defect** of
  Armory's cached export, not part of F3-A. Reproduction: stock Armory
  26.02 in the Goo-free `f3_nested` scene (no Fuzion node), and
  `FuzionSDK-si-2b` in the same scene and in the light-group scene, both
  Blender versions (§12.2). Known consequences: extra vertex-shader files
  and different vertex-shader names in shader data files after a cached
  export; the same shader texts at every reference. Not demonstrated:
  any effect in a running game. No production correction.
- **C28** stays a separate **candidate defect**. Observed: batch-signature
  sharing (§11.4: one batch signature for 21 materials on
  `FuzionSDK-si-2b`, six on this SDK, materials differing only in their
  linked Shader Info output sharing one). Not demonstrated: any wrong
  rendering; that consequence is inferred from the code
  (`mat_batch.build`) and no image or decoded output was compared. No
  production correction.
- F3-A is not widened into a general caching or batching change.

### 12.8 Remaining limitations and status

- **C27 allowance:** A4 and A6 only, and only for the three kinds with
  all of their conditions. The strict result is recorded in every step.
  On Goo, C27 may take a form not seen here; anything else fails
  `no_unexpected_difference` and returns for review.
- **C28**, **conservative invalidation (F3A-9)**, **node-name keys** and
  **live patching (export side only, F3A-5)**: as §11.6.
- **Windows:** not run. The procedure (`WINDOWS_M2P2_F3A.md`) now has the
  F3A-10 checks; it is not to be run until you authorise it.
- **Unchanged:** F3 open until you accept the results (F3A-7); gate 2c
  blocked; H11 and C25 open; C26 tracked separately; C27 and C28
  candidates; patch 0017 reserved for D29(b1); the GPL provenance review
  remains a release blocker, including patch 0018 and the key code.

## 13. F3A-10 review: A4 and A6 acceptance corrections (18 December 2026)

**Why:** your independent review of F3A-10 (18 December 2026) tested
`check_f3_a6()` and `check_f3_a6_repeat()` on modified copies of the
actual Linux records. Every A6 check still passed when:
- the final repeated export's C27 comparison was missing;
- the second cached export recorded an unexpected additional asset,
  with `equivalent` and `no_unexpected` both false;
- the recognised duplicate set shrank on the third cached export.

For A4, the no-change fixture check was `oc is not None`: it showed that
a measurement existed, not that zero materials changed. Nothing checked
that every A4 step was present exactly once in both the JSON and the
binary run.

The real Linux records contain none of these discrepancies (§13.3). The
weaknesses were in the acceptance checks. This section corrects them. It
supersedes the description of the A4 and A6 checks in §12.1, §12.3 and
§12.4 where they differ; the rest of §12 stands.

**Scope (as authorised):** test harness, unit tests, Linux validation and
documents only. Patch 0018, `hooks.py` and `shader_info.py` are unchanged
(§13.6). `c27_compare.py`, `f3_checks.py` and `fuzion_baseline.py` are
unchanged too: the corrections are in how `run_tests.py` judges the
records. The C27 allowance is not broadened. It is narrowed: it now
needs a verified comparison.

### 13.1 What changed

**`tools/tests/run_tests.py`:**
- **New `_c27_problems(record)`:** the definition of a *complete,
  equivalent* comparison, used by A4 and A6. It returns the problems,
  or nothing when:
  - all seven fields are recorded (`raw`, `recognised`, `counts`,
    `unexpected`, `shader_content`, `no_unexpected`, `equivalent`), each
    with the expected shape;
  - files were compared on both sides and at least one shader reference
    was checked;
  - `counts` equals the tally of the `recognised` list;
  - `raw.identical` agrees with the raw lists;
  - every raw difference (differs, or only in the cached export) is a
    recognised file, and every recognised file is a raw difference;
  - nothing is missing from the cached export;
  - `no_unexpected` is true and the `unexpected` list is empty;
  - shader content is equal, with no unresolved or mismatched reference;
  - the verdict `equivalent` is true.
- **New `_f3_step_list`:** checks the *recorded list* of a sub-run's
  steps (the per-name lookup used elsewhere keeps one record per name,
  so a duplicated step could hide). Every expected step must be there
  exactly once, in order, and no other.
- **A6:**
  - **`f3.a6.steps`:** the 8 steps (`fresh`, `again_cached`,
    `again_cached_2`, `again_cached_3`, `rename_order_kept`,
    `light_edit_no_input`, `unrelated_material_edit`, `shift_cached`),
    each once, in order.
  - **`f3.a6.<step>.comparison`**, for each of the 7 cached steps: the
    step's comparison is present, complete and equivalent.
  - **The first cached export's allowance** (`again_cached` only, as
    before): a written file passes only if it is a new `.vert.glsl` file
    recognised as C27-A *by a comparison that is itself complete and
    equivalent*. Before, the condition was `no_unexpected` alone.
  - **`f3.a6.c27_stability`**, rewritten. It passes only if:
    - each of the three no-edit cached exports is recorded exactly once,
      with a complete, equivalent comparison;
    - the C27 duplicates (C27-A and C27-C, as file and kind) are the same
      in all three: none added, **none gone**;
    - the whole recognised classification (all three kinds) is the same
      in all three;
    - neither repeated export writes a duplicate again. This is now
      checked against every file written, not only the `.glsl` list.
    Otherwise it fails with "STOP FOR REVIEW" and the reasons.
- **A4:**
  - **`f3.a4.<json|binary>.steps`:** the 19 steps of the change run
    (`fresh`, `again_cached` and 17 edit cases), each once, in
    order, in **both** runs. If one format's phase ran and the other did
    not, the missing format fails explicitly.
  - **`f3.a4.<format>.<case>.comparison`:** the step's comparison is
    present, complete and equivalent. A step without a comparison now
    fails `comparison`, `shader_content` and `no_unexpected_difference`.
  - **`f3.a4.<format>.<case>.fixture`:** the oracle's changed materials
    must be recorded as a list. The four no-change cases
    (`again_cached`, `group_renamed_order_kept`, `light_deleted`,
    `light_moved_between_scenes`) need **0** changed entries; every
    other case needs **at least 1**.
- **Robustness:** two text helpers crashed on an incomplete record
  (`KeyError: 'raw'`; found by the new tests). They now read every field
  safely.
- **Added checks per suite:** A6 8 (`steps` and 7 `comparison`), A4 38
  (2 `steps` and 36 `comparison`).

**`tools/tests/unit_tests.py`:**
- **New class `F3AcceptanceGaps`, 18 tests** on records built from
  `c27_compare.compare`'s real output. The A4 records go through
  `check_f3` itself.
- **`C27Compare.test_records_keep_raw_identity_apart`** now also expects
  the new `comparison` record: pass for a C27 pair, fail for a rejected
  pair, and, for a step with no comparison, fail for `comparison`,
  `shader_content` and `no_unexpected_difference`.

**Unchanged:** A1–A3, A5, A7–A11b keep their criteria. A9 stays strict
(inventory and bytes, no allowance). A2 and A10 still record the strict
comparison as INFO.

### 13.2 Before and after: unit tests

The 18 new tests and `C27Compare`'s 8 (26 tests), run on the harness as
F3A-10 left it (`run_tests.py` SHA-256 `d7310564…`), then on the
corrected harness:

| Test | Before the correction | After |
|---|---|---|
| A6: valid records pass | ERROR: `f3.a6.again_cached.comparison` does not exist | ok |
| A6: final repeated export's comparison missing | **FAIL: every A6 check passed** | ok (rejected) |
| A6: unexpected asset in the second cached export | **FAIL: every A6 check passed** | ok (rejected) |
| A6: duplicate set shrinks on the third export | **FAIL: passed** | ok (rejected: "disappeared") |
| A6: duplicate set differs in the second export only | ok: already rejected (gone in the second export, back in the third) | ok |
| A6: incomplete comparison record (each field dropped; inconsistent counts; an uncovered raw difference) | ERROR: no `comparison` check | ok (rejected) |
| A6: every cached export needs an equivalent comparison | ERROR: no `comparison` check | ok (rejected) |
| A6: the first export's allowance needs a verified comparison | **FAIL: passed** | ok (rejected) |
| A6: a duplicated, a missing or an unexpected step | ERROR: no `steps` check | ok (rejected) |
| A4: valid records pass | ERROR: no `steps` check | ok |
| A4: a no-change case that records changes | **FAIL: passed** | ok (rejected) |
| A4: fixture recorded as a string, `{}` or `None` | **FAIL: the string passed** | ok (rejected) |
| A4: a change case without a change | ok: already rejected | ok |
| A4: a missing step | **FAIL: no failure recorded** | ok (rejected) |
| A4: a duplicated step | **FAIL: no failure recorded** | ok (rejected) |
| A4: an unexpected or reordered step | **FAIL: no failure recorded** | ok (rejected) |
| A4: one format's run missing | **FAIL: no failure recorded** | ok (rejected) |
| A4: incomplete comparison (two sets of dropped fields) | **FAIL: no failure recorded** | ok (rejected) |
| `C27Compare.test_records_keep_raw_identity_apart` (updated) | ERROR: no `comparison` check | ok |
| The other 7 `C27Compare` tests | ok | ok |

Before: 26 tests, 9 ok, 11 FAIL, 6 ERROR. After: 26 ok. Of the 18 new
tests, 2 passed on the old harness (it already rejected those cases), 11
failed and 5 errored. Of the 16 that did not pass, 6 show the weakness
directly (the old check ran and passed the bad record), 8 are negative
tests whose check did not exist (so nothing failed), and 2 are positive
controls whose check did not exist. The sixth ERROR is the updated
`C27Compare` test. *(Corrected 19 December 2026, §14.11.)* The whole
module (298 tests: 280 + 18) passes under the system Python and both
Blender Pythons (15, 10 and 14 skipped, as before, by environment).

### 13.3 Before and after: the real Linux records, modified

The F3A-10 reruns' own `f3_cache`, `f3_changes_json` and
`f3_changes_binary` reports (both Blender versions), modified in memory
(the files on disk are not touched) and judged by the old and the new
checks. The results are the same for 4.4.0 and 4.5.17.

**A6** (unmodified: before 10 checks, 0 failed; after 18 checks, 0
failed):

| Modification | Before | After: failing checks |
|---|---|---|
| Final repeated export (`again_cached_3`): comparison missing | all pass | `again_cached_3.comparison`, `c27_stability` |
| Second cached export: unexpected asset, `equivalent` and `no_unexpected` false | all pass | `again_cached_2.comparison`, `c27_stability` |
| Third cached export: one duplicate gone, record left inconsistent | all pass | `again_cached_3.comparison`, `c27_stability` |
| Third cached export: one duplicate gone, record made consistent | all pass | `c27_stability` |
| First cached export: verdict not equivalent | all pass | `again_cached.comparison`, `again_cached.no_shader_rewrite`, `c27_stability` |
| `rename_order_kept`: scene file differs | all pass | `rename_order_kept.comparison` |
| `again_cached_3` recorded twice, the first without a comparison | all pass | `steps`, `c27_stability` |
| Second cached export: `recognised`, `counts`, `equivalent` dropped | `c27_stability` only | `again_cached_2.comparison`, `c27_stability` |

**A4** (unmodified: before 290 checks, 0 failed; after 328, 0 failed):

| Modification | Before | After: failing checks |
|---|---|---|
| JSON `light_deleted` (no-change case) records 1 changed material | all pass | `json.light_deleted.fixture` |
| JSON `light_deleted` fixture recorded as a string | all pass | `json.light_deleted.fixture` |
| Binary `group_deleted` step missing | all pass | `binary.steps` |
| JSON `group_added` recorded twice, the first not equivalent | all pass | `json.steps` |
| Binary run missing | all pass | `binary.steps` |
| JSON `group_added` comparison incomplete | all pass | `json.group_added.comparison` |
| Binary `group_added` (change case) records no change | `binary.group_added.fixture` | `binary.group_added.fixture` |

**What the real records hold** (both versions; unchanged from §12.4):
- **A6:** each of the 7 cached steps has a complete, equivalent
  comparison (98 shader references). The C27 duplicates are the same two
  C27-A files in all three no-edit exports
  (`F3_Unreached_Mat_shadowmap.vert.glsl`,
  `S2R_GrpDefaultCast_Mat_mesh.vert.glsl`), with C27-B 23 each time:
  25 recognised files per export. Neither repeated export writes either
  duplicate again.
- **A4:** each of the 36 cached steps has a complete, equivalent
  comparison (C27-A 1, C27-B 24). The four no-change cases record 0
  changed materials in both formats. The change cases record at least
  one: `group_added` and `group_renamed_order_changed` 21,
  `group_deleted` and `light_moved_between_groups` 20,
  `scene_export_toggled_on` 11, the other nine 1.

### 13.4 Linux validation

**Test files used** (SHA-256):

| File | F3A-10 reruns (§12.4) | This validation |
|---|---|---|
| `tools/tests/run_tests.py` | `d73105649a0d853941e309211ed048c1d905c183a993565a35a2740f0e85a587` | `8ec5b328aa024604bedba9c2d7b20bf49afe5605789515532af866476eb1309e` |
| `tools/tests/unit_tests.py` | `177f869c2702ba2c577a9662a35c697a4bf7bcdeb588f870ec78c95bdd2ce021`, the file in the F3A-10 diffs, used by the 4.5.17 rerun (the 4.4.0 rerun used the earlier copy disclosed in the evidence package's README; those runs did not record hashes) | `308c2d3eb238215c680947963b8ec0dcbe8075605e08c0b4fc44f9f109c3c4a1` |
| `tools/baseline/f3_checks.py` | `3be75bdc…` | same |
| `tools/baseline/c27_compare.py` | `b482150b…` | same |
| `tools/baseline/fuzion_baseline.py` | `39929504…` | same |

Both full suites used the final files above; each run's folder records
them (`harness.sha256`).

**Focused run first** (the 12 F3 phases, Blender 4.4.0, 5 min 24 s):
763 passed, 0 failed, 3 skipped (the stock-only checks its phases do not
include), 105 INFO; 0 Fuzion failures. All 47 new checks passed. It used
`unit_tests.py` SHA-256 `c3c7b3fe…`; the final file differs from it only
in one docstring's section reference (`12.8` changed to `section 13`).
`run_tests.py` was the final file.

**Full suites,** one after the other, on `FuzionSDK-f3a` (0001–0016 +
0018, the same SDK as §11 and §12) against `FuzionSDK-si-2b`, with
`--cmft-opencl-off`, into new work folders:

| Suite | Passed | Failed | Skipped | XFAIL | INFO | Fuzion failures | Stock failures |
|---|---:|---:|---:|---:|---:|---:|---:|
| Blender 4.4.0, F3A-10 rerun (§12.4) | 4,320 | 0 | 152 | 73 | 111 | 0 | 0 |
| Blender 4.4.0, this validation (06:33–07:21 UTC) | **4,384** | **0** | 152 | 73 | 111 | **0** | 0 |
| Blender 4.5.17, F3A-10 rerun (§12.4) | 4,317 | 0 | 155 | 73 | 111 | 0 | 0 |
| Blender 4.5.17, this validation (07:21–08:08 UTC) | **4,381** | **0** | 155 | 73 | 111 | **0** | 0 |

**Differences from the F3A-10 reruns, each suite** (all cases compared by
ID): **64 added, all PASS**: `f3.a6.steps`, the 7
`f3.a6.<step>.comparison` checks, `f3.a4.json.steps`,
`f3.a4.binary.steps`, the 36 `f3.a4.<format>.<case>.comparison` checks
and the 18 `F3AcceptanceGaps` unit tests. **None removed. No status
changed.** Detail text changed, with the same status, in:
- the 8 no-change `fixture` checks: now "0 changed oracle entries";
- `f3.a6.c27_stability`: the new, wider statement;
- four `infogroups.*.properties_unchanged` records, which quote the hash
  of a `.blend` file each run generates anew;
- timings and run folder paths elsewhere: 28 records in 4.4.0 and 33 in
  4.5.17, the A15 records (below) among them (41 and 46 changed texts in
  all).

**The new and corrected checks on the real exports** (both versions, the
same values as §13.3's unmodified records):
- `f3.a6.steps`: all 8 steps once, in order. Each of the 7 cached steps'
  comparison complete and equivalent (98 shader references; C27-A 2,
  C27-B 23).
- `f3.a6.c27_stability`: PASS, "C27 duplicates per export: [2, 2, 2]"
  (`F3_Unreached_Mat_shadowmap.vert.glsl` and
  `S2R_GrpDefaultCast_Mat_mesh.vert.glsl`, both C27-A, in all three);
  recognised per export [25, 25, 25]; none added, none gone, none written
  again; files written 63, 61, 61, as in §12.4.
- `f3.a6.again_cached.no_shader_rewrite`: PASS, the same two C27-A
  duplicates, now accepted only because that step's comparison is
  complete and equivalent; 0 fragment shaders written.
- `f3.a4.json.steps` and `f3.a4.binary.steps`: all 19 steps once, in
  order. All 36 A4 comparisons complete and equivalent (C27-A 1, C27-B
  24). Fixtures: the 8 no-change records "0 changed oracle entries"; the
  28 change records from 1 to 21 changed materials.
- **Unchanged and strict:** A9, `regression.previous_fuzion_identical.*`,
  147 of 147 PASS with no allowance; the raw A4 records still say NOT
  byte-identical in all 36 steps; every `f3.c27.controls.*` check,
  `coverage` and `previous_stale_detected` PASS; 298 unit tests (280 +
  18) recorded in each suite: 297 PASS and 1 SKIP
  (`unit.C18Blender.test_against_blender`, which needs Blender as a
  Python module inside the unit-test process). *(Corrected 19 December
  2026, §14.11.)*
- **SDK checks in each suite:** `sdk.original_unchanged`,
  `sdk.previous_fuzion_intact_before_run`, `sdk.previous_fuzion_unchanged`,
  `sdk.fuzion_copy_intact_after_run`, `sdk.stock_copy_intact_after_run`,
  `sdk.fuzion_extension_current` and `sdk.fuzion_built_from_these_patches`
  PASS.

### 13.5 Performance (A15, INFO)

The two Goo-free flags of the F3A-10 reruns stay on record (§12.6):
**1.187** (4.4.0) and **1.228** (4.5.17), above the 1.10 review
threshold. They are informational. No performance investigation was
authorised or done.

This round's A15 records (INFO; median of 5 exports; ratio = this SDK's
total export time over `FuzionSDK-si-2b`'s):

| Run | Goo-free | Groups, Batch Materials off | Groups, Batch Materials on |
|---|---:|---:|---:|
| Focused run, 4.4.0 | **1.61, flagged** | **1.261, flagged** | **1.11, flagged** |
| Full suite, 4.4.0 | 1.017 | 0.997 | 0.895 |
| Full suite, 4.5.17 | **2.028, flagged** | **1.298, flagged** | **1.533, flagged** |

- **Hook cost** (measured inside the calls, this SDK): Goo-free
  `material_signature` about 0.1 ms over 2 calls; groups, Batch Materials
  off, `material_signature` 2.0–2.3 ms over 21 calls; on,
  `material_recache` 1.2–1.3 ms over 21 calls and `material_signature`
  1.8–2.4 ms over 42 calls. The same order as §12.6.
- **4.5.17's flags:** in both group scenes the run spreads do not
  overlap (batch off: this SDK 0.2717–0.3055 s, previous 0.2058–0.2348 s;
  batch on: 0.2439–0.3066 s and 0.1689–0.2077 s), and the difference
  (60–100 ms) is far larger than the measured hook cost (under 4 ms).
  The Goo-free spreads overlap (0.0142–0.0342 s and 0.0133–0.0169 s).
  This SDK's phases ran at 07:37:52–07:38:04 UTC and `FuzionSDK-si-2b`'s
  at 07:47:20–07:47:30 *(corrected 19 December 2026, §14.11)*, nine
  minutes apart; the cause of the difference is not established by these
  measurements.
- In the 4.4.0 suite of this validation the same three scenes measured
  1.017, 0.997 and 0.895, none flagged, with the same code.
- These are informational. **No performance investigation was
  authorised or done**, and no speed-up is claimed from ratios below
  1.0. The earlier flags (1.198 in §11.5, 1.187 and 1.228 in §12.6)
  stay on record alongside these.

*(19 December 2026: these flags were examined in a controlled timing
run, A15-1 to A15-5, in §14. The earlier magnitudes did not recur; their
cause is still not established.)*

### 13.6 Production code, evidence and preservation

Checked after both suites (read-only; the record is kept with this
round's scratch results, `integrity.txt`, 35 checks, all PASS):
- **Production code unchanged:** patch 0018 `8f583846…`, `hooks.py`
  `39d70225…`, `shader_info.py` `8fadca38…`, as in §12.5;
  `FuzionSDK-f3a`'s installed `hooks.py` and `shader_info.py` have the
  same SHA-256. `c27_compare.py`, `f3_checks.py` and `fuzion_baseline.py`
  also unchanged.
- **`FuzionSDK-f3a`:** 4,292 files, the same paths, sizes, times and
  SHA-256 after both suites as when fingerprinted at the start of the
  4.4.0 suite; its `FUZION_SDK.json` equals the copy in the evidence
  package.
- **Original ArmorySDK, stock copy and ten earlier Fuzion SDK copies**
  (`FuzionSDK-si-2b` included, 12 trees), and the two accepted archive
  folders (`docs/phase2/test-results`, 19 files; `docs/phase3/test-results`,
  1,421 files): the same paths, sizes, times and SHA-256 as in the
  fingerprints taken after the F3A-10 suites.
- **Evidence package unchanged:** `F3A-Linux-Validation-Evidence.zip`,
  SHA-256 `c8b8f774…`, 35,083,158 bytes; its 4,255 manifest entries
  verify; and all 4,253 source files it copied (the first failing run,
  both F3A-10 reruns, the focused and probe runs, the performance runs,
  fingerprints, tools, attachments) still have the recorded sizes and
  SHA-256. The F3A-10 runs' folders were read, not written.
- **Disk space (approved 18 December 2026):** to make room for the two
  suites, the exported projects and compiled files (`project/`,
  `headless/`; 76,537 files, 15.9 GB) of three older Linux runs were
  deleted: the gate 2b R2 suites and the H11 S2b run, whose results are
  archived in the repository. Their result records and every other file
  (22,565 files) were kept and are verified unchanged, before the suites
  and again after them. No F3-A evidence was touched.
- **Git (18 December 2026):** branch `claude/f3a-implementation`,
  HEAD = `main` = `origin/main` =
  `b3ab4547a1f997012d766a9ea7ce6dac932e6db6`; nothing staged;
  `git diff --check` clean. *(Clarified 19 December 2026: that check
  covers tracked files only. Patch 0018 was untracked; its seven
  context-line warnings are recorded in §14.14.)*

### 13.7 Status (18 December 2026)

- **F3:** open until you accept the results (F3A-7).
- **Gate 2b:** accepted. **Gate 2c:** blocked.
- **H11 and C25:** open. **C26:** tracked separately. **C27:** tracked
  separately. **C28:** candidate.
- **Windows:** not run. `WINDOWS_M2P2_F3A.md` lists the new checks; it
  is not to be run until you authorise it.
- **Nothing staged, committed, pushed or merged** on 18 December 2026.

## 14. Controlled A15 timing, A15-1 to A15-5 (19 December 2026)

**Status: complete and accepted (19 December 2026). A15 is
informational.** Your independent review reproduced the six primary
timing comparisons, their confidence intervals and bootstrap results,
the 42 component-level review flags, the call counts and the evidence
integrity checks. Nothing here changes F3-A's acceptance criteria, patch
0018, the engine or the test harness. No performance fix and no further
timing run is authorised.

### 14.1 Why, and what was authorised

§13.5's full 4.5.17 suite flagged 2.028 (Goo-free), 1.298 and 1.533
(groups, Batch Materials off and on), while the 4.4.0 suite of the same
validation, with the same code, measured 1.017, 0.997 and 0.895. Those
records time the new SDK first and `FuzionSDK-si-2b` minutes later
(always-first data), with 1 warm-up and 5 timed exports, inside a running
suite, so they cannot separate an SDK effect from order or conditions.

You approved a controlled procedure (revision r3) and its stages one at
a time, on 18 and 19 December 2026:
- A15-1: five scratchpad tools, with their offline self-tests and
  mutation tests;
- A15-2: the schedule;
- A15-3: option (a), with the safeguard that a failed process keeps its
  output, and successful output is removed only after verification;
- A15-4: cleanup C0P (reproducible build output only);
- A15-5: a 16-process pilot, then the 160-process main stage.

The tools, the procedure and every record are kept outside the
repository (§14.12).

### 14.2 Procedure (r3, unchanged throughout)

- **What is timed:** Blender's export (`export_data`), an incremental
  export into a cached project with every material's cache flag cleared,
  on bpy 4.4.0 and 4.5.17 as Python modules: `FuzionSDK-f3a` (0001–0016
  and 0018) against `FuzionSDK-si-2b`. Three configurations: Goo-free;
  the 21-material light-group fixture with Batch Materials off; the same
  with it on.
- **Design, per Blender version:** 16 paired blocks (8 with
  `FuzionSDK-f3a` first, AB; 8 with it second, BA) and 4 same-SDK control
  blocks (2 AA, 2 BB), each block two processes run back to back; in each
  process, 2 warm-up and 9 timed exports per mode. In all, 160 processes
  and 2,160 timed exports (and 480 warm-ups), in a fixed schedule
  (canonical SHA-256
  `0c4a32177065c01274d8c652c8111a2dbcb347fe752f5cfe5419f56431f6cd28`).
- **Safeguards:** a settle gate before each process (load, pressure,
  steal time, no competing Blender or harness process); disk, memory and
  time limits; fixed call counts; output repeatability and inventory
  checks; integrity checks before the stage, at its midpoint and after.
- **Statistics:** per process, the median of the 9 timed exports; per
  paired block, d = f3a − si-2b (ms) and r = ln(f3a / si-2b);
  R = exp(mean r), with a 95% t-interval and a bootstrap cross-check; a
  sign test; the SDK effect δ and the first-position effect φ (Welch).
  The same-SDK controls show process-to-process noise.
- **Verdicts (procedure §6.5):** "no measurable difference" when the
  t-interval and the bootstrap include 1.0 and the t-interval lies within
  [1/1.10, 1.10]; "measured difference" when both exclude 1.0, both SDK
  orders lie on the same side of 1.0, and |mean r| is larger than the
  largest same-SDK control |ln(first / second)|; otherwise
  "inconclusive", with the reasons named. A ratio is undefined where a
  measurement is zero (`FuzionSDK-si-2b` has no hooks); only ms
  differences are given then. Every point estimate above 1.10 is a review
  flag, not a failure. No causal inference: the decompositions (§6.6,
  §6.7) are arithmetic.
- **Pilot (accepted):** 16 processes, all passed; 144 call-count checks
  matched exact predictions and 24 `write_shader` checks met the
  requirement that their counts be greater than zero (168 in all). No
  pilot measurement is used in any statistic below.

### 14.3 Results: total export time

Per Blender version and configuration, 16 paired blocks; f3a and si-2b
are medians of the per-process medians; R is f3a / si-2b.

| Blender | Configuration | f3a (ms) | si-2b (ms) | Median d (ms) | R | 95% t-interval | 95% bootstrap | Verdict (§6.5) |
|---|---|---:|---:|---:|---:|---|---|---|
| 4.4.0 | Goo-free | 16.88 | 17.01 | +0.16 | 1.0022 | [0.9667, 1.0391] | [0.9694, 1.0345] | no measurable difference |
| 4.4.0 | groups, Batch Materials off | 244.76 | 241.78 | +4.13 | 1.0192 | [0.9880, 1.0514] | [0.9936, 1.0503] | no measurable difference |
| 4.4.0 | groups, Batch Materials on | 230.83 | 219.83 | +13.39 | 1.0624 | [1.0378, 1.0876] | [1.0405, 1.0848] | measured difference |
| 4.5.17 | Goo-free | 16.46 | 16.36 | +0.12 | 1.0197 | [0.9829, 1.0580] | [0.9912, 1.0575] | no measurable difference |
| 4.5.17 | groups, Batch Materials off | 222.26 | 224.95 | +1.61 | 0.9929 | [0.9669, 1.0196] | [0.9687, 1.0151] | no measurable difference |
| 4.5.17 | groups, Batch Materials on | 206.05 | 196.73 | +9.27 | 1.0435 | [1.0270, 1.0602] | [1.0290, 1.0586] | measured difference |

- Goo-free and Batch Materials off: no measurable total-time difference
  in either version.
- Batch Materials on: measured total-time differences of about +6.24%
  (4.4.0) and +4.35% (4.5.17). "Measured difference" is the §6.5 verdict
  name; it is not a regression finding.
- No total-time estimate (overall, f3a first, si-2b first, exp(δ), or a
  same-SDK control ratio) exceeds the 1.10 review flag in any cell.
- No first-position effect φ on total time is measurable in any cell
  (every interval includes 1.0). An interval that includes 1.0 is not
  evidence that no order effect exists.
- 42 component-level estimates exceed 1.10 (§14.5); most are on the
  components that carry the intended Batch-on work.
- **Run checks:** 160 of 160 processes passed, with no review item and
  no process marked disturbed. Call counts: 1,440 checks matched exact
  predictions and 240 `write_shader` counts were greater than zero
  (1,680 in all), equal to the pilot's fixed counts. Within every (SDK,
  version, scene) group the export output was identical, and identical
  to the pilot's. The integrity checks found nothing changed.

### 14.4 Batch Materials on: what the difference is made of

With Batch Materials on, F3-A exports 6 shader data for the fixture's 21
materials instead of 1 (41 GLSL files instead of 36; 51 files written
per export instead of 41): the grouped materials no longer share one
shader, which is the intended correction (§11.4). The §6.6
and §6.7 decompositions use per-process means, so their totals differ
from the paired medians in §14.3.

| Blender | Total, mean d (ms) | Intended work | Hooks | Remainder [95%] | Remainder statement |
|---|---:|---:|---:|---|---|
| 4.4.0 | +13.18 [+8.22, +18.13] | +6.80 [+5.36, +8.24] | +3.46 [+3.35, +3.57] | +2.91 [−1.36, +7.18] | not established |
| 4.5.17 | +6.50 [+2.17, +10.82] | +5.80 [+4.99, +6.61] | +3.43 [+3.40, +3.46] | −2.73 [−6.82, +1.36] | not established |

- Independent estimate of the intended generation, extra writes
  excluded: 5 extra shader builds × 1.403 ms = 7.01 ms (4.4.0) and
  × 1.380 ms = 6.90 ms (4.5.17).
- The hooks are F3-A's own measured cost (4.4.0: `material_signature`
  +2.11 ms and `material_recache` +1.35 ms per export, mean differences).
  The wrapper overhead is estimated at about 0.05 ms per export more for
  `FuzionSDK-f3a`; it is an estimate, not a bound, and is not subtracted.
- The residual, time in none of the measured components, shows no
  measurable difference in either version.
- This is arithmetic, not attribution. Neither version establishes an
  unexplained remainder after accounting for the measured shader work and
  hooks; that does not show that no additional cost exists.

### 14.5 Component items for review

Exclusive times of wrapped functions (they leave out the wrapped hooks):
- `export_materials`: measured difference with Batch Materials on in
  both versions (4.4.0 R 1.2795, median d +0.442 ms; 4.5.17 R 1.2472,
  +0.421 ms) and with it off in 4.5.17 (R 1.0707, +0.232 ms).
- `mat_batch_build`: measured difference with Batch Materials on in both
  versions (4.4.0 R 1.3100, +0.430 ms; 4.5.17 R 1.2657, +0.394 ms).
- `make_material_parse`: measured difference with Batch Materials on in
  4.4.0 (R 1.0838, +0.049 ms).

Each is below 0.5 ms in median. The procedure profiles nothing below the
wrapped functions, so their source is not established. The largest
component ratios, with Batch Materials on, are on the intended-work
components (4.4.0: `make_shader_build` R 4.2585, `write_shader` R
2.3980), as expected from 6 shader data instead of 1.

**Margin:** in 4.4.0 with Batch Materials on, |mean r| 0.06056 exceeds
the largest same-SDK control |ln| 0.06044 by 0.00013. The
measured-difference rule is met, but narrowly (see also §14.7).

### 14.6 The earlier ratios

- The 4.5.17 full-suite ratios 2.028, 1.298 and 1.533 (§13.5) **did not
  reproduce** under controlled conditions. The same cells measured
  1.0197, 0.9929 and 1.0435, and none of the three earlier values lies
  inside the controlled 95% t-interval.
- In those three cells the earlier `FuzionSDK-si-2b` medians (14.8,
  224.4 and 191.5 ms) are close to the controlled si-2b levels (16.4,
  225.0 and 196.7 ms). The earlier `FuzionSDK-f3a` medians (29.9, 291.3
  and 293.6 ms) are well above the controlled f3a levels (16.5, 222.3
  and 206.1 ms).
- Of all 27 earlier ratios (nine Linux runs of three configurations:
  the first F3-A suites, the quiet A15-only reruns, the F3A-10 reruns, and
  §13's focused run and full suites), 4 lie inside the corresponding
  controlled interval and 23 outside, in both directions (0.771 to
  2.028).
- **The measurements do not establish the cause of the earlier large
  differences.** They show that, with the SDK order counterbalanced, the
  two SDKs adjacent in time, no concurrent suite and a settle gate, the
  earlier magnitudes do not recur.

### 14.7 Supplementary sensitivity observation (post hoc, outside the primary analysis)

Your independent descriptive calculation, made after the results were
known, leaves out the first paired block of each version (7 AB and 8 BA
blocks remain). It is recorded here only as a sensitivity observation.
**All 16 blocks stay in the official results. The approved method, the
verdicts and the evidence are unchanged.**

| Batch Materials on | R, all 16 blocks (official) | R, block 1 left out | \|mean r\|, block 1 left out | Largest same-SDK control \|ln\| | Clears the control-noise criterion |
|---|---:|---:|---:|---:|---|
| 4.4.0 | 1.0624 | 1.05777 | 0.05616 | 0.06044 | no |
| 4.5.17 | 1.0435 | 1.03935 | 0.03859 | 0.03534 | yes |

- In that calculation the 4.4.0 Batch-on result would no longer clear
  the same-SDK control-noise criterion; 4.5.17's still would. Only that
  criterion was examined; this is not a §6.5 verdict.
- With block 1 left out, the other cells give 4.4.0 Goo-free 0.99874 and
  Batch off 1.00806, and 4.5.17 Goo-free 1.02305 and Batch off 0.99089.
- The values reproduce from the per-block values in the analysis summary
  (`a15-controlled-summary.json`), read only.

### 14.8 The container restart: observed and inferred

- **Observed:** the container restarted shortly before the main stage.
  Its uptime was 370 s at the first preflight (01:16:14 UTC) and 390 s at
  the preflight rerun. The stage ran from 01:16:56 to 01:55:08 UTC.
- **Observed:** the first main process of each version is in that
  version's block 1 (AB, `FuzionSDK-f3a` first): sequence 17 (4.4.0,
  16.515 s, the slowest process of the stage) and sequence 21 (4.5.17,
  13.512 s). In 4.4.0's block 1 the ratios were 1.2021 (Batch Materials
  off) and 1.1350 (on), against medians of 1.0146 and 1.0597 over the
  other 15 blocks.
- **Inferred, not measured:** that file and page caches were cold when
  the stage started. No cache state was recorded. The main-stage report
  (`A15-MAIN-REPORT.md` §2) words this inference as an observation ("so
  file and page caches were cold"). The report is kept byte for byte;
  this section gives the distinction.
- As the procedure requires, no block was left out or reweighted.

### 14.9 Export performance, not game performance

A15 measures the Blender-side export time of `export_data` only. It does
not measure frame time in the game, Krom's shader compilation or
loading, draw cost or anything else at run time. Goo-free and Batch-off
projects export the same shader data under both SDKs (2 and 21; 47 and
56 GLSL files). With Batch Materials on, F3-A's correction exports more
shader data (6 instead of 1 in the fixture; 41 GLSL files instead of 36),
so such a project may compile and load more shaders when the game
starts. That cost was not measured, and runtime performance is not one of
F3-A's acceptance criteria.

### 14.10 Limitations

- A shared, virtualised Linux container; CPU frequency neither readable
  nor fixed; no core pinning.
- An incremental export into a cached project with every material's
  cache flag cleared: not a first export, a Play run or a game.
- Two fixtures, on bpy 4.4.0 and 4.5.17 as Python modules: not Goo
  Engine on Windows. The Windows harness's A15 records remain
  always-first data (§13.5).
- The wrapper overhead is an estimate, not a bound; it differs between
  the SDKs because `FuzionSDK-si-2b` has fewer wrapped calls.
- Four same-SDK control blocks per cell show process-to-process noise;
  they are not a null distribution.
- The decompositions are arithmetic; nothing below the wrapped functions
  is profiled.

### 14.11 Corrections to §13 (19 December 2026)

Wording corrections approved with the A15 acceptance. No result,
threshold or status changes; the source records are unchanged.

| Where | Was | Now | Evidence |
|---|---|---|---|
| §13.2 | "The 11 FAILs are the weaknesses; the 6 ERRORs are checks that did not exist." | Of the 18 new tests, 2 passed on the old harness, 11 failed and 5 errored. Of the 16 that did not pass, 6 show the weakness directly, 8 are negative tests whose check did not exist, and 2 are positive controls whose check did not exist. The sixth ERROR is the updated `C27Compare` test. | The before-correction unit-test log, `unit-before.log` (SHA-256 `4a11a8e8…`), and its test-by-test reconciliation |
| §13.4 | "298 unit tests (280 + 18) PASS in each suite." | 298 recorded in each suite: 297 PASS and 1 SKIP (`unit.C18Blender.test_against_blender`). §13.2's standalone module runs keep their own counts (298 tests; 15, 10 and 14 skipped). | Both suites' `run.log` (297 `[PASS] unit.*` lines and 1 `[SKIP]`) and `results.json` |
| §13.5 | `FuzionSDK-si-2b`'s phases "at 07:47:19–07:47:30" | 07:47:20–07:47:30 (phase folder written 07:47:20.41; report written 07:47:28.84, after 8.45 s) | File times in the 4.5.17 suite's `previous/` folder |

The same corrections are made in `M2_STATUS.md` §17.25 and
`COMPATIBILITY_MATRIX.md`. `M2_STATUS.md` §17.25 also said that every
modification of the real records passed the old checks; two did not (an
A4 change case recording no change, already failed by the old fixture
check, and an A6 comparison with fields dropped, already failed by the
old stability check), as §13.3 states.

### 14.12 Evidence, kept outside the repository

The evidence packages are not added to the repository. Each has an
internal `SHA256SUMS` manifest and an external SHA-256, and stays in the
session scratchpad until you confirm your own copies:

| Package | SHA-256 | Bytes | Contents |
|---|---|---:|---|
| `F3A-A15-Main-Evidence.zip` | `26a5de201ec6f22d47022be063e538251a1df0a4136cbb186ad03aeb62fc05fd` | 7,509,632 | Main stage (1,999 members): the procedure, tools and schedule; the raw timing records, process reports and logs of all 160 processes; preflight, midpoint and postflight integrity records; checkpoint; analysis; report r3 (kept with the r1 draft and the aborted r2) |
| `F3A-A15-Pilot-Evidence.zip` | `0f40b57f9529618775817aac6f39c48d1a4a8d5fc068fc0cb7647d0577e55472` | 749,088 | Pilot (201 members) |
| `F3A-A15-1-Review.zip` | `d6a80e00e98f9cbabf8dbae6a1ffb6fa21ea7a8a36350beb0ff2fa58586928e0` | 149,629 | A15-1 tools, self-tests and schedule |
| `F3A-A15-Safeguard-Review.zip` | `8f723dd468ef30288e0d21ce35e21f2aa2b6174e937dcf889e4224d8ae18417b` | 1,126,013 | A15-3 safeguard and C0P cleanup records |
| `F3A-P1M-Cleanup-Review.zip` | `c2fea46a29d794a33333e35c95cb0444acc2a500d26a97ddf05504ad48551f76` | 4,277,461 | P1 cleanup records |
| `F3A-Review-Attachments.zip` | `118d4846dace80f173e090b53e21de0f87569954fef72906d86d6f3faa32f9ab` | 326,844 | The 12 review attachments of §13's review |
| `F3A-Corrected-Linux-Validation-Evidence.zip` | `7f658aa7bf499849d2ab8ad5a0f8fb2db57e3985693d83a062f92fed6db2d2db` | 17,316,250 | §13's corrected Linux validation |
| `F3A-Linux-Validation-Evidence.zip` | `c8b8f77487a88e9bfcc86f3de5991f9e8684ff61f735c7e1b2e63bfcb3f24c9b` | 35,083,158 | §11 and §12 |

A permanent archive structure for the smaller records is proposed
separately, for your decision. *(19 December 2026: archived in
`test-results/f3a-11-linux/` and `test-results/f3a-a15-linux/`, with the
Windows evidence in `test-results/goo-4.4.3-windows-f3a/`; see §15.4.)*

### 14.13 Status (19 December 2026)

*(Superseded by §15.6 at F3's closure later on 19 December 2026; kept as
written.)*

- **F3-A implementation:** complete, on the branch
  `claude/f3a-implementation`, based on `main` at `b3ab454`. Patch 0018,
  `hooks.py`, `shader_info.py` and the test files have the SHA-256
  recorded in §13.4 and §13.6.
- **Corrected Linux functional validation:** accepted (18 December
  2026), within its tested scope.
- **A15:** complete and accepted (19 December 2026), informational.
- **Windows validation:** not run. `WINDOWS_M2P2_F3A.md` is not to be run
  until you authorise it.
- **F3:** open, pending the Windows validation and your acceptance.
- **Gate 2b:** accepted. **Gate 2c:** blocked.
- **H11, C25, C27 and C28:** open (C27 tracked separately, C28 a
  candidate). **C26:** tracked separately. Patch 0017 stays reserved for
  D29(b1). The GPL provenance review remains a release blocker.

### 14.14 Pre-commit corrections (19 December 2026)

Documentation only, after your review of the pre-commit package. No
production, SDK, engine, harness or test file changed.

- **Windows procedure, step 6** (`WINDOWS_M2P2_F3A.md`). It now
  requires exactly one `goo-*` results folder instead of taking the
  first one. The result checks read `results.json` and its `cases`
  list. Each required group must be present. Where the test design
  fixes the number of checks, the group must have exactly that number;
  otherwise it needs at least one. Every check must have the required
  status, and the A4 and A6 step names must match one to one. A missing
  group is reported as missing, never counted as passed. The earlier
  count of F3 rows in `RESULTS.md` matched nothing, because the check
  ids are in backticks. The corrected pattern matches all 476 rows in
  both Linux runs. It is used only to check that `RESULTS.md` and
  `results.json` agree: 476 is not an acceptance requirement.
- **A4 and A6 record counts,** as the procedure now states them. A4
  has 19 steps in each format, `fresh` included: 38 A4 steps. Each
  format has 18 cached comparisons. Across both formats there are 36
  `raw_byte_identity`, 36 `comparison` and 36 `fixture` records (and 36
  each of `c27_recognised`, `shader_content` and
  `no_unexpected_difference`). A6 has 7 cached comparison records and
  6 `no_shader_rewrite` records. The earlier text called the raw
  records "one per A4 step".
- **Windows procedure, step 7.** It no longer removes an existing
  staging folder. It creates a new staging folder with a unique name
  next to the zip, and stops before writing anything if the zip
  already exists. No copy may replace an existing file, and any error
  stops it. It checks the 53 required files by path. A missing file
  is listed in `PACKAGE-STATUS.txt` and marks the package `INCOMPLETE`;
  everything present is still packaged. Diagnostics (`stderr.txt`,
  other F3 records, the logs of a failed A9 scene) keep their relative
  paths, so no two names can collide. The zip is written under a
  temporary name. It is then reopened and checked against the staging
  folder and `SHA256SUMS`, renamed only if the check passes, and its
  SHA-256 is printed.
- **Offline tests.** The blocks, exactly as written in the procedure,
  were run with PowerShell 7.7.1 on Linux: 49 of 49 test cases as
  expected. They ran against both corrected Linux results, against 28
  mutated copies (missing, renamed, duplicated and wrongly classed
  checks; wrong SDK, D21 and failure counts; a `RESULTS.md` row
  missing) and against mock layouts. The mock layouts covered a
  complete run, missing files, an existing zip, `stderr.txt` name
  collisions, a failed A9 scene, a missing `stock` folder, an
  unreadable `results.json` and a tampered zip. No Blender, Krom or
  suite was run.
- **Status wording.** "Uncommitted" and "nothing staged, committed,
  pushed or merged" are removed from current-status passages, or dated
  where they belong to a dated checkpoint (§11, §13.6, §13.7;
  `M2_STATUS.md` §17.25 and §17.26). The A4 counts in §12.1 and §12.4
  now say "cached step".
- **Patch 0018 and `git diff --check`.** The check reports seven lines
  of the patch file as trailing whitespace: lines 52, 62, 75, 94, 95,
  98 and 99. Each is a context line inside a hunk that stands for an
  empty line of the original source. It is a single space, the
  unified-diff context prefix, which the format needs. The patch is
  kept byte for byte (SHA-256
  `8f583846af03501a8b65928568fef644e4feebf3c78bc7531e589306b4d66203`).
  Every other proposed file passes the check.

## 15. Windows validation and closure (19 December 2026)

### 15.1 The run and its results

The Windows run (A13), made with `WINDOWS_M2P2_F3A.md` Steps 1–7, on
Goo Engine 4.4.3, with Krom on the NVIDIA GeForce RTX 5070 Laptop GPU:

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Failures on the stock copy | Exit code |
|---|---|---|---|---|---|---|---|
| 5,845 | 0 | 1 (documented) | 110 | 240 | 0 | 0 | 0 |

- **SDKs:** `FuzionSDK-f3a`, built from `main` at `b7584c2` with patches
  0001–0016 and 0018; previous SDK `FuzionSDK-si-2b`; stock copy
  `C:\Fuzion\TestResults\stock-sdk`; test code `b7584c2`. D21 (cmft
  OpenCL off) in all 450 exports.
- **By criterion** (the full table is §2.1 of the archived completion
  report):

  | Criterion | Windows result |
  |---|---|
  | A1, A3, A10b, A10b-ctl, A10c (reproductions) | 18 of 21 stale in each, as on Linux; 21 of 21 after Clean where the criterion includes it |
  | A2 | 21 of 21 in all seven steps by oracle and fresh constants; optimisation target met (18 shaders written in `shift_cached`) |
  | A4 | Both formats, 38 steps, all 36 cached comparisons pass; `raw_byte_identity` NOT byte-identical in 36 of 36, as expected; C27-A 1, C27-B 24, C27-C 0 in every one |
  | A5 | All three live-patch edits 21 of 21; retained-cache behaviour exercised (18, 12, 15 changed materials) |
  | A6 | 8 steps, 7 comparisons, 6 `no_shader_rewrite` pass; conservative and ambient-only cases as specified |
  | A7 | The three measurements recorded in all 74 steps |
  | A8 | 833 signatures: 657 equal to `FuzionSDK-si-2b`'s, 176 equal plus the key; deep Goo-free material exported with key `''` |
  | A9 | 147 of 147 under the existing rules; raw byte identity 9 of 147 (§15.3) |
  | A10a | 2 of 2 correct; the predicted sharing on `FuzionSDK-si-2b` |
  | A11, A11b | 298 of 298 unit tests on Goo (`C18Blender` included); 398 Shader Info materials and 1,602 sub-run records consistent with the oracle |
  | A12 | Linux, accepted on 18 December 2026 (§13) |
  | A13 | 0 Fuzion failures, 0 unexpected stock failures; D21 checks pass |
  | A14 | Preservation checks pass (`sdk.original_unchanged` 14,180 files, `sdk.previous_fuzion_unchanged` 15,436 files) |
  | A15 | Informational (§15.3) |

- **C27 negative controls:** 11 control steps; 123 applicable mutations,
  every one rejected; on `FuzionSDK-si-2b` all 37 cached steps with stale
  materials are rejected by the F3A-10 comparison, so the C27 allowance
  does not hide F3. No unexpected difference was accepted.
- **Gate 2b regressions:** all 5,359 checks that passed in gate 2b R2
  still pass; none removed; the same 110 expected-failure ids.
- **stderr:** the three `stderr.txt` files are the stock C10
  reproductions (`gameplay_forward`, `gameplay_deferred`, `npr_twirl`);
  none exists under `fuzion`.

### 15.2 Reconciliation with the Linux suites

- The same 476 F3 ids on Windows and both accepted Linux suites, with 0
  status differences. 422 detail texts are identical against each suite;
  the same 54 ids differ against each.
- **Against Linux 4.4.0:** 5 stale-count wordings (the harness wants
  exactly 18 on the Linux stand-ins and at least 1 on Goo; Windows
  measured 18), 48 differences in numbers only, and 1 A15 review flag
  (Goo-free: flagged on Windows, not on 4.4.0).
- **Against Linux 4.5.17:** 5 stale-count wordings, 47 differences in
  numbers only, and 2 A15 review flags (the two grouped records: flagged
  on 4.5.17, not on Windows).
- **A8:** 833 signatures on Windows against 820 (4.4.0) and 821 (4.5.17),
  differences of 13 and 12, all in the signatures equal to
  `FuzionSDK-si-2b`'s. They are not itemised; each was checked by the same
  rule in its own run. A11b's extra Shader Info material (398 against 397)
  is not itemised either.
- The `|fzgroups:` key is identical on Windows and Linux for all 204
  material signatures in the 12 `fuzion` reports.
- **C25:** handler recursion was observed on Goo in every packaged F3
  export log on both SDKs (complete `RecursionError` tracebacks: 259 in
  the 12 `FuzionSDK-f3a` logs, 259 in the 12 `FuzionSDK-si-2b` logs, 8 in
  stock `f3_nested`; 3 to 50 per log; header occurrences, incomplete ones
  included, 4 to 71 per log). The Linux records have none. The F3
  acceptance outcomes agree across the tested platforms. The comparison
  does not isolate C25 experimentally; no claim is made that C25 had no
  effect or that F3-A's results are causally independent of it.

### 15.3 A9 and A15

- **A9, two figures kept apart.** Accepted identity under the existing
  rules: 147 of 147. Raw byte identity: 9 of 147 on Windows (147 of 147
  on both Linux suites). The other 138 Windows records differ only in the
  JPEG comment (stamp) metadata of one env-map file each
  (`env_S2R_World.jpg` 95, `env_World.jpg` 33, `env_C20_Sky_World.jpg`
  10), which `envmap_metadata_only()` in `tools/tests/run_tests.py`
  accepts. That rule dates from the Phase 2 C10 fix (`3cf65a9`); F3-A
  added no allowance.
- **A15, informational (D-F3W-4).** Windows ratios: groups with Batch
  Materials off 0.975, on 1.096; Goo-free 1.183, over the 1.10 review
  flag. The Goo-free medians are about 102.476 ms (`FuzionSDK-f3a`) and
  86.642 ms (`FuzionSDK-si-2b`), 15.834 ms apart; cause not established.
  Both SDKs wrote the same file counts, but the timed exports were not
  byte-compared, so identical output is not established. The A15 record
  holds no power, thermal or background state. The controlled Linux
  results (§14) do not transfer to Windows.

### 15.4 Evidence

- **`test-results/goo-4.4.3-windows-f3a/`:** the sanitized derivative of
  the Windows evidence, its 58 files unchanged (ZIP 1,560,045 bytes,
  SHA-256
  `816f6335966dc1cbfe2773df91001572ab5bd403c70d63135f23498facfbc6e3`);
  the accepted completion report (revision 2, SHA-256
  `df3901a686404365f51a43696afe8f84acaa348ba2b974f6916f6b52d8242282`); the
  review's tools and outputs; the Step 1–7 scripts as supplied.
- **Sanitization:** ChatGPT produced the derivative from your original
  Windows ZIP, as you reported: 1,928 occurrences of the Windows profile
  path replaced with `%USERPROFILE%` in 25 logs and 25 `report.json`,
  `SHA256SUMS` regenerated. Its hashes for those 50 files are not the
  original evidence hashes.
- **Original Windows evidence:** `f3a-validation.zip`, 1,716,397 bytes,
  SHA-256
  `e1ed1243a16c3f82f1f060a853010360f450dec7ecd5905d91d28f76ac89cb56`, kept
  privately (D-F3W-2). Its hash and manifest, and the seven unaffected
  files' identity across the two packages, were verified externally
  (ChatGPT, as you reported), not by Claude.
- **`test-results/f3a-11-linux/`:** the six result files of the two
  accepted Linux suites (§13.4), equal to their entries in
  `F3A-Corrected-Linux-Validation-Evidence.zip`.
- **`test-results/f3a-a15-linux/`:** the eight analysed A15 records
  (report r3, tables, analysis, summaries), equal to their entries in
  `F3A-A15-Main-Evidence.zip`.
- Each folder has `.gitattributes` (`* -text`) and a manifest; a checkout
  with `core.autocrlf=true` keeps the archived bytes. The packages of
  §14.12 stay outside the repository.

### 15.5 Decisions (19 December 2026)

| Decision | Outcome |
|---|---|
| **D-F3W-1** | **Approved.** F3-A technical validation accepted; **F3 closed** under F3A-7 with the documented scope limitations. `FuzionSDK-f3a` is the accepted SDK baseline; `FuzionSDK-si-2b` is kept as the previous accepted baseline; the stable AV TEST installation is unchanged |
| **D-F3W-2** | **Option (a):** sanitized evidence only in the repository; the original Windows ZIP kept privately; both hashes and the sanitization provenance recorded separately |
| **D-F3W-3** | The procedure corrections P1–P4 approved in principle; their exact text was reviewed, amended (P2, P3, P4) and applied in `WINDOWS_M2P2_F3A.md` |
| **D-F3W-4** | **Approved.** The Windows Goo-free ratio of 1.183 is an informational item, cause not established; no further performance investigation is authorised or required for F3's closure |

**F3A-7's conditions:** the applicable criteria pass (Linux A1–A12 and
A14; Windows A1–A11b, A13 and A14; A15 informational on both); the
remaining limitations are dispositioned (below); you accepted the
results.

| Limitation | Disposition |
|---|---|
| Live-patch reload in the running game (F3A-5) | Outside F3's scope; untested; later work (§7.6) |
| Light-mode signatures | Outside F3's scope; stock-shaped |
| F3A-9 identical-content rewrites | Accepted limitation; shown on Windows as on Linux |
| A15 Goo-free 1.183 (Windows) | Informational, cause not established; export time only (D-F3W-4) |
| A9 raw byte identity 9 of 147 (Windows) | Accepted identity 147 of 147 under the existing rule; two figures recorded (§15.3) |
| C27, C28 | Tracked separately; F3A-10 conditions met on Windows |
| C25, H11, C26, D29 | Open and separate; C25's effect not isolated (§15.2) |
| GPL provenance | Release blocker; now includes patch 0018 and the F3-A engine code |
| AV TEST | Deferred, not waived |

**What the Windows results do not establish:** the running game's reload
after a live patch; a controlled Windows timing comparison or byte
identity of the A15 timed exports; which signatures make up A8's
differences of 13 and 12, and the extra A11b material; the effect of C25
on F3-A. Manual Krom viewing was not needed (F3A-4) and not done.

**Procedure corrections P1–P4** (`WINDOWS_M2P2_F3A.md`; the corrected
text is delivered in its own commit, after this one): P1, §6 parses
`results.json` with `-AsHashtable`; P2, §7 keeps `results.json`'s
top-level JSON type, checks each case's `id` and `status`, and marks the
package `INCOMPLETE` when the file or a case is unusable, when an `id`
repeats, when a failed A9 check's scene name is not a simple file name,
or when a failed A9 check's export logs are missing; the logs of valid
failed A9 checks are still packaged, and every copy stays inside the
results and staging folders; P3, three stock C10 `stderr.txt` files are
the expected additional records for this validated configuration, the
count covers every additional record, and any other `stderr.txt` needs
review against its contents and location; P4, one fail-safe block that
fetches `main` by explicit refspec with `--refmap=`, refuses refs that
differ from `main` or `origin/main` only in letter case, refuses a local
`main` ahead of or diverged from the target, refuses ignored files in the
way of local `main`'s or the target's tree, compares ref identities
case-sensitively, and only fast-forwards.

Where they ran: the corrected §6 block (P1) appears verbatim in the
supplied Step 6 script as its `-AsHashtable` fallback, which you reported
running on Windows on 19 December 2026 with the accepted result (a
user-reported execution, not verified executed bytes). The revised
procedure as a whole, and P2–P4, were tested offline only (K1 and K1a,
PowerShell 7.7.1 and Git 2.43.0 on Linux) and have not run on Windows.

Offline results: P1, the committed block stops on the archived
`results.json`; the corrected one passes all 56 groups and gives
byte-identical output on every file both can read. P2/P3: 46 of 46
packaging cases behaved as expected, including a top-level array, cases
with a bad `id` or `status`, a repeated `id`, four unsafe scene names and
a malformed case beside a valid failed A9 case, whose logs were still
packaged; with its scene-name check disabled, the containment check alone
stopped a path traversal. The corrected block repackages the 56 archived
evidence files byte for byte. P4: 47 of 47 cases behaved as expected,
including the unmodified block on this repository's history, three
configured-fetch-mapping cases, six letter-case cases and twelve
ignored-file cases. 44 of the 47 cases record their ignored files and
work tree; the other three (a folder that is not a repository, an unset
`$Repo`, and the unmodified block on this repository's history) have no
such record. In all 44, every ignored file was unchanged byte for byte,
and in all 30 of them that stopped, the whole work tree was unchanged.
The first proposed commands reproduce both issues first reported. A review
of the K1 text (ChatGPT, as you reported) found further gaps: ignored
files lost through local `main`'s tree or a file/folder collision, a
configured fetch mapping, case-insensitive ref identities, and malformed
`results.json` records. The K1 text, run on the same inputs, shows each
of them (17 negative controls); the corrected text handles them. Two
defects V10 found earlier in the new P4 text (symbolic-ref comparison, a
message's wording) were corrected first.

### 15.6 Status (19 December 2026, supersedes §14.13)

- **F3:** **CLOSED** under F3A-7, within its approved scope (D-F3W-1).
- **F3-A:** validated on Linux (18 December 2026) and Windows (19
  December 2026); A15 complete and informational.
- **Baselines:** `FuzionSDK-f3a` (0001–0016 and 0018, from `b7584c2`)
  accepted; `FuzionSDK-si-2b` the previous accepted baseline. Patch 0017
  stays reserved for D29(b1).
- **Gate 2b:** accepted. **Gate 2c:** eligible for separate
  authorisation; not authorised, nothing started.
- **Unchanged:** H11, C25, C26, C27, C28 and D29 keep their dispositions
  (C27 tracked separately, C28 a candidate); D23 and D24 pending; C20's
  perspective-camera cases open; AV TEST deferred, not waived; the GPL
  provenance review a release blocker.

### 15.7 What Gate 2c requires (stated at closure; not a Gate 2c plan)

Planning starts only with your separate authorisation.

1. **Separate authorisation** (F3A-7).
2. **Baselines:** `FuzionSDK-f3a` stays unchanged as the accepted baseline
   and is the previous SDK for Gate 2c's identity comparisons. Gate 2c's
   candidate SDK is built into its own new folder, even if Gate 2c changes
   only extension files and adds no numbered SDK patch. Patch 0017 stays
   reserved.
3. **Self Shadows joins `SET_OUTPUTS`** in `nodes/shader_info.py` when it
   reads the shadow sets (§5), so the key and the generator share it.
4. **One F3-style cache case** in Gate 2c's tests (§5): a shadow-set
   change through the cached paths, Batch Materials included, checked by
   oracle and against a fresh export.
5. **A negative control that isolates the omission:** the Self Shadows
   implementation active, but Self Shadows left out of `SET_OUTPUTS`; the
   F3-style case must then go stale. `FuzionSDK-f3a`'s D25 fallback
   (Self Shadows returns `'1.0'`) cannot demonstrate this failure,
   because its shader does not depend on the shadow sets.
6. **The D25 fallback removed for Self Shadows only;** materials with
   Shadow ID on keep the warning until Shadow ID (D12).
7. **Acceptance** as in `SHADER_INFO_PLAN.md` §7: both Linux suites and a
   full Windows run with D21, each with 0 Fuzion failures, previous-SDK
   identity against `FuzionSDK-f3a`, and the manual Krom record.
