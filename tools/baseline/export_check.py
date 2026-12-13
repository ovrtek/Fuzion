"""Checks that every file an exported Armory scene refers to was written.

Armory's exporter writes each scene to compiled/Assets/<scene>.json|.arm, and
the files it refers to beside it: meshes and baked actions under
compiled/Assets/meshes, material shader data and GLSL under compiled/Shaders,
and world-probe data under compiled/Assets/envmaps. (A world's own
environment texture is not checked: it can come from anywhere in the
project.) When one of them is
missing, Iron cannot finish loading the scene: Kha only traces
"Could not load blob(s)" and the game never starts, with no exception (the
Windows hang of round 3, Fuzion H1). This finds that at export time.

Only the standard library and armpack_read are used, so it runs in any
Python 3, inside Blender or not.

Provenance: original Fuzion code.
"""
import json
import os

import armpack_read

SHADER_KEYS = ('vertex_shader', 'fragment_shader', 'geometry_shader', 'tesscontrol_shader', 'tesseval_shader')


def load(path):
    if path.endswith('.json'):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return armpack_read.read_file(path)


def data_file(folder, ref):
    """The file for a "<file>/<name>" reference, or None when the data is inline.

    JSON builds name the file with its extension ("mesh_Crate.json/Crate");
    binary builds leave it off ("mesh_Crate/Crate") and Iron adds ".arm".
    """
    if not isinstance(ref, str) or '/' not in ref:
        return None
    name = ref.split('/', 1)[0]
    if not os.path.splitext(name)[1]:
        name += '.arm'
    return os.path.join(folder, name)


def action_file(folder, name):
    if not os.path.splitext(name)[1]:
        name += '.arm'
    return os.path.join(folder, name)


def shader_contexts(data):
    """Shader contexts of a shader-data file: a list under shader_datas, or one at top level."""
    if isinstance(data, dict) and 'shader_datas' in data:
        for sd in data['shader_datas'] or []:
            for c in sd.get('contexts') or []:
                yield sd.get('name'), c
    elif isinstance(data, dict) and 'contexts' in data:
        for c in data['contexts'] or []:
            yield data.get('name'), c


def walk_objects(objs):
    for o in objs or []:
        yield o
        yield from walk_objects(o.get('children'))


def scene_files(assets):
    for f in sorted(os.listdir(assets)):
        if f.endswith(('.json', '.arm')) and os.path.isfile(os.path.join(assets, f)):
            yield os.path.join(assets, f)


def missing_references(build_dir):
    """Returns (checked, missing): how many references were checked and the
    ones whose file does not exist, as "<referring file>: <path>" strings
    relative to build_dir."""
    compiled = os.path.join(build_dir, 'compiled')
    assets = os.path.join(compiled, 'Assets')
    meshes = os.path.join(assets, 'meshes')
    shaders = os.path.join(compiled, 'Shaders')
    envmaps = os.path.join(assets, 'envmaps')
    missing = []
    checked = 0
    shader_data_files = set()

    def need(owner, path):
        nonlocal checked
        checked += 1
        if not os.path.isfile(path):
            missing.append(f'{os.path.relpath(owner, build_dir)}: {os.path.relpath(path, build_dir)}')

    if not os.path.isdir(assets):
        return 0, ['compiled/Assets does not exist']
    for scene_path in scene_files(assets):
        scene = load(scene_path)
        if not isinstance(scene, dict) or 'objects' not in scene:
            continue
        for o in walk_objects(scene.get('objects')):
            if o.get('type') == 'mesh_object':
                f = data_file(meshes, o.get('data_ref'))
                if f:
                    need(scene_path, f)
            for key in ('bone_actions', 'object_actions'):
                for a in o.get(key) or []:
                    need(scene_path, action_file(meshes, a))
        for m in scene.get('material_datas') or []:
            f = data_file(shaders, m.get('shader'))
            if f:
                need(scene_path, f)
                shader_data_files.add(f)
        for w in scene.get('world_datas') or []:
            probe = w.get('probe') or {}
            if probe.get('irradiance'):
                name = probe['irradiance']
                need(scene_path, os.path.join(envmaps, name if os.path.splitext(name)[1] else name + '.arm'))
            if probe.get('radiance'):
                base, ext = os.path.splitext(probe['radiance'])
                need(scene_path, os.path.join(envmaps, probe['radiance']))
                for i in range(int(probe.get('radiance_mipmaps') or 0)):
                    need(scene_path, os.path.join(envmaps, f'{base}_{i}{ext}'))
    if os.path.isdir(shaders):
        for f in sorted(os.listdir(shaders)):
            if f.endswith(('_data.json', '_data.arm')) or f in ('shader_datas.json', 'shader_datas.arm'):
                shader_data_files.add(os.path.join(shaders, f))
    for sdf in sorted(shader_data_files):
        if not os.path.isfile(sdf):
            continue
        for _, c in shader_contexts(load(sdf)):
            for key in SHADER_KEYS:
                if c.get(key):
                    need(sdf, os.path.join(shaders, c[key] + '.glsl'))
    return checked, missing
