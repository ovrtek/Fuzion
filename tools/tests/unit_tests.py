#!/usr/bin/env python3
"""Fuzion Engine - unit tests that need neither Blender nor an Armory SDK.

    python tools/tests/unit_tests.py            # or: python -m unittest tools/tests/unit_tests.py

Covers the Fuzion extension package contract, the Twirl maths, the patch
series' scope and content, the ArmPack reader, the C10 field table parser,
the env-map metadata comparison, and the parity image tools. Tests that need
numpy are skipped when it is missing.
"""
import contextlib
import hashlib
import math
import importlib
import importlib.util
import io
import json
import os
import re
import shutil
import sys
import tempfile
import time
import types
import unittest

sys.dont_write_bytecode = True  # keep engine/ and tools/ free of __pycache__

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'engine'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'parity'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'baseline'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'tests', 'iron_loader'))
sys.path.insert(0, HERE)  # run_tests, for the tests of its comparison helpers

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

# sha256 of the fz_twirl code as the exporter emits it (header stripped). When
# the shader changes, update fz_twirl_py below to match it, then this value.
FZ_TWIRL_CODE_SHA256 = '7dd6d7bf0b79ebb7c1e13495e7408fac398f43174a59a9b9876661e5ffc7ace7'


def fz_twirl_py(x, y, z, cx, cy, amount):
    """Line-by-line transliteration of glsl/fz_twirl.glsl (rotation-matrix form)."""
    dx, dy = x - cx, y - cy
    a = np.hypot(dx, dy) * amount
    s, k = np.sin(a), np.cos(a)
    return cx + (k * dx - s * dy), cy + (s * dx + k * dy), z


def install_armory_stubs():
    """Minimal stand-ins for the Armory modules (and the parts of bpy) the
    extension imports. Returns the stub modules by name."""
    arm = types.ModuleType('arm')
    material = types.ModuleType('arm.material')
    cycles = types.ModuleType('arm.material.cycles')
    cycles.get_vector_input = lambda node, names: node.inputs_glsl[names[0]]
    cycles.get_value_input = lambda node, names: node.inputs_glsl[names[0]]
    mat_state = types.ModuleType('arm.material.mat_state')

    class EmissionType:  # values as arm/material/mat_state.py
        NO_EMISSION, SHADELESS, SHADED = 0, 1, 2
    mat_state.EmissionType = EmissionType
    mat_state.emission_type = EmissionType.NO_EMISSION
    mat_state.material = None
    log = types.ModuleType('arm.log')
    log.warnings = []
    log.warn = log.warnings.append
    log.infos = []
    log.info = log.infos.append
    assets = types.ModuleType('arm.assets')
    assets.khafile_defs = []
    assets.add_khafile_def = assets.khafile_defs.append
    utils = types.ModuleType('arm.utils')
    # make_mesh.draws_back_faces (SDK patch 0013); tests set or delete it
    make_mesh = types.ModuleType('arm.material.make_mesh')
    arm.material, arm.log, arm.assets, arm.utils = material, log, assets, utils
    material.cycles, material.mat_state, material.make_mesh = cycles, mat_state, make_mesh
    mods = {'arm': arm, 'arm.material': material, 'arm.material.cycles': cycles, 'arm.material.mat_state': mat_state,
            'arm.material.make_mesh': make_mesh, 'arm.log': log, 'arm.assets': assets, 'arm.utils': utils}
    if 'bpy' not in sys.modules or getattr(sys.modules['bpy'], '__fuzion_stub__', False):
        bpy = types.ModuleType('bpy')
        bpy.__fuzion_stub__ = True
        bpy.data = types.SimpleNamespace(worlds={'Arm': types.SimpleNamespace(world_defs='')}, materials=[])
        mods['bpy'] = bpy
    sys.modules.update(mods)
    return mods


def import_extension():
    """Imports engine/fuzion_armory afresh against the Armory stand-ins."""
    stubs = install_armory_stubs()
    for m in [m for m in sys.modules if m.startswith('fuzion_armory')]:
        del sys.modules[m]
    return importlib.import_module('fuzion_armory'), stubs


PATCH_0015 = '0015-Let-extensions-handle-a-node-type-only-where-a-condition-holds-Fuzion-D18.patch'


def patch_post_image(text, hunk):
    """The new-side lines of a patch hunk (context and added lines), as text."""
    hunks = re.split(r'^@@ .*@@.*$', text, flags=re.M)[1:]
    lines = hunks[hunk].split('\n')
    out = []
    for ln in lines:
        if ln.startswith('-- ') or ln == '--':  # the format-patch signature
            break
        if ln.startswith(' ') or ln.startswith('+'):
            out.append(ln[1:])
        elif ln == '':
            out.append('')
    return '\n'.join(out)


def patch_file_section(text, path):
    """The part of a format-patch text that changes `path` (its diff header
    and hunks), so hunk numbers count within that file."""
    parts = re.split(r'^(?=diff --git )', text, flags=re.M)
    found = [p for p in parts if p.startswith(f'diff --git a/{path} b/{path}')]
    if len(found) != 1:
        raise ValueError(f'{path}: {len(found)} sections in the patch')
    return found[0]


def patched_node_meta(all_nodes=None):
    """The functions SDK patch 0015 leaves in arm/material/node_meta.py,
    executed from the patch text itself (get_node_meta, EXTENSION_NODES,
    EXTENSION_CONDITIONS, register_extension_node, _extension_applies,
    is_extension_node, extension_condition_signature), with stand-ins for
    the rest of the module."""
    from typing import Any, Callable, Optional
    with open(os.path.join(REPO, 'sdk', 'patches', PATCH_0015), encoding='utf-8') as f:
        text = patch_file_section(f.read(), 'armory/blender/arm/material/node_meta.py')
    get_meta = 'def get_node_meta(node):\n' + patch_post_image(text, 0)
    rest = patch_post_image(text, 1)
    rest = rest[rest.index('EXTENSION_NODES:'):rest.index('# Exporter hooks')]

    class MaterialNodeMeta:
        def __init__(self, parse_func, compute_dxdy_variants='D'):
            self.parse_func, self.compute_dxdy_variants = parse_func, compute_dxdy_variants
    ns = {'Any': Any, 'Callable': Callable, 'Optional': Optional, 'MaterialNodeMeta': MaterialNodeMeta,
          'bpy': types.SimpleNamespace(types=types.SimpleNamespace(Node=object)),
          'ALL_NODES': dict(all_nodes or {'BSDF_DIFFUSE': MaterialNodeMeta('stock diffuse')})}
    exec(compile(get_meta + '\n' + rest, PATCH_0015, 'exec'), ns)  # noqa: S102 - the repository's own patch
    ns['ComputeDXDYVariant'] = types.SimpleNamespace(ALWAYS='A', NEVER='N', DYNAMIC='D')
    return types.SimpleNamespace(**ns)


class ExtensionPackage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pkg, _ = import_extension()
        cls.glsl = importlib.import_module('fuzion_armory.glsl')

    def test_register_material_nodes(self):
        registered = {}

        class FakeMeta:
            def __init__(self, parse_func, compute_dxdy_variants):
                self.parse_func, self.dxdy = parse_func, compute_dxdy_variants

        node_meta = types.SimpleNamespace(
            ComputeDXDYVariant=types.SimpleNamespace(ALWAYS='A', NEVER='N', DYNAMIC='D'),
            MaterialNodeMeta=FakeMeta,
            register_extension_node=lambda t, meta: registered.__setitem__(t, meta))
        self.pkg.register_material_nodes(node_meta)
        # An SDK without patch 0015 (no EXTENSION_CONDITIONS): the conditional
        # Toon BSDF is left to Armory, which treats it as stock does
        self.assertEqual(sorted(registered), ['SHADERINFO', 'SHADERTORGB', 'TWIRL'])
        self.assertEqual(registered['TWIRL'].dxdy, 'D')
        # Shader to RGB is lit: never re-evaluated for bump derivatives
        self.assertEqual(registered['SHADERTORGB'].dxdy, 'N')
        # Shader Info too (gate 2a)
        self.assertEqual(registered['SHADERINFO'].dxdy, 'N')
        self.assertEqual(self.pkg.registered_node_types(), ['TWIRL', 'SHADERTORGB', 'SHADERINFO', 'BSDF_TOON'])

    def test_register_conditional_nodes_with_patch_0015(self):
        nm = patched_node_meta()
        self.pkg.register_material_nodes(nm)
        self.assertEqual(sorted(nm.EXTENSION_NODES), ['BSDF_TOON', 'SHADERINFO', 'SHADERTORGB', 'TWIRL'])
        self.assertEqual(sorted(nm.EXTENSION_CONDITIONS), ['BSDF_TOON'], 'only the Toon BSDF is conditional')
        toon = importlib.import_module('fuzion_armory.nodes.toon')
        self.assertIs(nm.EXTENSION_CONDITIONS['BSDF_TOON'], toon.applies)
        self.assertIs(nm.EXTENSION_NODES['BSDF_TOON'].parse_func, toon.parse_toon)
        self.assertEqual(nm.EXTENSION_NODES['BSDF_TOON'].compute_dxdy_variants, 'D')

    def test_register_hooks(self):
        hooks = {}
        node_meta = types.SimpleNamespace(register_extension_hook=lambda name, f: hooks.__setitem__(name, f))
        self.pkg.register_hooks(node_meta)
        self.assertEqual(sorted(hooks), ['cull_modes', 'export_light', 'export_ortho_camera', 'export_world',
                                         'forward_context', 'forward_lighting', 'material_recache',
                                         'material_signature', 'max_lights', 'register_ui', 'unregister_ui',
                                         'world_contexts'])

    def test_parse_twirl_emits_call_and_function(self):
        added = []
        state = types.SimpleNamespace(curshader=types.SimpleNamespace(add_function=added.append))
        node = types.SimpleNamespace(inputs_glsl={'Vector': 'uv', 'Center': 'vec3(0.5, 0.5, 0.0)', 'Amount': '8.0'})
        from fuzion_armory.nodes import twirl
        expr = twirl.parse_twirl(node, None, state)
        self.assertEqual(expr, 'fz_twirl(uv, vec3(0.5, 0.5, 0.0), 8.0)')
        self.assertEqual(len(added), 1)
        self.assertTrue(added[0].startswith('vec3 fz_twirl('),
                        "Armory de-duplicates functions by the text before '(': the header must be stripped")

    def test_glsl_snippet_is_pinned(self):
        code = self.glsl.load('fz_twirl')
        digest = hashlib.sha256(code.encode('utf-8')).hexdigest()
        self.assertEqual(digest, FZ_TWIRL_CODE_SHA256,
                         'glsl/fz_twirl.glsl changed: update fz_twirl_py in this file to match, then the hash')


@unittest.skipIf(np is None, 'numpy not installed')
class TwirlMaths(unittest.TestCase):
    def test_rotation_form_equals_goo_polar_form(self):
        import references
        rng = np.random.default_rng(1234)
        n = 200000
        x, y, z = rng.uniform(-2, 3, n), rng.uniform(-2, 3, n), rng.uniform(-1, 1, n)
        cx, cy = rng.uniform(0, 1, n), rng.uniform(0, 1, n)
        amount = rng.uniform(-100, 100, n)  # the node's soft range
        fx, fy, fz = fz_twirl_py(x, y, z, cx, cy, amount)
        gx, gy = references.twirl_polar(x, y, cx, cy, amount)
        self.assertLess(float(np.max(np.abs(fx - gx))), 1e-9)
        self.assertLess(float(np.max(np.abs(fy - gy))), 1e-9)
        self.assertTrue(np.array_equal(fz, z), 'Z must pass through')

    def test_centre_is_fixed_point(self):
        fx, fy, _ = fz_twirl_py(np.array([0.5]), np.array([0.5]), np.array([0.0]), 0.5, 0.5, 37.0)
        self.assertEqual((float(fx[0]), float(fy[0])), (0.5, 0.5))

    def test_amount_zero_is_identity(self):
        rng = np.random.default_rng(7)
        x, y = rng.uniform(-1, 2, 1000), rng.uniform(-1, 2, 1000)
        fx, fy, _ = fz_twirl_py(x, y, 0.0, 0.5, 0.5, 0.0)
        self.assertLess(float(np.max(np.abs(fx - x)) + np.max(np.abs(fy - y))), 1e-12)


class PatchSeries(unittest.TestCase):
    def test_patches_touch_only_pinned_files(self):
        import json
        with open(os.path.join(REPO, 'sdk', 'BASE.json'), encoding='utf-8') as f:
            pinned = set(json.load(f)['sha256'])
        pdir = os.path.join(REPO, 'sdk', 'patches')
        patches = sorted(p for p in os.listdir(pdir) if p.endswith('.patch'))
        self.assertGreaterEqual(len(patches), 3)
        for p in patches:
            with open(os.path.join(pdir, p), encoding='utf-8') as f:
                text = f.read()
            touched = set(re.findall(r'^diff --git a/(\S+) b/', text, re.M))
            self.assertTrue(touched, p)
            self.assertLessEqual(touched, pinned, f'{p} touches files without a pinned upstream hash')
            self.assertTrue(text.startswith('From 0000000000000000000000000000000000000000'),
                            f'{p}: regenerate with git format-patch --zero-commit')

    def c10_patch(self):
        with open(os.path.join(REPO, 'sdk', 'patches', '0004-Load-JSON-scene-data-into-typed-arrays-Fuzion-C10.patch'),
                  encoding='utf-8') as f:
            return f.read()

    def test_c10_patch_keeps_armpack_and_converts_json(self):
        text = self.c10_patch()
        self.assertEqual(set(re.findall(r'^diff --git a/(\S+) b/', text, re.M)),
                         {'armory/Sources/iron/data/Data.hx', 'armory/Sources/iron/data/WorldData.hx'})
        # Both JSON entry points go through the converter; ArmPack.decode stays as it was.
        self.assertIn('+\t\t\t\tparsed = s.charAt(0) == "{" ? parseJsonSceneRaw(s) : ArmPack.decode(b.toBytes());', text)
        self.assertIn('+\t\t\t\t\tData.parseJsonSceneRaw(b.toString()) :', text)
        self.assertIn(' \t\t\t\t\tArmPack.decode(b.toBytes());', text)  # context line: unchanged
        self.assertNotRegex(text, r'^-.*ArmPack', 'no ArmPack line removed')
        # The irradiance buffer keeps Iron's layout: 27 coefficients in a 28-float array.
        self.assertIn(' \t\t\t\tvar irr = new Float32Array(28); // Align to mult of 4 - 27->28', text)
        self.assertIn('expected 27', text)

    def test_c10_field_table_kinds(self):
        import iron_loader
        added = '\n'.join(ln[1:] for ln in self.c10_patch().splitlines() if ln.startswith('+') and not ln.startswith('+++'))
        kind, names = iron_loader.parse_patch_rules(added)
        F32, U32, I16, NONE = 0, 1, 2, -1
        self.assertEqual(kind('vertex_arrays', 'values'), I16)
        self.assertEqual(kind('index_arrays', 'values'), U32)
        self.assertEqual(kind('transform', 'values'), F32)
        self.assertEqual(kind('tracks', 'values'), F32)
        self.assertEqual(kind('tracks', 'frames'), U32)
        self.assertEqual(kind('', 'irradiance'), F32)
        self.assertEqual(kind('skin', 'bone_weight_array'), I16)
        self.assertEqual(kind('skin', 'transformsI'), 3)
        self.assertEqual(kind('objects', 'name'), NONE)
        self.assertEqual(len(names), 26)

    def test_c14_patch_adds_an_orthographic_branch_only(self):
        pdir = os.path.join(REPO, 'sdk', 'patches')
        name = next(p for p in os.listdir(pdir) if p.startswith('0010-'))
        with open(os.path.join(pdir, name), encoding='utf-8') as f:
            text = f.read()
        self.assertIn('Fuzion-C14', name)
        self.assertEqual(set(re.findall(r'^diff --git a/(\S+) b/', text, re.M)), {'armory/Sources/iron/object/LightObject.hx'})
        self.assertIn('+\t\t\tvar ortho = camera.data.raw.ortho;', text)
        self.assertIn('+\t\t\tif (ortho != null) {', text)
        # The perspective bounds are kept as they were, one level deeper
        diff = text[text.index('\ndiff --git'):text.rindex('\n-- \n')].splitlines()
        removed = [ln[1:] for ln in diff if ln.startswith('-') and not ln.startswith('---')]
        added = {ln[1:] for ln in diff if ln.startswith('+') and not ln.startswith('+++')}
        self.assertTrue(removed)
        for ln in removed:
            self.assertIn('\t' + ln, added, f'perspective line changed: {ln!r}')

    def test_hook_calls_the_package_entry_point(self):
        with open(os.path.join(REPO, 'sdk', 'patches', '0003-Add-a-material-node-extension-point-Fuzion-hook.patch'),
                  encoding='utf-8') as f:
            text = f.read()
        self.assertIn("find_spec('fuzion_armory')", text)
        self.assertIn('register_material_nodes(', text)
        self.assertIn('def register_extension_node(', text)
        self.assertEqual(text.count('node_meta.is_extension_node(node)'), 3, 'all three dispatch tables')


class ArmPackReader(unittest.TestCase):
    """tools/baseline/armpack_read.py mirrors iron/system/ArmPack.hx."""

    def test_typed_arrays_and_scalars(self):
        import struct
        import armpack_read as ap
        data = (b'\x85'                                                   # map of 5
                + b'\xa1f' + b'\x93\xca' + struct.pack('<3f', 1.5, -2.0, 0.25)  # float32 array
                + b'\xa1u' + b'\x92\xd2' + struct.pack('<2i', 7, -1)          # int32 -> Uint32Array
                + b'\xa1h' + b'\x92\xd1' + struct.pack('<2h', -3, 300)        # int16
                + b'\xa1s' + b'\xa3abc'
                + b'\xa1m' + b'\x83' + b'\xa1n\xff' + b'\xa1t\xc3' + b'\xa1z\xc0')
        d = ap.decode(data)
        self.assertEqual(d['f'], [1.5, -2.0, 0.25])
        self.assertEqual(d['f'].kind, 'Float32Array')
        self.assertEqual((d['u'], d['u'].kind), ([7, 0xffffffff], 'Uint32Array'))
        self.assertEqual((d['h'], d['h'].kind), ([-3, 300], 'Int16Array'))
        self.assertEqual(d['s'], 'abc')
        self.assertEqual(d['m'], {'n': -1, 't': True, 'z': None})

    def test_mixed_arrays_and_errors(self):
        import armpack_read as ap
        self.assertEqual(ap.decode(b'\x92\xa1a\x05'), ['a', 5])
        self.assertNotIsInstance(ap.decode(b'\x92\xa1a\x05'), ap.TypedArray)
        with self.assertRaises(ap.ArmPackError):
            ap.decode(b'\x93\xca\x00\x00')  # truncated float32 array
        with self.assertRaises(ap.ArmPackError):
            ap.decode(b'\xcb' + bytes(8))  # float64: ArmPack.hx has no case for it


class IronLoaderRules(unittest.TestCase):
    """Deriving "which fields are typed arrays" from SceneFormat.hx."""

    SCENE_FORMAT = """
#if js
typedef TSceneFormat = {
#else
@:structInit class TSceneFormat {
#end
	@:optional public var mesh_datas: Array<TMeshData>;
	@:optional public var objects: Array<TObj>;
	@:optional public var irradiance: Float32Array;
}

#if js
typedef TMeshData = {
#else
@:structInit class TMeshData {
#end
	public var vertex_arrays: Array<TVertexArray>;
	public var index_arrays: Array<TIndexArray>;
}

#if js
typedef TVertexArray = {
#else
@:structInit class TVertexArray {
#end
	public var values: Int16Array;
}

#if js
typedef TIndexArray = {
#else
@:structInit class TIndexArray {
#end
	public var values: Uint32Array;
}

#if js
typedef TObj = {
#else
@:structInit class TObj {
#end
	public var transform: TTransform;
	@:optional public var children: Array<TObj>;
	@:optional public var dimensions: Float32Array;
}

#if js
typedef TTransform = {
#else
@:structInit class TTransform {
#end
	public var values: Float32Array;
}

#if js
typedef TWorldData = {
#else
@:structInit class TWorldData {
#end
	@:optional public var irradiance: String;
}
"""

    def test_rules(self):
        import iron_loader
        path = os.path.join(tempfile.mkdtemp(prefix='fuzion-unit-'), 'SceneFormat.hx')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(self.SCENE_FORMAT)
        rules, unreachable = iron_loader.typed_field_rules(iron_loader.parse_scene_format(path))
        self.assertEqual(rules, {'irradiance': 0, 'dimensions': 0, 'vertex_arrays/values': 2,
                                 'index_arrays/values': 1, 'transform/values': 0})
        self.assertEqual(unreachable, [])
        data = {'irradiance': [0.5] * 27, 'world_datas': [{'irradiance': 'env_irradiance'}],
                'mesh_datas': [{'vertex_arrays': [{'values': [1, -2]}], 'index_arrays': [{'values': [0, 1, 2]}]}],
                'objects': [{'transform': {'values': [1.0] * 16}, 'children': [{'transform': {'values': [2.0] * 16}}]}]}
        exp = iron_loader.expected_fields(data, rules)
        self.assertEqual(sorted(exp), ['.irradiance', '.mesh_datas[0].index_arrays[0].values',
                                       '.mesh_datas[0].vertex_arrays[0].values', '.objects[0].children[0].transform.values',
                                       '.objects[0].transform.values'])
        self.assertEqual(exp['.mesh_datas[0].vertex_arrays[0].values']['sum'], -1)
        self.assertEqual(exp['.objects[0].children[0].transform.values']['sum'], 32.0)


class EnvmapMetadata(unittest.TestCase):
    """regression.identical_output: env maps may differ only in JPEG comments."""

    @staticmethod
    def jpeg(comments, scan=b'\x11\x22\x33'):
        seg = lambda m, body: bytes([0xff, m]) + (len(body) + 2).to_bytes(2, 'big') + body  # noqa: E731
        out = b'\xff\xd8' + seg(0xe0, b'JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00')
        for c in comments:
            out += seg(0xfe, c.encode('latin-1') + b'\x00')
        return out + seg(0xdb, bytes(65)) + seg(0xda, b'\x00' * 10) + scan + b'\xff\xd9'

    def setUp(self):
        import importlib
        self.rt = importlib.import_module('run_tests')
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')
        for side in ('stock', 'fuzion'):
            os.makedirs(os.path.join(self.tmp, side, 'envmaps'))

    def write(self, side, data):
        with open(os.path.join(self.tmp, side, 'envmaps', 'env_World.jpg'), 'wb') as f:
            f.write(data)

    def test_comment_only_difference_is_explained(self):
        self.write('stock', self.jpeg(['Blender:File:C:/w/stock/p.blend', 'Blender:Date:2026/12/13 10:00:01',
                                       'Blender:Frame:001']))
        self.write('fuzion', self.jpeg(['Blender:File:C:/w/fuzion/p.blend', 'Blender:Date:2026/12/13 10:03:09',
                                        'Blender:Frame:001']))
        fields = self.rt.envmap_metadata_only(os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'),
                                              'envmaps/env_World.jpg')
        self.assertEqual(fields, ['Blender:Date', 'Blender:File'])

    def test_volatile_stamp_fields_only(self):
        st = os.path.join(self.tmp, 'stock')
        fz = os.path.join(self.tmp, 'fuzion')
        # Fields seen in real Cycles env map renders from two project folders.
        self.write('stock', self.jpeg(['Blender:RenderTime:00:00.08', 'Blender:Memory:18.09M',
                                       'Blender:cycles.ViewLayer.total_time:00:00.08',
                                       'Blender:cycles.ViewLayer.synchronization_time:00:00.03',
                                       'Blender:cycles.ViewLayer.samples:1']))
        self.write('fuzion', self.jpeg(['Blender:RenderTime:00:00.05', 'Blender:Memory:18.10M',
                                        'Blender:cycles.ViewLayer.total_time:00:00.04',
                                        'Blender:cycles.ViewLayer.synchronization_time:00:00.00',
                                        'Blender:cycles.ViewLayer.samples:1']))
        self.assertEqual(len(self.rt.envmap_metadata_only(st, fz, 'envmaps/env_World.jpg')), 4)
        # A different sample count or camera is a real difference even with identical pixels.
        for changed in ('Blender:cycles.ViewLayer.samples:64', 'Blender:Camera:Other'):
            self.write('fuzion', self.jpeg(['Blender:RenderTime:00:00.05', changed]))
            self.write('stock', self.jpeg(['Blender:RenderTime:00:00.08']))
            self.assertIsNone(self.rt.envmap_metadata_only(st, fz, 'envmaps/env_World.jpg'), changed)

    def test_image_difference_is_not_explained(self):
        self.write('stock', self.jpeg(['Blender:Frame:001']))
        self.write('fuzion', self.jpeg(['Blender:Frame:001'], scan=b'\x11\x22\x34'))
        self.assertIsNone(self.rt.envmap_metadata_only(os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'),
                                                       'envmaps/env_World.jpg'))


    def test_session_exports_allow_only_stamp_fields(self):
        """infogroups.sessions.identical_exports (Windows gate 2b run 1): the
        world's env map JPEG of session B differed in Blender:Date and
        Blender:File, session C's also in the render times; everything else
        must stay byte for byte, radiance maps included (D21)."""
        env = 'build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'
        rad = 'build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World_radiance_0.jpg'
        shader = 'build_fuzion_baseline/compiled/Shaders/a.frag.glsl'
        twin = ['Blender:File:C:/w/fuzion/lit_s2r_infogroups_forward/p.blend',
                'Blender:Date:2026/12/15 10:00:01', 'Blender:RenderTime:00:00.08',
                'Blender:cycles.ViewLayer.render_time:00:00.07', 'Blender:cycles.ViewLayer.total_time:00:00.08',
                'Blender:Frame:001']
        session_b = ['Blender:File:C:/w/fuzion/info_session_b/p.blend', 'Blender:Date:2026/12/15 10:05:12'] + twin[2:]
        session_c = (['Blender:File:C:/w/fuzion/info_session_c/p.blend', 'Blender:Date:2026/12/15 10:09:40',
                      'Blender:RenderTime:00:00.05', 'Blender:cycles.ViewLayer.render_time:00:00.04',
                      'Blender:cycles.ViewLayer.total_time:00:00.05', 'Blender:Frame:001'])

        def export(side, files):
            root = os.path.join(self.tmp, side)
            hashes = {}
            for rel, data in files.items():
                path = os.path.join(root, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'wb') as f:
                    f.write(data)
                hashes[rel] = hashlib.sha256(data).hexdigest()
            return {'output_hashes': hashes, 'build_dir': os.path.join(root, 'build_fuzion_baseline')}

        base = {env: self.jpeg(twin), rad: self.jpeg([]), shader: b'void main(){}'}
        a = export('twin', base)
        for label, comments, fields in (
                ('session B', session_b, ['Blender:Date', 'Blender:File']),
                ('session C', session_c, ['Blender:Date', 'Blender:File', 'Blender:RenderTime',
                                          'Blender:cycles.ViewLayer.render_time',
                                          'Blender:cycles.ViewLayer.total_time'])):
            b = export(label, dict(base, **{env: self.jpeg(comments)}))
            self.assertEqual(self.rt.session_export_differences(a, b), ([], {env: fields}), label)
        # Not allowed: other image data, another comment field, a radiance map
        # differing even in comments only, any other file, a file on one side only
        bad = (('scan', {env: self.jpeg(session_b, scan=b'\x11\x22\x34')}, [env]),
               ('frame', {env: self.jpeg(session_b[:-1] + ['Blender:Frame:002'])}, [env]),
               ('radiance', {rad: self.jpeg(['Blender:Date:2026/12/15 10:05:12'])}, [rad]),
               ('shader', {shader: b'void main(){ }'}, [shader]))
        for label, change, real in bad:
            b = export('bad-' + label, dict(base, **change))
            self.assertEqual(self.rt.session_export_differences(a, b), (real, {}), label)
        extra = 'build_fuzion_baseline/compiled/Shaders/b.frag.glsl'
        b = export('bad-extra', dict(base, **{extra: b'x'}))
        self.assertEqual(self.rt.session_export_differences(a, b)[0], [extra])
        b = export('bad-missing', {k: v for k, v in base.items() if k != env})
        self.assertEqual(self.rt.session_export_differences(a, b)[0], [env])


class JpegBaseline(unittest.TestCase):
    """tools/parity/jpeg_baseline.py: the decoder and writer the env-map check uses."""

    def setUp(self):
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest('numpy not installed')
        import jpeg_baseline
        self.jb = jpeg_baseline

    def test_round_trip_444_and_420(self):
        import numpy as np
        yy, xx = np.mgrid[0:40, 0:56]
        img = np.stack([xx * 4, yy * 5, (xx + yy) * 2], -1).clip(0, 255).astype(np.uint8)
        for sub, tol in ((False, 6), (True, 12)):
            back = self.jb.decode(self.jb.encode(img, quality=95, subsample=sub))
            self.assertEqual(back['rgb'].shape, img.shape)
            self.assertLessEqual(int(np.abs(back['rgb'].astype(int) - img.astype(int)).max()), tol, sub)
            self.assertEqual(back['sampling'], [(2, 2), (1, 1), (1, 1)] if sub else [(1, 1)] * 3)

    def test_kraffiti_file_header(self):
        path = os.path.join(HERE, 'fixtures', 'envmap_m1_retest', 'gameplay_forward-stock.env_World_radiance_0.jpg')
        with open(path, 'rb') as f:
            data = f.read()
        r = self.jb.decode(data)
        self.assertEqual((r['width'], r['height']), (512, 256))
        self.assertEqual(r['sampling'], [(2, 2), (1, 1), (1, 1)])
        # the coding segments the writer produces for the same tables match kraffiti's
        luma = [0] * 64
        chroma = [0] * 64
        for k in range(64):
            luma[self.jb.ZIGZAG[k]] = r['qtables'][0][k]
            chroma[self.jb.ZIGZAG[k]] = r['qtables'][1][k]
        ours = self.jb.encode(r['rgb'], qtables=(luma, chroma))
        self.assertEqual(self.jb.header_segments(ours), self.jb.header_segments(data))

    def test_rejects_progressive(self):
        data = bytearray(self.jb.encode(__import__('numpy').zeros((8, 8, 3), 'uint8')))
        i = data.index(b'\xff\xc0')
        data[i + 1] = 0xc2
        with self.assertRaises(self.jb.JpegError):
            self.jb.decode(bytes(data))


class EnvmapCmftJitter(unittest.TestCase):
    """regression.identical_output: cmft radiance maps may differ only by cmft's
    CPU/GPU jitter, and only when generator, inputs and coding are the same."""

    FIX = os.path.join(HERE, 'fixtures', 'envmap_m1_retest')
    REL = 'build_fuzion_baseline/compiled/Assets/envmaps/env_World_radiance_0.jpg'

    def setUp(self):
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest('numpy not installed')
        import envmap_compare
        import jpeg_baseline
        self.ec, self.jb = envmap_compare, jpeg_baseline
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')

    def fixture(self, name):
        with open(os.path.join(self.FIX, name + '.env_World_radiance_0.jpg'), 'rb') as f:
            return f.read()

    def variant(self, change):
        """The stock fixture decoded, changed by `change(rgb float array)`, and
        written with kraffiti's own tables; returns (base, changed) both written
        by jpeg_baseline so the only difference is `change`."""
        import numpy as np
        r = self.jb.decode(self.fixture('gameplay_forward-stock'))
        tables = ([0] * 64, [0] * 64)
        for k in range(64):
            tables[0][self.jb.ZIGZAG[k]] = r['qtables'][0][k]
            tables[1][self.jb.ZIGZAG[k]] = r['qtables'][1][k]
        rgb = r['rgb'].astype(float)
        changed = np.clip(np.round(change(rgb.copy())), 0, 255)
        return self.jb.encode(rgb, qtables=tables), self.jb.encode(changed, qtables=tables)

    def test_real_windows_jitter_is_accepted(self):
        for phase, pixels, level in (('gameplay_forward', 1024, 2), ('lit_states', 768, 1)):
            r = self.ec.compare_jpegs(self.fixture(phase + '-stock'), self.fixture(phase + '-fuzion'))
            self.assertTrue(r['ok'], (phase, r['reasons']))
            self.assertEqual((r['pixels_differing'], r['max_level_diff']), (pixels, level))
            self.assertLess(r['mean_level_diff'], 0.01)
        a, b = self.fixture('gameplay_forward-stock'), self.fixture('lit_states-fuzion')
        self.assertEqual(a, b, 'two of the four exports are byte-identical')

    def test_synthetic_face_jitter_is_accepted(self):
        import numpy as np
        rng = np.random.default_rng(7)
        def jitter(rgb):  # 16 whole 16 x 16 blocks of the face at x 192-319, y 64-191, one level up or down
            for _ in range(16):
                by, bx = 64 + 16 * int(rng.integers(8)), 192 + 16 * int(rng.integers(8))
                rgb[by:by + 16, bx:bx + 16] += float(rng.choice([-1, 1]))
            return rgb
        base, changed = self.variant(jitter)
        r = self.ec.compare_jpegs(base, changed)
        self.assertTrue(r['ok'], r)
        self.assertGreater(r['pixels_differing'], 0, 'the jitter must survive JPEG coding to test anything')
        x0, y0, x1, y1 = r['bbox']
        self.assertTrue(192 <= x0 and x1 < 320 and 64 <= y0 and y1 < 192, r['bbox'])

    def test_documented_blind_spot(self):
        # What the rule cannot see when generator, inputs and coding are all
        # identical: a change of at most 2 levels over at most about 5 % of a
        # radiance map (mean <= 0.1 levels). Documented in
        # docs/phase3/M1_RETEST_ANALYSIS.md section 9; this test pins the bound.
        def patch(y, x, size, delta):
            def change(rgb):
                rgb[y:y + size, x:x + size] += delta
                return rgb
            return change
        accepted = {'64 x 64 block +2': patch(64, 192, 64, 2), '16 x 16 block +2': patch(96, 32, 16, 2)}
        rejected = {'whole face +1': patch(64, 192, 128, 1), '16 x 16 block +3': patch(96, 32, 16, 3)}
        for name, change in accepted.items():
            r = self.ec.compare_jpegs(*self.variant(change))
            self.assertTrue(r['ok'], (name, r))
        for name, change in rejected.items():
            r = self.ec.compare_jpegs(*self.variant(change))
            self.assertFalse(r['ok'], (name, r))

    def test_meaningful_changes_are_rejected(self):
        cases = {
            # the world's strength 1 % higher: every pixel of the mid-grey map moves by ~1.35 levels
            'uniform 1 % brighter': lambda rgb: rgb * 1.01,
            'uniform 1 level darker': lambda rgb: rgb - 1,
            # a local artefact: a 16 x 16 patch 3 levels off, or a bright spot
            'local patch +3': lambda rgb: (rgb.__setitem__((slice(100, 116), slice(40, 56)), rgb[100:116, 40:56] + 3), rgb)[1],
            'bright spot': lambda rgb: (rgb.__setitem__((slice(10, 14), slice(10, 14)), 255.0), rgb)[1],
            # a hue shift: red up, blue down by 2 everywhere
            'tint': lambda rgb: rgb + np_array([2.0, 0.0, -2.0]),
        }
        for name, change in cases.items():
            base, changed = self.variant(change)
            r = self.ec.compare_jpegs(base, changed)
            self.assertFalse(r['ok'], (name, r))

    def test_coding_and_size_changes_are_rejected(self):
        import numpy as np
        rgb = self.jb.decode(self.fixture('gameplay_forward-stock'))['rgb']
        q90, q95 = self.jb.encode(rgb, quality=90), self.jb.encode(rgb, quality=95)
        r = self.ec.compare_jpegs(q90, q95)
        self.assertFalse(r['ok'])
        self.assertIn('coding parameters differ', r['reasons'][0])
        r = self.ec.compare_jpegs(q90, self.jb.encode(np.ascontiguousarray(rgb[:128]), quality=90))
        self.assertFalse(r['ok'])
        self.assertTrue(any('differ' in x for x in r['reasons']), r)

    def project(self, side, files):
        root = os.path.join(self.tmp, side)
        hashes = {}
        for rel, data in files.items():
            path = os.path.join(root, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'wb') as f:
                f.write(data)
            hashes[rel] = hashlib.sha256(data).hexdigest()
        return root, hashes

    def explain(self, stock_files, fuzion_files, generator=(True, 'same')):
        st, hs = self.project('stock', stock_files)
        fz, hf = self.project('fuzion', fuzion_files)
        return self.ec.explain_radiance_difference(st, fz, self.REL, hs, hf, generator)

    def test_preconditions(self):
        d = 'build_fuzion_baseline/compiled/Assets/envmaps/'
        common = {d + 'env_World_radiance.jpg': b'input map', d + 'env_World_irradiance.json': b'{"irradiance": []}'}
        stock = dict(common, **{self.REL: self.fixture('gameplay_forward-stock')})
        fuzion = dict(common, **{self.REL: self.fixture('gameplay_forward-fuzion')})
        r = self.explain(stock, fuzion)
        self.assertTrue(r['explained'], r['reasons'])
        self.assertEqual(r['mip'], 0)
        # a different cmft input map, a different irradiance, or a different generator: not jitter
        r = self.explain(stock, dict(fuzion, **{d + 'env_World_radiance.jpg': b'other input'}))
        self.assertFalse(r['explained'])
        self.assertIn('cmft input map env_World_radiance.jpg differs', r['reasons'])
        r = self.explain(stock, dict(fuzion, **{d + 'env_World_irradiance.json': b'{"irradiance": [1]}'}))
        self.assertFalse(r['explained'])
        r = self.explain(stock, fuzion, generator=(False, 'cmft.exe differs'))
        self.assertFalse(r['explained'])
        r = self.explain({self.REL: stock[self.REL]}, {self.REL: fuzion[self.REL]})
        self.assertFalse(r['explained'], 'inputs must have been exported')
        # Blender's world render and cmft's input map are not cmft output: never jitter
        for rel in (d + 'env_World.jpg', d + 'env_World_radiance.jpg'):
            self.assertIsNone(self.ec.RADIANCE_MIP.search(rel), rel)
        self.assertIsNotNone(self.ec.RADIANCE_MIP.search(d + 'env_World_radiance_9.jpg'))

    def test_generator_identity(self):
        for side in ('a', 'b'):
            for rel in self.ec.GENERATOR_SCRIPTS + ('lib/armory_tools/cmft/cmft.exe',
                                                    'Kha/Kinc/Tools/windows_x64/kraffiti.exe'):
                path = os.path.join(self.tmp, side, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'wb') as f:
                    f.write(rel.encode())
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
        self.assertTrue(ok, detail)
        with open(os.path.join(self.tmp, 'b', 'lib/armory_tools/cmft/cmft.exe'), 'wb') as f:
            f.write(b'patched')
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
        self.assertFalse(ok)
        self.assertIn('cmft.exe', detail)
        # the code that sets cmft's arguments counts too
        with open(os.path.join(self.tmp, 'b', 'lib/armory_tools/cmft/cmft.exe'), 'wb') as f:
            f.write(b'lib/armory_tools/cmft/cmft.exe')
        with open(os.path.join(self.tmp, 'b', 'armory/blender/arm/make_world.py'), 'a') as f:
            f.write('# changed')
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
        self.assertFalse(ok)
        self.assertIn('make_world.py', detail)
        # ...unless it differs by exactly patch 0016's hunks (C20, outside the
        # probe code), which must undo to the other SDK's file
        rel = 'armory/blender/arm/make_world.py'
        hunks = self.ec.patch_hunks(os.path.join(self.ec.PATCHES_DIR, self.ec.KNOWN_SCRIPT_CHANGES[rel][0]), rel)
        self.assertEqual(len(hunks), 1)
        old, new = '\n'.join(hunks[0][0]) + '\n', '\n'.join(hunks[0][1]) + '\n'
        self.assertIn("call_extension_hook('world_contexts'", new)
        base = 'def build():\n    write_probes.write_probes(path)\n\n' + old + '\ndef build_node_tree():\n    pass\n'
        patched = base.replace(old, new)

        def write(side, text, newline='\n'):
            with open(os.path.join(self.tmp, side, rel), 'w', encoding='utf-8', newline=newline) as f:
                f.write(text)

        write('a', base)
        write('b', patched)
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
        self.assertTrue(ok, detail)
        self.assertIn('make_world.py differs only by patch 0016', detail)
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'b'), os.path.join(self.tmp, 'a'))
        self.assertTrue(ok, 'either SDK may be the patched one: ' + detail)
        write('a', base, '\r\n')
        write('b', patched, '\r\n')
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
        self.assertTrue(ok, 'line endings aside: ' + detail)
        write('a', base)
        # anything besides the hunk, inside or outside it, is another generator
        for name, text in (('a change after it', patched + '# changed\n'),
                           ('a change to the probe code', patched.replace('write_probes(path)', 'write_probes(path, 2)')),
                           ('a change inside the hunk', patched.replace("'world_contexts'", "'world_context'")),
                           ('the hunk twice', patched + new),
                           ('the stock file plus a change', base + '# changed\n')):
            write('b', text)
            ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
            self.assertFalse(ok, name)
            self.assertIn('make_world.py', detail, name)
        # a script with no known Fuzion change gets no exception
        self.assertEqual(self.ec.known_changes_only(os.path.join(self.tmp, 'a', rel), os.path.join(self.tmp, 'b', rel),
                                                    'armory/blender/arm/write_probes.py'),
                         (False, 'no known Fuzion change'))
        write('b', base)
        # an SDK without kraffiti (no Kha folder) cannot vouch for the JPEG coding
        os.remove(os.path.join(self.tmp, 'a', 'Kha/Kinc/Tools/windows_x64/kraffiti.exe'))
        os.remove(os.path.join(self.tmp, 'b', 'Kha/Kinc/Tools/windows_x64/kraffiti.exe'))
        os.remove(os.path.join(self.tmp, 'b', 'armory/blender/arm/make_world.py'))
        shutil.copy(os.path.join(self.tmp, 'a', 'armory/blender/arm/make_world.py'),
                    os.path.join(self.tmp, 'b', 'armory/blender/arm/make_world.py'))
        ok, detail = self.ec.generator_identical(os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b'))
        self.assertFalse(ok)
        self.assertIn('0 kraffiti', detail)

    def test_patch_hunks_counts_lines(self):
        # a removed line that starts with '--' and a hunk for another file
        path = os.path.join(self.tmp, 'x.patch')
        with open(path, 'w', encoding='utf-8') as f:
            f.write('Subject: x\n---\n a/f.py | 2 +-\n'
                    'diff --git a/f.py b/f.py\n--- a/f.py\n+++ b/f.py\n'
                    '@@ -1,3 +1,3 @@\n keep\n---- old\n+new\n keep2\n'
                    'diff --git a/g.py b/g.py\n--- a/g.py\n+++ b/g.py\n@@ -1 +1 @@\n-g\n+h\n-- \n2.43.0\n')
        self.assertEqual(self.ec.patch_hunks(path, 'f.py'), [(['keep', '--- old', 'keep2'], ['keep', 'new', 'keep2'])])
        self.assertEqual(self.ec.patch_hunks(path, 'g.py'), [(['g'], ['h'])])
        self.assertEqual(self.ec.patch_hunks(path, 'h.py'), [])
        with open(path, 'a', encoding='utf-8') as f:
            f.write('diff --git a/k.py b/k.py\n@@ -1,2 +1,2 @@\n k\n')
        with self.assertRaises(ValueError):
            self.ec.patch_hunks(path, 'k.py')

    def test_identity_check_end_to_end(self):
        import contextlib
        import io
        import run_tests
        d = 'build_fuzion_baseline/compiled/Assets/envmaps/'
        common = {d + 'env_World_radiance.jpg': b'input map', d + 'env_World_irradiance.json': b'{}',
                  'build_fuzion_baseline/compiled/Shaders/a.glsl': b'void main(){}'}
        # as in the retest: the world render also differs, in Blender's comment stamps only
        render = {side: EnvmapMetadata.jpeg([f'Blender:File:C:/w/{side}/p.blend', f'Blender:Date:2026/12/13 1{n}:00:01'])
                  for n, side in enumerate(('stock', 'fuzion'))}
        def run(fuzion_mip, generator=(True, 'same')):
            st, hs = self.project('stock', dict(common, **{self.REL: self.fixture('gameplay_forward-stock'),
                                                           d + 'env_World.jpg': render['stock']}))
            fz, hf = self.project('fuzion', dict(common, **{self.REL: fuzion_mip, d + 'env_World.jpg': render['fuzion']}))
            reports = {'stock': {'lit_transfer': {'output_hashes': hs, 'build_dir': os.path.join(st, 'build_fuzion_baseline')}},
                       'fuzion': {'lit_transfer': {'output_hashes': hf, 'build_dir': os.path.join(fz, 'build_fuzion_baseline')}}}
            res = run_tests.Results()
            with contextlib.redirect_stdout(io.StringIO()):   # its FAIL lines are expected; keep them off the console
                run_tests.check_identical(res, reports, generator)
            return {c['id']: c for c in res.cases}
        cases = run(self.fixture('gameplay_forward-fuzion'))
        self.assertEqual(cases['regression.identical_output.lit_transfer']['status'], 'pass')
        self.assertEqual(cases['regression.envmap_cmft_jitter.lit_transfer']['status'], 'info')
        self.assertIn('1024 of 131072 pixels differ, at most 2 levels', cases['regression.envmap_cmft_jitter.lit_transfer']['detail'])
        self.assertIn("Blender's JPEG comment metadata", cases['regression.identical_output.lit_transfer']['detail'])
        cases = run(self.fixture('gameplay_forward-fuzion'), generator=(False, 'cmft differs'))
        self.assertEqual(cases['regression.identical_output.lit_transfer']['status'], 'fail')
        self.assertIn('NOT explained by cmft jitter', cases['regression.identical_output.lit_transfer']['detail'])
        self.assertIn("Blender's JPEG comment metadata", cases['regression.identical_output.lit_transfer']['detail'])
        _, brighter = self.variant(lambda rgb: rgb * 1.01)
        cases = run(brighter)
        self.assertEqual(cases['regression.identical_output.lit_transfer']['status'], 'fail')
        self.assertNotIn('regression.envmap_cmft_jitter.lit_transfer', cases)


class EnvmapRepeat(unittest.TestCase):
    """tools/baseline/envmap_repeat.py with stand-in cmft and kraffiti: the
    stand-in cmft splits mip-0 faces between a 'GPU' and CPU threads at random
    when OpenCL is on, and the GPU rounds one face differently."""

    CMFT = r"""
import os, random, struct, sys
a = dict(zip(sys.argv[1::2], sys.argv[2::2]))
face, opencl = int(float(a['--dstFaceSize'])), a['--useOpenCL'] == 'true'
print('Radiance -> Utilizing %s CPU processing threads%s.' % (a['--numCpuProcessingThreads'], ' and Stand-in GPU' if opencl else ''))
rng = random.Random()
gpu_faces = set(rng.sample(range(6), rng.randint(0, 6))) if opencl else set()
w = face * 4
while w >= 4:
    h = w // 2
    for f in range(6):
        dev = '<GPU>' if (f in gpu_faces and w == face * 4) else '[CPU0]'
        print('Radiance -> %-8s| %4u | %7.3fs | %7.3fs' % (dev, w // 4, 0.01, 0.02))
    px = bytearray()
    for y in range(h):
        for x in range(w):
            f = min(5, x * 4 // w + (0 if h // 4 <= y < 3 * h // 4 else 4))
            px += bytes((128, 128, 128 + (1 if (f in gpu_faces and w == face * 4 and (x + y) % 7 == 0) else 0), 129))
    with open('%s_%d_%dx%d.hdr' % (a['--output0'], (face * 4).bit_length() - w.bit_length(), w, h), 'wb') as o:
        o.write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n' % (h, w) + bytes(px))
    w //= 2
"""

    KRAFFITI = r"""
import sys
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
import numpy as np, jpeg_baseline, envmap_repeat
a = dict(x.split('=', 1) for x in sys.argv[3:])
if a['from'].endswith('.hdr'):
    rgb = np.clip(envmap_repeat.read_hdr(a['from']) * 255.0, 0, 255).round()
else:
    with open(a['from'], 'rb') as f:
        rgb = jpeg_baseline.decode(f.read())['rgb'].astype(float)
if 'scale' in a:
    rgb = rgb[::2, ::2] if rgb.shape[0] > 1 else rgb
with open(a['to'], 'wb') as f:
    f.write(jpeg_baseline.encode(rgb, quality=90))
"""

    def setUp(self):
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest('numpy not installed')
        import envmap_repeat
        self.er = envmap_repeat
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')
        self.cmft = os.path.join(self.tmp, 'cmft.py')
        with open(self.cmft, 'w') as f:
            f.write(self.CMFT)
        self.kraffiti = os.path.join(self.tmp, 'kraffiti.py')
        with open(self.kraffiti, 'w') as f:
            f.write(self.KRAFFITI)
        # kraffiti stand-in needs the repository's modules: run it through a wrapper with their paths
        wrapper = os.path.join(self.tmp, 'kraffiti_w.py')
        with open(wrapper, 'w') as f:
            f.write('import runpy, sys\n'
                    f'sys.argv = [{self.kraffiti!r}, {os.path.join(REPO, "tools", "parity")!r}, '
                    f'{os.path.join(REPO, "tools", "baseline")!r}] + sys.argv[1:]\n'
                    f'runpy.run_path({self.kraffiti!r}, run_name="__main__")\n')
        self.kraffiti = wrapper
        self.input = os.path.join(HERE, 'fixtures', 'envmap_m1_retest', 'gameplay_forward-stock.env_World_radiance_0.jpg')

    def go(self, *extra):
        import contextlib
        import io
        out = os.path.join(self.tmp, 'out')
        with contextlib.redirect_stdout(io.StringIO()):
            rc = self.er.main(['--sdk', self.tmp, '--input', self.input, '--out', out, '--cmft', self.cmft,
                               '--kraffiti', self.kraffiti, '--threads', '4', '--recode', '2', *extra])
        self.assertEqual(rc, 0)
        with open(os.path.join(out, 'envmap_repeat.json'), encoding='utf-8') as f:
            return json.load(f), out

    def test_reports_where_the_variation_starts(self):
        s, out = self.go('--runs', '6')
        on, off = s['modes']['opencl'], s['modes']['cpu']
        self.assertFalse(on['errors'] or off['errors'], (on['errors'], off['errors']))
        # the stand-in input is 512 wide: face 64, 7 mips kept, plus 2 kraffiti halvings
        self.assertEqual(sorted(int(k) for k in on['distinct_jpg']), list(range(9)))
        self.assertTrue(all(n == 1 for n in off['distinct_hdr'].values()), off['distinct_hdr'])
        self.assertTrue(off['jpg_follows_hdr'] and on['jpg_follows_hdr'])
        self.assertTrue(all(x['gpu'] == 0 and x['cpu'] == 6 for x in off['mip0_split']))
        self.assertTrue(all(x['gpu'] + x['cpu'] == 6 for x in on['mip0_split']))
        self.assertEqual(s['kraffiti_recode']['distinct'], 1)
        self.assertTrue(s['kraffiti_recode']['same_as_run'])
        self.assertEqual(on['opencl_device'], ['Stand-in GPU'])
        if on['distinct_hdr']['0'] > 1:
            self.assertTrue(on['mip0_hdr_differences'][0]['pixels_differing'] > 0)
            self.assertTrue(any('varies between runs in mips' in x for x in s['verdict']), s['verdict'])
        self.assertTrue(any(x.startswith('OpenCL off: cmft output (.hdr) identical') for x in s['verdict']), s['verdict'])
        with open(os.path.join(out, 'ENVMAP_REPEAT.md'), encoding='utf-8') as f:
            self.assertIn('Mip-0 faces filtered per run', f.read())

    def test_finds_exports_reproduced_by_a_run(self):
        s, out = self.go('--runs', '1', '--modes', 'cpu')
        export = os.path.join(self.tmp, 'export')
        os.makedirs(export)
        shutil.copy(os.path.join(out, 'cpu-1', 'env_World_radiance_0.jpg'), export)
        shutil.copy(self.input, os.path.join(export, 'env_World_radiance.jpg'))
        shutil.rmtree(out)
        s, _ = self.go('--runs', '1', '--modes', 'cpu', '--export', 'fuzion=' + export)
        self.assertTrue(s['exports']['fuzion']['input_matches'])
        self.assertEqual(s['exports']['fuzion']['mips_reproduced_by'], {'0': ['cpu run 1']})

    def test_log_and_plan(self):
        log = ('Radiance -> Utilizing 8 CPU processing threads and NVIDIA GeForce RTX 5070 Laptop GPU.\n'
               'Radiance ->  <GPU>  |  128 |   0.100s |   0.200s\n'
               'Radiance -> [CPU3]  |  128 |   0.900s |   1.000s\n'
               'Radiance -> [CPU12] |   64 |   0.100s |   1.100s\n')
        info = self.er.parse_cmft_log(log, 128)
        self.assertEqual((info['device'], info['threads'], info['mip0'], info['tasks']),
                         ('NVIDIA GeForce RTX 5070 Laptop GPU', 8, {'gpu': 1, 'cpu': 1}, 3))
        face, mips, sizes = self.er.mip_plan(1024)   # Armory's default radiance size
        self.assertEqual((face, mips, sizes[0], sizes[-1], len(sizes)), ('128.0', 8, (512, 256), (4, 2), 8))


def np_array(values):
    import numpy as np
    return np.array(values)


class KromRunner(unittest.TestCase):
    """tools/baseline/krom_runner.py with a stand-in Krom (a Python script)."""

    FAKE = r"""
import os, sys, time
mode = sys.argv[1]
if mode == 'c10':      # Windows Krom after the C10 crash: stderr.txt, frozen window, no exit
    with open('stderr.txt', 'w') as f:
        f.write('TypeError: irradianceParsed.irradiance.getFloat32 is not a function\n    at <anonymous>:8191:41\n')
    time.sleep(60)
elif mode == 'ok':     # a run that finishes: probe log + result, then quits
    probe = sys.argv[2]
    with open(probe + '.log', 'w') as f:
        f.write('FUZION_PROBE start scene=AVTest object=Camera\nFUZION_PROBE logic:init\n')
    with open(probe, 'w') as f:
        f.write('{}')
elif mode == 'perf':   # frame-time run: the probe's window opens after a delay, then the game quits
    progress, opens, lasts = sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    if opens < 0:      # quits before its timed window opens
        time.sleep(0.3)
        sys.exit(0)
    time.sleep(opens)
    with open(progress, 'w') as f:
        f.write('{"last_event": "timing started"}')
    time.sleep(lasts)
    with open(progress, 'w') as f:
        f.write('{"last_event": "timing finished"}')
elif mode == 'linux':  # Linux/macOS Krom: exception on stdout as "Trace: "
    print('Trace: TypeError: a.getUint32 is not a function', flush=True)
    print('FuzionProbe.hx:60: FUZION_PROBE start scene=AVTest', flush=True)
"""

    def setUp(self):
        import krom_runner
        self.kr = krom_runner
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')
        self.fake = os.path.join(self.tmp, 'fake_krom.py')
        with open(self.fake, 'w', encoding='utf-8') as f:
            f.write(self.FAKE)

    def go(self, mode, *extra, done=None, timeout=30):
        cwd = os.path.join(self.tmp, mode + '-cwd')
        log = os.path.join(self.tmp, mode + '.log')
        r = self.kr.run([sys.executable, self.fake, mode, *extra], cwd, log, timeout, done_file=done, error_grace=1.0, poll=0.05)
        return r, log

    def sample_in_window(self, opens, lasts, sample_seconds):
        """Runs the stand-in perf game with a stand-in GPU sampler (gpu_info.sample)."""
        import gpu_info
        progress = os.path.join(self.tmp, 'progress.json')

        def fake_sample(pid, alive=None, **kw):
            time.sleep(sample_seconds)
            return {'pid': pid, 'errors': [], 'alive_throughout': bool(alive())}

        def window_open():
            return (self.kr.read_json(progress) or {}).get('last_event') == 'timing started'
        saved = (self.kr.GPU_SAMPLING, gpu_info.sample)
        self.kr.GPU_SAMPLING, gpu_info.sample = True, fake_sample
        try:
            cwd, log = os.path.join(self.tmp, 'perf-cwd'), os.path.join(self.tmp, 'perf.log')
            return self.kr.run([sys.executable, self.fake, 'perf', progress, str(opens), str(lasts)], cwd, log, 30,
                               poll=0.05, gpu_sample_after=30, gpu_sample_ready=window_open)['gpu']
        finally:
            self.kr.GPU_SAMPLING, gpu_info.sample = saved

    def test_gpu_sample_waits_for_the_timed_window(self):
        g = self.sample_in_window(opens=1.0, lasts=2.0, sample_seconds=0.5)
        self.assertEqual(g['trigger'], 'window open')
        self.assertGreaterEqual(g['started_s'], 0.9)
        self.assertTrue(g['window_open_at_end'])
        self.assertTrue(g['alive_throughout'])
        # A sample that runs past the window says so.
        g = self.sample_in_window(opens=0.5, lasts=0.5, sample_seconds=1.5)
        self.assertFalse(g['window_open_at_end'])

    def test_gpu_sample_after_the_game_ended(self):
        g = self.sample_in_window(opens=-1, lasts=0.0, sample_seconds=0.0)
        self.assertEqual(g['errors'], ['Krom ended before the GPU sample started'])
        self.assertFalse(g['alive_throughout'])
        self.assertEqual(g['trigger'], 'window not open after 30 s')
        import gpu_info
        self.assertEqual(gpu_info.adapter_key(g), 'not sampled (Krom ended first)')

    def test_startup_exception_is_collected_and_krom_stopped_early(self):
        r, log = self.go('c10')
        self.assertTrue(r['stopped'] and 'script exception' in r['stopped'], r)
        self.assertLess(r['seconds'], 20)
        errors = self.kr.script_errors(log, r['stderr_txt'])
        self.assertRegex(errors, self.kr.C10_SIGNATURE)
        self.assertEqual(self.kr.probe_lines(log, os.path.join(self.tmp, 'none.log')), [])

    def test_probe_log_file_is_read(self):
        probe = os.path.join(self.tmp, 'probe.json')
        r, log = self.go('ok', probe, done=probe)
        self.assertEqual(r['returncode'], 0)
        self.assertIsNone(r['stopped'])
        self.assertEqual(self.kr.script_errors(log, r['stderr_txt']), '')
        self.assertEqual(self.kr.probe_lines(log, probe + '.log')[0], 'FUZION_PROBE start scene=AVTest object=Camera')

    def test_stdout_traces_on_linux(self):
        r, log = self.go('linux')
        self.assertRegex(self.kr.script_errors(log, r['stderr_txt']), self.kr.C10_SIGNATURE)
        self.assertTrue(any('FUZION_PROBE start' in ln for ln in self.kr.probe_lines(log, log + '.none')))

    def test_iron_source_from_khamake_hxml(self):
        # Layout khamake produces for an Armory Krom build: <project>/build_x/debug/project-krom.hxml
        sdk = os.path.join(self.tmp, 'Fuzion SDK')
        project = os.path.join(self.tmp, 'project')
        for rel in ('armory/Sources/iron/data', 'Kha/Sources/kha'):
            os.makedirs(os.path.join(sdk, *rel.split('/')))
        for m in self.kr.IRON_MODULES:
            open(os.path.join(sdk, 'armory', 'Sources', *m.split('/')), 'w').close()
        debug = os.path.join(project, 'build_x', 'debug')
        os.makedirs(os.path.join(project, 'Sources'))
        os.makedirs(debug)
        hxml = os.path.join(debug, 'project-krom.hxml')

        def write(*cps):
            with open(hxml, 'w', encoding='utf-8') as f:
                f.write(''.join(f'-cp {cp}\n' for cp in cps) + '-D arm_json\n-js krom.js\n-main Main\n')

        sdk_fwd = sdk.replace('\\', '/')  # Armory writes khafile paths with forward slashes
        open(os.path.join(sdk, 'Kha', 'Sources', 'kha', 'System.hx'), 'w').close()
        write('../../Sources', f'{sdk_fwd}/armory/Sources', f'{sdk_fwd}/armory', f'{sdk_fwd}/Kha/Sources')
        r = self.kr.iron_source(hxml, sdk)
        self.assertTrue(r['ok'], r)
        self.assertEqual(r['kha_sources'], [os.path.normpath(os.path.join(sdk, 'Kha', 'Sources'))])
        self.assertIn(os.path.normpath(os.path.join(project, 'Sources')), r['classpaths'])

        # A project Libraries/iron copy also on the classpath: two sources, not ok.
        lib = os.path.join(project, 'Libraries', 'iron', 'Sources')
        for m in self.kr.IRON_MODULES:
            os.makedirs(os.path.join(lib, *m.split('/')[:-1]), exist_ok=True)
            open(os.path.join(lib, *m.split('/')), 'w').close()
        write('../../Libraries/iron/Sources', f'{sdk_fwd}/armory/Sources')
        r = self.kr.iron_source(hxml, sdk)
        self.assertFalse(r['ok'])
        self.assertEqual(len(r['modules']['iron/data/WorldData.hx']), 2)

        # Iron only from another SDK: not ok.
        write('../../Libraries/iron/Sources')
        self.assertFalse(self.kr.iron_source(hxml, sdk)['ok'])
        os.remove(hxml)
        self.assertEqual(self.kr.iron_source(hxml, sdk)['found'], False)


@unittest.skipIf(np is None, 'numpy not installed')
class C12Patch(unittest.TestCase):
    """sdk/patches/0005: the exporter restores the scene frame after baking bone actions."""

    def test_patch_restores_the_frame_and_adds_lines_only(self):
        with open(os.path.join(REPO, 'sdk', 'patches',
                               '0005-Restore-the-scene-frame-after-exporting-bone-actions-Fuzion-C12.patch'),
                  encoding='utf-8') as f:
            text = f.read()
        self.assertEqual(set(re.findall(r'^diff --git a/(\S+) b/', text, re.M)), {'armory/blender/arm/exporter.py'})
        self.assertRegex(text, r'(?m)^\+\s+orig_frame = \(bpy\.context\.scene\.frame_current, '
                               r'bpy\.context\.scene\.frame_subframe\)$')
        self.assertRegex(text, r'(?m)^\+\s+bpy\.context\.scene\.frame_set\(orig_frame\[0\], subframe=orig_frame\[1\]\)$')
        body = text[text.index('diff --git'):text.rindex('\n-- \n')]  # the diff, without the signature
        self.assertNotRegex(body, r'(?m)^-(?!-- a/)', 'the patch only adds lines')


KHA_LOG = """FUZION_PROBE start scene=AVTest.json object=Camera
Sources/iron/data/Data.hx:510: {
\turl : Ground_Mat_data.json, 
\terror : Could not load blob(s)
}
HEADLESS_KROM missing file (loadBlob): AV_Frame_Mat_armskin_data.json
Sources/iron/data/Data.hx:510: {
\turl : AV_Frame_Mat_armskin_data.json, 
\terror : Could not load blob(s)
}
FuzionProbe.hx:80: FUZION_PROBE logic:init
"""


class KromLogs(unittest.TestCase):
    """Reading the game's log: probe lines and Kha's failed-asset traces."""

    def setUp(self):
        import krom_runner
        self.kr = krom_runner
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')

    def write(self, name, text, newline='\n'):
        p = os.path.join(self.tmp, name)
        with open(p, 'w', encoding='utf-8', newline=newline) as f:
            f.write(text)
        return p

    def test_probe_lines_are_filtered_from_the_probe_log(self):
        probe_log = self.write('probe.json.log', KHA_LOG)
        stdout = self.write('krom.log', 'FUZION_PROBE from stdout\n')
        self.assertEqual(self.kr.probe_lines(stdout, probe_log),
                         ['FUZION_PROBE start scene=AVTest.json object=Camera', 'FuzionProbe.hx:80: FUZION_PROBE logic:init'])
        empty = self.write('empty.log', '')
        self.assertEqual(self.kr.probe_lines(stdout, empty), ['FUZION_PROBE from stdout'])

    def test_asset_errors_lf_and_crlf(self):
        want = [('Ground_Mat_data.json', 'Could not load blob(s)'),
                ('AV_Frame_Mat_armskin_data.json', 'Could not load blob(s)')]
        self.assertEqual(self.kr.asset_errors(KHA_LOG), want)
        crlf = self.write('crlf.log', KHA_LOG, newline='\r\n')
        with open(crlf, encoding='utf-8', newline='') as f:
            self.assertEqual(self.kr.asset_errors(f.read()), want)
        self.assertEqual(self.kr.asset_errors(''), [])

    def test_first_error_line_skips_the_source_excerpt(self):
        node_stack = ('krom.js:5152\n\t\t\ttmp = new iron_math_Mat4(a.getFloat32(0,true));\n\t\t\t                           ^\n\n'
                      'TypeError: a.getFloat32 is not a function\n    at iron_math_Mat4.fromFloat32Array (krom.js:5152:31)')
        self.assertEqual(self.kr.first_error_line(node_stack), 'TypeError: a.getFloat32 is not a function')
        self.assertEqual(self.kr.first_error_line('Uncaught exception\nat x'), 'Uncaught exception')
        self.assertEqual(self.kr.first_error_line('something odd\nmore'), 'something odd')
        self.assertEqual(self.kr.first_error_line(''), '')
        self.assertEqual(self.kr.last_lines(self.write('t.log', KHA_LOG), 2),
                         ['}', 'FuzionProbe.hx:80: FUZION_PROBE logic:init'])


class ExportCheck(unittest.TestCase):
    """tools/baseline/export_check.py on a small exported tree."""

    def build(self):
        import json
        root = tempfile.mkdtemp(prefix='fuzion-unit-export-')
        assets, meshes = os.path.join(root, 'compiled', 'Assets'), os.path.join(root, 'compiled', 'Assets', 'meshes')
        shaders, envmaps = os.path.join(root, 'compiled', 'Shaders'), os.path.join(root, 'compiled', 'Assets', 'envmaps')
        for d in (meshes, shaders, envmaps):
            os.makedirs(d)
        scene = {'name': 'AVTest', 'objects': [
            {'name': 'Camera', 'type': 'camera_object', 'data_ref': 'Camera'},
            {'name': 'Rig', 'type': 'armature_object', 'bone_actions': ['action_Rig_Idle.json'], 'children': [
                {'name': 'Body', 'type': 'mesh_object', 'data_ref': 'mesh_Body.json/Body'}]},
            {'name': 'Crate', 'type': 'mesh_object', 'data_ref': 'mesh_Crate.json/Crate',
             'object_actions': ['action_CrateAction.json']}],
            'material_datas': [{'name': 'Body_Mat', 'shader': 'Body_Mat_data.json/Body_Mat_data'}],
            'world_datas': [{'name': 'World', 'probe': {'irradiance': 'env_World_irradiance.json',
                                                        'radiance': 'env_World_radiance.jpg', 'radiance_mipmaps': 2}}]}
        files = {os.path.join(assets, 'AVTest.json'): scene,
                 os.path.join(shaders, 'Body_Mat_data.json'): {'shader_datas': [{'name': 'Body_Mat_data', 'contexts': [
                     {'name': 'mesh', 'vertex_shader': 'Body_Mat_mesh.vert', 'fragment_shader': 'Body_Mat_mesh.frag'}]}]},
                 os.path.join(shaders, 'shader_datas.json'): {'shader_datas': [{'name': 'World_World', 'contexts': [
                     {'name': 'World_World', 'vertex_shader': 'World_World.vert', 'fragment_shader': 'World_World.frag'}]}]}}
        for p, data in files.items():
            with open(p, 'w', encoding='utf-8') as f:
                json.dump(data, f)
        for p in [os.path.join(meshes, n) for n in ('mesh_Body.json', 'mesh_Crate.json', 'action_Rig_Idle.json',
                                                      'action_CrateAction.json')] + \
                 [os.path.join(shaders, n + '.glsl') for n in ('Body_Mat_mesh.vert', 'Body_Mat_mesh.frag',
                                                               'World_World.vert', 'World_World.frag')] + \
                 [os.path.join(envmaps, n) for n in ('env_World_irradiance.json', 'env_World_radiance.jpg',
                                                     'env_World_radiance_0.jpg', 'env_World_radiance_1.jpg')]:
            with open(p, 'w') as f:
                f.write('x')
        return root

    def test_complete_tree(self):
        import export_check
        checked, missing = export_check.missing_references(self.build())
        self.assertEqual(missing, [])
        self.assertEqual(checked, 13)  # 9 from the scene, 4 shaders

    def test_missing_shader_data_and_world_shader(self):
        # The harness defect H1: Armory's shader-cache invalidation deleted these after they were written.
        import export_check
        root = self.build()
        os.remove(os.path.join(root, 'compiled', 'Shaders', 'Body_Mat_data.json'))
        os.remove(os.path.join(root, 'compiled', 'Shaders', 'World_World.frag.glsl'))
        os.remove(os.path.join(root, 'compiled', 'Assets', 'meshes', 'action_CrateAction.json'))
        checked, missing = export_check.missing_references(root)
        self.assertEqual(sorted(missing), sorted([
            os.path.join('compiled', 'Assets', 'AVTest.json') + ': ' + os.path.join('compiled', 'Shaders', 'Body_Mat_data.json'),
            os.path.join('compiled', 'Assets', 'AVTest.json') + ': '
            + os.path.join('compiled', 'Assets', 'meshes', 'action_CrateAction.json'),
            os.path.join('compiled', 'Shaders', 'shader_datas.json') + ': '
            + os.path.join('compiled', 'Shaders', 'World_World.frag.glsl')]))
        self.assertEqual(checked, 11)  # the deleted data file's own two shaders are not reached

    def test_binary_references_get_the_arm_extension(self):
        import export_check
        self.assertEqual(export_check.data_file('m', 'mesh_Crate/Crate'), os.path.join('m', 'mesh_Crate.arm'))
        self.assertEqual(export_check.data_file('m', 'mesh_Crate.json/Crate'), os.path.join('m', 'mesh_Crate.json'))
        self.assertIsNone(export_check.data_file('m', 'Camera'))
        self.assertEqual(export_check.action_file('m', 'action_X'), os.path.join('m', 'action_X.arm'))


class SceneTransformDiff(unittest.TestCase):
    """run_tests.transforms_only: the only stock-vs-Fuzion scene difference C12 may cause."""

    def write(self, root, scene):
        import json
        d = os.path.join(root, 'compiled', 'Assets')
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'AVTest.json'), 'w', encoding='utf-8') as f:
            json.dump(scene, f)

    def scene(self, phys_z, crate_name='Crate'):
        return {'name': 'AVTest', 'objects': [
            {'name': 'PhysBox', 'transform': {'values': [1, 0, 0, -2, 0, 1, 0, 0, 0, 0, 1, phys_z, 0, 0, 0, 1]}},
            {'name': 'Rig', 'children': [{'name': 'Body', 'transform': {'values': [1] * 16}}]},
            {'name': crate_name, 'transform': {'values': [0] * 16}}]}

    def test_transform_only_and_real_differences(self):
        sys.path.insert(0, HERE)
        import run_tests
        a0, b0 = tempfile.mkdtemp(), tempfile.mkdtemp()
        rel = 'build_fuzion_baseline/compiled/Assets/AVTest.json'
        self.assertRegex(rel, run_tests.SCENE_FILE)
        self.assertNotRegex('build_fuzion_baseline/compiled/Assets/meshes/mesh_Crate.json', run_tests.SCENE_FILE)
        a, b = os.path.join(a0, 'build_fuzion_baseline'), os.path.join(b0, 'build_fuzion_baseline')
        self.write(a, self.scene(0.9425))
        self.write(b, self.scene(4.0))
        self.assertEqual(run_tests.transforms_only(a0, b0, rel), ['PhysBox'])
        self.write(b, self.scene(4.0, crate_name='Crate2'))
        self.assertIsNone(run_tests.transforms_only(a0, b0, rel))
        self.write(b, self.scene(0.9425))
        self.assertIsNone(run_tests.transforms_only(a0, b0, rel), 'identical files are not a transform difference')


class NodeScripts(unittest.TestCase):
    """The Node.js scripts run on the SDK's own Node (v10.13 on Windows, v8.9 on Linux)."""

    SCRIPTS = (os.path.join(HERE, 'iron_loader', 'krom_stub.js'), os.path.join(HERE, 'headless_krom', 'headless_krom.js'))

    def test_no_syntax_newer_than_node_8(self):
        for p in self.SCRIPTS:
            with open(p, encoding='utf-8') as f:
                code = '\n'.join(ln.split('//', 1)[0] for ln in f.read().splitlines())  # ignore line comments
            for bad, why in ((r'\bglobalThis\b', 'globalThis (Node 12)'), (r'\?\.', 'optional chaining (Node 14)'),
                             (r'\?\?', 'nullish coalescing (Node 14)'), (r'\bcatch\s*\{', 'optional catch binding (Node 10)'),
                             (r'\.flat(Map)?\(', 'Array.flat (Node 11)'), (r'\bfromEntries\b', 'Object.fromEntries (Node 12)')):
                self.assertNotRegex(code, bad, f'{os.path.basename(p)} uses {why}')

    @staticmethod
    def node():
        import shutil
        return os.environ.get('FUZION_NODE') or shutil.which('node')

    def run_fake_game(self, js, *extra):
        import json
        import subprocess
        node = self.node()
        if not node:
            self.skipTest('no Node.js (--node, the SDK\'s nodejs folder or PATH)')
        tmp = tempfile.mkdtemp(prefix='fuzion-unit-headless-')
        krom = os.path.join(tmp, 'krom')
        os.makedirs(krom)
        with open(os.path.join(krom, 'krom.js'), 'w') as f:
            f.write(js)
        report = os.path.join(tmp, 'report.json')
        r = subprocess.run([node, os.path.join(HERE, 'headless_krom', 'headless_krom.js'), krom, report,
                            '--frames', '50'] + list(extra), capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(report, encoding='utf-8') as f:
            return json.load(f)

    # A fake game that clears a w x h render target to 0xFF2060A0 (ARGB) and
    # reads it into a buffer of `size` bytes, as Kha's Image does on Krom.
    READ_GAME = (
        'Krom.init("Fake", 320, 240);\n'
        'var rt = Krom.createRenderTarget(%d, %d, 0, 0, 0);\n'
        'var image = { renderTarget_: rt };\n'
        'Krom.setCallback(function () {\n'
        '  Krom.begin(image, null); Krom.clear(1, 0xFF2060A0, 0, 0); Krom.end();\n'
        '  var buf = new ArrayBuffer(%d);\n'
        '  Krom.getRenderTargetPixels(rt, buf);\n'
        '  Krom.log("bytes " + Array.prototype.slice.call(new Uint8Array(buf)).join(","));\n'
        '  Krom.requestShutdown();\n'
        '});\n')

    def test_headless_models_direct3d11_row_padding(self):
        # Enough room: rows of 4 pixels take 256 bytes (16 pixel bytes, then padding).
        rep = self.run_fake_game(self.READ_GAME % (4, 2, 600))
        self.assertEqual(rep['native_errors'], [])
        self.assertIsNone(rep['stopped'])
        data = [int(x) for x in next(ln for ln in rep['log'] if ln.startswith('bytes '))[6:].split(',')]
        self.assertEqual(data[:16], [0x20, 0x60, 0xA0, 0xFF] * 4)
        self.assertEqual(data[16:256], [0xCD] * 240)
        self.assertEqual(data[256:260], [0x20, 0x60, 0xA0, 0xFF])
        self.assertEqual(data[512:], [0] * 88)  # past the copy: untouched
        # Tight rows (as OpenGL): 4 x 4 x 4 bytes fit a 64-byte buffer.
        rep = self.run_fake_game(self.READ_GAME % (4, 4, 64), '--row-pitch-align', '1')
        self.assertEqual(rep['native_errors'], [])

    def test_headless_stops_at_a_buffer_overrun(self):
        # What Kha's Image.getPixels() does for a 4 x 4 target: a 64-byte buffer.
        rep = self.run_fake_game(self.READ_GAME % (4, 4, 64))
        self.assertEqual(len(rep['native_errors']), 1)
        self.assertIn('copies 1024 bytes (256 per row) into a buffer of 64', rep['native_errors'][0])
        self.assertIn('would corrupt its heap', rep['stopped'])

    def test_headless_runner_with_a_fake_game(self):
        import json
        import subprocess
        node = self.node()
        if not node:
            self.skipTest('no Node.js (--node, the SDK\'s nodejs folder or PATH)')
        tmp = tempfile.mkdtemp(prefix='fuzion-unit-headless-')
        krom = os.path.join(tmp, 'krom')
        os.makedirs(krom)
        with open(os.path.join(krom, 'present.json'), 'w') as f:
            f.write('{}')
        with open(os.path.join(krom, 'krom.js'), 'w') as f:
            f.write(
                'Krom.init("Fake", 320, 240);\n'
                'var frames = 0;\n'
                'var present = Krom.loadBlob("present.json");\n'
                'Krom.log("FUZION_PROBE start args=" + Krom.getArg(Krom.getArgCount() - 1));\n'
                'Krom.setCallback(function () {\n'
                '  frames++;\n'
                '  if (frames === 2) Krom.log("absent is " + typeof Krom.loadBlob("absent.json"));\n'
                '  if (frames === 3) throw new Error("boom at frame 3");\n'
                '  if (frames === 5) { Krom.fileSaveBytes(Krom.getArg(3), new Uint8Array([104, 105]).buffer); Krom.requestShutdown(); }\n'
                '});\n')
        report = os.path.join(tmp, 'report.json')
        out = os.path.join(tmp, 'out.txt')
        r = subprocess.run([node, os.path.join(HERE, 'headless_krom', 'headless_krom.js'), krom, report,
                            '--frames', '50', '--', out], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(report, encoding='utf-8') as f:
            rep = json.load(f)
        self.assertTrue(rep['shutdown_requested'])
        self.assertIsNone(rep['stopped'])
        self.assertEqual(rep['frames'], 5)  # the runner stops before frame 6, after the frame that asked to quit
        self.assertEqual(rep['missing_files'], ['absent.json'])
        self.assertIn('FUZION_PROBE start args=' + out, rep['log'])
        self.assertIn('absent is undefined', rep['log'])
        self.assertEqual(len(rep['exceptions']), 1)
        self.assertIn('boom at frame 3', rep['exceptions'][0])
        with open(out, encoding='utf-8') as f:
            self.assertEqual(f.read(), 'hi')


class KromExit(unittest.TestCase):
    def setUp(self):
        import krom_runner
        self.kr = krom_runner

    def test_windows_crash_codes(self):
        self.assertIn('STATUS_HEAP_CORRUPTION', self.kr.describe_returncode(0xC0000374))
        self.assertIn('STATUS_ACCESS_VIOLATION', self.kr.describe_returncode(-1073741819))  # signed form
        self.assertTrue(self.kr.crashed(0xC0000409))
        self.assertIn('0xC0000999', self.kr.describe_returncode(0xC0000999))

    def test_normal_and_runner_endings(self):
        self.assertEqual(self.kr.describe_returncode(0), 'exit code 0 (Krom quit normally)')
        self.assertFalse(self.kr.crashed(0))
        self.assertEqual(self.kr.describe_returncode('stopped after the 120 s timeout'), 'stopped after the 120 s timeout')
        self.assertFalse(self.kr.crashed('stopped after the 120 s timeout'))
        self.assertEqual(self.kr.describe_returncode(3), 'exit code 3')

    def test_read_json_tolerates_partial_files(self):
        tmp = tempfile.mkdtemp(prefix='fuzion-unit-json-')
        p = os.path.join(tmp, 'progress.json')
        with open(p, 'w') as f:
            f.write('{"frames": 3, "ste')
        self.assertIsNone(self.kr.read_json(p))
        self.assertIsNone(self.kr.read_json(p + '.missing'))
        with open(p, 'w') as f:
            f.write('{"frames": 3}')
        self.assertEqual(self.kr.read_json(p), {'frames': 3})


class ProbeSource(unittest.TestCase):
    """engine/haxe/FuzionProbe.hx, the trait the harness puts into its test games."""

    PATH = os.path.join(REPO, 'engine', 'haxe', 'FuzionProbe.hx')

    def code_lines(self):
        with open(self.PATH, encoding='utf-8') as f:
            text = f.read()
        text = re.sub(r'/\*\*.*?\*\*/', '', text, flags=re.S)  # doc comments
        return [ln.split('//', 1)[0].rstrip() for ln in text.splitlines()]

    def test_no_render_target_read_through_getpixels(self):
        # Fuzion C13: Image.getPixels() gives Kinc's Direct3D 11 backend a buffer
        # without room for row padding. Only the non-Krom fallback may use it.
        lines = self.code_lines()
        uses = [i for i, ln in enumerate(lines) if re.search(r'\.getPixels\(', ln)]
        self.assertEqual(len(uses), 1, [lines[i] for i in uses])
        self.assertEqual(lines[uses[0] - 1].strip(), '#else')
        reads = [ln.strip() for ln in lines if 'Krom.getRenderTargetPixels(' in ln]
        self.assertEqual(len(reads), 2)

    def test_progress_and_final_result_files(self):
        code = '\n'.join(self.code_lines())
        self.assertIn('".progress.json"', code)
        self.assertIn('saveText(probePath, haxe.Json.stringify(res))', code)
        self.assertIn('".level2.json"', code)


class ParityTools(unittest.TestCase):
    def setUp(self):
        import parity_lib
        import references
        self.pl, self.ref = parity_lib, references
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')

    def test_png_and_ppm_round_trip(self):
        img = self.ref.npr_twirl(67, 41)
        for ext in ('png', 'ppm'):
            path = os.path.join(self.tmp, 'img.' + ext)
            self.pl.write_image(path, img)
            self.assertTrue(np.array_equal(self.pl.read_image(path), img), ext)
        self.assertTrue(np.array_equal(self.pl._png_decode_numpy(os.path.join(self.tmp, 'img.png')), img))

    def test_png_decoder_handles_all_filters(self):
        import struct
        import zlib
        rng = np.random.default_rng(3)
        img = rng.integers(0, 256, (9, 13, 3), dtype=np.uint8)
        h, w, bpp = 9, 13, 3
        rows, prev = [], np.zeros(w * bpp, dtype=np.int32)
        for y in range(h):
            cur = img[y].reshape(-1).astype(np.int32)
            ftype = y % 5
            left = np.concatenate([np.zeros(bpp, dtype=np.int32), cur[:-bpp]])
            upleft = np.concatenate([np.zeros(bpp, dtype=np.int32), prev[:-bpp]])
            if ftype == 0:
                f = cur
            elif ftype == 1:
                f = cur - left
            elif ftype == 2:
                f = cur - prev
            elif ftype == 3:
                f = cur - ((left + prev) >> 1)
            else:
                f = cur - np.array([self.pl._paeth(int(a), int(b), int(c)) for a, b, c in zip(left, prev, upleft)])
            rows.append(bytes([ftype]) + (f & 0xFF).astype(np.uint8).tobytes())
            prev = cur

        def chunk(tag, body):
            return struct.pack('>I', len(body)) + tag + body + struct.pack('>I', zlib.crc32(tag + body) & 0xFFFFFFFF)

        path = os.path.join(self.tmp, 'filters.png')
        with open(path, 'wb') as fh:
            fh.write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
                     + chunk(b'IDAT', zlib.compress(b''.join(rows))) + chunk(b'IEND', b''))
        self.assertTrue(np.array_equal(self.pl._png_decode_numpy(path), img))

    def test_metrics(self):
        img = self.ref.npr_twirl(64, 64)
        m, _ = self.pl.compare(img, img)
        self.assertEqual((m['delta_e_ok_max'], m['identical_pixels_pct']), (0.0, 100.0))
        self.assertAlmostEqual(m['ssim_lightness'], 1.0, places=6)
        inv = 255 - img
        m, _ = self.pl.compare(img, inv)
        self.assertEqual(m['pixels_over_threshold_pct'], 100.0)
        self.assertAlmostEqual(m['delta_e_ok_mean'], 100.0, places=1)  # black <-> white is dE_OK 1.0 (x100)
        ok, reasons = self.pl.evaluate(m)
        self.assertFalse(ok)
        self.assertTrue(reasons)

    def test_analytic_reference(self):
        flat = self.ref.npr_twirl(64, 64, amount=0.0, scale=8.0)
        # amount 0: plain 8x8 checker, white where the cell parities differ. Image row 0 is
        # v ~ 1 (cell y = 7), so the top-left cell (0, 7) is white and the bottom-left (0, 0) black.
        self.assertEqual(int(flat[0, 0, 0]), 255)
        self.assertEqual(int(flat[-1, 0, 0]), 0)
        self.assertEqual(int(flat[0, 8, 0]), 0)
        self.assertAlmostEqual(float((flat[:, :, 0] > 0).mean()), 0.5)
        tw = self.ref.npr_twirl(64, 64)
        self.assertFalse(np.array_equal(flat, tw))



@unittest.skipIf(np is None, 'numpy not installed')
class LightModel(unittest.TestCase):
    """tools/parity/light_model.py: the analytic reference for Phase 3 lighting."""

    def setUp(self):
        import light_model
        self.lm = light_model

    @staticmethod
    def numeric_sphere(z, f, nt=600, nphi=1200):
        """Cosine-weighted, horizon-clipped integral over a spherical cap of
        half-angle asin(sqrt(f)) whose axis is at cos(theta) = z from the normal,
        by the midpoint rule, normalised by pi * f."""
        alpha = math.asin(math.sqrt(f))
        theta = math.acos(z)
        t = (np.arange(nt) + 0.5) / nt * alpha
        phi = (np.arange(nphi) + 0.5) / nphi * 2 * math.pi
        tt, pp = np.meshgrid(t, phi, indexing='ij')
        cos_n = math.cos(theta) * np.cos(tt) + math.sin(theta) * np.sin(tt) * np.cos(pp)
        integrand = np.maximum(cos_n, 0.0) * np.sin(tt)
        return integrand.sum() * (alpha / nt) * (2 * math.pi / nphi) / (math.pi * f)

    def test_closed_form_matches_numeric_integration(self):
        for z in (-0.9, -0.5, -0.2, 0.0, 0.1, 0.3, 0.6, 0.95):
            for f in (0.01, 0.1, 0.3, 0.6, 0.9):
                got = float(self.lm.sphere_integral_exact(z, f))
                self.assertAlmostEqual(got, self.numeric_sphere(z, f), delta=2e-5, msg=f'z={z} f={f}')

    def test_closed_form_limits(self):
        z = np.linspace(-1, 1, 101)
        self.assertLess(float(np.abs(self.lm.sphere_integral_exact(z, 0.0) - np.maximum(z, 0)).max()), 1e-12)
        self.assertLess(float(np.abs(self.lm.sphere_integral_exact(z, 1e-9) - np.maximum(z, 0)).max()), 1e-3)
        # f = 1: the light covers the whole hemisphere around its axis -> (1 + z) / 2.
        self.assertLess(float(np.abs(self.lm.sphere_integral_exact(z, 1.0) - (1 + z) / 2).max()), 1e-9)

    def test_node_sampling_equals_closed_form_at_nodes(self):
        k = np.arange(64) / 63
        zz, ff = np.meshgrid(k * 2 - 1, k)
        diff = np.abs(self.lm.sphere_integral_nodes(zz, ff) - self.lm.sphere_integral_exact(zz, ff))
        self.assertLess(float(diff.max()), 1e-12)

    def test_goo_table(self):
        goo = os.environ.get('FUZION_GOO_SOURCE')
        table = self.lm.goo_table_from_source(goo) if goo else None
        if table is None:
            self.skipTest('no Goo Engine source checkout (run_tests.py --goo-source, or FUZION_GOO_SOURCE)')
        # Goo's table holds the same closed form at the same nodes ...
        self.assertLess(float(np.abs(table - self.lm.sphere_integral_table()).max()), 5e-6)
        # ... and Fuzion's sampling follows Goo's lookup (16-bit table, 8-bit filter
        # weights) within the M0 acceptance of 1e-3, while the exact curve does not.
        z = np.linspace(-1, 1, 701)
        zz, ff = np.meshgrid(z, np.linspace(0, 1, 701))
        goo = self.lm.sphere_integral_goo(zz, ff, table)
        self.assertLess(float(np.abs(self.lm.sphere_integral_nodes(zz, ff) - goo).max()), 1e-3)
        self.assertGreater(float(np.abs(self.lm.sphere_integral_exact(zz, ff) - goo).max()), 1e-2)

    def test_units_against_armory(self):
        self.assertAlmostEqual(self.lm.goo_over_armory('POINT'), 2.533, places=3)
        self.assertAlmostEqual(self.lm.goo_over_armory('SUN'), 0.979, places=3)
        goo = self.lm.diffuse_radiance('POINT', (1, 1, 1), 1000.0, 1.0, dist=20.0, radius=0.001)
        arm = self.lm.armory_diffuse('POINT', (1, 1, 1), 1000.0, 1.0, dist=20.0)
        self.assertAlmostEqual(float(goo[0] / arm[0]), 2.533, places=3)
        goo = self.lm.diffuse_radiance('SUN', (1, 1, 1), 3.0, 1.0, sun_angle=1e-4)
        self.assertAlmostEqual(float(goo[0]), 3.0 / math.pi, places=5)

    def test_point_light_falloff(self):
        # Soft falloff: C E I / (4 pi^2 (d^2 + r^2)); facing the light, I is ~1 for a small light.
        d, r = 2.0, 0.25
        got = float(self.lm.diffuse_radiance('POINT', (1, 1, 1), 100.0, 1.0, dist=d, radius=r)[0])
        ff = r * r / (d * d + r * r)
        want = 100.0 * float(self.lm.sphere_integral_nodes(1.0, ff)) / (4 * math.pi ** 2 * (d * d + r * r))
        self.assertAlmostEqual(got, want, places=9)
        inside = self.lm.light_diffuse('POINT', 0.3, dist=0.1, r=0.25, soft_falloff=False)
        self.assertEqual(float(inside), 1.0)

    def test_visibility_terms(self):
        self.assertEqual(float(self.lm.distance_window(0.0, 10.0)), 1.0)
        self.assertEqual(float(self.lm.distance_window(10.0, 10.0)), 0.0)
        self.assertGreater(float(self.lm.distance_window(5.0, 10.0)), 0.0)
        R = self.lm.influence_radius((1, 1, 1), 1000.0)
        self.assertAlmostEqual(R, math.sqrt(10.0 / 0.01), places=9)
        fwd, right, up = (0, 0, -1), (1, 0, 0), (0, 1, 0)  # light at the origin shining down
        on_axis = self.lm.spot_mask(np.array([0.0, 0.0, 5.0]), fwd, right, up, math.radians(45), 0.15)
        outside = self.lm.spot_mask(np.array([-4.0, 0.0, 1.0]), fwd, right, up, math.radians(45), 0.15)
        behind = self.lm.spot_mask(np.array([0.0, 0.0, -5.0]), fwd, right, up, math.radians(45), 0.15)
        self.assertEqual((float(on_axis), float(outside), float(behind)), (1.0, 0.0, 0.0))

    def test_shader_info_quirks(self):
        lights = [{'kind': 'SUN', 'color': (1, 1, 1), 'energy': 2.0, 'direction': (0, 0, -1), 'visibility': 0.0},
                  {'kind': 'SUN', 'color': (1, 1, 1), 'energy': 2.0, 'direction': (0, 0, -1), 'visibility': 1.0}]
        out = self.lm.shader_info(lights, (0, 0, 1), (0, 0, 0))
        self.assertAlmostEqual(out['half_lambert'], 2.0)       # a sum over lights, not an average
        self.assertAlmostEqual(out['cast_shadows'], 0.5)       # weighted mean of visibility
        one = self.lm.shader_info(lights[1:], (0, 0, 1), (0, 0, 0))['diffuse_shading']
        self.assertTrue(np.allclose(out['diffuse_shading'], 2 * one))  # visibility ignored

    def test_area_lights_are_not_approximated(self):
        with self.assertRaises(NotImplementedError):
            self.lm.light_diffuse('AREA', 1.0, dist=1.0)


class SphereIntegralGLSL(unittest.TestCase):
    """engine/fuzion_armory/glsl/fz_sphere_integral.glsl executed on an OpenGL 4.5
    GPU (a software one is enough), against the Python model."""

    def test_glsl_matches_model(self):
        if np is None:
            self.skipTest('numpy not installed')
        import json
        import subprocess
        import light_model
        python = os.environ.get('FUZION_GL_PYTHON') or sys.executable
        out = os.path.join(tempfile.mkdtemp(prefix='fuzion-glsl-'), 'si.npy')
        n = 253  # not a multiple of 63: most samples fall between the nodes
        r = subprocess.run([python, os.path.join(HERE, 'glsl_snippet_eval.py'), '--snippet', 'fz_sphere_integral',
                            '--call', 'fz_sphere_integral(a, b)', '--a', '-1', '1', '--b', '0', '1',
                            '--size', str(n), '--out', out], capture_output=True, text=True, timeout=300)
        if r.returncode == 3:
            self.skipTest(json.loads(r.stdout.strip().splitlines()[-1]).get('skipped', 'no GPU'))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        got = np.load(out)
        k = np.arange(n) / (n - 1)
        zz, ff = np.meshgrid(k * 2 - 1, k)
        self.assertLess(float(np.abs(got - light_model.sphere_integral_nodes(zz, ff)).max()), 1e-4)
        goo = os.environ.get('FUZION_GOO_SOURCE')
        table = light_model.goo_table_from_source(goo) if goo else None
        if table is not None:
            self.assertLess(float(np.abs(got - light_model.sphere_integral_goo(zz, ff, table)).max()), 1e-3)


class CubeShadowScaleGLSL(unittest.TestCase):
    """engine/fuzion_armory/glsl/fz_shadows.glsl executed on an OpenGL 4.5 GPU:
    fz_cube_shadow_scale against Goo's cube-shadow distance (lights_lib.glsl,
    sample_cube_shadow: max(near, max |cubevec| - bias) with cubevec in the
    light's own axes), computed here with a rotation matrix rather than the
    snippet's quaternion formula."""

    Q = (0.3, -0.5, 0.2, 0.0)  # x, y, z; w filled in to make it a unit quaternion
    DIST, BIAS, NEAR = 1.7, 0.3, 0.05

    def test_glsl_matches_goo_model(self):
        if np is None:
            self.skipTest('numpy not installed')
        import json
        import subprocess
        x, y, z, _ = self.Q
        w = math.sqrt(1.0 - x * x - y * y - z * z)
        python = os.environ.get('FUZION_GL_PYTHON') or sys.executable
        out = os.path.join(tempfile.mkdtemp(prefix='fuzion-glsl-'), 'cube.npy')
        n = 97
        v = f'{self.DIST!r} * vec3(sin(b) * cos(a), sin(b) * sin(a), cos(b))'
        call = f'fz_cube_shadow_scale({v}, vec4({x!r}, {y!r}, {z!r}, {w!r}), {self.BIAS!r}, {self.NEAR!r})'
        r = subprocess.run([python, os.path.join(HERE, 'glsl_snippet_eval.py'), '--snippet', 'fz_shadows',
                            '--call', call, '--a', '0', str(2 * math.pi), '--b', '0', str(math.pi),
                            '--size', str(n), '--out', out], capture_output=True, text=True, timeout=300)
        if r.returncode == 3:
            self.skipTest(json.loads(r.stdout.strip().splitlines()[-1]).get('skipped', 'no GPU'))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        got = np.load(out)
        k = np.arange(n) / (n - 1)
        aa, bb = np.meshgrid(k * 2 * math.pi, k * math.pi)
        vec = self.DIST * np.stack([np.sin(bb) * np.cos(aa), np.sin(bb) * np.sin(aa), np.cos(bb)], axis=-1)
        rot = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        local = vec @ rot  # rows: rot.T @ v, world to the light's axes
        axis = np.abs(local).max(axis=-1)
        want = np.maximum(self.NEAR, axis - self.BIAS) / axis
        self.assertLess(float(np.abs(got - want).max()), 1e-5)
        # The light's rotation matters: with the world axes the factor differs
        world_axis = np.abs(vec).max(axis=-1)
        self.assertGreater(float(np.abs(np.maximum(self.NEAR, world_axis - self.BIAS) / world_axis - want).max()), 0.01)


class GpuInfo(unittest.TestCase):
    """tools/baseline/gpu_info.py parsers (the sampling itself needs Windows)."""

    TYPEPERF = '\n'.join([
        '',
        '"(PDH-CSV 4.0) (Coordinated Universal Time)(0)",'
        '"\\\\HOST\\GPU Engine(pid_4242_luid_0x00000000_0x0001D2F3_phys_0_eng_0_engtype_3D)\\Utilization Percentage",'
        '"\\\\HOST\\GPU Engine(pid_4242_luid_0x00000000_0x0000A1B2_phys_0_eng_0_engtype_3D)\\Utilization Percentage",'
        '"\\\\HOST\\GPU Engine(pid_4242_luid_0x00000000_0x0001D2F3_phys_0_eng_5_engtype_Copy)\\Utilization Percentage",'
        '"\\\\HOST\\GPU Engine(pid_777_luid_0x00000000_0x0000A1B2_phys_0_eng_0_engtype_3D)\\Utilization Percentage"',
        '"12/13/2026 12:00:01.000","55.0","0.5","1.0","90.0"',
        '"12/13/2026 12:00:02.000","65.0","0.0","3.0","90.0"',
        'Exiting, please wait...',
        'The command completed successfully.',
    ])
    SMI = '\n'.join([
        '+-----------------------------------------------------------------------------------------+',
        '| NVIDIA-SMI 581.00                 Driver Version: 581.00         CUDA Version: 13.0     |',
        '|   0  NVIDIA GeForce RTX 5070 ...  WDDM  |   00000000:01:00.0  On |                  N/A |',
        '| Processes:                                                                              |',
        '|    0   N/A  N/A            4242    C+G   ...\\Krom\\Krom.exe                     N/A      |',
    ])

    def test_typeperf(self):
        import gpu_info
        engines = gpu_info.parse_typeperf(self.TYPEPERF, 4242)
        self.assertEqual(set(engines), {'luid_0x00000000_0x0001D2F3', 'luid_0x00000000_0x0000A1B2'})
        self.assertEqual(engines['luid_0x00000000_0x0001D2F3']['3D'], [60.0])
        self.assertEqual(engines['luid_0x00000000_0x0001D2F3']['other'], {'Copy': [2.0]})
        self.assertEqual(gpu_info.busiest_3d(engines), ('luid_0x00000000_0x0001D2F3', 60.0))
        self.assertEqual(gpu_info.parse_typeperf('no csv here', 4242), {})

    def test_luid_key_matches_counter_text(self):
        import gpu_info
        self.assertEqual(gpu_info.luid_key(0, 0x1D2F3), 'luid_0x00000000_0x0001D2F3')
        self.assertEqual(gpu_info.luid_key(-1, 5), 'luid_0xFFFFFFFF_0x00000005')

    def test_nvidia_smi(self):
        import gpu_info
        names, listed = gpu_info.parse_nvidia_smi(self.SMI, 4242)
        self.assertEqual(names, ['NVIDIA GeForce RTX 5070 ...'])
        self.assertTrue(listed)
        self.assertFalse(gpu_info.parse_nvidia_smi(self.SMI, 424)[1])

    # The M0 test laptop, as measured in the final M0 Windows run. DXGI lists
    # every display output on the NVIDIA adapter and none on Intel.
    NV, IN = 'luid_0x00000000_0x00014C15', 'luid_0x00000000_0x00014714'
    ADAPTERS = [{'luid': 'luid_0x00000000_0x00014714', 'description': 'Intel(R) Graphics', 'vendor': 'Intel',
                 'outputs': 0},
                {'luid': 'luid_0x00000000_0x00014C15', 'description': 'NVIDIA GeForce RTX 5070 Laptop GPU',
                 'vendor': 'NVIDIA', 'outputs': 5}]
    MEMORY_CSV = '\n'.join([
        '"(PDH-CSV 4.0) (Coordinated Universal Time)(0)",'
        '"\\\\HOST\\GPU Process Memory(pid_4242_luid_0x00000000_0x00014C15_phys_0)\\Dedicated Usage",'
        '"\\\\HOST\\GPU Process Memory(pid_4242_luid_0x00000000_0x00014C15_phys_0)\\Shared Usage",'
        '"\\\\HOST\\GPU Process Memory(pid_4242_luid_0x00000000_0x00014714_phys_0)\\Shared Usage",'
        '"\\\\HOST\\GPU Process Memory(pid_77_luid_0x00000000_0x00014714_phys_0)\\Shared Usage"',
        '"12/13/2026 12:00:01.000","162424115","9883852","22754099","999999999"',
        '"12/13/2026 12:00:02.000","162424115","9883852","22754099","999999999"',
    ])

    def test_memory(self):
        import gpu_info
        mem = gpu_info.parse_memory(self.MEMORY_CSV, 4242)
        self.assertEqual({k: round(v, 1) for k, v in mem[self.NV].items()},
                         {'dedicated_mb': 154.9, 'shared_mb': 9.4})
        self.assertEqual({k: round(v, 1) for k, v in mem[self.IN].items()},
                         {'dedicated_mb': 0.0, 'shared_mb': 21.7})
        self.assertEqual(gpu_info.parse_memory(self.MEMORY_CSV, 5), {})

    def test_hybrid_laptop_renders_on_the_memory_holder(self):
        import gpu_info
        # perf_lights_4 in the final M0 run: Intel's 3D engine busier for Krom than NVIDIA's.
        engines = {self.NV: {'3D': [27.37], 'other': {'Copy': [9.03]}}, self.IN: {'3D': [36.4], 'other': {}}}
        mem = gpu_info.parse_memory(self.MEMORY_CSV, 4242)
        info = gpu_info.classify({'adapters': self.ADAPTERS, 'errors': [], 'alive_throughout': True,
                                  'nvidia_smi': {'gpus': ['NVIDIA GeForce RTX 5070 ...'], 'lists_process': True,
                                                 'process_alive': True},
                                  'cpu_percent_of_one_core': 110.7}, engines, mem)
        # The rule of the first M0 run (busiest 3D engine) picks Intel here.
        self.assertEqual(gpu_info.busiest_3d(engines)[0], self.IN)
        self.assertEqual(info['render_adapter'], 'NVIDIA GeForce RTX 5070 Laptop GPU')
        self.assertEqual(info['render_basis'], 'memory')
        self.assertEqual(info['also_working'], [{'adapter': 'Intel(R) Graphics', '3d_pct': 36.4, 'memory_mb': 21.7}])
        self.assertNotIn('hybrid', info)
        text = gpu_info.summary(info)
        self.assertTrue(text.startswith("NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; "
                                        "3D engine 27.37% busy)"), text)
        self.assertIn('also working for Krom: Intel(R) Graphics (3D engine 36.4%, 21.7 MB)', text)
        self.assertNotIn('drives the display', text)
        self.assertIn('nvidia-smi lists Krom', text)
        self.assertIn('Krom CPU 110.7% of one core', text)
        self.assertEqual(gpu_info.adapter_key(info), 'NVIDIA GeForce RTX 5070 Laptop GPU')
        # Rendering on Intel: Intel holds the memory, so Intel is named.
        info2 = gpu_info.classify({'adapters': self.ADAPTERS, 'errors': []},
                                  {self.IN: {'3D': [60.0], 'other': {}}},
                                  {self.IN: {'dedicated_mb': 0.0, 'shared_mb': 380.0}})
        self.assertEqual(info2['render_adapter'], 'Intel(R) Graphics')
        self.assertEqual(info2['also_working'], [])

    def test_inconclusive_memory_names_no_adapter(self):
        import gpu_info
        # Like the stock gameplay runs of the final M0 run: Krom stopped early
        # at the C10 exception holding 38.8 MB on NVIDIA, and memory did not
        # decide (Intel's share was not kept in that record; 21.7 MB is its
        # share in the frame-time runs). The retest's rule fell back to engine
        # load and named Intel, so runtime.gpu reported two adapters.
        info = gpu_info.classify({'adapters': self.ADAPTERS, 'errors': []},
                                 {self.IN: {'3D': [7.28], 'other': {}}, self.NV: {'3D': [1.11], 'other': {}}},
                                 {self.NV: {'dedicated_mb': 29.4, 'shared_mb': 9.4},
                                  self.IN: {'dedicated_mb': 0.0, 'shared_mb': 21.7}})
        self.assertNotIn('render_adapter', info)
        self.assertEqual(gpu_info.adapter_key(info), 'not identified')
        text = gpu_info.summary(info)
        self.assertTrue(text.startswith('GPU not identified: '), text)
        self.assertIn('Intel(R) Graphics 21.7 MB, 3D 7.28%', text)
        self.assertIn('no adapter is named', text)
        # Engine load with no memory counters names nothing either.
        none = gpu_info.classify({'adapters': self.ADAPTERS, 'errors': []},
                                 {self.IN: {'3D': [35.0], 'other': {}}, self.NV: {'3D': [30.0], 'other': {}}}, {})
        self.assertEqual(gpu_info.adapter_key(none), 'not identified')

    def test_runtime_gpu_groups(self):
        import run_tests

        class Res:
            def __init__(self):
                self.cases = []

            def add(self, cid, status, detail, data=None):
                self.cases.append((cid, status, detail, data))
        nv = {'alive_throughout': True, 'render_adapter': 'NVIDIA GeForce RTX 5070 Laptop GPU',
              'render_basis': 'memory', 'render_memory_mb': 156.6, 'render_3d_utilisation': 65.9, 'errors': []}
        unknown = {'alive_throughout': True, 'errors': [], 'per_adapter': []}
        ended = {'alive_throughout': False, 'errors': []}
        reports = {'fuzion': {'perf_lights_1': {'run': {'kind': 'krom', 'gpu': nv}},
                              'lit_states': {'run': {'kind': 'krom', 'gpu': ended}}},
                   'stock': {'perf_lights_1': {'run': {'kind': 'krom', 'gpu': nv}},
                             'gameplay_forward': {'run': {'kind': 'krom', 'gpu': unknown}}}}
        res = Res()
        run_tests.check_gpu(res, reports)
        cid, status, text, data = res.cases[0]
        self.assertEqual((cid, status), ('runtime.gpu', 'info'))
        self.assertTrue(text.startswith('Krom rendered on NVIDIA GeForce RTX 5070 Laptop GPU in every run where '
                                        'the adapter was identified'), text)
        self.assertEqual(data['by_adapter']['not identified'], ['stock/gameplay_forward'])

    def test_summary(self):
        import gpu_info
        self.assertEqual(gpu_info.summary(None), 'GPU not identified (no sample)')
        ended = {'alive_throughout': False, 'errors': ['Krom ended before the GPU sample started']}
        self.assertEqual(gpu_info.summary(ended), 'GPU not sampled: Krom ended before the sample finished')
        self.assertEqual(gpu_info.adapter_key(ended), 'not sampled (Krom ended first)')
        self.assertEqual(gpu_info.adapter_key(None), 'not sampled')
        if os.name != 'nt':
            self.assertIn('Windows only', ' '.join(gpu_info.sample(1)['errors']))


class GooSettings(unittest.TestCase):
    """The Goo reference-render settings record and its check (run_tests.goo_settings_problems)."""

    SOURCE = os.path.join(REPO, 'tools', 'parity', 'goo_reference_render.py')

    def test_problems(self):
        import run_tests
        ok = {'settings': [{'setting': 'render.use_motion_blur', 'value': False, 'target': False},
                           {'setting': 'render.filter_size', 'value': 1e-9, 'target': 0.0},
                           {'setting': 'eevee.shadow_cube_size', 'value': '512', 'target': '512'},
                           {'setting': 'eevee.light_threshold', 'value': 0.01, 'pinned': False}],
              'settings_missing': [], 'world': {'uniform': True}}
        self.assertEqual(run_tests.goo_settings_problems(ok), [])
        missing = dict(ok, settings_missing=['eevee.use_soft_shadows'])
        self.assertIn('lacks', run_tests.goo_settings_problems(missing)[0])
        unset = dict(ok, settings=ok['settings'] + [{'setting': 'eevee.taa_render_samples', 'value': 64, 'target': 1}])
        self.assertIn('did not take the pinned value', run_tests.goo_settings_problems(unset)[0])
        self.assertTrue(run_tests.goo_settings_problems(dict(ok, world={'uniform': False, 'detail': 'texture'})))
        # A boolean is never "close" to a number.
        self.assertFalse(run_tests.same_setting(True, 1.0 + 1e-9) and run_tests.same_setting(False, 1))

    def test_motion_blur_is_pinned_through_its_only_switch(self):
        text = open(self.SOURCE, encoding='utf-8').read()
        self.assertIn("pin(report, 'render', r, 'use_motion_blur', False", text)
        self.assertNotIn("'eevee.use_motion_blur'", text)
        self.assertNotRegex(text, r"\('use_motion_blur', '[^']*'\),\s*\n\s*\('use_volumetric_lights'")

    def test_goo_source_reads_r_mblur(self):
        """Goo's legacy EEVEE gates motion blur on scene.render.use_motion_blur (R_MBLUR) only."""
        goo = os.environ.get('FUZION_GOO_SOURCE')
        cc = os.path.join(goo or '', 'source', 'blender', 'draw', 'engines', 'gooengine', 'eevee_motion_blur.cc')
        if not goo or not os.path.isfile(cc):
            self.skipTest('no Goo Engine legacy-EEVEE source (FUZION_GOO_SOURCE with draw/engines/gooengine)')
        text = open(cc, encoding='utf-8', errors='replace').read()
        self.assertRegex(text, r'scene->r\.mode\s*&\s*R_MBLUR')
        self.assertNotIn('SCE_EEVEE_MOTION_BLUR_ENABLED', text)
        engine = open(os.path.join(os.path.dirname(cc), 'eevee_engine.cc'), encoding='utf-8', errors='replace').read()
        self.assertRegex(engine, r'do_motion_blur\s*=\s*\(scene->r\.mode\s*&\s*R_MBLUR\)')


class C9Identity(unittest.TestCase):
    """run_tests.c9_only: what a Goo-free scene may differ by after patch 0006."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='fuzion-c9-')
        self.rel = 'build/compiled/Shaders/compositor_pass.frag.glsl'
        self.inc = 'build/compiled/Shaders/compiled.inc'
        with open(os.path.join(REPO, 'sdk', 'patches', '0006-Add-a-Standard-sRGB-output-transform-Fuzion-C9.patch'),
                  encoding='utf-8') as f:
            patch = f.read()
        section = next(part for part in patch.split('\ndiff --git ') if part.startswith('a/armory/Shaders/compositor_pass/'))
        self.block = ''.join(ln[1:] + '\n' for ln in section.splitlines() if ln.startswith('+') and not ln.startswith('+++'))
        self.assertIn('#ifdef _CToneStandard', self.block)

    def write(self, side, rel, text):
        path = os.path.join(self.tmp, side, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(text)

    def test_block_only(self):
        import run_tests
        stock = '\t#ifdef _CToneCustom\n\tx = 1.0;\n\t#endif\n}\n'
        self.write('stock', self.rel, stock)
        self.write('fuzion', self.rel, stock.replace('}\n', self.block + '}\n'))
        self.assertTrue(run_tests.c9_only(os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'), self.rel))
        self.write('fuzion', self.rel, stock.replace('}\n', self.block + '\tx = 2.0;\n}\n'))
        self.assertIsNone(run_tests.c9_only(os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'), self.rel))

    def test_define_only_where_selected(self):
        import run_tests
        self.write('stock', self.inc, '#define _Sun\n')
        self.write('fuzion', self.inc, '#define _Sun\n#define _CToneStandard\n')
        st, fz = os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion')
        self.assertTrue(run_tests.c9_only(st, fz, self.inc, define_allowed=True))
        self.assertIsNone(run_tests.c9_only(st, fz, self.inc, define_allowed=False))

    def test_d13_light_limits_only_in_lit_projects(self):
        import run_tests
        stock = '#define _Sun\nconst int maxLights = 4;\nconst int maxLightsCluster = 4;\nconst float clusterNear = 3.0;\n'
        st, fz = os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion')
        self.write('stock', self.inc, stock)
        self.write('fuzion', self.inc, stock.replace('= 4;\nconst int maxLightsCluster = 4', '= 16;\nconst int maxLightsCluster = 16')
                   .replace('#define _Sun\n', '#define _Sun\n#define _CToneStandard\n'))
        what = run_tests.c9_only(st, fz, self.inc, define_allowed=True, max_lights_allowed=True)
        self.assertIn('maxLights 16 and maxLightsCluster 16', what)
        self.assertIn('_CToneStandard', what)
        self.assertIsNone(run_tests.c9_only(st, fz, self.inc, define_allowed=True), 'Goo-free projects keep 4')
        # anything else that differs is not explained
        self.write('fuzion', self.inc, stock.replace('= 4;\nconst int maxLightsCluster = 4', '= 16;\nconst int maxLightsCluster = 16')
                   .replace('3.0', '2.0'))
        self.assertIsNone(run_tests.c9_only(st, fz, self.inc, max_lights_allowed=True))
        # a stock limit other than 4 (the atlas: Max Lights already applies) is not D13
        self.write('stock', self.inc, stock.replace('= 4;', '= 8;'))
        self.write('fuzion', self.inc, stock.replace('= 4;', '= 16;'))
        self.assertIsNone(run_tests.c9_only(st, fz, self.inc, max_lights_allowed=True))


@unittest.skipIf(np is None, 'numpy not installed')
class TransferReference(unittest.TestCase):
    """tools/parity/references.py: the lit_transfer grey ramp."""

    def test_reference_passes_itself_and_gamma_22_fails(self):
        import references as ref
        img = ref.lit_transfer(512, 512)
        self.assertEqual(ref.compare_transfer(img)['max_error_steps'], 0.0)
        top, bottom = ref.transfer_values()
        lin = np.where((np.arange(512) < 256)[:, None], np.repeat(top, 16)[None, :], np.repeat(bottom, 16)[None, :])
        gamma = np.repeat(np.rint(np.clip(lin, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)[:, :, None], 3, axis=2)
        r = ref.compare_transfer(gamma)
        self.assertFalse(r['ok'])
        self.assertEqual(r['max_error_steps'], 9.0)  # pow(1/2.2) vs sRGB near black
        self.assertEqual(r['worst']['half'], 'bottom')

    def test_known_srgb_values(self):
        import references as ref
        enc = ref.srgb_encode([0.0, 0.0031308, 0.18, 0.5, 1.0, 2.0])
        self.assertAlmostEqual(float(enc[1]), 0.0031308 * 12.92, places=6)
        self.assertEqual([int(round(v * 255)) for v in enc[2:]], [118, 188, 255, 255])


class ProbeStatesSource(unittest.TestCase):
    """FuzionProbe.hx states, timing and pose-hold code paths."""

    def test_states_and_perf_modes(self):
        with open(os.path.join(REPO, 'engine', 'haxe', 'FuzionProbe.hx'), encoding='utf-8') as f:
            code = f.read()
        for arg in ('--fuzion-states=', '--fuzion-perf-seconds=', '--fuzion-warmup-seconds='):
            self.assertIn(f'"{arg}"', code)
        self.assertIn('".states.json"', code)
        self.assertIn('".perf.json"', code)
        # The bone track must be typed: kha.arrays.Uint32Array is a byte view on
        # Krom, so indexing it through Dynamic reads undefined (a NaN pose).
        self.assertIn('var track: iron.data.SceneFormat.TTrack = null;', code)
        self.assertNotRegex(code, r'var track: Dynamic')


# --------------------------------------------------------------------------
# Phase 3 M1: lit-node materials and Shader to RGB.
class _Link:
    def __init__(self, from_node, muted=False):
        self.from_node, self.is_muted = from_node, muted


class _Node:
    """A node of a stand-in material node tree (litnodes walks these)."""
    _next = [1]

    def __init__(self, type_, inputs=(), mute=False, node_tree=None, is_active_output=True):
        self.type, self.mute, self.node_tree, self.is_active_output = type_, mute, node_tree, is_active_output
        self.inputs = [types.SimpleNamespace(links=list(links)) for links in inputs]
        self._ptr = _Node._next[0]
        _Node._next[0] += 1

    def as_pointer(self):
        return self._ptr


def _material(nodes):
    tree = types.SimpleNamespace(nodes=nodes, as_pointer=lambda: id(nodes))
    return types.SimpleNamespace(use_nodes=True, node_tree=tree, name='M')


class LitNodeDetection(unittest.TestCase):
    """fuzion_armory.litnodes: which materials are lit-node materials."""

    @classmethod
    def setUpClass(cls):
        import_extension()
        cls.ln = importlib.import_module('fuzion_armory.litnodes')

    def chain(self, s2r_mute=False, link_muted=False, grouped=False):
        diff = _Node('BSDF_DIFFUSE')
        if grouped:
            inner = _Node('SHADERTORGB', inputs=[[_Link(diff)]])
            group_tree = types.SimpleNamespace(nodes=[diff, inner], as_pointer=lambda: 99)
            s2r = _Node('GROUP', node_tree=group_tree)
        else:
            s2r = _Node('SHADERTORGB', inputs=[[_Link(diff)]], mute=s2r_mute)
        emis = _Node('EMISSION', inputs=[[_Link(s2r, muted=link_muted)], []])
        out = _Node('OUTPUT_MATERIAL', inputs=[[_Link(emis)]])
        return _material([diff, s2r, emis, out])

    def test_shader_to_rgb_reaching_the_output(self):
        self.assertTrue(self.ln.is_lit_node(self.chain()))
        self.assertTrue(self.ln.is_lit_node(self.chain(grouped=True)), 'inside a node group')

    def test_not_lit(self):
        self.assertFalse(self.ln.is_lit_node(self.chain(s2r_mute=True)), 'a muted Shader to RGB')
        self.assertFalse(self.ln.is_lit_node(self.chain(link_muted=True)), 'reached only through a muted link')
        diff = _Node('BSDF_DIFFUSE')
        stray = _Node('SHADERTORGB', inputs=[[_Link(diff)]])
        out = _Node('OUTPUT_MATERIAL', inputs=[[_Link(diff)]])
        self.assertFalse(self.ln.is_lit_node(_material([diff, stray, out])), 'not connected to the output')
        self.assertFalse(self.ln.is_lit_node(None))
        self.assertFalse(self.ln.is_lit_node(types.SimpleNamespace(use_nodes=False, node_tree=None)))


class Patch0015(unittest.TestCase):
    """SDK patch 0015: an extension node type handled only where its condition holds."""

    def setUp(self):
        self.nm = patched_node_meta()
        self.node = types.SimpleNamespace(type='BSDF_TOON', bl_idname='ShaderNodeBsdfToon')

    def test_patch_files_and_removed_lines(self):
        with open(os.path.join(REPO, 'sdk', 'patches', PATCH_0015), encoding='utf-8') as f:
            text = f.read()
        self.assertEqual(re.findall(r'^diff --git a/(\S+) b/', text, re.M),
                         ['armory/blender/arm/exporter.py', 'armory/blender/arm/material/node_meta.py'])
        removed = [ln[1:].strip() for ln in text.splitlines() if ln.startswith('-') and not ln.startswith('---')]
        self.assertEqual(removed, ['return sign + node_meta.extension_cull_signature(mat)',
                                   'def register_extension_node(type_identifier: str, meta: MaterialNodeMeta) -> None:',
                                   'return type_identifier in EXTENSION_NODES'],
                         'the material signature gains a term, register_extension_node an optional argument '
                         'and the membership test a condition')
        exporter = patch_post_image(patch_file_section(text, 'armory/blender/arm/exporter.py'), 0)
        self.assertIn('return sign + node_meta.extension_cull_signature(mat) '
                      '+ node_meta.extension_condition_signature(mat)', exporter)

    @staticmethod
    def _tree(*nodes):
        tree = types.SimpleNamespace(nodes=list(nodes))
        tree.as_pointer = lambda: id(tree)
        return tree

    @staticmethod
    def _node(type_, bl_idname='', tree=None):
        return types.SimpleNamespace(type=type_, bl_idname=bl_idname, node_tree=tree)

    def test_condition_signature(self):
        sig = self.nm.extension_condition_signature
        toon = self._node('BSDF_TOON', 'ShaderNodeBsdfToon')
        mat = types.SimpleNamespace(node_tree=self._tree(toon, self._node('OUTPUT_MATERIAL')))
        self.assertEqual(sig(mat), '', 'no conditional node types registered: stock signature')
        self.nm.register_extension_node('BSDF_TOON', self.nm.MaterialNodeMeta('p'))
        self.assertEqual(sig(mat), '', 'registered without a condition: stock signature, as before patch 0015')
        state = {'holds': False}
        self.nm.register_extension_node('BSDF_TOON', self.nm.MaterialNodeMeta('p'),
                                        applies=lambda n: state['holds'])
        self.assertEqual(sig(mat), '', 'condition declines: stock signature')
        state['holds'] = True
        self.assertEqual(sig(mat), '|ext:BSDF_TOON', 'condition holds: the signature changes, so the cache rebuilds')
        self.assertEqual(sig(types.SimpleNamespace(node_tree=self._tree(self._node('BSDF_DIFFUSE')))), '',
                         'a material without the node type keeps its signature')
        self.assertEqual(sig(None), '')
        self.assertEqual(sig(types.SimpleNamespace(node_tree=None)), '')

    def test_condition_signature_in_node_groups(self):
        self.nm.register_extension_node('BSDF_TOON', self.nm.MaterialNodeMeta('p'), applies=lambda n: True)
        self.nm.register_extension_node('FzCustom', self.nm.MaterialNodeMeta('c'), applies=lambda n: True)
        inner = self._tree(self._node('BSDF_TOON'), self._node('CUSTOM', 'FzCustom'))
        middle = self._tree(self._node('GROUP', tree=inner), self._node('GROUP', tree=inner))
        mat = types.SimpleNamespace(node_tree=self._tree(self._node('GROUP', tree=middle), self._node('GROUP')))
        self.assertEqual(self.nm.extension_condition_signature(mat), '|ext:BSDF_TOON|ext:FzCustom',
                         'nested groups are searched once each; empty group nodes are skipped; sorted')

    def test_unconditional_registration_is_unchanged(self):
        meta = self.nm.MaterialNodeMeta('p')
        self.nm.register_extension_node('BSDF_TOON', meta)
        self.assertTrue(self.nm.is_extension_node(self.node))
        self.assertIs(self.nm.get_node_meta(self.node), meta)

    def test_declining_condition_is_the_stock_path(self):
        seen = []
        self.nm.register_extension_node('BSDF_TOON', self.nm.MaterialNodeMeta('p'),
                                        applies=lambda n: seen.append(n) or False)
        self.assertFalse(self.nm.is_extension_node(self.node))
        with self.assertRaises(KeyError):  # as stock get_node_meta for a type it does not know
            self.nm.get_node_meta(self.node)
        self.assertEqual(seen, [self.node, self.node], 'the condition is asked about the node being parsed')

    def test_holding_condition(self):
        meta = self.nm.MaterialNodeMeta('p')
        self.nm.register_extension_node('BSDF_TOON', meta, applies=lambda n: 1)
        self.assertTrue(self.nm.is_extension_node(self.node))
        self.assertIs(self.nm.get_node_meta(self.node), meta)
        # registering again without a condition removes it
        self.nm.register_extension_node('BSDF_TOON', meta)
        self.assertEqual(self.nm.EXTENSION_CONDITIONS, {})

    def test_unknown_and_stock_types(self):
        other = types.SimpleNamespace(type='BSDF_HAIR', bl_idname='ShaderNodeBsdfHair')
        self.assertFalse(self.nm.is_extension_node(other))
        with self.assertRaises(KeyError):
            self.nm.get_node_meta(other)
        diffuse = types.SimpleNamespace(type='BSDF_DIFFUSE', bl_idname='ShaderNodeBsdfDiffuse')
        self.assertEqual(self.nm.get_node_meta(diffuse).parse_func, 'stock diffuse')
        with self.assertRaises(ValueError):
            self.nm.register_extension_node('BSDF_DIFFUSE', self.nm.MaterialNodeMeta('p'), applies=lambda n: True)
        custom = types.SimpleNamespace(type='CUSTOM', bl_idname='FzCustom')
        self.nm.register_extension_node('FzCustom', self.nm.MaterialNodeMeta('c'), applies=lambda n: False)
        self.assertFalse(self.nm.is_extension_node(custom), 'Python nodes go by bl_idname')


class ToonBsdf(unittest.TestCase):
    """fuzion_armory.nodes.toon (D18): Goo's Diffuse BSDF, only in Goo-node projects."""

    def setUp(self):
        _, self.stubs = import_extension()
        if 'bpy' not in self.stubs:
            self.skipTest('the real bpy module is loaded; this test uses the stand-in')
        self.toon = importlib.import_module('fuzion_armory.nodes.toon')
        self.ln = importlib.import_module('fuzion_armory.litnodes')
        self.bpy = self.stubs['bpy']

    def tearDown(self):
        if hasattr(self, 'bpy'):
            self.bpy.data.materials = []

    @staticmethod
    def material(*chain, users=1):
        """A material whose output is fed by `chain` (node types, first one nearest the output)."""
        nodes, prev = [], None
        for t in reversed(chain):
            node = _Node(t, inputs=[[_Link(prev)]] if prev else [])
            nodes.append(node)
            prev = node
        out = _Node('OUTPUT_MATERIAL', inputs=[[_Link(prev)]])
        m = _material(nodes + [out])
        m.users = users
        return m

    def test_parse_writes_armorys_diffuse_surface(self):
        cyc = self.stubs['arm.material.cycles']
        normals = []
        cyc.write_normal = normals.append
        cyc.parse_vector_input = lambda inp: {'Color': 'vec3(0.8, 0.6, 0.4)'}[inp]
        node = types.SimpleNamespace(inputs={'Color': 'Color', 'Normal': 'Normal', 'Size': 'Size', 'Smooth': 'Smooth'})
        state = types.SimpleNamespace(parse_surface=True, out_basecol='vec3(0.8)', out_roughness='0.5',
                                      out_specular='0.5', out_metallic='0.0')
        self.assertIsNone(self.toon.parse_toon(node, None, state))
        self.assertEqual(normals, ['Normal'])
        # as Armory's parse_bsdfdiffuse with the Diffuse BSDF's default roughness
        # (0.0), and Goo's clamp of the colour to non-negative values
        self.assertEqual((state.out_basecol, state.out_roughness, state.out_specular, state.out_metallic),
                         ('max(vec3(0.8, 0.6, 0.4), vec3(0.0))', '0.0', '0.0', '0.0'))
        state = types.SimpleNamespace(parse_surface=False, out_basecol='b')
        normals.clear()
        self.toon.parse_toon(node, None, state)
        self.assertEqual((state.out_basecol, normals), ('b', []), 'nothing outside the surface pass')

    def test_applies_only_in_goo_node_projects(self):
        cases = [
            ([], False),
            ([self.material('BSDF_TOON')], False),                                  # Toon-only project
            ([self.material('BSDF_TOON'), self.material('BSDF_DIFFUSE')], False),
            ([self.material('BSDF_TOON'), self.material('EMISSION', 'SHADERTORGB', 'BSDF_DIFFUSE')], True),
            ([self.material('EMISSION', 'SHADERTORGB', 'BSDF_TOON')], True),         # Toon inside Shader to RGB
            ([self.material('BSDF_TOON'), self.material('EMISSION', 'TWIRL')], True),
            ([self.material('BSDF_TOON'), self.material('EMISSION', 'SHADERTORGB', 'BSDF_DIFFUSE', users=0)], False),
        ]
        for mats, want in cases:
            self.bpy.data.materials = mats
            self.assertIs(self.toon.applies(None), want, [[n.type for n in m.node_tree.nodes] for m in mats])

    def test_toon_is_not_a_goo_node(self):
        types_ = self.ln.goo_node_types()
        self.assertNotIn('BSDF_TOON', types_)
        self.assertLessEqual({'TWIRL', 'SHADERTORGB'}, types_)
        self.assertFalse(self.ln.is_goo_node(self.material('BSDF_TOON')))



class ShaderText(unittest.TestCase):
    """tools/baseline/shader_text.py: the Toon twin comparison (D18) and the
    identity explanation for shared shader file names."""

    VERT = 'void main() { gl_Position = WVP * vec4(pos, 1.0); }\n'
    FRAG = 'void main() { vec3 basecol = vec3(0.6, 0.45, 0.3); fragColor = vec4(basecol, 1.0); }\n'

    def setUp(self):
        import shader_text
        self.st = shader_text
        self.tmp = tempfile.mkdtemp(prefix='fz-shader-text-')

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def material(self, folder, mat, vert_name, frag_text, vert_text=None, **extra):
        d = os.path.join(self.tmp, folder)
        os.makedirs(d, exist_ok=True)
        for name, text in ((vert_name, vert_text or self.VERT), (f'{mat}_mesh.frag', frag_text)):
            with open(os.path.join(d, name + '.glsl'), 'w', encoding='utf-8') as f:
                f.write(text)
        ctx = dict({'name': 'mesh', 'vertex_shader': vert_name, 'fragment_shader': f'{mat}_mesh.frag',
                    'compare_mode': 'less', 'cull_mode': 'clockwise', 'depth_write': True}, **extra)
        with open(os.path.join(d, f'{mat}_data.json'), 'w', encoding='utf-8') as f:
            json.dump({'shader_datas': [{'name': f'{mat}_data', 'contexts': [ctx]}]}, f)
        return d

    def test_strip_clamps(self):
        f = self.st.strip_clamps
        self.assertEqual(f('vec3 c = max(a, vec3(0.0));'), ('vec3 c = a;', 1))
        self.assertEqual(f('max(max(f(x, y), vec3(0.0)), vec3(0.0))'), ('f(x, y)', 2))
        self.assertEqual(f('max(a,  vec3(0.0) )'), ('a', 1))
        for unchanged in ('fmax(a, vec3(0.0))', 'imax(a, vec3(0.0))', 'max(a, 0.0)', 'max(a, vec3(0.1))',
                          'max(a, b, vec3(0.0))', 'no call here'):
            self.assertEqual(f(unchanged), (unchanged, 0), unchanged)
        with self.assertRaises(ValueError):
            f('max(a, vec3(0.0)')

    def test_toon_twin_matches_after_the_clamp(self):
        toon = self.FRAG.replace('vec3(0.6, 0.45, 0.3)', 'max(vec3(0.6, 0.45, 0.3), vec3(0.0))')
        d = self.material('a', 'Toon_Mat', 'Toon_Mat_mesh.vert', toon)
        self.material('a', 'Twin_Mat', 'Twin_Mat_mesh.vert', self.FRAG)
        r = self.st.compare_materials(d, 'Toon_Mat', d, 'Twin_Mat')
        self.assertTrue(r['ok'], r)
        self.assertEqual(r['extra_clamps'], 1)
        self.assertEqual(r['shaders']['mesh/fragment_shader'], ['Toon_Mat_mesh.frag.glsl', 'Twin_Mat_mesh.frag.glsl'])
        # without the extra clamp the parser did nothing Toon-specific: not ok
        self.material('a', 'Plain_Mat', 'Plain_Mat_mesh.vert', self.FRAG)
        r = self.st.compare_materials(d, 'Plain_Mat', d, 'Twin_Mat')
        self.assertFalse(r['ok'])
        self.assertEqual(r['extra_clamps'], 0)
        # any other text difference fails
        self.material('a', 'Other_Mat', 'Other_Mat_mesh.vert', toon.replace('1.0);', '0.5);'))
        r = self.st.compare_materials(d, 'Other_Mat', d, 'Twin_Mat')
        self.assertFalse(r['ok'])
        self.assertEqual(r['different'], ['mesh/fragment_shader: Other_Mat_mesh.frag.glsl vs Twin_Mat_mesh.frag.glsl'])

    def test_reused_vertex_shader_is_compared_by_text(self):
        # Armory names a reused identical vertex shader after the first material
        d = self.material('a', 'Toon_Mat', 'Toon_Mat_mesh.vert',
                          self.FRAG.replace('vec3(0.6, 0.45, 0.3)', 'max(vec3(0.6, 0.45, 0.3), vec3(0.0))'))
        self.material('a', 'Twin_Mat', 'Toon_Mat_mesh.vert', self.FRAG)
        r = self.st.compare_materials(d, 'Toon_Mat', d, 'Twin_Mat')
        self.assertTrue(r['ok'], r)
        self.assertEqual(r['shaders']['mesh/vertex_shader'], ['Toon_Mat_mesh.vert.glsl'] * 2)

    def test_context_data_and_missing_files(self):
        d = self.material('a', 'A_Mat', 'A_Mat_mesh.vert', self.FRAG)
        self.material('a', 'B_Mat', 'B_Mat_mesh.vert', self.FRAG, cull_mode='none')
        r = self.st.compare_materials(d, 'A_Mat', d, 'B_Mat', strip=False)
        self.assertFalse(r['ok'])
        self.assertIn("context mesh: shader data differs (['cull_mode'])", r['problems'])
        r = self.st.compare_materials(d, 'A_Mat', d, 'Missing_Mat', strip=False)
        self.assertEqual(r['problems'], ['no shader data for Missing_Mat'])
        self.assertFalse(r['ok'])
        os.remove(os.path.join(d, 'A_Mat_mesh.frag.glsl'))
        r = self.st.compare_materials(d, 'A_Mat', d, 'A_Mat', strip=False)
        self.assertFalse(r['ok'])

    def test_shared_shader_names(self):
        # stock: the twin reuses the plane's vertex shader; Fuzion: the Toon material's (same text)
        st = self.material('stock', 'Plane_Mat', 'Plane_Mat_mesh.vert', self.FRAG)
        self.material('stock', 'Twin_Mat', 'Plane_Mat_mesh.vert', self.FRAG)
        fz = self.material('fuzion', 'Toon_Mat', 'Toon_Mat_mesh.vert', self.FRAG)
        self.material('fuzion', 'Twin_Mat', 'Toon_Mat_mesh.vert', self.FRAG)
        self.assertEqual(self.st.shared_shader_names(st, fz, 'Twin_Mat'),
                         {'mesh/vertex_shader': ['Plane_Mat_mesh.vert.glsl', 'Toon_Mat_mesh.vert.glsl']})
        # identical names: nothing to explain (a byte difference elsewhere stays unexplained)
        self.assertIsNone(self.st.shared_shader_names(st, st, 'Twin_Mat'))
        # a different text behind the new name
        self.material('fuzion', 'Toon_Mat', 'Toon_Mat_mesh.vert', self.FRAG, vert_text=self.VERT + '// x\n')
        self.assertIsNone(self.st.shared_shader_names(st, fz, 'Twin_Mat'))
        self.material('fuzion', 'Toon_Mat', 'Toon_Mat_mesh.vert', self.FRAG)
        # any other field of the data, inside or outside the contexts
        self.material('fuzion', 'Twin_Mat', 'Toon_Mat_mesh.vert', self.FRAG, depth_write=False)
        self.assertIsNone(self.st.shared_shader_names(st, fz, 'Twin_Mat'))
        self.material('fuzion', 'Twin_Mat', 'Toon_Mat_mesh.vert', self.FRAG)
        path = os.path.join(fz, 'Twin_Mat_data.json')
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        data['shader_datas'][0]['name'] = 'Other_data'
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        self.assertIsNone(self.st.shared_shader_names(st, fz, 'Twin_Mat'))

    def test_identity_check_explains_only_shared_names(self):
        import run_tests
        def project(side, files):
            root = os.path.join(self.tmp, 'p-' + side)
            hashes = {}
            for rel, data in files.items():
                path = os.path.join(root, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'wb') as f:
                    f.write(data)
                hashes[rel] = hashlib.sha256(data).hexdigest()
            return root, hashes
        sh = 'build_fuzion_baseline/compiled/Shaders/'
        def data(vert, **extra):
            ctx = dict({'name': 'mesh', 'vertex_shader': vert, 'fragment_shader': 'Twin_Mat_mesh.frag'}, **extra)
            return json.dumps({'shader_datas': [{'name': 'Twin_Mat_data', 'contexts': [ctx]}]}).encode()
        v, fr = self.VERT.encode(), self.FRAG.encode()
        def run(fuzion_twin):
            st, hs = project('stock', {sh + 'Plane_Mat_mesh.vert.glsl': v, sh + 'Twin_Mat_mesh.frag.glsl': fr,
                                       sh + 'Twin_Mat_data.json': data('Plane_Mat_mesh.vert')})
            fz, hf = project('fuzion', {sh + 'Plane_Mat_mesh.vert.glsl': v, sh + 'Toon_Direct_Mat_mesh.vert.glsl': v,
                                        sh + 'Twin_Mat_mesh.frag.glsl': fr, sh + 'Twin_Mat_data.json': fuzion_twin})
            reports = {s: {'lit_s2r_toon_forward': {'output_hashes': h, 'build_dir': os.path.join(r, 'build_fuzion_baseline')}}
                       for s, r, h in (('stock', st, hs), ('fuzion', fz, hf))}
            res = run_tests.Results()
            with contextlib.redirect_stdout(io.StringIO()):
                run_tests.check_identical(res, reports)
            return {c['id']: c for c in res.cases}['regression.identical_output.lit_s2r_toon_forward']
        case = run(data('Toon_Direct_Mat_mesh.vert'))
        self.assertEqual(case['status'], 'pass', case)
        self.assertIn('mesh/vertex_shader Plane_Mat_mesh.vert.glsl -> Toon_Direct_Mat_mesh.vert.glsl', case['detail'])
        # the new file itself is a Toon material file (allowed in this phase); a
        # rename that also changes other data is not explained
        case = run(data('Toon_Direct_Mat_mesh.vert', cull_mode='none'))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn('Twin_Mat_data.json', case['detail'])

    def test_previous_sdk_materials_merged_shader_file(self):
        # H10, from the gate 2a Windows run 1: the newly translated Shader Info
        # coverage material sorts first and writes a vertex shader identical to
        # Shader to RGB's; Armory then points Shader to RGB at the new file and
        # no longer writes cov_ShaderNodeShaderToRGB_mesh.vert.glsl
        import run_tests
        sh = 'build_fuzion_baseline/compiled/Shaders/'
        info, s2r, emi = 'cov_ShaderNodeShaderInfo', 'cov_ShaderNodeShaderToRGB', 'cov_ShaderNodeEmission'
        v, fr = self.VERT.encode(), self.FRAG.encode()
        info_frag = self.FRAG.replace('0.6', '0.2').encode()

        def data(mat, vert, **extra):
            ctx = dict({'name': 'mesh', 'vertex_shader': vert, 'fragment_shader': f'{mat}_mesh.frag'}, **extra)
            return json.dumps({'shader_datas': [{'name': f'{mat}_data', 'contexts': [ctx]}]}).encode()

        def project(side, files):
            root = os.path.join(self.tmp, f'prev-{side}-{len(os.listdir(self.tmp))}')
            hashes = {}
            for rel, content in files.items():
                path = os.path.join(root, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'wb') as f:
                    f.write(content)
                hashes[rel] = hashlib.sha256(content).hexdigest()
            return root, hashes

        common = {sh + f'{emi}_mesh.vert.glsl': v, sh + f'{emi}_mesh.frag.glsl': fr,
                  sh + f'{emi}_data.json': data(emi, f'{emi}_mesh.vert')}
        previous = dict(common, **{sh + f'{s2r}_mesh.vert.glsl': v, sh + f'{s2r}_mesh.frag.glsl': fr,
                                   sh + f'{s2r}_data.json': data(s2r, f'{s2r}_mesh.vert')})
        # what Windows run 1 exported on the gate 2a SDK
        windows = dict(common, **{sh + f'{info}_mesh.vert.glsl': v, sh + f'{info}_mesh.frag.glsl': info_frag,
                                  sh + f'{info}_data.json': data(info, f'{info}_mesh.vert'),
                                  sh + f'{s2r}_mesh.frag.glsl': fr,
                                  sh + f'{s2r}_data.json': data(s2r, f'{info}_mesh.vert')})
        nodes_prev = {'ShaderNodeShaderInfo': {'status': 'unsupported', 'material': info},
                      'ShaderNodeShaderToRGB': {'status': 'accepted', 'material': s2r},
                      'ShaderNodeEmission': {'status': 'accepted', 'material': emi}}
        nodes_fz = dict(nodes_prev, ShaderNodeShaderInfo={'status': 'accepted', 'material': info})

        def run(fz_files, prev_files=previous, fz_nodes=nodes_fz):
            pr, hp = project('previous', prev_files)
            fz, hf = project('fuzion', fz_files)
            reports = {'previous': {'materials': {'output_hashes': hp, 'node_types': nodes_prev,
                                                  'build_dir': os.path.join(pr, 'build_fuzion_baseline')}},
                       'fuzion': {'materials': {'output_hashes': hf, 'node_types': fz_nodes,
                                                'build_dir': os.path.join(fz, 'build_fuzion_baseline')}}}
            res = run_tests.Results()
            with contextlib.redirect_stdout(io.StringIO()):
                run_tests.check_previous_fuzion(res, reports, (True, 'test'), require_identity=True)
            return {c['id']: c for c in res.cases}['regression.previous_fuzion_identical.materials']

        old = f'{sh}{s2r}_mesh.vert.glsl'
        case = run(windows)
        self.assertEqual(case['status'], 'pass', case)
        self.assertIn(f"'{old}': '{sh}{info}_mesh.vert.glsl'", case['detail'])
        # (a) the new name is not a newly translated material's file: Shader to
        # RGB now uses Emission's identical vertex shader, its own is gone
        case = run(dict(windows, **{sh + f'{s2r}_data.json': data(s2r, f'{emi}_mesh.vert')}))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn(old, case['detail'])
        # ... and Shader Info was not newly translated (already accepted before)
        case = run(windows, prev_files=dict(previous, **{sh + f'{info}_mesh.vert.glsl': v,
                                                         sh + f'{info}_mesh.frag.glsl': info_frag,
                                                         sh + f'{info}_data.json': data(info, f'{info}_mesh.vert')}),
                   fz_nodes=dict(nodes_fz))
        self.assertEqual(case['status'], 'pass', case)  # its files are identical then: nothing to explain
        # (b) the shared file's text differs from the old file's
        case = run(dict(windows, **{sh + f'{info}_mesh.vert.glsl': v + b'// changed\n'}))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn(old, case['detail'])
        self.assertIn(f'{s2r}_data.json', case['detail'])
        # (c) the old file is still written but changed
        case = run(dict(windows, **{old: v + b'// changed\n'}))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn(old, case['detail'])
        # (d) another Shader to RGB file differs
        case = run(dict(windows, **{sh + f'{s2r}_mesh.frag.glsl': fr + b'// changed\n'}))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn(f'{s2r}_mesh.frag.glsl', case['detail'])
        # (e) the old file is gone but Shader to RGB still refers to it
        case = run(dict(windows, **{sh + f'{s2r}_data.json': data(s2r, f'{s2r}_mesh.vert')}))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn(old, case['detail'])
        # (f) any other context data of Shader to RGB changed with the rename
        case = run(dict(windows, **{sh + f'{s2r}_data.json': data(s2r, f'{info}_mesh.vert', cull_mode='none')}))
        self.assertEqual(case['status'], 'fail', case)
        self.assertIn(old, case['detail'])


def _light(type_, **kw):
    d = dict(type=type_, shadow_soft_size=0.1, angle=0.00918, diffuse_factor=1.0, specular_factor=1.0,
             use_soft_falloff=True, use_custom_distance=False, cutoff_distance=40.0, spot_size=0.9, spot_blend=0.35)
    d.update(kw)
    return types.SimpleNamespace(**d)


class LightValues(unittest.TestCase):
    """fuzion_armory.lights: Goo Engine light values per unit of Armory strength."""

    @classmethod
    def setUpClass(cls):
        import_extension()
        cls.lights = importlib.import_module('fuzion_armory.lights')

    def test_point(self):
        v = self.lights.light_values(_light('POINT'), 0.01)
        # Goo: 1 / (4 pi r^2 pi), per Armory's 0.01 strength scale
        self.assertAlmostEqual(v['fz_diff'], 1.0 / (4 * math.pi * 0.01 * math.pi) / 0.01, places=6)
        self.assertAlmostEqual(v['fz_diff'], 253.30295, places=4)
        self.assertEqual(v['fz_diff'], v['fz_spec'])
        self.assertAlmostEqual(v['fz_infl'], 100.0, places=9)  # 1 / (100 * 0.01 * threshold 0.01)
        self.assertAlmostEqual(v['fz_radius'], 0.1)
        self.assertTrue(v['fz_soft'])
        self.assertNotIn('fz_cutoff', v)
        self.assertNotIn('fz_spot_blend', v)

    def test_sun_spot_factors_and_cutoff(self):
        sun = self.lights.light_values(_light('SUN'), 0.01)
        r = math.tan(0.00918 / 2)
        self.assertAlmostEqual(sun['fz_radius'], r, places=12)
        self.assertAlmostEqual(sun['fz_diff'], (1 + 1 / (r * r)) / math.pi / 0.325, places=3)
        spot = self.lights.light_values(_light('SPOT', shadow_soft_size=0.0), 0.01)
        self.assertEqual(spot['fz_radius'], 0.001, 'Goo clamps the radius to 1 mm')
        self.assertAlmostEqual(spot['fz_spot_blend'], (1 - math.cos(0.45)) * 0.35, places=12)
        p = self.lights.light_values(_light('POINT', diffuse_factor=0.5, specular_factor=2.0,
                                            use_custom_distance=True, cutoff_distance=3.0), 0.1)
        self.assertAlmostEqual(p['fz_spec'] / p['fz_diff'], 4.0)
        self.assertAlmostEqual(p['fz_infl'], 2.0 / (100 * 0.01 * 0.1))  # max(diff, spec) / threshold
        self.assertEqual(p['fz_cutoff'], 3.0)

    def test_shadow_values(self):
        v = self.lights.light_values(_light('POINT'), 0.01)
        self.assertAlmostEqual(v['fz_shadow_bias'], 0.05, places=12, msg="Goo's default Bias 1 * 0.05")
        self.assertAlmostEqual(v['fz_shadow_near'], 0.05, places=12)
        v = self.lights.light_values(_light('SPOT', shadow_buffer_bias=2.5, shadow_buffer_clip_start=0.2), 0.01)
        self.assertAlmostEqual(v['fz_shadow_bias'], 0.125, places=12)
        self.assertAlmostEqual(v['fz_shadow_near'], 0.2, places=12)
        self.assertEqual(self.lights.light_values(_light('SUN', shadow_buffer_bias=-1.0), 0.01)['fz_shadow_bias'], 0.0,
                         'Goo clamps a negative bias to 0')

    def test_shadow_warnings(self):
        def obj(name, type_, shadow=True, fov=0.84, size=0.9):
            return types.SimpleNamespace(name=name, type='LIGHT', arm_export=True, hide_render=False,
                                         data=types.SimpleNamespace(type=type_, energy=10.0, color=(1, 1, 1),
                                                                    use_shadow=shadow, arm_fov=fov, spot_size=size))
        rp = types.SimpleNamespace(rp_shadowmap_atlas=False, rp_max_lights='16', rp_shadows=True)
        scene = types.SimpleNamespace(name='S', objects=[obj('Narrow', 'SPOT'), obj('Wide', 'SPOT', fov=1.0)])
        msgs = self.lights.scene_light_warnings(scene, rp, '_Sun_SinglePoint_Spot', True)
        self.assertEqual(len(msgs), 2, msgs)  # light cap (two spots, one lit) and the narrow field of view
        self.assertIn('Spot lights Narrow ', msgs[1])
        self.assertNotIn('Wide', msgs[1])
        scene = types.SimpleNamespace(name='S', objects=[obj(f'P{i}', 'POINT') for i in range(5)]
                                      + [obj('Q', 'POINT', shadow=False)])
        msgs = self.lights.shadow_warnings(scene.objects, rp, '_Clusters')
        self.assertEqual(len(msgs), 1, msgs)
        self.assertIn('5 point lights cast shadows', msgs[0])
        self.assertEqual(self.lights.shadow_warnings(scene.objects, types.SimpleNamespace(rp_shadowmap_atlas=True),
                                                     '_Clusters'), [], 'the atlas has no 4-map limit')
        self.assertEqual(self.lights.scene_light_warnings(
            types.SimpleNamespace(name='S', objects=[obj('Narrow', 'SPOT')]), rp, '_Sun_SinglePoint_Spot', False), [],
            'shadow warnings are for lit-node projects')

    def test_light_cap_and_warnings(self):
        rp = types.SimpleNamespace(rp_shadowmap_atlas=False, rp_max_lights='16')
        self.assertEqual(self.lights.light_cap(rp, '_Sun_SinglePoint'), 1)
        self.assertEqual(self.lights.light_cap(rp, '_Clusters'), 4)
        self.assertEqual(self.lights.light_cap(types.SimpleNamespace(rp_shadowmap_atlas=True, rp_max_lights='16'),
                                               '_Clusters'), 16)
        # D13 (patch 0012): lit-node projects use Max Lights without the atlas
        self.assertEqual(self.lights.light_cap(rp, '_Clusters', True), 16)
        self.assertEqual(self.lights.light_cap(rp, '_Sun_SinglePoint', True), 1)
        rp8 = types.SimpleNamespace(rp_shadowmap_atlas=False, rp_max_lights='16', rp_max_lights_cluster='8')
        self.assertEqual(self.lights.cluster_cap(rp8, '_Clusters', True), 8)
        self.assertEqual(self.lights.cluster_cap(rp8, '_Clusters', False), 4)
        self.assertEqual(self.lights.cluster_cap(
            types.SimpleNamespace(rp_shadowmap_atlas=False, rp_max_lights='8', rp_max_lights_cluster='64'),
            '_Clusters', True), 8, 'at most Max Lights, as compiled.inc writes it')

        def obj(name, type_, energy=10.0):
            return types.SimpleNamespace(name=name, type='LIGHT', arm_export=True, hide_render=False,
                                         data=types.SimpleNamespace(type=type_, energy=energy, color=(1, 1, 1)))
        scene = types.SimpleNamespace(name='S', objects=[obj(f'P{i}', 'POINT') for i in range(6)]
                                      + [obj('Off', 'POINT', 0.0), obj('S1', 'SUN'), obj('S2', 'SUN'),
                                         obj('A', 'AREA')])
        msgs = self.lights.scene_light_warnings(scene, rp, '_Sun_Clusters', False)
        self.assertEqual(len(msgs), 2, msgs)
        self.assertIn('7 point/spot/area lights', msgs[0])  # six points and the area light; the 0 W one is not lit
        self.assertIn('at most 4', msgs[0])
        self.assertIn('shadow-map atlas', msgs[0])
        self.assertIn('2 suns', msgs[1])
        # a lit-node project lights all seven (Max Lights 16, D13); the area light is reported
        msgs = self.lights.scene_light_warnings(scene, rp, '_Sun_Clusters', True)
        self.assertEqual(len(msgs), 2, msgs)
        self.assertIn('2 suns', msgs[0])
        self.assertIn('Area lights A', msgs[1])
        many = types.SimpleNamespace(name='M', objects=[obj(f'P{i}', 'POINT') for i in range(17)])
        msgs = self.lights.scene_light_warnings(many, rp, '_Clusters', True)
        self.assertEqual(len(msgs), 1, msgs)
        self.assertIn('17 point/spot/area lights', msgs[0])
        self.assertIn('at most 16', msgs[0])
        self.assertIn('raise Max Lights', msgs[0])
        msgs = self.lights.scene_light_warnings(types.SimpleNamespace(name='E', objects=many.objects[:10]),
                                                rp8, '_Clusters', True)
        self.assertEqual(len(msgs), 1, msgs)
        self.assertIn('at most 8 of them light any one point', msgs[0])


class LitNodeHooks(unittest.TestCase):
    """fuzion_armory.hooks: projects without lit-node materials get exactly
    stock Armory's light and world data (the byte-identity guarantee)."""

    def setUp(self):
        _, self.stubs = import_extension()
        self.hooks = importlib.import_module('fuzion_armory.hooks')
        self.litnodes = importlib.import_module('fuzion_armory.litnodes')
        lights = importlib.import_module('fuzion_armory.lights')
        lights.scene_light_warnings = lambda *a: ['a warning']
        if 'bpy' not in self.stubs:
            self.skipTest('the real bpy module is loaded; this test uses the stand-in')
        self.stubs['arm.utils'].get_rp = lambda: None
        self.stubs['bpy'].data.worlds['Arm'] = types.SimpleNamespace(world_defs='')
        self.scene_objects = []
        scene = types.SimpleNamespace(name='Scene', arm_export=True, eevee=types.SimpleNamespace(light_threshold=0.01),
                                      collection=types.SimpleNamespace(all_objects=self.scene_objects))
        self.exporter = types.SimpleNamespace(scene=scene)
        self.groups = importlib.import_module('fuzion_armory.groups')
        data = self.stubs['bpy'].data
        self.saved_data = {k: getattr(data, k, None) for k in ('scenes', 'materials', 'lights', 'node_groups')}
        data.scenes, data.materials, data.lights, data.node_groups = [scene], [], [], []
        self.world = types.SimpleNamespace(use_nodes=False, node_tree=None, color=(0.1, 0.2, 0.3))

    def tearDown(self):
        if hasattr(self, 'saved_data'):
            data = self.stubs['bpy'].data
            for k, v in self.saved_data.items():
                if v is None:
                    delattr(data, k)
                else:
                    setattr(data, k, v)

    def test_goo_free_project_unchanged(self):
        self.litnodes.project_has_lit_nodes = lambda: False
        out_light, out_world = {'name': 'Point'}, {'name': 'World'}
        self.hooks.export_light(self.exporter, _light('POINT'), out_light)
        self.hooks.export_world(self.exporter, self.world, out_world)
        self.assertEqual(out_light, {'name': 'Point'})
        self.assertEqual(out_world, {'name': 'World'})
        self.assertEqual(self.stubs['arm.log'].warnings, ['a warning'], 'light-cap warnings are for every project (D8)')

    def test_lit_project_gets_goo_values(self):
        self.litnodes.project_has_lit_nodes = lambda: True
        out_light, out_world = {'name': 'Point'}, {'name': 'World'}
        self.hooks.export_light(self.exporter, _light('POINT'), out_light)
        self.hooks.export_light(self.exporter, _light('POINT'), {})
        self.hooks.export_world(self.exporter, self.world, out_world)
        self.assertAlmostEqual(out_light['fz_diff'], 253.30295, places=4)
        self.assertEqual([out_world[k] for k in ('fz_ambient_r', 'fz_ambient_g', 'fz_ambient_b')], [0.1, 0.2, 0.3])
        self.assertEqual(len(self.stubs['arm.log'].warnings), 1, 'warnings are reported once per export')

    def grouped_light(self, names, use_default=False):
        data = _light('POINT', energy=10.0, color=(1.0, 1.0, 1.0), use_shadow=True)
        data.light_groups = types.SimpleNamespace(
            groups=[types.SimpleNamespace(name=n, ignore_shadow=False) for n in names], use_default=use_default,
            ignore_default_shadow=False)
        return data

    def add_light_object(self, name, data):
        self.scene_objects.append(types.SimpleNamespace(name=name, type='LIGHT', data=data, arm_export=True,
                                                        hide_render=False, material_slots=[]))

    def test_group_fields_only_with_a_shader_info_node(self):
        """Gate 2b (D26): fz_groups_* only in projects with a Shader Info node
        and only for a light outside the default-group-only set; a Goo-free
        project and a lit project without Shader Info get none."""
        key = self.grouped_light(['Rim'])
        self.add_light_object('Key', key)
        self.groups.project_warnings = lambda: ([], None)
        for lit, info, want in ((False, True, False), (True, False, False), (True, True, True)):
            self.litnodes.project_has_lit_nodes = lambda v=lit: v
            self.groups.project_has_shader_info = lambda v=info: v
            self.exporter = types.SimpleNamespace(scene=self.exporter.scene)  # a new export
            out = {'name': 'Key'}
            self.hooks.export_light(self.exporter, key, out)
            got = {k: v for k, v in out.items() if k.startswith('fz_groups')}
            self.assertEqual(got, {'fz_groups_0': 1, 'fz_groups_1': 0, 'fz_groups_2': 0, 'fz_groups_3': 0}
                             if want else {}, (lit, info))
        out = {'name': 'Sun'}
        self.hooks.export_light(self.exporter, _light('POINT'), out)
        self.assertFalse([k for k in out if k.startswith('fz_groups')], 'the default set: no fields')

    def test_project_light_group_messages_once(self):
        """D26 warnings and the stored-bits record: once per project, from its
        first exported scene with lights; D27 per scene."""
        self.litnodes.project_has_lit_nodes = lambda: True
        self.add_light_object('Key', self.grouped_light(['Rim']))
        calls = []
        self.groups.project_has_shader_info = lambda: True
        self.groups.project_warnings = lambda: (calls.append(1) or ['Fuzion: stale'],
                                                {'lights': {'Key': [1, 0, 0, 0]}, 'owners': {}})
        self.groups.m3_warnings = lambda scene, shadows: [f'Fuzion: m3 {scene.name}']
        self.hooks.export_light(self.exporter, self.grouped_light(['Rim']), {})
        self.hooks.export_light(self.exporter, self.grouped_light(['Rim']), {})
        other = types.SimpleNamespace(scene=types.SimpleNamespace(name='Level2', arm_export=True,
                                                                  eevee=self.exporter.scene.eevee,
                                                                  collection=types.SimpleNamespace(all_objects=[])))
        self.hooks.export_light(other, self.grouped_light(['Rim']), {})
        log = self.stubs['arm.log']
        self.assertEqual(calls, [1])
        self.assertEqual(log.warnings, ['a warning', 'Fuzion: m3 Scene', 'Fuzion: stale', 'a warning',
                                        'Fuzion: m3 Level2'])
        self.assertEqual(len(log.infos), 1)
        self.assertTrue(log.infos[0].startswith('Fuzion: stored light-group bits read (D26; compared only, never '
                                                'used for shading): {"lights": {"Key": [1, 0, 0, 0]}'), log.infos)

    def test_max_lights_only_for_lit_projects(self):
        """D13 (patch 0012): Max Lights without the atlas, lit-node projects only."""
        self.litnodes.project_has_lit_nodes = lambda: False
        self.assertIs(self.hooks.max_lights(), False)
        self.litnodes.project_has_lit_nodes = lambda: True
        self.assertIs(self.hooks.max_lights(), True)
        registered = {}
        self.hooks.register(types.SimpleNamespace(register_extension_hook=registered.__setitem__))
        self.assertIs(registered['max_lights'], self.hooks.max_lights)
        self.assertIs(registered['cull_modes'], self.hooks.cull_modes)

    def test_cull_modes_follow_backface_culling(self):
        """D15 (patch 0013): Goo's culling for lit-node materials only."""
        lit = {'Lit'}
        self.litnodes.is_lit_node = lambda m: m.name in lit
        for culling, camera in ((True, 'clockwise'), (False, 'none')):
            for two_sided in (True, False):  # Armory's Two-Sided is not used
                mat = types.SimpleNamespace(name='Lit', use_backface_culling=culling, arm_two_sided=two_sided)
                self.assertEqual(self.hooks.cull_modes(mat), {'camera': camera, 'shadowmap': 'none'})
        self.assertIsNone(self.hooks.cull_modes(types.SimpleNamespace(name='Stock', use_backface_culling=False,
                                                                      arm_two_sided=False)))


class ShaderToRGBParser(unittest.TestCase):
    """fuzion_armory.nodes.shader_to_rgb: lights the incoming closure and
    leaves the parser's surface values as they were."""

    def setUp(self):
        _, self.stubs = import_extension()
        self.mod = importlib.import_module('fuzion_armory.nodes.shader_to_rgb')
        self.added = []
        self.mod.lighting.add_library = self.added.append
        self.ms = self.stubs['arm.material.mat_state']
        self.ms.emission_type = self.ms.EmissionType.SHADELESS
        cycles = self.stubs['arm.material.cycles']

        def parse_shader_input(inp):  # an inner Diffuse/Emission mix overwrites everything
            st = self.state
            st.out_basecol, st.out_emission_col = 'inner_bc', 'inner_emi'
            self.ms.emission_type = self.ms.EmissionType.SHADED
            return ('inner_bc', 'inner_r', 'inner_m', 'inner_o', 'inner_s', 'inner_a', 'inner_ior', 'inner_emi')
        cycles.parse_shader_input = parse_shader_input
        self.frag = object()
        self.state = types.SimpleNamespace(
            out_basecol='outer_bc', out_roughness='r', out_metallic='m', out_occlusion='o', out_specular='s',
            out_opacity='a', out_ior='i', out_emission_col='outer_emi', parse_surface=False, parse_opacity=False,
            curshader=self.frag, frag=self.frag, con=types.SimpleNamespace(data={'name': 'mesh'}))
        self.node = types.SimpleNamespace(inputs=[types.SimpleNamespace(is_linked=True)])

    def test_lit_colour_and_state_restored(self):
        expr = self.mod.parse_shader_to_rgb(self.node, types.SimpleNamespace(identifier='Color'), self.state)
        self.assertEqual(expr, 'fz_shade(inner_bc, inner_r, inner_m, inner_o, inner_s, inner_emi, wposition, n, vVec)')
        self.assertEqual(self.added, [self.frag])
        self.assertEqual((self.state.out_basecol, self.state.out_emission_col), ('outer_bc', 'outer_emi'))
        self.assertEqual(self.ms.emission_type, self.ms.EmissionType.SHADELESS)
        self.assertEqual((self.state.parse_surface, self.state.parse_opacity), (False, False))

    def test_alpha_unlit_contexts_and_no_input(self):
        alpha = self.mod.parse_shader_to_rgb(self.node, types.SimpleNamespace(identifier='Alpha'), self.state)
        self.assertEqual(alpha, 'clamp(inner_a, 0.0, 1.0)')
        self.state.con.data['name'] = 'shadowmap'
        self.assertEqual(self.mod.parse_shader_to_rgb(self.node, types.SimpleNamespace(identifier='Color'), self.state),
                         '(inner_bc + inner_emi)')
        self.assertEqual(self.added, [], 'no light library outside lit contexts')
        self.node.inputs[0].is_linked = False
        self.assertEqual(self.mod.parse_shader_to_rgb(self.node, types.SimpleNamespace(identifier='Color'), self.state),
                         'vec3(0.0)')
        self.assertEqual(self.mod.parse_shader_to_rgb(self.node, types.SimpleNamespace(identifier='Alpha'), self.state),
                         '0.0')


class _Frag:
    """Records what the light library generator adds to a fragment shader."""

    def __init__(self):
        self.uniforms, self.includes, self.functions, self.lines = [], [], {}, []
        self.links = {}

    def add_uniform(self, decl, link=None, included=False, top=False):
        self.uniforms.append(decl)
        if link:
            self.links[decl] = link

    def add_include(self, path):
        self.includes.append(path)

    def add_function(self, code):
        self.functions[code[:code.index('(')]] = code

    def write(self, line):
        self.lines.append(line)


class LightLibrary(unittest.TestCase):
    """fuzion_armory.lighting: the fz_direct / fz_ambient code for each of
    Armory's light modes uses that mode's uniforms and nothing else."""

    @classmethod
    def setUpClass(cls):
        import_extension()
        cls.lighting = importlib.import_module('fuzion_armory.lighting')

    def direct(self, defs):
        frag = _Frag()
        return self.lighting._direct_function(frag, defs), frag

    def test_modes(self):
        code, frag = self.direct('_Sun')
        self.assertIn('vec4 fzSunData', frag.uniforms)
        self.assertNotIn('pointPos', code)
        self.assertNotIn('lightsArray', code)
        self.assertNotIn('receiveShadow', code)
        code, frag = self.direct('_SinglePoint_Spot')
        self.assertIn('vec4 fzPointData', frag.uniforms)
        self.assertIn('vec4 spotData', frag.uniforms)
        self.assertNotIn('sunDir', code)
        code, frag = self.direct('_Sun_Clusters_Spot')
        self.assertIn('vec4 fzLightsArray[maxLights * 4]', frag.uniforms)
        self.assertIn('vec4 lightsArraySpot[maxLights * 2]', frag.uniforms)
        self.assertIn('fzLightCount', code)

    def test_shadow_layouts(self):
        code, frag = self.direct('_Sun_ShadowMap_CSM_Clusters_Spot')
        self.assertIn('bool receiveShadow', frag.uniforms)
        self.assertIn('samplerCubeShadow shadowMapPoint[4]', frag.uniforms)
        self.assertIn('sampler2DShadow shadowMapSpot[4]', frag.uniforms)
        code, frag = self.direct('_Sun_ShadowMap_ShadowMapAtlas_Clusters_Spot')
        self.assertIn('sampler2DShadow shadowMapAtlasPoint', frag.uniforms)
        self.assertNotIn('samplerCubeShadow shadowMapPoint[4]', frag.uniforms)

    # Uniforms that follow RenderPath.active.light (the last light whose
    # shadow map was drawn) or that Iron never uploads outside clustered
    # projects: the lit-node path must not read them (F1, C16, C17)
    LAST_LIGHT_LINKS = ('_lightPlaneProj', '_biasLightViewProjectionMatrix',
                        '_biasLightViewProjectionMatrixSpotArray', '_pointShadowsBias', '_sunShadowsBias')

    def assert_own_light_data(self, frag):
        bad = {d: l for d, l in frag.links.items() if l in self.LAST_LIGHT_LINKS}
        self.assertFalse(bad, f'lit-node shadows read last-light or never-uploaded uniforms: {bad}')

    def test_goo_bias_sun(self):
        code, frag = self.direct('_Sun_ShadowMap')
        self.assert_own_light_data(frag)
        self.assertEqual(frag.links.get('mat4 fzSunShadowMatrix'), '_fzSunShadowMatrix')
        self.assertIn('vec3 Ps = P + L * fzSunData.w;', code, "Goo's bias: compared bias units towards the sun")
        self.assertIn('vec4 lp = fzSunShadowMatrix * vec4(Ps, 1.0);', code)
        self.assertIn('lPos.xy, lPos.z, shadowmapSize);', code, "no Armory depth bias on top of Goo's")
        code, frag = self.direct('_Sun_ShadowMap_CSM')
        self.assert_own_light_data(frag)
        self.assertIn('shadowTestCascade(shadowMap, eye, Ps, 0.0)', code)
        self.assertNotIn('shadowsBias', code)

    def test_goo_bias_single_point_and_spot(self):
        code, frag = self.direct('_SinglePoint_ShadowMap')
        self.assert_own_light_data(frag)
        self.assertEqual(frag.links.get('vec4 fzPointShadow'), '_fzPointShadow')
        self.assertIn('fz_cube_shadow_scale(-ld, fzPointRot, fzPointShadow.x, fzPointData2.z)', code)
        self.assertIn('PCFCube(shadowMapPoint[0], ld * s, -L, 0.0, fzPointShadow.yz, N)', code)
        code, frag = self.direct('_SinglePoint_Spot_ShadowMap')
        self.assert_own_light_data(frag)
        self.assertEqual(frag.links.get('mat4 fzSpotShadowMatrix'), '_fzSpotShadowMatrix')
        self.assertIn('fzSpotShadowMatrix * vec4(pointPos - ld * s, 1.0)', code)
        self.assertIn('shadowTest(shadowMapSpot[0], lPos.xyz / lPos.w, 0.0)', code)
        self.assertNotIn('LWVPSpot', code)

    def test_clustered_shadow_slots(self):
        code, frag = self.direct('_Sun_ShadowMap_CSM_Clusters_Spot')
        self.assert_own_light_data(frag)
        self.assertIn('int slot = int(fz2.w);', code)
        for k in range(4):  # the map drawShadowMap drew for the light, not shadowMap*[cluster index] (C16)
            self.assertIn(f'(slot == {k}) vis *= PCFCube(shadowMapPoint[{k}], ld * s, -L, 0.0, fz2.yz, N);', code)
            self.assertIn(f'(slot == {k}) vis *= shadowTest(shadowMapSpot[{k}], lPos.xyz / lPos.w, 0.0);', code)
        self.assertNotIn('(i == ', code)
        self.assertIn('LWVPSpotArray[i] * vec4(lightsArray[i * 3].xyz - ld * s, 1.0)', code,
                      'the spot matrices are indexed by cluster index (updateLWVPMatrixArray)')
        code, frag = self.direct('_Sun_ShadowMap_ShadowMapAtlas_Clusters_Spot')
        self.assert_own_light_data(frag)
        self.assertIn('PCFFakeCube(shadowMapAtlasPoint, ld * s, -L, 0.0, fz2.yz, N, i)', code)
        self.assertNotIn('int slot', code, 'atlas tiles are found by cluster index')

    def test_no_shadow_code_without_shadows(self):
        for defs in ('_Sun', '_SinglePoint_Spot', '_Sun_Clusters_Spot'):
            code, frag = self.direct(defs)
            self.assertNotIn('fz_cube_shadow_scale', code)
            self.assertNotIn('fzPointShadow', code)

    def test_ambient(self):
        frag = _Frag()
        code = self.lighting._ambient_function(frag, '_Irr_EnvCol')
        self.assertIn('fzWorldAmbient.w > 0.5', code, 'a uniform world uses the exported colour exactly')
        self.assertIn(f'e /= {self.lighting.ARMORY_COLOUR_IRRADIANCE:.6f};', code)
        self.assertIn('vec4 shirr[7]', frag.uniforms)
        code = self.lighting._ambient_function(_Frag(), '')
        self.assertIn('return vec3(0.0);', code)


@unittest.skipIf(np is None, 'numpy not installed')
class ShaderToRGBReference(unittest.TestCase):
    """tools/parity/references.lit_s2r: the analytic Shader to RGB scene."""

    def s2r(self, closures=None):
        return {'sphere': {'center': [0, 0, 0], 'radius': 0.6, 'segments': 128, 'rings': 64},
                'camera': {'ortho_scale': 2.0}, 'world': [0.04, 0.05, 0.07], 'light_threshold': 0.01,
                'albedo': {'S2R_Sphere_Mat': [0.8, 0.6, 0.4], 'S2R_Plane_Mat': [0.5, 0.5, 0.5]},
                'states': {'authored': [{'name': 'Sun', 'kind': 'SUN', 'color': [1, 1, 1], 'energy': 2.0,
                                         'sun_angle': 0.00918, 'direction': [0, 0, -1], 'forward': [0, 0, -1]}]},
                **({'closures': closures} if closures else {})}

    def test_mix_is_weighted_diffuse_plus_emission(self):
        import references as ref
        base = ref.lit_s2r(self.s2r(), width=64, height=64)
        emission = [0.3, 0.2, 0.1]
        mixed = ref.lit_s2r(self.s2r({
            'S2R_Sphere_Mat': {'exact': True, 'diffuse_albedo': [0.8 * 0.7, 0.6 * 0.7, 0.4 * 0.7], 'emission': emission},
            'S2R_Plane_Mat': {'exact': True, 'diffuse_albedo': [0.5, 0.5, 0.5], 'emission': [0, 0, 0]}}),
            width=64, height=64)
        centre = (32, 32)  # on the sphere
        np.testing.assert_allclose(mixed[centre], base[centre] * 0.7 + emission, rtol=1e-12)
        np.testing.assert_allclose(mixed[0, 0], base[0, 0], rtol=1e-12)  # the plane

    def test_principled_has_no_exact_reference(self):
        import references as ref
        with self.assertRaises(ValueError):
            ref.lit_s2r(self.s2r({'S2R_Sphere_Mat': {'exact': False}, 'S2R_Plane_Mat': {'exact': True}}),
                        width=8, height=8)


@unittest.skipIf(np is None, 'numpy not installed')
class CullReference(unittest.TestCase):
    """D15 (Phase 3 M2): the cull scene's analytic reference
    (references.cull_geometry / cull_shadow_visibility / lit_cull), the
    stock-object exclusion of the comparisons, the D15 identity allowance and
    the emulator's per-material cull mode and scale."""

    def objects(self, **bowl):
        b = {'name': 'Bowl', 'shape': 'bowl', 'center': [0.0, 0.0, 0.7], 'radius': 0.5,
             'material': 'S2R_Bowl_Mat', 'albedo': [0.8, 0.6, 0.4], 'backface_culling': False}
        b.update(bowl)
        return [b, {'name': 'Stock', 'shape': 'sphere', 'center': [1.2, 1.2, 0.5], 'radius': 0.3,
                    'material': 'Stock_Mat', 'albedo': [0.6, 0.3, 0.3], 'backface_culling': True, 'stock': True}]

    def s2r(self, objects, light):
        mats = {'S2R_Plane_Mat': [0.5, 0.5, 0.5], 'S2R_Bowl_Mat': [0.8, 0.6, 0.4]}
        return {'objects': objects, 'camera': {'ortho_scale': 4.0}, 'world': [0.04, 0.05, 0.07],
                'light_threshold': 0.01, 'shadows': {'cascades': '4', 'atlas': False}, 'albedo': mats,
                'closures': {k: {'exact': True, 'diffuse_albedo': v, 'emission': [0, 0, 0]} for k, v in mats.items()},
                'states': {'authored': [light]}}

    def sun(self):
        return {'name': 'Sun', 'kind': 'SUN', 'color': [1, 1, 1], 'energy': 2.0, 'shadow': True,
                'shadow_bias': 1.0, 'direction': [0.0, 0.0, -1.0], 'forward': [0.0, 0.0, -1.0]}

    def test_bowl_inside_seen_only_with_backface_culling_off(self):
        import references as ref
        pos, nrm, which = ref.cull_geometry(self.s2r(self.objects(), self.sun()), 64, 64)
        c = (32, 32)  # image centre: the bowl's lowest point, seen from inside
        self.assertEqual(which[c], 0)
        np.testing.assert_allclose(pos[c], [0.03125, -0.03125, 0.2], atol=0.01)
        self.assertGreater(nrm[c][2], 0.99, 'the inside is shaded with the flipped (upward) normal')
        pos, nrm, which = ref.cull_geometry(self.s2r(self.objects(backface_culling=True), self.sun()), 64, 64)
        self.assertEqual(which[c], -1, 'Backface Culling on: the camera sees the plane through the bowl')
        self.assertEqual(pos[c][2], 0.0)

    def test_open_bowl_shadows_from_both_sides(self):
        import references as ref
        s2r = self.s2r(self.objects(backface_culling=True), self.sun())
        pos, _n, _w = ref.cull_geometry(s2r, 64, 64)
        vis = ref.cull_shadow_visibility(self.sun(), pos, s2r['objects'])
        # straight down: the plane under the bowl is shadowed (the ray meets the
        # bowl's lower half from below, its outside); outside the bowl it is lit
        self.assertEqual(vis[32, 32], 0.0)
        self.assertEqual(vis[2, 32], 1.0)
        # a point inside the bowl, lit from straight above: the bowl's upper half
        # does not exist, nothing blocks it
        inside = np.array([[0.0, 0.0, 0.25]])
        self.assertEqual(ref.cull_shadow_visibility(self.sun(), inside, s2r['objects'])[0], 1.0)

    def test_stock_object_is_excluded_and_casts_shadow(self):
        import references as ref
        s2r = self.s2r(self.objects(), self.sun())
        ex = ref.s2r_exclude_mask(s2r, 'authored', 64, 64)
        _p, _n, which = ref.cull_geometry(s2r, 64, 64)
        np.testing.assert_array_equal(ex, which == 1)
        self.assertGreater(ex.sum(), 0)
        no_stock = self.s2r([self.objects()[0]], self.sun())
        self.assertIsNone(ref.s2r_exclude_mask(no_stock, 'authored', 64, 64))
        # the stock sphere still shadows the plane under it
        pos, _n, _w = ref.cull_geometry(s2r, 64, 64)
        self.assertEqual(ref.cull_shadow_visibility(self.sun(), pos, s2r['objects'])[ex].max(), 1.0,
                         'its own (top) surface is lit')

    def test_exclusion_counts_nowhere_and_hides_nothing_else(self):
        import parity_lib
        ref = np.full((32, 32, 3), 120, dtype=np.uint8)
        test = ref.copy()
        ex = np.zeros((32, 32), dtype=bool)
        ex[4:12, 4:12] = True
        test[ex] = (255, 0, 0)  # a different engine's shading on the stock object
        m, _de = parity_lib.compare(ref, test, exclude=ex)
        self.assertEqual(m['excluded_pixels'], 64)
        self.assertEqual(m['pixels_over_threshold_pct'], 0.0)
        ok, _r = parity_lib.evaluate(m)
        self.assertTrue(ok)
        test[20:26, 20:26] = (255, 0, 0)  # a real difference elsewhere still fails
        m, _de = parity_lib.compare(ref, test, exclude=ex)
        ok, reasons = parity_lib.evaluate(m)
        self.assertFalse(ok, reasons)
        self.assertAlmostEqual(m['pixels_over_threshold_pct'], 36 / (1024 - 64) * 100, places=3)

    def test_d15_override_allowed_only_where_stock_has_none(self):
        import run_tests
        lit = re.compile(r'^S2R_')
        stock = {'material_datas': [{'name': 'S2R_A'}, {'name': 'S2R_B', 'override_context': {'cull_mode': 'none'}},
                                    {'name': 'Plain'}]}
        fuzion = {'material_datas': [{'name': 'S2R_A', 'override_context': {'cull_mode': 'none'}},
                                     {'name': 'S2R_B', 'override_context': {'cull_mode': 'none'}},
                                     {'name': 'Plain', 'override_context': {'cull_mode': 'none'}}]}
        removed = run_tests.strip_d15_override(stock, fuzion, lit)
        self.assertEqual(len(removed), 1)
        self.assertNotIn('override_context', fuzion['material_datas'][0])
        self.assertIn('override_context', fuzion['material_datas'][1], 'stock has it too: nothing to explain')
        self.assertIn('override_context', fuzion['material_datas'][2], 'not a lit-node material: a real difference')
        other = {'material_datas': [{'name': 'S2R_A', 'override_context': {'cull_mode': 'counter_clockwise'}}]}
        self.assertEqual(run_tests.strip_d15_override({'material_datas': [{'name': 'S2R_A'}]}, other, lit), [])

    def test_emulator_cull_mode_and_world_unpack(self):
        import shadow_maps
        scene = {'material_datas': [{'name': 'Two', 'override_context': {'cull_mode': 'none'}}, {'name': 'One'}]}
        self.assertEqual(shadow_maps.material_cull_mode(scene, 'Two', {'cull_mode': 'clockwise'}), 'none')
        self.assertEqual(shadow_maps.material_cull_mode(scene, 'One', {'cull_mode': 'clockwise'}), 'clockwise')
        self.assertEqual(shadow_maps.material_cull_mode(scene, 'One', {'cull_mode': 'none'}), 'none')
        w = np.eye(4)
        w[:3, 3] = (1.0, 2.0, 3.0)
        u = shadow_maps.world_unpack(w, 3.0)
        np.testing.assert_allclose(u @ [1.0, 0.0, 0.0, 1.0], [4.0, 2.0, 3.0, 1.0])
        np.testing.assert_allclose(u[:3, 3], [1.0, 2.0, 3.0], err_msg='translation is not scaled')

    def test_perf_cull_cost(self):
        import run_tests
        perf = {f'perf_cull_{m}': {'fuzion': {'mean_ms': v, 'p50_ms': v - 0.1, 'gpu_adapter': 'GPU'}}
                for m, v in (('off', 3.0), ('on', 2.5), ('stockshadow', 2.4))}
        res = run_tests.Results()
        out = run_tests.check_perf_cull(res, perf)
        self.assertAlmostEqual(out['d15_cost']['camera_two_sided_mean_ms'], 0.5)
        self.assertAlmostEqual(out['d15_cost']['shadow_two_sided_mean_ms'], 0.1)
        self.assertEqual(res.cases[-1]['status'], 'info')
        self.assertEqual(run_tests.check_perf_cull(run_tests.Results(), {}), {})


@unittest.skipIf(np is None, 'numpy not installed')
class ShadowReference(unittest.TestCase):
    """references.goo_shadow_offset / goo_shadow_visibility /
    s2r_shadow_edge_band and the band pass marks of run_tests (Phase 3 M2):
    the band forgives shadow-map filtering at the edges, nothing else."""

    SPHERE = {'center': [0.0, 0.0, 0.6], 'radius': 0.5}

    def point(self, **kw):
        li = {'name': 'Point', 'kind': 'POINT', 'color': [1, 1, 1], 'energy': 60.0, 'radius': 0.05,
              'soft_falloff': False, 'position': [0.3, 0.2, 2.0], 'shadow': True, 'shadow_bias': 1.0,
              'clip_start': 0.05, 'right': [1, 0, 0], 'up': [0, 1, 0], 'forward': [0, 0, -1]}
        li.update(kw)
        return li

    def s2r(self, light):
        return {'sphere': dict(self.SPHERE), 'camera': {'ortho_scale': 2.0}, 'world': [0.04, 0.05, 0.07],
                'light_threshold': 0.01, 'shadows': {'cascades': '4', 'atlas': False},
                'albedo': {'S2R_Sphere_Mat': [0.8, 0.6, 0.4], 'S2R_Plane_Mat': [0.5, 0.5, 0.5]},
                'states': {'authored': [light]}}

    def test_sun_offset_is_the_scaled_bias(self):
        import references as ref
        off = ref.goo_shadow_offset({'kind': 'SUN', 'shadow_bias': 2.0}, np.zeros((3, 3)))
        np.testing.assert_allclose(off, 0.1)

    def test_cube_offset_uses_the_lights_axes_and_clip_start(self):
        import references as ref
        v = np.array([[1.0, 1.0, 0.2]])  # light to point, 45 degrees between world X and Y
        plain = ref.goo_shadow_offset(self.point(), v)
        # largest world axis 1.0 of length |v|: offset 0.05 * |v| / 1.0
        np.testing.assert_allclose(plain, 0.05 * np.linalg.norm(v), rtol=1e-12)
        c = math.sqrt(0.5)  # light turned 45 degrees about Z: v lies along its right axis
        turned = ref.goo_shadow_offset(self.point(right=[c, c, 0], up=[-c, c, 0]), v)
        np.testing.assert_allclose(turned, 0.05 * np.linalg.norm(v) / math.sqrt(2.0), rtol=1e-12)
        near = ref.goo_shadow_offset(self.point(clip_start=0.99), v)  # max(near, axis - bias) clamps
        np.testing.assert_allclose(near, 0.01 * np.linalg.norm(v), rtol=1e-12)

    def test_visibility_under_and_beside_the_sphere(self):
        import references as ref
        li = self.point(position=[0.0, 0.0, 2.0])
        pos = np.array([[0.0, 0.0, 0.0], [0.95, 0.0, 0.0], [0.0, 0.0, 1.1]])  # under, beside, sphere top
        np.testing.assert_array_equal(ref.goo_shadow_visibility(li, pos, self.SPHERE), [0.0, 1.0, 1.0])
        np.testing.assert_array_equal(ref.goo_shadow_visibility(dict(li, shadow=False), pos, self.SPHERE), 1.0)

    def test_band_follows_the_shadow_boundary(self):
        import references as ref
        s2r = self.s2r(self.point())
        band = ref.s2r_shadow_edge_band(s2r, width=128, height=128, px=3)
        vis = ref.s2r_shadow_masks(s2r, width=128, height=128)['Point']
        self.assertTrue(band.any() and (vis == 0).any())
        edge = (vis[:, 1:] != vis[:, :-1])
        self.assertTrue(band[:, 1:][edge].all())
        self.assertFalse(band[0, 0])  # far from any boundary
        self.assertFalse(ref.s2r_shadow_edge_band(self.s2r(self.point(shadow=False)), width=64, height=64).any())

    def judge(self, ref8, test8, band):
        import parity_lib
        import run_tests
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d)
        a, b = os.path.join(d, 'ref.png'), os.path.join(d, 'test.png')
        parity_lib.write_png(a, ref8)
        parity_lib.write_png(b, test8)
        return run_tests.compare(a, b, os.path.join(d, 'cmp'), band=band)

    def scene(self, **kw):
        import references as ref
        s2r = self.s2r(self.point(**kw))
        return s2r, ref.lit_s2r8(s2r, width=256, height=256)

    def test_band_pass_marks(self):
        import references as ref
        s2r, img = self.scene()
        band = ref.s2r_shadow_edge_band(s2r, width=256, height=256, px=3)
        r = self.judge(img, img, band)
        self.assertTrue(r['ok'], r['reasons'])
        # softened edges (a 3x3 box filter, about Armory's PCF footprint) pass
        f = img.astype(np.float64)
        soft = sum(np.roll(np.roll(f, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9.0
        soft = np.where(band[..., None], soft, f)
        r = self.judge(img, np.rint(soft).astype(np.uint8), band)
        self.assertTrue(r['ok'], r['reasons'])
        # no shadow at all fails outside the band
        _s, unshadowed = self.scene(shadow=False)
        r = self.judge(img, unshadowed, band)
        self.assertFalse(r['ok'])
        self.assertIn('outside the shadow-edge band', '; '.join(r['reasons']))
        # the shadow 8 pixels out of place fails outside the band
        r = self.judge(img, np.roll(img, 8, axis=1), band)
        self.assertFalse(r['ok'])
        # an edge two pixels out along its whole length fails the band limit
        shifted = np.where(band[..., None], np.roll(img, 2, axis=1), img)
        r = self.judge(img, shifted, band)
        self.assertFalse(r['ok'])
        self.assertIn('of the shadow-edge band', '; '.join(r['reasons']))

    def test_kinds(self):
        import run_tests
        exact = {'s2r': {'closures': {'a': {'exact': True}}}}
        shadowed = {'s2r': {'closures': {'a': {'exact': True}}, 'shadows': {'cascades': '4'}}}
        principled = {'s2r': {'closures': {'a': {'exact': False}}, 'shadows': {'cascades': '4'}}}
        self.assertEqual(run_tests.s2r_kind(exact)[0], 'exact')
        self.assertEqual(run_tests.s2r_kind(shadowed)[0], 'shadowed')
        self.assertEqual(run_tests.s2r_kind(principled)[0], 'measured')


class ShadowBiasConvention(unittest.TestCase):
    """The GLSL check's shadow maps follow the bias matrix the game was
    compiled with (Windows M2 run: Krom on Windows is a Direct3D 11 build,
    whose shadow matrices carry Armory's Direct3D bias, v = -0.5y + 0.5w;
    the check drew its maps for OpenGL's v = 0.5y + 0.5w, so the spot maps
    were sampled upside down and lit_s2r_shadows_forward and
    lit_s2r_shadowspot_forward failed glsl_vs_analytic while Krom passed)."""

    GL_JS = 'x;iron_object_Uniforms.biasMat = new iron_math_Mat4(0.5,0.0,0.0,0.5,0.0,0.5,0.0,0.5,0.0,0.0,0.5,0.5,0.0,0.0,0.0,1.0);y'
    D3D_JS = GL_JS.replace('0.0,0.5,0.0,0.5,0.0,0.0', '0.0,-0.5,0.0,0.5,0.0,0.0')
    # Recorded by the Windows M2 run (lit_s2r_shadowspot_forward, authored):
    # fzSpotShadowMatrix and LWVP (the spot's VP; the plane's world is the
    # identity), column-major as Krom uploaded them
    WIN_FZ_SPOT = [0.9491233825683594, -0.1821971833705902, 0.1287986934185028, 0.12854109704494476,
                   -0.06594784557819366, -0.5889939665794373, 0.4163711667060852, 0.4155384302139282,
                   -0.45022353529930115, -0.8530977964401245, -0.9022516012191772, -0.9004470705986023,
                   1.0357862710952759, 0.9508222937583923, 1.9372260570526123, 2.0333516597747803]
    WIN_LWVP = [1.7697056531906128, 0.4929354786872864, 0.12905630469322205, 0.12854109704494476,
                -0.5474340915679932, 1.5935263633728027, 0.4172039031982422, 0.4155384302139282,
                7.942290380924533e-09, 0.8057485222816467, -0.9040560722351074, -0.9004470705986023,
                0.03822100907564163, 0.1317070722579956, 1.8411005735397339, 2.0333516597747803]

    def setUp(self):
        if np is None:
            self.skipTest('numpy not installed')

    def test_bias_read_from_krom_js(self):
        import shadow_maps
        bias, conv = shadow_maps.bias_from_krom_js(self.GL_JS)
        self.assertEqual(conv, 'opengl')
        np.testing.assert_array_equal(bias, shadow_maps.BIAS)
        bias, conv = shadow_maps.bias_from_krom_js(self.D3D_JS)
        self.assertEqual(conv, 'direct3d')
        self.assertEqual(bias[1, 1], -0.5)
        with self.assertRaises(ValueError):
            shadow_maps.bias_from_krom_js('no initialiser here')
        with self.assertRaises(ValueError):
            shadow_maps.bias_from_krom_js(self.GL_JS.replace('0.5,0.0,0.0,0.5,0.0,0.5', '0.25,0.0,0.0,0.5,0.0,0.5', 1))

    def test_compiled_bias_reads_the_build(self):
        import shadow_maps
        build = tempfile.mkdtemp(prefix='fuzion-bias-')
        with self.assertRaises(FileNotFoundError):
            shadow_maps.compiled_bias(build)
        os.makedirs(os.path.join(build, 'debug', 'krom'))
        with open(os.path.join(build, 'debug', 'krom', 'krom.js'), 'w', encoding='utf-8') as f:
            f.write(self.D3D_JS)
        bias, conv, path = shadow_maps.compiled_bias(build)
        self.assertEqual(conv, 'direct3d')
        self.assertTrue(path.endswith('krom.js'))
        shutil.rmtree(build)

    def test_rows_follow_the_bias(self):
        """A map as OpenGL draws it (first row = bottom) holds each row's clip
        y; after orient_rows, sampling at the v the bias gives returns the
        sampled point's own y for both conventions."""
        import shadow_maps
        h = 16
        drawn = (-1.0 + (2.0 * np.arange(h) + 1.0) / h)[:, None]  # row r (from the bottom) holds this clip y
        ys = np.linspace(-0.95, 0.95, 39)
        for conv, bias in shadow_maps.KNOWN_BIASES.items():
            stored = shadow_maps.orient_rows(drawn, bias)
            v = np.array([(bias @ [0.0, y, 0.0, 1.0])[1] for y in ys])
            got = stored[np.clip((v * h).astype(int), 0, h - 1), 0]
            self.assertLess(float(np.abs(got - ys).max()), 1.0 / h + 1e-9, conv)
        # Pre-fix: the Direct3D bias on rows as OpenGL drew them mirrors y
        v = np.array([(shadow_maps.D3D_BIAS @ [0.0, y, 0.0, 1.0])[1] for y in ys])
        got = drawn[np.clip((v * h).astype(int), 0, h - 1), 0]
        self.assertLess(float(np.abs(got + ys).max()), 1.0 / h + 1e-9)

    def test_light_matrices_recovered_with_the_compiled_bias(self):
        import shadow_maps
        rng = np.random.default_rng(7)
        vp = rng.normal(size=(4, 4))
        for conv, bias in shadow_maps.KNOWN_BIASES.items():
            for cascades, c in ((1, 0), (4, 2)):
                b = np.array(bias)
                b[0, 0] /= cascades
                b[0, 3] = b[0, 3] / cascades + c / cascades
                np.testing.assert_allclose(np.linalg.inv(b) @ (b @ vp), vp, atol=1e-12, err_msg=conv)
        # Pre-fix: OpenGL's bias taken out of a Direct3D matrix leaves y flipped
        flip = np.diag([1.0, -1.0, 1.0, 1.0])
        np.testing.assert_allclose(np.linalg.inv(shadow_maps.BIAS) @ (shadow_maps.D3D_BIAS @ vp), flip @ vp, atol=1e-12)

    def test_windows_m2_matrices_carry_the_direct3d_bias(self):
        import shadow_maps
        fz, lwvp = shadow_maps.glsl_mat4(self.WIN_FZ_SPOT), shadow_maps.glsl_mat4(self.WIN_LWVP)
        np.testing.assert_allclose(fz, shadow_maps.D3D_BIAS @ lwvp, atol=1e-6)
        self.assertGreater(float(np.abs(fz - shadow_maps.BIAS @ lwvp).max()), 1.0)
        lights = [({'name': 'Spot'}, {'type': 'spot'})]
        uniforms = {'fzSpotShadowMatrix': self.WIN_FZ_SPOT}
        got = shadow_maps.verify_bias(uniforms, {'Spot': lwvp}, lights, shadow_maps.D3D_BIAS)
        self.assertEqual(got, {'fzSpotShadowMatrix': 'matches the compiled direct3d bias'})
        with self.assertRaises(RuntimeError):  # read as an OpenGL build: the maps would be mirrored
            shadow_maps.verify_bias(uniforms, {'Spot': lwvp}, lights, shadow_maps.BIAS)
        # Clustered: LWVPSpotArray[k] = bias @ VP @ W of the object drawn last
        w = np.eye(4)
        w[:3, 3] = (0.2, -0.1, 0.3)
        arr = list(np.zeros(16)) + list((shadow_maps.D3D_BIAS @ lwvp @ w).T.reshape(-1))
        got = shadow_maps.verify_bias({'LWVPSpotArray': arr}, {'Spot': lwvp}, lights, shadow_maps.D3D_BIAS,
                                      worlds=[np.eye(4), w], spot_slots={'Spot': 1})
        self.assertEqual(got, {'LWVPSpotArray[1]': 'matches the compiled direct3d bias'})
        with self.assertRaises(RuntimeError):
            shadow_maps.verify_bias({'LWVPSpotArray': arr}, {'Spot': lwvp}, lights, shadow_maps.BIAS,
                                    worlds=[w], spot_slots={'Spot': 1})

    def test_gpu_samples_both_conventions(self):
        """A real sampler2DShadow (tools/tests/shadow_bias_gl_check.py): the
        point under an occluder is in shadow and the one beside it lit, for
        both biases; the Direct3D bias on unreversed rows swaps them."""
        import subprocess
        python = os.environ.get('FUZION_GL_PYTHON') or sys.executable
        out = os.path.join(tempfile.mkdtemp(prefix='fuzion-bias-gl-'), 'bias.json')
        r = subprocess.run([python, os.path.join(HERE, 'shadow_bias_gl_check.py'), '--out', out],
                           capture_output=True, text=True, timeout=300)
        if r.returncode == 3 or 'No module named' in r.stderr:
            self.skipTest('no OpenGL 4.5 context or no moderngl')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(out, encoding='utf-8') as f:
            got = json.load(f)
        self.assertEqual(got['opengl'], [0.0, 1.0])
        self.assertEqual(got['direct3d'], [0.0, 1.0])
        self.assertEqual(got['direct3d_rows_not_reversed'], [1.0, 0.0])

    def test_results_name_the_bias(self):
        """RESULTS.md says which bias the GLSL check drew its maps for and
        which uploaded matrices confirmed it (records without shadow maps,
        such as the pre-fix Windows ones, add nothing)."""
        import run_tests
        with tempfile.TemporaryDirectory() as d:
            def record(name, shadows):
                img = os.path.join(d, name + '.glsl.ppm')
                with open(img + '.json', 'w', encoding='utf-8') as f:
                    json.dump({'shadows': shadows} if shadows is not None else {}, f)
                return img
            spot = [record('a', {'bias': {'convention': 'direct3d',
                                          'verified': {'fzSpotShadowMatrix': 'matches the compiled direct3d bias'}}}),
                    record('b', {'bias': {'convention': 'direct3d', 'verified': {}}})]
            note = run_tests.shadow_bias_note(spot)
            self.assertIn('for the direct3d bias', note)
            self.assertIn('confirmed by fzSpotShadowMatrix', note)
            cube = [record('c', {'bias': {'convention': 'opengl', 'verified': {}}})]
            self.assertIn('no single sun or spot shadow matrix', run_tests.shadow_bias_note(cube))
            odd = [record('d', {'bias': {'convention': 'direct3d', 'verified': {
                'LWVPSpotArray[1]': "not verified: matches neither bias with the probe's matrix (different frames?)"}}})]
            self.assertIn('not confirmed: LWVPSpotArray[1]', run_tests.shadow_bias_note(odd))
            self.assertEqual(run_tests.shadow_bias_note([record('e', None), record('f', {}),
                                                         os.path.join(d, 'missing.ppm')]), '')


class GooShadowModelCheck(unittest.TestCase):
    """tools/parity/goo_shadow_model_check.py: the zone left out for renders
    with coarse sun cascades covers every pixel the sun's shadow changes, and
    nothing far from it."""

    def s2r(self):
        sun = {'name': 'Sun', 'kind': 'SUN', 'color': [1, 1, 1], 'energy': 3.0, 'angle': 0.01,
               'direction': [-0.4, 0.3, -0.866], 'shadow': True, 'shadow_bias': 1.0}
        point = {'name': 'Point', 'kind': 'POINT', 'color': [1, 1, 1], 'energy': 40.0, 'radius': 0.05,
                 'soft_falloff': False, 'position': [-0.6, 0.5, 1.8], 'shadow': True, 'shadow_bias': 1.0,
                 'clip_start': 0.05, 'right': [1, 0, 0], 'up': [0, 1, 0], 'forward': [0, 0, -1]}
        return {'sphere': {'center': [0.0, 0.0, 0.65], 'radius': 0.5}, 'camera': {'ortho_scale': 2.0},
                'world': [0.04, 0.05, 0.07], 'light_threshold': 0.01, 'shadows': {'cascades': '4', 'atlas': False},
                'albedo': {'S2R_Sphere_Mat': [0.8, 0.6, 0.4], 'S2R_Plane_Mat': [0.5, 0.5, 0.5]},
                'states': {'authored': [sun, point]}}

    def test_zone_covers_the_sun_shadow_only(self):
        import references as ref
        import goo_shadow_model_check as g
        s2r, w = self.s2r(), 128
        pos, _n, on = ref.s2r_geometry(s2r['sphere'], w, w, 2.0)
        texel = 0.05
        zone = g.coarse_sun_zone(s2r, 'authored', pos, on, texel)
        without = g.without_sun_shadow(s2r, 'authored')
        self.assertTrue(s2r['states']['authored'][0]['shadow'])  # the input is not changed
        self.assertFalse(without['states']['authored'][0]['shadow'])
        self.assertTrue(without['states']['authored'][1]['shadow'])  # the point keeps its shadow
        changed = np.any(ref.lit_s2r8(s2r, width=w, height=w) != ref.lit_s2r8(without, width=w, height=w), axis=-1)
        self.assertTrue(changed.any())
        self.assertTrue(zone[changed].all())
        # nothing on the sphere, nothing on the sun's side, and most of the
        # plane is still compared
        self.assertFalse(zone[on].any())
        self.assertLess(zone.mean(), 0.25)
        L = -np.asarray(s2r['states']['authored'][0]['direction'], dtype=np.float64)
        L /= np.linalg.norm(L)
        v = pos - np.asarray(s2r['sphere']['center'])
        far = np.linalg.norm(v - (v @ L)[..., None] * L, axis=-1) > 0.5 + 3.0 * texel
        self.assertFalse(zone[far].any())
        # a scene without a shadowed sun leaves nothing out
        s2r['states']['authored'][0]['shadow'] = False
        self.assertFalse(g.coarse_sun_zone(s2r, 'authored', pos, on, texel).any())


class LitSceneIdentity(unittest.TestCase):
    """run_tests.scene_only: what a scene with lit-node materials may differ
    from stock by (the Fuzion light/world fields and context names)."""

    def setUp(self):
        import json
        self.tmp = tempfile.mkdtemp()
        self.rel = 'build/compiled/Assets/LitS2R.json'
        self.stock = {'objects': [{'name': 'Sphere', 'transform': {'values': [1, 0]}, 'children': []}],
                      'light_datas': [{'name': 'Point', 'strength': 0.4}],
                      'world_datas': [{'name': 'World', 'probe': {}}],
                      'material_datas': [{'name': 'S2R_Sphere_Mat', 'contexts': [{'name': 'mesh'}]},
                                         {'name': 'Other', 'contexts': [{'name': 'mesh'}]}]}
        self.json = json

    def write(self, side, data):
        path = os.path.join(self.tmp, side, self.rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            self.json.dump(data, f)

    def fuzion(self):
        d = self.json.loads(self.json.dumps(self.stock))
        d['light_datas'][0].update(fz_diff=253.3, fz_radius=0.1)
        d['world_datas'][0]['fz_ambient_r'] = 0.04
        d['material_datas'][0]['contexts'][0]['name'] = 'fz_forward'
        return d

    def check(self, fuzion, **kw):
        import run_tests
        self.write('stock', self.stock)
        self.write('fuzion', fuzion)
        return run_tests.scene_only(os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'), self.rel,
                                    lit_material=run_tests.S2R_MATERIAL, **kw)

    def test_fuzion_fields_explained(self):
        found = self.check(self.fuzion())
        self.assertEqual(found['moved'], [])
        self.assertEqual(sorted(found['fuzion_fields']), ['Point.fz_diff', 'Point.fz_radius',
                                                          'S2R_Sphere_Mat: context fz_forward', 'World.fz_ambient_r'])

    def test_other_differences_are_not(self):
        d = self.fuzion()
        d['light_datas'][0]['strength'] = 0.5
        self.assertIsNone(self.check(d), 'an Armory field changed')
        d = self.fuzion()
        d['material_datas'][1]['contexts'][0]['name'] = 'fz_forward'
        self.assertIsNone(self.check(d), 'context renamed on a material that is not lit-node')
        d = self.fuzion()
        d['objects'][0]['transform'] = {'values': [2, 0]}
        self.assertIsNone(self.check(d), 'a moved object without transforms=True')
        self.assertEqual(self.check(d, transforms=True)['moved'], ['Sphere'])
        stock_with_fields = self.json.loads(self.json.dumps(self.stock))
        stock_with_fields['light_datas'][0]['fz_diff'] = 1.0
        self.stock = stock_with_fields
        self.assertIsNone(self.check(self.fuzion()), 'stock data with Fuzion fields is not explained by Fuzion')


def _ortho_matrix(box, near, far):
    """Blender's orthographic camera matrix (rows, mathutils indexing) for
    the view box [l, r, b, t] and the clip range."""
    l, r, b, t = box
    return [[2.0 / (r - l), 0.0, 0.0, -(r + l) / (r - l)],
            [0.0, 2.0 / (t - b), 0.0, -(t + b) / (t - b)],
            [0.0, 0.0, -2.0 / (far - near), -(far + near) / (far - near)],
            [0.0, 0.0, 0.0, 1.0]]


class C18Maths(unittest.TestCase):
    """fuzion_armory.cameras: the stock (C18) and corrected orthographic values."""

    @classmethod
    def setUpClass(cls):
        import_extension()
        cls.cam = importlib.import_module('fuzion_armory.cameras')

    def test_stock_values_are_the_documented_defect(self):
        # Blender: scale 10, 16:9, shift (0.2, -0.1), clip 2..6 (view_frame gives the box)
        box = [-3.0, 7.0, -3.8125, 1.8125]
        o = self.cam.stock_ortho(_ortho_matrix(box, 2.0, 6.0))
        self.assertAlmostEqual(o['near_plane'], -4.0)  # -(end - start)
        self.assertAlmostEqual(o['far_plane'], 4.0)    # +(end - start)
        for got, want in zip(o['ortho'], [-5.0, 5.0, -2.8125, 2.8125]):  # centred: the shift is dropped
            self.assertAlmostEqual(got, want)

    def test_corrected_values_are_blenders(self):
        for box, near, far in (([-3.0, 7.0, -3.8125, 1.8125], 2.0, 6.0), ([-7.0, 3.0, -2.0, 8.0], 0.1, 100.0),
                               ([-5.0, 5.0, -5.0, 5.0], 0.5, 6.0)):
            P = _ortho_matrix(box, near, far)
            for got, want in zip(self.cam.corrected_box(P), box):
                self.assertAlmostEqual(got, want)
            camera = types.SimpleNamespace(clip_start=near, clip_end=far)
            self.assertEqual(self.cam.corrected_planes(camera), (near, far))
            # the planes Blender built the matrix from (proj[2][2], proj[2][3])
            self.assertAlmostEqual((P[2][3] + 1.0) / P[2][2], near)
            self.assertAlmostEqual((P[2][3] - 1.0) / P[2][2], far)

    def exported(self, P):
        o = self.cam.stock_ortho(P)
        return dict(o, name='Cam')

    def test_each_setting_alone(self):
        P = _ortho_matrix([-3.0, 7.0, -3.8125, 1.8125], 2.0, 6.0)
        camera = types.SimpleNamespace(clip_start=2.0, clip_end=6.0)
        clip, shift = self.cam.SETTING_CLIP, self.cam.SETTING_SHIFT
        stock = self.exported(P)
        for settings, planes, box in (({clip: True, shift: False}, (2.0, 6.0), stock['ortho']),
                                      ({clip: False, shift: True}, (-4.0, 4.0), self.cam.corrected_box(P)),
                                      ({clip: True, shift: True}, (2.0, 6.0), self.cam.corrected_box(P)),
                                      ({clip: False, shift: False}, (-4.0, 4.0), stock['ortho'])):
            o = self.exported(P)
            changes = self.cam.correct(camera, P, o, settings, goo_nodes=True)
            self.assertAlmostEqual(o['near_plane'], planes[0], msg=settings)
            self.assertAlmostEqual(o['far_plane'], planes[1], msg=settings)
            self.assertEqual(o['ortho'], box, settings)
            self.assertEqual([k for k, _o, _n in changes],
                             (['near_plane', 'far_plane'] if settings[clip] else []) + (['ortho'] if settings[shift] else []))
            # Without Goo-node materials: stock, whatever the settings (D16, D17)
            o = self.exported(P)
            self.assertEqual(self.cam.correct(camera, P, o, settings, goo_nodes=False), [])
            self.assertEqual(o, stock)

    def test_settings_read_from_the_project_world(self):
        registered = types.SimpleNamespace(fz_correct_ortho_clip=True, fz_correct_ortho_shift=False)
        self.assertEqual(self.cam.project_settings(registered), {'fz_correct_ortho_clip': True,
                                                                 'fz_correct_ortho_shift': False})

        class IdProps(dict):  # an unregistered setting: the .blend keeps it as a custom property
            pass
        stored = IdProps(fz_correct_ortho_shift=1)
        self.assertEqual(self.cam.project_settings(stored), {'fz_correct_ortho_clip': False,
                                                             'fz_correct_ortho_shift': True})
        self.assertFalse(self.cam.read_setting(None, 'fz_correct_ortho_clip'))

    def test_notes_name_the_settings(self):
        text = self.cam.describe('Cam', [('near_plane', -4.0, 2.0), ('far_plane', 4.0, 6.0)])
        self.assertIn('orthographic camera "Cam" exported with near_plane 2 (stock Armory: -4)', text)
        self.assertIn(self.cam.CLIP_LABEL, text)
        self.assertNotIn(self.cam.SHIFT_LABEL, text)
        note = self.cam.declined_note({'fz_correct_ortho_clip': True, 'fz_correct_ortho_shift': True})
        self.assertIn(f'{self.cam.CLIP_LABEL} and {self.cam.SHIFT_LABEL} are on', note)
        self.assertIn('no Goo-node materials', note)
        self.assertIn('also clips the stock Armory materials', self.cam.CLIP_DESCRIPTION)
        self.assertIn('Get Camera Scale', self.cam.SHIFT_DESCRIPTION)


class C18Hook(unittest.TestCase):
    """fuzion_armory.hooks.export_ortho_camera: off by default, Goo-node projects only, always reported."""

    def setUp(self):
        _, self.stubs = import_extension()
        if 'bpy' not in self.stubs:
            self.skipTest('the real bpy module is loaded; this test uses the stand-in')
        self.hooks = importlib.import_module('fuzion_armory.hooks')
        self.litnodes = importlib.import_module('fuzion_armory.litnodes')
        self.cam = importlib.import_module('fuzion_armory.cameras')
        self.litnodes.project_has_lit_nodes = lambda: False
        self.log = self.stubs['arm.log']
        self.P = _ortho_matrix([-3.0, 7.0, -3.8125, 1.8125], 2.0, 6.0)
        self.camera = types.SimpleNamespace(name='Cam', clip_start=2.0, clip_end=6.0)

    def export(self, world, goo, cameras=1):
        self.stubs['bpy'].data.worlds['Arm'] = world
        self.litnodes.project_has_goo_nodes = lambda: goo
        exporter = types.SimpleNamespace()
        outs = []
        for i in range(cameras):
            o = dict(self.cam.stock_ortho(self.P), name=f'Cam{i}')
            self.hooks.export_ortho_camera(exporter, self.camera, self.P, o)
            outs.append(o)
        return outs

    def test_default_off(self):
        world = types.SimpleNamespace(world_defs='', fz_correct_ortho_clip=False, fz_correct_ortho_shift=False)
        for goo in (True, False):
            self.assertEqual(self.export(world, goo), [dict(self.cam.stock_ortho(self.P), name='Cam0')])
        self.assertEqual(self.log.infos, [])
        # an Armory project world from before the settings existed
        self.assertEqual(self.export(types.SimpleNamespace(world_defs=''), True),
                         [dict(self.cam.stock_ortho(self.P), name='Cam0')])

    def test_goo_free_project_is_stock_and_says_so_once(self):
        world = types.SimpleNamespace(world_defs='', fz_correct_ortho_clip=True, fz_correct_ortho_shift=True)
        outs = self.export(world, goo=False, cameras=2)
        self.assertEqual(outs, [dict(self.cam.stock_ortho(self.P), name=f'Cam{i}') for i in range(2)])
        self.assertEqual(len(self.log.infos), 1)
        self.assertIn('no Goo-node materials', self.log.infos[0])

    def test_goo_node_project_is_corrected_and_logged(self):
        world = types.SimpleNamespace(world_defs='', fz_correct_ortho_clip=True, fz_correct_ortho_shift=False)
        (o,) = self.export(world, goo=True)
        self.assertEqual((o['near_plane'], o['far_plane']), (2.0, 6.0))
        self.assertEqual(o['ortho'], self.cam.stock_ortho(self.P)['ortho'], 'D17 is not turned on by D16')
        self.assertEqual(len(self.log.infos), 1)
        self.assertIn('orthographic camera "Cam0" exported with near_plane 2', self.log.infos[0])


@unittest.skipUnless(os.environ.get('FUZION_BLENDER') or importlib.util.find_spec('bpy') is not None,
                     'needs Blender: run_tests.py --blender, or Blender as a Python module (bpy)')
class C18Blender(unittest.TestCase):
    """fuzion_armory.cameras against Blender's own cameras (a separate process,
    so the stand-in bpy of the other tests is not replaced; the suite's
    --blender, i.e. Goo Engine, when given): the corrected box is Blender's
    view frame and the corrected planes are the clip range, for both shift
    signs, every sensor fit, non-square images and pixel aspect."""

    SCRIPT = r"""
import importlib.util, json, sys
import bpy
spec = importlib.util.spec_from_file_location('fz_cameras', sys.argv[-1])
cameras = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cameras)
sc = bpy.context.scene
out = []
for (w, h, px, py, fit, sx, sy, start, end) in [
        (640, 360, 1, 1, 'AUTO', 0.2, -0.1, 2.0, 6.0), (640, 360, 1, 1, 'AUTO', -0.2, 0.1, 2.0, 6.0),
        (360, 640, 1, 1, 'AUTO', 0.15, 0.25, 0.1, 100.0), (512, 512, 1, 1, 'AUTO', 0.0, 0.0, 0.5, 6.0),
        (640, 360, 1, 1, 'VERTICAL', -0.3, 0.2, 1.0, 9.0), (640, 360, 1, 1, 'HORIZONTAL', 0.3, -0.2, 1.0, 9.0),
        (400, 300, 2, 1, 'AUTO', 0.1, 0.1, 3.0, 4.0)]:
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.pixel_aspect_x, sc.render.pixel_aspect_y = px, py
    cam = bpy.data.cameras.new('C'); cam.type = 'ORTHO'; cam.ortho_scale = 10.0; cam.sensor_fit = fit
    cam.shift_x, cam.shift_y, cam.clip_start, cam.clip_end = sx, sy, start, end
    ob = bpy.data.objects.new('C', cam); sc.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get()
    P = ob.calc_matrix_camera(dg, x=w, y=h, scale_x=px, scale_y=py)
    rows = [list(r) for r in P]
    frame = [tuple(v) for v in cam.view_frame(scene=sc)]
    xs, ys = [v[0] for v in frame], [v[1] for v in frame]
    out.append({'case': [w, h, px, py, fit, sx, sy, start, end], 'box': cameras.corrected_box(rows),
                'frame': [min(xs), max(xs), min(ys), max(ys)], 'planes': cameras.corrected_planes(cam),
                'from_matrix': [(rows[2][3] + 1) / rows[2][2], (rows[2][3] - 1) / rows[2][2]],
                'stock': cameras.stock_ortho(rows)})
    bpy.data.objects.remove(ob)
print('C18JSON' + json.dumps(out))
"""

    def test_against_blender(self):
        import subprocess
        with tempfile.TemporaryDirectory() as d:
            script = os.path.join(d, 'c18_blender.py')
            with open(script, 'w', encoding='utf-8') as f:
                f.write(self.SCRIPT)
            cameras = os.path.join(REPO, 'engine', 'fuzion_armory', 'cameras.py')
            blender = os.environ.get('FUZION_BLENDER')
            cmd = ([blender, '--background', '--factory-startup', '--python', script, '--', cameras] if blender
                   else [sys.executable, script, cameras])
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        line = next((ln for ln in r.stdout.splitlines() if ln.startswith('C18JSON')), None)
        self.assertIsNotNone(line, r.stdout[-2000:] + r.stderr[-2000:])
        cases = json.loads(line[len('C18JSON'):])
        self.assertEqual(len(cases), 7)
        for c in cases:
            for got, want in zip(c['box'], c['frame']):
                self.assertAlmostEqual(got, want, places=4, msg=c['case'])
            start, end = c['case'][7], c['case'][8]
            for got, want in zip(c['from_matrix'], (start, end)):
                self.assertAlmostEqual(got, want, places=3, msg=c['case'])
            self.assertAlmostEqual(c['planes'][0], start, places=5)
            self.assertAlmostEqual(c['planes'][1], end, places=5)
            self.assertAlmostEqual(c['stock']['near_plane'], -(end - start), places=3, msg=c['case'])
            self.assertAlmostEqual(c['stock']['far_plane'], end - start, places=3, msg=c['case'])
            half_w = (c['frame'][1] - c['frame'][0]) / 2.0
            self.assertAlmostEqual(c['stock']['ortho'][0], -half_w, places=4, msg='stock: centred box')
            self.assertAlmostEqual(c['stock']['ortho'][1], half_w, places=4)


C20_FIXTURES = os.path.join(HERE, 'fixtures', 'c20')


def _c20_sdk():
    """An SDK copy for Iron's sky dome mesh: the suite's --fuzion-sdk
    (FUZION_SDK, set by run_tests), else none (the tests needing it skip)."""
    sdk = os.environ.get('FUZION_SDK')
    path = os.path.join(sdk or '', 'armory', 'Sources', 'iron', 'data', 'ConstData.hx')
    return sdk if sdk and os.path.isfile(path) else None


@unittest.skipIf(np is None, 'numpy not installed')
class C20SkyDome(unittest.TestCase):
    """C20 (stock Armory): the World background in an orthographic view, on
    the Krom captures of the C18 Windows run (fixtures/c20: 'orthoclip',
    which still had the World background), and the C18 Windows-run harness
    defect (runtime records required from export-only phases)."""

    STATES = ('authored', 'sun_turned', 'camera_forward')

    def load(self, renderer):
        import parity_lib
        phase = f'lit_s2r_orthoclip_{renderer}'
        with open(os.path.join(C20_FIXTURES, f'{phase}.s2r.json'), encoding='utf-8') as f:
            s2r = json.load(f)
        caps = {st: os.path.join(C20_FIXTURES, f'{phase}.{st}.krom.png') for st in self.STATES}
        return phase, s2r, caps, {st: parity_lib.read_image(p).astype(np.int64) for st, p in caps.items()}

    def world_pixels(self, s2r, img):
        import references
        world8 = np.rint(references.srgb_encode(np.array(s2r['world'])) * 255.0)
        return np.abs(img - world8).max(axis=2) <= 4

    def test_dome_mesh_is_a_unit_sphere(self):
        import references
        sdk = _c20_sdk()
        if not sdk:
            self.skipTest('needs FUZION_SDK (an SDK copy) for Iron\'s ConstData.hx')
        pos, tri = references.sky_dome_mesh(sdk)
        self.assertEqual(pos.shape, (266, 3))
        self.assertEqual(tri.shape, (528, 3))
        np.testing.assert_allclose(np.linalg.norm(pos, axis=1), 1.0, atol=1e-5)

    def test_prediction_matches_the_windows_captures(self):
        # Every world-colour pixel Krom drew is a predicted dome pixel and
        # back (one stray pixel allowed per image), forward and deferred
        import references
        sdk = _c20_sdk()
        if not sdk:
            self.skipTest('needs FUZION_SDK (an SDK copy) for Iron\'s ConstData.hx')
        mesh = references.sky_dome_mesh(sdk)
        for renderer in ('forward', 'deferred'):
            _phase, s2r, _caps, imgs = self.load(renderer)
            w, h = s2r['camera']['resolution']
            for st in self.STATES:
                dome = references.sky_dome_visible(s2r, mesh, renderer, w, h, 'krom', st)
                seen = self.world_pixels(s2r, imgs[st])
                self.assertGreater(dome.sum(), 1000, (renderer, st))
                self.assertLessEqual(int((dome ^ seen).sum()), 1, (renderer, st))
            # Forward draws the dome over panels nearer than it; deferred
            # draws the lit-node panels over it (fz_forward after the sky)
            m = references.quad_masks(s2r, w, h, 'krom', 'camera_forward')
            over = (references.sky_dome_visible(s2r, mesh, renderer, w, h, 'krom', 'camera_forward')
                    & ~m['empty']).sum()
            if renderer == 'forward':
                self.assertGreater(over, 3000)
            else:
                self.assertEqual(over, 0)

    def fake_reports(self, renderer, caps):
        phase, s2r, _c, _i = self.load(renderer)
        states = {'states': [{'name': st, 'capture': caps[st]} for st in self.STATES]}
        return phase, {'fuzion': {f'lit_s2r_orthoworld_{renderer}': {'s2r': s2r, 'build_dir': C20_FIXTURES,
                                                                      'run': {'states': states}}}}

    def run_c20(self, renderer, caps):
        import run_tests
        _phase, reports = self.fake_reports(renderer, caps)
        res = run_tests.Results()
        args = types.SimpleNamespace(run=True, fuzion_sdk=_c20_sdk())
        with contextlib.redirect_stdout(io.StringIO()):  # the negative controls' FAIL lines are expected
            run_tests.check_c20(args, res, reports, tempfile.mkdtemp())
        return {c['id']: c for c in res.cases}

    def test_check_c20_confirms_the_documented_behaviour(self):
        if not _c20_sdk():
            self.skipTest('needs FUZION_SDK (an SDK copy) for Iron\'s ConstData.hx')
        for renderer in ('forward', 'deferred'):
            _p, _s, caps, _i = self.load(renderer)
            got = self.run_c20(renderer, caps)
            case = got[f'c20.lit_s2r_orthoworld_{renderer}.sky_dome_as_documented']
            self.assertEqual(case['status'], 'pass', case['detail'])
            if renderer == 'forward':  # the grey disc: the previous state's ground, never cleared
                d = case['data']['camera_forward']
                self.assertEqual(d['kept_previous_frame_px'], d['other_empty_px'])
                self.assertGreater(d['other_empty_px'], 100000)

    def test_check_c20_fails_when_the_behaviour_changes(self):
        # Negative controls: (a) the dome no longer drawn (a C20 fix, or a
        # different dome); (b) forward clearing its colour (no stale frame)
        import parity_lib
        if not _c20_sdk():
            self.skipTest('needs FUZION_SDK (an SDK copy) for Iron\'s ConstData.hx')
        tmp = tempfile.mkdtemp()
        _p, s2r, caps, imgs = self.load('forward')
        no_dome = {}
        for st in self.STATES:
            img = imgs[st].copy()
            img[self.world_pixels(s2r, img)] = 0
            no_dome[st] = os.path.join(tmp, f'nodome.{st}.png')
            parity_lib.write_png(no_dome[st], img.astype(np.uint8))
        case = self.run_c20('forward', no_dome)['c20.lit_s2r_orthoworld_forward.sky_dome_as_documented']
        self.assertEqual(case['status'], 'fail')
        cleared = dict(caps)
        img = imgs['camera_forward'].copy()
        img[(np.abs(img - np.array([127, 126, 126])).max(axis=2) <= 1)] = 0
        cleared['camera_forward'] = os.path.join(tmp, 'cleared.png')
        parity_lib.write_png(cleared['camera_forward'], img.astype(np.uint8))
        case = self.run_c20('forward', cleared)['c20.lit_s2r_orthoworld_forward.sky_dome_as_documented']
        self.assertEqual(case['status'], 'fail')
        self.assertIn('previous', case['detail'])

    def test_export_only_phases_need_no_runtime_records(self):
        # The C18 Windows run failed c18.identity_ortho_*.runtime_camera_krom:
        # the identity scenes are export-only (never built or run)
        import run_tests
        self.assertIn('identity_ortho_forward', run_tests.EXPORT_ONLY_PHASES)
        cam = {'data': 'Camera', 'clip': [2.0, 6.0], 'shift': [0.2, -0.1], 'ortho_scale': 10.0,
               'stock': {'near_plane': -4.0, 'far_plane': 4.0, 'ortho': [-5.0, 5.0, -2.8125, 2.8125]}}
        c18 = {'camera': cam, 'expected_fuzion': dict(cam['stock']), 'exported': {'Camera': dict(cam['stock'])},
               'settings': {'fz_correct_ortho_clip': {'registered': True}}, 'panel_registered': True,
               'goo_nodes': False, 'clip': True, 'shift': True,
               'notes': ['not applied: the project has no Goo-node materials']}
        res = run_tests.Results()
        for phase, recs in (('identity_ortho_forward', None), ('lit_s2r_orthoclip_forward', None)):
            reports = {'fuzion': {phase: {'c18': c18}}}
            with contextlib.redirect_stdout(io.StringIO()):  # a fake report: its FAIL lines are expected
                run_tests.check_c18(types.SimpleNamespace(run=True, goo_render=False, fuzion_sdk=None), res, reports,
                                    tempfile.mkdtemp(), {})
        ids = {c['id']: c['status'] for c in res.cases}
        self.assertNotIn('c18.identity_ortho_forward.runtime_camera_krom', ids)
        self.assertNotIn('c18.identity_ortho_forward.runtime_camera_headless', ids)
        # A phase that is run still must have Krom's records
        self.assertEqual(ids.get('c18.lit_s2r_orthoclip_forward.runtime_camera_krom'), 'fail')

    def test_coverage_scenes_use_the_clear_background(self):
        import ast
        import run_tests
        with open(os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py'), encoding='utf-8') as f:
            tree = ast.parse(f.read())
        scenes = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == 'C18_SCENES' for t in n.targets))
        for name in run_tests.C18_COVERAGE_SCENES:
            self.assertEqual(scenes[name]['background'], 'Clear', name)
        self.assertEqual(scenes['orthoworld']['background'], 'World')
        self.assertEqual({k: v for k, v in scenes['orthoworld'].items() if k != 'background'},
                         {k: v for k, v in scenes['orthoclip'].items() if k != 'background'})
        self.assertEqual(run_tests.C20_PHASES[:2], ('lit_s2r_orthoworld_forward', 'lit_s2r_orthoworld_deferred'))
        # The C20 scenes (patch 0016) are not in the literal: built from C18 scenes with the World background
        self.assertFalse(set(run_tests.C20_FILL_SCENES + run_tests.C20_OPEN_SCENES + run_tests.C20_SCENES_OFF[1:])
                         & set(scenes))
        self.assertFalse(set(run_tests.C20_ALL_PHASES) & set(run_tests.C18_COVERAGE_PHASES))


PATCH_0016 = '0016-Let-extensions-draw-the-World-background-for-orthographic-cameras-Fuzion-C20.patch'


class C20Fill(unittest.TestCase):
    """C20 setting (D19, D20; engine/fuzion_armory/orthoworld.py and hooks):
    off by default, only in Goo-node projects with the World background, the
    full-screen pass's shader and context, and SDK patch 0016's guards."""

    WORLD_CONTEXT = {
        'name': 'World_World', 'vertex_shader': 'World_World.vert', 'fragment_shader': 'World_World.frag',
        'vertex_elements': [{'name': 'pos', 'data': 'float3'}, {'name': 'nor', 'data': 'float3'}],
        'depth_write': False, 'compare_mode': 'less', 'cull_mode': 'clockwise',
        'constants': [{'name': 'SMVP', 'type': 'mat4', 'link': '_skydomeMatrix'},
                      {'name': 'backgroundCol', 'type': 'vec3', 'link': '_backgroundCol'},
                      {'name': 'envmapStrength', 'type': 'float', 'link': '_envmapStrength'}],
        'texture_units': [{'name': 'envmap', 'link': '$c20_env.hdr'}]}

    def setUp(self):
        _, self.stubs = import_extension()
        if 'bpy' not in self.stubs:
            self.skipTest('the real bpy module is loaded; this test uses the stand-in')
        self.hooks = importlib.import_module('fuzion_armory.hooks')
        self.ow = importlib.import_module('fuzion_armory.orthoworld')
        self.litnodes = importlib.import_module('fuzion_armory.litnodes')
        self.litnodes.project_has_lit_nodes = lambda: False
        self.log = self.stubs['arm.log']
        self.build = tempfile.mkdtemp()
        self.rp = types.SimpleNamespace(rp_background='World')
        self.stubs['arm.utils'].get_rp = lambda: self.rp
        self.stubs['arm.utils'].get_fp_build = lambda: self.build

    @staticmethod
    def scene(*camera_types, export=True):
        objs = [types.SimpleNamespace(type='CAMERA', data=types.SimpleNamespace(type=t)) for t in camera_types]
        return types.SimpleNamespace(arm_export=export, objects=objs + [types.SimpleNamespace(type='MESH', data=None)])

    def project(self, setting, goo, background='World', scenes=None):
        world = types.SimpleNamespace(world_defs='')
        if setting is not None:
            world.fz_ortho_world_fill = setting
        self.stubs['bpy'].data.worlds['Arm'] = world
        self.stubs['bpy'].data.scenes = [self.scene('PERSP', 'ORTHO')] if scenes is None else scenes
        self.litnodes.project_has_goo_nodes = lambda: goo
        self.rp.rp_background = background
        return world

    def cameras(self, n=2):
        exporter = types.SimpleNamespace()
        outs = []
        for i in range(n):
            o = {'name': f'Cam{i}', 'ortho': [-5.0, 5.0, -5.0, 5.0], 'near_plane': 0.1, 'far_plane': 20.0}
            self.hooks.export_ortho_camera(exporter, types.SimpleNamespace(name=f'Cam{i}'), None, o)
            outs.append(o)
        return outs

    def world(self, outs=('vec3 normal',)):
        ctx = types.SimpleNamespace(vert=types.SimpleNamespace(outs=list(outs)), data=json.loads(json.dumps(self.WORLD_CONTEXT)))
        return self.hooks.world_contexts(types.SimpleNamespace(name='World'), ctx)

    def test_vertex_shader(self):
        self.assertEqual(self.ow.vertex_shader(['vec3 normal']),
                         '#version 450\nin vec2 pos;\nout vec3 normal;\nuniform vec3 cameraLook;\nvoid main() {\n'
                         '\tnormal = -cameraLook;\n\tgl_Position = vec4(pos, 1.0, 1.0);\n}\n')
        every = self.ow.vertex_shader(list(self.ow.OUTPUTS))
        for out, line in self.ow.OUTPUTS.items():
            self.assertIn(f'out {out};', every)
            self.assertIn(line, every)
        with self.assertRaises(ValueError):
            self.ow.vertex_shader(['vec3 normal', 'vec4 lightPosition'])

    def test_ortho_context(self):
        src = json.loads(json.dumps(self.WORLD_CONTEXT))
        ctx = self.ow.ortho_context(src)
        self.assertEqual(src, self.WORLD_CONTEXT, 'the world\'s own context is not changed')
        self.assertEqual((ctx['name'], ctx['vertex_shader'], ctx['fragment_shader']),
                         ('World_World_fz_ortho', 'World_World_fz_ortho.vert', 'World_World.frag'))
        self.assertEqual(ctx['vertex_elements'], [{'name': 'pos', 'data': 'float2'}])
        self.assertEqual((ctx['depth_write'], ctx['compare_mode'], ctx['cull_mode']), (False, 'less_equal', 'none'))
        self.assertEqual([c['link'] for c in ctx['constants']], ['_backgroundCol', '_envmapStrength', '_cameraLook'])
        self.assertEqual(ctx['texture_units'], self.WORLD_CONTEXT['texture_units'])

    def test_default_off(self):
        for goo in (True, False):
            self.project(False, goo)
            self.assertTrue(all('fz_ortho_world' not in o for o in self.cameras()))
            self.assertIsNone(self.world())
            self.project(None, goo)  # a project world from before the setting existed
            self.assertTrue(all('fz_ortho_world' not in o for o in self.cameras()))
            self.assertIsNone(self.world())
        self.assertEqual(self.log.infos, [])
        self.assertEqual(self.stubs['arm.assets'].khafile_defs, [])
        self.assertEqual(os.listdir(self.build), [])

    def test_goo_free_project_is_stock_and_says_so_once(self):
        wrd = self.project(True, goo=False)
        self.assertTrue(all('fz_ortho_world' not in o for o in self.cameras()))
        self.assertIsNone(self.world())
        self.assertEqual(len(self.log.infos), 1)
        self.assertIn('no Goo-node materials', self.log.infos[0])
        self.assertNotIn('Background is not World', self.log.infos[0])
        self.assertEqual((self.stubs['arm.assets'].khafile_defs, wrd.world_defs), ([], ''))

    def test_needs_the_world_background(self):
        self.project(True, goo=True, background='Clear')
        self.assertTrue(all('fz_ortho_world' not in o for o in self.cameras()))
        self.assertIsNone(self.world())
        self.assertEqual(len(self.log.infos), 1)
        self.assertIn("Background is not World", self.log.infos[0])
        self.assertNotIn('no Goo-node materials', self.log.infos[0])

    def test_goo_node_project_with_the_world_background(self):
        wrd = self.project(True, goo=True)
        outs = self.cameras()
        self.assertEqual([o.get('fz_ortho_world') for o in outs], [True, True])
        self.assertEqual(len(self.log.infos), 2)
        self.assertIn('orthographic camera "Cam0" draws the World background', self.log.infos[0])
        for _ in range(2):
            (ctx,) = self.world()
        self.assertEqual(ctx['name'], 'World_World_fz_ortho')
        path = os.path.join(self.build, 'compiled', 'Shaders', 'World_World_fz_ortho.vert.glsl')
        with open(path, encoding='utf-8') as f:
            self.assertEqual(f.read(), self.ow.vertex_shader(['vec3 normal']))
        self.assertEqual(set(self.stubs['arm.assets'].khafile_defs), {'rp_fuzion_ortho_world'})
        self.assertEqual(wrd.world_defs, '_FzOrthoWorld', 'the world define is added once')

    def test_no_orthographic_camera_no_world_pass(self):
        # Perspective cameras only (or the orthographic one in a scene Armory
        # does not export): the world exports as with the setting off
        for scenes in ([self.scene('PERSP')], [self.scene('PERSP'), self.scene('ORTHO', export=False)], []):
            wrd = self.project(True, goo=True, scenes=scenes)
            self.assertIsNone(self.world())
            self.assertEqual((self.stubs['arm.assets'].khafile_defs, wrd.world_defs), ([], ''))
        self.assertEqual(self.log.infos, [])

    def test_unknown_world_output_keeps_the_dome(self):
        self.project(True, goo=True)
        self.assertIsNone(self.world(('vec3 normal', 'vec4 lightPosition')))
        self.assertEqual(len(self.log.warnings), 1)
        self.assertIn('keep Armory\'s sky dome', self.log.warnings[0])
        self.assertEqual(self.stubs['arm.assets'].khafile_defs, [])

    def test_patch_0016(self):
        with open(os.path.join(REPO, 'sdk', 'patches', PATCH_0016), encoding='utf-8') as f:
            text = f.read()
        self.assertEqual(re.findall(r'^diff --git a/(\S+) b/', text, re.M),
                         ['armory/Sources/armory/renderpath/RenderPathDeferred.hx',
                          'armory/Sources/armory/renderpath/RenderPathForward.hx',
                          'armory/blender/arm/make_world.py', 'armory/blender/arm/material/node_meta.py'])
        removed = [ln[1:].strip() for ln in text.splitlines() if ln.startswith('-') and not ln.startswith('---')]
        self.assertEqual(removed, [
            "arm.utils.write_arm(os.path.join(full_path, shader_data_file), {'contexts': [shader_context.data]})",
            "shader_datas.append({'contexts': [shader_context.data], 'name': pass_name})",
            '#                       extract_ortho; never the viewport camera)'],
            'make_world writes the contexts list; the hook list gains world_contexts')
        for path in ('armory/Sources/armory/renderpath/RenderPathDeferred.hx',
                     'armory/Sources/armory/renderpath/RenderPathForward.hx'):
            section = patch_file_section(text, path)
            added = [ln[1:].strip() for ln in section.splitlines() if ln.startswith('+') and not ln.startswith('+++')]
            code = [ln for ln in added if not ln.startswith('//')]
            self.assertEqual(code, ['#if rp_fuzion_ortho_world', 'if (!fuzion.OrthoWorld.draw(path))', '#end'],
                             f'{path}: the stock dome call is kept, only guarded by the define')
            post = patch_post_image(section, 0)
            after = post.split('#end', 1)[1].strip().splitlines()[0]
            self.assertIn('drawSkydome', after, f'{path}: the guarded call is the sky dome')
        make_world = patch_post_image(patch_file_section(text, 'armory/blender/arm/make_world.py'), 0)
        self.assertIn("node_meta.call_extension_hook('world_contexts', world, shader_context, default=None) or []",
                      make_world)
        with open(os.path.join(REPO, 'engine', 'Sources', 'fuzion', 'OrthoWorld.hx'), encoding='utf-8') as f:
            hx = f.read()
        self.assertIn('camera.data.raw.ortho == null) return false', hx, 'perspective cameras keep the dome')
        self.assertIn('fz_ortho_world', hx)


@unittest.skipIf(np is None, 'numpy not installed')
class C20OpenView(unittest.TestCase):
    """check_c20_open on synthetic captures of the orthoenv scene (the
    camera data of a local export, fixtures/c20): the World pass (one cell
    colour along the forward axis) in the orthographic states and the stock
    dome in the perspective state pass; the negative controls fail."""

    _domes = {}

    def setUp(self):
        self.sdk = _c20_sdk()
        if not self.sdk:
            self.skipTest('needs FUZION_SDK (an SDK copy) for Iron\'s ConstData.hx')
        import references
        import run_tests
        self.refs, self.rt = references, run_tests
        with open(os.path.join(C20_FIXTURES, 'lit_s2r_orthoenv.report.json'), encoding='utf-8') as f:
            rep = json.load(f)
        self.s2r, self.c = rep['s2r'], rep['c18']
        self.states = list(self.s2r['states'])
        self.w, self.h = self.s2r['camera']['resolution']
        self.mesh = references.sky_dome_mesh_normals(self.sdk)
        self.tmp = tempfile.mkdtemp()
        # The dome per camera is the slow part (seconds per call); each check
        # run below asks for the same cameras, so it is worked out once
        raw = references.sky_dome_rays
        cache = C20OpenView._domes

        def cached(mesh, cam, width=512, height=512):
            key = json.dumps([cam, width, height], sort_keys=True, default=list)
            if key not in cache:
                cache[key] = raw(mesh, cam, width, height)
            return cache[key]
        references.sky_dome_rays = cached
        self.addCleanup(setattr, references, 'sky_dome_rays', raw)

    def cell8(self, i, j):
        wi = self.s2r['world_info']
        return np.rint(self.refs.srgb_encode(np.array(wi['cell_colours'][f'{i},{j}']) * wi.get('strength', 1.0)) * 255.0)

    def fill(self, state):
        cam = self.rt.c20_open_camera(self.s2r, self.c, state)
        i, j, _m = self.refs.env_cells(np.array(cam['forward']), self.s2r['world_info']['cells'])
        return np.broadcast_to(self.cell8(int(i), int(j)), (self.h, self.w, 3)).copy()

    def dome(self, state):
        cam = self.rt.c20_open_camera(self.s2r, self.c, state)
        depth, direction = self.refs.sky_dome_rays(self.mesh, cam, self.w, self.h)
        col, row, _m = self.refs.env_cells(direction, self.s2r['world_info']['cells'])
        cells = self.s2r['world_info']['cells']
        table = np.stack([np.stack([self.cell8(i, j) for j in range(cells[1])]) for i in range(cells[0])])
        drawn = np.isfinite(depth) & (depth >= cam['near']) & (depth <= cam['far'])
        return np.where(drawn[..., None], table[col, row], 0)

    def run_check(self, images):
        import parity_lib
        caps = {}
        for st, img in images.items():
            caps[st] = os.path.join(self.tmp, f'{len(os.listdir(self.tmp))}.{st}.png')
            parity_lib.write_png(caps[st], np.clip(img, 0, 255).astype(np.uint8))
        rep = {'s2r': self.s2r, 'c18': self.c, 'build_dir': self.tmp,
               'run': {'states': {'states': [{'name': st, 'capture': caps[st]} for st in self.states]}}}
        res = self.rt.Results()
        args = types.SimpleNamespace(run=True, goo_render=False, fuzion_sdk=self.sdk)
        with contextlib.redirect_stdout(io.StringIO()):  # the negative controls' FAIL lines are expected
            self.rt.check_c20_open(args, res, {'fuzion': {'lit_s2r_orthoenv_deferred': rep}}, self.tmp, {})
        return {c['id']: c for c in res.cases}['c20.lit_s2r_orthoenv_deferred.open_view']

    def good(self):
        return {st: (self.dome(st) if st == 'camera_perspective' else self.fill(st)) for st in self.states}

    def test_env_cells(self):
        # c20_direction(247.5, -67.5) as fuzion_baseline computes it: cell (5, 3), centred
        a, e = math.radians(247.5 - 180.0), math.radians(-67.5)
        d = np.array([math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), math.sin(e)])
        col, row, margin = self.refs.env_cells(d, (8, 4))
        self.assertEqual((int(col), int(row)), (5, 3))
        self.assertAlmostEqual(float(margin), 0.5, places=6)

    def test_the_world_pass_and_the_perspective_dome_pass(self):
        case = self.run_check(self.good())
        self.assertEqual(case['status'], 'pass', case['detail'])
        self.assertGreater(case['data']['camera_perspective']['judged_px'], 1000)

    def test_negative_controls(self):
        good = self.good()
        # (a) nothing drawn behind the orthographic camera (the setting not working)
        bad = dict(good, authored=np.zeros_like(good['authored']))
        self.assertEqual(self.run_check(bad)['status'], 'fail')
        # (b) the World pass drawn for the perspective camera (one colour, not the dome)
        bad = dict(good, camera_perspective=self.fill('camera_turned'))
        self.assertEqual(self.run_check(bad)['status'], 'fail')
        # (c) turning the camera keeps the authored colour (not the forward axis)
        bad = dict(good, camera_turned=good['authored'])
        case = self.run_check(bad)
        self.assertEqual(case['status'], 'fail')
        self.assertIn('camera_turned', case['detail'])
        # (d) one colour, two levels off the cell's (C20_FILL_TOL is 1)
        bad = dict(good, camera_moved=good['camera_moved'] + 2)
        self.assertEqual(self.run_check(bad)['status'], 'fail')


class C20Post(unittest.TestCase):
    """C20 with post-processing (run_tests.check_c20_post): a capture with
    Armory's Vignette must equal the scene's capture without it, with the
    vignette applied to every pixel, the World pass's included."""

    WORLD8 = (56, 63, 74)

    def setUp(self):
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest('numpy not installed')
        self.dir = tempfile.mkdtemp()

    def images(self):
        """A 160 x 120 base capture: the world colour with two drawn panels,
        one saturated in red."""
        import numpy as np
        base = np.empty((120, 160, 3), dtype=np.uint8)
        base[:] = self.WORLD8
        base[20:60, 30:90] = (200, 120, 40)
        base[70:110, 100:150] = (255, 180, 90)
        return base

    def write(self, name, img):
        import parity_lib
        path = os.path.join(self.dir, name + '.ppm')
        parity_lib.write_ppm(path, img)
        return path

    def vignetted(self, base, strength, background=True):
        import numpy as np
        import parity_lib
        import references
        import run_tests
        v = run_tests.c20_vignette(base.shape[1], base.shape[0], strength)[..., None]
        out = np.rint(references.srgb_encode(parity_lib.srgb_to_linear(base) * v) * 255.0).astype(np.uint8)
        if not background:  # post-processing skips the World pass's pixels
            world = (base == np.array(self.WORLD8, dtype=np.uint8)).all(axis=2)
            out[world] = base[world]
        return out

    def test_vignette_factor(self):
        import numpy as np
        import run_tests
        v = run_tests.c20_vignette(160, 120, 0.7)
        self.assertTrue(np.allclose(v, v[::-1, :]) and np.allclose(v, v[:, ::-1]))  # row order does not matter
        x, y = 0.5 / 160, 0.5 / 120
        self.assertAlmostEqual(v[0, 0], 0.3 + 0.7 * (16 * x * y * (1 - x) * (1 - y)) ** 0.2, places=12)
        self.assertGreater(v.max(), 0.999)
        self.assertLess(v.min(), 0.45)

    def test_vignetted_capture_passes(self):
        import run_tests
        base = self.images()
        ok, text, d = run_tests.c20_post_compare(self.write('base', base), self.write('post', self.vignetted(base, 0.7)),
                                                 0.7, self.WORLD8)
        self.assertTrue(ok, text)
        self.assertEqual(d['over_pct'], 0.0)
        self.assertGreater(d['background_changed_pct'], run_tests.C20_POST_CHANGED_MIN_PCT)
        self.assertGreater(d['unvignetted_over_pct'], run_tests.C20_POST_MAX_PCT)
        self.assertEqual(d['compared_px'], 160 * 120 - 40 * 50)  # the saturated panel left out

    def test_negative_controls(self):
        """Each must fail: no vignette; the vignette everywhere but on the
        World pass's pixels; the wrong strength; a capture two levels too
        dark everywhere."""
        import numpy as np
        import run_tests
        base = self.images()
        bpath = self.write('base', base)
        cases = {'unvignetted': base,
                 'background_skipped': self.vignetted(base, 0.7, background=False),
                 'strength_0.5': self.vignetted(base, 0.5),
                 'three_levels_off': np.clip(self.vignetted(base, 0.7).astype(int) - 3, 0, 255).astype(np.uint8)}
        for name, img in cases.items():
            ok, text, _d = run_tests.c20_post_compare(bpath, self.write(name, img), 0.7, self.WORLD8)
            self.assertFalse(ok, f'{name}: {text}')

    def test_check_reads_the_reports(self):
        """check_c20_post: the export check and the Krom comparison against
        the orthofill scene of the same renderer; a missing capture fails a
        run with Krom and is skipped without one."""
        import run_tests
        base = self.images()
        world = [0.04, 0.05, 0.07]

        def report(name, caps):
            return {'s2r': {'states': {'authored': {}}, 'world': world},
                    'c18': {'c20': {'post': {'effect': 'vignette', 'strength': 0.7}},
                            'c20_export': {'compositor': {'vignette_define': True, 'vignette_strength': 0.7,
                                                          'tone_standard': True}}},
                    'run': {'states': {'states': [{'name': 'authored', 'capture': caps}]}}}
        reports = {'fuzion': {
            'lit_s2r_orthofillpost_forward': report('post', self.write('post', self.vignetted(base, 0.7))),
            'lit_s2r_orthofill_forward': report('base', self.write('base', base))}}
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests.check_c20_post(types.SimpleNamespace(run=True), res, reports, self.dir)
        ids = {c['id']: c['status'] for c in res.cases}
        self.assertEqual(ids['c20.lit_s2r_orthofillpost_forward.vignette_exported'], 'pass')
        self.assertEqual(ids['parity.c20.lit_s2r_orthofillpost_forward.vignette_krom'], 'pass')
        reports['fuzion']['lit_s2r_orthofill_forward']['run'] = {}
        for run, want in ((True, 'fail'), (False, 'skip')):
            res = run_tests.Results()
            with contextlib.redirect_stdout(io.StringIO()):
                run_tests.check_c20_post(types.SimpleNamespace(run=run), res, reports, self.dir)
            ids = {c['id']: c['status'] for c in res.cases}
            self.assertEqual(ids['parity.c20.lit_s2r_orthofillpost_forward.vignette_krom'], want)


class PhaseLists(unittest.TestCase):
    """The suite's phase lists match the harness's (tools/baseline/fuzion_baseline.py)."""

    def test_s2r_phases_match_the_harness(self):
        import ast
        import run_tests
        with open(os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py'), encoding='utf-8') as f:
            tree = ast.parse(f.read())
        consts = {t.id: node.value for node in tree.body if isinstance(node, ast.Assign)
                  for t in node.targets if isinstance(t, ast.Name)}
        self.assertEqual(ast.literal_eval(consts['S2R_PHASE_LIGHTS']), run_tests.S2R_LIGHT_SETS)
        self.assertEqual(ast.literal_eval(consts['S2R_EXTRA_PHASES']), run_tests.S2R_EXTRA_PHASES)
        self.assertEqual(ast.literal_eval(consts['IDENTITY_LIGHTS']), run_tests.IDENTITY_LIGHTS)
        self.assertEqual(len(set(run_tests.ALL_PHASES)), len(run_tests.ALL_PHASES))
        self.assertTrue(set(run_tests.STOCK_EXPORT_ONLY_PHASES) <= set(run_tests.ALL_PHASES))
        # C20 frame-time scenes (perf_world_*): the same views in both
        self.assertEqual(ast.literal_eval(consts['PERF_WORLD_VIEWS']), run_tests.PERF_WORLD_VIEWS)
        self.assertTrue(set(run_tests.PERF_WORLD_PHASES) <= set(run_tests.LIT_NODE_PHASES)
                        & set(run_tests.STOCK_EXPORT_ONLY_PHASES) & set(run_tests.ALL_PHASES))
        self.assertEqual(len(run_tests.PERF_WORLD_PHASES), 12)
        # C20 with post-processing and with shadows (patch 0016)
        self.assertEqual(run_tests.C20_POST_PHASES, ('lit_s2r_orthofillpost_forward', 'lit_s2r_orthofillpost_deferred'))
        self.assertEqual(run_tests.C20_SHADOW_PHASES,
                         ('lit_s2r_orthofillshadow_forward', 'lit_s2r_orthofillshadow_deferred'))
        self.assertTrue(set(run_tests.C20_POST_PHASES) <= set(run_tests.C20_ALL_PHASES))
        self.assertFalse(set(run_tests.C20_SHADOW_PHASES) & set(run_tests.C20_ALL_PHASES))
        self.assertEqual(ast.literal_eval(consts['C20_SHADOW_SCENES']), {'orthofillshadow': 'orthoshadow'})

    def test_lit_node_types_match_the_extension(self):
        import ast
        import run_tests
        with open(os.path.join(REPO, 'engine', 'fuzion_armory', 'litnodes.py'), encoding='utf-8') as f:
            tree = ast.parse(f.read())
        value = next(node.value for node in tree.body if isinstance(node, ast.Assign)
                     and any(isinstance(t, ast.Name) and t.id == 'LIT_NODE_TYPES' for t in node.targets))
        self.assertEqual(ast.literal_eval(value.args[0]), set(run_tests.LIT_NODE_TYPES))

    def test_lit_coverage_materials(self):
        import run_tests
        rep = {'node_types': {
            'ShaderNodeShaderToRGB': {'status': 'unsupported', 'node_type': 'SHADERTORGB', 'material': 'cov_ShaderNodeShaderToRGB'},
            'ShaderNodeBsdfDiffuse': {'status': 'accepted', 'node_type': 'BSDF_DIFFUSE', 'material': 'cov_ShaderNodeBsdfDiffuse'}}}
        self.assertEqual(run_tests.lit_coverage_materials(rep), ['cov_ShaderNodeShaderToRGB'])
        self.assertEqual(run_tests.lit_coverage_materials({}), [])



class _Shader(_Frag):
    """A fragment or vertex shader as the forward-lighting generator sees it."""

    def __init__(self):
        super().__init__()
        self.attribs = []

    def write_attrib(self, line):
        self.attribs.append(line)

    def add_out(self, decl):
        self.lines.append('out ' + decl)

    def contains(self, s):
        return any(s in x for x in self.attribs + self.lines)


class _Context:
    def __init__(self, skinned):
        self.vert, self.frag, self.tese = _Shader(), _Shader(), None
        self.skinned = skinned

    def is_elem(self, name):
        return name == 'bone' and self.skinned


class ForwardLighting(unittest.TestCase):
    """fuzion_armory.lighting.write_forward_lighting: the view vector and the
    shading normal of lit-node materials (Fuzion C15, rig parity)."""

    @classmethod
    def setUpClass(cls):
        cls.ext, cls.stubs = import_extension()
        cls.lighting = importlib.import_module('fuzion_armory.lighting')

    def generate(self, skinned=False, two_sided=False, domains=('FACE',), back_faces=None):
        """back_faces: what the SDK's make_mesh.draws_back_faces answers (patch
        0013, D15); None: an SDK without it (Armory's Two-Sided decides)."""
        stubs = self.stubs
        mm = stubs['arm.material.make_mesh']
        if back_faces is None:
            if hasattr(mm, 'draws_back_faces'):
                del mm.draws_back_faces
        else:
            mm.draws_back_faces = lambda: back_faces
        users = [types.SimpleNamespace(name=f'Body{i}', domain=d) for i, d in enumerate(domains)]
        mat = type('Material', (), {'name': 'Mat', 'arm_two_sided': two_sided, 'use_backface_culling': False})()
        ms = stubs['arm.material.mat_state']
        ms.material, ms.mat_users = mat, {mat: users}
        ms.emission_type = ms.EmissionType.NO_EMISSION
        stubs['arm.utils'].export_bone_data = lambda o: skinned
        bpy = sys.modules['bpy']
        bpy.context = types.SimpleNamespace(evaluated_depsgraph_get=lambda: None)
        for o in users:
            o.evaluated_get = (lambda o: (lambda dg: types.SimpleNamespace(data=types.SimpleNamespace(normals_domain=o.domain))))(o)
        con = _Context(skinned)
        self.lighting.write_forward_lighting(con, False)
        return con

    def test_view_vector_per_fragment(self):
        con = self.generate()
        self.assertFalse(con.vert.contains('eyeDir'), 'no eyeDir = eye - wposition before wposition exists (C15)')
        self.assertIn('vec3 vVec = fzProj[3][3] == 0.0 ? normalize(eye - wposition) : -fzEyeLook;', con.frag.attribs)
        self.assertIn('mat4 fzProj', con.frag.uniforms)
        self.assertIn('vec3 fzEyeLook', con.frag.uniforms)
        # vVec comes before dotNV, which reads it
        self.assertLess(con.frag.attribs.index(next(a for a in con.frag.attribs if a.startswith('vec3 vVec'))),
                        con.frag.attribs.index('float dotNV = max(dot(n, vVec), 0.0);'))

    def test_flat_skinned_material_uses_deformed_face_normals(self):
        con = self.generate(skinned=True)
        self.assertIn('n = normalize(cross(dFdx(wposition), dFdy(wposition)));', con.frag.attribs)
        self.assertIn('if (dot(n, vVec) < 0.0) n = -n;', con.frag.attribs)
        for case in ({'skinned': False}, {'skinned': True, 'domains': ('FACE', 'POINT')},
                     {'skinned': True, 'domains': ('CORNER',)}):
            con = self.generate(**case)
            self.assertFalse(con.frag.contains('dFdx(wposition)'), case)

    def test_two_sided_normal_flipped_before_the_graph(self):
        con = self.generate(two_sided=True)
        # before the node graph (attribute), and Armory's later flip undone
        self.assertIn('if (!gl_FrontFacing) n = -n;', con.frag.attribs)
        self.assertIn('if (!gl_FrontFacing) n = -n;', con.frag.lines)
        con = self.generate()
        self.assertFalse(con.frag.contains('gl_FrontFacing'))
        # face normals already face the viewer: only the undo line
        con = self.generate(skinned=True, two_sided=True)
        self.assertNotIn('if (!gl_FrontFacing) n = -n;', con.frag.attribs)
        self.assertIn('if (!gl_FrontFacing) n = -n;', con.frag.lines)

    def test_d15_back_faces_follow_the_sdk(self):
        """With patch 0013 the SDK decides (Goo's Backface Culling for lit-node
        materials), not Armory's Two-Sided: Backface Culling off, Two-Sided
        off still flips before the graph; Backface Culling on, Two-Sided on
        does not."""
        con = self.generate(two_sided=False, back_faces=True)
        self.assertIn('if (!gl_FrontFacing) n = -n;', con.frag.attribs)
        self.assertIn('if (!gl_FrontFacing) n = -n;', con.frag.lines)
        con = self.generate(two_sided=True, back_faces=False)
        self.assertFalse(con.frag.contains('gl_FrontFacing'))
        self.generate(back_faces=None)  # leave the stub as the other tests expect


class GlslChecks(unittest.TestCase):
    """tools/baseline/glsl_checks.py: outputs read before they are written."""

    def test_stock_eye_dir_order_is_found(self):
        from glsl_checks import outputs_read_before_written
        stock = ('out vec3 wnormal;\nout vec3 eyeDir;\nout vec3 wposition;\nvoid main() {\n'
                 '\tvec4 spos = vec4(pos.xyz, 1.0);\n\twnormal = normalize(N * vec3(nor.xy, pos.w));\n'
                 '\tgl_Position = WVP * spos;\n\teyeDir = eye - wposition;\n\twposition = vec4(W * spos).xyz;\n}\n')
        self.assertEqual(outputs_read_before_written(stock), ['wposition'])
        fixed = stock.replace('\teyeDir = eye - wposition;\n\twposition = vec4(W * spos).xyz;\n',
                              '\twposition = vec4(W * spos).xyz;\n\teyeDir = eye - wposition;\n')
        self.assertEqual(outputs_read_before_written(fixed), [])
        self.assertEqual(outputs_read_before_written('void main() {}'), [])


class LightUniformCheck(unittest.TestCase):
    """fuzion_baseline.evaluate_light_uniforms: the uploaded light uniforms
    hold every point/spot light of each state (Fuzion C14)."""

    @classmethod
    def setUpClass(cls):
        import ast
        with open(os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py'), encoding='utf-8') as f:
            src = f.read()
        fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'evaluate_light_uniforms')
        cls.src = ast.get_source_segment(src, fn)

    def run_check(self, states, snaps):
        steps = []
        g = {'os': os, 'REPORT': {'s2r': {'states': states}}, 'step': lambda n, ok, d: steps.append((ok, d))}
        exec(self.src, g)
        g['evaluate_light_uniforms']('headless: ', {'uniform_snapshots': [
            {'file': f'/x/capture.ppm.{name}.ppm', 'uniforms': u} for name, u in snaps.items()]})
        return steps[0]

    @staticmethod
    def light(name, pos, col=(1.0, 1.0, 1.0), energy=40.0, kind='POINT'):
        return {'name': name, 'kind': kind, 'position': list(pos), 'color': list(col), 'energy': energy}

    @staticmethod
    def clustered(lights, scale=0.01):
        arr = []
        for l in lights:
            arr += list(l['position']) + [0.0] + [c * l['energy'] * scale for c in l['color']] + [0.0] * 5
        return {'fzLightCount': [len(lights)], 'lightsArray': arr + [0.0] * 12}

    def test_c14_signature_fails(self):
        a, b = self.light('Point', (0.7, -0.5, 1.4)), self.light('Point2', (-0.8, 0.6, 0.9))
        moved = dict(a, position=[-0.2, -0.8, 1.1])
        states = {'authored': [a, b], 'point_moved': [moved, b]}
        ok, detail = self.run_check(states, {'authored': self.clustered([a, b]), 'point_moved': self.clustered([moved, b])})
        self.assertTrue(ok, detail)
        culled = {'fzLightCount': [0], 'lightsArray': [0.0] * 36}
        ok, detail = self.run_check(states, {'authored': culled, 'point_moved': culled})
        self.assertFalse(ok)
        self.assertIn('0 point/spot lights uploaded, the state has 2', detail)
        # a moved light that never reached the shader
        ok, detail = self.run_check(states, {'authored': self.clustered([a, b]), 'point_moved': self.clustered([a, b])})
        self.assertFalse(ok)
        self.assertIn('point_moved: Point not uploaded', detail)

    def test_recolour_and_single_light_mode(self):
        a = self.light('Point', (0.7, -0.5, 1.4))
        red = dict(a, color=[1.0, 0.3, 0.2], energy=80.0)
        single = lambda l: {'pointPos': list(l['position']), 'pointCol': [c * l['energy'] * 0.01 for c in l['color']]}
        states = {'authored': [a], 'recoloured': [red]}
        ok, detail = self.run_check(states, {'authored': single(a), 'recoloured': single(red)})
        self.assertTrue(ok, detail)
        ok, detail = self.run_check(states, {'authored': single(a), 'recoloured': single(a)})
        self.assertFalse(ok)
        self.assertIn('recoloured: Point colour', detail)
        sun = self.light('Sun', (0, 0, 0), kind='SUN', energy=2.0)
        ok, detail = self.run_check({'authored': [sun]}, {'authored': {'sunDir': [0, 0, 1]}})
        self.assertTrue(ok, detail)


class C20WindowsRound2(unittest.TestCase):
    """The C20 Windows run (patch 0016, 2026-12-14): the harness fixes it
    needed. H7 (the environment image fixture), C23 (stock: Film > Transparent
    with Radiance names a radiance map never written), compiled.inc read with
    CRLF line ends, the C20 open views' declared expectations (a uniform
    authored frame, camera_moved the same image, a Sky or Environment world
    in Goo), and the radiance-map evidence (HDR mips decoded; D21 option a)."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='fuzion-unit-')

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    # --- H7: rgbe -------------------------------------------------------
    @staticmethod
    def cell(i, j):  # fuzion_baseline.c20_env_colour (bpy-free copy, pinned here)
        return (0.0625 + 0.09375 * i, 0.0625 + 0.1875 * j, 0.0625 + 0.0625 * ((i * 3 + j * 5) % 8))

    def test_rgbe_cells_round_trip_exactly(self):
        import rgbe
        rows = [[self.cell(x // 32, y // 32) for x in range(256)] for y in range(128)]
        path = os.path.join(self.tmp, 'env.hdr')
        rgbe.write_hdr(path, rows)
        with open(path, 'rb') as f:
            data = f.read()
        self.assertTrue(data.startswith(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y 128 +X 256\n'))
        self.assertEqual(data[len(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y 128 +X 256\n'):][:4], b'\x02\x02\x01\x00',
                         'new-style run-length scanlines, as Blender and stb_image write them')
        self.assertLess(len(data), 128 * 256 * 4 // 4, 'runs of a flat cell compress')
        w, h, back = rgbe.read_hdr(path)
        self.assertEqual((w, h), (256, 128))
        self.assertEqual(back, rows, 'every value on the 1/64 grid decodes exactly')
        # the H7 cell: (5, 3) is linear (0.53125, 0.625, 0.4375), not its sRGB encoding
        self.assertEqual(back[3 * 32 + 16][5 * 32 + 16], (0.53125, 0.625, 0.4375))

    def test_rgbe_decode_rule_and_odd_widths(self):
        import rgbe
        # stb_image / OpenImageIO: mantissa * 2^(e - 136), no half-step offset
        self.assertEqual(rgbe.decode(bytes((136, 160, 112, 128))), (0.53125, 0.625, 0.4375))
        self.assertEqual(rgbe.decode(bytes((0, 0, 0, 0))), (0.0, 0.0, 0.0))
        self.assertEqual(rgbe.encode(0.53125, 0.625, 0.4375), bytes((136, 160, 112, 128)))
        # flat scanlines for widths outside 8..32767, literal and run blocks inside
        for width in (5, 300):
            rows = [[((x % 7) / 64 + 1 / 16, (x // 40) / 64 + 1 / 16, 0.25) for x in range(width)] for _ in range(3)]
            path = os.path.join(self.tmp, f'w{width}.hdr')
            rgbe.write_hdr(path, rows)
            self.assertEqual(rgbe.read_hdr(path)[2], rows, width)
        with open(os.path.join(self.tmp, 'bad.hdr'), 'wb') as f:
            f.write(b'P6\n1 1\n255\n\x00\x00\x00')
        with self.assertRaises(ValueError):
            rgbe.read_hdr(os.path.join(self.tmp, 'bad.hdr'))

    @unittest.skipIf(np is None, 'numpy not installed')
    def test_h7_explains_the_windows_colours(self):
        # Windows, orthoenv: observed [225, 232, 217] and [143, 193, 210]
        # where the cells along the forward axis are [193, 207, 177] and
        # [71, 137, 165]: the file held sRGB-encoded values, encoded again
        import references
        enc = lambda c: np.rint(references.srgb_encode(np.array(c)) * 255).astype(int).tolist()
        cells = {tuple(enc(self.cell(i, j))): self.cell(i, j) for i in range(8) for j in range(4)}
        for expected, observed in (((193, 207, 177), [225, 232, 217]), ((71, 137, 165), [143, 193, 210])):
            linear = cells[expected]
            twice = enc(references.srgb_encode(np.array(linear)))
            self.assertLessEqual(max(abs(a - b) for a, b in zip(twice, observed)), 1, (expected, twice, observed))

    def test_env_fixture_check(self):
        import run_tests
        good = {'path': 'p/build/debug/krom/c20_env.hdr', 'compiled_copy': True, 'cells_checked': 32,
                'krom_mismatch': [], 'blender_mismatch': []}
        ok, text = run_tests.c20_env_fixture_problems(good)
        self.assertTrue(ok, text)
        self.assertIn('all 32 cells', text)
        for name, change in (('Krom decode', {'krom_mismatch': [{'cell': [5, 3], 'want': [0.53125, 0.625, 0.4375],
                                                                 'got': [[0.7539, 0.8086, 0.6914]]}]}),
                             ('Blender read', {'blender_mismatch': [{'cell': [0, 0], 'want': [0.0625] * 3,
                                                                     'got': [0.28] * 3}]}),
                             ('unreadable', {'error': 'not a Radiance HDR file'}),
                             ('nothing checked', {'cells_checked': 0})):
            ok, text = run_tests.c20_env_fixture_problems(dict(good, **change))
            self.assertFalse(ok, name)

    # --- uniform frames and same-image states ----------------------------
    def test_frame_captured_verdict(self):
        import krom_runner
        rb_ok = {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}
        uniform = {'uniform': True, 'readback_test': rb_ok}
        self.assertEqual(krom_runner.frame_captured_verdict(True, {'uniform': False}, False), (True, None))
        self.assertEqual(krom_runner.frame_captured_verdict(False, None, True), (False, None))
        self.assertEqual(krom_runner.frame_captured_verdict(True, uniform, False), (False, None),
                         'a uniform frame fails unless the scene declares one')
        ok, note = krom_runner.frame_captured_verdict(True, uniform, True)
        self.assertTrue(ok)
        self.assertIn('read-back self-test returned its colour', note)
        for bad in ({'expected_rgba': [32, 96, 160, 255], 'got': [0, 0, 0, 0]}, {}, None):
            ok, note = krom_runner.frame_captured_verdict(True, {'uniform': True, 'readback_test': bad}, True)
            self.assertFalse(ok, bad)
            self.assertIn('cannot be trusted', note)

    def test_state_image_verdict(self):
        import krom_runner
        self.assertFalse(krom_runner.state_image_verdict(0.0)[0])
        self.assertTrue(krom_runner.state_image_verdict(12.5)[0])
        ok, text = krom_runner.state_image_verdict(0.0, 'same_as_authored')
        self.assertTrue(ok, text)
        self.assertFalse(krom_runner.state_image_verdict(0.1, 'same_as_authored')[0])
        self.assertFalse(krom_runner.state_image_verdict(40.0, 'same_as_authored')[0],
                         'a declared same-image state still fails when the image changes')
        with self.assertRaises(ValueError):
            krom_runner.state_image_verdict(1.0, 'brighter')
        # A scene's own reason (infogroups: a light no Shader Info node sees)
        unseen = {'expect': 'same_as_authored', 'why': 'GrpLost shares no light group'}
        ok, text = krom_runner.state_image_verdict(0.0, unseen)
        self.assertTrue(ok, text)
        self.assertIn('GrpLost shares no light group', text)
        self.assertNotIn('viewing direction', text)
        ok, text = krom_runner.state_image_verdict(6.9, unseen)
        self.assertFalse(ok, 'a light no node sees must not change the image')
        self.assertIn('GrpLost shares no light group', text)
        with self.assertRaises(ValueError):
            krom_runner.state_image_verdict(1.0, {'expect': 'brighter'})

    # --- compiled.inc with CRLF (the 22 Windows identity failures) -------
    def test_compiled_inc_crlf(self):
        import run_tests
        rel = 'build/compiled/Shaders/compiled.inc'
        st, fz = os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion')
        stock = '#define _Sun\nconst int maxLights = 4;\nconst int maxLightsCluster = 4;\n'
        fuzion = stock.replace('#define _Sun\n', '#define _Sun\n#define _CToneStandard\n#define _FzOrthoWorld\n')
        for eol in ('\n', '\r\n'):
            for side, text in (('stock', stock), ('fuzion', fuzion)):
                path = os.path.join(self.tmp, side, rel)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'w', encoding='utf-8', newline='') as f:
                    f.write(text.replace('\n', eol))
            what = run_tests.c9_only(st, fz, rel, define_allowed=True, c20_allowed=True)
            self.assertIsNotNone(what, repr(eol))
            self.assertIn('_FzOrthoWorld added', what)
            self.assertIsNone(run_tests.c9_only(st, fz, rel, define_allowed=True), 'the setting off: not allowed')
        with open(os.path.join(fz, rel), 'w', encoding='utf-8', newline='') as f:
            f.write(fuzion.replace('\n', '\r\n') + '#define _Extra\r\n')
        self.assertIsNone(run_tests.c9_only(st, fz, rel, define_allowed=True, c20_allowed=True))

    # --- C23 --------------------------------------------------------------
    @staticmethod
    def c23_report(missing, radiance='S2R_World_radiance.hdr', exists=False, **rec):
        exported = {'world': 'S2R_World', 'probe_irradiance': 'S2R_World_irradiance', 'probe_radiance': radiance,
                    'radiance_mipmaps': 9, 'irradiance_exists': True, 'radiance_exists': exists,
                    'world_shader_background_colour': True, 'rad_define': False, 'irr_define': True}
        exported.update(rec.pop('exported', {}))
        return {'export_references': {'checked': 40, 'missing': missing},
                'c23': dict({'film_transparent': True, 'workaround': False, 'irradiance': True,
                             'radiance': radiance is not None, 'exported': exported}, **rec)}

    def test_c23_missing_only(self):
        import run_tests
        one = ['compiled\\Assets\\Identity.json: compiled\\Assets\\envmaps\\S2R_World_radiance.hdr']
        self.assertIn('stock defect C23', run_tests.c23_missing_only(self.c23_report(one)))
        for name, rep in (('another file missing', self.c23_report(
                              ['compiled/Assets/Identity.json: compiled/Assets/mesh_X.arm'])),
                          ('two missing', self.c23_report(one + ['compiled/Assets/Identity.json: x.arm'])),
                          ('the radiance map exists', self.c23_report(one, exists=True)),
                          ('no radiance named', self.c23_report(one, radiance=None))):
            self.assertIsNone(run_tests.c23_missing_only(rep), name)

    def test_check_c23(self):
        import run_tests
        one = ['compiled/Assets/Identity.json: compiled/Assets/envmaps/S2R_World_radiance.hdr']

        def run(reports):
            res = run_tests.Results()
            with contextlib.redirect_stdout(io.StringIO()):
                run_tests.check_c23(res, reports)
            return {c['id']: c['status'] for c in res.cases}
        ph, wk = 'identity_transparent_forward', 'lit_s2r_orthofilltransparent_forward'
        workaround = self.c23_report([], radiance=None, workaround=True)
        workaround['c23']['radiance'] = False
        got = run({'fuzion': {ph: self.c23_report(one), wk: workaround}, 'stock': {ph: self.c23_report(one)}})
        self.assertEqual(got, {f'c23.fuzion.{ph}.as_documented': 'pass', f'c23.stock.{ph}.as_documented': 'pass',
                               f'c23.fuzion.{wk}.workaround': 'pass'})
        off = self.c23_report([], radiance=None)
        off['c23']['radiance'] = False
        self.assertEqual(run({'fuzion': {ph: off}})[f'c23.fuzion.{ph}.as_documented'], 'skip')
        for name, rep in (('fixed: the map exists', self.c23_report([], exists=True)),
                          ('_Rad defined', self.c23_report(one, exported={'rad_define': True})),
                          ('not the _EnvCol path', self.c23_report(one, exported={'world_shader_background_colour': False}))):
            self.assertEqual(run({'fuzion': {ph: rep}})[f'c23.fuzion.{ph}.as_documented'], 'fail', name)
        bad = self.c23_report(one, workaround=True)
        self.assertEqual(run({'fuzion': {wk: bad}})[f'c23.fuzion.{wk}.workaround'], 'fail')

    # --- Goo world declared by the C20 open views -------------------------
    def test_goo_declared_world(self):
        import run_tests
        base = {'settings': [], 'settings_missing': []}
        env = {'uniform': False, 'color_from': 'ShaderNodeTexEnvironment', 'strength_linked': False,
               'detail': 'Background Color from ShaderNodeTexEnvironment'}
        self.assertEqual(run_tests.goo_settings_problems(dict(base, world={'uniform': True})), [])
        self.assertTrue(run_tests.goo_settings_problems(dict(base, world=env)), 'undeclared: still a failure')
        self.assertEqual(run_tests.goo_settings_problems(dict(base, world=env), 'env'), [])
        self.assertTrue(run_tests.goo_settings_problems(dict(base, world=env), 'sky'), 'declared sky, found env')
        self.assertTrue(run_tests.goo_settings_problems(dict(base, world=dict(env, strength_linked=True)), 'env'))
        self.assertTrue(run_tests.goo_settings_problems(dict(base, world=dict(env, color_from='ShaderNodeTexImage')),
                                                        'env'))
        self.assertTrue(run_tests.goo_settings_problems(dict(base, world=env), 'plain'), 'only sky and env')
        sky = dict(env, color_from='ShaderNodeTexSky')
        self.assertEqual(run_tests.goo_settings_problems(dict(base, world=sky), 'sky'), [])

    # --- radiance-map evidence (D21) ---------------------------------------
    @unittest.skipIf(np is None, 'numpy not installed')
    def test_hdr_radiance_mips_are_never_explained(self):
        import envmap_compare
        import rgbe
        rel = 'build_fuzion_baseline/compiled/Assets/envmaps/c20_env_radiance_0.hdr'
        rows = [[self.cell(x // 32, y // 32) for x in range(256)] for y in range(128)]
        jit = [list(r) for r in rows]
        for y in range(40, 60):
            for x in range(64, 96):
                r, g, b = jit[y][x]
                jit[y][x] = (r, g + 1 / 256, b)
        hashes = {}
        for side, data in (('stock', rows), ('fuzion', jit)):
            path = os.path.join(self.tmp, side, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            rgbe.write_hdr(path, data)
            with open(path, 'rb') as f:
                hashes[side] = {rel: hashlib.sha256(f.read()).hexdigest()}
        self.assertIsNotNone(envmap_compare.RADIANCE_HDR_MIP.search(rel))
        self.assertIsNone(envmap_compare.RADIANCE_MIP.search(rel))
        r = envmap_compare.explain_radiance_difference(os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'),
                                                       rel, hashes['stock'], hashes['fuzion'], (True, 'same'))
        self.assertFalse(r['explained'])
        self.assertEqual((r['format'], r['mip'], r['pixels_differing'], r['bbox']), ('hdr', 0, 640, [64, 40, 95, 59]))
        self.assertTrue(any('no allowance' in x for x in r['reasons']))

    @unittest.skipIf(np is None, 'numpy not installed')
    def test_opencl_off_requires_byte_identity(self):
        import envmap_compare
        fix = os.path.join(HERE, 'fixtures', 'envmap_m1_retest')
        rel = 'build_fuzion_baseline/compiled/Assets/envmaps/env_World_radiance_0.jpg'
        d = 'build_fuzion_baseline/compiled/Assets/envmaps/'
        hashes = {}
        for side, name in (('stock', 'gameplay_forward-stock'), ('fuzion', 'gameplay_forward-fuzion')):
            files = {d + 'env_World_radiance.jpg': b'input', d + 'env_World_irradiance.json': b'{}'}
            with open(os.path.join(fix, name + '.env_World_radiance_0.jpg'), 'rb') as f:
                files[rel] = f.read()
            hashes[side] = {}
            for k, v in files.items():
                path = os.path.join(self.tmp, side, k)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'wb') as f:
                    f.write(v)
                hashes[side][k] = hashlib.sha256(v).hexdigest()
        args = (os.path.join(self.tmp, 'stock'), os.path.join(self.tmp, 'fuzion'), rel, hashes['stock'],
                hashes['fuzion'], (True, 'same'))
        self.assertTrue(envmap_compare.explain_radiance_difference(*args)['explained'], 'Armory default: jitter')
        r = envmap_compare.explain_radiance_difference(*args, opencl_off=True)
        self.assertFalse(r['explained'])
        self.assertIn('without OpenCL', r['reasons'][0])
        # through run_tests: only when both reports ran cmft without OpenCL
        import run_tests
        rep = {side: {'output_hashes': hashes[side], 'build_dir': os.path.join(self.tmp, side, 'build_fuzion_baseline')}
               for side in ('stock', 'fuzion')}
        for a_ocl, b_ocl, explained in ((None, None, True), (False, True, True), (False, False, False)):
            a = dict(rep['stock'], cmft_opencl=a_ocl) if a_ocl is not None else rep['stock']
            b = dict(rep['fuzion'], cmft_opencl=b_ocl) if b_ocl is not None else rep['fuzion']
            _meta, cmft, rejected = run_tests.explain_envmaps(a, b, [rel], (True, 'same'))
            self.assertEqual(rel in cmft, explained, (a_ocl, b_ocl))
            self.assertEqual(rel in rejected, not explained, (a_ocl, b_ocl))
        # D21 approved: with --cmft-opencl-off the run requires identity even
        # where a report recorded OpenCL on or no mode at all
        for a_ocl, b_ocl in ((None, None), (False, True), (True, True)):
            a = dict(rep['stock'], cmft_opencl=a_ocl) if a_ocl is not None else rep['stock']
            b = dict(rep['fuzion'], cmft_opencl=b_ocl) if b_ocl is not None else rep['fuzion']
            _meta, cmft, rejected = run_tests.explain_envmaps(a, b, [rel], (True, 'same'), require_identity=True)
            self.assertEqual((rel in cmft, rel in rejected), (False, True), (a_ocl, b_ocl))


class D21CmftMode(unittest.TestCase):
    """D21 (approved 2026-12-14): with --cmft-opencl-off every export must
    record cmft without OpenCL, and every radiance map compared between two
    exports must be byte-identical; without it both are INFO only."""

    D = 'build_fuzion_baseline/compiled/Assets/envmaps/'

    def report(self, opencl, maps):
        hashes = {'build_fuzion_baseline/compiled/Assets/Scene.arm': 'scene'}
        hashes.update({self.D + k: v for k, v in maps.items()})
        r = {'output_hashes': hashes}
        if opencl is not None:
            r['cmft_opencl'] = opencl
        return r

    def run_check(self, reports, opencl_off):
        import run_tests
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests.check_cmft_mode(res, reports, opencl_off)
        return {c['id']: (c['status'], c['detail']) for c in res.cases}

    def maps(self, mip0='a'):
        return {'env_World_radiance.jpg': 'in', 'env_World_radiance_0.jpg': mip0, 'env_World_radiance_1.jpg': 'b',
                'c20_env_radiance_0.hdr': 'h', 'env_World.jpg': 'not a radiance map', 'env_World_irradiance.json': 'i'}

    def test_mode_recorded_in_every_export(self):
        same = {'stock': {'p': self.report(False, self.maps())}, 'fuzion': {'p': self.report(False, self.maps())},
                'previous': {'p': self.report(False, self.maps())}}
        got = self.run_check(same, True)
        self.assertEqual(got['sdk.cmft_mode'][0], 'pass')
        self.assertIn('all 3 exports', got['sdk.cmft_mode'][1])
        for bad in (True, None):
            reports = {'stock': {'p': self.report(False, self.maps())}, 'fuzion': {'p': self.report(bad, self.maps())}}
            self.assertEqual(self.run_check(reports, True)['sdk.cmft_mode'][0], 'fail', bad)
        self.assertEqual(self.run_check({}, True)['sdk.cmft_mode'][0], 'fail', 'no exports at all')
        self.assertEqual(self.run_check(same, False)['sdk.cmft_mode'][0], 'info')

    def test_radiance_maps_reproducible(self):
        cid = 'regression.radiance_maps_reproducible'
        same = {'stock': {'p': self.report(False, self.maps())}, 'fuzion': {'p': self.report(False, self.maps())},
                'previous': {'p': self.report(False, self.maps())}}
        status, detail = self.run_check(same, True)[cid]
        # 4 radiance maps (base, two JPEG mips, one HDR mip) in 2 pairs; the
        # env map and the irradiance are not radiance maps
        self.assertEqual(status, 'pass')
        self.assertTrue(detail.startswith('8 of 8 radiance maps byte-identical in 2 compared export pairs'), detail)
        diff = {'stock': {'p': self.report(False, self.maps())}, 'fuzion': {'p': self.report(False, self.maps('x'))}}
        status, detail = self.run_check(diff, True)[cid]
        self.assertEqual(status, 'fail')
        self.assertIn('stock/p: env_World_radiance_0.jpg', detail)
        self.assertEqual(self.run_check(diff, False)[cid][0], 'info', 'Armory default: evidence only')
        none = {'stock': {'p': self.report(False, {})}, 'fuzion': {'p': self.report(False, {})}}
        self.assertEqual(self.run_check(none, True)[cid][0], 'skip')


class ShaderInfoParser(unittest.TestCase):
    """fuzion_armory.nodes.shader_info: one light loop per node, Ambient
    Lighting on its own, constants outside lit contexts (gate 2a), the
    light-group variant only for a node whose groups leave a light out (gate
    2b, D26), and the remaining D25 fallbacks (Self Shadows, Shadow ID) with a
    warning naming the material and the node; no light-group fallback (D28)."""

    def setUp(self):
        _, self.stubs = import_extension()
        if 'bpy' not in self.stubs:
            self.skipTest('the real bpy module is loaded; this test uses the stand-in')
        self.mod = importlib.import_module('fuzion_armory.nodes.shader_info')
        self.mod._warned.clear()
        self.groups = self.mod.groups
        self.bpy = self.stubs['bpy']
        self.bpy.data.objects = []
        self.added, self.libs = [], []
        self.mod.lighting.add_shader_info = lambda frag, grouped=False: self.added.append((frag, grouped))
        # The export's lights (groups.current): none unless a test sets them
        self.lights = {}
        self._current = self.groups.current
        self.groups.current = self.current
        self.mod.lighting.add_library = self.libs.append
        self.stubs['arm.material.cycles'].parse_vector_input = lambda inp: f'linked_{inp.name}'
        self.stubs['arm.material.cycles'].node_name = lambda name: name.replace(' ', '_')
        self.warnings = self.stubs['arm.log'].warnings
        self.infos = self.stubs['arm.log'].infos
        del self.warnings[:], self.infos[:]
        self.ms = self.stubs['arm.material.mat_state']
        self.ms.material = types.SimpleNamespace(name='Mat', light_group_bits=(0, 0, 0, 1),
                                                 light_group_shadow_bits=(0, 0, 0, 1), check_shadow_id=False)
        self.frag = types.SimpleNamespace(lines=[])
        self.frag.write = self.frag.lines.append
        self.state = types.SimpleNamespace(curshader=self.frag, frag=self.frag, parsed=set(),
                                           con=types.SimpleNamespace(data={'name': 'mesh'}))
        self.node = types.SimpleNamespace(name='Shader Info', use_own_light_groups=False,
                                          light_group_bits=(0, 0, 0, 1), light_group_shadow_bits=(0, 0, 0, 1),
                                          inputs=[types.SimpleNamespace(name='WorldPosition', is_linked=False),
                                                  types.SimpleNamespace(name='Normal', is_linked=False)])

    def tearDown(self):
        if hasattr(self, 'bpy'):
            del self.bpy.data.objects
        if hasattr(self, 'ms'):
            self.ms.material = None
        if hasattr(self, '_current'):
            self.groups.current = self._current

    def current(self):
        """groups.current over self.lights ({object name: light data})."""
        objs = [types.SimpleNamespace(name=n, data=d) for n, d in sorted(self.lights.items())]
        mapping = self.groups.mapping_for(objs)
        return mapping, {o.name: mapping.light_set(o.data) for o in objs}

    def out(self, name):
        return self.mod.parse_shader_info(self.node, types.SimpleNamespace(identifier=name, name=name), self.state)

    @staticmethod
    def light(name, bits=(0, 0, 0, 1), groups=(), use_default=True):
        lg = types.SimpleNamespace(groups=[types.SimpleNamespace(name=g, ignore_shadow=False) for g in groups],
                                   use_default=use_default, ignore_default_shadow=False)
        return types.SimpleNamespace(name=name, type='LIGHT',
                                     data=types.SimpleNamespace(light_group_bits=bits, light_groups=lg))

    def test_one_loop_for_the_three_loop_outputs(self):
        self.assertEqual(self.out('Cast Shadows'), 'fzinfo_Shader_Info_cast')
        self.assertEqual(self.out('Diffuse Shading'), 'fzinfo_Shader_Info_diff')
        self.assertEqual(self.out('Half-lambert factor'), 'fzinfo_Shader_Info_hl')
        self.assertEqual(self.added, [(self.frag, False)], 'fz_shader_info is added once')
        self.assertEqual(self.frag.lines, ['vec3 fzinfo_Shader_Info_n = n;',
                                           'vec3 fzinfo_Shader_Info_diff; float fzinfo_Shader_Info_cast; '
                                           'float fzinfo_Shader_Info_hl;',
                                           'fz_shader_info(wposition, fzinfo_Shader_Info_n, fzinfo_Shader_Info_diff, '
                                           'fzinfo_Shader_Info_cast, fzinfo_Shader_Info_hl);'],
                         "Goo's defaults: the world position and the shading normal")
        self.assertEqual(self.warnings, [], 'default light groups, no Shadow ID: nothing to report')

    def test_ambient_alone_adds_no_light_loop(self):
        self.assertEqual(self.out('Ambient Lighting'), 'fzinfo_Shader_Info_amb')
        self.assertEqual(self.out('Ambient Lighting'), 'fzinfo_Shader_Info_amb')
        self.assertEqual(self.added, [])
        self.assertEqual(self.libs, [self.frag])
        self.assertEqual(self.frag.lines, ['vec3 fzinfo_Shader_Info_n = n;',
                                           'vec3 fzinfo_Shader_Info_amb = fz_ambient(normalize(fzinfo_Shader_Info_n));'])

    def test_linked_inputs(self):
        self.node.inputs[0].is_linked = self.node.inputs[1].is_linked = True
        self.out('Ambient Lighting')
        self.out('Diffuse Shading')
        self.assertEqual(self.frag.lines[0], 'vec3 fzinfo_Shader_Info_n = linked_Normal;')
        self.assertTrue(self.frag.lines[-1].startswith('fz_shader_info(linked_WorldPosition, fzinfo_Shader_Info_n,'),
                        self.frag.lines)
        self.assertEqual(sum(ln.startswith('vec3 fzinfo_Shader_Info_n') for ln in self.frag.lines), 1,
                         'the normal is read once for both')

    def test_two_nodes_two_loops(self):
        self.out('Diffuse Shading')
        self.node.name = 'Shader Info.001'
        self.assertEqual(self.out('Diffuse Shading'), 'fzinfo_Shader_Info.001_diff')
        self.assertEqual(sum(ln.startswith('fz_shader_info(') for ln in self.frag.lines), 2)

    def test_unlit_contexts(self):
        want = ['vec3(0.0)', '1.0', '1.0', 'vec3(0.0)', '0.0']
        for ctx in ('shadowmap', 'depth', 'voxel'):
            self.state.con.data['name'] = ctx
            self.assertEqual([self.out(n) for n in self.mod.OUTPUTS], want, ctx)
        self.state.con.data['name'] = 'mesh'
        self.state.curshader = object()  # the vertex shader
        self.assertEqual([self.out(n) for n in self.mod.OUTPUTS], want)
        self.assertEqual((self.added, self.libs, self.frag.lines), ([], [], []))

    def test_self_shadows_fallback_warns_once(self):
        """D25: Self Shadows is 1.0 (no shadow) in every pass, with a warning."""
        self.assertEqual(self.out('Self Shadows'), '1.0')
        self.state.con.data['name'] = 'shadowmap'
        self.assertEqual(self.out('Self Shadows'), '1.0')
        self.assertEqual(self.frag.lines, [], 'no light loop for Self Shadows')
        self.assertEqual(len(self.warnings), 1, self.warnings)
        w = self.warnings[0]
        for part in ('Material "Mat"', 'Shader Info node "Shader Info"', 'Self Shadows', 'not implemented',
                     'gate 2c', 'D25', '1.0 (no shadow)', 'not what Goo renders'):
            self.assertIn(part, w)

    @staticmethod
    def groups_of(names=(), use_default=True, ignore_default_shadow=False, ignore_shadow=()):
        return types.SimpleNamespace(groups=[types.SimpleNamespace(name=g, ignore_shadow=g in ignore_shadow)
                                             for g in names],
                                     use_default=use_default, ignore_default_shadow=ignore_default_shadow)

    def light_data(self, names=(), use_default=True, bits=(0, 0, 0, -2147483648)):
        return types.SimpleNamespace(light_groups=self.groups_of(names, use_default), light_group_bits=bits)

    # Goo's default set as the Goo Engine 4.4.3 build of the Windows runs
    # stores it (bit 31 of the last word, signed); Fuzion's canonical default
    # set is the same (groups.DEFAULT_SET)
    DEFAULT_WINDOWS = (0, 0, 0, -2147483648)
    DEFAULT_HALVES = ('ivec4(0, 0, 0, 0)', 'ivec4(0, 0, 0, 32768)')

    def loop_line(self):
        return next(ln for ln in self.frag.lines if ln.startswith('fz_shader_info'))

    def test_every_light_in_the_node_groups_keeps_gate_2a(self):
        """Lights in the default group, and a named group the material also
        has: the node leaves no light out, so gate 2a's call, unchanged."""
        self.lights = {'Sun': self.light_data(), 'Key': self.light_data(['Rim'])}
        self.ms.material.light_groups = self.groups_of(['Rim'])
        self.out('Cast Shadows')
        self.assertEqual(self.added, [(self.frag, False)])
        self.assertTrue(self.loop_line().startswith('fz_shader_info(wposition, fzinfo_Shader_Info_n, '
                                                    'fzinfo_Shader_Info_diff,'), self.frag.lines)
        self.assertEqual((self.warnings, self.infos), ([], []))

    def test_a_light_outside_the_light_set_uses_the_grouped_call(self):
        """Goo rule 1: "Key" in "Rim" only, the material in the default group
        only: the node gets no light from Key. Its two sets go in as
        constants (canonical bits); one log line names the light."""
        self.lights = {'Sun': self.light_data(), 'Key': self.light_data(['Rim'], use_default=False)}
        self.ms.material.light_groups = self.groups_of()
        self.out('Diffuse Shading')
        self.out('Half-lambert factor')
        self.assertEqual(self.added, [(self.frag, True)], 'the grouped function, once')
        sets = ', '.join(self.DEFAULT_HALVES * 2)
        self.assertEqual(self.loop_line(), f'fz_shader_info_g(wposition, fzinfo_Shader_Info_n, {sets}, '
                                           'fzinfo_Shader_Info_diff, fzinfo_Shader_Info_cast, fzinfo_Shader_Info_hl);')
        self.assertEqual(self.warnings, [], 'D28: no light-group fallback warning any more')
        self.assertEqual(len(self.infos), 1, self.infos)
        for part in ('Material "Mat"', 'Shader Info node "Shader Info"', "its material's light groups",
                     'no light from "Key"', 'gate 2b'):
            self.assertIn(part, self.infos[0])
        self.assertNotIn('Sun', self.infos[0])

    def test_a_light_outside_the_shadow_set_only(self):
        """Goo rule 2: the material has "Rim" with Ignore Shadows; Key in Rim
        lights the node but adds no Cast Shadows weight."""
        self.lights = {'Key': self.light_data(['Rim'], use_default=False), 'Sun': self.light_data()}
        self.ms.material.light_groups = self.groups_of(['Rim'], ignore_shadow=('Rim',))
        self.out('Cast Shadows')
        self.assertEqual(self.added, [(self.frag, True)])
        rim = self.groups.Mapping(['Rim'])
        light = self.groups.glsl_set(self.groups.set_of({rim.index['Rim'], 127}))
        self.assertEqual(light, ('ivec4(1, 0, 0, 0)', 'ivec4(0, 0, 0, 32768)'))
        self.assertIn(', '.join(light + self.DEFAULT_HALVES), self.loop_line())
        self.assertIn('no shadow weight from "Key"', self.infos[0])
        self.assertNotIn('no light from', self.infos[0])

    def test_ignore_default_group_shadows(self):
        """Every light in the default group only, the material with Ignore
        Default Group Shadows on: every light lights, none shadows."""
        self.lights = {'Sun': self.light_data(), 'Point': self.light_data()}
        self.ms.material.light_groups = self.groups_of(ignore_default_shadow=True)
        self.out('Cast Shadows')
        self.assertIn(', '.join(self.DEFAULT_HALVES + ('ivec4(0, 0, 0, 0)', 'ivec4(0, 0, 0, 0)')),
                      self.loop_line())
        self.assertIn('no shadow weight from "Point", "Sun"', self.infos[0])

    def test_use_own_light_groups_replace_the_material_groups(self):
        """Goo rule 5: with Use Own Light Groups the node's groups decide,
        whatever its material's (and the material's do without it)."""
        self.lights = {'A': self.light_data(['Own'], use_default=False), 'B': self.light_data()}
        self.ms.material.light_groups = self.groups_of(['Own'], use_default=False)
        self.node.light_groups = self.groups_of()
        self.out('Diffuse Shading')
        self.assertIn('no light from "B"', self.infos[0], "the material's groups: only A")
        self.mod._warned.clear()
        self.state.parsed.clear()
        del self.infos[:], self.frag.lines[:]
        self.node.use_own_light_groups = True
        self.out('Diffuse Shading')
        self.assertIn('its own light groups (Use Own Light Groups)', self.infos[0])
        self.assertIn('no light from "A"', self.infos[0], "the node's own groups: only B")

    def test_stored_bits_are_never_used_for_shading(self):
        """D26: the stored integers, in any encoding or numbering, change
        nothing; only the named groups do."""
        self.lights = {'Key': self.light_data(['Rim'], bits=(1, 0, 0, 0))}
        self.ms.material.light_groups = self.groups_of(['Rim'], use_default=False)
        for stored in ((0, 0, 0, 0), (0, 0, 0, 1), (2, 0, 0, -2147483648), (0, 5, 0, 0)):
            self.ms.material.light_group_bits = self.ms.material.light_group_shadow_bits = stored
            self.state.parsed.clear()
            del self.frag.lines[:]
            self.out('Cast Shadows')
            self.assertTrue(self.loop_line().startswith('fz_shader_info('), (stored, self.frag.lines))

    def test_windows_run_1_scene_keeps_gate_2a_without_messages(self):
        """Gate 2a Windows run 1 (ported to gate 2b): the ordinary Shader Info
        scenes as Goo 4.4.3 exported them, material, node and every light in
        the default group only, stored as (0, 0, 0, -2147483648). Run 1 warned
        here; now no warning, no note, and gate 2a's call for every output."""
        self.ms.material = types.SimpleNamespace(name='S2R_InfoCast_Mat', check_shadow_id=False,
                                                 light_groups=self.groups_of(),
                                                 light_group_bits=self.DEFAULT_WINDOWS,
                                                 light_group_shadow_bits=self.DEFAULT_WINDOWS)
        self.node.light_groups = self.groups_of()
        self.node.light_group_bits = self.node.light_group_shadow_bits = self.DEFAULT_WINDOWS
        for stored in (self.DEFAULT_WINDOWS, (0, 0, 0, 2147483648), (2, 0, 0, 1)):
            self.lights = {n: self.light_data(bits=stored) for n in ('Point', 'Point2', 'Spot', 'Sun')}
            self.state.parsed.clear()
            del self.frag.lines[:], self.added[:]
            for name in ('Diffuse Shading', 'Cast Shadows', 'Half-lambert factor'):
                self.out(name)
            self.assertEqual(self.added, [(self.frag, False)], stored)
            self.assertTrue(self.loop_line().startswith('fz_shader_info(wposition,'), (stored, self.frag.lines))
            self.assertEqual((self.warnings, self.infos), ([], []), stored)

    def test_fallback_scene_named_group_light(self):
        """The fallback scene as Goo 4.4.3 exported it: light "Key" in the
        named group "Fuzion Rim" only, stored (1, 0, 0, 0); the material and
        the Sun in the default group only. Run 1's legitimate warning is
        replaced (D28) by the grouped call and one note naming Key."""
        self.ms.material = types.SimpleNamespace(name='S2R_InfoMatGroups_Mat', check_shadow_id=False,
                                                 light_groups=self.groups_of(),
                                                 light_group_bits=self.DEFAULT_WINDOWS,
                                                 light_group_shadow_bits=self.DEFAULT_WINDOWS)
        self.lights = {'Sun': self.light_data(),
                       'Key': self.light_data(['Fuzion Rim'], use_default=False, bits=(1, 0, 0, 0))}
        self.out('Cast Shadows')
        self.assertEqual(self.added, [(self.frag, True)])
        self.assertTrue(self.loop_line().startswith('fz_shader_info_g('), self.frag.lines)
        self.assertEqual(self.warnings, [], 'D28: no light-group fallback warning')
        self.assertEqual(len(self.infos), 1, self.infos)
        for part in ('Material "S2R_InfoMatGroups_Mat"', 'Shader Info node "Shader Info"', 'no light from "Key"'):
            self.assertIn(part, self.infos[0])
        self.assertNotIn('"Sun"', self.infos[0])

    def test_stand_in_without_goo_properties_is_the_default_group(self):
        """Stock Blender (no light_groups property): every owner and light in
        the default group only, so gate 2a's call."""
        self.lights = {'Sun': types.SimpleNamespace(), 'Point': types.SimpleNamespace()}
        self.out('Cast Shadows')
        self.assertTrue(self.loop_line().startswith('fz_shader_info('))
        self.assertEqual((self.warnings, self.infos), ([], []))

    def test_ambient_lighting_ignores_light_groups(self):
        """Goo rule 4: Ambient Lighting has no groups and needs no light loop."""
        self.lights = {'Key': self.light_data(['Rim'], use_default=False)}
        self.out('Ambient Lighting')
        self.assertEqual((self.added, self.infos, self.warnings), ([], [], []))

    def test_shadow_id_warns_for_cast_shadows_only(self):
        self.ms.material.check_shadow_id = True
        self.out('Diffuse Shading')
        self.out('Half-lambert factor')
        self.assertEqual(self.warnings, [], 'Shadow ID changes only the shadow outputs')
        self.out('Cast Shadows')
        self.out('Cast Shadows')
        self.assertEqual(len(self.warnings), 1, self.warnings)
        for part in ('Material "Mat"', 'Shader Info node "Shader Info"', 'Shadow ID is not implemented', 'D12'):
            self.assertIn(part, self.warnings[0])

    def test_warnings_again_in_the_next_export(self):
        import arm
        self.ms.material.check_shadow_id = True
        self.lights = {'Key': self.light_data(['Rim'], use_default=False)}
        try:
            arm.exporter = types.SimpleNamespace(current_output=object())
            sys.modules['arm.exporter'] = arm.exporter
            self.out('Self Shadows')
            self.out('Cast Shadows')
            self.state.parsed.clear()
            self.out('Self Shadows')
            self.out('Cast Shadows')
            self.assertEqual(len(self.warnings), 2, 'once per export')
            self.assertEqual(len(self.infos), 1, 'the light-group note too')
            arm.exporter.current_output = object()
            self.state.parsed.clear()
            self.out('Self Shadows')
            self.out('Cast Shadows')
            self.assertEqual(len(self.warnings), 4, 'and again in the next export')
            self.assertEqual(len(self.infos), 2)
        finally:
            del arm.exporter
            del sys.modules['arm.exporter']

    def test_unknown_output(self):
        with self.assertRaises(ValueError):
            self.out('Specular')


class ShaderInfoLibrary(unittest.TestCase):
    """fuzion_armory.lighting: fz_shader_info for every light mode, and
    fz_direct unchanged by the helpers the two now share."""

    FLAGS = ('_Sun', '_SinglePoint', '_Spot', '_Clusters', '_ShadowMap', '_ShadowMapAtlas', '_SingleAtlas', '_CSM')

    @classmethod
    def setUpClass(cls):
        import_extension()
        cls.lighting = importlib.import_module('fuzion_armory.lighting')

    @classmethod
    def modes(cls):
        import itertools
        for bits in itertools.product((0, 1), repeat=len(cls.FLAGS)):
            defs = ''.join(f for f, b in zip(cls.FLAGS, bits) if b)
            if '_SinglePoint' in defs and '_Clusters' in defs:
                continue
            if '_Spot' in defs and not ('_SinglePoint' in defs or '_Clusters' in defs):
                continue
            if ('_ShadowMapAtlas' in defs or '_CSM' in defs) and '_ShadowMap' not in defs:
                continue
            if '_SingleAtlas' in defs and '_ShadowMapAtlas' not in defs:
                continue
            yield defs

    def test_fz_direct_unchanged(self):
        """The shadow and uniform helpers fz_direct now shares with
        fz_shader_info leave fz_direct's code, uniforms and includes as in
        FuzionSDK-c20-0016, in all 110 light modes."""
        import hashlib
        import json

        class Frag:
            def __init__(self):
                self.uniforms, self.includes = [], []

            def add_uniform(self, s, link=None, included=False, top=False):
                self.uniforms.append([s, link, included, top])

            def add_include(self, s):
                self.includes.append(s)

        with open(os.path.join(HERE, 'fixtures', 'fz_direct_c20.json'), encoding='utf-8') as f:
            want = json.load(f)['modes']
        got = {}
        for defs in self.modes():
            fr = Frag()
            code = self.lighting._direct_function(fr, defs)
            got[defs] = hashlib.sha256(json.dumps([code, fr.uniforms, fr.includes], sort_keys=True).encode()).hexdigest()
        self.assertEqual(len(got), 110)
        self.assertEqual(sorted(got), sorted(want))
        self.assertEqual(sorted(k for k in got if got[k] != want[k]), [])

    def test_every_mode(self):
        for defs in self.modes():
            frag = _Frag()
            code = self.lighting._shader_info_function(frag, defs)
            self.assertEqual(code.count('{'), code.count('}'), defs)
            self.assertEqual(code.count('('), code.count(')'), defs)
            self.assertTrue(code.startswith('void fz_shader_info(const vec3 P, const vec3 Nin, out vec3 diffuse, '
                                            'out float castSh, out float halfLambert) {'), defs)
            self.assertIn('\tcastSh = 1.0 - castSum / max(wsum, 1.0);\n}', code, "Goo divides by max(sum of w, 1)")
            self.assertNotIn('vis', code, defs)
            self.assertNotIn('Groups', code, 'light groups only in fz_shader_info_g (gate 2b)')
            self.assertNotIn('self', code.lower(), 'Self Shadows: gate 2c')
            n_lights = ('_Sun' in defs) + ('_SinglePoint' in defs) + ('_Clusters' in defs)
            self.assertEqual(code.count('halfLambert +='), n_lights, defs)
            self.assertEqual(code.count('wsum += w;'), n_lights, defs)
            if '_ShadowMap' not in defs:
                self.assertNotIn('receiveShadow', code, defs)
                self.assertNotIn('shadowTest', code, defs)
            if '_Sun' in defs:
                self.assertEqual(frag.links.get('vec4 fzSunData'), '_fzSunData', defs)

    @staticmethod
    def _hash(code, frag):
        import hashlib
        import json
        return hashlib.sha256(json.dumps([code, frag.uniforms, frag.includes], sort_keys=True).encode()).hexdigest()

    class _Recorder:
        def __init__(self):
            self.uniforms, self.includes = [], []

        def add_uniform(self, s, link=None, included=False, top=False):
            self.uniforms.append([s, link, included, top])

        def add_include(self, s):
            self.includes.append(s)

    def test_fz_shader_info_unchanged(self):
        """Gate 2b (SHADER_INFO_PLAN.md 14.2): gate 2a's fz_shader_info (code,
        uniforms with links and flags, includes) stays as the accepted
        FuzionSDK-si-2a-r2 generates it, in all 110 light modes, so every node
        whose groups leave no light out exports as before."""
        import json
        with open(os.path.join(HERE, 'fixtures', 'fz_shader_info_si2a.json'), encoding='utf-8') as f:
            want = json.load(f)['modes']
        got = {}
        for defs in self.modes():
            fr = self._Recorder()
            got[defs] = self._hash(self.lighting._shader_info_function(fr, defs), fr)
        self.assertEqual(len(got), 110)
        self.assertEqual(sorted(got), sorted(want))
        self.assertEqual(sorted(k for k in got if got[k] != want[k]), [])

    def test_grouped_variant_every_mode(self):
        """fz_shader_info_g: gate 2a's statements for each light, inside the
        light-set test, with the Cast Shadows weight inside the shadow-set
        test (Goo rules 1-3), and the same light-loop body otherwise."""
        for defs in self.modes():
            frag, plain = _Frag(), _Frag()
            code = self.lighting._shader_info_function(frag, defs, grouped=True)
            base = self.lighting._shader_info_function(plain, defs)
            self.assertTrue(code.startswith('void fz_shader_info_g(const vec3 P, const vec3 Nin, const ivec4 lg0, '
                                            'const ivec4 lg1, const ivec4 sg0, const ivec4 sg1, out vec3 diffuse, '
                                            'out float castSh, out float halfLambert) {'), defs)
            self.assertEqual(code.count('{'), code.count('}'), defs)
            n_lights = ('_Sun' in defs) + ('_SinglePoint' in defs) + ('_Clusters' in defs)
            self.assertEqual(code.count(', lg0, lg1)) {'), n_lights, defs)
            self.assertEqual(code.count(', sg0, sg1)) {'), n_lights, defs)
            # Without the group tests and indentation, the statements are gate 2a's
            strip = [ln.strip() for ln in code.splitlines()[1:]
                     if 'fz_in_groups' not in ln and ln.strip() != '}']
            want = [ln.strip() for ln in base.splitlines()[1:] if ln.strip() != '}']
            self.assertEqual(strip, want, defs)
            for ln_set, link in (('_Sun', ('vec4 fzSunGroups[2]', '_fzSunGroups')),
                                 ('_SinglePoint', ('vec4 fzPointGroups[2]', '_fzPointGroups')),
                                 ('_Clusters', ('vec4 fzLightGroups[maxLights * 2]', '_fzLightGroups'))):
                if ln_set in defs:
                    self.assertEqual(frag.links.get(link[0]), link[1], defs)
                else:
                    self.assertNotIn(link[0], frag.uniforms, defs)
            self.assertEqual(set(frag.uniforms) - set(plain.uniforms),
                             {u for u in frag.uniforms if 'Groups' in u}, 'only the group uniforms are new')

    def test_grouped_variant_nesting(self):
        """The light-set test holds geometry, Diffuse Shading and Half-lambert;
        the shadow-set test holds the window, cone, shadow map and both sums."""
        code = self.lighting._shader_info_function(_Frag(), '_Clusters_Spot_ShadowMap_ShadowMapAtlas', grouped=True)
        lines = code.splitlines()
        lit = next(i for i, ln in enumerate(lines) if 'lg0, lg1' in ln)
        sh = next(i for i, ln in enumerate(lines) if 'sg0, sg1' in ln)
        self.assertIn('fzLightGroups[i * 2], fzLightGroups[i * 2 + 1]', lines[lit])
        for term in ('vec3 ld = ', 'diffuse +=', 'halfLambert +='):
            i = next(k for k, ln in enumerate(lines) if term in ln)
            self.assertTrue(lit < i < sh, term)
        for term in ('fz_distance_window', 'fz_spot_mask', 'float sh = 1.0;', 'castSum +=', 'wsum += w;'):
            i = next(k for k, ln in enumerate(lines) if term in ln)
            self.assertGreater(i, sh, term)
        self.assertTrue(lines[-1] == '}' and 'castSh = 1.0 - castSum / max(wsum, 1.0);' in lines[-2],
                        'the division stays outside every test')

    def test_grouped_added_once_with_fz_in_groups(self):
        lighting = self.lighting
        saved = lighting.add_library
        lighting.add_library = lambda frag, vert=None: None
        try:
            frag = _Frag()
            lighting.add_shader_info(frag)
            lighting.add_shader_info(frag, True)
            lighting.add_shader_info(frag, True)
        finally:
            lighting.add_library = saved
        self.assertEqual(list(frag.functions), ['void fz_shader_info', 'bool fz_in_groups', 'void fz_shader_info_g'],
                         'two nodes of one material can use both')
        self.assertTrue(frag.functions['bool fz_in_groups'].startswith('bool fz_in_groups(const vec4 a, const vec4 b, '
                                                                       'const ivec4 g0, const ivec4 g1) {'))

    def test_goo_terms(self):
        for defs, start in (('_Sun_SinglePoint_Spot_ShadowMap', 'vec3 ld = pointPos - P;'),
                            ('_Clusters_Spot_ShadowMap_ShadowMapAtlas', 'for (int i = 0;')):
            code = self.lighting._shader_info_function(_Frag(), defs)
            point = code[code.index(start):]
            diffuse_line = next(ln for ln in point.splitlines() if ln.strip().startswith('diffuse +='))
            hl_line = next(ln for ln in point.splitlines() if ln.strip().startswith('halfLambert +='))
            for term in ('atten', 'sh', 'fz_spot_mask'):
                self.assertNotIn(term, diffuse_line.replace('fz_point_diffuse', ''), 'Diffuse Shading: no visibility')
                self.assertNotIn(term, hl_line, 'Half-lambert: no visibility')
            self.assertIn('halfLambert += 0.5 * dot(L, N) + 0.5;', point, 'a sum over the lights, not an average')
            self.assertIn('castSum += (1.0 - atten * sh) * w;', point, 'Cast Shadows: window, cone and shadow map')
            self.assertIn('atten *= fz_spot_mask(', point)
            self.assertIn('fz_distance_window(dist * dist, ', point)
            self.assertIn('float w = max(c.r, max(c.g, c.b));', point, "the weight: Goo's max(l_color) * l_diff")
            self.assertLess(point.index('float sh = 1.0;'), point.index('castSum +='))
        code = self.lighting._shader_info_function(_Frag(), '_Sun_ShadowMap_CSM')
        sun = code[code.index('vec3 L = sunDir;'):]
        self.assertIn('castSum += (1.0 - sh) * w;', sun, 'a sun has no window or cone')
        self.assertIn('halfLambert += 0.5 * dot(L, N) + 0.5;', sun)

    def test_shadow_lookups_match_fz_direct(self):
        """Cast Shadows samples the shadow maps exactly as fz_direct does
        (the same helper writes both)."""
        for defs in ('_Sun_ShadowMap_CSM', '_SinglePoint_Spot_ShadowMap', '_Clusters_ShadowMap_ShadowMapAtlas',
                     '_Clusters_Spot_ShadowMap_ShadowMapAtlas_SingleAtlas'):
            fd, fi = _Frag(), _Frag()
            direct = self.lighting._direct_function(fd, defs)
            info = self.lighting._shader_info_function(fi, defs)
            look = [ln.strip().replace('vis', 'sh') for ln in direct.splitlines()
                    if 'shadowTest' in ln or 'PCF' in ln or 'shadowmap' in ln.lower()]
            got = [ln.strip() for ln in info.splitlines() if 'shadowTest' in ln or 'PCF' in ln or 'shadowmap' in ln.lower()]
            self.assertTrue(look, defs)
            self.assertEqual(got, look, defs)
            self.assertLessEqual(set(fi.uniforms), set(fd.uniforms) | {'bool receiveShadow'}, defs)

    def test_added_once(self):
        added = []
        lighting = self.lighting
        saved = lighting.add_library
        lighting.add_library = lambda frag, vert=None: added.append(frag)
        try:
            frag = _Frag()
            lighting.add_shader_info(frag)
            lighting.add_shader_info(frag)
        finally:
            lighting.add_library = saved
        self.assertEqual(len(added), 2, 'the library is idempotent by itself')
        self.assertEqual(list(frag.functions), ['void fz_shader_info'])


def goo_stored_bits(order, names, use_default=True, windows=True):
    """Goo's light-group script as it numbers groups in one Blender session
    (behaviour model, not Goo's code): `order` is the session's set order of
    every name on a light; bit i of the session gets mask 1 << (i % 32) in the
    Goo Engine 4.4.3 build of the Windows runs, 1 << ((i + 1) % 32) in the v4.4
    source branch; the default group is bit 127."""
    words = [0, 0, 0, 0]

    def put(bit):
        words[bit // 32] |= 1 << ((bit if windows else bit + 1) % 32)
    for n in names:
        if n in order and order.index(n) < 127:
            put(order.index(n))
    if use_default:
        put(127)
    return tuple(w - (1 << 32) if w & 0x80000000 else w for w in words)


class LightGroups(unittest.TestCase):
    """engine/fuzion_armory/groups.py (Shader Info gate 2b, D26 and D27):
    the canonical numbering, the sets, the stale-bits warning, the M3
    warning, and the light fields as JSON and ArmPack carry them."""

    @classmethod
    def setUpClass(cls):
        _, cls.stubs = import_extension()
        cls.g = importlib.import_module('fuzion_armory.groups')
        cls.lights_mod = importlib.import_module('fuzion_armory.lights')

    @staticmethod
    def lg(names=(), use_default=True, ignore_default_shadow=False, ignore_shadow=()):
        return types.SimpleNamespace(groups=[types.SimpleNamespace(name=n, ignore_shadow=n in ignore_shadow)
                                             for n in names],
                                     use_default=use_default, ignore_default_shadow=ignore_default_shadow)

    def light(self, name, names=(), use_default=True, stored=None, **kw):
        data = types.SimpleNamespace(light_groups=self.lg(names, use_default), energy=1.0, color=(1.0, 1.0, 1.0),
                                     use_shadow=kw.get('use_shadow', True))
        if stored is not None:
            data.light_group_bits = stored
        return types.SimpleNamespace(name=name, type='LIGHT', data=data, arm_export=True,
                                     hide_render=kw.get('hide_render', False))

    def test_canonical_order_is_by_code_point(self):
        m = self.g.Mapping(['b', 'B', 'a', '\u00c4', 'B', 'Rim'])
        self.assertEqual(m.names, ('B', 'Rim', 'a', 'b', '\u00c4'), 'code points: upper case first, duplicates once')
        self.assertEqual([m.index[n] for n in m.names], [0, 1, 2, 3, 4])
        self.assertEqual(self.g.Mapping(reversed(m.names)).index, m.index, 'the input order does not matter')

    def test_bit_encoding_of_the_windows_build(self):
        """Bit b is 1 << (b % 32) of word b // 32, signed: the default group
        (bit 127) and the first named group with it are exactly what Goo Engine
        4.4.3 stored on the Windows runs (M2_STATUS.md 16.9)."""
        g = self.g
        self.assertEqual(g.set_of({127}), (0, 0, 0, -2147483648))
        self.assertEqual(g.set_of({127}), g.DEFAULT_SET)
        self.assertEqual(g.set_of({0, 127}), (1, 0, 0, -2147483648))
        self.assertEqual(g.set_of({31}), (-2147483648, 0, 0, 0), 'the sign bit of word 0')
        self.assertEqual(g.set_of({32, 63, 64, 96}), (0, -2147483647, 1, 1))
        self.assertEqual(g.set_of(()), g.EMPTY_SET)
        for w in (0, 1, -1, 2147483647, -2147483648):
            self.assertEqual(g.signed(w & 0xFFFFFFFF), w)

    def test_meet_and_halves(self):
        g = self.g
        self.assertTrue(g.meet((0, 0, 0, -2147483648), (0, 0, 0, 2147483648)), 'signed and unsigned spellings')
        self.assertFalse(g.meet((1, 0, 0, 0), (2, 0, 0, 0)))
        self.assertFalse(g.meet(g.EMPTY_SET, g.DEFAULT_SET))
        self.assertEqual(g.halves((-1, 65536, 65535, -2147483648)), [65535, 65535, 0, 1, 65535, 0, 0, 32768])
        self.assertEqual(g.glsl_set(g.DEFAULT_SET), ('ivec4(0, 0, 0, 0)', 'ivec4(0, 0, 0, 32768)'))
        for v in g.halves((-1, -1, -1, -1)):
            self.assertEqual(float(v), v, 'every half is exact in a 32-bit float')
            self.assertLess(v, 1 << 24)

    def test_light_and_owner_sets(self):
        g = self.g
        m = g.Mapping(['Back', 'Rim'])
        self.assertEqual(m.light_set(types.SimpleNamespace()), g.DEFAULT_SET, 'stock Blender: default group only')
        self.assertEqual(m.light_set(types.SimpleNamespace(light_groups=self.lg(use_default=False))), g.EMPTY_SET)
        self.assertEqual(m.light_set(types.SimpleNamespace(light_groups=self.lg(['Rim', 'Gone']))),
                         g.set_of({1, 127}), 'a name no exported light has gets no bit')
        own = types.SimpleNamespace(light_groups=self.lg(['Back', 'Rim', 'Gone'], ignore_shadow=('Rim',),
                                                         ignore_default_shadow=True))
        self.assertEqual(m.owner_sets(own), (g.set_of({0, 1, 127}), g.set_of({0})))
        self.assertEqual(m.owner_sets(types.SimpleNamespace(light_groups=self.lg(use_default=False))),
                         (g.EMPTY_SET, g.EMPTY_SET))
        self.assertEqual(m.owner_sets(None), (g.DEFAULT_SET, g.DEFAULT_SET))

    def test_more_than_127_names_follow_goos_rule(self):
        g = self.g
        names = [f'G{i:03d}' for i in range(130)]
        m = g.Mapping(names)
        self.assertEqual(m.index['G126'], 126)
        self.assertEqual((m.merged, m.dropped), (['G127'], ['G128', 'G129']))
        self.assertEqual(m.index['G127'], g.DEFAULT_BIT, 'index 127 is the default bit, as in Goo')
        lone = types.SimpleNamespace(light_groups=self.lg(['G127'], use_default=False))
        self.assertTrue(g.meet(m.light_set(lone), g.DEFAULT_SET))
        self.assertEqual(m.light_set(types.SimpleNamespace(light_groups=self.lg(['G129'], use_default=False))),
                         g.EMPTY_SET)
        data = types.SimpleNamespace(lights=[types.SimpleNamespace(light_groups=self.lg(names))])
        w = g.too_many_warning(m, data)
        for part in ('130 named light groups', 'at most 127', 'cannot match Goo', '"G127" shares the default group',
                     '2 later names get no group (G128, G129)'):
            self.assertIn(part, w)
        self.assertIsNone(g.too_many_warning(g.Mapping(names[:127]),
                                             types.SimpleNamespace(lights=[types.SimpleNamespace(
                                                 light_groups=self.lg(names[:127]))])))

    def test_excluded_lights(self):
        g = self.g
        sets = {'Sun': g.DEFAULT_SET, 'Key': g.set_of({0}), 'Back': g.set_of({1, 127})}
        self.assertEqual(g.excluded_lights(sets, g.DEFAULT_SET, g.DEFAULT_SET), (['Key'], []))
        self.assertEqual(g.excluded_lights(sets, g.set_of({0, 127}), g.set_of({0})), ([], ['Back', 'Sun']))
        self.assertEqual(g.excluded_lights(sets, g.set_of({0, 1, 127}), g.set_of({0, 1, 127})), ([], []))
        self.assertEqual(g.excluded_lights(sets, g.EMPTY_SET, g.EMPTY_SET), (['Back', 'Key', 'Sun'], []))

    def scene_and_owners(self, order, windows=True, owner_names=('Rim',), owner_stored_order=None):
        """Lights "Key" (Rim), "Back" (Back), "Sun" (default only) and a material
        owner in `owner_names` plus the default group, with Goo's stored bits of
        a session whose set order is `order` (the owner's from
        `owner_stored_order` when given: a stale owner)."""
        lights = [self.light('Back', ['Back'], use_default=False,
                             stored=goo_stored_bits(order, ['Back'], False, windows)),
                  self.light('Key', ['Rim'], use_default=False, stored=goo_stored_bits(order, ['Rim'], False, windows)),
                  self.light('Sun', stored=goo_stored_bits(order, [], True, windows))]
        so = owner_stored_order or order
        owner = types.SimpleNamespace(light_groups=self.lg(owner_names),
                                      light_group_bits=goo_stored_bits(so, owner_names, True, windows),
                                      light_group_shadow_bits=goo_stored_bits(so, owner_names, True, windows))
        return lights, [('material "Mat"', owner)]

    def test_exports_identical_across_session_numberings(self):
        """D26 requirement 7, with controlled numberings: every order Goo's set
        could take, in both bit encodings, gives the same canonical sets and no
        stale-bits warning (the stored bits are consistent, just numbered
        differently)."""
        import itertools
        g = self.g
        results = set()
        for order in itertools.permutations(['Back', 'Rim', 'Spare']):
            for windows in (True, False):
                lights, owners = self.scene_and_owners(list(order), windows)
                m = g.mapping_for(lights)
                sets = tuple((o.name, m.light_set(o.data)) for o in lights) + (m.owner_sets(owners[0][1]),)
                results.add(sets)
                self.assertEqual(g.stale_warnings(m, lights, owners), [], (order, windows))
                stored = {o.name: o.data.light_group_bits for o in lights}
                self.assertNotEqual(len({str(v) for v in stored.values()}), 1)
        self.assertEqual(len(results), 1, 'one canonical result for all 12 numberings')
        (back, key, sun, (ls, ss)), = results
        self.assertEqual((back[1], key[1], sun[1]), (g.set_of({0}), g.set_of({1}), g.DEFAULT_SET),
                         'Back < Rim by code point; "Spare" is on no exported light')
        self.assertEqual((ls, ss), (g.set_of({1, 127}),) * 2)

    def test_stale_bits_warn_with_the_cause(self):
        """Positive control: the owner's stored bits come from an earlier
        session's numbering, so by the stored bits it shares a group with
        "Back" and none with "Key"; by name it is the reverse."""
        g = self.g
        lights, owners = self.scene_and_owners(['Rim', 'Back'], owner_stored_order=['Back', 'Rim'])
        msgs = g.stale_warnings(g.mapping_for(lights), lights, owners)
        self.assertEqual(len(msgs), 1, msgs)
        for part in ('material "Mat"', 'light "Back" shares a light group in the stored bits but does not by name',
                     'light "Key" shares no light group in the stored bits but does by name',
                     'numbers the groups differently in each Blender session', 'had not been re-synced',
                     'not that the project is set up wrongly', 'Fuzion uses the named groups', 'D26'):
            self.assertIn(part, msgs[0])
        self.assertNotIn('"Sun"', msgs[0], 'the default group agrees')
        # A shadow-only difference is reported as such
        lights, owners = self.scene_and_owners(['Back', 'Rim'])
        owners[0][1].light_group_shadow_bits = goo_stored_bits(['Back', 'Rim'], [], True)
        msgs = g.stale_warnings(g.mapping_for(lights), lights, owners)
        self.assertIn('light "Key" shares no shadow group in the stored bits but does by name', msgs[0])

    def test_stale_bits_need_both_properties(self):
        g = self.g
        lights, owners = self.scene_and_owners(['Back', 'Rim'], owner_stored_order=['Rim', 'Back'])
        del owners[0][1].light_group_bits
        self.assertEqual(g.stale_warnings(g.mapping_for(lights), lights, owners), [], 'no stored bits: stock')
        lights, owners = self.scene_and_owners(['Back', 'Rim'], owner_stored_order=['Rim', 'Back'])
        for o in lights:
            del o.data.light_group_bits
        self.assertEqual(g.stale_warnings(g.mapping_for(lights), lights, owners), [])

    def test_group_values_as_json_and_armpack(self):
        """fz_groups_0..3: signed 32-bit scalars, absent for the default set;
        JSON and Armory's ArmPack keep every bit, and fuzion.Lights' halves
        (Lights.hx writeGroups) equal groups.halves."""
        g = self.g
        m = g.Mapping(['Rim'])
        default = types.SimpleNamespace(light_groups=self.lg())
        self.assertEqual(self.lights_mod.group_values(default, m), {})
        self.assertEqual(self.lights_mod.group_values(types.SimpleNamespace(), m), {}, 'stock: no fields')
        key = types.SimpleNamespace(light_groups=self.lg(['Rim']))
        vals = self.lights_mod.group_values(key, m)
        self.assertEqual(vals, {'fz_groups_0': 1, 'fz_groups_1': 0, 'fz_groups_2': 0,
                                'fz_groups_3': -2147483648})
        self.assertEqual(json.loads(json.dumps(vals)), vals)
        many = g.Mapping([f'N{i:03d}' for i in range(127)])
        top = self.lights_mod.group_values(types.SimpleNamespace(light_groups=self.lg(['N031', 'N063', 'N095'])), many)
        self.assertEqual(list(top.values()), [-2147483648] * 4)

        def lights_hx_halves(fields):  # Lights.hx groupWord and writeGroups
            words = [int(fields.get(f'fz_groups_{i}', -2147483648 if i == 3 else 0)) for i in range(4)]
            out = []
            for w in words:
                out += [w & 0xFFFF, (w & 0xFFFFFFFF) >> 16 & 0xFFFF]
            return out
        self.assertEqual(lights_hx_halves(vals), g.halves(m.light_set(key)))
        self.assertEqual(lights_hx_halves({}), g.halves(g.DEFAULT_SET), 'absent fields: the default set')
        sdk = os.environ.get('FUZION_SDK') or ''
        packer = os.path.join(sdk, 'armory', 'blender', 'arm', 'lib', 'armpack.py')
        if not (sdk and os.path.isfile(packer)) or np is None:
            self.skipTest('ArmPack half: needs FUZION_SDK (Armory\'s packer) and numpy')
        spec = importlib.util.spec_from_file_location('fuzion_sdk_armpack_groups', packer)
        ap_w = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ap_w)
        import armpack_read as ap_r
        for fields in (vals, top):
            self.assertEqual(ap_r.decode(ap_w.packb(fields)), fields)

    def test_m3_warning_names_material_lights_and_kind(self):
        """D27: a material with a BSDF that Goo would light differently
        because of light groups: excluded lighting and excluded shadows are
        told apart, the lights named, M3 named, once per material."""
        g, litnodes = self.g, importlib.import_module('fuzion_armory.litnodes')
        bpy = self.stubs['bpy']
        mat = types.SimpleNamespace(name='Body', kinds={'BSDF'},
                                    light_groups=self.lg(['Rim'], ignore_shadow=('Rim',), ignore_default_shadow=True))
        plain = types.SimpleNamespace(name='Floor', kinds={'BSDF'})
        emit = types.SimpleNamespace(name='Glow', light_groups=self.lg(use_default=False), kinds={'EMISSION'})
        objs = [self.light('Key', ['Rim']), self.light('Sun'),
                self.light('Off', ['Rim'], use_default=False, hide_render=True),
                types.SimpleNamespace(name='Cube', type='MESH', data=None, arm_export=True,
                                      material_slots=[types.SimpleNamespace(material=m) for m in (mat, plain, emit)])]
        scene = types.SimpleNamespace(name='Level', arm_export=True, collection=types.SimpleNamespace(all_objects=objs))
        saved_has, saved_scenes = litnodes._material_has, getattr(bpy.data, 'scenes', None)
        litnodes._material_has = lambda m, t: t is g.LIT_CLOSURE_TYPES and 'BSDF' in m.kinds
        bpy.data.scenes = [scene]
        try:
            msgs = g.m3_warnings(scene, shadows=True)
            self.assertEqual(len(msgs), 1, msgs)
            w = msgs[0]
            for part in ('material "Body" in scene "Level"',
                         'excluded shadows: it shares no shadow group with "Key", "Sun", so Goo lights it with them '
                         'without their shadows, but Fuzion draws them', 'Phase 3 M3', 'D27', 'nothing exported changes'):
                self.assertIn(part, w)
            for part in ('excluded lighting', '"Off"', 'Floor', 'Glow'):
                self.assertNotIn(part, w)
            self.assertEqual(g.m3_warnings(scene, shadows=False), [], 'no shadows drawn: no difference')
            objs[1].data.use_shadow = False
            self.assertNotIn('"Sun"', g.m3_warnings(scene, shadows=True)[0], 'a light without shadows: none to drop')
            mat.light_groups = self.lg(['Rim'], use_default=False)
            w = g.m3_warnings(scene, shadows=False)[0]
            self.assertIn('excluded lighting: it shares no light group with "Sun", so Goo does not light it with it, '
                          'but Fuzion does', w)
            self.assertNotIn('excluded shadows', w)
            mat.light_groups = self.lg()
            objs[0].data.light_groups = self.lg(['Rim'], use_default=False)
            msgs = g.m3_warnings(scene, shadows=True)
            self.assertEqual([m.split('"')[1] for m in msgs], ['Body', 'Floor'],
                             'Key in Rim only: both default-group materials, one message each, by name')
            self.assertTrue(all('excluded lighting: it shares no light group with "Key"' in m for m in msgs))
            objs[0].data.light_groups = self.lg()
            self.assertEqual(g.m3_warnings(scene, shadows=True), [], 'every light meets every material: nothing')
            for o in objs[:3]:
                del o.data.light_groups
            for m in (mat, plain, emit):
                m.__dict__.pop('light_groups', None)
            self.assertEqual(g.m3_warnings(scene, shadows=True), [], 'stock Blender: nothing')
        finally:
            litnodes._material_has = saved_has
            if saved_scenes is None:
                del bpy.data.scenes
            else:
                bpy.data.scenes = saved_scenes

    def test_gpu_fz_in_groups(self):
        """A real GPU (tools/tests/groups_gl_check.py): fz_in_groups answers as
        groups.meet for 97 sets across every word and half boundary, and
        dropping the halves' top bits changes answers (the check notices)."""
        import subprocess
        python = os.environ.get('FUZION_GL_PYTHON') or sys.executable
        out = os.path.join(tempfile.mkdtemp(prefix='fuzion-groups-gl-'), 'groups.json')
        r = subprocess.run([python, os.path.join(HERE, 'groups_gl_check.py'), '--out', out],
                           capture_output=True, text=True, timeout=300)
        if r.returncode == 3 or 'No module named' in r.stderr:
            self.skipTest('no OpenGL 4.5 context or no moderngl')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(out, encoding='utf-8') as f:
            got = json.load(f)
        self.assertEqual((got['cases'], got['wrong']), (97, []))
        self.assertGreater(got['mutation_changes'], 0)


PATCH_0018 = '0018-Let-extensions-add-to-a-material-s-signature-Fuzion-F3.patch'


class _Tree:
    """A stand-in node tree compared by identity, as Blender compares
    datablocks (types.SimpleNamespace would compare equal by content).
    Counts reads of .nodes per tree (the traversal test)."""
    reads = {}

    def __init__(self, name, nodes=(), library=None):
        self.name, self.library, self.bl_idname = name, library, 'ShaderNodeTree'
        self._nodes = list(nodes)

    @property
    def nodes(self):
        _Tree.reads[id(self)] = _Tree.reads.get(id(self), 0) + 1
        return self._nodes


class F3Key(unittest.TestCase):
    """A11 (docs/phase3/F3_A_DESIGN.md 6.3): the light-group key in Armory's
    material signature (engine nodes/shader_info.py group_entries,
    group_signature, stored_group_key, group_recache) and SDK patch 0018's
    extension_signature and extension_recache, run from the patch text."""

    def setUp(self):
        _, self.stubs = import_extension()
        self.si = importlib.import_module('fuzion_armory.nodes.shader_info')
        self.groups = self.si.groups
        self.lights = {}
        self._current = self.groups.current
        self.groups.current = self.current
        _Tree.reads = {}

    def tearDown(self):
        self.groups.current = self._current

    # -- stand-ins --------------------------------------------------------
    def current(self):
        objs = [types.SimpleNamespace(name=n, data=d) for n, d in sorted(self.lights.items())]
        mapping = self.groups.mapping_for(objs)
        return mapping, {o.name: mapping.light_set(o.data) for o in objs}

    @staticmethod
    def lg(names=(), use_default=True):
        return types.SimpleNamespace(groups=[types.SimpleNamespace(name=n, ignore_shadow=False) for n in names],
                                     use_default=use_default, ignore_default_shadow=False)

    def light(self, name, names=(), use_default=True):
        self.lights[name] = types.SimpleNamespace(light_groups=self.lg(names, use_default))

    def info(self, name='Shader Info', linked=('Diffuse Shading',), own=None):
        outs = [types.SimpleNamespace(name=o, identifier=o, is_linked=o in linked)
                for o in ('Diffuse Shading', 'Cast Shadows', 'Self Shadows', 'Ambient Lighting',
                          'Half-lambert factor')]
        n = types.SimpleNamespace(type='SHADERINFO', bl_idname='ShaderNodeShaderInfo', name=name, outputs=outs,
                                  use_own_light_groups=own is not None, inputs=[])
        if own is not None:
            n.light_groups = self.lg(*own)
        return n

    @staticmethod
    def group(name, tree):
        return types.SimpleNamespace(type='GROUP', name=name, node_tree=tree, outputs=[], inputs=[])

    @staticmethod
    def other(name='Emission'):
        return types.SimpleNamespace(type='EMISSION', name=name, outputs=[], inputs=[])

    def material(self, nodes, names=(), use_default=True, name='M', signature=''):
        return types.SimpleNamespace(name=name, node_tree=_Tree(name + '_tree', nodes), signature=signature,
                                     light_groups=self.lg(names, use_default))

    @staticmethod
    def data(*trees):
        return types.SimpleNamespace(node_groups=list(trees))

    def scene_lights(self):
        """The infogroups pattern: a light without the default group, so a
        default-only owner is grouped."""
        self.light('Sun', ['g000'], True)
        self.light('Point', ['g031'], False)
        self.light('Spot', ['g080'], False)

    def key(self, mat, data=None):
        return self.si.key_of(self.si.group_entries(mat, data or self.data()))

    # -- '' cases -----------------------------------------------------------
    def test_empty_key_cases(self):
        si = self.si
        self.scene_lights()
        self.assertEqual(si.group_entries(types.SimpleNamespace(name='N', node_tree=None), self.data()), [])
        self.assertEqual(self.key(self.material([self.other()])), '', 'no Shader Info')
        self.assertEqual(self.key(self.material([self.info(linked=())], ['g031'])), '', 'nothing linked')
        self.assertEqual(self.key(self.material([self.info(linked=('Ambient Lighting', 'Self Shadows'))], ['g031'])),
                         '', 'no set-reading output linked (Self Shadows is not one until gate 2c reads sets)')
        self.lights.clear()
        self.light('Sun')
        self.light('Point', ['g031'])
        mat = self.material([self.info(), self.info('Shader Info.001', linked=('Cast Shadows',))])
        entries = si.group_entries(mat, self.data())
        self.assertEqual([v for _, v in entries], ['all', 'all'], 'every light meets the default group')
        self.assertEqual(si.key_of(entries), '', 'all ungrouped: the signature stays stock\'s')
        self.assertEqual(si.key_of([]), '')

    def test_key_format_and_set_outputs(self):
        si = self.si
        self.scene_lights()
        k = self.key(self.material([self.info()], ['g031']))
        self.assertRegex(k, r'^\|fzgroups:[0-9a-f]{64}$')
        self.assertEqual(len(k), si.KEY_LENGTH)
        self.assertEqual(si.SET_OUTPUTS, si.LOOP_OUTPUTS)
        import inspect
        self.assertIn('name in SET_OUTPUTS', inspect.getsource(si.parse_shader_info),
                      'the parser and the key read one definition')
        for out in si.SET_OUTPUTS:
            self.assertNotEqual(self.key(self.material([self.info(linked=(out,))], ['g031'])), '', out)

    # -- determinism --------------------------------------------------------
    def test_determinism_across_sessions_and_orders(self):
        self.scene_lights()
        nodes = [self.info('A', own=(['g031'], False)), self.info('B', own=(['g080'], True)), self.other()]
        k1 = self.key(self.material(nodes))
        k2 = self.key(self.material(list(reversed(nodes))))
        self.assertEqual(k1, k2, 'tree order does not matter (entries sorted by path)')
        lights = dict(self.lights)
        self.lights = dict(reversed(list(lights.items())))
        self.assertEqual(self.key(self.material(nodes)), k1, 'light order does not matter (code-point order)')
        # A second session: the engine imported afresh
        _, self.stubs = import_extension()
        si2 = importlib.import_module('fuzion_armory.nodes.shader_info')
        self.assertIsNot(si2, self.si)
        si2.groups.current = self.current
        self.assertEqual(si2.key_of(si2.group_entries(self.material(nodes), self.data())), k1)

    # -- what changes the key ---------------------------------------------------
    def test_bit_shift_changes_named_but_not_default_only(self):
        self.scene_lights()
        named = self.material([self.info()], ['g031'], False, name='Named')
        dflt = self.material([self.info()], [], True, name='Default')
        before = self.key(named), self.key(dflt)
        self.assertNotEqual(before[1], '', 'default-only is grouped while a light lacks the default group')
        self.light('Lost', ['!F3 first'], False)  # sorts before every other name: every named bit shifts
        after = self.key(named), self.key(dflt)
        self.assertNotEqual(after[0], before[0], 'g031 moved one bit up')
        self.assertEqual(after[1], before[1], 'the default bit (127) does not move')

    def test_flips_in_both_directions(self):
        self.scene_lights()
        mat = self.material([self.info()], ['g031'], False)
        grouped = self.key(mat)
        self.assertNotEqual(grouped, '')
        mat.light_groups = self.lg(['g000', 'g031', 'g080'], True)
        self.assertEqual(self.key(mat), '', 'grouped to ungrouped')
        mat.light_groups = self.lg(['g031'], False)
        self.assertEqual(self.key(mat), grouped, 'and back')

    def test_swapping_two_instances_sets_changes_the_key(self):
        self.scene_lights()
        a, b = self.info('A', own=(['g031'], False)), self.info('B', own=(['g080'], False))
        k = self.key(self.material([a, b]))
        a.light_groups, b.light_groups = b.light_groups, a.light_groups
        self.assertNotEqual(self.key(self.material([a, b])), k, 'the entries carry paths, not a multiset of sets')

    # -- structural paths -------------------------------------------------------
    def test_structural_paths(self):
        si = self.si
        self.scene_lights()
        local = _Tree('Shared', [self.info(own=(['g031'], False))])
        linked = _Tree('Shared', [self.info(own=(['g080'], False))], library='lib.blend')
        inner = _Tree('Inner', [self.info(own=(['g031'], False))])
        outer = _Tree('Outer', [self.group('InnerNode', inner)])
        mat = self.material([self.group('Local', local), self.group('Linked', linked),
                             self.group('RepA', local), self.group('RepB', local), self.group('OuterNode', outer)])
        d = self.data(local, linked, inner, outer)
        paths = [p for p, _ in si.group_entries(mat, d)]
        self.assertEqual(paths, [['Linked', 'Shader Info'], ['Local', 'Shader Info'],
                                 ['OuterNode', 'InnerNode', 'Shader Info'], ['RepA', 'Shader Info'],
                                 ['RepB', 'Shader Info']])
        k = si.key_of(si.group_entries(mat, d))
        # Same-named datablocks never overwrite each other's entries
        linked._nodes[0].light_groups = self.lg(['g031'], False)
        self.assertNotEqual(si.key_of(si.group_entries(mat, d)), k, 'the linked group\'s change shows')
        linked._nodes[0].light_groups = self.lg(['g080'], False)
        self.assertEqual(si.key_of(si.group_entries(mat, d)), k)
        inner._nodes[0].light_groups = self.lg(['g080'], False)
        self.assertNotEqual(si.key_of(si.group_entries(mat, d)), k, 'a nested instance\'s change shows')
        import json as _json
        blob = _json.dumps(si.group_entries(mat, d))
        self.assertNotRegex(blob, r'0x[0-9a-f]{6,}|<.*object at', 'no pointer or session identifier')

    # -- traversal --------------------------------------------------------------
    def test_deep_and_repeated_groups_without_shader_info_are_not_walked(self):
        si = self.si
        self.scene_lights()
        trees = [_Tree('Leaf', [self.other()])]
        for i in range(600):  # deeper than any recursion limit; the first ten levels each use the one below twice
            trees.append(_Tree(f'L{i}', [self.group(f'n{i}', trees[-1])]
                               + ([self.group(f'r{i}', trees[-1])] if i < 10 else [])))
        mat = self.material([self.group('Top', trees[-1])] * 12 + [self.info()], ['g031'], False)
        d = self.data(*trees)
        relevant = si.relevant_groups(d)
        self.assertEqual(relevant, [])
        _Tree.reads = {}
        si.relevant_groups(d)
        scan = dict(_Tree.reads)
        _Tree.reads = {}
        entries = si.group_entries(mat, d)
        walked = {k: v - scan.get(k, 0) for k, v in _Tree.reads.items()}
        self.assertEqual([p for p, _ in entries], [['Shader Info']])
        self.assertEqual({k for k, v in walked.items() if v}, {id(mat.node_tree)},
                         'only the material\'s own tree is walked')

    def test_group_that_contains_itself(self):
        si = self.si
        self.scene_lights()
        loop = _Tree('Loop')
        loop._nodes = [self.group('Self', loop), self.other()]
        mat = self.material([self.group('L', loop), self.info()], ['g031'], False)
        d = self.data(loop)
        self.assertEqual(si.relevant_groups(d), [], 'the relevance pass ends')
        self.assertEqual([p for p, _ in si.group_entries(mat, d)], [['Shader Info']], 'not walked: no Shader Info')
        loop._nodes.append(self.info('Inside'))
        self.assertEqual(si.relevant_groups(d), [loop])
        with self.assertRaisesRegex(RuntimeError, 'contains itself'):
            si.group_entries(mat, d)

    # -- stored keys and the recheck -----------------------------------------
    def test_stored_group_key(self):
        si = self.si
        key = si.KEY_PREFIX + 'ab' * 32
        self.assertEqual(si.stored_group_key('BSDF_PRINCIPLEDOUTPUT_MATERIAL|cull:x' + key), key, 'exporter format')
        self.assertEqual(si.stored_group_key('mat_' + 'SHADERINFO' * 3 + '0_skin0' + key), key, 'batch format')
        self.assertEqual(si.stored_group_key(''), '')
        self.assertEqual(si.stored_group_key(None), '')
        self.assertEqual(si.stored_group_key('short' + key[:-1]), '', 'one digit short')
        self.assertEqual(si.stored_group_key('x' + si.KEY_PREFIX + 'AB' * 32), '', 'upper case is no key')
        self.assertEqual(si.stored_group_key('x' + si.KEY_PREFIX + 'g' * 64), '', 'not hex')
        self.assertEqual(si.stored_group_key(key + 'x'), '', 'not at the end')
        self.assertEqual(si.stored_group_key(key), key)

    def test_group_recache(self):
        si = self.si
        self.scene_lights()
        mat = self.material([self.info()], ['g031'], False)
        key = self.key(mat)
        orig = si.group_signature
        try:
            si.group_signature = lambda m: si.key_of(si.group_entries(m, self.data()))
            mat.signature = 'SIG' + key
            self.assertFalse(si.group_recache(mat), 'stored key equals the key now')
            mat.signature = 'SIG'
            self.assertTrue(si.group_recache(mat), 'no stored key, a key now')
            mat.signature = 'SIG' + si.KEY_PREFIX + '0' * 64
            self.assertTrue(si.group_recache(mat), 'another key stored')
            plain = self.material([self.other()], signature='SIG')
            self.assertFalse(si.group_recache(plain), 'neither has a key: caching unchanged')
            mat.light_groups = self.lg(['g000', 'g031', 'g080'], True)
            mat.signature = 'SIG' + key
            self.assertTrue(si.group_recache(mat), 'a key stored, none now (became ungrouped)')
        finally:
            si.group_signature = orig

    def test_hooks_registered(self):
        import_extension()
        si = importlib.import_module('fuzion_armory.nodes.shader_info')
        hooks = {}
        importlib.import_module('fuzion_armory.hooks').register(
            types.SimpleNamespace(register_extension_hook=hooks.__setitem__))
        self.assertIs(hooks['material_signature'], si.group_signature)
        self.assertIs(hooks['material_recache'], si.group_recache)

    # -- SDK patch 0018 -------------------------------------------------------
    def patch_text(self):
        with open(os.path.join(REPO, 'sdk', 'patches', PATCH_0018), encoding='utf-8') as f:
            return f.read()

    def patched_functions(self, hooks):
        """extension_signature and extension_recache executed from the
        patch's own text, with 0007's call_extension_hook."""
        text = patch_file_section(self.patch_text(), 'armory/blender/arm/material/node_meta.py')
        body = patch_post_image(text, 1)
        body = body[body.index('def extension_signature'):body.index('def _load_extensions')]
        ns = {'EXTENSION_HOOKS': hooks}

        def call_extension_hook(name, *args, default=None):
            func = ns['EXTENSION_HOOKS'].get(name)
            return default if func is None else func(*args)
        ns['call_extension_hook'] = call_extension_hook
        exec(compile(body, PATCH_0018, 'exec'), ns)  # noqa: S102 - the repository's own patch
        return ns['extension_signature'], ns['extension_recache']

    def test_patch_functions(self):
        mat = types.SimpleNamespace(name='M')
        sig, recache = self.patched_functions({})
        self.assertEqual(sig(mat), '', 'no hook: nothing appended')
        self.assertFalse(recache(mat), 'no hook: no recheck')
        self.assertEqual(sig(None), '')
        self.assertFalse(recache(None))
        sig, recache = self.patched_functions({'material_signature': lambda m: '|k', 'material_recache': lambda m: 1})
        self.assertEqual(sig(mat), '|k')
        self.assertIs(recache(mat), True)
        sig, _ = self.patched_functions({'material_signature': lambda m: None})
        with self.assertRaises(TypeError):
            sig(mat)
        sig, recache = self.patched_functions({'material_signature': lambda m: 1 / 0,
                                               'material_recache': lambda m: 1 / 0})
        with self.assertRaises(ZeroDivisionError):
            sig(mat)
        with self.assertRaises(ZeroDivisionError):
            recache(mat)

    def test_patch_scope(self):
        text = self.patch_text()
        self.assertEqual(set(re.findall(r'^diff --git a/(\S+) b/', text, re.M)),
                         {'armory/blender/arm/exporter.py', 'armory/blender/arm/material/mat_batch.py',
                          'armory/blender/arm/material/node_meta.py'})
        ex = patch_file_section(text, 'armory/blender/arm/exporter.py')
        removed = [ln for ln in ex.splitlines() if ln.startswith('-') and not ln.startswith('---')]
        self.assertEqual(len(removed), 1, 'one stock line replaced: the signature\'s return')
        self.assertIn('+ node_meta.extension_signature(mat))', ex.replace('  ', ''), 'appended last')
        post = patch_post_image(ex, 1)
        self.assertLess(post.index('if wrd.arm_batch_materials:'), post.index('node_meta.extension_recache(mat)'))
        self.assertLess(post.index('mat.arm_cached = False'), post.index('mat_batch.build('),
                        'the recheck runs before mat_batch.build, only with Batch Materials on')
        mb = patch_file_section(text, 'armory/blender/arm/material/mat_batch.py')
        added = [ln[1:].strip() for ln in mb.splitlines() if ln.startswith('+') and not ln.startswith('+++')]
        self.assertEqual(added[-1].split('#')[0].strip(), 'sign += extension_signature(mat)')
        self.assertNotRegex(mb, r'^-(?!--)', 'mat_batch: lines added only')
        post = patch_post_image(mb, 0)
        self.assertLess(post.index('sign += extension_signature(mat)'), post.index('return sign'))


class C27Compare(unittest.TestCase):
    """F3A-10 option (a) (docs/phase3/F3_A_DESIGN.md 11.3): c27_compare keeps
    the raw byte-for-byte result apart from the three recognised C27 kinds,
    accepts each kind only with all of its conditions, and rejects every
    other difference. Synthetic exports in both formats (JSON, ArmPack)."""

    VM = b'#version 450\nin vec3 pos;\nvoid main() { gl_Position = vec4(pos, 1.0); }\n'
    VS = b'#version 450\nin vec3 pos;\nuniform mat4 LWVP;\nvoid main() { gl_Position = LWVP * vec4(pos, 1.0); }\n'
    FRAG = '#version 450\nout vec4 c;\nvoid main() {{ c = fz_shader_info_g(ivec4({n}, 0, 0, 0)); }} // {m}\n'

    @staticmethod
    def _ap(o):
        """A minimal ArmPack writer for the fixtures (fix maps and arrays)."""
        import c27_compare
        if isinstance(o, dict):
            assert len(o) <= 15
            return bytes([0x80 | len(o)]) + b''.join(C27Compare._ap(k) + C27Compare._ap(v)
                                                     for k, v in sorted(o.items()))
        if isinstance(o, list):
            assert len(o) <= 15
            return bytes([0x90 | len(o)]) + b''.join(C27Compare._ap(v) for v in o)
        if isinstance(o, bool):
            return b'\xc3' if o else b'\xc2'
        if isinstance(o, str):
            return c27_compare._pack_str(o)
        assert isinstance(o, int) and 0 <= o < 128
        return bytes([o])

    def _data(self, fmt, mat, vert):
        """<mat>_data: contexts mesh and shadowmap; vert: {context: name}."""
        sd = {'shader_datas': [{'name': mat, 'contexts': [
            {'name': c, 'vertex_shader': vert[c], 'fragment_shader': f'{mat}_{c}.frag', 'compare_mode': 'less',
             'depth_write': True, 'constants': []} for c in ('mesh', 'shadowmap')]}]}
        if fmt == 'json':
            return json.dumps(sd, sort_keys=True, indent=4).encode('utf-8')
        return self._ap(sd)

    def _exports(self, fmt, b='B_Mat'):
        """(fresh, cached): A_Mat writes the shared vertex shaders; in the
        fresh export B and C name A_Mat's; in the cached one B writes its own
        shadowmap copy and B and C name it (C27-A, two C27-B)."""
        ext = 'json' if fmt == 'json' else 'arm'
        mats = ('A_Mat', b, 'C_Mat')
        fresh = {'Shaders/A_Mat_mesh.vert.glsl': self.VM, 'Shaders/A_Mat_shadowmap.vert.glsl': self.VS,
                 f'Assets/Scene.{ext}': b'scene ' + fmt.encode() + b'\n' * 40}
        for i, m in enumerate(mats):
            for c in ('mesh', 'shadowmap'):
                fresh[f'Shaders/{m}_{c}.frag.glsl'] = self.FRAG.format(n=3 + i, m=f'{m}_{c}').encode()
            fresh[f'Shaders/{m}_data.{ext}'] = self._data(
                fmt, m, {'mesh': 'A_Mat_mesh.vert', 'shadowmap': 'A_Mat_shadowmap.vert'})
        cached = dict(fresh)
        cached[f'Shaders/{b}_shadowmap.vert.glsl'] = self.VS
        for m in (b, 'C_Mat'):
            cached[f'Shaders/{m}_data.{ext}'] = self._data(
                fmt, m, {'mesh': 'A_Mat_mesh.vert', 'shadowmap': f'{b}_shadowmap.vert'})
        return fresh, cached

    def _orphan(self, fmt):
        """(fresh, cached, written, previous): a duplicate an earlier cached
        export left, named by nothing now (C27-C)."""
        import c27_compare
        fresh, _ = self._exports(fmt)
        cached = dict(fresh)
        cached['Shaders/B_Mat_shadowmap.vert.glsl'] = self.VS
        previous = {k: c27_compare.sha(v) for k, v in cached.items()}
        return fresh, cached, {'Shaders/A_Mat_mesh.frag.glsl'}, previous

    def _assert_rejected(self, r, why=None):
        self.assertFalse(r['equivalent'])
        self.assertFalse(r['raw']['identical'])
        if why is not None:
            self.assertTrue(any(why in u['reason'] for u in r['unexpected'])
                            or any(why in m for m in r['shader_content']['mismatch'] + r['shader_content']['unresolved']),
                            [u['reason'] for u in r['unexpected']])

    # ---------------------------------------------------------------- positive
    def test_identical_exports(self):
        import c27_compare
        for fmt in ('json', 'arm'):
            fresh, _ = self._exports(fmt)
            r = c27_compare.compare(dict(fresh), fresh)
            self.assertTrue(r['raw']['identical'], fmt)
            self.assertTrue(r['equivalent'], fmt)
            self.assertEqual(r['recognised'], [])
            self.assertEqual(r['counts'], {'C27-A': 0, 'C27-B': 0, 'C27-C': 0})
            self.assertEqual(r['shader_content']['references'], 12)  # 3 materials x 2 contexts x 2 stages

    def test_c27_a_and_b_json_and_armpack(self):
        import c27_compare
        for fmt, b in (('json', 'B_Mat'), ('arm', 'B_Mat'), ('arm', 'B_Material_With_A_Rather_Long_Name')):
            ext = 'json' if fmt == 'json' else 'arm'
            fresh, cached = self._exports(fmt, b)
            r = c27_compare.compare(cached, fresh)
            self.assertTrue(r['equivalent'], (fmt, b, r['unexpected']))
            self.assertEqual(r['unexpected'], [])
            self.assertTrue(r['shader_content']['equal'])
            self.assertEqual(r['counts'], {'C27-A': 1, 'C27-B': 2, 'C27-C': 0})
            # raw stays visible: never identical
            self.assertFalse(r['raw']['identical'])
            self.assertEqual(r['raw']['only_cached'], [f'Shaders/{b}_shadowmap.vert.glsl'])
            self.assertEqual(r['raw']['differ'], sorted([f'Shaders/{b}_data.{ext}', f'Shaders/C_Mat_data.{ext}']))
            a = next(x for x in r['recognised'] if x['kind'] == 'C27-A')
            self.assertEqual((a['original'], a['owner'], a['named_by']),
                             ('Shaders/A_Mat_shadowmap.vert.glsl', f'Shaders/{b}_data.{ext} shadowmap', 2))
            for x in r['recognised']:
                if x['kind'] == 'C27-B':
                    self.assertEqual(x['fields'], [{'cached': f'{b}_shadowmap.vert', 'fresh': 'A_Mat_shadowmap.vert'}])
                    self.assertTrue(x['bytes_equal_after_substitution'])

    def test_c27_c_orphan_needs_every_condition(self):
        import c27_compare
        for fmt in ('json', 'arm'):
            fresh, cached, written, previous = self._orphan(fmt)
            r = c27_compare.compare(cached, fresh, written, previous)
            self.assertTrue(r['equivalent'], r['unexpected'])
            self.assertEqual(r['counts'], {'C27-A': 0, 'C27-B': 0, 'C27-C': 1})
            self.assertFalse(r['raw']['identical'])
            self.assertEqual(r['raw']['only_cached'], ['Shaders/B_Mat_shadowmap.vert.glsl'])
            # no record of the export before, or of what this one wrote
            self._assert_rejected(c27_compare.compare(cached, fresh, written, None), 'no record of the export before')
            self._assert_rejected(c27_compare.compare(cached, fresh, None, previous), 'no record of the export before')
            # written by this export
            self._assert_rejected(c27_compare.compare(cached, fresh, written | {'Shaders/B_Mat_shadowmap.vert.glsl'},
                                                      previous), 'written by this export')
            # not in the export before with the same bytes
            prev = dict(previous, **{'Shaders/B_Mat_shadowmap.vert.glsl': c27_compare.sha(b'other')})
            self._assert_rejected(c27_compare.compare(cached, fresh, written, prev), 'not in the export before')
            # its bytes differ from its context's fresh vertex shader
            bad = dict(cached, **{'Shaders/B_Mat_shadowmap.vert.glsl': self.VM})
            prev = dict(previous, **{'Shaders/B_Mat_shadowmap.vert.glsl': c27_compare.sha(self.VM)})
            self._assert_rejected(c27_compare.compare(bad, fresh, written, prev), 'no fresh vertex shader with the same')

    # ---------------------------------------------------------------- negative
    def test_negative_cases(self):
        import c27_compare
        for fmt in ('json', 'arm'):
            ext = 'json' if fmt == 'json' else 'arm'
            fresh, cached = self._exports(fmt)
            dup, c_data = 'Shaders/B_Mat_shadowmap.vert.glsl', f'Shaders/C_Mat_data.{ext}'

            def with_(f):
                return c27_compare.compare(f, fresh)
            flip = lambda b: b[:-1] + bytes([b[-1] ^ 1])  # noqa: E731
            # a duplicate that differs by one byte
            self._assert_rejected(with_(dict(cached, **{dup: flip(self.VS)})), 'not a C27 duplicate')
            # a fragment shader changed
            k = 'Shaders/A_Mat_mesh.frag.glsl'
            self._assert_rejected(with_(dict(cached, **{k: flip(cached[k])})), 'shader differs in content')
            # a stale light-group constant
            self._assert_rejected(with_(dict(cached, **{k: cached[k].replace(b'ivec4(3,', b'ivec4(1,')})),
                                  'shader differs in content')
            # a reference that does not resolve
            r = with_(dict(cached, **{c_data: self._data(fmt, 'C_Mat', {'mesh': 'A_Mat_mesh.vert',
                                                                       'shadowmap': 'B_Mat_missing.vert'})}))
            self._assert_rejected(r, 'unresolved shader reference')
            self.assertTrue(r['shader_content']['unresolved'])
            # a reference to a shader with different content (it exists)
            r = with_(dict(cached, **{c_data: self._data(fmt, 'C_Mat', {'mesh': 'A_Mat_mesh.vert',
                                                                       'shadowmap': 'A_Mat_mesh.vert'})}))
            self._assert_rejected(r, 'differ in content')
            self.assertFalse(r['shader_content']['equal'])
            # an unrelated scene file
            s = f'Assets/Scene.{ext}'
            self._assert_rejected(with_(dict(cached, **{s: flip(cached[s])})), 'scene data differs')
            # unexpected files outside the C27 kinds
            self._assert_rejected(with_(dict(cached, **{'Shaders/X_mesh.frag.glsl': b'x'})), 'not a vertex shader')
            self._assert_rejected(with_(dict(cached, **{'Assets/extra.json': b'{}'})), 'not a vertex shader')
            # unrelated shader metadata, in a C27-B file and in an untouched one
            for d in (c_data, f'Shaders/A_Mat_data.{ext}'):
                raw = cached[d].replace(b'less', b'lesx')
                self.assertNotEqual(raw, cached[d])
                self._assert_rejected(with_(dict(cached, **{d: raw})))
            # the metadata change alone, with no C27 duplicate anywhere
            raw = fresh[c_data].replace(b'less', b'lesx')
            r = c27_compare.compare(dict(fresh, **{c_data: raw}), fresh)
            self._assert_rejected(r, 'outside its vertex_shader fields')
            # an expected file missing, or empty
            f = dict(cached)
            del f['Shaders/A_Mat_mesh.frag.glsl']
            self._assert_rejected(with_(f), 'missing from the cached export')
            self._assert_rejected(with_(dict(cached, **{s: b''})), 'empty file')
            # empty in both: the raw result stays identical, but it is still rejected
            r = c27_compare.compare(dict(fresh, **{s: b''}), dict(fresh, **{s: b''}))
            self.assertTrue(r['raw']['identical'])
            self.assertFalse(r['equivalent'])
            self.assertIn('empty file in the cached export', [u['reason'] for u in r['unexpected']])
            # the original a duplicate stands for is missing
            f = dict(cached)
            del f['Shaders/A_Mat_shadowmap.vert.glsl']
            self._assert_rejected(with_(f))
            # a duplicate not named after the material and context that use it
            f = dict(cached)
            f['Shaders/Other_mesh.vert.glsl'] = f.pop(dup)
            for m in ('B_Mat', 'C_Mat'):
                f[f'Shaders/{m}_data.{ext}'] = self._data(fmt, m, {'mesh': 'A_Mat_mesh.vert',
                                                                   'shadowmap': 'Other_mesh.vert'})
            self._assert_rejected(with_(f), 'cannot be attributed to C27')
            # named after a material, but that material does not use it
            f = dict(cached)
            f[f'Shaders/B_Mat_data.{ext}'] = fresh[f'Shaders/B_Mat_data.{ext}']
            self._assert_rejected(with_(f), 'cannot be attributed to C27')
            # a copy no shader data names and no material context is named after
            f = dict(fresh, **{'Shaders/NotAMaterial_shadowmap.vert.glsl': self.VS})
            prev = {k: c27_compare.sha(v) for k, v in f.items()}
            self._assert_rejected(c27_compare.compare(f, fresh, set(), prev), 'named after no material')

    def test_negative_controls_on_a_synthetic_pair(self):
        import c27_compare
        import run_tests
        for fmt in ('json', 'arm'):
            fresh, cached = self._exports(fmt)
            out = c27_compare.negative_controls(cached, fresh, set(), {})
            self.assertEqual([c['case'] for c in out], ['unmutated'] + list(run_tests.F3_C27_CONTROL_CASES))
            for c in out:
                self.assertTrue(c['applicable'], (fmt, c))
                self.assertTrue(c['ok'], (fmt, c))

    # ------------------------------------------------------------- reporting
    def test_records_keep_raw_identity_apart(self):
        import c27_compare
        import run_tests
        fresh, cached = self._exports('json')
        good = c27_compare.compare(cached, fresh)
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests._f3_c27_records(res, 'f3.a4.x', {'fresh': {'c27': good}})
        st = {c['id']: c for c in res.cases}
        self.assertEqual(st['f3.a4.x.raw_byte_identity']['status'], 'info')
        self.assertTrue(st['f3.a4.x.raw_byte_identity']['detail'].startswith('NOT byte-identical'))
        self.assertIn('C27-A 1', st['f3.a4.x.c27_recognised']['detail'])
        self.assertEqual(st['f3.a4.x.shader_content']['status'], 'pass')
        self.assertEqual(st['f3.a4.x.no_unexpected_difference']['status'], 'pass')
        self.assertEqual(st['f3.a4.x.comparison']['status'], 'pass')
        # identical exports: raw identical, nothing recognised
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests._f3_c27_records(res, 'f3.a4.y', {'fresh': {'c27': c27_compare.compare(dict(fresh), fresh)}})
        st = {c['id']: c for c in res.cases}
        self.assertTrue(st['f3.a4.y.raw_byte_identity']['detail'].startswith('byte-identical'))
        # a rejected pair fails; a missing record fails
        bad = c27_compare.compare(dict(cached, **{'Shaders/A_Mat_mesh.frag.glsl': b'x'}), fresh)
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests._f3_c27_records(res, 'f3.a4.z', {'fresh': {'c27': bad}})
        st = {c['id']: c['status'] for c in res.cases}
        self.assertEqual(st['f3.a4.z.no_unexpected_difference'], 'fail')
        self.assertEqual(st['f3.a4.z.comparison'], 'fail')
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests._f3_c27_records(res, 'f3.a4.w', {'fresh': {}})
        self.assertEqual({c['id']: c['status'] for c in res.cases},
                         {'f3.a4.w.comparison': 'fail', 'f3.a4.w.shader_content': 'fail',
                          'f3.a4.w.no_unexpected_difference': 'fail'})

    def _a6_step(self, name, written, c27, new=True):
        cl = {g: {'material_shader': True, 'new_file': new, 'fragment_of': [] if g.endswith('.vert.glsl') else ['M']}
              for g in written}
        return {'step': name, 'glsl_written': written, 'glsl_written_classified': cl, 'written': written,
                'frag_written': [g for g in written if g.endswith('.frag.glsl')], 'fresh': {'c27': c27}}

    def _a6(self, steps):
        import run_tests
        res = run_tests.Results()
        rep = {'f3': {'rewrites': {'steps': steps}}}
        with contextlib.redirect_stdout(io.StringIO()):  # the records are read below, not printed
            run_tests.check_f3_a6(res, rep)
        return {c['id']: (c['status'], c['detail']) for c in res.cases}

    def test_a6_allows_only_recognised_duplicates_in_the_first_cached_export(self):
        import c27_compare
        fresh, cached = self._exports('json')
        good = c27_compare.compare(cached, fresh)
        dup = 'Shaders/B_Mat_shadowmap.vert.glsl'
        same = c27_compare.compare(dict(cached), cached)

        def steps(first, second=(), third=(), c27_2=None):
            out = [self._a6_step('again_cached', list(first), good),
                   self._a6_step('again_cached_2', list(second), c27_2 or good, new=False),
                   self._a6_step('again_cached_3', list(third), c27_2 or good, new=False)]
            for n in ('rename_order_kept', 'light_edit_no_input', 'unrelated_material_edit'):
                out.append(self._a6_step(n, [], same))
            return out
        st = self._a6(steps([dup]))
        self.assertEqual(st['f3.a6.again_cached.no_shader_rewrite'][0], 'pass')
        self.assertEqual(st['f3.a6.again_cached_2.no_shader_rewrite'][0], 'pass')
        self.assertEqual(st['f3.a6.c27_stability'][0], 'pass')
        self.assertEqual(st['f3.a6.c27_repeat_writes'][0], 'info')
        # a fragment shader written with it: fails
        st = self._a6(steps([dup, 'Shaders/A_Mat_mesh.frag.glsl']))
        self.assertEqual(st['f3.a6.again_cached.no_shader_rewrite'][0], 'fail')
        # the duplicate written again in a repeated export: no allowance there, and unstable
        st = self._a6(steps([dup], second=[dup]))
        self.assertEqual(st['f3.a6.again_cached_2.no_shader_rewrite'][0], 'fail')
        self.assertIn('no C27 allowance', st['f3.a6.again_cached_2.no_shader_rewrite'][1])
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail')
        self.assertIn('STOP FOR REVIEW', st['f3.a6.c27_stability'][1])
        # duplication that grows across the no-edit exports
        f2 = dict(cached, **{'Shaders/C_Mat_shadowmap.vert.glsl': self.VS})
        grown = c27_compare.compare(f2, fresh, set(), {k: c27_compare.sha(v) for k, v in f2.items()})
        self.assertTrue(grown['equivalent'], grown['unexpected'])
        self.assertEqual(grown['counts']['C27-C'], 1)
        st = self._a6(steps([dup], c27_2=grown))
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail')
        # a written vert file the step's comparison did not recognise
        bad = c27_compare.compare(dict(cached, **{dup: b'changed'}), fresh)
        st = self._a6([self._a6_step('again_cached', [dup], bad)] + steps([dup])[1:])
        self.assertEqual(st['f3.a6.again_cached.no_shader_rewrite'][0], 'fail')
        # a duplicate that is not a new file
        s = steps([dup])
        s[0] = self._a6_step('again_cached', [dup], good, new=False)
        self.assertEqual(self._a6(s)['f3.a6.again_cached.no_shader_rewrite'][0], 'fail')

    def test_previous_stale_steps_are_still_rejected(self):
        import c27_compare
        import run_tests
        fresh, cached = self._exports('json')
        k = 'Shaders/A_Mat_mesh.frag.glsl'
        stale = c27_compare.compare(dict(cached, **{k: cached[k].replace(b'ivec4(3,', b'ivec4(1,')}), fresh)

        def rep(c):
            return {'f3': {'cache': {'steps': [{'step': 'shift_cached', 'stale': ['A_Mat'], 'fresh': {'c27': c}}]}}}
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests.check_f3_c27(res, {}, {'f3_cache': rep(stale)}, {}, True)
        st = {c['id']: c['status'] for c in res.cases}
        self.assertEqual(st['f3.c27.previous_stale_detected'], 'pass')
        res = run_tests.Results()
        with contextlib.redirect_stdout(io.StringIO()):
            run_tests.check_f3_c27(res, {}, {'f3_cache': rep(c27_compare.compare(cached, fresh))}, {}, True)
        st = {c['id']: c['status'] for c in res.cases}
        self.assertEqual(st['f3.c27.previous_stale_detected'], 'fail')


class F3AcceptanceGaps(unittest.TestCase):
    """The F3A-10 review's validation gaps (docs/phase3/F3_A_DESIGN.md
    section 13): A6 must not pass when a cached export's comparison is missing,
    incomplete or not equivalent, or when the C27 duplicates differ across
    the three no-edit cached exports; A4 must not pass when a no-change case
    records changed materials, or when a step is missing, duplicated or not
    expected, in the JSON or the binary run. Synthetic step records built on
    C27Compare's exports (c27_compare.compare's real output); the A4 records
    go through check_f3 itself."""

    A6 = ('fresh', 'again_cached', 'again_cached_2', 'again_cached_3', 'rename_order_kept', 'light_edit_no_input',
          'unrelated_material_edit', 'shift_cached')
    A4 = ('fresh', 'again_cached', 'group_added', 'group_renamed_order_kept', 'group_renamed_order_changed',
          'group_deleted', 'light_deleted', 'light_moved_between_groups', 'light_use_default_toggled',
          'scene_export_toggled_on', 'light_moved_between_scenes', 'node_use_own_toggled', 'node_own_groups_changed',
          'material_groups_changed', 'grouped_to_ungrouped', 'ungrouped_to_grouped', 'nested_instance_changed',
          'repeated_instances_changed', 'local_group_changed_beside_linked_same_name')
    NO_CHANGE = ('again_cached', 'group_renamed_order_kept', 'light_deleted', 'light_moved_between_scenes')
    DUP = 'Shaders/B_Mat_shadowmap.vert.glsl'

    def setUp(self):
        import c27_compare
        self.c = C27Compare('test_identical_exports')
        self.fresh, self.cached = self.c._exports('json')
        self.good = c27_compare.compare(self.cached, self.fresh)  # one C27-A, two C27-B
        self.same = c27_compare.compare(dict(self.cached), self.cached)  # raw identical
        assert self.good['equivalent'] and self.good['counts']['C27-A'] == 1

    # ------------------------------------------------------------------ A6
    def _a6_steps(self, **c27):
        """The rewrites sub-run as f3_checks.sub_cache records it; c27:
        {step: comparison} replacing the default (again_cached writes the
        C27-A duplicate; the repeated exports see it again, unwritten)."""
        out = []
        for n in self.A6:
            c = c27.get(n, self.same if n in ('fresh', 'shift_cached') else self.good)
            written = [self.DUP] if n == 'again_cached' else []
            out.append(self.c._a6_step(n, written, c, new=n == 'again_cached'))
        return out

    def test_a6_valid_records_pass(self):
        st = self.c._a6(self._a6_steps())
        for n in self.A6[1:]:
            self.assertEqual(st[f'f3.a6.{n}.comparison'][0], 'pass', (n, st[f'f3.a6.{n}.comparison']))
        for n in ('again_cached', 'again_cached_2', 'again_cached_3', 'rename_order_kept', 'light_edit_no_input',
                  'unrelated_material_edit'):
            self.assertEqual(st[f'f3.a6.{n}.no_shader_rewrite'][0], 'pass', n)
        self.assertEqual(st['f3.a6.c27_stability'][0], 'pass', st['f3.a6.c27_stability'])
        self.assertEqual(st['f3.a6.steps'][0], 'pass', st['f3.a6.steps'])

    def test_a6_missing_comparison_in_the_last_repeated_export(self):
        st = self.c._a6(self._a6_steps(again_cached_3=None))
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail', st['f3.a6.c27_stability'])
        self.assertEqual(st['f3.a6.again_cached_3.comparison'][0], 'fail')
        self.assertIn('no C27 comparison recorded', st['f3.a6.again_cached_3.comparison'][1])

    def test_a6_unexpected_asset_in_the_second_cached_export(self):
        import c27_compare
        extra = c27_compare.compare(dict(self.cached, **{'Assets/extra.bin': b'not in the fresh export'}), self.fresh)
        self.assertFalse(extra['equivalent'])
        self.assertFalse(extra['no_unexpected'])
        st = self.c._a6(self._a6_steps(again_cached_2=extra))
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail', st['f3.a6.c27_stability'])
        self.assertEqual(st['f3.a6.again_cached_2.comparison'][0], 'fail')
        self.assertIn('Assets/extra.bin', st['f3.a6.again_cached_2.comparison'][1])

    def test_a6_duplicate_set_shrinks_on_the_third_export(self):
        import c27_compare
        gone = c27_compare.compare(dict(self.fresh), self.fresh)  # the duplicate gone, all else as fresh
        self.assertTrue(gone['equivalent'])
        st = self.c._a6(self._a6_steps(again_cached_3=gone))
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail', st['f3.a6.c27_stability'])
        self.assertIn('disappeared', st['f3.a6.c27_stability'][1])
        self.assertEqual(st['f3.a6.again_cached_3.comparison'][0], 'pass')  # the comparison itself is fine

    def test_a6_duplicate_set_differs_in_the_second_export_only(self):
        import c27_compare
        gone = c27_compare.compare(dict(self.fresh), self.fresh)
        st = self.c._a6(self._a6_steps(again_cached_2=gone))  # gone, then back in the third
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail', st['f3.a6.c27_stability'])

    def test_a6_incomplete_comparison_record(self):
        for drop in ('raw', 'recognised', 'counts', 'shader_content', 'equivalent', 'unexpected'):
            c = {k: v for k, v in self.good.items() if k != drop}
            st = self.c._a6(self._a6_steps(again_cached_2=c))
            self.assertEqual(st['f3.a6.again_cached_2.comparison'][0], 'fail', drop)
            self.assertEqual(st['f3.a6.c27_stability'][0], 'fail', drop)
        # present but inconsistent: counts that do not match the recognised list
        c = dict(self.good, counts={'C27-A': 0, 'C27-B': 2, 'C27-C': 0})
        st = self.c._a6(self._a6_steps(again_cached_3=c))
        self.assertEqual(st['f3.a6.again_cached_3.comparison'][0], 'fail')
        # a raw difference the recognised list does not cover
        c = dict(self.good, recognised=[r for r in self.good['recognised'] if r['kind'] != 'C27-B'],
                 counts={'C27-A': 1, 'C27-B': 0, 'C27-C': 0})
        st = self.c._a6(self._a6_steps(rename_order_kept=c))
        self.assertEqual(st['f3.a6.rename_order_kept.comparison'][0], 'fail')

    def test_a6_each_cached_export_needs_an_equivalent_comparison(self):
        import c27_compare
        bad = c27_compare.compare(dict(self.cached, **{'Assets/Scene.json': b'changed'}), self.fresh)
        self.assertFalse(bad['equivalent'])
        for n in ('rename_order_kept', 'light_edit_no_input', 'unrelated_material_edit', 'shift_cached'):
            st = self.c._a6(self._a6_steps(**{n: bad}))
            self.assertEqual(st[f'f3.a6.{n}.comparison'][0], 'fail', n)

    def test_a6_first_export_allowance_needs_a_verified_comparison(self):
        # the duplicate recognised and no_unexpected set, but the verdict
        # not equivalent: the write is not a verified C27-A duplicate
        c = dict(self.good, equivalent=False)
        st = self.c._a6(self._a6_steps(again_cached=c))
        self.assertEqual(st['f3.a6.again_cached.no_shader_rewrite'][0], 'fail', st['f3.a6.again_cached.no_shader_rewrite'])
        self.assertEqual(st['f3.a6.again_cached.comparison'][0], 'fail')
        # the repeated exports still may not write it
        steps = self._a6_steps()
        steps[3] = self.c._a6_step('again_cached_3', [self.DUP], self.good, new=False)
        st = self.c._a6(steps)
        self.assertEqual(st['f3.a6.again_cached_3.no_shader_rewrite'][0], 'fail')
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail')

    def test_a6_duplicated_step_is_rejected(self):
        # two again_cached_3 records: the first without a comparison; the
        # lookup by name keeps the second, so only the step list sees it
        steps = self._a6_steps()
        steps.insert(3, self.c._a6_step('again_cached_3', [], None, new=False))
        st = self.c._a6(steps)
        self.assertEqual(st['f3.a6.steps'][0], 'fail', st.get('f3.a6.steps'))
        self.assertIn('again_cached_3', st['f3.a6.steps'][1])
        self.assertEqual(st['f3.a6.c27_stability'][0], 'fail')
        # a step missing, and one not expected
        steps = [s for s in self._a6_steps() if s['step'] != 'light_edit_no_input']
        steps.append(self.c._a6_step('again_cached_4', [], self.good, new=False))
        st = self.c._a6(steps)
        self.assertEqual(st['f3.a6.steps'][0], 'fail')
        self.assertIn('light_edit_no_input', st['f3.a6.steps'][1])
        self.assertIn('again_cached_4', st['f3.a6.steps'][1])
        self.assertEqual(st['f3.a6.light_edit_no_input.comparison'][0], 'fail')

    # ------------------------------------------------------------------ A4
    def _a4_rep(self, fmt, names=None, oracle=None, c27=None):
        """One A4 phase's report as f3_checks.sub_changes records it: 24
        Shader Info materials correct in every step; oracle_changed [] for
        the no-change cases and one material for the others."""
        import c27_compare
        fresh, cached = self.c._exports('json' if fmt == 'json' else 'arm')
        good = c27_compare.compare(cached, fresh)
        scene = 'Scene.json' if fmt == 'json' else 'Scene.arm'
        steps = []
        for i, n in enumerate(names or self.A4):
            oc = None if i == 0 else ([] if n in self.NO_CHANGE else ['S2R_GrpNamedHL_Mat'])
            oc = (oracle or {}).get(n, oc)
            s = {'step': n, 'info_materials': 24, 'correct': 24, 'stale': [], 'written': [], 'frag_written': [],
                 'glsl_written': [], 'changed': None if i == 0 else [], 'frag_changed': None if i == 0 else [],
                 'scene_files': {scene: 1200}, 'oracle_changed': oc}
            if i:
                s['fresh'] = {'equal': False, 'constants_differ': [], 'fresh_stale': [], 'expected_scene_file': scene,
                              'missing_scene_file': [], 'empty_scene_files': [], 'dimension_differences': [],
                              'c27': (c27 or {}).get(n, good)}
            steps.append(s)
        return {'steps': [], 'f3': {'scene_data': fmt, 'changes': {'steps': steps}}}

    def _a4(self, json_rep, binary_rep):
        """check_f3 on the A4 phases alone; the A4 records by id."""
        import run_tests
        from unittest import mock
        fz = {}
        if json_rep is not None:
            fz['f3_changes_json'] = json_rep
        if binary_rep is not None:
            fz['f3_changes_binary'] = binary_rep
        res = run_tests.Results()
        noop = mock.MagicMock(return_value=None)
        with mock.patch.multiple(run_tests, check_f3_batch=noop, check_f3_a8=noop, check_f3_a11b=noop,
                                 check_f3_a15=noop, check_f3_c27=noop), \
                contextlib.redirect_stdout(io.StringIO()):
            run_tests.check_f3(res, {'fuzion': fz}, {})
        return {c['id']: (c['status'], c['detail']) for c in res.cases if c['id'].startswith('f3.a4.')}

    def test_a4_valid_records_pass(self):
        st = self._a4(self._a4_rep('json'), self._a4_rep('binary'))
        bad = {k: v for k, v in st.items() if v[0] == 'fail'}
        self.assertEqual(bad, {})
        for fmt in ('json', 'binary'):
            self.assertEqual(st[f'f3.a4.{fmt}.steps'][0], 'pass')
            for n in self.A4[1:]:
                self.assertEqual(st[f'f3.a4.{fmt}.{n}.fixture'][0], 'pass', (fmt, n))
                self.assertEqual(st[f'f3.a4.{fmt}.{n}.comparison'][0], 'pass', (fmt, n))
            self.assertIn('0 changed', st[f'f3.a4.{fmt}.light_deleted.fixture'][1])

    def test_a4_no_change_case_that_records_changes_fails(self):
        for fmt in ('json', 'binary'):
            for n in self.NO_CHANGE:
                reps = {'json': self._a4_rep('json'), 'binary': self._a4_rep('binary')}
                reps[fmt] = self._a4_rep(fmt, oracle={n: ['S2R_GrpNamedHL_Mat']})
                st = self._a4(reps['json'], reps['binary'])
                self.assertEqual(st[f'f3.a4.{fmt}.{n}.fixture'][0], 'fail', (fmt, n, st[f'f3.a4.{fmt}.{n}.fixture']))

    def test_a4_fixture_not_recorded_fails(self):
        for oc in ('S2R_GrpNamedHL_Mat', {}, None):
            st = self._a4(self._a4_rep('json', oracle={'light_deleted': oc, 'group_added': oc}), self._a4_rep('binary'))
            self.assertEqual(st['f3.a4.json.light_deleted.fixture'][0], 'fail', oc)
            self.assertEqual(st['f3.a4.json.group_added.fixture'][0], 'fail', oc)

    def test_a4_change_case_without_a_change_fails(self):
        st = self._a4(self._a4_rep('json'), self._a4_rep('binary', oracle={'group_added': []}))
        self.assertEqual(st['f3.a4.binary.group_added.fixture'][0], 'fail')

    def test_a4_missing_step_fails(self):
        for fmt in ('json', 'binary'):
            names = [n for n in self.A4 if n != 'group_deleted']
            reps = {'json': self._a4_rep('json'), 'binary': self._a4_rep('binary')}
            reps[fmt] = self._a4_rep(fmt, names)
            st = self._a4(reps['json'], reps['binary'])
            self.assertEqual(st.get(f'f3.a4.{fmt}.steps', ('missing',))[0], 'fail', fmt)
            self.assertIn('group_deleted', st[f'f3.a4.{fmt}.steps'][1])

    def test_a4_duplicated_step_fails(self):
        import c27_compare
        fresh, cached = self.c._exports('arm')
        bad = c27_compare.compare(dict(cached, **{'Assets/Scene.arm': b'changed'}), fresh)
        for fmt in ('json', 'binary'):
            names = list(self.A4)
            names.insert(3, 'group_added')  # group_added twice
            reps = {'json': self._a4_rep('json'), 'binary': self._a4_rep('binary')}
            reps[fmt] = self._a4_rep(fmt, names)
            reps[fmt]['f3']['changes']['steps'][2]['fresh']['c27'] = bad  # the first copy: not equivalent
            st = self._a4(reps['json'], reps['binary'])
            self.assertEqual(st.get(f'f3.a4.{fmt}.steps', ('missing',))[0], 'fail', fmt)
            self.assertIn('group_added', st[f'f3.a4.{fmt}.steps'][1])

    def test_a4_unexpected_or_reordered_steps_fail(self):
        st = self._a4(self._a4_rep('json', list(self.A4) + ['not_a_case']), self._a4_rep('binary'))
        self.assertEqual(st.get('f3.a4.json.steps', ('missing',))[0], 'fail')
        self.assertIn('not_a_case', st['f3.a4.json.steps'][1])
        names = list(self.A4)
        names[2], names[3] = names[3], names[2]
        st = self._a4(self._a4_rep('json'), self._a4_rep('binary', names))
        self.assertEqual(st.get('f3.a4.binary.steps', ('missing',))[0], 'fail')

    def test_a4_one_format_missing_fails(self):
        st = self._a4(self._a4_rep('json'), None)
        self.assertEqual(st.get('f3.a4.binary.steps', ('missing',))[0], 'fail')
        st = self._a4(None, self._a4_rep('binary'))
        self.assertEqual(st.get('f3.a4.json.steps', ('missing',))[0], 'fail')

    def test_a4_incomplete_comparison_fails(self):
        for drop in (('recognised', 'counts', 'equivalent'), ('raw', 'recognised', 'equivalent')):
            c = {k: v for k, v in self.good.items() if k not in drop}
            st = self._a4(self._a4_rep('json', c27={'group_added': c}), self._a4_rep('binary'))
            self.assertEqual(st.get('f3.a4.json.group_added.comparison', ('missing',))[0], 'fail', drop)


class ShaderInfoChecks(unittest.TestCase):
    """Gate 2a's harness pieces: the Goo-rule negative controls of
    tools/parity/references.py, the constant-ramp threshold check, the D25
    Self Shadows twin comparison, the previous-SDK material allowance, the
    phase lists and the frame-time report."""

    FIXTURE = os.path.join(HERE, 'fixtures', 'shader_info_scenes.json')
    SIZE = (96, 54)

    def scenes(self):
        with open(self.FIXTURE, encoding='utf-8') as f:
            return json.load(f)['scenes']

    def need_numpy(self):
        if np is None:
            self.skipTest('numpy not installed')

    def test_every_goo_rule_changes_a_fixture_state(self):
        self.need_numpy()
        import references
        changed = {m: [] for m in references.INFO_MUTATIONS}
        for phase, s2r in self.scenes().items():
            for st in s2r['states']:
                base = references.lit_info8(s2r, st, *self.SIZE).astype(int)
                for m in references.INFO_MUTATIONS:
                    d = np.abs(references.lit_info8(s2r, st, *self.SIZE, mutate=m).astype(int) - base).max(axis=-1)
                    if (d > 2).mean() > 0.01:
                        changed[m].append(f'{phase}/{st}')
        self.assertEqual(sorted(m for m, where in changed.items() if not where), [], changed)
        # The floor's sum(w) < 1 rule shows only where the lights are dim
        self.assertTrue(all(w.startswith('lit_s2r_infodim') for w in changed['sum_denominator']))
        with self.assertRaises(ValueError):
            references.lit_info(next(iter(self.scenes().values())), 'authored', 8, 8, mutate='no_such_rule')

    def test_reference_is_deterministic_and_bounded(self):
        self.need_numpy()
        import references
        s2r = self.scenes()['lit_s2r_info_forward']
        a = references.lit_info(s2r, 'authored', *self.SIZE)
        self.assertTrue(np.array_equal(a, references.lit_info(s2r, 'authored', *self.SIZE)))
        self.assertTrue(np.isfinite(a).all() and (a >= 0).all())
        # Scaled below white (Cast Shadows reaches exactly 1.0 where lit)
        for phase, s2r in self.scenes().items():
            for st in s2r['states']:
                lin = references.lit_info(s2r, st, *self.SIZE)
                self.assertLess((lin.max(axis=-1) > 1.0 + 1e-9).mean(), 0.005, f'{phase}/{st}')

    def test_toon_check_accepts_the_reference_and_catches_swapped_stops(self):
        self.need_numpy()
        import parity_lib
        import references
        import run_tests
        s2r = self.scenes()['lit_s2r_info_forward']
        w, h = 192, 108
        img = references.lit_info8(s2r, 'authored', w, h)
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'ref.png')
            parity_lib.write_png(path, img)
            good = run_tests.info_toon_wrong(s2r, 'authored', path)
            self.assertTrue(good)
            for name, (wrong, counted) in good.items():
                self.assertGreater(counted, 50, name)
                self.assertLess(100.0 * wrong / counted, run_tests.INFO_TOON_MAX_WRONG_PCT, name)
            # Swap each ramp's two colours where its material is drawn
            bad = img.copy()
            for name, (mask, _) in references.info_ramp_margin(s2r, 'authored', w, h).items():
                stops = s2r['info']['materials'][name]['ramp']['stops']
                lo, hi = (np.rint(references.srgb_encode(np.asarray(stops[i][1], dtype=np.float64)) * 255.0)
                          for i in (0, 1))
                px = bad[mask].astype(np.float64)
                near_hi = np.linalg.norm(px - hi, axis=-1) < np.linalg.norm(px - lo, axis=-1)
                px[near_hi], px[~near_hi] = lo, hi
                bad[mask] = px.astype(np.uint8)
            parity_lib.write_png(path, bad)
            for name, (wrong, counted) in run_tests.info_toon_wrong(s2r, 'authored', path).items():
                self.assertGreater(100.0 * wrong / counted, 95.0, name)

    def baseline_function(self, name):
        """A function of fuzion_baseline.py (which needs bpy), compiled alone."""
        import ast
        with open(os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py'), encoding='utf-8') as f:
            tree = ast.parse(f.read())
        node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
        ns = {'re': re}
        exec(compile(ast.Module(body=[node], type_ignores=[]), 'fuzion_baseline.py', 'exec'), ns)
        return ns[name]

    def test_self_shadows_twin_comparison_is_narrow(self):
        inline = self.baseline_function('inline_constant')
        mine = ('void main() {\n\tvec3 c;\n\tfloat ShaderInfo_SelfShadows_res = 1.0;\n'
                '\temissionCol = (fzinfo_Shader_Info_diff * ShaderInfo_SelfShadows_res);\n}\n')
        twin = 'void main() {\n\tvec3 c;\n\temissionCol = (fzinfo_Shader_Info_diff * 1.0);\n}\n'
        self.assertEqual(inline(mine, 'SelfShadows'), twin)
        # Anything but the constant 1.0 does not reduce to the twin
        self.assertNotEqual(inline(mine.replace('= 1.0;', '= 0.5;'), 'SelfShadows'), twin)
        self.assertIsNone(inline(mine.replace('= 1.0;', '= 0.5;'), 'SelfShadows'))
        self.assertNotEqual(inline(mine.replace('\tvec3 c;\n', '\tvec3 c = vec3(1.0);\n'), 'SelfShadows'), twin)
        two = mine.replace('\tvec3 c;\n', '\tfloat Other_SelfShadows_res = 1.0;\n')
        self.assertIsNone(inline(two, 'SelfShadows'))

    def test_material_entries_only(self):
        import run_tests
        with tempfile.TemporaryDirectory() as d:
            a, b = os.path.join(d, 'a'), os.path.join(d, 'b')
            rel = 'build_fuzion_baseline/compiled/Assets/LitS2R.json'
            for root in (a, b):
                os.makedirs(os.path.dirname(os.path.join(root, rel)))
            base = {'name': 'LitS2R', 'objects': [{'name': 'Cube'}],
                    'material_datas': [{'name': 'S2R_A_Mat', 'contexts': [{'bind_constants': [1]}]},
                                       {'name': 'Stock_Mat', 'contexts': []}]}

            def write(root, doc):
                with open(os.path.join(root, rel), 'w', encoding='utf-8') as f:
                    json.dump(doc, f)
            write(a, base)
            changed = json.loads(json.dumps(base))
            changed['material_datas'][0]['contexts'][0]['bind_constants'] = [2]
            write(b, changed)
            names = {'S2R_A_Mat'}
            self.assertEqual(run_tests.material_entries_only(a, b, rel, names), ['S2R_A_Mat'])
            write(b, base)
            self.assertIsNone(run_tests.material_entries_only(a, b, rel, names), 'identical files: nothing to allow')
            other = json.loads(json.dumps(changed))
            other['material_datas'][1]['contexts'] = [{}]
            write(b, other)
            self.assertIsNone(run_tests.material_entries_only(a, b, rel, names), 'a stock material changed too')
            other = json.loads(json.dumps(changed))
            other['objects'][0]['name'] = 'Moved'
            write(b, other)
            self.assertIsNone(run_tests.material_entries_only(a, b, rel, names), 'the scene changed too')

    def test_group_fields_only(self):
        """Gate 2b: info_fallback_* may differ from the previous SDK's export in
        its lights' fz_groups fields only (check_previous_fuzion)."""
        import run_tests
        with tempfile.TemporaryDirectory() as d:
            a, b = os.path.join(d, 'a'), os.path.join(d, 'b')
            rel = 'build_fuzion_baseline/compiled/Assets/InfoFallback.json'
            for root in (a, b):
                os.makedirs(os.path.dirname(os.path.join(root, rel)))
            base = {'name': 'InfoFallback', 'objects': [{'name': 'Key'}],
                    'light_datas': [{'name': 'Key', 'strength': 2.0}, {'name': 'Sun', 'strength': 1.0}]}

            def write(root, doc):
                with open(os.path.join(root, rel), 'w', encoding='utf-8') as f:
                    json.dump(doc, f)
            write(a, base)
            grouped = json.loads(json.dumps(base))
            grouped['light_datas'][0].update({'fz_groups_0': 1, 'fz_groups_1': 0, 'fz_groups_2': 0,
                                              'fz_groups_3': -2147483648})
            write(b, grouped)
            self.assertEqual(run_tests.group_fields_only(a, b, rel),
                             ['Key.fz_groups_0', 'Key.fz_groups_1', 'Key.fz_groups_2', 'Key.fz_groups_3'])
            write(b, base)
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'identical files: nothing to allow')
            other = json.loads(json.dumps(grouped))
            other['light_datas'][1]['strength'] = 3.0
            write(b, other)
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'another light changed too')
            other = json.loads(json.dumps(grouped))
            other['objects'][0]['name'] = 'Moved'
            write(b, other)
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'the scene changed too')
            other = json.loads(json.dumps(grouped))
            other['light_datas'][0]['fz_groups_3'] = 2.5
            write(b, other)
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'not a 32-bit integer')
            other = json.loads(json.dumps(grouped))
            other['light_datas'][0]['fz_groups_0'] = 2 ** 31
            write(b, other)
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'out of the signed 32-bit range')
            other = json.loads(json.dumps(grouped))
            other['light_datas'][0]['fz_groups_4'] = 0
            write(b, other)
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'no such group word')
            write(a, grouped)
            write(b, dict(grouped, name='Other'))
            self.assertIsNone(run_tests.group_fields_only(a, b, rel), 'the previous export already has them')

    def test_phase_lists(self):
        import ast
        import run_tests
        self.assertEqual(len(run_tests.INFO_PHASES), 14)
        self.assertEqual(len(run_tests.PERF_INFO_PHASES), 12)
        self.assertEqual(len(run_tests.PERF_INFO_GROUP_PHASES), 6)
        gate_2a = run_tests.INFO_PHASES + run_tests.INFO_FALLBACK_PHASES + run_tests.PERF_INFO_PHASES
        self.assertTrue(set(gate_2a) <= set(run_tests.ALL_PHASES) & set(run_tests.LIT_NODE_PHASES))
        self.assertTrue(set(run_tests.INFO_FALLBACK_PHASES) <= set(run_tests.EXPORT_ONLY_PHASES))
        # Gate 2b: the scenes with light groups the previous SDK (si-2a-r2) cannot
        # export as this one does; every other scene must be byte-identical to it
        self.assertEqual(run_tests.GATE_2B_PHASES, run_tests.INFO_GROUP_PHASES + run_tests.INFO_SESSION_PHASES
                         + run_tests.PERF_INFO_GROUP_PHASES)
        self.assertTrue(set(run_tests.GATE_2B_PHASES) <= set(run_tests.ALL_PHASES) & set(run_tests.LIT_NODE_PHASES))
        self.assertFalse(set(run_tests.GATE_2B_PHASES) & set(run_tests.PREVIOUS_SDK_PHASES))
        self.assertEqual(set(run_tests.PREVIOUS_SDK_PHASES) | set(run_tests.GATE_2B_PHASES), set(run_tests.ALL_PHASES))
        # ... gate 2a's own scenes, the D27 scenes and the Goo-free group scenes included
        for p in (run_tests.INFO_PHASES[:10] + run_tests.INFO_FALLBACK_PHASES + run_tests.GROUPS_S2R_PHASES
                  + run_tests.GROUPS_IDENTITY_PHASES):
            self.assertIn(p, run_tests.PREVIOUS_SDK_PHASES)
        self.assertTrue(set(run_tests.INFO_GROUP_PHASES) <= set(run_tests.INFO_PHASES) & set(run_tests.S2R_PHASES))
        self.assertTrue(set(run_tests.INFO_SESSION_PHASES + run_tests.GROUPS_S2R_PHASES)
                        <= set(run_tests.EXPORT_ONLY_PHASES) & set(run_tests.LIT_NODE_PHASES))
        self.assertTrue(set(run_tests.GROUPS_IDENTITY_PHASES) <= set(run_tests.IDENTITY_PHASES))
        self.assertFalse(set(run_tests.GROUPS_IDENTITY_PHASES) & set(run_tests.LIT_NODE_PHASES))
        self.assertIn(run_tests.INFO_SESSION_TWIN, run_tests.INFO_GROUP_PHASES)
        with open(os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py'), encoding='utf-8') as f:
            tree = ast.parse(f.read())
        consts = {t.id: node.value for node in tree.body if isinstance(node, ast.Assign)
                  for t in node.targets if isinstance(t, ast.Name)}
        harness_sets = ast.literal_eval(consts['INFO_SETS'])
        self.assertTrue(set(run_tests.INFO_SETS) <= set(harness_sets))
        # the rig and environment scenes are forward only (INFO_PHASES lists them)
        self.assertEqual(set(harness_sets) - set(run_tests.INFO_SETS), {'inforig', 'infoenv'})
        self.assertEqual(ast.literal_eval(consts['INFO_GROUP_SESSION_PHASES']), run_tests.INFO_SESSION_PHASES)

    def test_infogroups_solo_states_and_the_unseen_light(self):
        """Windows gate 2b run 1: solo_grplost's capture equalled the authored
        one, as Goo's rule 1 requires (GrpLost shares no group with any node),
        and failed the default "must change". Exactly the lights no case sees
        are declared same_as_authored, derived from INFO_GROUP_EXPECTED; every
        other solo state must still change the image."""
        import ast
        with open(os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py'), encoding='utf-8') as f:
            tree = ast.parse(f.read())
        names = ('INFO_GROUP_FILLERS', 'INFO_GROUP_LIGHTS', 'INFO_GROUP_EXPECTED', 'INFO_GROUP_UNSEEN',
                 'INFO_GROUP_SOLO', 'info_group_solo_state')
        nodes = [n for n in tree.body
                 if (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets))
                 or (isinstance(n, ast.FunctionDef) and n.name in names)]
        ns = {}
        exec(compile(ast.Module(body=nodes, type_ignores=[]), 'fuzion_baseline.py', 'exec'), ns)
        self.assertEqual(ns['INFO_GROUP_UNSEEN'], ('GrpLost',))
        seen = {n for lit, _ in ns['INFO_GROUP_EXPECTED'].values() for n in lit}
        self.assertEqual(seen | set(ns['INFO_GROUP_UNSEEN']), set(ns['INFO_GROUP_LIGHTS']))
        states = {n: ns['info_group_solo_state'](n, c) for n, c in ns['INFO_GROUP_SOLO'].items()}
        self.assertEqual(set(states), set(ns['INFO_GROUP_LIGHTS']), 'one solo state per light')
        for name, st in states.items():
            if name == 'GrpLost':
                self.assertEqual(st['image']['expect'], 'same_as_authored')
                self.assertIn('GrpLost', st['image']['why'])
            else:
                self.assertNotIn('image', st, f'{name}: its solo state must still change the image')
        # Dropping the Sun from every case would make it unseen too: derived, not listed
        ns['INFO_GROUP_EXPECTED'] = {c: (tuple(n for n in lit if n != 'Sun'), sh)
                                     for c, (lit, sh) in ns['INFO_GROUP_EXPECTED'].items()}
        exec(compile(ast.Module(body=[n for n in nodes if isinstance(n, ast.Assign)
                                      and n.targets[0].id == 'INFO_GROUP_UNSEEN'], type_ignores=[]),
                     'fuzion_baseline.py', 'exec'), ns)
        self.assertEqual(set(ns['INFO_GROUP_UNSEEN']), {'Sun', 'GrpLost'})

    def test_perf_info_cost(self):
        import run_tests
        perf = {}
        for n in run_tests.PERF_LIGHT_COUNTS:
            for r in ('forward', 'deferred'):
                for m, ms in (('info', 2.0 + n * 0.1), ('s2r', 2.0)):
                    perf[f'perf_info_{n}_{r}_{m}'] = {'fuzion': {'mean_ms': ms, 'p50_ms': ms, 'gpu_adapter': 'GPU'}}
        res = run_tests.Results()
        out = run_tests.check_perf_info(res, perf)
        self.assertEqual(len(out['info_cost']), 2 * len(run_tests.PERF_LIGHT_COUNTS))
        self.assertAlmostEqual(out['info_cost']['16_forward']['mean_ms'], 1.6)
        self.assertEqual([c['status'] for c in res.cases], ['info'])
        self.assertNotIn('info_groups_cost', out)
        self.assertEqual(run_tests.check_perf_info(run_tests.Results(), {}), {})
        # gate 2b: the grouped loop against 'info', reported apart
        for n in run_tests.PERF_LIGHT_COUNTS:
            for r in ('forward', 'deferred'):
                ms = 2.0 + n * 0.1 + n * 0.01
                perf[f'perf_info_{n}_{r}_groups'] = {'fuzion': {'mean_ms': ms, 'p50_ms': ms, 'gpu_adapter': 'GPU'}}
        res = run_tests.Results()
        out = run_tests.check_perf_info(res, perf)
        self.assertEqual(len(out['info_groups_cost']), 2 * len(run_tests.PERF_LIGHT_COUNTS))
        self.assertAlmostEqual(out['info_groups_cost']['16_deferred']['mean_ms'], 0.16)
        self.assertEqual([(c['id'], c['status']) for c in res.cases],
                         [('perf.info_cost', 'info'), ('perf.info_groups_cost', 'info')])


if __name__ == '__main__':
    unittest.main(verbosity=2)
