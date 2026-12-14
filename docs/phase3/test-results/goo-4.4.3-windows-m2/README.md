# M2 part 1, Windows run 1 (FuzionSDK-m2, 14 December 2026)

Your first Windows run of M2 part 1: Goo Engine 4.4.3, `C:\Fuzion\FuzionSDK-m2`
built from Fuzion commit `713e3ef`, run with
`--compile --run --headless --goo-render --goo-source`.

- `RESULTS.md`, `results.json`, `junit.xml`: as you sent them.
- Totals: 1413 passed, 2 failed, 1 skipped, 81 expected stock failures,
  40 informational; 2 failures on the Fuzion SDK, 0 on the stock reference.

The two failures were `parity.s2r.lit_s2r_shadows_forward.glsl_vs_analytic`
and `parity.s2r.lit_s2r_shadowspot_forward.glsl_vs_analytic`. Their cause is
the test-harness defect H4: the GLSL check drew the spot and sun shadow maps
for an OpenGL build, but your build's light matrices carry Armory's Direct3D
bias. Details: `docs/phase3/M2_STATUS.md` §7.

`evidence/`:

- `h4_before_after.png`: the authored state of the spot scene (top row) and
  the four-light scene (bottom row). Left: the analytic reference. Middle:
  your run's GLSL check, with the displaced shadows. Right: the GLSL check
  after the fix, rendered here (Mesa) with this scene's light matrices
  converted to the Direct3D bias. Images are halved from 512 to 256 pixels.
- `lit_s2r_shadowspot_forward.authored.glsl.ppm.json`: your run's record of
  that GLSL render (the GPU it used, the uniforms' source, the shadow maps it
  drew). It predates the fix, so it has no `shadows.bias` entry.

The full `s2r` image folder you sent (120 MB) is not stored in the
repository.
