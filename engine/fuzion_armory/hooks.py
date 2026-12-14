"""Fuzion's exporter hooks, called by Armory through node_meta.EXTENSION_HOOKS
(SDK patches 0007 and 0008).

    export_light      adds Goo light values to lights (projects with lit-node
                      materials only) and reports lights Armory will not light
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
                      materials (SDK patch 0014, C18; cameras.py)
    register_ui, unregister_ui  the C18 project settings and the Fuzion panel
                      (SDK patch 0014)

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import bpy

import arm.assets as assets
import arm.log as log
import arm.utils

from . import cameras, lighting, lights, litnodes, worlds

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
        for msg in lights.scene_light_warnings(exporter.scene, arm.utils.get_rp(),
                                               bpy.data.worlds['Arm'].world_defs, st['lit']):
            log.warn(msg)
    if st['lit']:
        out_light.update(lights.light_values(light, exporter.scene.eevee.light_threshold))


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
    export, never ignored silently."""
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


def register(node_meta) -> None:
    for name, func in (('export_light', export_light), ('export_world', export_world),
                       ('forward_context', forward_context), ('forward_lighting', forward_lighting),
                       ('max_lights', max_lights), ('cull_modes', cull_modes),
                       ('export_ortho_camera', export_ortho_camera),
                       ('register_ui', cameras.register_ui), ('unregister_ui', cameras.unregister_ui)):
        node_meta.register_extension_hook(name, func)
