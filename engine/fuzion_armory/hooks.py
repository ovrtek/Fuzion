"""Fuzion's exporter hooks, called by Armory through node_meta.EXTENSION_HOOKS
(SDK patches 0007 and 0008).

    export_light      adds Goo light values to lights (projects with lit-node
                      materials only) and reports lights Armory will not light
    export_world      adds a uniform world's colour * strength (same condition)
    forward_context   a lit-node material in a deferred project is drawn in
                      the 'fz_forward' pass (RenderPathDeferred, patch 0009)
    forward_lighting  lights a lit-node material with the Fuzion library

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import bpy

import arm.assets as assets
import arm.log as log
import arm.utils

from . import lighting, lights, litnodes, worlds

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


def forward_lighting(con_mesh, parse_opacity) -> bool:
    import arm.material.mat_state as mat_state
    if not litnodes.is_lit_node(mat_state.material):
        return False
    lighting.write_forward_lighting(con_mesh, parse_opacity)
    return True


def register(node_meta) -> None:
    for name, func in (('export_light', export_light), ('export_world', export_world),
                       ('forward_context', forward_context), ('forward_lighting', forward_lighting)):
        node_meta.register_extension_hook(name, func)
