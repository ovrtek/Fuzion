#!/usr/bin/env python3
"""Measures stock defect C23 for the C23 design proposal
(docs/phase3/C23_PROPOSAL.md). Investigation only: it changes nothing in any
SDK or project, and it runs no SDK binary.

For each kind of world and each relevant render-path setting it runs stock
Armory's own code, from the given SDK copy:

  - make_world.build(): the world shader and the probe files Armory writes
    (write_probes.write_color_irradiance runs for real and writes a small
    JSON into this script's own scratch project; render_envmap, which
    renders the world with Blender, and write_probes.write_probes, which runs
    cmft and kraffiti, are replaced by stubs that record their arguments:
    whether Armory would write a radiance map is the stub's write_radiance
    argument, exactly as Armory passes it);
  - ArmoryExporter.post_export_world(): the world's probe as the exporter
    writes it into the scene file.

and records for each world whether the probe names a radiance map that
build() does not write (C23: Iron's Probe then never finishes loading,
WorldData.hx). It also evaluates, without changing any SDK file, the
condition the proposal's smallest fix would use (name a radiance map only if
the world is not on the `_EnvCol` path) and checks that it names exactly the
maps that are written, in every case.

  python tools/investigations/c23_radiance_reference.py --sdk <stock SDK copy> --out <new dir>
  (needs Blender as a Python module, or: blender -b -P <this> -- --sdk ... --out ...)

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import argparse
import contextlib
import json
import os
import shutil
import sys

# world kinds: (name, film transparent, how the world is built)
WORLDS = (
    ('background_node', False, 'nodes'),           # the Background node, World Output linked (control)
    ('sky_nishita', False, 'sky'),                 # a Sky Texture world (control)
    ('no_nodes', False, 'no_nodes'),               # use_nodes off: bpy.data.worlds.new()'s default
    ('output_unlinked', False, 'unlinked'),        # nodes on, World Output's Surface not linked
    ('no_output_node', False, 'no_output'),        # nodes on, no World Output node
    ('film_transparent', True, 'nodes'),           # Film > Transparent, Background node world
    ('film_transparent_sky', True, 'sky'),         # Film > Transparent, Sky Texture world
)
# render-path settings: (name, material model, irradiance, radiance)
SETTINGS = (
    ('full_irr_rad', 'Full', True, True),           # Armory's default
    ('full_irr_norad', 'Full', True, False),        # the documented workaround: Radiance off
    ('full_noirr_rad', 'Full', False, True),        # Irradiance off
    ('mobile_irr_rad', 'Mobile', True, True),
    ('solid_irr_rad', 'Solid', True, True),
)


def register_armory(sdk, out):
    import addon_utils
    import bpy
    addons_dir = os.path.join(out, 'scripts', 'addons')
    os.makedirs(addons_dir, exist_ok=True)
    shutil.copy(os.path.join(sdk, 'armory.py'), os.path.join(addons_dir, 'armory.py'))
    sys.path.insert(0, addons_dir)
    os.environ['ARMSDK'] = sdk
    addon_utils.enable('armory', default_set=True, persistent=True, handle_error=None)
    # Before sdk_path is set: its update starts Armory, which chmods the SDK's
    # binaries on Linux and macOS (H6). This script must not touch the SDK.
    sys.modules['armory'].apply_unix_permissions = lambda s: None
    bpy.context.preferences.addons['armory'].preferences.sdk_path = sdk
    sys.modules['armory'].restart_armory(bpy.context)
    import arm.props
    import arm.utils
    if 'Arm' not in bpy.data.worlds:
        arm.props.create_wrd()
    arm.utils.check_default_props()


def build_world(bpy, name, how):
    w = bpy.data.worlds.new('W_' + name)
    w.color = (0.2, 0.3, 0.4)
    w.use_fake_user = True  # build() exports worlds with a fake user or assigned to an exported scene
    if how == 'no_nodes':
        w.use_nodes = False
        return w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes.get('Background')
    out = nt.nodes.get('World Output')
    bg.inputs['Color'].default_value = (0.2, 0.3, 0.4, 1.0)
    if how == 'sky':
        sky = nt.nodes.new('ShaderNodeTexSky')
        sky.sky_type = 'NISHITA'
        nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    elif how == 'unlinked':
        for link in list(out.inputs['Surface'].links):
            nt.links.remove(link)
    elif how == 'no_output':
        nt.nodes.remove(out)
    return w


def run(sdk, out):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    proj = os.path.join(out, 'c23_project')
    os.makedirs(proj, exist_ok=True)
    register_armory(sdk, out)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(proj, 'c23_worlds.blend'))
    import arm.make_world as make_world
    import arm.utils
    import arm.write_probes as write_probes
    from arm.exporter import ArmoryExporter

    calls = {}

    def render_envmap(target_dir, world):  # stub: Blender would render the world here
        calls.setdefault(world.name, {})['render_envmap'] = True
        return 'env_' + arm.utils.safestr(world.name) + '.jpg'

    def write_probes_stub(image_filepath, disable_hdr, from_srgb, cached_num_mips, arm_radiance=True):
        base = os.path.basename(image_filepath).rsplit('.', 1)[0]
        calls.setdefault(base, {})['write_probes'] = {'write_radiance': bool(arm_radiance),
                                                      'disable_hdr': bool(disable_hdr)}
        return 8  # cmft's mip count for a 512 x 256 map; only its presence matters here

    write_probes.render_envmap = render_envmap
    write_probes.write_probes = write_probes_stub
    write_probes.setup_envmap_render = contextlib.nullcontext
    write_probes.check_last_cmft_time = lambda: None
    os.chdir(arm.utils.get_fp())

    scene = bpy.context.scene
    rpdat = arm.utils.get_rp()
    result = {'blender': bpy.app.version_string, 'sdk': sdk, 'cases': {}}
    for sname, model, irr, rad in SETTINGS:
        for wname, transparent, how in WORLDS:
            for w in [w for w in bpy.data.worlds if w.name != 'Arm']:
                bpy.data.worlds.remove(w)
            calls.clear()
            rpdat.arm_material_model = model
            rpdat.arm_irradiance = irr
            rpdat.arm_radiance = rad
            scene.render.film_transparent = transparent
            world = build_world(bpy, wname, how)
            scene.world = world
            make_world.build()
            out_world = {'name': arm.utils.safestr(world.name)}
            ArmoryExporter.post_export_world(world, out_world)
            probe = out_world.get('probe', {})
            named = probe.get('radiance')
            # the radiance map build() writes: write_probes with write_radiance,
            # for the map render_envmap wrote; its name is <map>_radiance.<ext>
            written = None
            for base, c in calls.items():
                wp = c.get('write_probes')
                if wp and wp['write_radiance']:
                    written = base + '_radiance' + ('.jpg' if wp['disable_hdr'] else '.hdr')
            envcol = '_EnvCol' in world.world_defs
            fix_named = named if (named and not envcol) else None
            result['cases'][f'{sname}/{wname}'] = {
                'settings': {'material_model': model, 'irradiance': irr, 'radiance': rad,
                             'film_transparent': transparent},
                'world_defs': world.world_defs,
                'global_defs': bpy.data.worlds['Arm'].world_defs,
                'irradiance_named': probe.get('irradiance'),
                'radiance_named': named,
                'radiance_mipmaps': probe.get('radiance_mipmaps'),
                'radiance_written': written,
                'c23': bool(named) and named != written,
                'smallest_fix': {'radiance_named': fix_named, 'consistent': fix_named == written},
            }
    result['active_scene'] = active_scene_check(bpy, make_world, rpdat)
    with open(os.path.join(out, 'c23_radiance_reference.json'), 'w', encoding='utf-8') as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
    return result


def active_scene_check(bpy, make_world, rpdat):
    """make_world.build_node_tree reads Film > Transparent from
    bpy.context.scene, the scene open in Blender at export, for every world.
    Two scenes, A with Film > Transparent and a Background-node world, B
    opaque with a Sky Texture world; build() runs once with each scene
    active and records both worlds' defines."""
    for w in [w for w in bpy.data.worlds if w.name != 'Arm']:
        bpy.data.worlds.remove(w)
    rpdat.arm_material_model, rpdat.arm_irradiance, rpdat.arm_radiance = 'Full', True, True
    sa = bpy.context.scene
    sb = bpy.data.scenes.new('C23_B') if 'C23_B' not in bpy.data.scenes else bpy.data.scenes['C23_B']
    sa.render.film_transparent, sb.render.film_transparent = True, False
    sa.world, sb.world = build_world(bpy, 'scene_a_transparent', 'nodes'), build_world(bpy, 'scene_b_sky', 'sky')
    for s in (sa, sb):
        s.arm_export = True
    found = {}
    for active in (sa, sb):
        with bpy.context.temp_override(scene=active):
            make_world.build()
            found[f'{active.name} active'] = {w.name: w.world_defs for w in (sa.world, sb.world)}
    return {'scene_a': {'name': sa.name, 'film_transparent': True, 'world': sa.world.name},
            'scene_b': {'name': sb.name, 'film_transparent': False, 'world': sb.world.name},
            'world_defs_by_active_scene': found}


def main(argv=None):
    if argv is None:
        argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--sdk', required=True, help='a stock ArmorySDK copy (only read)')
    ap.add_argument('--out', required=True, help='a new, empty folder')
    args = ap.parse_args(argv)
    sdk, out = os.path.abspath(args.sdk), os.path.abspath(args.out)
    if os.path.isdir(out) and os.listdir(out):
        ap.error(f'{out} is not empty')
    os.makedirs(out, exist_ok=True)
    r = run(sdk, out)
    print(f"Blender {r['blender']}")
    print(f"{'case':42s} {'world defs':16s} {'radiance named':30s} {'written':30s} C23  fix")
    for case, d in r['cases'].items():
        print(f"{case:42s} {d['world_defs']:16s} {str(d['radiance_named']):30s} {str(d['radiance_written']):30s} "
              f"{'YES' if d['c23'] else 'no ':4s} {'ok' if d['smallest_fix']['consistent'] else 'MISMATCH'}")
    for active, defs in r['active_scene']['world_defs_by_active_scene'].items():
        print(f"{active}: " + ', '.join(f'{w} {d!r}' for w, d in defs.items()))
    bad = [c for c, d in r['cases'].items() if not d['smallest_fix']['consistent']]
    print(f"C23 in {sum(d['c23'] for d in r['cases'].values())} of {len(r['cases'])} cases; "
          f"smallest fix consistent in {len(r['cases']) - len(bad)} of {len(r['cases'])}")
    return 1 if bad else 0


if __name__ == '__main__':
    code = main()
    sys.stdout.flush()
    os._exit(code)  # Blender as a Python module can hang on exit after Armory was registered
