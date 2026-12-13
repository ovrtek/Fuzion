"""Fuzion Engine - render a Goo Engine reference image for a parity scene.

Run with the Goo Engine 4.4.3 binary, from its own isolated profile:

    goo-engine -b --factory-startup PROJECT.blend --python tools/parity/goo_reference_render.py -- \
        --out /path/to/goo_reference.png [--engine BLENDER_EEVEE] [--samples 1]

PROJECT.blend is a scene saved by the regression harness, e.g.
<results>/npr_twirl/project/fuzion_baseline.blend. The script renders the
active scene's camera with Goo Engine's real-time engine and writes:

    OUT            the render as an 8-bit RGB PNG (view transform from the scene,
                   Standard in the parity scenes)
    OUT.ppm        the same pixels as a binary PPM (top row first), the format
                   the Krom probe writes, so comparisons need no PNG decoder
    OUT.json       Blender/Goo version, engine, samples, resolution, timing

Render settings are pinned for parity: 1 sample (no temporal jitter, so no
anti-aliasing), pixel filter 0, bloom/AO/SSR/motion blur off, opaque film.

If the .blend was produced on a build without Goo nodes (the harness then
uses a Python stand-in node called "Twirl"), the stand-in is replaced by Goo
Engine's ShaderNodeTwirl with the same inputs and links before rendering.

Provenance: original Fuzion code.
"""
import json
import os
import sys
import time

import bpy

ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []


def parse_args():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--engine', default='BLENDER_EEVEE',
                    help="render engine id (Goo Engine's real-time engine is BLENDER_EEVEE)")
    ap.add_argument('--samples', type=int, default=1)
    return ap.parse_args(ARGV)


def replace_stand_in_nodes(report):
    for mat in bpy.data.materials:
        if not mat.node_tree:
            continue
        nt = mat.node_tree
        for node in list(nt.nodes):
            if node.bl_idname in ('ShaderNodeTwirl',) or node.name != 'Twirl':
                continue
            if not hasattr(bpy.types, 'ShaderNodeTwirl'):
                raise SystemExit('This build has no ShaderNodeTwirl: run the script with Goo Engine.')
            new = nt.nodes.new('ShaderNodeTwirl')
            new.location = node.location
            for name in ('Vector', 'Center', 'Amount'):
                old_in = node.inputs.get(name)
                if old_in is None:
                    continue
                if hasattr(old_in, 'default_value'):
                    try:
                        new.inputs[name].default_value = old_in.default_value
                    except (TypeError, ValueError):
                        pass
                for link in old_in.links:
                    nt.links.new(link.from_socket, new.inputs[name])
            old_out = node.outputs.get('Vector')
            if old_out is not None:
                for link in list(old_out.links):
                    nt.links.new(new.outputs['Vector'], link.to_socket)
            report.setdefault('replaced_nodes', []).append(f'{mat.name}/{node.name} ({node.bl_idname})')
            nt.nodes.remove(node)
            new.name = 'Twirl'


def pin_settings(scene, engine, samples, report):
    try:
        scene.render.engine = engine
    except TypeError as e:  # the engine enum is dynamic; Blender names the valid ids in the error
        raise SystemExit(f'render engine {engine} not available in this build: {e}')
    scene.render.film_transparent = False
    scene.render.use_motion_blur = False
    if hasattr(scene.render, 'filter_size'):
        scene.render.filter_size = 0.0
    ee = getattr(scene, 'eevee', None)
    for attr, value in (('taa_render_samples', samples), ('use_bloom', False), ('use_gtao', False),
                        ('use_ssr', False), ('use_motion_blur', False), ('use_volumetric_lights', False)):
        if ee is not None and hasattr(ee, attr):
            setattr(ee, attr, value)
    # Blender dithers 8-bit output by default (dither_intensity 1.0): black pixels
    # become 0 or 1 at random. That is invisible but, near black, it is a large
    # OKLab difference (one sRGB step above 0 is dE_OK x100 = 6.7), and neither
    # the analytic reference nor Krom dithers. Parity renders are not dithered.
    if hasattr(scene.render, 'dither_intensity'):
        scene.render.dither_intensity = 0.0
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.render.image_settings.color_depth = '8'
    report['dither_intensity'] = getattr(scene.render, 'dither_intensity', None)
    report['engine'] = engine
    report['samples'] = samples
    report['view_transform'] = scene.view_settings.view_transform
    report['resolution'] = [scene.render.resolution_x * scene.render.resolution_percentage // 100,
                            scene.render.resolution_y * scene.render.resolution_percentage // 100]


def png_to_ppm(png, ppm):
    img = bpy.data.images.load(png, check_existing=False)
    w, h = img.size
    px = [0.0] * (w * h * img.channels)
    img.pixels.foreach_get(px)
    ch = img.channels
    import numpy as np  # bundled with Blender / Goo Engine
    a = np.asarray(px, dtype=np.float64).reshape(h, w, ch)[::-1, :, :3]  # Blender stores the bottom row first
    data = np.clip(a * 255.0 + 0.5, 0, 255).astype(np.uint8)
    with open(ppm, 'wb') as f:
        f.write(f'P6\n{w} {h}\n255\n'.encode('ascii'))
        f.write(data.tobytes())
    bpy.data.images.remove(img)


def main():
    args = parse_args()
    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    scene = bpy.context.scene
    report = {
        'blend': bpy.data.filepath,
        'scene': scene.name,
        'blender': {'version_string': bpy.app.version_string,
                    'build_hash': bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes)
                    else str(bpy.app.build_hash),
                    'is_goo_engine': hasattr(bpy.types, 'ShaderNodeShaderInfo')},
    }
    replace_stand_in_nodes(report)
    pin_settings(scene, args.engine, args.samples, report)
    scene.render.filepath = out
    t = time.time()
    bpy.ops.render.render(write_still=True)
    report['render_seconds'] = round(time.time() - t, 3)
    png_to_ppm(out, out + '.ppm')
    report['png'] = out
    report['ppm'] = out + '.ppm'
    with open(out + '.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    print('[fuzion-goo-reference] ' + json.dumps(report))


main()
