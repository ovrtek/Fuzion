"""Fuzion Engine - does Blender's render dithering explain a parity failure?

Blender adds noise when it converts a float render to an 8-bit image
(Render Properties > Output > Post Processing > Dither, default 1.0). The
noise moves pixels of a pure black area by one or more 8-bit steps; in OKLab
one step up from black is a large difference (6.7 x100), so a dithered
reference fails the parity threshold on about a fifth of a black-and-white
checker even when the shading is exact.

This renders the npr_twirl parity scene twice with Cycles on the CPU (no GPU,
no Goo Engine needed), with dither 1.0 and 0.0, and compares both with the
analytic reference. The Twirl node is bypassed (the checker reads the UV
directly), which is the analytic reference with amount 0, so the comparison
measures only the image output path.

    blender -b --factory-startup <results>/fuzion/npr_twirl/project/fuzion_baseline.blend \\
        --python tools/parity/dither_experiment.py -- --out <folder>
    (or: python -c "import bpy; ..." with the bpy module; see main())

Writes <folder>/checker_dither_<d>.png and <folder>/dither_experiment.json.

Provenance: original Fuzion code.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def render(out_dir, dither):
    import bpy
    scene = bpy.context.scene
    nt = bpy.data.materials['NPR_Twirl_Mat'].node_tree
    uv = next(n for n in nt.nodes if n.bl_idname == 'ShaderNodeTexCoord')
    chk = next(n for n in nt.nodes if n.bl_idname == 'ShaderNodeTexChecker')
    nt.links.new(uv.outputs['UV'], chk.inputs['Vector'])  # bypass Twirl: plain checker
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 1
    scene.cycles.use_denoising = False  # the denoiser alters single-sample pixels
    scene.cycles.use_adaptive_sampling = False
    scene.render.filter_size = 0.0
    scene.render.film_transparent = False
    scene.render.dither_intensity = dither
    s = scene.render.image_settings
    s.file_format, s.color_mode, s.color_depth = 'PNG', 'RGB', '8'
    scene.render.filepath = os.path.join(out_dir, f'checker_dither_{dither}.png')
    bpy.ops.render.render(write_still=True)
    return scene.render.filepath, scene.view_settings.view_transform


def main(argv):
    import argparse
    import parity_lib
    import references
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--checker-scale', type=float, default=8.0)
    args = ap.parse_args(argv)
    os.makedirs(args.out, exist_ok=True)
    import bpy
    report = {'blender': bpy.app.version_string, 'blend': bpy.data.filepath, 'engine': 'CYCLES (CPU, 1 sample)',
              'results': {}}
    for dither in (1.0, 0.0):
        path, view = render(args.out, dither)
        img = parity_lib.read_image(path)
        ref = references.npr_twirl(img.shape[1], img.shape[0], 0.0, args.checker_scale)
        metrics, _ = parity_lib.compare(ref, img)
        black = ref.sum(axis=2) == 0
        report['view_transform'] = view
        report['results'][str(dither)] = {
            'png': os.path.basename(path),
            'identical_pixels_pct': metrics['identical_pixels_pct'],
            'delta_e_ok_mean': metrics['delta_e_ok_mean'],
            'pixels_over_threshold_pct': metrics['pixels_over_threshold_pct'],
            'black_cell_pixels_not_0_pct': round(100.0 * float((img[black].sum(axis=1) > 0).mean()), 4),
            'white_cell_pixels_not_255_pct': round(100.0 * float((img[~black].min(axis=1) < 255).mean()), 4)}
    with open(os.path.join(args.out, 'dither_experiment.json'), 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
