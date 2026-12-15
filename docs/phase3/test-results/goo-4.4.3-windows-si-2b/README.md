# Shader Info gate 2b, Windows run 1 (FuzionSDK-si-2b, D21 on), 15 December 2026: 3 failures; not accepted

Your first Windows run of Shader Info gate 2b (M2 part 2, step 5: light
groups in Shader Info; D26, D27, D28), results folder
`C:\Fuzion\TestResults-si-2b`. You did not accept it: 3 failures on the
Fuzion SDK, all three in the test code. The run stays on your machine,
unchanged, as the diagnostic evidence for the retest
(`docs/phase3/M2_STATUS.md` §17.9).

| Passed | Failed | Skipped | Expected stock failures | Informational | Failures on the Fuzion SDK | Exit code |
|---|---|---|---|---|---|---|
| 5,354 | 3 | 1 | 110 | 136 | 3 | 1 |

| Item | Reference |
|---|---|
| SDK | `C:\Fuzion\FuzionSDK-si-2b`, built from `main` at `c341804` (`c34180451758c8ba6effe52ec1536d7683a3b8fb`; patches 0001–0016 unchanged since `35a7a07`, gate 2b engine of `67b9536`) |
| Test code | the same commit |
| Previous SDK | `C:\Fuzion\FuzionSDK-si-2a-r2` |
| Goo Engine | 4.4.3 |
| cmft | D21 (`--cmft-opencl-off`) |

**What this archive holds.** Only the summary above and your diagnosis,
as you reported them on 15 December 2026. `RESULTS.md`, `results.json` and
`junit.xml` of run 1 were not sent; if you send them, they are added here
unchanged, as for the gate 2a runs.

## The 3 failures and their causes

**`runtime.fuzion.lit_s2r_infogroups_forward.state_solo_grplost` and
`runtime.fuzion.lit_s2r_infogroups_deferred.state_solo_grplost`**: the
capture of the state that recolours the light `GrpLost` was identical to
the authored one (0.000 % of pixels differ), and the state check required
every state to change the picture. `GrpLost` is in no light group (Use
Default Group off, no names), so it shares a group with no Shader Info
node in the scene: by Goo's rule 1 it gives every output nothing and its
shadow counts nowhere, and nothing else in the scene is lit. An unchanged
picture is the correct result. The dedicated `infogroups.<scene>.contribution`
checks, which test the same thing per pixel, passed in both paths with the
analytic, GLSL, Goo and Krom images. **Cause: a wrong expectation in the
test scene.** Fixed in `f3c9c1c`: the scene declares that state "same as
authored" (derived from the scene's expected light sets: exactly the lights
no case sees), and the check fails if the picture changes. Every other
state of the scene must still change it.

**`infogroups.sessions.identical_exports`**: the two extra export sessions
differed from the forward scene only in
`compiled/Assets/envmaps/env_S2R_World.jpg`. You ran
`envmap_metadata_only()` on the Windows exports: session B differs in
`Blender:Date` and `Blender:File`; session C also in `Blender:RenderTime`,
`Blender:cycles.ViewLayer.render_time` and
`Blender:cycles.ViewLayer.total_time`; the image data is the same.
Blender stamps the env map it renders with the `.blend` it came from and
the time, and each session exports its own `.blend`, so the byte
comparison could never pass with world probes on (the local runs switch
them off, which is why it passed here). Reproduced here from the three
sessions' JPEGs. **Cause: the check compared a stamped file byte for
byte.** Fixed in `f3c9c1c`: for the world's env map JPEG only, the
existing `envmap_metadata_only()` rule applies (image data byte for byte,
only Blender's per-run stamp fields may differ); radiance maps and every
other compiled file stay byte for byte (D21).

No engine or SDK change: `FuzionSDK-si-2b` is reused for the retest
(`docs/phase3/WINDOWS_M2P2_SI_2B_R2.md`).
