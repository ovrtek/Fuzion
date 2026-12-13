#!/usr/bin/env python3
"""Fuzion Engine - unit tests that need neither Blender nor an Armory SDK.

    python tools/tests/unit_tests.py            # or: python -m unittest tools/tests/unit_tests.py

Covers the Fuzion extension package contract, the Twirl maths, the patch
series' scope, and the parity image tools. Tests that need numpy are skipped
when it is missing.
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

    def test_hook_calls_the_package_entry_point(self):
        with open(os.path.join(REPO, 'sdk', 'patches', '0003-Add-a-material-node-extension-point-Fuzion-hook.patch'),
                  encoding='utf-8') as f:
            text = f.read()
        self.assertIn("find_spec('fuzion_armory')", text)
        self.assertIn('register_material_nodes(', text)
        self.assertIn('def register_extension_node(', text)
        self.assertEqual(text.count('node_meta.is_extension_node(node)'), 3, 'all three dispatch tables')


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
