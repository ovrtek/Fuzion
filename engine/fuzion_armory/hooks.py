"""Fuzion's exporter hooks, called by Armory through node_meta.EXTENSION_HOOKS
(SDK patches 0007 and 0008).

    export_light      adds Goo light values to lights (projects with lit-node
                      materials only) and their light groups (projects with a
                      Shader Info node, gate 2b, D26), and reports lights
                      Armory will not light, material light groups Goo would
                      apply to BSDF lighting (every project, D27, M3) and
                      stale stored group bits (D26)
    export_world      adds a uniform world's colour * strength (same condition)
    forward_context   a lit-node material in a deferred project is drawn in
                      the 'fz_forward' pass (RenderPathDeferred, patch 0009)
    forward_lighting  lights a lit-node material with the Fuzion library
    max_lights        projects with lit-node materials use the render path's
                      Max Lights without the shadow-map atlas (SDK patch
                      0012, D13)
    cull_modes        lit-node materials are culled as Goo culls them: the
                      camera passes by Backface Culling, shadow maps never
                      (SDK patch 0013, D15)
    export_ortho_camera  corrects orthographic cameras' planes (D16) and lens
                      shift (D17) when the project opts in and has Goo-node
                      materials (SDK patch 0014, C18; cameras.py), and marks
                      them for the full-screen World pass (C20, D19 and D20;
                      SDK patch 0016, orthoworld.py)
    world_contexts    the full-screen World pass's shader context for each
                      world (C20, same condition; SDK patch 0016)
    register_ui, unregister_ui  the C18 and C20 project settings and the
                      Fuzion panel (SDK patch 0014)
    material_signature  the light-group key of a material's Shader Info
                      nodes, appended to its signatures so a change of the
                      project's light groups rebuilds it (SDK patch 0018,
                      F3-A; nodes/shader_info.py)
    material_recache  with Batch Materials on: where that key changed since
                      the material's last export (SDK patch 0018, F3A-8)

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import json

import bpy

import arm.assets as assets
import arm.log as log
import arm.utils

from . import cameras, groups, lighting, lights, litnodes, orthoworld, worlds
from .nodes import shader_info

DEFINE_FORWARD = 'rp_fuzion_forward'


def _state(exporter) -> dict:
    st = getattr(exporter, '_fuzion_state', None)
    if st is None:
        st = {'lit': litnodes.project_has_lit_nodes(), 'reported': False}
        exporter._fuzion_state = st
    return st


def export_light(exporter, light, out_light) -> None:
    st = _state(exporter)
    if not st['reported']:
        st['reported'] = True
        rpdat = arm.utils.get_rp()
        for msg in lights.scene_light_warnings(exporter.scene, rpdat, bpy.data.worlds['Arm'].world_defs, st['lit']):
            log.warn(msg)
        # D27: every project, informational only (nothing exported changes)
        for msg in groups.m3_warnings(exporter.scene, bool(getattr(rpdat, 'rp_shadows', False))):
            log.warn(msg)
        # D26: once per project (its first exported scene with lights)
        if exporter.scene == groups.first_scene_with_lights():
            msgs, stored = groups.project_warnings()
            if stored and (stored['lights'] or stored['owners']):
                log.info('Fuzion: stored light-group bits read (D26; compared only, never used for shading): '
                         + json.dumps(stored, sort_keys=True))
            for msg in msgs:
                log.warn(msg)
    if st['lit']:
        out_light.update(lights.light_values(light, exporter.scene.eevee.light_threshold))
        if 'info' not in st:
            st['info'] = groups.project_has_shader_info()
        if st['info']:
            out_light.update(lights.group_values(light, groups.current()[0]))


def export_world(exporter, world, out_world) -> None:
    if not _state(exporter)['lit']:
        return
    rgb = worlds.uniform_world_lighting(world)
    if rgb is not None:
        out_world['fz_ambient_r'], out_world['fz_ambient_g'], out_world['fz_ambient_b'] = rgb


def forward_context(material) -> bool:
    if litnodes.is_lit_node(material):
        assets.add_khafile_def(DEFINE_FORWARD)
        return True
    return False


_SIDES_REPORTED = set()


def forward_lighting(con_mesh, parse_opacity) -> bool:
    import arm.material.mat_state as mat_state
    mat = mat_state.material
    if not litnodes.is_lit_node(mat):
        return False
    lighting.write_forward_lighting(con_mesh, parse_opacity)
    # D15: Backface Culling decides (cull_modes); say so once per export where
    # Armory's own Two-Sided setting says otherwise, since it is not used
    key = (mat.name, id(mat_state.mat_users))
    if key not in _SIDES_REPORTED and bool(mat.use_backface_culling) == bool(mat.arm_two_sided) \
            and arm.utils.get_rp().arm_culling:
        _SIDES_REPORTED.add(key)
        log.info(f'Fuzion: material "{mat.name}" is a lit-node material, so Goo Engine\'s Backface Culling '
                 f'({"on: back faces culled" if mat.use_backface_culling else "off: both sides drawn"}) decides '
                 f'how it is drawn, not Armory\'s Two-Sided ({"on" if mat.arm_two_sided else "off"}); '
                 f'its shadows are cast by both sides, as in Goo')
    return True


def cull_modes(material):
    """Goo's culling for lit-node materials (D15): the camera sees back faces
    unless Backface Culling is on (Armory's Two-Sided is not used), and
    shadow maps are drawn from both sides whatever the setting (Goo's legacy
    EEVEE shadow pass never culls). Other materials: None, Armory's own."""
    if not litnodes.is_lit_node(material):
        return None
    return {'camera': 'clockwise' if material.use_backface_culling else 'none', 'shadowmap': 'none'}


def max_lights() -> bool:
    return litnodes.project_has_lit_nodes()


def export_ortho_camera(exporter, camera, proj, out_camera) -> None:
    """C18 (D16, D17): both settings default off; honoured only in projects
    with Goo-node materials. Every correction is logged, and settings that
    are on in a project without Goo-node materials are reported once per
    export, never ignored silently. C20 (D19, D20): marks the camera for the
    full-screen World pass, under its own setting (ortho_world_camera)."""
    ortho_world_camera(exporter, camera, out_camera)
    settings = cameras.project_settings()
    if not any(settings.values()):
        return
    st = _state(exporter)
    if 'goo' not in st:
        st['goo'] = litnodes.project_has_goo_nodes()
    changes = cameras.correct(camera, proj, out_camera, settings, st['goo'])
    if changes:
        log.info(cameras.describe(out_camera.get('name', camera.name), changes))
    elif not st['goo'] and not st.get('c18_declined'):
        st['c18_declined'] = True
        log.info(cameras.declined_note(settings))


def _ortho_world_active():
    """(active, goo_nodes, world_background) for the C20 setting: active only
    when it is on, the project has Goo-node materials and the render path
    draws the World background (D20); None when the setting is off."""
    if not orthoworld.read_setting(bpy.data.worlds.get('Arm')):
        return None
    goo = litnodes.project_has_goo_nodes()
    background = orthoworld.world_background(arm.utils.get_rp())
    return goo and background, goo, background


def ortho_world_camera(exporter, camera, out_camera) -> None:
    """C20: marks an orthographic scene camera (this hook is never reached
    for perspective or viewport cameras) so the render paths draw the world's
    full-screen context for it. Declines, with a note, as world_contexts does."""
    st = _state(exporter)
    if 'c20' not in st:
        st['c20'] = _ortho_world_active()
    if st['c20'] is None:
        return
    active, goo, background = st['c20']
    if active:
        out_camera[orthoworld.FIELD] = True
        log.info(f'Fuzion: orthographic camera "{out_camera.get("name", camera.name)}" draws the World background '
                 f'with the full-screen pass (C20; project setting {orthoworld.LABEL})')
    elif not st.get('c20_declined'):
        st['c20_declined'] = True
        log.info(orthoworld.declined_note(goo, background))


def world_contexts(world, shader_context):
    """C20: the '_fz_ortho' context of a world's shader data (orthoworld.py),
    its vertex shader file, the khafile define for the run-time pass and a
    world define, so Armory rewrites shader_datas.arm when the setting
    changes. None (stock: the world's own context only) unless active and
    an exported scene has an orthographic camera."""
    state = _ortho_world_active()
    if state is None or not state[0] or not orthoworld.project_has_ortho_camera(bpy.data):
        return None
    try:
        text = orthoworld.vertex_shader(list(shader_context.vert.outs))
    except ValueError as e:
        log.warn(f'Fuzion: world "{world.name}": {e}; orthographic cameras keep Armory\'s sky dome for it (C20)')
        return None
    ctx = orthoworld.ortho_context(shader_context.data)
    import os
    path = os.path.join(arm.utils.get_fp_build(), 'compiled', 'Shaders', ctx['vertex_shader'] + '.glsl')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    assets.add_khafile_def(orthoworld.DEFINE)
    wrd = bpy.data.worlds['Arm']
    if orthoworld.WORLD_DEF not in wrd.world_defs:
        wrd.world_defs += orthoworld.WORLD_DEF
    return [ctx]


def register(node_meta) -> None:
    for name, func in (('export_light', export_light), ('export_world', export_world),
                       ('forward_context', forward_context), ('forward_lighting', forward_lighting),
                       ('max_lights', max_lights), ('cull_modes', cull_modes),
                       ('export_ortho_camera', export_ortho_camera), ('world_contexts', world_contexts),
                       ('register_ui', cameras.register_ui), ('unregister_ui', cameras.unregister_ui),
                       ('material_signature', shader_info.group_signature),
                       ('material_recache', shader_info.group_recache)):
        node_meta.register_extension_hook(name, func)
