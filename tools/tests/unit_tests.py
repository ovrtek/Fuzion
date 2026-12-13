#!/usr/bin/env python3
"""Fuzion Engine - unit tests that need neither Blender nor an Armory SDK.

    python tools/tests/unit_tests.py            # or: python -m unittest tools/tests/unit_tests.py

Covers the Fuzion extension package contract, the Twirl maths, the patch
series' scope and content, the ArmPack reader, the C10 field table parser,
the env-map metadata comparison, and the parity image tools. Tests that need
numpy are skipped when it is missing.
"""
import hashlib
import importlib
import os
import re
import sys
import tempfile
import types
import unittest

sys.dont_write_bytecode = True  # keep engine/ and tools/ free of __pycache__

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'engine'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'parity'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'baseline'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'tests', 'iron_loader'))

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
    """Minimal stand-ins for the Armory modules the extension imports."""
    arm = types.ModuleType('arm')
    material = types.ModuleType('arm.material')
    cycles = types.ModuleType('arm.material.cycles')
    cycles.get_vector_input = lambda node, names: node.inputs_glsl[names[0]]
    cycles.get_value_input = lambda node, names: node.inputs_glsl[names[0]]
    arm.material = material
    material.cycles = cycles
    sys.modules.update({'arm': arm, 'arm.material': material, 'arm.material.cycles': cycles})


class ExtensionPackage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        install_armory_stubs()
        for m in [m for m in sys.modules if m.startswith('fuzion_armory')]:
            del sys.modules[m]
        cls.pkg = importlib.import_module('fuzion_armory')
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
        self.assertEqual(sorted(registered), ['TWIRL'])
        self.assertEqual(registered['TWIRL'].dxdy, 'D')
        self.assertEqual(self.pkg.registered_node_types(), ['TWIRL'])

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


if __name__ == '__main__':
    unittest.main(verbosity=2)
