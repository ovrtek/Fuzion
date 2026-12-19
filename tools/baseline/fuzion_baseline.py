"""Fuzion Engine - headless baseline and regression harness.

Loads the Armory SDK add-on into a running Blender (a Goo Engine binary, a stock
Blender binary, or the `bpy` Python module), builds a deterministic test scene,
and runs Armory's *export* stage (scene data, render path, logic-node Haxe
generation, material -> GLSL generation). It does NOT run khamake/Haxe/krafix,
so it validates the Blender-side integration only, not the compiled runtime.

Usage (via run_baseline.sh, which isolates Blender's config/scripts dirs):
    blender -b --factory-startup --python fuzion_baseline.py -- \
        --sdk /path/to/ArmorySDK-copy --out /path/to/results --phase gameplay_forward
    python3.11 fuzion_baseline.py --sdk ... --out ... --phase materials   # bpy module

Phases:
    gameplay_forward   AV TEST style gameplay scene, Forward render path
    gameplay_deferred  same scene, Deferred render path
    gameplay_binary    same scene, Forward, with Armory's default "Binary Scene
                       Data" (ArmPack .arm files, as AV TEST uses); the phases
                       above write JSON scene data so the export can be read
    materials          one plane per shader node type (all ShaderNode* types this
                       Blender build registers, incl. Goo Engine nodes if present)
    npr_twirl          parity reference scene for the Twirl node (Goo Engine's
                       ShaderNodeTwirl; a Python stand-in with the same sockets is
                       used on builds without Goo nodes)
    lit_transfer       colour-transfer parity scene (Phase 3 M0): an emission grey
                       ramp, 0..1 and 0..0.05 in 32 steps, Standard view transform;
                       the Fuzion SDK's "Standard (sRGB)" tonemap, else "Off"
    lit_states         probe states (Phase 3 M0): lights moved, recoloured and
                       dimmed, a sun turned, a skinned action held at a frame; one
                       capture and one runtime report per state
    perf_lights_N      frame times with VSync off (N = 1, 4, 16 point lights plus
                       a shadowed sun; Deferred, 1920x1080), stock materials
    perf_cull_<M>      frame times with VSync off for D15 (lit-node bowls and
                       balls, shadowed sun and point light; Deferred, 1920x1080):
                       M = off, on (Goo's Backface Culling), stockshadow ('on'
                       with the shadow maps culled as stock does, measured only)
    perf_world_<V>_<R>_<M>  frame times with VSync off for C20 (SDK patch 0016):
                       lit-node spheres on a lit-node ground under the World
                       background, 1920x1080; V = ortho_plain, ortho_sky
                       (orthographic camera, plain colour or Nishita sky
                       world), persp_sky (perspective camera, Nishita: the
                       setting must change nothing); R = forward, deferred;
                       M = off, on (the C20 setting)
    identity_<L>_<R>   export-only scenes for the stock-vs-Fuzion byte-identity
                       corpus: lights L = sun, point, spot, points, atlas
                       (shadow-map atlas on), renderer R = forward, deferred
    lit_s2r_<L>_<R>    Shader to RGB parity scenes (Phase 3 M1): a sphere on a
                       plane, Diffuse BSDF -> Shader to RGB -> Emission, uniform
                       world, no shadows; L = sun, point, spot, lights (all
                       four: Armory's clustered mode); R = forward (JSON scene
                       data), deferred (binary); probe states move the lights
    identity_ortho_<R> a Goo-free scene with an orthographic camera (lens
                       shift) and both C18 settings on: still identical to stock
    identity_toon_<R>  a Goo-free scene with Toon BSDF materials (D18): Fuzion
                       leaves them to stock Armory, so identical to stock
    identity_transparent_<R>  a Goo-free scene with Film > Transparent and
                       Armory's default probes (Irradiance and Radiance on):
                       identical to stock, and stock defect C23 as documented
                       (the world names a radiance map nobody writes)
    lit_s2r_ortho*_<R> C18 (SDK patch 0014): orthographic clip range and lens
                       shift (build_s2r_scene, C18_SCENES and C18_SHADOW_SCENES);
                       lit_s2r_orthoworld_<R> measures stock defect C20 (the
                       World background in an orthographic view)
    lit_s2r_toon_<R>   D18 (SDK patch 0015): the 'lights' scene with Toon BSDFs
                       in the lit-node materials, and, out of view, a Toon BSDF
                       material on Armory's own path and its Diffuse BSDF twin

Safety: point --sdk at a *copy* of the SDK. Armory's own start-up code chmods the
SDK's bundled binaries and rewrites the installed armory.py; this harness installs
armory.py into <out>/scripts/addons, never into the user's Blender config.
"""

import argparse
import colorsys
import json
import math
import os
import re
import shutil
import sys
import time
import traceback
import wave

# Never write bytecode caches into the SDK (or anywhere else) from this process.
sys.dont_write_bytecode = True

ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]

ap = argparse.ArgumentParser()
ap.add_argument('--sdk', required=True, help='Armory SDK root (contains armory.py, armory/, Kha/)')
ap.add_argument('--out', required=True, help='Results directory (created)')
IDENTITY_LIGHTS = ('sun', 'point', 'spot', 'points', 'atlas', 'many', 'ortho', 'toon', 'transparent', 'groups')
PERF_LIGHT_COUNTS = (1, 4, 16)
PERF_CULL_MODES = ('off', 'on', 'stockshadow')  # D15 frame times (build_perf_cull_scene)
PERF_WORLD_VIEWS = ('ortho_plain', 'ortho_sky', 'persp_sky')  # C20 frame times (build_perf_world_scene)
PERF_WORLD_PHASES = tuple(f'perf_world_{v}_{r}_{m}' for v in PERF_WORLD_VIEWS for r in ('forward', 'deferred')
                          for m in ('off', 'on'))
# Shader Info frame times (build_perf_info_scene, gate 2a): a Shader Info toon
# material against a Shader to RGB one, at 1, 4 and 16 lights
PERF_INFO_PHASES = tuple(f'perf_info_{n}_{r}_{m}' for n in PERF_LIGHT_COUNTS for r in ('forward', 'deferred')
                         for m in ('info', 's2r', 'groups'))
S2R_PHASE_LIGHTS = ('sun', 'point', 'spot', 'lights')
# Shadowed and skinned Shader to RGB variants, one renderer each
S2R_EXTRA_PHASES = ('lit_s2r_shadows_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_shadowspot_forward',
                    'lit_s2r_shadowpoint_deferred', 'lit_s2r_rig_forward',
                    # Diffuse/Emission mixes (exact) and a Principled BSDF (approximate, D10)
                    'lit_s2r_mix_forward', 'lit_s2r_mix_deferred', 'lit_s2r_principled_forward',
                    # 16 point lights at once (D8, D13: Max Lights without the atlas)
                    'lit_s2r_many_forward', 'lit_s2r_many_deferred',
                    # Backface Culling: open and closed meshes, lit-node and stock materials (D15)
                    'lit_s2r_cull_forward', 'lit_s2r_cull_deferred',
                    # C18 (SDK patch 0014, D16 and D17): orthographic clip range and lens shift, the
                    # four on/off combinations of the two settings, and shadows with D16 on and off
                    'lit_s2r_orthoclip_forward', 'lit_s2r_orthoclip_deferred',
                    'lit_s2r_orthoshift_forward', 'lit_s2r_orthoshift_deferred',
                    'lit_s2r_orthoshiftonly_forward', 'lit_s2r_orthoshiftonly_deferred',
                    'lit_s2r_orthooff_forward', 'lit_s2r_orthooff_deferred',
                    'lit_s2r_orthoshadow_forward', 'lit_s2r_orthoshadow_deferred',
                    'lit_s2r_orthoshadowoff_forward', 'lit_s2r_orthoshadowoff_deferred',
                    # C20 (stock): the World background (sky dome) in an orthographic view, and
                    # (SDK patch 0016) the same with the C20 setting off for the other D16/D17
                    # combinations: the negative controls (C20_SCENES)
                    'lit_s2r_orthoworld_forward', 'lit_s2r_orthoworld_deferred',
                    'lit_s2r_orthoworldshift_forward', 'lit_s2r_orthoworldshift_deferred',
                    'lit_s2r_orthoworldshiftonly_forward', 'lit_s2r_orthoworldshiftonly_deferred',
                    'lit_s2r_orthoworldoff_forward', 'lit_s2r_orthoworldoff_deferred',
                    # D18 (SDK patch 0015): Toon BSDF in a Goo-node project, inside Shader to
                    # RGB (exact: Goo shades it as Diffuse) and on Armory's own path
                    'lit_s2r_toon_forward', 'lit_s2r_toon_deferred',
                    # C20 (SDK patch 0016; D19, D20): the full-screen World pass on, with the
                    # four D16/D17 combinations and Film > Transparent; open views of a
                    # Nishita sky and of an environment image, the setting on and off
                    'lit_s2r_orthofill_forward', 'lit_s2r_orthofill_deferred',
                    'lit_s2r_orthofillshift_forward', 'lit_s2r_orthofillshift_deferred',
                    'lit_s2r_orthofillshiftonly_forward', 'lit_s2r_orthofillshiftonly_deferred',
                    'lit_s2r_orthofilloff_forward', 'lit_s2r_orthofilloff_deferred',
                    'lit_s2r_orthofilltransparent_forward', 'lit_s2r_orthofilltransparent_deferred',
                    'lit_s2r_orthosky_forward', 'lit_s2r_orthosky_deferred',
                    'lit_s2r_orthoenv_forward', 'lit_s2r_orthoenv_deferred',
                    'lit_s2r_orthoenvoff_forward', 'lit_s2r_orthoenvoff_deferred',
                    # ... with Armory's Vignette post-process, and with shadows (orthoshadow, the setting on)
                    'lit_s2r_orthofillpost_forward', 'lit_s2r_orthofillpost_deferred',
                    'lit_s2r_orthofillshadow_forward', 'lit_s2r_orthofillshadow_deferred',
                    # Shader Info, gate 2a (INFO_SETS): its four outputs, the spot cone and
                    # distance window in Cast Shadows, the max(sum w, 1) floor, 16 lights, the
                    # skinned rig, and an environment-image world (measured)
                    'lit_s2r_info_forward', 'lit_s2r_info_deferred',
                    'lit_s2r_infospot_forward', 'lit_s2r_infospot_deferred',
                    'lit_s2r_infowindow_forward', 'lit_s2r_infowindow_deferred',
                    'lit_s2r_infodim_forward', 'lit_s2r_infodim_deferred',
                    'lit_s2r_infomany_forward', 'lit_s2r_infomany_deferred',
                    # Shader Info, gate 2b (D26): light groups, each case in its own column
                    'lit_s2r_infogroups_forward', 'lit_s2r_infogroups_deferred',
                    'lit_s2r_inforig_forward', 'lit_s2r_infoenv_forward')
PHASES = (['gameplay_forward', 'gameplay_deferred', 'gameplay_binary', 'materials', 'npr_twirl',
           'lit_transfer', 'lit_states'] + [f'perf_lights_{n}' for n in PERF_LIGHT_COUNTS]
          + [f'perf_cull_{m}' for m in PERF_CULL_MODES] + list(PERF_WORLD_PHASES) + list(PERF_INFO_PHASES)
          + ['info_fallback_forward', 'info_fallback_deferred']
          # gate 2b: infogroups' forward scene with other stored numberings (export only),
          # and D27's Goo-node scene whose material lighting light groups mask (export only)
          + ['info_session_b', 'info_session_c', 'groups_s2r_forward', 'groups_s2r_deferred']
          + [f'identity_{lights}_{r}' for lights in IDENTITY_LIGHTS for r in ('forward', 'deferred')]
          + [f'lit_s2r_{lights}_{r}' for lights in S2R_PHASE_LIGHTS for r in ('forward', 'deferred')]
          + list(S2R_EXTRA_PHASES)
          # F3-A (docs/phase3/F3_A_DESIGN.md section 6): export only, tools/baseline/f3_checks.py
          + ['f3_cache', 'f3_control', 'f3_changes_json', 'f3_changes_binary', 'f3_live', 'f3_batch_fresh',
             'f3_batch_cached', 'f3_batch_control', 'f3_batch_clean', 'f3_nested', 'f3_perf_groups',
             'f3_perf_goofree'])
ap.add_argument('--phase', required=True, choices=PHASES)
ap.add_argument('--target', choices=['krom', 'html5'], default='krom',
                help='Armory target used for the export (default krom, the desktop runtime)')
ap.add_argument('--compile', action='store_true',
                help='after exporting, compile with the SDK toolchain (node + khamake + Haxe + krafix), '
                     'as Armory does when you press Play. Needs the complete Kha toolchain.')
ap.add_argument('--run', action='store_true',
                help='after compiling, run the game in Krom with the Fuzion probe (gameplay checks, '
                     'frame capture, frame times). Needs a desktop session.')
ap.add_argument('--run-timeout', type=float, default=120.0, help='seconds before Krom is stopped')
ap.add_argument('--headless', action='store_true',
                help='after compiling, also run the game\'s JavaScript under Node.js with a stand-in Krom '
                     '(tools/tests/headless_krom): scene loading, traits, logic nodes, physics, animation, '
                     'every file the game requests. No GPU or desktop needed; does not replace --run.')
ap.add_argument('--node', help='Node.js for khamake and the headless run (default: the SDK\'s)')
ap.add_argument('--haxe', help='Haxe directory for khamake (default: <Kha>/Tools/<platform>)')
ap.add_argument('--kha', help='Kha directory for khamake (default: <SDK>/Kha)')
ap.add_argument('--stand-in-tools', action='store_true',
                help='compile with stand-ins for krafix, kraffiti and the ogg encoder that copy their input '
                     '(tools/tests/headless_krom/stand_in_tool.py): the build is good for --headless only, '
                     'not for Krom. Linux and macOS only.')
ap.add_argument('--cmft-opencl', choices=('default', 'on', 'off'), default='default',
                help="Armory's preference 'CMFT: Use OpenCL' for this export (isolated profile only); default "
                     "leaves Armory's default (on). 'off' is D21 option (a)")
ap.add_argument('--skip-world-probes', action='store_true',
                help='Disable irradiance/radiance probe baking (it runs the SDK binaries kraffiti/cmft). '
                     'Use only where those binaries cannot run; leave off for a full local baseline.')
ARGS = ap.parse_args(ARGV)
# Armory's "Binary Scene Data" (World > Armory Project > Binary Scene Data):
# on by default and in AV TEST; off (JSON) in the other phases for inspection.
SCENE_BINARY = ARGS.phase == 'gameplay_binary'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armpack_read  # noqa: E402  (reads binary .arm scene data like iron.system.ArmPack)
import krom_runner  # noqa: E402  (starts Krom, collects stderr.txt and the probe log)
from glsl_checks import outputs_read_before_written  # noqa: E402
import export_check  # noqa: E402  (every file an exported scene refers to exists)
import shader_text  # noqa: E402  (Toon BSDF shaders vs their Diffuse BSDF twins, D18)
import rgbe  # noqa: E402  (Radiance HDR files for the C20 environment fixture, H7)
import f3_checks  # noqa: E402  (F3-A: the light-group key in the material signature, SDK patch 0018)

SDK = os.path.abspath(ARGS.sdk)
OUT = os.path.abspath(os.path.join(ARGS.out, ARGS.phase))
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

import bpy  # noqa: E402  (imported after argument parsing on purpose)
import addon_utils  # noqa: E402

HARNESS_NOTES = []
try:
    import aud  # noqa: F401  (present in Blender/Goo binaries)
except ImportError:
    # The PyPI `bpy` module does not ship audaspace's `aud`; Armory's lightmapper
    # imports it at load time (only for completion sounds). Stub it in module mode.
    import types
    sys.modules['aud'] = types.ModuleType('aud')
    HARNESS_NOTES.append('aud module missing (bpy-module build); stubbed for import only')

REPORT = {
    'phase': ARGS.phase,
    'blender': {
        'version_string': bpy.app.version_string,
        'version': list(bpy.app.version),
        'build_hash': bpy.app.build_hash.decode() if isinstance(bpy.app.build_hash, bytes) else str(bpy.app.build_hash),
        'build_date': bpy.app.build_date.decode() if isinstance(bpy.app.build_date, bytes) else str(bpy.app.build_date),
        'background': bpy.app.background,
        'is_goo_engine': hasattr(bpy.types, 'ShaderNodeShaderInfo'),
    },
    'sdk': SDK,
    'fuzion_sdk': None,
    'steps': [],
    'warnings': [],
    'errors': [],
}
T0 = time.time()


def step(name, ok, detail=None):
    REPORT['steps'].append({'step': name, 'ok': bool(ok), 'detail': detail, 't': round(time.time() - T0, 2)})
    print(f'[fuzion-baseline] {"OK  " if ok else "FAIL"} {name}' + (f' :: {detail}' if detail and not ok else ''))


def write_report():
    REPORT['elapsed_s'] = round(time.time() - T0, 2)
    with open(os.path.join(OUT, 'report.json'), 'w', encoding='utf-8') as f:
        json.dump(REPORT, f, indent=2, default=str)


# --------------------------------------------------------------------------
# 1. Static check: every icon literal used by the Armory add-on must exist.
# --------------------------------------------------------------------------
def check_icons():
    valid = set(bpy.types.UILayout.bl_rna.functions['prop'].parameters['icon'].enum_items.keys())
    pat = re.compile(r"""icon\s*=\s*['"]([A-Z0-9_]+)['"]""")
    missing = []
    roots = [os.path.join(SDK, 'armory.py'), os.path.join(SDK, 'armory', 'blender')]
    for root in roots:
        files = [root] if os.path.isfile(root) else [
            os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f.endswith('.py')]
        for fp in files:
            with open(fp, encoding='utf-8', errors='replace') as f:
                for ln, line in enumerate(f, 1):
                    for icon in pat.findall(line):
                        if icon not in valid:
                            missing.append({'file': os.path.relpath(fp, SDK), 'line': ln, 'icon': icon,
                                            'code': line.strip()[:160]})
    REPORT['missing_icons'] = missing
    step('static icon check', True, f'{len(missing)} icon literal(s) not defined in this Blender build')


# --------------------------------------------------------------------------
# 2. Register the Armory add-on from an isolated copy of armory.py.
# --------------------------------------------------------------------------
def register_armory():
    addons_dir = os.path.join(ARGS.out, ARGS.phase, 'scripts', 'addons')
    os.makedirs(addons_dir, exist_ok=True)
    shutil.copy(os.path.join(SDK, 'armory.py'), os.path.join(addons_dir, 'armory.py'))
    if addons_dir not in sys.path:
        sys.path.insert(0, addons_dir)
    os.environ['ARMSDK'] = SDK  # Armory checks this before its preferences
    mod = addon_utils.enable('armory', default_set=True, persistent=True, handle_error=None)
    if mod is None:
        raise RuntimeError('addon_utils.enable("armory") returned None')
    prefs = bpy.context.preferences.addons['armory'].preferences
    prefs.sdk_path = SDK
    if ARGS.cmft_opencl != 'default':
        prefs.cmft_use_opencl = ARGS.cmft_opencl == 'on'
        HARNESS_NOTES.append(f"Armory preference 'CMFT: Use OpenCL' set {ARGS.cmft_opencl} (--cmft-opencl)")
    REPORT['cmft_opencl'] = bool(getattr(prefs, 'cmft_use_opencl', True))
    # Armory's start-up chmods the SDK's bundled binaries to 0o777 on Linux/macOS
    # (and raises if any is missing). The harness must not modify the SDK, and the
    # export stage does not run those binaries, so disable it for this process.
    sys.modules['armory'].apply_unix_permissions = lambda sdk: None
    HARNESS_NOTES.append('armory.apply_unix_permissions disabled by harness (no SDK permission changes)')
    REPORT['notes'] = HARNESS_NOTES
    # Armory defers start-up to a timer that never fires in background mode;
    # call the same routine directly.
    sys.modules['armory'].restart_armory(bpy.context)
    import arm  # noqa: F401  (now importable from <SDK>/armory/blender)
    if 'Arm' not in bpy.data.worlds:
        import arm.props
        arm.props.create_wrd()
    step('register Armory add-on', 'Arm' in bpy.data.worlds)


# --------------------------------------------------------------------------
# 3. Capture Armory log output, attributed to the material being parsed.
# --------------------------------------------------------------------------
CURRENT_MATERIAL = [None]
MATERIAL_EXCEPTIONS = {}


def hook_armory():
    import arm.log
    import arm.material.make as make_material

    orig_warn, orig_error = arm.log.warn, arm.log.error

    def warn(text):
        REPORT['warnings'].append({'material': CURRENT_MATERIAL[0], 'text': str(text)})
        return orig_warn(text)

    def error(text):
        REPORT['errors'].append({'material': CURRENT_MATERIAL[0], 'text': str(text)})
        return orig_error(text)

    orig_info = arm.log.info

    def info(text):
        # the extension's export notes (C18, D15, D26), and which lights a
        # Shader Info node's groups leave out (gate 2b)
        if str(text).startswith('Fuzion:') or '(light groups, Shader Info gate 2b)' in str(text):
            REPORT.setdefault('fuzion_notes', []).append(str(text))
        return orig_info(text)

    arm.log.warn, arm.log.error, arm.log.info = warn, error, info
    # Modules that did `from arm.log import ...` are not used for warnings in
    # the material pipeline (they call log.warn via the module), so this is enough.

    orig_parse = make_material.parse

    def parse(material, *a, **kw):
        CURRENT_MATERIAL[0] = material.name
        try:
            return orig_parse(material, *a, **kw)
        except Exception:
            MATERIAL_EXCEPTIONS[material.name] = traceback.format_exc()
            raise
        finally:
            CURRENT_MATERIAL[0] = None

    make_material.parse = parse
    if is_s2r_phase() and tuple(bpy.app.version) == (4, 4, 0):
        # C7 (Phase 1 report): bpy 4.4.0 alone reports the Diffuse BSDF node's
        # type as DIFFUSE_BSDF instead of BSDF_DIFFUSE (fixed in Blender 4.4.1,
        # so not in Goo Engine 4.4.3), and Armory then skips the node. The
        # Shader to RGB scenes need Diffuse BSDF, so on this one test build the
        # harness parses it as Armory parses BSDF_DIFFUSE.
        import arm.material.cycles as cycles
        import arm.material.cycles_nodes.nodes_shader as nodes_shader
        orig_parse_shader = cycles.parse_shader

        def parse_shader(node, socket):
            if node.type == 'DIFFUSE_BSDF':
                cycles.state.reset_outs()
                nodes_shader.parse_bsdfdiffuse(node, socket, cycles.state)
                return cycles.state.get_outs()
            return orig_parse_shader(node, socket)

        cycles.parse_shader = parse_shader
        HARNESS_NOTES.append('bpy 4.4.0: Diffuse BSDF parsed as BSDF_DIFFUSE (C7, a Blender 4.4.0 bug fixed in 4.4.1)')
    import arm.exporter
    arm.exporter.make_material.parse = parse


def record_sdk_identity():
    info = os.path.join(SDK, 'FUZION_SDK.json')
    if os.path.isfile(info):
        with open(info, encoding='utf-8') as f:
            REPORT['fuzion_sdk'] = json.load(f)
    import arm.material.node_meta as nm
    REPORT['extension'] = {
        'hook_present': hasattr(nm, 'EXTENSION_NODES'),
        'extension_nodes': sorted(getattr(nm, 'EXTENSION_NODES', {}).keys()),
    }


class _MockLayout:
    """Stands in for bpy.types.UILayout when calling panel draw functions in
    background mode. Every layout call checks its `icon` argument against the
    build's icon enum and raises TypeError for an unknown name, as Blender's
    real UILayout does."""

    def __init__(self, valid, used):
        object.__setattr__(self, '_valid', valid)
        object.__setattr__(self, '_used', used)

    def __getattr__(self, name):
        def call(*args, **kwargs):
            icon = kwargs.get('icon')
            if isinstance(icon, str):
                self._used.append(icon)
                if icon not in self._valid:
                    raise TypeError(f'UILayout.{name}(): error with keyword argument "icon" - enum "{icon}" not found')
            return _MockLayout(self._valid, self._used)
        return call


def ui_draw_check():
    """C1 regression: draw the Armory player UI in its 'game running' state."""
    import arm.props_ui as ui
    import arm.make_state as state
    valid = set(bpy.types.UILayout.bl_rna.functions['prop'].parameters['icon'].enum_items.keys())
    results = {}
    targets = (('ARM_PT_ArmoryPlayerPanel', 'draw'), ('ARM_PT_TopbarPanel', 'draw_header'))
    saved = state.proc_play
    state.proc_play = object()  # pretend a game is running so the Stop button is drawn
    try:
        for cls_name, fn_name in targets:
            used = []
            fake_self = type('PanelStandIn', (), {})()
            fake_self.layout = _MockLayout(valid, used)
            try:
                getattr(getattr(ui, cls_name), fn_name)(fake_self, bpy.context)
                results[f'{cls_name}.{fn_name}'] = {'ok': True, 'icons': used}
            except TypeError as e:
                results[f'{cls_name}.{fn_name}'] = {'ok': 'icon' not in str(e), 'error': str(e), 'icons': used}
            except Exception as e:  # noqa: BLE001 - unrelated draw errors are reported, not failures
                results[f'{cls_name}.{fn_name}'] = {'ok': True, 'note': f'draw stopped after the player buttons: {e!r}', 'icons': used}
    finally:
        state.proc_play = saved
    REPORT['ui_draw_check'] = results
    failed = [k for k, v in results.items() if not v['ok']]
    step('UI draw check (game running)', not failed, '; '.join(results[k]['error'] for k in failed) or None)


# --------------------------------------------------------------------------
# 4. Scene builders.
# --------------------------------------------------------------------------
def link(obj, scene):
    scene.collection.objects.link(obj)
    return obj


def mesh_object(name, scene, verts, faces):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    me.uv_layers.new(name='UVMap')
    return link(bpy.data.objects.new(name, me), scene)


def cube(name, scene, size=1.0, loc=(0, 0, 0)):
    s = size / 2
    v = [(-s, -s, -s), (s, -s, -s), (s, s, -s), (-s, s, -s), (-s, -s, s), (s, -s, s), (s, s, s), (-s, s, s)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = mesh_object(name, scene, v, f)
    o.location = loc
    return o


def plane(name, scene, size=1.0, loc=(0, 0, 0)):
    s = size / 2
    o = mesh_object(name, scene, [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)])
    o.location = loc
    return o


def principled_material(name, color=(0.8, 0.2, 0.2, 1.0)):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = color
    return m


def add_camera_and_lights(scene):
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0, -12, 6)
    cam.rotation_euler = (1.1, 0, 0)
    scene.camera = cam
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.7, 0.2, 0.4)
    point = link(bpy.data.objects.new('Point', bpy.data.lights.new('Point', 'POINT')), scene)
    point.location = (3, -2, 3)
    point.data.energy = 500
    spot = link(bpy.data.objects.new('Spot', bpy.data.lights.new('Spot', 'SPOT')), scene)
    spot.location = (-3, -2, 4)
    spot.data.energy = 800
    return cam


def build_rig(scene):
    """Two-bone armature, skinned mesh, and two actions (tests 4.4 slotted actions)."""
    arm_data = bpy.data.armatures.new('AV_Rig')
    rig = link(bpy.data.objects.new('AV_Rig', arm_data), scene)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    b0 = arm_data.edit_bones.new('Root')
    b0.head, b0.tail = (0, 0, 0), (0, 0, 1)
    b1 = arm_data.edit_bones.new('Arm')
    b1.head, b1.tail = (0, 0, 1), (0, 0, 2)
    b1.parent = b0
    bpy.ops.object.mode_set(mode='OBJECT')

    # Skinned mesh: a 2-segment column, weighted to both bones.
    verts, faces = [], []
    for z in (0.0, 1.0, 2.0):
        verts += [(-0.2, -0.2, z), (0.2, -0.2, z), (0.2, 0.2, z), (-0.2, 0.2, z)]
    for ring in (0, 1):
        a = ring * 4
        for i in range(4):
            j = (i + 1) % 4
            faces.append((a + i, a + j, a + 4 + j, a + 4 + i))
    body = mesh_object('AV_Frame', scene, verts, faces)
    body.data.materials.append(principled_material('AV_Frame_Mat', (0.1, 0.6, 0.9, 1)))
    vg_root = body.vertex_groups.new(name='Root')
    vg_arm = body.vertex_groups.new(name='Arm')
    vg_root.add(list(range(0, 8)), 1.0, 'REPLACE')
    vg_arm.add(list(range(4, 12)), 1.0, 'REPLACE')
    mod = body.modifiers.new('Armature', 'ARMATURE')
    mod.object = rig
    body.parent = rig

    def key_arm(obj, act_name, angle):
        if obj.pose is None:
            bpy.context.view_layer.update()  # pose is built on depsgraph evaluation
        obj.animation_data_create()
        obj.animation_data.action = None
        pb = obj.pose.bones['Arm']
        pb.rotation_mode = 'XYZ'
        for frame, a in ((1, 0.0), (10, angle), (20, 0.0)):
            pb.rotation_euler = (a, 0, 0)
            pb.keyframe_insert('rotation_euler', frame=frame)
        act = obj.animation_data.action
        act.name = act_name
        act.use_fake_user = True
        return act

    idle = key_arm(rig, 'AV_Idle', 0.3)
    attack = key_arm(rig, 'AV_Attack', 1.2)

    # A "shared library" action authored on a different rig (same bone names),
    # as OVRTEK would do when several Antivirus frames share animations. In
    # Blender 4.4 its slot identifier ("OBDonor_Rig") does not match AV_Rig.
    donor = link(bpy.data.objects.new('Donor_Rig', arm_data.copy()), scene)
    shared = key_arm(donor, 'AV_Shared_Dodge', -0.9)
    donor.animation_data.action = None
    bpy.data.objects.remove(donor)

    # Armory exports the active action plus every NLA strip action.
    rig.animation_data.action = idle
    track = rig.animation_data.nla_tracks.new()
    track.name = 'AV_Moves'
    strips = {}
    for i, act in enumerate((attack, shared)):
        strip = track.strips.new(act.name, 100 + i * 40, act)
        strips[act.name] = {
            'action_slot': getattr(getattr(strip, 'action_slot', None), 'identifier', None),
        }
    actions = [idle, attack, shared]
    REPORT['rig'] = {
        'actions': [a.name for a in actions],
        'action_has_slots_api': hasattr(idle, 'slots'),
        'slots': {a.name: [s.identifier for s in getattr(a, 'slots', [])] for a in actions},
        'legacy_fcurves': {a.name: len(a.fcurves) for a in actions},
        'nla_strips': strips,
    }
    return rig, body


def build_logic_tree(rig, bullet, phys, attack):
    """Logic nodes wired so that FuzionProbe can verify each path at runtime."""
    tree = bpy.data.node_groups.new('AV_Gameplay', 'ArmLogicTreeType')
    n = tree.nodes

    def printer(text):
        p = n.new('LNPrintNode')
        p.inputs['String'].default_value_raw = text
        return p

    on_init = n.new('LNOnInitNode')
    p_init = printer('FUZION_PROBE logic:init')
    tree.links.new(on_init.outputs[0], p_init.inputs[0])

    play = n.new('LNPlayActionFromNode')   # skeletal animation
    play.inputs['Object'].default_value_raw = rig
    play.inputs['Action'].default_value_raw = attack
    play.inputs['Start Frame'].default_value_raw = 0
    play.inputs['End Frame'].default_value_raw = 19
    play.inputs['Loop'].default_value_raw = True
    tree.links.new(on_init.outputs[0], play.inputs[0])

    key = n.new('LNMergedKeyboardNode')     # keyboard -> spawn
    key.property0, key.property1 = 'started', 'space'
    spawn = n.new('LNSpawnObjectNode')
    spawn.inputs['Object'].default_value_raw = bullet
    tree.links.new(key.outputs[0], spawn.inputs[0])
    p_spawn = printer('FUZION_PROBE logic:spawn')
    tree.links.new(spawn.outputs[0], p_spawn.inputs[0])

    mouse = n.new('LNMergedMouseNode')      # mouse -> print
    mouse.property0, mouse.property1 = 'started', 'left'
    p_mouse = printer('FUZION_PROBE input:mouse')
    tree.links.new(mouse.outputs[0], p_mouse.inputs[0])

    pad = n.new('LNMergedGamepadNode')      # gamepad -> impulse
    pad.property0, pad.property1 = 'started', 'cross'
    impulse = n.new('LNApplyImpulseNode')
    impulse.inputs['RB'].default_value_raw = phys
    impulse.inputs['Impulse'].default_value_raw = (0.0, 0.0, 8.0)
    tree.links.new(pad.outputs[0], impulse.inputs[0])
    p_pad = printer('FUZION_PROBE input:gamepad')
    tree.links.new(impulse.outputs[0], p_pad.inputs[0])

    key3 = n.new('LNMergedKeyboardNode')    # keyboard (held) -> character movement
    key3.property0, key3.property1 = 'down', 'w'
    move = n.new('LNTranslateObjectNode')
    move.inputs['Object'].default_value_raw = rig
    move.inputs['Vector'].default_value_raw = (0.0, 0.05, 0.0)
    tree.links.new(key3.outputs[0], move.inputs[0])

    key2 = n.new('LNMergedKeyboardNode')    # keyboard -> scene transition
    key2.property0, key2.property1 = 'started', 'n'
    set_scene = n.new('LNSetSceneNode')
    scene_ref = n.new('LNSceneNode')        # property0 is set once Level2 exists
    tree.links.new(scene_ref.outputs[0], set_scene.inputs['Scene'])
    tree.links.new(key2.outputs[0], set_scene.inputs[0])
    tree.use_fake_user = True
    return tree


def write_silent_wav(path):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(22050)
        w.writeframes(b'\x00\x00' * 2205)


def clear_startup_objects():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)


FUZION_REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PROBE_SOURCE = os.path.join(FUZION_REPO, 'engine', 'haxe', 'FuzionProbe.hx')


def add_probe_trait(obj):
    """Attach the test-only FuzionProbe Haxe trait (inert unless Krom gets --fuzion-* arguments)."""
    t = obj.arm_traitlist.add()
    t.type_prop = 'Haxe Script'
    t.class_name_prop = 'FuzionProbe'


def install_probe_source():
    """Copy FuzionProbe.hx into the project's Sources/<package>/ (written next to the .blend)."""
    import arm.utils
    wrd = bpy.data.worlds['Arm']
    package = arm.utils.safestr(wrd.arm_project_package)
    dest_dir = os.path.join(arm.utils.get_fp(), 'Sources', *package.split('.'))
    os.makedirs(dest_dir, exist_ok=True)
    with open(PROBE_SOURCE, encoding='utf-8') as f:
        src = f.read().replace('package arm;', f'package {package};', 1)
    with open(os.path.join(dest_dir, 'FuzionProbe.hx'), 'w', encoding='utf-8') as f:
        f.write(src)


def build_gameplay_scene(renderer):
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'AVTest'
    add_camera_and_lights(scene)
    ground = plane('Ground', scene, 40)
    ground.data.materials.append(principled_material('Ground_Mat', (0.3, 0.3, 0.3, 1)))
    rig, body = build_rig(scene)
    crate = cube('Crate', scene, 1.0, (2, 0, 3))
    crate.data.materials.append(principled_material('Crate_Mat', (0.7, 0.5, 0.2, 1)))
    bullet = cube('Bullet', scene, 0.2, (0, 0, -10))
    bullet.data.materials.append(principled_material('Bullet_Mat', (1, 1, 0, 1)))

    # Object-level animation.
    crate.animation_data_create()
    for frame, z in ((1, 3.0), (30, 4.0)):
        crate.location.z = z
        crate.keyframe_insert('location', frame=frame, index=2)

    # Rigid-body physics (Bullet in Armory): a box that falls onto the ground.
    phys = cube('PhysBox', scene, 1.0, (-2, 0, 4))
    phys.data.materials.append(principled_material('PhysBox_Mat', (0.2, 0.8, 0.3, 1)))
    for obj, kind in ((ground, 'PASSIVE'), (phys, 'ACTIVE')):
        with bpy.context.temp_override(object=obj, active_object=obj, selected_objects=[obj]):
            bpy.ops.rigidbody.object_add(type=kind)

    # Audio.
    wav = os.path.join(OUT, 'silence.wav')
    write_silent_wav(wav)
    spk = link(bpy.data.objects.new('Speaker', bpy.data.speakers.new('Speaker')), scene)
    spk.data.sound = bpy.data.sounds.load(wav)

    # Traits: logic nodes + a bundled Haxe trait.
    tree = build_logic_tree(rig, bullet, phys, bpy.data.actions['AV_Attack'])
    t = rig.arm_traitlist.add()
    t.type_prop = 'Logic Nodes'
    t.node_tree_prop = tree
    t2 = crate.arm_traitlist.add()
    t2.type_prop = 'Bundled Script'
    t2.class_name_prop = 'SimpleRotateObject'

    # Second scene for transition tests.
    level2 = bpy.data.scenes.new('Level2')
    l2cube = cube('Level2_Cube', level2, 1.0)
    # A camera and world, so the runtime renders Level2 (and its probe reports) after the switch.
    l2cam = link(bpy.data.objects.new('Level2_Camera', bpy.data.cameras.new('Level2_Camera')), level2)
    l2cam.location = (0.0, -6.0, 2.0)
    l2cam.rotation_euler = (1.35, 0.0, 0.0)
    level2.camera = l2cam
    if scene.world is not None:
        level2.world = scene.world
    for node in tree.nodes:
        if node.bl_idname == 'LNSceneNode':
            node.property0 = level2

    # Runtime probe (inert during normal Play).
    add_probe_trait(scene.camera)
    add_probe_trait(l2cube)

    import arm.utils
    arm.utils.check_default_props()  # Armory's UI normally does this before building
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = SCENE_BINARY  # JSON scene data for inspection, except gameplay_binary
    REPORT['scene_data'] = 'binary' if SCENE_BINARY else 'json'
    wrd.arm_physics = 'Enabled'
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = renderer
    apply_probe_option(rpdat)
    REPORT['scene'] = {'renderer': renderer, 'objects': [o.name for o in scene.objects]}
    REPORT['rig']['authored_peak_angle'] = {'AV_Idle': 0.3, 'AV_Attack': 1.2, 'AV_Shared_Dodge': -0.9}


def build_material_scene():
    """One plane per shader node type, wired so the node feeds the surface."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'MatCoverage'
    add_camera_and_lights(scene)
    skip_prefixes = ('ShaderNodeOutput', 'ShaderNodeCustomGroup', 'ShaderNodeGroup', 'ShaderNodeTree')
    node_types = sorted(
        name for name in dir(bpy.types)
        if name.startswith('ShaderNode') and not name.startswith(skip_prefixes)
        and isinstance(getattr(bpy.types, name), type) and issubclass(getattr(bpy.types, name), bpy.types.ShaderNode))
    REPORT['node_types'] = {}
    goo_nodes = {'ShaderNodeShaderInfo', 'ShaderNodeLightInfo', 'ShaderNodeScreenspaceInfo', 'ShaderNodeSetDepth',
                 'ShaderNodeCurvature', 'ShaderNodeTexHexagon', 'ShaderNodeTwirl', 'ShaderNodeWaterRipples',
                 'ShaderNodeSdfPrimitive', 'ShaderNodeSdfOp', 'ShaderNodeSdfVectorOp', 'ShaderNodeSdfNoise',
                 'ShaderNodeOKLabColorRamp'}
    for i, idname in enumerate(node_types):
        mat = bpy.data.materials.new(f'cov_{idname}')
        mat.use_nodes = True
        nt = mat.node_tree
        out = nt.nodes.get('Material Output')
        bsdf = nt.nodes.get('Principled BSDF')
        try:
            node = nt.nodes.new(idname)
        except Exception as e:  # noqa: BLE001
            REPORT['node_types'][idname] = {'status': 'cannot_instantiate', 'detail': str(e)}
            bpy.data.materials.remove(mat)
            continue
        outputs = [s for s in node.outputs if s.enabled]
        wired = None
        shader_out = next((s for s in outputs if s.type == 'SHADER'), None)
        if shader_out is not None:
            # Shader node (incl. Goo "Set Depth", which also takes a Shader input).
            shader_in = next((s for s in node.inputs if s.type == 'SHADER'), None)
            if shader_in is not None:
                nt.links.new(bsdf.outputs[0], shader_in)
            nt.links.new(shader_out, out.inputs['Surface'])
            wired = 'surface'
        elif outputs:
            # Value/colour/vector node: route through Emission (the usual NPR pattern).
            emis = nt.nodes.new('ShaderNodeEmission')
            nt.links.new(outputs[0], emis.inputs['Color'])
            nt.links.new(emis.outputs[0], out.inputs['Surface'])
            wired = f'emission<-{outputs[0].name}'
            # A shader->RGB node needs a shader input: feed it a diffuse BSDF.
            shader_in = next((s for s in node.inputs if s.type == 'SHADER'), None)
            if shader_in is not None:
                diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
                nt.links.new(diff.outputs[0], shader_in)
                wired += ' (diffuse->shader input)'
        else:
            REPORT['node_types'][idname] = {'status': 'no_outputs'}
            bpy.data.materials.remove(mat)
            continue
        p = plane(f'cov_{i:03d}', scene, 0.9, ((i % 16) - 8, (i // 16) * 1.2, 0))
        p.data.materials.append(mat)
        REPORT['node_types'][idname] = {'status': 'pending', 'wired': wired, 'node_type': node.type,
                                        'material': mat.name, 'object': p.name, 'goo_only': idname in goo_nodes}
    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    apply_probe_option(rpdat)


def twirl_node_type():
    """Returns (bl_idname, kind). Uses Goo Engine's node when the build has it,
    otherwise registers a Python stand-in with the same sockets so the
    exporter path can still be exercised on stock Blender."""
    if hasattr(bpy.types, 'ShaderNodeTwirl'):
        return 'ShaderNodeTwirl', 'goo_engine_node'

    class FuzionTestTwirl(bpy.types.Node):
        bl_idname = 'FuzionTestTwirl'
        bl_label = 'Twirl (Fuzion test stand-in)'

        @classmethod
        def poll(cls, ntree):
            return ntree.bl_idname == 'ShaderNodeTree'

        def init(self, context):
            self.inputs.new('NodeSocketVector', 'Vector').default_value = (0.0, 0.0, 0.0)
            self.inputs.new('NodeSocketVector', 'Center').default_value = (0.5, 0.5, 0.0)
            self.inputs.new('NodeSocketFloat', 'Amount').default_value = 0.0
            self.outputs.new('NodeSocketVector', 'Vector')

    if not hasattr(bpy.types, 'FuzionTestTwirl'):
        bpy.utils.register_class(FuzionTestTwirl)
    import arm.material.node_meta as nm
    ext = getattr(nm, 'EXTENSION_NODES', None)
    if ext is not None and 'TWIRL' in ext:
        ext['FuzionTestTwirl'] = ext['TWIRL']  # route the stand-in to the real TWIRL parser
    return 'FuzionTestTwirl', 'python_stand_in'


TWIRL_AMOUNT = 8.0
TWIRL_CHECKER_SCALE = 8.0


def build_twirl_scene():
    """Lighting-independent parity scene: an orthographic camera looks straight
    down at a 2x2 plane whose emission colour is a checker texture sampled at
    Twirl(UV). Standard view transform and no tonemapping, so a Goo Engine
    render and an Armory runtime capture can be compared pixel by pixel."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'NPRTwirl'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = 2.0
    cam.location = (0.0, 0.0, 5.0)
    cam.rotation_euler = (0.0, 0.0, 0.0)
    scene.camera = cam
    scene.render.resolution_x = scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = 'Standard'
    scene.view_settings.look = 'None'
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0

    idname, kind = twirl_node_type()
    mat = bpy.data.materials.new('NPR_Twirl_Mat')
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    out = nt.nodes.get('Material Output')
    uv = nt.nodes.new('ShaderNodeTexCoord')
    tw = nt.nodes.new(idname)
    tw.name = 'Twirl'
    tw.inputs['Center'].default_value = (0.5, 0.5, 0.0)
    tw.inputs['Amount'].default_value = TWIRL_AMOUNT
    chk = nt.nodes.new('ShaderNodeTexChecker')
    chk.inputs['Scale'].default_value = TWIRL_CHECKER_SCALE
    chk.inputs['Color1'].default_value = (1.0, 1.0, 1.0, 1.0)
    chk.inputs['Color2'].default_value = (0.0, 0.0, 0.0, 1.0)
    emis = nt.nodes.new('ShaderNodeEmission')
    nt.links.new(uv.outputs['UV'], tw.inputs['Vector'])
    nt.links.new(tw.outputs['Vector'], chk.inputs['Vector'])
    nt.links.new(chk.outputs['Color'], emis.inputs['Color'])
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    p = plane('TwirlPlane', scene, 2.0)
    # UVs 0..1 across the plane, matching Blender's default plane.
    uvl = p.data.uv_layers.active.data
    for loop, co in zip(p.data.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        uvl[loop.index].uv = co
    p.data.materials.append(mat)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    if hasattr(rpdat, 'arm_tonemap'):
        rpdat.arm_tonemap = 'Off'
    if hasattr(rpdat, 'rp_antialiasing'):
        rpdat.rp_antialiasing = 'Off'
    apply_probe_option(rpdat)
    add_probe_trait(cam)
    REPORT['twirl'] = {'node': idname, 'kind': kind, 'amount': TWIRL_AMOUNT, 'checker_scale': TWIRL_CHECKER_SCALE,
                       'material': mat.name}


TRANSFER_COLUMNS = 32
TRANSFER_LOW_SCALE = 0.05


def math_node(nt, op, a=None, b=None, value_b=None):
    n = nt.nodes.new('ShaderNodeMath')
    n.operation = op
    if a is not None:
        nt.links.new(a, n.inputs[0])
    if b is not None:
        nt.links.new(b, n.inputs[1])
    elif value_b is not None:
        n.inputs[1].default_value = value_b
    return n


def set_tonemap_standard(rpdat):
    """The Fuzion SDK's "Standard (sRGB)" tonemap (patch 0006) where it exists, else "Off"
    (stock Armory has no output transform matching Blender's Standard view)."""
    items = [i.identifier for i in rpdat.bl_rna.properties['arm_tonemap'].enum_items]
    rpdat.arm_tonemap = 'Standard' if 'Standard' in items else 'Off'
    return rpdat.arm_tonemap


def parity_camera(scene, name='Camera'):
    """Orthographic camera looking straight down at a 2x2 area: 512x512, Standard view."""
    cam = link(bpy.data.objects.new(name, bpy.data.cameras.new(name)), scene)
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = 2.0
    cam.location = (0.0, 0.0, 5.0)
    cam.rotation_euler = (0.0, 0.0, 0.0)
    scene.camera = cam
    scene.render.resolution_x = scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = 'Standard'
    scene.view_settings.look = 'None'
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0
    return cam


def unit_uv_plane(name, scene):
    p = plane(name, scene, 2.0)
    uvl = p.data.uv_layers.active.data
    for loop, co in zip(p.data.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        uvl[loop.index].uv = co
    return p


def build_transfer_scene():
    """Colour-transfer parity scene: emission = a grey value per patch, no
    lighting involved. Top half (v > 0.5): linear i/31 for column i of 32;
    bottom half: 0.05 * i/31, where Armory's gamma 2.2 and the sRGB curve
    differ most. Pixels are compared at patch centres."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'LitTransfer'
    cam = parity_camera(scene)
    mat = bpy.data.materials.new('Transfer_Mat')
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    out = nt.nodes.get('Material Output')
    uv = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(uv.outputs['UV'], sep.inputs[0])
    col = math_node(nt, 'FLOOR', math_node(nt, 'MULTIPLY', sep.outputs['X'], value_b=float(TRANSFER_COLUMNS)).outputs[0])
    full = math_node(nt, 'DIVIDE', col.outputs[0], value_b=float(TRANSFER_COLUMNS - 1))
    low = math_node(nt, 'MULTIPLY', full.outputs[0], value_b=TRANSFER_LOW_SCALE)
    top = math_node(nt, 'GREATER_THAN', sep.outputs['Y'], value_b=0.5)
    span = math_node(nt, 'SUBTRACT', full.outputs[0], low.outputs[0])
    value = math_node(nt, 'ADD', low.outputs[0], math_node(nt, 'MULTIPLY', top.outputs[0], span.outputs[0]).outputs[0])
    emis = nt.nodes.new('ShaderNodeEmission')
    emis.inputs['Strength'].default_value = 1.0
    nt.links.new(value.outputs[0], emis.inputs['Color'])
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    unit_uv_plane('TransferPlane', scene).data.materials.append(mat)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = True  # binary scene data: the stock reference runs too (C10 is JSON-only)
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    tonemap = set_tonemap_standard(rpdat)
    if hasattr(rpdat, 'rp_antialiasing'):
        rpdat.rp_antialiasing = 'Off'
    apply_probe_option(rpdat)
    add_probe_trait(cam)
    REPORT['transfer'] = {'columns': TRANSFER_COLUMNS, 'low_scale': TRANSFER_LOW_SCALE, 'tonemap': tonemap,
                          'material': mat.name, 'resolution': [512, 512]}


def to_iron_quat(euler):
    """Blender XYZ Euler -> quaternion in Iron's (x, y, z, w) order."""
    import mathutils
    q = mathutils.Euler(euler, 'XYZ').to_quaternion()
    return [q.x, q.y, q.z, q.w]


def build_states_scene():
    """Scene for the probe's states: a skinned rig, a cube and a ground lit by a
    sun and a point light. The states (STATES_SPEC) move, recolour and dim the
    point light, turn the sun, and hold the rig's AV_Attack action at a frame."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'LitStates'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -7.0, 2.5)
    cam.rotation_euler = (1.3, 0.0, 0.0)
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 640, 360
    scene.render.resolution_percentage = 100
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.7, 0.2, 0.4)
    sun.data.energy = 2.0
    point = link(bpy.data.objects.new('Point', bpy.data.lights.new('Point', 'POINT')), scene)
    point.location = (2.0, -2.0, 2.0)
    point.data.energy = 400.0
    ground = plane('Ground', scene, 12)
    ground.data.materials.append(principled_material('Ground_Mat', (0.5, 0.5, 0.5, 1)))
    crate = cube('Crate', scene, 1.0, (1.5, 0.5, 0.5))
    crate.data.materials.append(principled_material('Crate_Mat', (0.7, 0.5, 0.2, 1)))
    rig, body = build_rig(scene)
    rig.location = (-1.0, 0.0, 0.0)
    add_probe_trait(cam)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = True  # binary scene data: the stock reference runs too (C10 is JSON-only)
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Forward'
    apply_probe_option(rpdat)
    REPORT['states_spec'] = states_spec()
    REPORT['scene'] = {'renderer': 'Forward', 'objects': [o.name for o in scene.objects]}


STATES_FILE = 'fuzion_states.json'
STATE_HOLD = {'object': 'AV_Frame', 'action': 'AV_Attack', 'frame_index': 9, 'bone': 'Arm'}


def states_spec():
    return {'settle_frames': 3, 'states': [
        {'name': 'authored'},
        {'name': 'point_moved', 'objects': {'Point': {'loc': [-2.5, -1.5, 1.5]}}},
        {'name': 'point_recoloured', 'lights': {'Point': {'color': [1.0, 0.25, 0.1], 'strength_scale': 0.5}}},
        {'name': 'sun_turned', 'objects': {'Sun': {'rot': to_iron_quat((0.2, -0.6, 1.2))}}},
        {'name': 'pose_held', 'actions': {STATE_HOLD['object']: {
            'action': STATE_HOLD['action'], 'frame_index': STATE_HOLD['frame_index'], 'bone': STATE_HOLD['bone']}}},
    ]}


def build_perf_scene(n_lights):
    """Frame-time scene: 25 cubes on a ground plane, a shadowed sun and
    n_lights point lights without shadows in a ring; Deferred, 1920x1080,
    VSync off. Stock (Principled) materials: the baseline later lit-node
    materials are measured against."""
    import math
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'PerfLights'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -16.0, 9.0)
    cam.rotation_euler = (1.05, 0.0, 0.0)
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.7, 0.2, 0.4)
    sun.data.energy = 2.0
    for i in range(n_lights):
        a = 2.0 * math.pi * i / n_lights
        lamp = link(bpy.data.objects.new(f'Point_{i:02d}', bpy.data.lights.new(f'Point_{i:02d}', 'POINT')), scene)
        lamp.location = (6.0 * math.cos(a), 6.0 * math.sin(a), 2.0)
        lamp.data.energy = 300.0
        lamp.data.use_shadow = False
    ground = plane('Ground', scene, 40)
    ground.data.materials.append(principled_material('Ground_Mat', (0.4, 0.4, 0.4, 1)))
    mat = principled_material('Cube_Mat', (0.6, 0.6, 0.65, 1))
    for i in range(25):
        c = cube(f'Cube_{i:02d}', scene, 1.0, ((i % 5) * 2.5 - 5.0, (i // 5) * 2.5 - 5.0, 0.5))
        c.data.materials.append(mat)
    add_probe_trait(cam)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = True  # binary scene data: the stock reference runs too (C10 is JSON-only)
    wrd.arm_vsync = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Deferred'
    apply_probe_option(rpdat)
    REPORT['perf_scene'] = {'point_lights': n_lights, 'point_light_shadows': False, 'sun_shadows': True,
                            'cubes': 25, 'renderer': 'Deferred', 'resolution': [1920, 1080], 'vsync': False,
                            'max_lights': getattr(rpdat, 'rp_max_lights', None),
                            'shadowmap_atlas': getattr(rpdat, 'rp_shadowmap_atlas', None)}


def build_perf_cull_scene(mode):
    """Frame-time scene for D15 (Goo's Backface Culling on lit-node
    materials): 18 open bowls and 18 closed balls (128 x 64 segments, about
    440k triangles) in a grid on a lit-node ground, seen at an angle so the
    camera looks into the bowls, under a shadowed sun (4 cascades) and one
    shadowed point light (cube map); Deferred (lit-node materials in the
    fz_forward pass), 1920x1080, VSync off. Every material is lit-node
    (Diffuse -> Shader to RGB -> Emission), so the stock SDK only exports it.

      off          Backface Culling off: camera and shadow maps draw both sides
      on           Backface Culling on: the camera culls back faces, the shadow
                   maps still draw both sides (Goo, D15)
      stockshadow  as 'on', but the shadow maps cull back faces as stock Armory
                   does (the D15 shadow mapping switched off for this
                   measurement only, in this script): 'on' minus this is what
                   two-sided shadows cost"""
    import math
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'PerfCull'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -15.0, 11.0)
    cam.rotation_euler = (0.95, 0.0, 0.0)
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.6, 0.2, 0.5)
    sun.data.energy = 2.0
    lamp = link(bpy.data.objects.new('Point', bpy.data.lights.new('Point', 'POINT')), scene)
    lamp.location = (0.5, -0.5, 4.0)
    lamp.data.energy = 600.0
    for o in (sun, lamp):
        o.data.use_shadow = True
    culling = mode != 'off'
    ground = plane('Ground', scene, 30)
    ground.data.materials.append(shader_to_rgb_material('S2R_PerfGround_Mat', (0.5, 0.5, 0.5)))
    mats = {}
    for shape, albedo in (('bowl', (0.8, 0.6, 0.4)), ('ball', (0.6, 0.7, 0.8))):
        mats[shape] = shader_to_rgb_material(f'S2R_Perf{shape.capitalize()}_Mat', albedo)
        mats[shape].use_backface_culling = culling
    for i in range(36):
        x, y = (i % 6) * 2.2 - 5.5, (i // 6) * 2.2 - 5.5
        shape = 'bowl' if (i + i // 6) % 2 == 0 else 'ball'
        make = uv_bowl if shape == 'bowl' else uv_sphere
        o = make(f'Perf_{shape}_{i:02d}', scene, 0.9, 128, 64, (x, y, 1.0))
        o.data.materials.append(mats[shape])
    add_probe_trait(cam)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = True
    wrd.arm_vsync = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = 'Deferred'
    rpdat.rp_shadows = True
    rpdat.rp_shadowmap_cascades = '4'
    rpdat.rp_shadowmap_atlas = False
    apply_probe_option(rpdat)
    hook = None
    if mode == 'stockshadow':
        hook = override_cull_hook_for_measurement()
    triangles = sum(sum(len(p.vertices) - 2 for p in o.data.polygons)
                    for o in scene.objects if o.type == 'MESH')
    REPORT['perf_scene'] = {'kind': 'cull', 'mode': mode, 'backface_culling': culling,
                            'shadow_maps_two_sided': mode != 'stockshadow', 'hook_override': hook,
                            'bowls': 18, 'balls': 18, 'triangles': triangles, 'segments': [128, 64],
                            'sun_shadows': True, 'cascades': rpdat.rp_shadowmap_cascades,
                            'point_lights': 1, 'point_light_shadows': True,
                            'renderer': 'Deferred', 'resolution': [1920, 1080], 'vsync': False}


def build_perf_world_scene(view, renderer, mode):
    """Frame-time scene for C20 (SDK patch 0016): 9 lit-node spheres (64 x 32
    segments) on a lit-node ground, an unshadowed sun, the World background
    (a plain colour, or a Nishita sky, the costliest world shader Armory
    has), 1920x1080, VSync off. The camera looks 40 degrees down across the
    ground, so the background fills about half the view: orthographic
    (scale 16, clip 0.5-30: the stock sky dome reaches only part of it) or
    perspective (50 mm, clip 0.1-100: the stock dome everywhere). 'on' turns
    the C20 setting on: the orthographic camera then draws the World pass in
    place of the dome; the perspective one must not change."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'PerfWorld'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -16.0, 10.0)
    cam.rotation_euler = (math.radians(50.0), 0.0, 0.0)
    ortho = view.startswith('ortho')
    if ortho:
        cam.data.type = 'ORTHO'
        cam.data.ortho_scale = 16.0
        cam.data.clip_start, cam.data.clip_end = 0.5, 30.0
    else:
        cam.data.clip_start, cam.data.clip_end = 0.1, 100.0
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.6, 0.2, 0.5)
    sun.data.energy = 2.0
    sun.data.use_shadow = False
    if view.endswith('sky'):
        world = c20_sky_world(scene)
    else:
        uniform_world(scene, S2R_WORLD)
        world = {'kind': 'plain', 'colour': list(S2R_WORLD)}
    ground = plane('Ground', scene, 12)
    ground.data.materials.append(shader_to_rgb_material('S2R_PerfGround_Mat', (0.5, 0.5, 0.5)))
    mat = shader_to_rgb_material('S2R_PerfBall_Mat', (0.6, 0.7, 0.8))
    for i in range(9):
        o = uv_sphere(f'Perf_ball_{i}', scene, 0.9, 64, 32, ((i % 3) * 3.0 - 3.0, (i // 3) * 3.0 - 3.0, 1.0))
        o.data.materials.append(mat)
    add_probe_trait(cam)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = True
    wrd.arm_vsync = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = renderer.capitalize()
    rpdat.rp_shadows = False
    rpdat.rp_background = 'World'
    setting = set_c20_setting(wrd, mode == 'on')
    apply_probe_option(rpdat)
    REPORT['perf_scene'] = {'kind': 'world', 'view': view, 'camera': 'orthographic' if ortho else 'perspective',
                            'camera_data': cam.data.name,
                            'world': world, 'renderer': renderer.capitalize(), 'mode': mode, 'setting': setting,
                            'expected_flag': ortho and mode == 'on', 'spheres': 9, 'segments': [64, 32],
                            'clip': [cam.data.clip_start, cam.data.clip_end], 'resolution': [1920, 1080],
                            'vsync': False}


def toon_s2r_material(name, albedo, ramp):
    """Diffuse BSDF -> Shader to RGB -> red channel * scale -> constant Color
    Ramp -> Emission: the perf_info 's2r' twin of a Shader Info toon
    material (M1's light loop only)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    out = nt.nodes.get('Material Output')
    diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Color'].default_value = (*albedo, 1.0)
    diff.inputs['Roughness'].default_value = 0.0
    s2r = nt.nodes.new('ShaderNodeShaderToRGB')
    nt.links.new(diff.outputs['BSDF'], s2r.inputs['Shader'])
    sep = nt.nodes.new('ShaderNodeSeparateColor')
    nt.links.new(s2r.outputs['Color'], sep.inputs['Color'])
    r = nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.interpolation = 'CONSTANT'
    for el, (pos, col) in zip(r.color_ramp.elements, ramp['stops']):
        el.position = pos
        el.color = (*col, 1.0)
    nt.links.new(_math(nt, 'MULTIPLY', sep.outputs['Red'], ramp['scale']), r.inputs['Fac'])
    emis = nt.nodes.new('ShaderNodeEmission')
    nt.links.new(r.outputs['Color'], emis.inputs['Color'])
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    return mat


PERF_INFO_RAMP = {'scale': 0.5, 'stops': ((0.0, (0.1, 0.08, 0.15)), (0.4, (0.9, 0.8, 0.6)))}


PERF_GROUP = 'Fuzion Perf'


def build_perf_info_scene(n_lights, renderer, mode):
    """Frame-time scene for Shader Info (gate 2a, SHADER_INFO_PLAN.md 8): 9
    spheres (64 x 32 segments) on a ground, a shadowed sun (4 cascades) and
    n_lights - 1 unshadowed point lights in a ring (so 1, 4 or 16 lights:
    Armory's sun-only and clustered modes), 1920x1080, VSync off. 'info':
    every material is a Shader Info toon (Diffuse Shading's red channel
    through a constant Color Ramp: one Shader Info light loop); 's2r': the
    same toon from a Shader to RGB of a Diffuse BSDF (M1's loop). 'info'
    minus 's2r' is what the second loop costs. 'groups' (gate 2b): as
    'info', with every other light in a named group the materials take
    without its shadows, so the nodes use the group-aware loop
    (fz_shader_info_g); 'groups' minus 'info' is what the group tests cost."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'PerfInfo'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -14.0, 9.0)
    cam.rotation_euler = (math.radians(55.0), 0.0, 0.0)
    cam.data.clip_start, cam.data.clip_end = 0.1, 100.0
    scene.camera = cam
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.6, 0.2, 0.5)
    sun.data.energy = 2.0
    sun.data.use_shadow = True
    lamps = [sun]
    for i in range(n_lights - 1):
        a = 2.0 * math.pi * i / max(1, n_lights - 1)
        lamp = link(bpy.data.objects.new(f'Point_{i:02d}', bpy.data.lights.new(f'Point_{i:02d}', 'POINT')), scene)
        lamp.location = (5.0 * math.cos(a), 5.0 * math.sin(a), 2.0)
        lamp.data.energy = 200.0
        lamp.data.use_shadow = False
        lamps.append(lamp)
    uniform_world(scene, S2R_WORLD)
    mats = {}
    for key, albedo in (('ground', (0.5, 0.5, 0.5)), ('ball', (0.6, 0.7, 0.8))):
        name = f'S2R_PerfInfo{key.capitalize()}_Mat'
        if mode in ('info', 'groups'):
            idname, _kind = shader_info_node_type()
            mats[key] = shader_info_material(name, {'output': 'Diffuse Shading', 'ramp': PERF_INFO_RAMP}, idname)
        else:
            mats[key] = toon_s2r_material(name, albedo, PERF_INFO_RAMP)
    grouped = []
    if mode == 'groups':
        # Gate 2b: every other light (the sun alone with one light) only in a
        # named group the materials have with Ignore Shadows: each light still
        # lights Diffuse Shading, so the loop does the same lighting work as
        # 'info' plus the group tests (the grouped variant, fz_shader_info_g)
        for i, lamp in enumerate(lamps):
            if i % 2 == (1 if n_lights > 1 else 0):
                apply_owner_groups(lamp.data, [PERF_GROUP], False)
                grouped.append(lamp.name)
        for mat in mats.values():
            apply_owner_groups(mat, [(PERF_GROUP, True)], True)
        if _kind == 'python_stand_in':
            info_group_stand_in_sync('sorted', 'windows')
    ground = plane('Ground', scene, 12)
    ground.data.materials.append(mats['ground'])
    for i in range(9):
        o = uv_sphere(f'Perf_ball_{i}', scene, 0.9, 64, 32, ((i % 3) * 3.0 - 3.0, (i // 3) * 3.0 - 3.0, 1.0))
        o.data.materials.append(mats['ball'])
    add_probe_trait(cam)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = True
    wrd.arm_vsync = False
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = renderer.capitalize()
    rpdat.rp_shadows = True
    rpdat.rp_shadowmap_cascades = '4'
    rpdat.rp_shadowmap_atlas = False
    apply_probe_option(rpdat)
    REPORT['perf_scene'] = {'kind': 'info', 'mode': mode, 'lights': n_lights, 'point_lights': n_lights - 1,
                            'grouped_lights': grouped,
                            'point_light_shadows': False, 'sun_shadows': True,
                            'cascades': rpdat.rp_shadowmap_cascades, 'renderer': renderer.capitalize(),
                            'spheres': 9, 'segments': [64, 32], 'resolution': [1920, 1080], 'vsync': False,
                            'max_lights': getattr(rpdat, 'rp_max_lights', None)}


def inspect_perf_world(build_dir):
    """perf_world_*: the camera flag and the world contexts as exported."""
    assets = os.path.join(build_dir, 'compiled', 'Assets')
    path = next((os.path.join(assets, 'PerfWorld' + e) for e in ('.json', '.arm')
                 if os.path.isfile(os.path.join(assets, 'PerfWorld' + e))), None)
    data = load_scene_data(path) if path else {}
    flags = {c['name']: c.get('fz_ortho_world') for c in data.get('camera_datas') or [] if 'fz_ortho_world' in c}
    contexts = None
    world = data.get('world_ref')
    for ext in ('.json', '.arm'):
        p = os.path.join(build_dir, 'compiled', 'Shaders', f'World_{world}_data{ext}')
        if world and os.path.isfile(p):
            contexts = [c.get('name') for c in load_scene_data(p).get('contexts') or []]
            break
    REPORT['perf_scene']['export'] = {'scene_file': bool(path), 'camera_flags': flags, 'world_contexts': contexts}
    step('C20 frame-time scene exported', bool(path), json.dumps(REPORT['perf_scene']['export']))


def override_cull_hook_for_measurement():
    """perf_cull_stockshadow only: wraps the Fuzion 'cull_modes' hook so a
    lit-node material with Backface Culling on has its shadow maps culled as
    stock Armory culls them ('clockwise'). Changes this Blender session's
    registry, never the SDK or the extension's files."""
    import arm.material.node_meta as node_meta
    original = (getattr(node_meta, 'EXTENSION_HOOKS', None) or {}).get('cull_modes')
    if original is None:
        return 'no cull_modes hook registered (stock SDK): nothing to override'

    def stock_shadow(material):
        modes = original(material)
        if modes and modes.get('camera') == 'clockwise':
            return dict(modes, shadowmap='clockwise')
        return modes
    node_meta.register_extension_hook('cull_modes', stock_shadow)
    return "cull_modes wrapped: shadowmap 'clockwise' where the camera culls"


IDENTITY_GROUP = 'Fuzion Key'


def build_groups_s2r_scene(renderer):
    """Export-only (gate 2b, D27): a Shader to RGB project (lit-node
    materials, no Shader Info node) whose materials have light groups. Goo
    masks a material's own BSDF lighting by them (Phase 3 M3, not
    implemented), so Fuzion must export it exactly as the previous SDK does
    (no group field on any light) and warn: S2R_GrpsSphere_Mat (the default
    group only) shares no group with Key (excluded lighting),
    S2R_GrpsGround_Mat (default and Key's group, marked Ignore Shadows) gets
    Key's light but not its shadow (excluded shadows); S2R_GrpsLamp_Mat
    meets every light and must not be named."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'GroupsS2R'
    cam = parity_camera(scene)
    cam.data.ortho_scale = 4.0
    uniform_world(scene, S2R_WORLD)
    shader_info_node_type()  # the stand-in group properties on stock Blender (no node is used)
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.55, 0.0, 0.9)
    sun.data.use_shadow = True
    key = link(bpy.data.objects.new('Key', bpy.data.lights.new('Key', 'POINT')), scene)
    key.location = (0.5, -0.5, 2.0)
    key.data.energy = 40.0
    key.data.use_shadow = True
    apply_owner_groups(key.data, [IDENTITY_GROUP], False)
    specs = (('S2R_GrpsSphere_Mat', (0.6, 0.5, 0.4), [], True),
             ('S2R_GrpsGround_Mat', (0.4, 0.4, 0.45), [(IDENTITY_GROUP, True)], True),
             ('S2R_GrpsLamp_Mat', (0.7, 0.7, 0.5), [IDENTITY_GROUP], True))
    mats = {}
    for name, albedo, names, use_default in specs:
        mats[name] = shader_to_rgb_material(name, albedo)
        apply_owner_groups(mats[name], names, use_default)
    plane('Grps_Ground', scene, 4.0).data.materials.append(mats['S2R_GrpsGround_Mat'])
    uv_sphere('Grps_Sphere', scene, 0.5, 64, 32, (-0.6, 0.0, 0.5)).data.materials.append(mats['S2R_GrpsSphere_Mat'])
    cube('Grps_Lamp', scene, 0.5, (0.8, 0.3, 0.25)).data.materials.append(mats['S2R_GrpsLamp_Mat'])
    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = renderer == 'deferred'
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    set_parity_render_path(rpdat, renderer.capitalize())
    rpdat.rp_shadows = True
    apply_probe_option(rpdat)
    REPORT['groups_m3'] = {'scene': scene.name, 'shadows': True,
                           'expected': {'S2R_GrpsSphere_Mat': {'unlit': ['Key'], 'unshadowed': []},
                                        'S2R_GrpsGround_Mat': {'unlit': [], 'unshadowed': ['Key']}},
                           'no_warning': ['S2R_GrpsLamp_Mat']}


def build_identity_scene(lights, renderer):
    """A Goo-free scene for the byte-identity corpus, one Armory light mode each:
    sun only; one point light (_SinglePoint); one spot light (_SinglePoint, spot);
    three point lights (_Clusters); sun, points and spot with the shadow-map
    atlas on (_Clusters, atlas); 16 point lights without the atlas (_Clusters,
    more than Armory's 4: Goo-free projects keep that limit, D13)."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'Identity'
    cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
    cam.location = (0.0, -10.0, 5.0)
    cam.rotation_euler = (1.1, 0.0, 0.0)
    scene.camera = cam
    ground = plane('Ground', scene, 20)
    ground.data.materials.append(principled_material('Ground_Mat', (0.4, 0.4, 0.4, 1)))
    c = cube('Crate', scene, 1.0, (0.0, 0.0, 0.5))
    c.data.materials.append(principled_material('Crate_Mat', (0.7, 0.5, 0.2, 1)))

    def add(name, kind, loc=None, rot=None, energy=None):
        o = link(bpy.data.objects.new(name, bpy.data.lights.new(name, kind)), scene)
        if loc:
            o.location = loc
        if rot:
            o.rotation_euler = rot
        if energy:
            o.data.energy = energy
        return o

    if lights in ('sun', 'atlas'):
        add('Sun', 'SUN', rot=(0.7, 0.2, 0.4))
    if lights == 'point':
        add('Point', 'POINT', loc=(2, -2, 3), energy=500)
    if lights in ('spot', 'atlas'):
        add('Spot', 'SPOT', loc=(-2, -2, 4), rot=(0.5, 0.0, 0.0), energy=800)
    if lights in ('points', 'atlas'):
        for i, loc in enumerate(((2, -2, 3), (-3, 1, 2), (1, 3, 2.5))):
            add(f'Point_{i}', 'POINT', loc=loc, energy=400)
    if lights == 'many':
        for i in range(16):
            a = 2.0 * math.pi * i / 16
            add(f'Point_{i:02d}', 'POINT', loc=(4.0 * math.cos(a), 4.0 * math.sin(a), 2.0), energy=200)
    if lights == 'toon':
        # D18: Toon BSDF materials in a project without Goo-node materials:
        # Fuzion must leave them to stock Armory (not supported, defaults)
        add('Sun', 'SUN', rot=(0.7, 0.2, 0.4))
        for spec in TOON_IDENTITY_MATERIALS:
            o = cube(spec['object'], scene, 1.0, spec['loc'])
            o.data.materials.append(toon_material(spec['material'], spec['color'], spec['component'], spec['size'],
                                                  spec['smooth'], spec.get('mix')))
    if lights == 'transparent':
        # C23 (stock defect): Film > Transparent makes Armory treat the world as
        # one colour (_EnvCol), write its irradiance only, and still name a
        # radiance map in the scene; Iron waits for that file for ever
        add('Sun', 'SUN', rot=(0.7, 0.2, 0.4))
        scene.render.film_transparent = True
    if lights == 'groups':
        # Gate 2b, D27: named light groups on lights and BSDF materials, no
        # Goo-specific node. Goo would light Ground_Mat without Key (no shared
        # group) and Crate_Mat with Key but without Key's shadow (its group
        # marked Ignore Shadows); Fuzion leaves BSDF lighting to Armory until
        # Phase 3 M3, so the export must equal stock's and the log warn.
        shader_info_node_type()  # the stand-in group properties on stock Blender (no node is used)
        add('Sun', 'SUN', rot=(0.7, 0.2, 0.4))
        key = add('Key', 'POINT', loc=(2, -2, 3), energy=500)
        key.data.use_shadow = True
        apply_owner_groups(key.data, [IDENTITY_GROUP], False)
        apply_owner_groups(bpy.data.materials['Crate_Mat'], [(IDENTITY_GROUP, True)], True)
        lamp = cube('Lamp', scene, 0.5, (2.5, 1.0, 0.25))
        lamp.data.materials.append(principled_material('Lamp_Mat', (0.9, 0.9, 0.6, 1)))
        apply_owner_groups(bpy.data.materials['Lamp_Mat'], [IDENTITY_GROUP], True)
    if lights == 'ortho':
        # C18: an orthographic camera with a clip range and a lens shift whose
        # stock export is wrong, and both C18 settings on. The project has no
        # Goo-node materials, so Fuzion must still export it as stock does.
        add('Sun', 'SUN', rot=(0.7, 0.2, 0.4))
        cam.data.type = 'ORTHO'
        cam.data.ortho_scale = 14.0
        cam.data.clip_start, cam.data.clip_end = 2.0, 20.0
        cam.data.shift_x, cam.data.shift_y = 0.2, -0.1

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = renderer == 'deferred' and lights == 'ortho'  # ArmPack camera data too
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.rp_renderer = renderer.capitalize()
    if lights == 'atlas':
        rpdat.rp_shadowmap_atlas = True
    apply_probe_option(rpdat)
    if lights == 'transparent':
        REPORT['c23'] = {'scene': 'identity_transparent', 'film_transparent': True, 'workaround': False,
                         'irradiance': bool(rpdat.arm_irradiance), 'radiance': bool(rpdat.arm_radiance)}
    if lights == 'groups':
        REPORT['groups_m3'] = {'scene': scene.name, 'shadows': bool(rpdat.rp_shadows),
                               'expected': {'Ground_Mat': {'unlit': ['Key'], 'unshadowed': []},
                                            'Crate_Mat': {'unlit': [], 'unshadowed': ['Key'] if rpdat.rp_shadows else []}},
                               'no_warning': ['Lamp_Mat']}
    REPORT['identity'] = {'lights': lights, 'renderer': rpdat.rp_renderer,
                          'shadowmap_atlas': getattr(rpdat, 'rp_shadowmap_atlas', None),
                          'light_objects': [o.name for o in scene.objects if o.type == 'LIGHT']}
    if lights == 'ortho':
        camrec = c18_camera_record(scene, cam)
        REPORT['c18'] = {'scene': 'identity_ortho', 'settings': set_c18_settings(wrd, True, True), 'panel_registered': c18_panel_registered(), 'clip': True,
                         'shift': True, 'camera': camrec, 'goo_nodes': False,
                         # no Goo-node materials: both settings declined, stock values
                         'expected_fuzion': c18_expected(camrec, False, False),
                         # C20 (patch 0016) on too: declined in the same way, no flag, no extra context
                         'c20': {'setting': set_c20_setting(wrd, True), 'fill': True, 'layout': None,
                                 'world': None, 'transparent': False, 'expected_flag': False}}


# --------------------------------------------------------------------------
# Phase 3 M1: Shader to RGB scenes (lit-node materials).
# --------------------------------------------------------------------------
S2R_LIGHT_SETS = ('sun', 'point', 'spot', 'lights')
S2R_WORLD = (0.04, 0.05, 0.07)
S2R_SPHERE = {'center': (0.0, 0.0, 0.0), 'radius': 0.6, 'segments': 128, 'rings': 64}
S2R_ALBEDO = {'S2R_Sphere_Mat': (0.8, 0.6, 0.4), 'S2R_Plane_Mat': (0.5, 0.5, 0.5)}
# The closure each lit-node material feeds into Shader to RGB, per light set
# (default: a Diffuse BSDF of S2R_ALBEDO). 'mix': Mix Shader of the Diffuse
# BSDF (input 1) and an Emission (input 2) by fac; 'add': Add Shader of the
# two; 'principled': a Principled BSDF (base colour S2R_ALBEDO).
S2R_SHADERS = {
    'mix': {'S2R_Sphere_Mat': {'shader': 'mix', 'fac': 0.3, 'emission': (0.9, 0.2, 0.1), 'strength': 1.5},
            'S2R_Plane_Mat': {'shader': 'add', 'emission': (0.02, 0.04, 0.08), 'strength': 1.0}},
    'principled': {'S2R_Sphere_Mat': {'shader': 'principled', 'roughness': 0.4, 'metallic': 0.0}},
    # D18: Toon BSDFs (Goo shades them as Diffuse: exact), both components,
    # Size and Smooth away from their defaults
    'toon': {'S2R_Sphere_Mat': {'shader': 'toon', 'component': 'DIFFUSE', 'size': 0.3, 'smooth': 0.15},
             'S2R_Plane_Mat': {'shader': 'toon', 'component': 'GLOSSY', 'size': 0.7, 'smooth': 0.4}},
}
# Every light: kind, colour, energy (W, or W/m^2 for a sun), radius (point/spot)
# or angle (sun, radians), location, rotation (XYZ Euler), spot size and blend.
S2R_LIGHTS = {
    'Sun': {'kind': 'SUN', 'color': (1.0, 0.95, 0.9), 'energy': 2.0, 'angle': 0.00918,
            'rotation': (0.55, 0.0, 0.9)},
    'Point': {'kind': 'POINT', 'color': (1.0, 1.0, 1.0), 'energy': 40.0, 'radius': 0.1,
              'location': (0.7, -0.5, 1.4)},
    'Point2': {'kind': 'POINT', 'color': (0.3, 0.6, 1.0), 'energy': 25.0, 'radius': 0.25,
               'location': (-0.8, 0.6, 0.9), 'soft_falloff': False},
    'Spot': {'kind': 'SPOT', 'color': (1.0, 0.8, 0.6), 'energy': 120.0, 'radius': 0.05,
             'location': (-0.3, -0.9, 1.8), 'rotation': (0.45, 0.0, -0.3),
             'spot_size': 0.9, 'spot_blend': 0.35},
}
# 16 point lights in a ring around the sphere, one hue each (D8: up to 16
# lights at once; D13: Max Lights without the shadow-map atlas). Each one
# lights a patch of the plane and the sphere that the others do not cover,
# so a missing light shows (run_tests checks this on the reference).
S2R_RING = tuple(f'Ring{i:02d}' for i in range(16))
for _i, _name in enumerate(S2R_RING):
    _a = 2.0 * math.pi * _i / len(S2R_RING)
    S2R_LIGHTS[_name] = {'kind': 'POINT', 'color': colorsys.hsv_to_rgb(_i / len(S2R_RING), 0.7, 1.0), 'energy': 6.0,
                         'radius': 0.05, 'location': (0.85 * math.cos(_a), 0.85 * math.sin(_a), 0.3)}
S2R_LIGHTS['CullPoint'] = {'kind': 'POINT', 'color': (1.0, 0.9, 0.8), 'energy': 50.0, 'radius': 0.05,
                           'location': (0.0, 0.25, 1.9)}
# Backface Culling scene (Phase 3 M2, D15): open bowls (the lower half of a
# sphere, open at the top, seen from inside) and closed balls, each with
# Backface Culling off and on, and a ball with a stock Armory material, on
# the lit-node plane, under a shadowed sun and point light. With Backface
# Culling off the camera sees inside a bowl; with it on, through it. Shadows
# are cast by both sides either way (Goo's shadow pass never culls), so an
# open bowl shadows the plane under it. A closed ball looks the same with
# either setting. The stock ball shadows the lit-node plane; its own pixels
# are left out of the comparisons (Armory's shading, unchanged by Fuzion).
# Every object floats 0.15 above the plane: an object touching the plane at one
# point lets light through around the contact in both engines (the shadow bias
# is larger than the gap there), a region too sensitive to compare.
S2R_CULL_ORTHO_SCALE = 4.0
S2R_CULL_OBJECTS = (
    {'name': 'Cull_BowlOff', 'shape': 'bowl', 'center': (-0.95, 0.75, 0.7), 'radius': 0.55,
     'material': 'S2R_BowlOff_Mat', 'albedo': (0.8, 0.6, 0.4), 'backface_culling': False},
    {'name': 'Cull_BowlOn', 'shape': 'bowl', 'center': (0.95, 0.75, 0.7), 'radius': 0.55,
     'material': 'S2R_BowlOn_Mat', 'albedo': (0.4, 0.6, 0.8), 'backface_culling': True},
    {'name': 'Cull_BallOff', 'shape': 'sphere', 'center': (-0.95, -0.85, 0.6), 'radius': 0.45,
     'material': 'S2R_BallOff_Mat', 'albedo': (0.7, 0.7, 0.5), 'backface_culling': False},
    {'name': 'Cull_BallOn', 'shape': 'sphere', 'center': (0.95, -0.85, 0.6), 'radius': 0.45,
     'material': 'S2R_BallOn_Mat', 'albedo': (0.7, 0.7, 0.5), 'backface_culling': True},
    {'name': 'Cull_Stock', 'shape': 'sphere', 'center': (0.0, -0.1, 0.5), 'radius': 0.35,
     'material': 'Cull_Stock_Mat', 'albedo': (0.6, 0.3, 0.3), 'backface_culling': True, 'stock': True},
)
S2R_SET_LIGHTS = {'sun': ('Sun',), 'point': ('Point',), 'spot': ('Spot',),
                  'lights': ('Sun', 'Point', 'Point2', 'Spot'),
                  'shadows': ('Sun', 'Point', 'Point2', 'Spot'), 'atlas': ('Sun', 'Point', 'Point2', 'Spot'),
                  'shadowspot': ('Sun', 'Spot'), 'shadowpoint': ('Point',), 'rig': ('Sun', 'Point'),
                  'mix': ('Sun', 'Point', 'Point2', 'Spot'), 'principled': ('Sun', 'Point'),
                  'many': S2R_RING, 'cull': ('Sun', 'CullPoint'),
                  'toon': ('Sun', 'Point', 'Point2', 'Spot')}
# Shadowed sets (Armory's shadow maps and filtering; "close" to Goo, not exact,
# plan section 7): which light mode and shadow-map layout each one covers.
# Equal shadow conditions for the shadowed sets (docs/phase3/
# REFERENCE_RENDER_SETTINGS.md). Both engines fit an orthographic camera's sun
# shadow to a depth range, which by default spans hundreds of units and gives
# coarse shadow texels (M1's Goo renders, with the default clip end 1000, had
# texels of about 0.54 m):
#   Goo splits -clip_end..+clip_end of the camera into its cascades
#   (eevee_shadows_cascade.cc, linear splits for an orthographic camera); with
#   clip_end 7.0 and four cascades the scene (sphere tops 4.4, ground 5.0
#   from the camera) falls in the last cascade, -3.15..-7.0, with texels of
#   about 4.7 mm at 1024 (about one image pixel);
#   Goo also fades the last cascade out towards its far end (cascade_fade,
#   0.1 by default; lights_lib.glsl sample_cascade_shadow): the fade starts at
#   0.1 * (the previous split) + 0.9 * (-clip_end), which is -6.65 for four
#   cascades and -5.6 for one (where the previous split is +clip_end). With
#   clip_end 5.6 one cascade's fade would start at -4.48 and leave Goo's sun
#   shadow on the ground (at -5.0) only about 55 % dark; Armory has no such
#   fade (std/shadows.glsl blends between cascades only), so the scenes keep
#   every shadow receiver in front of the fade start;
#   one cascade spans the whole -7..+7 range (bounding radius about 7.1), so
#   the single-cascade set uses 4096 texels per cascade (about 3.5 mm) in both
#   engines (Goo's cascade size is pinned from Armory's rp_shadowmap_cascade;
#   Armory gives its spot maps the same size);
#   Armory fits its cascades to the camera's ortho box over the sun's own clip
#   range (LightObject.setCascade), set to 3.0-5.5 around the scene; the
#   camera's clip range does not enter them.
# The camera's clip range is chosen with stock defect C18 in mind: Armory's
# exporter writes an orthographic camera's near and far planes as
# -(end - start) and +(end - start), so 0.1-7.0 becomes -6.9..+6.9, which still
# holds the scene (a 3.0-5.5 range would become -2.5..+2.5 and draw nothing).
# The spot's shadow field of view covers its cone (Armory's default, 0.84 rad,
# is narrower than this spot's 0.9 rad cone; Goo's cube map covers any cone).
S2R_SHADOW_CAMERA_CLIP = (0.1, 7.0)
S2R_SHADOW_CLIP = (3.0, 5.5)
S2R_SPOT_SHADOW_FOV_MARGIN = 1.1
S2R_SHADOW_SETS = {
    'shadows': {'cascades': '4', 'atlas': False},      # CSM sun + clustered point/spot cube and spot maps
    'atlas': {'cascades': '4', 'atlas': True},         # the same through the shadow-map atlas
    'shadowspot': {'cascades': '1', 'atlas': False,    # single-cascade sun + one spot (_SinglePoint, _Spot)
                   'cascade_size': '4096'},
    'shadowpoint': {'cascades': '4', 'atlas': False},  # one point light, cube map (_SinglePoint)
    'cull': {'cascades': '4', 'atlas': False},         # CSM sun + one point cube map (_SinglePoint), D15
}
# Probe states: each moves or changes the lights of the set (plan 6.1: static
# and with the light moved to three positions).
S2R_STATES = {
    'sun': [{'name': 'sun_turned_a', 'objects': {'Sun': {'rot': (0.9, 0.2, -0.5)}}},
            {'name': 'sun_turned_b', 'objects': {'Sun': {'rot': (0.25, -0.35, 2.0)}}},
            {'name': 'sun_recoloured', 'lights': {'Sun': {'color': [0.4, 0.7, 1.0], 'strength_scale': 1.5}}}],
    'point': [{'name': 'point_moved_a', 'objects': {'Point': {'loc': (-0.6, 0.4, 1.0)}}},
              {'name': 'point_moved_b', 'objects': {'Point': {'loc': (0.2, 0.9, 0.7)}}},
              {'name': 'point_moved_c', 'objects': {'Point': {'loc': (0.9, 0.0, 2.2)}}}],
    'spot': [{'name': 'spot_moved_a', 'objects': {'Spot': {'loc': (0.5, -0.4, 1.5)}}},
             {'name': 'spot_turned', 'objects': {'Spot': {'rot': (-0.35, 0.25, 0.0)}}},
             {'name': 'spot_recoloured', 'lights': {'Spot': {'color': [0.5, 1.0, 0.5], 'strength_scale': 0.6}}}],
    'lights': [{'name': 'point_moved', 'objects': {'Point': {'loc': (-0.2, -0.8, 1.1)}}},
               {'name': 'spot_moved', 'objects': {'Spot': {'loc': (0.6, 0.3, 1.6)}}},
               {'name': 'point2_recoloured', 'lights': {'Point2': {'color': [1.0, 0.3, 0.2], 'strength_scale': 2.0}}}],
}


S2R_STATES['shadows'] = S2R_STATES['atlas'] = S2R_STATES['lights']
S2R_STATES['shadowspot'] = S2R_STATES['spot']
S2R_STATES['shadowpoint'] = S2R_STATES['point']
S2R_STATES['mix'] = S2R_STATES['toon'] = S2R_STATES['lights']
S2R_STATES['cull'] = [{'name': 'sun_turned', 'objects': {'Sun': {'rot': (0.7, 0.15, -2.2)}}},
                      {'name': 'point_moved', 'objects': {'CullPoint': {'loc': (-0.3, -0.4, 1.5)}}}]
# The first and the last ring lights change: light data past Armory's old
# limit of 4 reaches the shaders when it changes at run time
S2R_STATES['many'] = [{'name': 'ring_moved', 'objects': {'Ring00': {'loc': (0.2, -0.3, 0.9)}}},
                      {'name': 'ring_recoloured', 'lights': {'Ring15': {'color': [1.0, 1.0, 1.0],
                                                                       'strength_scale': 3.0}}}]
S2R_STATES['principled'] = [
    {'name': 'point_moved_a', 'objects': {'Point': {'loc': (-0.6, 0.4, 1.0)}}},
    {'name': 'point_moved_c', 'objects': {'Point': {'loc': (0.9, 0.0, 2.2)}}},
    {'name': 'sun_turned_a', 'objects': {'Sun': {'rot': (0.9, 0.2, -0.5)}}},
]
# Skinned rig: every state holds AV_Attack at STATE_HOLD's frame (the authored
# state plays AV_Idle, so only held states are compared with Goo Engine)
S2R_STATES['rig'] = [
    {'name': 'pose_held', 'actions': {'AV_Frame': 'hold'}},
    {'name': 'pose_held_point_moved', 'actions': {'AV_Frame': 'hold'}, 'objects': {'Point': {'loc': (-1.2, -1.0, 1.6)}}},
    {'name': 'pose_held_sun_turned', 'actions': {'AV_Frame': 'hold'}, 'objects': {'Sun': {'rot': (0.9, 0.2, -0.5)}}},
]


# --------------------------------------------------------------------------
# Shader Info, gate 2a (Phase 3 M2 part 2 step 2; docs/phase3/
# SHADER_INFO_PLAN.md 6.1): Goo Engine's Shader Info node. Each surface is an
# emission-only lit-node material that shows Shader Info outputs (the usual
# Goo setup: Shader Info -> ... -> Emission), so an output is an image:
#   spheres   Diffuse Shading, Half-lambert factor, Ambient Lighting (its
#             Position and Normal inputs linked), two toon materials (a
#             two-stop constant Color Ramp on Half-lambert factor and on
#             Diffuse Shading's red channel), a Shader to RGB of a Diffuse
#             BSDF times Cast Shadows, and a plain Shader to RGB without
#             Shader Info (the generated-shader control);
#   ground    Cast Shadows left of x = 0, Diffuse Shading right of it.
# Every light is in Goo's default group (gate 2a: light groups are gate 2b,
# Self Shadows gate 2c; both fall back with a warning, D25, checked by the
# export-only phases info_fallback_*). Sets:
#   info        sun, two points and a spot, shadowed (clustered: CSM sun,
#               point cube maps, spot map), the world at Strength 2 (C21: Goo
#               and the lit-node path use colour * strength)
#   infospot    a dim sun and a shadowed spot (_SinglePoint _Spot, one
#               cascade): Cast Shadows is dark outside the cone (Goo's rule:
#               the cone counts as shadow), Diffuse Shading is not
#   infowindow  one point light without shadows and a Custom Distance: Cast
#               Shadows is dark beyond it, Diffuse Shading is not
#   infodim     two dim shadowed points (sum of w about 0.6 < 1): the
#               max(sum w, 1) floor keeps Cast Shadows above 0.39
#   infomany    16 point lights (D13): every light reaches Diffuse Shading
#               and Half-lambert factor
#   inforig     the skinned rig with a Shader Info toon material (Goo only)
#   infoenv     an environment-image world: Ambient Lighting from Armory's
#               harmonics, measured (not gating, plan 7)
# --------------------------------------------------------------------------
INFO_SETS = ('info', 'infospot', 'infowindow', 'infodim', 'infomany', 'inforig', 'infoenv', 'infogroups')
INFO_ORTHO_SCALE = 4.0
INFO_WORLD_STRENGTH = 2.0  # the info set's world: S2R_WORLD / 2 at Strength 2 (C21)
# (name, (x, y), material); spheres of INFO_SPHERE_RADIUS at INFO_SPHERE_Z,
# the plain control smaller, between the rows
INFO_SPHERE_RADIUS, INFO_SPHERE_Z = 0.38, 0.55
INFO_OBJECTS = (
    ('Info_Diffuse', (-1.35, 0.85), 'S2R_InfoDiffuse_Mat'),
    ('Info_HalfLambert', (0.0, 0.85), 'S2R_InfoHalfLambert_Mat'),
    ('Info_Ambient', (1.35, 0.85), 'S2R_InfoAmbient_Mat'),
    ('Info_ToonHL', (-1.35, -0.85), 'S2R_InfoToonHL_Mat'),
    ('Info_ToonDiffuse', (0.0, -0.85), 'S2R_InfoToonDiffuse_Mat'),
    ('Info_Mix', (1.35, -0.85), 'S2R_InfoMix_Mat'),
)
INFO_PLAIN = {'name': 'Info_Plain', 'center': (0.0, 0.0, 0.45), 'radius': 0.25, 'material': 'S2R_InfoPlain_Mat'}
INFO_GROUND = ({'name': 'Info_GroundCast', 'x': (-3.0, 0.0), 'material': 'S2R_InfoCast_Mat'},
               {'name': 'Info_GroundDiffuse', 'x': (0.0, 3.0), 'material': 'S2R_InfoGround_Mat'})
# What each material shows: 'output' (a float shown as grey) * 'scale' as
# the Emission colour; 'times': the Emission strength is another output *
# scale; 'ramp': the output (its red channel for a colour) * the ramp's scale
# through a two-stop constant Color Ramp (exact in both engines); 'linked':
# Geometry Position and Normal linked to the node's inputs; output 'S2R': a
# Shader to RGB of a Diffuse BSDF of 'albedo' (no Shader Info when 'plain').
# A scale of None is 1 / (the number of lights): Half-lambert factor is a sum
# over the lights (Goo), so this shows its mean and the toon threshold of
# 0.65 falls on the spheres whatever the set.
INFO_MATERIALS = {
    # Scales and albedos keep each material's 99.5th percentile below about
    # 0.85 (linear) in every state, so that no comparison runs on clipped white
    'S2R_InfoDiffuse_Mat': {'output': 'Diffuse Shading', 'scale': 0.06},
    'S2R_InfoHalfLambert_Mat': {'output': 'Half-lambert factor', 'scale': None},
    'S2R_InfoAmbient_Mat': {'output': 'Ambient Lighting', 'scale': 8.0, 'linked': True},
    'S2R_InfoToonHL_Mat': {'output': 'Half-lambert factor',
                           'ramp': {'scale': None, 'stops': ((0.0, (0.05, 0.07, 0.15)), (0.65, (0.9, 0.75, 0.5)))}},
    'S2R_InfoToonDiffuse_Mat': {'output': 'Diffuse Shading',
                                'ramp': {'scale': 0.5, 'stops': ((0.0, (0.1, 0.05, 0.12)), (0.4, (0.95, 0.9, 0.7)))}},
    'S2R_InfoMix_Mat': {'output': 'S2R', 'albedo': (0.4, 0.3, 0.2), 'times': 'Cast Shadows', 'scale': 1.0},
    'S2R_InfoPlain_Mat': {'output': 'S2R', 'albedo': (0.18, 0.22, 0.27), 'plain': True},
    'S2R_InfoCast_Mat': {'output': 'Cast Shadows', 'scale': 1.0},
    'S2R_InfoGround_Mat': {'output': 'Diffuse Shading', 'scale': 0.4},
    'S2R_InfoRig_Mat': {'output': 'Half-lambert factor',
                        'ramp': {'scale': None, 'stops': ((0.0, (0.08, 0.06, 0.12)), (0.65, (0.85, 0.7, 0.55)))}},
}
# Per-set changes: material scales and albedos (dim lights need more), the ground
INFO_SET_MATERIALS = {
    'infospot': {'S2R_InfoDiffuse_Mat': {'scale': 1.0}, 'S2R_InfoGround_Mat': {'scale': 0.7},
                 'S2R_InfoToonDiffuse_Mat': {'ramp_scale': 1.0}, 'S2R_InfoPlain_Mat': {'albedo': (0.45, 0.55, 0.65)}},
    'infowindow': {'S2R_InfoDiffuse_Mat': {'scale': 0.3}, 'S2R_InfoGround_Mat': {'scale': 1.2},
                   'S2R_InfoToonDiffuse_Mat': {'ramp_scale': 1.0}},
    'infodim': {'S2R_InfoDiffuse_Mat': {'scale': 6.5}, 'S2R_InfoGround_Mat': {'scale': 15.0},
                'S2R_InfoToonDiffuse_Mat': {'ramp_scale': 12.0}},
    'infomany': {'S2R_InfoGround_Mat': {'scale': 0.15}},
}
INFO_SET_LIGHTS = {'info': ('Sun', 'Point', 'Point2', 'Spot'), 'infospot': ('Sun', 'Spot'),
                   'infowindow': ('Point',), 'infodim': ('DimA', 'DimB'), 'infomany': S2R_RING,
                   'inforig': ('Sun', 'Point'), 'infoenv': ('Sun', 'Point')}
S2R_LIGHTS['DimA'] = {'kind': 'POINT', 'color': (1.0, 0.9, 0.8), 'energy': 3.0, 'radius': 0.5,
                      'location': (0.8, -0.4, 1.6)}
S2R_LIGHTS['DimB'] = {'kind': 'POINT', 'color': (0.7, 0.8, 1.0), 'energy': 3.0, 'radius': 0.5,
                      'location': (-0.6, 0.5, 1.7)}
# Light changes per set (the spot set's sun is dim, so that its w is about
# the spot's and Cast Shadows outside the cone is about 0.5, not 0)
INFO_LIGHT_CHANGES = {'infospot': {'Sun': {'energy': 0.08}},
                      'infowindow': {'Point': {'custom_distance': 2.6}}}
# Shadow-map layouts (S2R_SHADOW_SETS); infowindow, infomany and infoenv have none
S2R_SHADOW_SETS['info'] = dict(S2R_SHADOW_SETS['shadows'])
S2R_SHADOW_SETS['infospot'] = dict(S2R_SHADOW_SETS['shadowspot'])
S2R_SHADOW_SETS['infodim'] = dict(S2R_SHADOW_SETS['shadows'])
S2R_SET_LIGHTS.update(INFO_SET_LIGHTS)
S2R_STATES['info'] = S2R_STATES['lights'] + [{'name': 'sun_turned', 'objects': {'Sun': {'rot': (0.9, 0.2, -0.5)}}}]
S2R_STATES['infospot'] = S2R_STATES['spot']
# The window's edge (2.6 from the light) at different places on the ground,
# the light kept clear of the spheres
S2R_STATES['infowindow'] = [{'name': 'point_moved_a', 'objects': {'Point': {'loc': (-0.6, 0.4, 1.0)}}},
                            {'name': 'point_moved_b', 'objects': {'Point': {'loc': (0.9, 0.0, 2.2)}}},
                            {'name': 'point_recoloured', 'lights': {'Point': {'color': [1.0, 0.5, 0.3],
                                                                             'strength_scale': 0.5}}}]
S2R_STATES['infodim'] = [{'name': 'dim_moved', 'objects': {'DimA': {'loc': (-0.2, -0.7, 1.2)}}},
                         {'name': 'dim_recoloured', 'lights': {'DimB': {'color': [1.0, 0.4, 0.3],
                                                                        'strength_scale': 2.0}}}]
S2R_STATES['infomany'] = S2R_STATES['many']
S2R_STATES['inforig'] = S2R_STATES['rig']
S2R_STATES['infoenv'] = [{'name': 'point_moved', 'objects': {'Point': {'loc': (-0.6, 0.4, 1.0)}}}]
# The 16-light set: one sphere at the origin (as the 'many' scene), its
# material Half-lambert factor / 16, the ground all Diffuse Shading
INFO_MANY = {'ortho_scale': 2.0, 'sphere': {'name': 'Info_ManySphere', 'center': (0.0, 0.0, 0.0), 'radius': 0.6,
                                            'material': 'S2R_InfoHalfLambert_Mat'},
             'ground': ({'name': 'Info_GroundDiffuse', 'x': (-3.0, 3.0), 'material': 'S2R_InfoGround_Mat'},)}


# --------------------------------------------------------------------------
# Shader Info, gate 2b (D26; docs/phase3/SHADER_INFO_PLAN.md 14.4): Goo's
# light groups. The 'infogroups' set has five shadowed lights, each in its
# own groups, and seven columns of group cases (INFO_GROUP_CASES); each
# column has a Diffuse Shading sphere, a Half-lambert factor sphere and a
# Cast Shadows sphere over a Cast Shadows ground strip, all four with the
# case's groups (on the material, or on its Shader Info node with Use Own
# Light Groups). The Sun also carries filler names, so that the tested names
# fall where they test the bit layout: g031 on bit 31 (the sign bit of word
# 0), g040 in word 1, g080 in the high half of word 2, and the default group
# on bit 127 (the sign bit of word 3). GrpLost has no group at all (Use
# Default Group off, no names): it lights no Shader Info output. No material
# here has a BSDF (Goo masks BSDF lighting by groups too: Phase 3 M3, D27).
# Groups are authored by name, as Goo users author them. Goo Engine derives
# its stored bits from the names itself (its light-group script); on stock
# Blender the stand-in properties of shader_info_node_type take the names
# and info_group_stand_in_sync writes the bits a Goo session would, in a
# controlled numbering per phase (INFO_GROUP_NUMBERINGS), so that the
# exports of different numberings can be compared.
# --------------------------------------------------------------------------
INFO_GROUP_FILLERS = tuple(f'g{i:03d}' for i in range(80) if i not in (31, 40))
INFO_GROUP_LIGHTS = {  # light: (named groups, Use Default Group)
    'Sun': (INFO_GROUP_FILLERS, True),
    'GrpPoint': (('g031',), False),
    'GrpPoint2': (('g040',), True),
    'GrpSpot': (('g080',), False),
    'GrpLost': ((), False),
}
S2R_LIGHTS['GrpPoint'] = {'kind': 'POINT', 'color': (1.0, 0.85, 0.7), 'energy': 600.0, 'radius': 0.1,
                          'location': (0.9, -1.4, 3.0)}
S2R_LIGHTS['GrpPoint2'] = {'kind': 'POINT', 'color': (0.3, 0.6, 1.0), 'energy': 120.0, 'radius': 0.2,
                           'location': (-1.0, 1.0, 2.6)}
S2R_LIGHTS['GrpSpot'] = {'kind': 'SPOT', 'color': (1.0, 0.7, 0.9), 'energy': 900.0, 'radius': 0.05,
                         'location': (0.3, -2.4, 3.2), 'rotation': (0.69, 0.0, 0.124),
                         'spot_size': 1.4, 'spot_blend': 0.3}
S2R_LIGHTS['GrpLost'] = {'kind': 'POINT', 'color': (0.3, 1.0, 0.3), 'energy': 150.0, 'radius': 0.1,
                         'location': (-0.4, 2.2, 2.8)}
S2R_SET_LIGHTS['infogroups'] = tuple(INFO_GROUP_LIGHTS)
S2R_SHADOW_SETS['infogroups'] = dict(S2R_SHADOW_SETS['shadows'])
# (case, material groups, the node's own groups or None, Diffuse Shading
# scale). A groups entry: ((name, Ignore Shadows), ...), Use Default Group,
# Ignore Default Group Shadows.
INFO_GROUP_CASES = (
    ('Default', ((), True, False), None, 0.36),
    ('Named', ((('g031', False),), False, False), None, 0.44),
    ('NoDefault', ((('g040', False), ('g080', False)), False, False), None, 0.27),
    ('IgnoreShadow', ((('g031', True), ('g080', False)), True, False), None, 0.15),
    ('IgnoreDefaultShadow', ((('g040', False),), True, True), None, 0.48),
    ('Own', ((('g031', False),), True, False), ((('g080', False), ('g040', True)), False, False), 0.33),
    ('Unknown', ((('Nobody', False), ('g031', False)), False, False), None, 0.36),
)
# What each case's Shader Info node must see, by Goo's rules (written out by
# hand; run_tests checks that the reference derives the same from the
# recorded groups): the lights in its light set, and those of them also in
# its shadow set (the others light Diffuse Shading and Half-lambert factor
# but are left out of Cast Shadows' sums)
INFO_GROUP_EXPECTED = {
    'Default': (('Sun', 'GrpPoint2'), ('Sun', 'GrpPoint2')),
    'Named': (('GrpPoint',), ('GrpPoint',)),
    'NoDefault': (('GrpPoint2', 'GrpSpot'), ('GrpPoint2', 'GrpSpot')),
    'IgnoreShadow': (('Sun', 'GrpPoint', 'GrpPoint2', 'GrpSpot'), ('Sun', 'GrpPoint2', 'GrpSpot')),
    'IgnoreDefaultShadow': (('Sun', 'GrpPoint2'), ('GrpPoint2',)),
    'Own': (('GrpPoint2', 'GrpSpot'), ('GrpSpot',)),
    'Unknown': (('GrpPoint',), ('GrpPoint',)),
}
INFO_GROUP_ORTHO_SCALE = 5.2
INFO_GROUP_RADIUS, INFO_GROUP_Z = 0.26, 0.42
INFO_GROUP_X = tuple(round(-2.1 + 0.7 * k, 6) for k in range(len(INFO_GROUP_CASES)))
INFO_GROUP_ROWS = (('Diffuse', 1.45, 'Diffuse Shading'), ('HL', 0.55, 'Half-lambert factor'),
                   ('Cast', -0.45, 'Cast Shadows'))
INFO_GROUP_EDGES = (-3.0,) + tuple(round(x + 0.35, 6) for x in INFO_GROUP_X[:-1]) + (3.0,)


def info_group_material(case, row):
    return f'S2R_Grp{case}{row}_Mat'


for _case, _mat, _own, _scale in INFO_GROUP_CASES:
    INFO_MATERIALS[info_group_material(_case, 'Diffuse')] = {'output': 'Diffuse Shading', 'scale': _scale}
    INFO_MATERIALS[info_group_material(_case, 'HL')] = {'output': 'Half-lambert factor', 'scale': None}
    INFO_MATERIALS[info_group_material(_case, 'Cast')] = {'output': 'Cast Shadows', 'scale': 0.8}
# Probe states: a light moved and the sun turned (Half-lambert factor and the
# shadows move), then each light recoloured at twice its strength on its own
# (infogroups.contribution: only the columns that share a group with it may
# change; Cast Shadows only where it is also in the shadow set)
INFO_GROUP_SOLO = {'Sun': [0.7, 0.8, 1.0], 'GrpPoint': [0.6, 1.0, 0.8], 'GrpPoint2': [1.0, 0.5, 0.2],
                   'GrpSpot': [0.5, 0.9, 1.0], 'GrpLost': [1.0, 0.2, 0.9]}
# A light in no case's light set (GrpLost) lights no Shader Info output and
# casts no shadow any output counts (Goo rule 1), and nothing else in the
# scene is lit: its solo state must leave the capture as authored (Windows
# gate 2b run 1 failed the default "must change" here, with 0.000 % changed).
# Derived from INFO_GROUP_EXPECTED, so a light some case sees keeps the
# default; 'image' stays in the harness (not sent to the probe).
INFO_GROUP_UNSEEN = tuple(n for n in INFO_GROUP_LIGHTS
                          if not any(n in lit for lit, _ in INFO_GROUP_EXPECTED.values()))


def info_group_solo_state(name, col):
    st = {'name': f'solo_{name.lower()}', 'lights': {name: {'color': col, 'strength_scale': 2.0}}}
    if name in INFO_GROUP_UNSEEN:
        st['image'] = {'expect': 'same_as_authored',
                       'why': f'{name} shares no light group with any Shader Info node, so Goo leaves it out of '
                              'every output; its uniforms still change (uploaded_light_uniforms)'}
    return st


S2R_STATES['infogroups'] = (
    [{'name': 'point_moved', 'objects': {'GrpPoint': {'loc': (-0.6, -1.0, 2.4)}}},
     {'name': 'sun_turned', 'objects': {'Sun': {'rot': (0.9, 0.2, -0.5)}}}]
    + [info_group_solo_state(name, col) for name, col in INFO_GROUP_SOLO.items()])
# Stand-in stored bits (stock Blender only; Goo writes its own): per phase,
# the order the stand-in sync numbers the light names in and the encoding of
# bit i (the Windows runs' Goo build: 1 << (i % 32) in word i // 32; Goo's
# v4.4 release branch: 1 << ((i + 1) % 32)). 'stale' copies the Default
# case's stored bits onto the Named case's material after the sync (the
# stale-bits warning must name it).
INFO_GROUP_NUMBERINGS = {
    'lit_s2r_infogroups_forward': ('reversed', 'windows', False),
    'lit_s2r_infogroups_deferred': ('sorted', 'release', False),
    'info_session_b': ('shuffle:2', 'release', False),
    'info_session_c': ('shuffle:3', 'windows', True),
}
INFO_GROUP_SESSION_PHASES = ('info_session_b', 'info_session_c')


# --------------------------------------------------------------------------
# C18 (SDK patch 0014; decisions D16 and D17, docs/phase3/C18_PROPOSAL.md):
# stock Armory exports an orthographic camera's near and far planes as
# -(end - start) and +(end - start) and centres its view whatever the lens
# shift. Two Fuzion project settings, default off and honoured only in
# projects with Goo-node materials, correct the planes (D16) and the shift
# (D17). Each C18 scene sets them as listed and gives the camera its own lens
# shift, so the four on/off combinations and both shift signs are covered.
# --------------------------------------------------------------------------
C18_SETTINGS = ('fz_correct_ortho_clip', 'fz_correct_ortho_shift')
#
# The four coverage scenes use Armory's 'Clear' background (Render Path >
# Renderer > Background): stock Armory's World background cannot fill an
# orthographic view (C20, run_tests.check_c20, docs/phase3/M2_STATUS.md
# 13.3). Forward then clears to the world's colour every frame; deferred
# shows its light pass's output for an empty G-buffer (black). Goo shows the
# world colour; the pixels where nothing is drawn are checked on their own
# (empty_*), never compared with Goo. 'orthoworld' is 'orthoclip' with the
# World background, to measure C20.
C18_SCENES = {
    'orthoclip': {'clip': True, 'shift': False, 'lens': {'forward': (0.0, 0.0), 'deferred': (0.0, 0.0)},
                  'background': 'Clear'},
    'orthoshift': {'clip': True, 'shift': True, 'lens': {'forward': (0.2, 0.1), 'deferred': (-0.2, -0.1)},
                   'background': 'Clear'},
    'orthoshiftonly': {'clip': False, 'shift': True, 'lens': {'forward': (-0.2, 0.1), 'deferred': (0.2, -0.1)},
                       'background': 'Clear'},
    'orthooff': {'clip': False, 'shift': False, 'lens': {'forward': (0.2, -0.1), 'deferred': (-0.2, 0.1)},
                 'background': 'Clear'},
    'orthoworld': {'clip': True, 'shift': False, 'lens': {'forward': (0.0, 0.0), 'deferred': (0.0, 0.0)},
                   'background': 'World'},
}
# Top-down camera 5 above z = 0 with a 10 x 10 view, clip 2.0-6.0: stock
# Armory's planes are -4.0..+4.0. A panel's depth is 5 - z. Edges sit 0.1 px
# or more from pixel centres for every lens shift used (0.2 px steps).
C18_CAMERA = {'location': (0.0, 0.0, 5.0), 'ortho_scale': 10.0, 'clip': (2.0, 6.0)}
# Horizontal panels (x0, x1, y0, y1), facing the camera, at depths that
# separate the stock and the corrected clip ranges. The ground (lit-node
# Diffuse, lit by the sun and the world) has a hole: through it the pit and
# the stock-material panel show only with the corrected far plane, and the
# far panel never does. The roof and the lamp cover parts of the ground and
# show only with stock's planes.
C18_HOLE = (-3.5, 3.5, -4.5, -1.0)
C18_QUADS = (
    {'name': 'C18_Roof', 'z': 6.0, 'rects': [(-4.5, -1.5, 1.0, 4.5)], 'material': 'S2R_C18_Roof_Mat',
     'emission': (0.8, 0.1, 0.1), 'where': 'behind the camera (depth -1)'},
    {'name': 'C18_Lamp', 'z': 4.0, 'rects': [(1.5, 4.5, 1.0, 4.5)], 'material': 'S2R_C18_Lamp_Mat',
     'emission': (0.1, 0.7, 0.1), 'where': 'nearer than Clip Start (depth 1)'},
    {'name': 'C18_Ground', 'z': 2.0, 'grid': ((-8.0, -3.5, 3.5, 8.0), (-8.0, -4.5, -1.0, 8.0)),
     'material': 'S2R_C18_Ground_Mat', 'albedo': (0.5, 0.5, 0.5), 'where': 'inside both ranges (depth 3)'},
    {'name': 'C18_Pit', 'z': 0.0, 'rects': [(-4.0, 0.5, -5.0, -0.5)], 'material': 'S2R_C18_Pit_Mat',
     'emission': (0.1, 0.2, 0.9), 'where': 'between End - Start and End (depth 5)'},
    {'name': 'C18_Stock', 'z': 0.5, 'rects': [(1.5, 3.0, -3.5, -2.0)], 'material': 'C18_Stock_Mat', 'stock': True,
     'emission': (0.9, 0.9, 0.9), 'where': 'stock Armory material, between End - Start and End (depth 4.5)'},
    {'name': 'C18_Far', 'z': -2.0, 'rects': [(-1.0, 4.0, -5.0, -0.5)], 'material': 'S2R_C18_Far_Mat',
     'emission': (0.9, 0.8, 0.1), 'where': 'beyond Clip End (depth 7)'},
)
C18_SCALE_PROPERTY = 'fz_camera_scale'  # Get Camera Scale's result, stored by a Set Property logic node
# Shadows on surfaces visible with either clip range: the shadowed sphere
# scene (depths 4.4-5.0 from the camera) with clip 0.5-6.0, whose stock
# planes (-5.5..+5.5) still hold it; D16 on and off must draw the same image.
C18_SHADOW_SCENES = {'orthoshadow': True, 'orthoshadowoff': False, 'orthofillshadow': True}
C18_SHADOW_CAMERA_CLIP = (0.5, 6.0)
# C20 (SDK patch 0016) with shadows: 'orthoshadow' (which has Armory's default
# World background) with the C20 setting on, so the World pass is drawn. Its
# ground covers the whole view: in forward the pass, drawn after the meshes,
# fills no pixel; in deferred it is drawn after the light pass and before the
# lit-node materials (fz_forward), which draw over it with their shadows. The
# images must equal orthoshadow's in every light state
# (run_tests.check_c18_shadow_twins).
C20_SHADOW_SCENES = {'orthofillshadow': 'orthoshadow'}
# camera_forward moves the camera 1.25 along its view axis at run time (z 5 to
# 3.75): the ground (depth 1.75) crosses the near plane, the far panel
# (5.75) comes inside the corrected range, and with stock's planes the roof
# and the lamp behind the camera are drawn (C18_PROPOSAL.md 5.3)
C18_CAMERA_FORWARD = (0.0, 0.0, 3.75)
for _name in C18_SCENES:
    S2R_SET_LIGHTS[_name] = ('Sun',)
    S2R_STATES[_name] = [{'name': 'sun_turned', 'objects': {'Sun': {'rot': (0.9, 0.2, -0.5)}}},
                         {'name': 'camera_forward', 'objects': {'Camera': {'loc': C18_CAMERA_FORWARD}}}]
for _name in C18_SHADOW_SCENES:
    S2R_SET_LIGHTS[_name] = S2R_SET_LIGHTS['shadows']
    S2R_SHADOW_SETS[_name] = dict(S2R_SHADOW_SETS['shadows'])
    S2R_STATES[_name] = S2R_STATES['lights']


# --------------------------------------------------------------------------
# C20 (SDK patch 0016; decisions D19 and D20, docs/phase3/C20_PROPOSAL.md):
# stock Armory draws the World background as a sky dome that an orthographic
# camera looking down with a short Clip End barely sees. A Fuzion project
# setting, off by default and honoured only in projects with Goo-node
# materials and the World background, draws it for orthographic scene
# cameras with a full-screen pass at the far plane (fuzion.OrthoWorld). The
# C20 scenes are C18 scenes with the World background:
#   orthofill*      the setting on, for the four C18 combinations of D16 and
#                   D17 (orthofill = orthoclip's settings, and so on)
#   orthoworld*     the setting off: stock C20 as documented
#                   (run_tests.check_c20), for the same four combinations
#   orthofilltransparent  'orthofill' with Film > Transparent
#   orthosky        an open view (nothing in it) of a Nishita Sky Texture
#                   world, the setting on
#   orthoenv, orthoenvoff  an open view of an Environment Texture world
#                   (an HDR image of flat colour cells), the setting on and off
# In the open views the camera moves, turns and is made perspective at run
# time (the probe's 'cameras' state, as Set Camera Type does).
# --------------------------------------------------------------------------
C20_SETTING = 'fz_ortho_world_fill'


def _c20_scene(base, **kw):
    out = dict(C18_SCENES[base], background='World')
    out['lens'] = dict(out['lens'])
    out.update(kw)
    out['edge'] = out.get('layout', 'panels') == 'panels'
    return out


# The panel scenes also have a panel just inside the far plane (depth 0.999 x
# Clip End = 5.994) in the hole of the ground: the full-screen pass, drawn at
# the far plane with a less-or-equal depth test, must not cover it (C20
# proposal 7.4, negative control 5). Its edges, like the C18 panels', sit on
# multiples of 0.2 px.
# A stock Armory material: in deferred projects it is drawn into the G-buffer
# before the World pass, so the pass's depth test meets it there (lit-node
# panels are drawn after the World pass, in fz_forward)
C20_EDGE = {'name': 'C20_Edge', 'z': C18_CAMERA['location'][2] - 0.999 * C18_CAMERA['clip'][1],
            'rects': [(0.75, 1.25, -4.0, -1.5)], 'material': 'C20_Edge_Mat', 'stock': True,
            'emission': (0.8, 0.2, 0.7),
            'where': 'stock Armory material just inside Clip End (depth 0.999 x 6 = 5.994)'}


C18_SCENES['orthoworld']['fill'] = False
C20_SCENES = {
    'orthofill': _c20_scene('orthoclip', fill=True),
    'orthofillshift': _c20_scene('orthoshift', fill=True),
    'orthofillshiftonly': _c20_scene('orthoshiftonly', fill=True),
    'orthofilloff': _c20_scene('orthooff', fill=True),
    'orthoworldshift': _c20_scene('orthoshift', fill=False),
    'orthoworldshiftonly': _c20_scene('orthoshiftonly', fill=False),
    'orthoworldoff': _c20_scene('orthooff', fill=False),
    'orthofilltransparent': _c20_scene('orthoclip', fill=True, transparent=True),
    'orthosky': _c20_scene('orthoclip', fill=True, layout='open', world='sky'),
    'orthoenv': _c20_scene('orthoclip', fill=True, layout='open', world='env'),
    'orthoenvoff': _c20_scene('orthoclip', fill=False, layout='open', world='env'),
    # post-processing: 'orthofill' with Armory's Vignette (compositor); the
    # images must equal orthofill's with the vignette applied (run_tests.check_c20_post)
    'orthofillpost': _c20_scene('orthoclip', fill=True, post='vignette'),
}
C18_SCENES.update(C20_SCENES)
# Vignette strength of 'orthofillpost' (Armory's compositor, _CVignette;
# rounded to 2 decimals when exported, write_data.write_compiledglsl)
C20_VIGNETTE_STRENGTH = 0.7
# orthofill also pans the camera sideways and turns it about its view axis
C20_PAN = (1.5, -1.0, 5.0)
C20_YAW = (0.0, 0.0, math.radians(30.0))


def c20_direction(azimuth_deg, elevation_deg):
    """Unit vector from Armory's equirectangular angles: azimuth theta =
    atan2(-y, x) + 180 degrees (std/math.glsl, envMapEquirect) and elevation
    above the horizon."""
    a = math.radians(azimuth_deg - 180.0)
    e = math.radians(elevation_deg)
    return (math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), math.sin(e))


# Open views: an orthographic camera far from the panels (all of them behind
# it), clip 0.1-20 (the dome: radius 19, centred 3.5 below the camera). The
# directions are centres of cells of the environment image (C20_ENV): 67.5
# degrees down, where stock's dome lies beyond Clip End (C20), and 22.5
# degrees up, where it is drawn. The sky scene looks up in both, where the
# Nishita sky is lit.
C20_OPEN_CAMERA = {'location': (0.0, -40.0, 10.0), 'ortho_scale': 10.0, 'clip': (0.1, 20.0)}
C20_OPEN_DIRECTIONS = {'env': {'authored': (247.5, -67.5), 'turned': (22.5, 22.5)},
                       'sky': {'authored': (247.5, 22.5), 'turned': (22.5, 37.5)}}
C20_OPEN_MOVED = (6.0, -46.0, 14.0)
# The perspective state: Set Camera Type's inputs (field of view in radians,
# near, far). Far 1000 puts the dome (radius 950) around the whole view; 69
# degrees spans several cells of the environment image, so the stock dome's
# per-pixel directions show (a full-screen pass would show one colour).
C20_PERSPECTIVE = {'type': 'perspective', 'fov': 1.2, 'near': 0.1, 'far': 1000.0}
# Environment image: 8 x 4 cells of 32 x 32 pixels, each one linear colour,
# written as Radiance HDR (linear, as Goo reads it; no 8-bit sRGB step)
C20_ENV = {'cells': (8, 4), 'cell_px': 32, 'file': 'c20_env.hdr'}


def c20_env_colour(i, j):
    """Linear colour of cell (column i, row j from the top): distinct per
    cell, inside (0.05, 0.8), on a 1/64 grid that RGBE holds exactly."""
    r = 0.0625 + 0.09375 * i
    g = 0.0625 + 0.1875 * j
    b = 0.0625 + 0.0625 * ((i * 3 + j * 5) % 8)
    return (r, g, b)


def c20_rotation(direction):
    """Euler (XYZ) of a camera looking along `direction`, its up axis kept
    towards +Z."""
    import mathutils
    return tuple(mathutils.Vector(direction).to_track_quat('-Z', 'Y').to_euler('XYZ'))


for _name, _spec in C20_SCENES.items():
    S2R_SET_LIGHTS[_name] = ('Sun',)
    if _spec.get('layout') == 'open':
        dirs = C20_OPEN_DIRECTIONS[_spec['world']]
        turned = c20_rotation(c20_direction(*dirs['turned']))
        # 'image' stays in the harness (not sent to the probe): moving an
        # orthographic camera keeps its viewing direction, so with nothing but
        # the World in view the frame is expected not to change
        S2R_STATES[_name] = [{'name': 'camera_moved', 'objects': {'Camera': {'loc': C20_OPEN_MOVED}},
                              'image': 'same_as_authored'},
                             {'name': 'camera_turned', 'objects': {'Camera': {'rot': turned}}},
                             {'name': 'camera_perspective', 'objects': {'Camera': {'rot': turned}},
                              'cameras': {'Camera': dict(C20_PERSPECTIVE)}}]
    else:
        S2R_STATES[_name] = [dict(s) for s in S2R_STATES['orthoclip']]
        if _name == 'orthofill':
            S2R_STATES[_name] += [{'name': 'camera_pan', 'objects': {'Camera': {'loc': C20_PAN}}},
                                  {'name': 'camera_yaw', 'objects': {'Camera': {'rot': C20_YAW}}}]


def c18_rects(quad):
    """A C18 panel's rectangles; the ground's are the cells of its grid
    without the hole."""
    if 'grid' not in quad:
        return [tuple(r) for r in quad['rects']]
    xs, ys = quad['grid']
    return [(xs[i], xs[i + 1], ys[j], ys[j + 1]) for i in range(len(xs) - 1) for j in range(len(ys) - 1)
            if (xs[i], xs[i + 1], ys[j], ys[j + 1]) != C18_HOLE]


def c18_panel(quad, scene):
    """A panel as one mesh: shared vertices on its grid (no T-junctions),
    faces wound counter-clockwise seen from above (normals +Z)."""
    xs = sorted({x for r in c18_rects(quad) for x in r[:2]})
    ys = sorted({y for r in c18_rects(quad) for y in r[2:]})
    verts = [(x, y, 0.0) for y in ys for x in xs]

    def v(x, y):
        return ys.index(y) * len(xs) + xs.index(x)
    faces = []
    for x0, x1, y0, y1 in c18_rects(quad):
        for i in range(xs.index(x0), xs.index(x1)):
            for j in range(ys.index(y0), ys.index(y1)):
                faces.append((v(xs[i], ys[j]), v(xs[i + 1], ys[j]), v(xs[i + 1], ys[j + 1]), v(xs[i], ys[j + 1])))
    me = bpy.data.meshes.new(quad['name'])
    me.from_pydata(verts, [], faces)
    me.validate()
    me.update()
    o = link(bpy.data.objects.new(quad['name'], me), scene)
    o.location = (0.0, 0.0, quad['z'])
    return o


def emission_material(name, color, strength=1.0):
    """A stock Armory material: Emission -> Material Output."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    emis = nt.nodes.new('ShaderNodeEmission')
    emis.inputs['Color'].default_value = (*color, 1.0)
    emis.inputs['Strength'].default_value = strength
    nt.links.new(emis.outputs['Emission'], nt.nodes.get('Material Output').inputs['Surface'])
    return mat


# --------------------------------------------------------------------------
# D18 (SDK patch 0015): Toon BSDF. Goo Engine shades a Toon BSDF as a Diffuse
# BSDF of its Color and Normal (gpu_shader_material_toon.glsl: Size, Smooth
# and the Diffuse/Glossy component are ignored); Fuzion does the same, only in
# projects with Goo-node materials. The scenes use non-default Size, Smooth
# and both components, so ignoring them is part of what is tested.
# --------------------------------------------------------------------------
TOON_IDENTITY_MATERIALS = (
    # Goo-free project: Toon BSDF straight to the output, and in a Mix Shader
    {'object': 'ToonBox_A', 'loc': (-2.5, 0.0, 0.5), 'material': 'Toon_Diffuse_Mat', 'color': (0.7, 0.3, 0.2),
     'component': 'DIFFUSE', 'size': 0.3, 'smooth': 0.2},
    {'object': 'ToonBox_B', 'loc': (2.5, 0.0, 0.5), 'material': 'Toon_Mix_Mat', 'color': (0.2, 0.4, 0.8),
     'component': 'GLOSSY', 'size': 0.7, 'smooth': 0.1, 'mix': {'fac': 0.4, 'emission': (0.1, 0.1, 0.0),
                                                                'strength': 2.0}},
)
# lit_s2r_toon: a Toon BSDF material on Armory's own path (not lit-node) and
# its Diffuse BSDF twin, out of the camera's view (the parity images show the
# lit-node sphere and plane only): they must draw with the same shader data
# and shaders except the Toon colour's clamp (shader_text.compare_materials)
TOON_DIRECT = {'material': 'Toon_Direct_Mat', 'twin': 'Toon_Twin_Mat', 'color': (0.6, 0.45, 0.3),
               'component': 'DIFFUSE', 'size': 0.3, 'smooth': 0.15,
               'objects': {'Toon_Direct': (-6.0, 0.0, 0.5), 'Toon_Twin': (6.0, 0.0, 0.5)}}


def toon_node(nt, color, component='DIFFUSE', size=0.5, smooth=0.0):
    toon = nt.nodes.new('ShaderNodeBsdfToon')
    toon.component = component
    toon.inputs['Color'].default_value = (*color, 1.0)
    toon.inputs['Size'].default_value = size
    toon.inputs['Smooth'].default_value = smooth
    return toon


def toon_material(name, color, component='DIFFUSE', size=0.5, smooth=0.0, mix=None):
    """A material without Goo nodes: Toon BSDF -> Material Output, or a Mix
    Shader of the Toon BSDF (input 1) and an Emission (input 2) by mix['fac']."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    closure = toon_node(nt, color, component, size, smooth).outputs['BSDF']
    if mix:
        emis = nt.nodes.new('ShaderNodeEmission')
        emis.inputs['Color'].default_value = (*mix['emission'], 1.0)
        emis.inputs['Strength'].default_value = mix['strength']
        comb = nt.nodes.new('ShaderNodeMixShader')
        comb.inputs['Fac'].default_value = mix['fac']
        nt.links.new(closure, comb.inputs[1])
        nt.links.new(emis.outputs['Emission'], comb.inputs[2])
        closure = comb.outputs['Shader']
    nt.links.new(closure, nt.nodes.get('Material Output').inputs['Surface'])
    return mat


def diffuse_material(name, color):
    """Diffuse BSDF (roughness 0, its default) -> Material Output."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
    diff.inputs['Color'].default_value = (*color, 1.0)
    diff.inputs['Roughness'].default_value = 0.0
    nt.links.new(diff.outputs['BSDF'], nt.nodes.get('Material Output').inputs['Surface'])
    return mat


def inspect_toon(build_dir):
    """What Armory did with each Toon BSDF: whether the extension handled it
    (node_meta.is_extension_node, SDK patch 0015), the "not supported"
    warnings, whether Fuzion counts the project as a Goo-node project, and,
    where the scene has them, the Toon/Diffuse twin shaders."""
    import importlib.util
    import arm.material.node_meta as nm
    rec = {'extension_registered': 'BSDF_TOON' in (getattr(nm, 'EXTENSION_NODES', None) or {}),
           'conditional': 'BSDF_TOON' in (getattr(nm, 'EXTENSION_CONDITIONS', None) or {}),
           'nodes': {}, 'materials': [],
           'warnings': [w['text'] for w in REPORT['warnings'] if 'BSDF_TOON' in w['text']],
           'warned_materials': sorted({w['material'] for w in REPORT['warnings']
                                       if 'BSDF_TOON' in w['text'] and w['material']})}
    for m in bpy.data.materials:
        if not (m.users and m.use_nodes and m.node_tree):
            continue
        for n in m.node_tree.nodes:
            if n.type == 'BSDF_TOON':
                rec['nodes'][f'{m.name}/{n.name}'] = (bool(nm.is_extension_node(n))
                                                      if hasattr(nm, 'is_extension_node') else None)
                if m.name not in rec['materials']:
                    rec['materials'].append(m.name)
    rec['project_has_goo_nodes'] = None
    if importlib.util.find_spec('fuzion_armory') is not None:
        from fuzion_armory import litnodes
        rec['project_has_goo_nodes'] = litnodes.project_has_goo_nodes()
    if bpy.data.materials.get(TOON_DIRECT['twin']):
        sdir = os.path.join(build_dir, 'compiled', 'Shaders')
        rec['twins'] = shader_text.compare_materials(sdir, TOON_DIRECT['material'], sdir, TOON_DIRECT['twin'])
    REPORT['toon'] = rec


TOON_CACHE_MATERIAL = 'Toon_Diffuse_Mat'


def toon_cache_check():
    """D18: does Armory's build cache follow a project gaining or losing its
    Goo-node materials? Patch 0015 puts the conditional node types whose
    condition holds into the material signature; without that, an untouched
    Toon material keeps its cached shader. Runs on a copy of the project in
    its own folder (the phase's own export is already recorded), with the
    build cache on and world probes off (they do not touch material shaders).

    Armory clears a material's cache flag only when the material itself
    changes (its depsgraph handler) or the project is cleaned; in a
    background export every flag is already clear before the exporter runs.
    So each export here sets the Toon material's flag at the exporter's
    entry, as an interactive session leaves it for a material nobody edited.

    Steps, all exporting into the same build folder:
      fresh      Goo-free: stock shader, written
      again      nothing changed: shader kept (the cache is in use)
      goo        a Shader to RGB material added: Fuzion's shader, rewritten
      goo_free   that material removed: stock shader, rewritten
      control    patch 0015's signature hook disabled, Shader to RGB added:
                 the stale stock shader is kept (shows the check can fail)
      restored   hook back: Fuzion's shader, rewritten"""
    import arm.exporter as ex
    import arm.material.node_meta as nm
    import arm.utils
    rec = {'material': TOON_CACHE_MATERIAL, 'steps': [],
           'available': 'BSDF_TOON' in (getattr(nm, 'EXTENSION_CONDITIONS', None) or {})
           and hasattr(nm, 'extension_condition_signature')}
    REPORT['toon_cache'] = rec
    if not rec['available']:
        return
    blend = os.path.join(OUT, 'toon_cache', 'toon_cache.blend')
    os.makedirs(os.path.dirname(blend), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=blend)  # the build folder follows the .blend
    wrd = bpy.data.worlds['Arm']
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    rpdat.arm_irradiance = False
    rpdat.arm_radiance = False
    wrd.arm_cache_build = True
    rec['cache_build'] = bool(wrd.arm_cache_build)
    mat = bpy.data.materials[TOON_CACHE_MATERIAL]
    held = {}
    original_export_scene = ex.ArmoryExporter.__dict__['export_scene']

    def export_scene(cls, *a, **k):
        held['flag_cleared_before_exporter'] = not mat.arm_cached
        mat.arm_cached = True
        return original_export_scene.__func__(cls, *a, **k)
    original_hook = nm.extension_condition_signature
    goo = {'obj': None}

    def set_goo(on):
        if on and goo['obj'] is None:
            o = cube('ToonCache_Goo', bpy.context.scene, 1.0, (0.0, 6.0, 0.5))
            o.data.materials.append(shader_to_rgb_material('ToonCache_S2R_Mat', (0.5, 0.5, 0.5)))
            goo['obj'] = o
        elif not on and goo['obj'] is not None:
            m = bpy.data.materials['ToonCache_S2R_Mat']
            me = goo['obj'].data
            bpy.data.objects.remove(goo['obj'])
            bpy.data.meshes.remove(me)
            bpy.data.materials.remove(m)
            goo['obj'] = None

    ex.ArmoryExporter.export_scene = classmethod(export_scene)
    try:
        sentinel = 1_000_000_000 * 10 ** 9  # 2001-09-09: any rewrite moves the time on
        for step_name, eligible, hook in (('fresh', False, True), ('again', False, True), ('goo', True, True),
                                          ('goo_free', False, True), ('control', True, False),
                                          ('restored', True, True)):
            set_goo(eligible)
            nm.extension_condition_signature = original_hook if hook else (lambda material: '')
            shader = os.path.join(arm.utils.get_fp_build(), 'compiled', 'Shaders',
                                  f'{TOON_CACHE_MATERIAL}_mesh.frag.glsl')
            existed = os.path.isfile(shader)
            if existed:
                os.utime(shader, ns=(sentinel, sentinel))
            held.clear()
            armory_export()
            text = open(shader, encoding='utf-8').read() if os.path.isfile(shader) else ''
            line = next((ln.strip() for ln in text.splitlines() if 'basecol =' in ln), None)
            rec['steps'].append({
                'step': step_name, 'project_has_goo_nodes': eligible, 'signature_hook': hook,
                'flag_cleared_before_exporter': held.get('flag_cleared_before_exporter'),
                'signature': mat.signature[-40:], 'signature_suffix': original_hook(mat),
                'basecol': line,
                'shader': ('fuzion' if line and line.startswith('basecol = max(') else
                           'stock' if line == 'basecol = vec3(0.8);' else 'other'),
                'written': (not existed) or os.stat(shader).st_mtime_ns != sentinel})
    finally:
        ex.ArmoryExporter.export_scene = original_export_scene
        nm.extension_condition_signature = original_hook


def set_c18_settings(wrd, clip, shift):
    """Sets the C18 project settings: the registered properties (Fuzion SDK,
    patch 0014's 'register_ui'), or plain custom properties of the same
    names where they are not registered (stock SDK; Armory ignores them)."""
    rec = {}
    for name, on in zip(C18_SETTINGS, (clip, shift)):
        registered = hasattr(bpy.types.World, name)
        if registered:
            setattr(wrd, name, bool(on))
        else:
            wrd[name] = bool(on)
        rec[name] = {'value': bool(on), 'registered': registered}
    return rec


def set_c20_setting(wrd, on):
    """The C20 project setting (patch 0016's 'register_ui'), or a plain
    custom property of the same name where it is not registered (an SDK
    without the patch; Armory ignores it)."""
    registered = hasattr(bpy.types.World, C20_SETTING)
    if registered:
        setattr(wrd, C20_SETTING, bool(on))
    else:
        wrd[C20_SETTING] = bool(on)
    return {C20_SETTING: {'value': bool(on), 'registered': registered}}


def c20_sky_world(scene):
    """C20: a Nishita Sky Texture world (no sun disc, so no sharp feature).
    Armory evaluates its own Nishita model with the scene's sun light as the
    sun; Goo uses the node's own sun angles: the colours are compared with
    Goo for information only (C20_PROPOSAL.md section 4)."""
    world = bpy.data.worlds.new('C20_Sky_World')
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes.get('Background')
    sky = nt.nodes.new('ShaderNodeTexSky')
    sky.sky_type = 'NISHITA'
    sky.sun_disc = False
    sky.sun_elevation = math.radians(20.0)
    sky.sun_rotation = math.radians(60.0)
    nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 1.0
    scene.world = world
    return {'kind': 'sky', 'sky_type': sky.sky_type, 'sun_disc': sky.sun_disc,
            'sun_elevation': sky.sun_elevation, 'sun_rotation': sky.sun_rotation, 'strength': 1.0}


def c20_env_world(scene):
    """C20: an Environment Texture world with an equirectangular HDR image of
    flat colour cells (C20_ENV), written next to the .blend. Each camera
    direction of the open views is a cell centre, so Armory (envMapEquirect)
    and Goo read the same cell: the expected background is that cell's
    colour, exactly."""
    cols, rows = C20_ENV['cells']
    px = C20_ENV['cell_px']
    w, h = cols * px, rows * px
    path = os.path.join(OUT, 'project', C20_ENV['file'])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # H7: written here, not with Image.save(), which stored the cells
    # sRGB-encoded (0.5 as about 0.735) although the image was linear
    rgbe.write_hdr(path, [[c20_env_colour(x // px, y // px) for x in range(w)] for y in range(h)])
    img = bpy.data.images.load(path, check_existing=False)
    img.colorspace_settings.name = 'Linear Rec.709'  # what Blender gives a Radiance HDR file anyway
    loaded = list(img.pixels)  # Blender: bottom row first
    blender_cells = {}
    for i in range(cols):
        for j in range(rows):
            k = ((h - 1 - (j * px + px // 2)) * w + i * px + px // 2) * 4
            blender_cells[f'{i},{j}'] = [float(v) for v in loaded[k:k + 3]]
    world = bpy.data.worlds.new('C20_Env_World')
    world.use_nodes = True
    nt = world.node_tree
    bg = nt.nodes.get('Background')
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = img
    env.interpolation = 'Linear'
    env.projection = 'EQUIRECTANGULAR'
    nt.links.new(env.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 1.0
    scene.world = world
    cells = {f'{i},{j}': list(c20_env_colour(i, j)) for i in range(cols) for j in range(rows)}
    return {'kind': 'env', 'file': C20_ENV['file'], 'size': [w, h], 'cells': [cols, rows], 'cell_px': px,
            'colourspace': img.colorspace_settings.name, 'cell_colours': cells, 'strength': 1.0,
            'writer': 'rgbe.write_hdr', 'blender_cells': blender_cells}


def c20_env_fixture_record(build_dir, winfo):
    """H7: the environment image Krom loads (the compiled copy, else the
    project's file) decoded as stb_image decodes it, cell centre by cell
    centre, against the authored linear colours; and what Blender (Goo)
    read from the project's file. Exact equality is expected: the cells are
    on a 1/64 grid that RGBE holds exactly."""
    name = winfo['file']
    found = []
    for root, _dirs, files in os.walk(build_dir):
        if name in files:
            found.append(os.path.join(root, name))
    found.sort(key=lambda p: (os.sep + 'krom' + os.sep not in p + os.sep, p))
    path = found[0] if found else os.path.join(OUT, 'project', name)
    rec = {'path': os.path.relpath(path, OUT), 'compiled_copy': bool(found), 'cells_checked': 0,
           'krom_mismatch': [], 'blender_mismatch': []}
    try:
        w, h, rows = rgbe.read_hdr(path)
    except (OSError, ValueError) as e:
        rec['error'] = str(e)
        return rec
    cols, nrows = winfo['cells']
    px = winfo['cell_px']
    rec['size'] = [w, h]
    if [w, h] != [cols * px, nrows * px]:
        rec['error'] = f'{w} x {h} pixels, not {cols * px} x {nrows * px}'
        return rec
    for i in range(cols):
        for j in range(nrows):
            want = [float(v) for v in winfo['cell_colours'][f'{i},{j}']]
            # every pixel of the cell, as the sampler may read any of them
            got = {tuple(rows[y][x]) for y in range(j * px, (j + 1) * px) for x in range(i * px, (i + 1) * px)}
            if got != {tuple(want)}:
                rec['krom_mismatch'].append({'cell': [i, j], 'want': want, 'got': sorted(got)[:3]})
            blend = (winfo.get('blender_cells') or {}).get(f'{i},{j}')
            if blend is not None and blend != want:
                rec['blender_mismatch'].append({'cell': [i, j], 'want': want, 'got': blend})
            rec['cells_checked'] += 1
    return rec


def c20_env_cell(direction, cells):
    """(column, row from the top, distance of the sample from the nearest
    cell edge in cells) of Armory's envMapEquirect for `direction`."""
    cols, rows = cells
    x, y, z = direction
    n = math.sqrt(x * x + y * y + z * z)
    phi = math.acos(max(-1.0, min(1.0, z / n)))
    theta = math.atan2(-y, x) + math.pi
    u, v = theta / (2.0 * math.pi) % 1.0, phi / math.pi
    fu, fv = u * cols, v * rows
    margin = min(fu - math.floor(fu), math.ceil(fu) - fu, fv - math.floor(fv), math.ceil(fv) - fv)
    return int(fu) % cols, min(int(fv), rows - 1), margin


def c18_panel_registered():
    # The Fuzion panel under Render Properties > Armory Project (patch 0014 register_ui)
    return hasattr(bpy.types, 'FUZION_PT_ProjectPanel')


def c18_camera_record(scene, cam):
    """What each engine should use for the orthographic camera `cam`, from
    Blender's own matrix (what Goo Engine renders with):
      stock      what stock Armory's extract_ortho exports (C18)
      corrected  clip start and end, and the box from the matrix's column 3
      box_from_shift  the same box from the shift and the scale (square
                 image, Auto sensor fit), a check on the matrix reading"""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    r = scene.render
    proj = cam.calc_matrix_camera(dg, x=r.resolution_x, y=r.resolution_y,
                                  scale_x=r.pixel_aspect_x, scale_y=r.pixel_aspect_y)
    P = [[float(x) for x in row] for row in proj]
    stock = {'ortho': [-(1 + P[3][0]) / P[0][0], (1 - P[3][0]) / P[0][0],
                       -(1 + P[3][1]) / P[1][1], (1 - P[3][1]) / P[1][1]],
             'near_plane': 2 * (1 + P[3][2]) / P[2][2], 'far_plane': 2 * -(1 - P[3][2]) / P[2][2]}
    corrected = {'ortho': [-(1 + P[0][3]) / P[0][0], (1 - P[0][3]) / P[0][0],
                           -(1 + P[1][3]) / P[1][1], (1 - P[1][3]) / P[1][1]],
                 'near_plane': float(cam.data.clip_start), 'far_plane': float(cam.data.clip_end)}
    sc, sx, sy = cam.data.ortho_scale, cam.data.shift_x, cam.data.shift_y
    return {'name': cam.name, 'data': cam.data.name, 'location': list(cam.matrix_world.translation),
            'ortho_scale': sc, 'shift': [sx, sy], 'clip': [cam.data.clip_start, cam.data.clip_end],
            'sensor_fit': cam.data.sensor_fit, 'resolution': [r.resolution_x, r.resolution_y], 'matrix': P,
            'stock': stock, 'corrected': corrected,
            'box_from_shift': box_from_shift(cam.data, r.resolution_x * r.pixel_aspect_x,
                                             r.resolution_y * r.pixel_aspect_y)}


def box_from_shift(cam_data, w, h):
    """An orthographic camera's view box from Blender's rules: the scale
    spans the wider side (Auto sensor fit) or the fitted one, and both shifts
    are fractions of the scale."""
    sc, sx, sy = cam_data.ortho_scale, cam_data.shift_x, cam_data.shift_y
    fit = cam_data.sensor_fit
    horizontal = fit == 'HORIZONTAL' or (fit == 'AUTO' and w >= h)
    hw, hh = (sc / 2, sc / 2 * h / w) if horizontal else (sc / 2 * w / h, sc / 2)
    return [-hw + sx * sc, hw + sx * sc, -hh + sy * sc, hh + sy * sc]


def c18_expected(camrec, clip, shift):
    """The camera the Fuzion SDK should export: stock, with the planes (D16)
    and the box (D17) corrected where the setting is on (these scenes have
    Goo-node materials)."""
    out = {k: (list(v) if isinstance(v, list) else v) for k, v in camrec['stock'].items()}
    if clip:
        out['near_plane'], out['far_plane'] = camrec['corrected']['near_plane'], camrec['corrected']['far_plane']
    if shift:
        out['ortho'] = list(camrec['corrected']['ortho'])
    return out


def add_camera_scale_tree(cam):
    """On Init -> Set Property C18_SCALE_PROPERTY of the camera to Get Camera
    Scale(camera): the probe records what the stock logic node returns at run
    time (D17 changes it with a lens shift: 2 x the box's right edge)."""
    tree = bpy.data.node_groups.new('C18_CameraScale', 'ArmLogicTreeType')
    n = tree.nodes
    on_init = n.new('LNOnInitNode')
    get = n.new('LNGetCameraScaleNode')
    get.inputs['Camera'].default_value_raw = cam
    setp = n.new('LNSetPropertyNode')
    setp.inputs['Object'].default_value_raw = cam
    setp.inputs['Property'].default_value_raw = C18_SCALE_PROPERTY
    tree.links.new(on_init.outputs[0], setp.inputs[0])
    tree.links.new(get.outputs[0], setp.inputs['Value'])
    tree.use_fake_user = True
    t = cam.arm_traitlist.add()
    t.type_prop = 'Logic Nodes'
    t.node_tree_prop = tree
    return tree


def is_s2r_phase(phase=None):
    return (phase or ARGS.phase).startswith('lit_s2r_')


def phase_has_states(phase=None):
    phase = phase or ARGS.phase
    return phase == 'lit_states' or is_s2r_phase(phase)


def uv_sphere(name, scene, radius, segments, rings, loc=(0.0, 0.0, 0.0)):
    """A smooth UV sphere built from explicit vertex and face lists. Blender's
    bmesh.ops.create_uvsphere gives the same vertices but a different face
    order on every run, so its export would differ from run to run and the
    stock-vs-Fuzion byte comparison could not hold."""
    import math
    verts = [(0.0, 0.0, radius)]
    for i in range(1, rings):
        theta = math.pi * i / rings
        z, r = radius * math.cos(theta), radius * math.sin(theta)
        for j in range(segments):
            phi = 2.0 * math.pi * j / segments
            verts.append((r * math.cos(phi), r * math.sin(phi), z))
    verts.append((0.0, 0.0, -radius))
    bottom = len(verts) - 1

    def ring(i, j):  # vertex j of ring i (1 .. rings - 1)
        return 1 + (i - 1) * segments + j % segments
    faces = [(0, ring(1, j), ring(1, j + 1)) for j in range(segments)]
    for i in range(1, rings - 1):
        faces += [(ring(i, j), ring(i + 1, j), ring(i + 1, j + 1), ring(i, j + 1)) for j in range(segments)]
    faces += [(ring(rings - 1, j + 1), ring(rings - 1, j), bottom) for j in range(segments)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for p in me.polygons:
        p.use_smooth = True
    me.validate()
    me.update()
    o = link(bpy.data.objects.new(name, me), scene)
    o.location = loc
    return o


def uv_bowl(name, scene, radius, segments, rings, loc=(0.0, 0.0, 0.0)):
    """The lower half of uv_sphere (rings even), open at the top: an open
    mesh, normals outward, so its inside is made of back faces."""
    import math
    half = rings // 2
    verts = []
    for i in range(half, rings):
        theta = math.pi * i / rings
        z, r = radius * math.cos(theta), radius * math.sin(theta)
        for j in range(segments):
            phi = 2.0 * math.pi * j / segments
            verts.append((r * math.cos(phi), r * math.sin(phi), z))
    verts.append((0.0, 0.0, -radius))
    bottom = len(verts) - 1

    def ring(i, j):  # vertex j of ring i (half .. rings - 1)
        return (i - half) * segments + j % segments
    faces = []
    for i in range(half, rings - 1):
        faces += [(ring(i, j), ring(i + 1, j), ring(i + 1, j + 1), ring(i, j + 1)) for j in range(segments)]
    faces += [(ring(rings - 1, j + 1), ring(rings - 1, j), bottom) for j in range(segments)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for p in me.polygons:
        p.use_smooth = True
    me.validate()
    me.update()
    o = link(bpy.data.objects.new(name, me), scene)
    o.location = loc
    return o


def shader_to_rgb_material(name, albedo, spec=None):
    """<closure> -> Shader to RGB -> Emission (strength 1) -> output: the
    Shader to RGB colour is what the camera sees. The closure is a Diffuse
    BSDF (roughness 0) of the albedo, or what spec (S2R_SHADERS) asks for
    (a Toon BSDF of the albedo: the same radiance in Goo Engine, D18)."""
    spec = spec or {'shader': 'diffuse'}
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    out = nt.nodes.get('Material Output')
    s2r = nt.nodes.new('ShaderNodeShaderToRGB')
    if spec['shader'] == 'emission':  # Emission alone (C18 panels): Shader to RGB gives its colour
        emis_in = nt.nodes.new('ShaderNodeEmission')
        emis_in.inputs['Color'].default_value = (*spec['emission'], 1.0)
        emis_in.inputs['Strength'].default_value = spec.get('strength', 1.0)
        closure = emis_in.outputs['Emission']
    elif spec['shader'] == 'toon':  # D18: shaded as a Diffuse BSDF of the albedo
        closure = toon_node(nt, albedo, spec['component'], spec['size'], spec['smooth']).outputs['BSDF']
    elif spec['shader'] == 'principled':
        bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
        bsdf.inputs['Base Color'].default_value = (*albedo, 1.0)
        bsdf.inputs['Roughness'].default_value = spec['roughness']
        bsdf.inputs['Metallic'].default_value = spec['metallic']
        closure = bsdf.outputs['BSDF']
    else:
        diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
        diff.inputs['Color'].default_value = (*albedo, 1.0)
        diff.inputs['Roughness'].default_value = 0.0
        closure = diff.outputs['BSDF']
        if spec['shader'] in ('mix', 'add'):
            emis_in = nt.nodes.new('ShaderNodeEmission')
            emis_in.inputs['Color'].default_value = (*spec['emission'], 1.0)
            emis_in.inputs['Strength'].default_value = spec['strength']
            if spec['shader'] == 'mix':
                comb = nt.nodes.new('ShaderNodeMixShader')
                comb.inputs['Fac'].default_value = spec['fac']
                nt.links.new(closure, comb.inputs[1])
                nt.links.new(emis_in.outputs['Emission'], comb.inputs[2])
            else:
                comb = nt.nodes.new('ShaderNodeAddShader')
                nt.links.new(closure, comb.inputs[0])
                nt.links.new(emis_in.outputs['Emission'], comb.inputs[1])
            closure = comb.outputs['Shader']
    emis = nt.nodes.new('ShaderNodeEmission')
    emis.inputs['Strength'].default_value = 1.0
    nt.links.new(closure, s2r.inputs['Shader'])
    nt.links.new(s2r.outputs['Color'], emis.inputs['Color'])
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    return mat


def s2r_material_record(albedo, spec=None):
    """What the analytic reference needs of a lit-node material: radiance =
    diffuse_albedo * (light + world) + emission, or None when there is no
    exact reference (a Principled BSDF: specular, D10)."""
    spec = spec or {'shader': 'diffuse'}
    if spec['shader'] == 'principled':
        return {'shader': 'principled', 'exact': False, 'albedo': list(albedo), 'roughness': spec['roughness'],
                'metallic': spec['metallic']}
    if spec['shader'] == 'emission':
        return {'shader': 'emission', 'exact': True, 'diffuse_albedo': [0.0, 0.0, 0.0],
                'emission': [c * spec.get('strength', 1.0) for c in spec['emission']]}
    emission = [0.0, 0.0, 0.0]
    weight = 1.0
    if spec['shader'] in ('mix', 'add'):
        e = [c * spec['strength'] for c in spec['emission']]
        if spec['shader'] == 'mix':  # fac weighs input 2 (the Emission)
            weight = 1.0 - spec['fac']
            e = [c * spec['fac'] for c in e]
        emission = e
    return {'shader': spec['shader'], 'exact': True, 'diffuse_albedo': [c * weight for c in albedo],
            'emission': emission}


SHADER_INFO_IDNAMES = ('ShaderNodeShaderInfo', 'FuzionTestShaderInfo')


def shader_info_node_type():
    """(bl_idname, kind) of the Shader Info node: Goo Engine's when the build
    has it. On stock Blender (the local suite) a Python stand-in with its
    sockets, and stand-ins for Goo's light-group properties (the named
    groups of goo_engine_light_groups.py and the bits Goo derives from them)
    on materials, lights and the node and for the material's Shadow ID
    option, so the exporter path runs as for Twirl (twirl_node_type). The
    stand-in is routed to the Fuzion parser and counted as a lit node."""
    if hasattr(bpy.types, 'ShaderNodeShaderInfo'):
        return 'ShaderNodeShaderInfo', 'goo_engine_node'
    if not hasattr(bpy.types, 'FuzionTestShaderInfo'):
        group = type('FuzionTestLightGroup', (bpy.types.PropertyGroup,),
                     {'__annotations__': {'ignore_shadow': bpy.props.BoolProperty(default=False)}})
        bpy.utils.register_class(group)
        groups = type('FuzionTestLightGroups', (bpy.types.PropertyGroup,), {'__annotations__': {
            'groups': bpy.props.CollectionProperty(type=group),
            'use_default': bpy.props.BoolProperty(default=True),
            'ignore_default_shadow': bpy.props.BoolProperty(default=False)}})
        bpy.utils.register_class(groups)
        # The bits as the Goo Engine 4.4.3 build of the Windows runs stores the
        # default group (bit 31 of the last integer, signed), not Goo's DNA
        # default (0, 0, 0, 1): the exporter must judge membership by the named
        # groups, not by one encoding (M2_STATUS.md 16.9)
        bits = dict(size=4, default=INFO_DEFAULT_BITS)
        for owner, names in ((bpy.types.Light, ('light_group_bits',)),
                             (bpy.types.Material, ('light_group_bits', 'light_group_shadow_bits'))):
            if 'light_groups' not in owner.bl_rna.properties:
                owner.light_groups = bpy.props.PointerProperty(type=groups)
            for n in names:
                if n not in owner.bl_rna.properties:
                    setattr(owner, n, bpy.props.IntVectorProperty(**bits))
        if 'check_shadow_id' not in bpy.types.Material.bl_rna.properties:
            bpy.types.Material.check_shadow_id = bpy.props.BoolProperty(default=False)

        def init(self, context):
            self.inputs.new('NodeSocketVector', 'WorldPosition')
            self.inputs.new('NodeSocketVector', 'Normal')
            self.outputs.new('NodeSocketColor', 'Diffuse Shading')
            self.outputs.new('NodeSocketFloat', 'Cast Shadows')
            self.outputs.new('NodeSocketFloat', 'Self Shadows')
            self.outputs.new('NodeSocketColor', 'Ambient Lighting')
            self.outputs.new('NodeSocketFloat', 'Half-lambert factor')
        cls = type('FuzionTestShaderInfo', (bpy.types.Node,), {
            'bl_idname': 'FuzionTestShaderInfo', 'bl_label': 'Shader Info (Fuzion test stand-in)',
            'poll': classmethod(lambda cls, ntree: ntree.bl_idname == 'ShaderNodeTree'), 'init': init,
            '__annotations__': {'use_own_light_groups': bpy.props.BoolProperty(default=False),
                                'light_groups': bpy.props.PointerProperty(type=groups),
                                'light_group_bits': bpy.props.IntVectorProperty(**bits),
                                'light_group_shadow_bits': bpy.props.IntVectorProperty(**bits)}})
        bpy.utils.register_class(cls)
    import arm.material.node_meta as nm
    ext = getattr(nm, 'EXTENSION_NODES', None)
    if ext is not None and 'SHADERINFO' in ext:
        ext['FuzionTestShaderInfo'] = ext['SHADERINFO']  # route the stand-in to the real parser
        import fuzion_armory.litnodes as litnodes  # and count it as a lit node, as SHADERINFO is
        litnodes.LIT_NODE_TYPES = frozenset(litnodes.LIT_NODE_TYPES | {'FuzionTestShaderInfo'})
    return 'FuzionTestShaderInfo', 'python_stand_in'


# --------------------------------------------------------------------------
# Light groups (gate 2b): authoring, the stand-in sync, the record
# --------------------------------------------------------------------------
def apply_owner_groups(owner, names, use_default, ignore_default=False):
    """Goo's light-group properties (or the stand-in's) on a light, material
    or Shader Info node: named groups ([name] or [(name, Ignore Shadows)]),
    Use Default Group, Ignore Default Group Shadows."""
    lg = owner.light_groups
    for item in names:
        name, ignore = item if isinstance(item, tuple) else (item, False)
        g = lg.groups.add()
        g.name = name
        if ignore:
            g.ignore_shadow = True
    lg.use_default = use_default
    if ignore_default:
        lg.ignore_default_shadow = True


def owner_group_record(owner):
    lg = owner.light_groups
    return {'groups': [[str(g.name), bool(getattr(g, 'ignore_shadow', False))] for g in lg.groups],
            'use_default': bool(lg.use_default), 'ignore_default_shadow': bool(getattr(lg, 'ignore_default_shadow', False))}


def info_group_owners():
    """(label, owner) of every material and every Shader Info node with Use
    Own Light Groups on (Goo's group owners besides lights), by name."""
    out = []
    for mat in sorted(bpy.data.materials, key=lambda m: m.name):
        out.append((f'material "{mat.name}"', mat))
        for node in sorted(mat.node_tree.nodes if mat.node_tree else (), key=lambda n: n.name):
            if node.bl_idname in SHADER_INFO_IDNAMES and getattr(node, 'use_own_light_groups', False):
                out.append((f'Shader Info node "{node.name}" of material "{mat.name}"', node))
    return out


def _signed32(v):
    v &= 0xFFFFFFFF
    return v - (1 << 32) if v & 0x80000000 else v


def info_group_stand_in_sync(order, encoding):
    """Stock Blender only (the stand-in properties): writes the stored bits a
    Goo session writes, by Goo's rules re-derived for the tests (SHADER_INFO_
    PLAN.md 1.4; not Goo's code): every name on any light numbered in
    `order` ('sorted', 'reversed' or 'shuffle:<seed>', standing in for the
    session's Python set order), index i -> bit i (index 127 shares the
    default bit, later ones none), the default group bit 127, bit i encoded
    as 1 << (i % 32) ('windows') or 1 << ((i + 1) % 32) ('release') in word
    i // 32; on materials and nodes also the shadow bits."""
    import random
    names = sorted({str(g.name) for light in bpy.data.lights for g in light.light_groups.groups})
    if order == 'reversed':
        names = names[::-1]
    elif order.startswith('shuffle:'):
        random.Random(int(order.split(':', 1)[1])).shuffle(names)
    index = {n: i for i, n in enumerate(names)}

    def setbit(words, i):
        if i // 32 > 3:
            return
        words[i // 32] = _signed32(words[i // 32] | (1 << (((i + 1) if encoding == 'release' else i) % 32)))

    def bits(owner, shadow):
        words = [0, 0, 0, 0]
        lg = owner.light_groups
        for g in lg.groups:
            i = index.get(str(g.name))
            if i is not None and not (shadow and getattr(g, 'ignore_shadow', False)):
                setbit(words, i)
        if lg.use_default and not (shadow and getattr(lg, 'ignore_default_shadow', False)):
            setbit(words, 127)
        return words
    for light in bpy.data.lights:
        light.light_group_bits = bits(light, False)
    for _label, owner in info_group_owners():
        owner.light_group_bits = bits(owner, False)
        owner.light_group_shadow_bits = bits(owner, True)
    return {'order': order, 'encoding': encoding, 'numbering': index}


def info_group_stored():
    """The stored bits of every light and group owner, as signed integers."""
    out = {'lights': {}, 'owners': {}}
    for o in sorted((o for o in bpy.data.objects if o.type == 'LIGHT'), key=lambda o: o.name):
        if 'light_group_bits' in o.data.bl_rna.properties:
            out['lights'][o.name] = [_signed32(int(v)) for v in o.data.light_group_bits]
    for label, owner in info_group_owners():
        if 'light_group_bits' in owner.bl_rna.properties:
            out['owners'][label] = [[_signed32(int(v)) for v in owner.light_group_bits],
                                    [_signed32(int(v)) for v in owner.light_group_shadow_bits]]
    return out


def info_group_properties():
    """Every light-group property (names, flags, stored bits) of the file:
    what an export must leave as it found it (D26 requirement 6)."""
    rec = {'lights': {}, 'owners': {}}
    for light in sorted(bpy.data.lights, key=lambda d: d.name):
        if getattr(light, 'light_groups', None) is not None:
            rec['lights'][light.name] = owner_group_record(light)
    for label, owner in info_group_owners():
        if getattr(owner, 'light_groups', None) is not None:
            r = owner_group_record(owner)
            r['use_own'] = bool(getattr(owner, 'use_own_light_groups', False))
            rec['owners'][label] = r
    rec['stored'] = info_group_stored()
    return rec


GROUP_SCENE = [False]  # a light-group scene: main() snapshots the properties and the .blend around the export


def file_sha256(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def info_spec(name, lights):
    """INFO_MATERIALS[name] with the set's changes (INFO_SET_MATERIALS) and
    the 1 / (number of lights) scales filled in."""
    spec = json.loads(json.dumps(INFO_MATERIALS[name]))
    change = (INFO_SET_MATERIALS.get(lights) or {}).get(name) or {}
    n = max(1, len(S2R_SET_LIGHTS[lights]))
    if 'scale' in change:
        spec['scale'] = change['scale']
    if 'albedo' in change:
        spec['albedo'] = list(change['albedo'])
    if 'ramp' in spec:
        if 'ramp_scale' in change:
            spec['ramp']['scale'] = change['ramp_scale']
        if spec['ramp']['scale'] is None:
            spec['ramp']['scale'] = 1.0 / n
    elif spec.get('scale', 1.0) is None:
        spec['scale'] = 1.0 / n
    return spec


def _math(nt, op, a, b):
    m = nt.nodes.new('ShaderNodeMath')
    m.operation = op
    m.inputs[1].default_value = b
    nt.links.new(a, m.inputs[0])
    return m.outputs[0]


def shader_info_material(name, spec, idname):
    """Shader Info -> (Math, Separate Color, Color Ramp) -> Emission ->
    output, or a Shader to RGB of a Diffuse BSDF (INFO_MATERIALS)."""
    if spec.get('plain'):
        return shader_to_rgb_material(name, spec['albedo'])
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    out = nt.nodes.get('Material Output')
    info = nt.nodes.new(idname)
    info.name = 'Shader Info'
    if spec.get('linked'):
        geo = nt.nodes.new('ShaderNodeNewGeometry')
        nt.links.new(geo.outputs['Position'], info.inputs['WorldPosition'])
        nt.links.new(geo.outputs['Normal'], info.inputs['Normal'])
    emis = nt.nodes.new('ShaderNodeEmission')
    if spec['output'] == 'S2R':
        diff = nt.nodes.new('ShaderNodeBsdfDiffuse')
        diff.inputs['Color'].default_value = (*spec['albedo'], 1.0)
        diff.inputs['Roughness'].default_value = 0.0
        s2r = nt.nodes.new('ShaderNodeShaderToRGB')
        nt.links.new(diff.outputs['BSDF'], s2r.inputs['Shader'])
        nt.links.new(s2r.outputs['Color'], emis.inputs['Color'])
        nt.links.new(_math(nt, 'MULTIPLY', info.outputs[spec['times']], spec['scale']), emis.inputs['Strength'])
    elif 'ramp' in spec:
        value = info.outputs[spec['output']]
        if value.type == 'RGBA':  # a colour output: its red channel (exact in both engines)
            sep = nt.nodes.new('ShaderNodeSeparateColor')
            nt.links.new(value, sep.inputs['Color'])
            value = sep.outputs['Red']
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.interpolation = 'CONSTANT'
        stops = spec['ramp']['stops']
        els = ramp.color_ramp.elements
        for el, (pos, col) in zip(els, stops):
            el.position = pos
            el.color = (*col, 1.0)
        nt.links.new(_math(nt, 'MULTIPLY', value, spec['ramp']['scale']), ramp.inputs['Fac'])
        nt.links.new(ramp.outputs['Color'], emis.inputs['Color'])
        emis.inputs['Strength'].default_value = 1.0
    else:
        nt.links.new(info.outputs[spec['output']], emis.inputs['Color'])
        emis.inputs['Strength'].default_value = spec['scale']
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    return mat


def info_material_record(spec):
    """What references.lit_info needs of a Shader Info scene material."""
    loop = {'Diffuse Shading', 'Cast Shadows', 'Half-lambert factor'}  # fz_shader_info's outputs
    rec = {'output': spec['output'], 'scale': spec.get('scale', 1.0), 'times': spec.get('times'),
           'linked': bool(spec.get('linked')), 'plain': bool(spec.get('plain')),
           'shader_info_nodes': 0 if spec.get('plain') else 1,
           # light loops the generated shader must call: one per node using a
           # loop output (Ambient Lighting alone needs none)
           'loops': int(not spec.get('plain') and bool({spec['output'], spec.get('times')} & loop))}
    if 'albedo' in spec:
        rec['albedo'] = list(spec['albedo'])
    if 'ramp' in spec:
        rec['ramp'] = {'scale': spec['ramp']['scale'], 'channel': 'R' if spec['output'] == 'Diffuse Shading' else None,
                       'stops': [[p, list(col)] for p, col in spec['ramp']['stops']]}
    return rec


def uniform_world(scene, color, strength=1.0):
    world = bpy.data.worlds.new('S2R_World')
    world.use_nodes = True
    bg = world.node_tree.nodes.get('Background')
    bg.inputs['Color'].default_value = (*color, 1.0)
    bg.inputs['Strength'].default_value = strength
    scene.world = world
    return world


def light_record(o):
    """A light as the analytic reference needs it, from the Blender object."""
    m = o.matrix_world
    d = o.data
    rec = {'name': o.name, 'kind': d.type, 'color': list(d.color), 'energy': d.energy,
           'diffuse_factor': d.diffuse_factor, 'specular_factor': d.specular_factor,
           'position': list(m.translation),
           'forward': list(-(m.to_3x3().col[2]).normalized()),
           'right': list(m.to_3x3().col[0].normalized()), 'up': list(m.to_3x3().col[1].normalized()),
           'scale': list(o.scale),
           # Shadow settings Goo's legacy EEVEE uses (shadow_buffer_bias exists
           # in Goo, not in stock Blender 4.2+: its DNA default is 1.0)
           'shadow': bool(d.use_shadow),
           'shadow_bias': float(getattr(d, 'shadow_buffer_bias', 1.0)),
           'shadow_bias_property': hasattr(d, 'shadow_buffer_bias'),
           'clip_start': float(getattr(d, 'shadow_buffer_clip_start', 0.05))}
    if d.type == 'SUN':
        rec['sun_angle'] = d.angle
        rec['direction'] = rec['forward']
    else:
        rec['radius'] = d.shadow_soft_size
        rec['soft_falloff'] = bool(getattr(d, 'use_soft_falloff', True))
        if getattr(d, 'use_custom_distance', False):
            rec['custom_distance'] = d.cutoff_distance
    if d.type == 'SPOT':
        rec['spot_size'] = d.spot_size
        rec['spot_blend'] = d.spot_blend
    return rec


def set_parity_render_path(rpdat, renderer):
    """Render-path settings of the parity scenes: no anti-aliasing and no
    screen-space effects (which Goo's reference render has off too, plan 6.3),
    Standard (sRGB) output, and no shadows in the exact scenes."""
    rpdat.rp_renderer = renderer
    tonemap = set_tonemap_standard(rpdat)
    for prop, value in (('rp_antialiasing', 'Off'), ('rp_ssgi', 'Off'), ('rp_ssr', False), ('rp_bloom', False),
                        ('rp_motionblur', 'Off'), ('rp_volumetriclight', False), ('rp_shadows', False)):
        if hasattr(rpdat, prop):
            setattr(rpdat, prop, value)
    return tonemap


def info_ground(lights):
    """The ground strips of a Shader Info set: {name, x, material}."""
    if lights == 'infomany':
        return INFO_MANY['ground']
    if lights == 'infogroups':
        return tuple({'name': f'Grp_{case}_Ground', 'x': (INFO_GROUP_EDGES[k], INFO_GROUP_EDGES[k + 1]),
                      'material': info_group_material(case, 'Cast')}
                     for k, (case, _m, _o, _s) in enumerate(INFO_GROUP_CASES))
    return INFO_GROUND


def build_info_groups(objs, kind):
    """The infogroups set's groups (INFO_GROUP_LIGHTS, INFO_GROUP_CASES) on
    its lights, materials and Shader Info nodes, the stand-in's stored bits
    (stock Blender), and the record the reference and the checks use: what
    the scene holds, read back from Blender."""
    for o in objs:
        names, use_default = INFO_GROUP_LIGHTS[o.name]
        apply_owner_groups(o.data, names, use_default)
    for case, (mnames, mdef, mign), own, _scale in INFO_GROUP_CASES:
        for row, _y, _output in INFO_GROUP_ROWS:
            mat = bpy.data.materials[info_group_material(case, row)]
            apply_owner_groups(mat, mnames, mdef, mign)
            if own is not None:
                node = mat.node_tree.nodes['Shader Info']
                node.use_own_light_groups = True
                apply_owner_groups(node, own[0], own[1], own[2])
    sync = None
    if kind == 'python_stand_in':
        order, encoding, stale = INFO_GROUP_NUMBERINGS.get(ARGS.phase, ('sorted', 'windows', False))
        sync = info_group_stand_in_sync(order, encoding)
        if stale:  # stale stored bits: the Default case's, on one material of the Named case
            src = bpy.data.materials[info_group_material('Default', 'Diffuse')]
            dst = bpy.data.materials[info_group_material('Named', 'Diffuse')]
            dst.light_group_bits = list(src.light_group_bits)
            dst.light_group_shadow_bits = list(src.light_group_shadow_bits)
            sync['stale'] = {'material': dst.name, 'copied_from': src.name}
    else:
        bpy.context.view_layer.update()  # Goo's own handlers sync the stored bits
    GROUP_SCENE[0] = True
    rec = {'lights': {o.name: {'names': [str(g.name) for g in o.data.light_groups.groups],
                               'use_default': bool(o.data.light_groups.use_default)} for o in objs},
           'materials': {}, 'expected': {c: [list(a), list(b)] for c, (a, b) in INFO_GROUP_EXPECTED.items()},
           'cases': {case: [info_group_material(case, row) for row, _y, _o in INFO_GROUP_ROWS]
                     for case, _m, _o, _s in INFO_GROUP_CASES},
           'stand_in_sync': sync, 'stored_at_build': info_group_stored()}
    for case, _m, own, _scale in INFO_GROUP_CASES:
        for row, _y, _output in INFO_GROUP_ROWS:
            mat = bpy.data.materials[info_group_material(case, row)]
            node = mat.node_tree.nodes['Shader Info']
            use_own = bool(getattr(node, 'use_own_light_groups', False))
            rec['materials'][mat.name] = {'case': case, 'material': owner_group_record(mat),
                                          'own': owner_group_record(node) if use_own else None}
    return rec


def build_s2r_scene(lights, renderer):
    """Shader to RGB parity scene (Phase 3 M1): an orthographic camera looks
    straight down at a smooth sphere on a plane, both lit-node materials
    (Diffuse BSDF -> Shader to RGB -> Emission), under a uniform world colour
    and the light set (sun, point, spot, or all of them: Armory's clustered
    mode). Forward exports JSON scene data, Deferred binary (ArmPack), so both
    loaders are covered.

    Without shadows (sun, point, spot, lights) the scene is the exact case of
    plan section 7 and has an analytic reference. The shadowed sets
    (S2R_SHADOW_SETS) cover Armory's shadow-map code paths in lit-node
    materials; their analytic reference has Goo's hard shadows (with Goo's
    bias), so it is exact away from shadow edges, where Armory's PCF and
    EEVEE's filter differ (plan 6.4 band, run_tests.S2R_BAND_*). The rig set
    replaces the sphere with the skinned AV rig (build_rig) seen through a
    perspective camera, with its action held at a frame."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'LitS2R'
    shadowed = lights in S2R_SHADOW_SETS
    c18 = C18_SCENES.get(lights)
    info = lights in INFO_SETS
    rigged = lights in ('rig', 'inforig')
    if rigged:
        cam = link(bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')), scene)
        cam.location = (0.0, -5.5, 2.4)
        cam.rotation_euler = (1.25, 0.0, 0.0)
        scene.camera = cam
        scene.render.resolution_x, scene.render.resolution_y = 640, 360
        scene.render.resolution_percentage = 100
        for attr, value in (('view_transform', 'Standard'), ('look', 'None'), ('exposure', 0.0), ('gamma', 1.0)):
            setattr(scene.view_settings, attr, value)
    else:
        cam = parity_camera(scene)
        if lights == 'cull':
            cam.data.ortho_scale = S2R_CULL_ORTHO_SCALE
        if info:
            cam.data.ortho_scale = {'infomany': INFO_MANY['ortho_scale'],
                                    'infogroups': INFO_GROUP_ORTHO_SCALE}.get(lights, INFO_ORTHO_SCALE)
        if c18:
            cam.location = C18_CAMERA['location']
            cam.data.ortho_scale = C18_CAMERA['ortho_scale']
            cam.data.clip_start, cam.data.clip_end = C18_CAMERA['clip']
            cam.data.shift_x, cam.data.shift_y = c18['lens'][renderer]
        if c18 and c18.get('layout') == 'open':
            cam.location = C20_OPEN_CAMERA['location']
            cam.rotation_euler = c20_rotation(c20_direction(*C20_OPEN_DIRECTIONS[c18['world']]['authored']))
            cam.data.ortho_scale = C20_OPEN_CAMERA['ortho_scale']
            cam.data.clip_start, cam.data.clip_end = C20_OPEN_CAMERA['clip']
    world_info = None
    if c18 and c18.get('world') == 'sky':
        world_info = c20_sky_world(scene)
    elif (c18 and c18.get('world') == 'env') or lights == 'infoenv':
        world_info = c20_env_world(scene)
    elif lights == 'info':
        # C21 (lit-node path): colour * strength, as Goo; the analytic
        # reference uses S2R_WORLD, so a strength left out would show
        uniform_world(scene, [c / INFO_WORLD_STRENGTH for c in S2R_WORLD], INFO_WORLD_STRENGTH)
        world_info = {'kind': 'plain', 'colour': [c / INFO_WORLD_STRENGTH for c in S2R_WORLD],
                      'strength': INFO_WORLD_STRENGTH}
    else:
        uniform_world(scene, S2R_WORLD)
    if c18 and c18.get('transparent'):
        scene.render.film_transparent = True
    shaders = dict(S2R_SHADERS.get(lights, {}))
    info_record = None
    if info:
        idname, kind = shader_info_node_type()
        info_record = {'node': idname, 'kind': kind, 'materials': {}, 'ground': []}
    if info and not rigged:
        for g in info_ground(lights):
            x0, x1 = g['x']
            o = mesh_object(g['name'], scene, [(x0, -3.0, 0.0), (x1, -3.0, 0.0), (x1, 3.0, 0.0), (x0, 3.0, 0.0)],
                            [(0, 1, 2, 3)])
            spec = info_spec(g['material'], lights)
            o.data.materials.append(shader_info_material(g['material'], spec, info_record['node']))
            info_record['ground'].append({'name': g['name'], 'x': [x0, x1], 'material': g['material']})
            info_record['materials'][g['material']] = info_material_record(spec)
    elif not c18:
        ground = plane('S2R_Plane', scene, {'rig': 12.0, 'inforig': 12.0, 'cull': 6.0}.get(lights, 4.0))
        ground.data.materials.append(shader_to_rgb_material('S2R_Plane_Mat', S2R_ALBEDO['S2R_Plane_Mat'],
                                                            shaders.get('S2R_Plane_Mat')))
    rig_info = cull_objects = quads = None
    albedo = dict(S2R_ALBEDO)
    if c18:
        # Panels at depths either side of the stock and corrected planes, and a
        # perspective camera (not the active one), whose export must not change
        albedo, quads = {}, []
        for q in C18_QUADS + ((C20_EDGE,) if c18.get('edge') else ()):
            o = c18_panel(q, scene)
            if q.get('stock'):
                mat = emission_material(q['material'], q['emission'])
            else:
                spec = ({'shader': 'emission', 'emission': q['emission'], 'strength': 1.0} if 'emission' in q
                        else {'shader': 'diffuse'})
                shaders[q['material']] = spec
                albedo[q['material']] = q.get('albedo', (0.0, 0.0, 0.0))
                mat = shader_to_rgb_material(q['material'], albedo[q['material']], spec)
            o.data.materials.append(mat)
            quads.append({'name': q['name'], 'z': q['z'], 'rects': [list(r) for r in c18_rects(q)],
                          'material': q['material'], 'stock': bool(q.get('stock')), 'where': q['where'],
                          'emission': list(q['emission']) if 'emission' in q else None})
        persp = link(bpy.data.objects.new('C18_PerspCamera', bpy.data.cameras.new('C18_PerspCamera')), scene)
        persp.location = (0.0, -12.0, 6.0)
        persp.rotation_euler = (1.1, 0.0, 0.0)
        persp.data.clip_start, persp.data.clip_end = 0.5, 40.0
        persp.data.shift_x, persp.data.shift_y = 0.15, -0.05
    elif info and not rigged:
        albedo, cull_objects = {}, []
        if lights == 'infomany':
            spheres = [dict(INFO_MANY['sphere'])]
        elif lights == 'infogroups':
            spheres = [{'name': f'Grp_{case}_{row}', 'center': (x, y, INFO_GROUP_Z), 'radius': INFO_GROUP_RADIUS,
                        'material': info_group_material(case, row)}
                       for (case, _m, _o, _s), x in zip(INFO_GROUP_CASES, INFO_GROUP_X)
                       for row, y, _output in INFO_GROUP_ROWS]
        else:
            spheres = [{'name': n, 'center': (x, y, INFO_SPHERE_Z), 'radius': INFO_SPHERE_RADIUS, 'material': m}
                       for n, (x, y), m in INFO_OBJECTS] + [dict(INFO_PLAIN)]
        for sp in spheres:
            o = uv_sphere(sp['name'], scene, sp['radius'], 128, 64, sp['center'])
            spec = info_spec(sp['material'], lights)
            mat = bpy.data.materials.get(sp['material']) or shader_info_material(sp['material'], spec,
                                                                                info_record['node'])
            o.data.materials.append(mat)
            info_record['materials'][sp['material']] = info_material_record(spec)
            cull_objects.append({'name': sp['name'], 'shape': 'sphere', 'center': list(sp['center']),
                                 'radius': sp['radius'], 'material': sp['material'],
                                 'backface_culling': bool(mat.use_backface_culling)})
    elif lights == 'cull':
        del albedo['S2R_Sphere_Mat']
        cull_objects = []
        for spec in S2R_CULL_OBJECTS:
            make = uv_bowl if spec['shape'] == 'bowl' else uv_sphere
            o = make(spec['name'], scene, spec['radius'], 128, 64, spec['center'])
            if spec.get('stock'):
                mat = principled_material(spec['material'], (*spec['albedo'], 1.0))
            else:
                mat = shader_to_rgb_material(spec['material'], spec['albedo'])
                albedo[spec['material']] = spec['albedo']
            mat.use_backface_culling = spec['backface_culling']
            o.data.materials.append(mat)
            cull_objects.append({k: (list(v) if isinstance(v, tuple) else v) for k, v in spec.items()})
    elif rigged:
        rig, body = build_rig(scene)
        rig.location = (-0.9, 0.4, 0.0)
        body.data.materials.clear()
        if info:  # a Shader Info toon material on the skinned body (compared with Goo only)
            del albedo['S2R_Sphere_Mat']
            spec = info_spec('S2R_InfoRig_Mat', lights)
            body.data.materials.append(shader_info_material('S2R_InfoRig_Mat', spec, info_record['node']))
            info_record['materials']['S2R_InfoRig_Mat'] = info_material_record(spec)
        else:
            body.data.materials.append(shader_to_rgb_material('S2R_Sphere_Mat', S2R_ALBEDO['S2R_Sphere_Mat']))
        # Armory always skins with dual quaternions (std/skinning.glsl); Blender's
        # matching option is the Armature modifier's Preserve Volume. Without it
        # Blender blends linearly and the joints deform differently.
        body.modifiers['Armature'].use_deform_preserve_volume = True
        # The column is open at the top, so the camera sees inside it. Goo
        # draws back faces (Backface Culling off, Blender's default); Fuzion
        # maps that to Armory's culling (D15); Two-Sided, Armory's own option,
        # stays on as in M1 (the export without the mapping is the same).
        mat = body.data.materials[0]
        mat.use_backface_culling = False
        mat.arm_two_sided = True
        rig_info = {'object': body.name, 'preserve_volume': True, 'hold': dict(STATE_HOLD),
                    'backface_culling': mat.use_backface_culling, 'arm_two_sided': mat.arm_two_sided,
                    'normals_domain': body.data.normals_domain}
    else:
        sphere = uv_sphere('S2R_Sphere', scene, S2R_SPHERE['radius'], S2R_SPHERE['segments'], S2R_SPHERE['rings'],
                           S2R_SPHERE['center'])
        sphere.data.materials.append(shader_to_rgb_material('S2R_Sphere_Mat', S2R_ALBEDO['S2R_Sphere_Mat'],
                                                            shaders.get('S2R_Sphere_Mat')))
        if lights == 'toon':  # out of view: Armory's own path for a Toon BSDF, and its Diffuse twin
            for name, loc in TOON_DIRECT['objects'].items():
                o = cube(name, scene, 1.0, loc)
                o.data.materials.append(
                    toon_material(TOON_DIRECT['material'], TOON_DIRECT['color'], TOON_DIRECT['component'],
                                  TOON_DIRECT['size'], TOON_DIRECT['smooth']) if name == 'Toon_Direct'
                    else diffuse_material(TOON_DIRECT['twin'], TOON_DIRECT['color']))
    objs = []
    for name in S2R_SET_LIGHTS[lights]:
        spec = S2R_LIGHTS[name]
        o = link(bpy.data.objects.new(name, bpy.data.lights.new(name, spec['kind'])), scene)
        o.data.color = spec['color']
        o.data.energy = spec['energy']
        o.data.use_shadow = shadowed
        if hasattr(o.data, 'use_contact_shadow'):
            o.data.use_contact_shadow = False
        if spec['kind'] == 'SUN':
            o.data.angle = spec['angle']
        else:
            o.data.shadow_soft_size = spec['radius']
            o.data.use_soft_falloff = spec.get('soft_falloff', True)
            o.location = spec['location']
        if 'rotation' in spec:
            o.rotation_euler = spec['rotation']
        if spec['kind'] == 'SPOT':
            o.data.spot_size = spec['spot_size']
            o.data.spot_blend = spec['spot_blend']
        if shadowed and spec['kind'] == 'SUN':
            o.data.arm_clip_start, o.data.arm_clip_end = S2R_SHADOW_CLIP
        if shadowed and spec['kind'] == 'SPOT':
            o.data.arm_fov = spec['spot_size'] * S2R_SPOT_SHADOW_FOV_MARGIN
        change = (INFO_LIGHT_CHANGES.get(lights) or {}).get(name) or {}
        if 'energy' in change:
            o.data.energy = change['energy']
        if 'custom_distance' in change:
            o.data.use_custom_distance = True
            o.data.cutoff_distance = change['custom_distance']
        objs.append(o)
    if lights == 'infogroups':
        info_record['groups'] = build_info_groups(objs, info_record['kind'])
    shadow_conditions = None
    if shadowed:
        camera_clip = C18_SHADOW_CAMERA_CLIP if lights in C18_SHADOW_SCENES else S2R_SHADOW_CAMERA_CLIP
        cam.data.clip_start, cam.data.clip_end = camera_clip
        shadow_conditions = {'camera_clip': list(camera_clip), 'sun_arm_clip': list(S2R_SHADOW_CLIP),
                             'spot_arm_fov': {o.name: o.data.arm_fov for o in objs if o.data.type == 'SPOT'}}
    add_probe_trait(cam)
    if c18:
        add_camera_scale_tree(cam)

    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = renderer == 'deferred'
    c18_record = None
    if c18 or lights in C18_SHADOW_SCENES:
        clip, shift = (c18['clip'], c18['shift']) if c18 else (C18_SHADOW_SCENES[lights], False)
        camrec = c18_camera_record(scene, cam)
        c18_record = {'scene': lights, 'settings': set_c18_settings(wrd, clip, shift), 'panel_registered': c18_panel_registered(), 'clip': clip, 'shift': shift,
                      'camera': camrec, 'expected_fuzion': c18_expected(camrec, clip, shift),
                      'scale_property': C18_SCALE_PROPERTY if c18 else None,
                      'expected_camera_scale': 2.0 * c18_expected(camrec, clip, shift)['ortho'][1] if c18 else None,
                      'perspective_camera': 'C18_PerspCamera' if c18 else None}
    if c18 and 'fill' in c18:
        c18_record['c20'] = {'setting': set_c20_setting(wrd, c18['fill']), 'fill': bool(c18['fill']),
                             'layout': c18.get('layout', 'panels'), 'world': c18.get('world', 'plain'),
                             'transparent': bool(c18.get('transparent')),
                             # Goo-node materials and the World background: the extension marks
                             # the orthographic scene camera exactly when the setting is on
                             'expected_flag': bool(c18['fill'])}
    if lights in C20_SHADOW_SCENES:
        c18_record['c20'] = {'setting': set_c20_setting(wrd, True), 'fill': True, 'layout': 'shadow',
                             'world': 'plain', 'transparent': False, 'expected_flag': True,
                             'twin': C20_SHADOW_SCENES[lights]}
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    tonemap = set_parity_render_path(rpdat, renderer.capitalize())
    if c18:
        rpdat.rp_background = c18['background']
    if c18_record is not None:
        c18_record['background'] = rpdat.rp_background
    if c18 and c18.get('post') == 'vignette':
        rpdat.arm_vignette = True
        rpdat.arm_vignette_strength = C20_VIGNETTE_STRENGTH
        c18_record['c20']['post'] = {'effect': 'vignette', 'strength': rpdat.arm_vignette_strength,
                                     'compositor_nodes': bool(rpdat.rp_compositornodes),
                                     'render_to_texture': bool(rpdat.rp_render_to_texture)}
    if c18 and c18.get('transparent'):
        # Stock defect C23: with Film > Transparent Armory writes no radiance
        # map but names one, and the game never starts. Radiance off avoids it
        # and changes nothing else here: such a world (_EnvCol) gets no _Rad
        # define, so no shader samples a radiance map (checked: c23.*)
        rpdat.arm_radiance = False
        REPORT['c23'] = {'scene': lights, 'film_transparent': True, 'workaround': True,
                         'irradiance': bool(rpdat.arm_irradiance), 'radiance': bool(rpdat.arm_radiance)}
    shadow_settings = None
    if shadowed:
        rpdat.rp_shadows = True
        rpdat.rp_shadowmap_cascades = S2R_SHADOW_SETS[lights]['cascades']
        rpdat.rp_shadowmap_atlas = S2R_SHADOW_SETS[lights]['atlas']
        rpdat.rp_shadowmap_cascade = S2R_SHADOW_SETS[lights].get('cascade_size', '1024')
        shadow_settings = {'cascades': rpdat.rp_shadowmap_cascades, 'atlas': rpdat.rp_shadowmap_atlas,
                           'cube': rpdat.rp_shadowmap_cube, 'cascade': rpdat.rp_shadowmap_cascade}
    apply_probe_option(rpdat)
    bpy.context.view_layer.update()

    # Probe states, with Iron quaternions for rotations
    states = [{'name': 'authored'}]
    state_images = {}
    for st in S2R_STATES[lights]:
        st = json.loads(json.dumps(st))
        if 'image' in st:
            state_images[st['name']] = st.pop('image')
        for obj in (st.get('objects') or {}).values():
            if 'rot' in obj:
                obj['rot'] = to_iron_quat(obj['rot'])
        for obj, hold in list((st.get('actions') or {}).items()):
            if hold == 'hold':
                st['actions'][obj] = {k: STATE_HOLD[k] for k in ('action', 'frame_index', 'bone')}
        states.append(st)
    REPORT['states_spec'] = {'settle_frames': 3, 'states': states}
    REPORT['state_images'] = state_images
    # C20 open views: nothing but the World in view of an orthographic camera,
    # so the authored frame is one colour (the World pass's, or C20's empty
    # frame with the setting off); 'runtime: frame captured' then relies on
    # the probe's read-back self-test to show that read-back works
    REPORT['uniform_frame_expected'] = bool(c18 and c18.get('layout') == 'open')
    if info_record is not None:
        info_record['world_strength'] = (world_info or {}).get('strength', 1.0)
        info_record['measured_only'] = lights == 'infoenv'  # Armory's harmonics vs Goo's probe (plan 7)

    # What the analytic reference needs, per state, from Blender's own objects
    def record():
        bpy.context.view_layer.update()
        return [light_record(o) for o in objs]
    per_state = {'authored': record()}
    camera_states = {'authored': list(cam.location)}

    def axes():
        m = cam.matrix_world.to_3x3()
        return {'right': list(m.col[0].normalized()), 'up': list(m.col[1].normalized()),
                'forward': list(-m.col[2].normalized())}
    camera_axes = {'authored': axes()}
    camera_types = {'authored': None}
    saved = {o.name: (o.location.copy(), o.rotation_euler.copy(), o.data.color.copy(), o.data.energy) for o in objs}
    # other objects a state moves (the C18 camera): put back after each state
    moved = {name: (bpy.data.objects[name].location.copy(), bpy.data.objects[name].rotation_euler.copy())
             for st in S2R_STATES[lights] for name in (st.get('objects') or {}) if name not in saved}
    for st in S2R_STATES[lights]:
        for name, want in (st.get('objects') or {}).items():
            o = bpy.data.objects[name]
            if 'loc' in want:
                o.location = want['loc']
            if 'rot' in want:
                o.rotation_euler = want['rot']
        for name, want in (st.get('lights') or {}).items():
            o = bpy.data.objects[name]
            if 'color' in want:
                o.data.color = want['color']
            if 'strength_scale' in want:
                o.data.energy = o.data.energy * want['strength_scale']
        per_state[st['name']] = record()
        camera_states[st['name']] = list(cam.location)
        camera_axes[st['name']] = axes()
        camera_types[st['name']] = (st.get('cameras') or {}).get(cam.name)
        for o in objs:
            loc, rot, col, energy = saved[o.name]
            o.location, o.rotation_euler, o.data.color, o.data.energy = loc, rot, col, energy
        for name, (loc, rot) in moved.items():
            bpy.data.objects[name].location, bpy.data.objects[name].rotation_euler = loc, rot
    bpy.context.view_layer.update()
    threshold = getattr(scene.eevee, 'light_threshold', 0.01)
    if c18_record is not None:
        REPORT['c18'] = c18_record
    REPORT['s2r'] = {'lights': lights, 'renderer': renderer.capitalize(), 'binary_scene_data': wrd.arm_minimize,
                     'tonemap': tonemap, 'world': list(S2R_WORLD), 'sphere': dict(S2R_SPHERE),
                     'albedo': {k: list(v) for k, v in albedo.items()}, 'light_threshold': threshold,
                     'objects': cull_objects,
                     'camera': {'ortho_scale': cam.data.ortho_scale if not rigged else None,
                                'location': list(cam.location),
                                'resolution': [scene.render.resolution_x, scene.render.resolution_y],
                                'shift': [cam.data.shift_x, cam.data.shift_y],
                                'clip': [cam.data.clip_start, cam.data.clip_end]},
                     'quads': quads, 'c18': c18_record, 'info': info_record,
                     # Materials Armory's own path shades (not the lit-node pass): the GLSL
                     # check leaves them out (C18 panels; the out-of-view Toon cubes)
                     'stock_materials': [q['material'] for q in quads or [] if q['stock']]
                                        + ([TOON_DIRECT['material'], TOON_DIRECT['twin']] if lights == 'toon' else []),
                     'shadows': shadow_settings, 'shadow_conditions': shadow_conditions, 'rig': rig_info,
                     'closures': {k: s2r_material_record(v, shaders.get(k)) for k, v in albedo.items()},
                     # Known geometry and no specular (plan section 7); shadowed sets with
                     # Goo's hard shadows (references.goo_shadow_visibility, M2)
                     'analytic': not rigged and lights != 'infoenv'
                                 and all(s2r_material_record(v, shaders.get(k))['exact'] for k, v in albedo.items()),
                     'states': per_state, 'camera_states': camera_states, 'camera_axes': camera_axes,
                     'camera_types': camera_types, 'world_info': world_info,
                     'materials': sorted(set(albedo) | set((info_record or {}).get('materials') or {}))}


# --------------------------------------------------------------------------
# D25 fallbacks (Shader Info gate 2a; export only): until their gates, a
# linked Self Shadows output gives 1.0 and non-default light groups are not
# applied, and the export warns, naming the material and node, each time;
# Shadow ID (Phase 3 step 4) warns for Cast Shadows. Each material here has a
# twin without the unsupported setting, whose generated shaders must be the
# same (the fallback is exactly "as if the setting were not there"). Groups
# are authored as Goo users author them, by name (goo_engine_light_groups.py;
# Goo derives the bits from the names); on stock Blender the stand-in
# properties of shader_info_node_type take the names and the bits are set
# by hand.
# --------------------------------------------------------------------------
INFO_FALLBACK_GROUP = 'Fuzion Rim'
INFO_FALLBACK_OWN_GROUP = 'Fuzion Own'
# Stand-in only: Goo's stored bits as the Goo Engine 4.4.3 build of the
# Windows runs wrote them (gate 2a run 1): the default group, and the default
# group with the first named one. The v4.4 release branch's script writes
# (0, 0, 0, 1) and (2, 0, 0, 1) instead; the exporter reads the names.
INFO_DEFAULT_BITS = (0, 0, 0, -2147483648)
INFO_FALLBACK_BITS = (1, 0, 0, -2147483648)
# material: (what it sets, output linked to the Emission strength, its twin)
INFO_FALLBACK_MATERIALS = {
    'S2R_InfoSelfShadows_Mat': ('self_shadows', 'Self Shadows', 'S2R_InfoSelfShadowsTwin_Mat'),
    'S2R_InfoMatGroups_Mat': ('material_groups', 'Cast Shadows', 'S2R_InfoMatGroupsTwin_Mat'),
    'S2R_InfoOwnGroups_Mat': ('own_groups', 'Cast Shadows', 'S2R_InfoOwnGroupsTwin_Mat'),
    'S2R_InfoShadowID_Mat': ('shadow_id', 'Cast Shadows', 'S2R_InfoShadowIDTwin_Mat'),
}


def add_named_group(owner, name):
    g = owner.light_groups.groups.add()
    g.name = name
    return g


def fallback_material(name, sets, output, idname):
    """Shader Info -> Emission (colour Diffuse Shading, strength `output`),
    with the unsupported setting `sets` (None for a twin)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.remove(nt.nodes.get('Principled BSDF'))
    out = nt.nodes.get('Material Output')
    info = nt.nodes.new(idname)
    info.name = 'Shader Info'
    emis = nt.nodes.new('ShaderNodeEmission')
    # Diffuse Shading in both, so that the twin is a lit-node material too
    nt.links.new(info.outputs['Diffuse Shading'], emis.inputs['Color'])
    if output == 'Self Shadows' and not sets:
        emis.inputs['Strength'].default_value = 1.0  # what D25 gives the output
    else:
        nt.links.new(info.outputs[output], emis.inputs['Strength'])
    nt.links.new(emis.outputs['Emission'], out.inputs['Surface'])
    stand_in = idname == 'FuzionTestShaderInfo'
    if sets == 'material_groups':
        add_named_group(mat, INFO_FALLBACK_GROUP)
        if stand_in:
            mat.light_group_bits = INFO_FALLBACK_BITS
    elif sets == 'own_groups':
        info.use_own_light_groups = True
        add_named_group(info, INFO_FALLBACK_OWN_GROUP)
        if stand_in:
            info.light_group_bits = INFO_FALLBACK_BITS
    elif sets == 'shadow_id':
        mat.check_shadow_id = True
    return mat


def build_info_fallback_scene(renderer):
    """Export-only scene of the D25 fallbacks (INFO_FALLBACK_MATERIALS): a
    sun in Goo's default group, a point light 'Key' in a named group, and a
    cube per material and twin."""
    clear_startup_objects()
    scene = bpy.context.scene
    scene.name = 'InfoFallback'
    cam = parity_camera(scene)
    cam.data.ortho_scale = 6.0
    uniform_world(scene, S2R_WORLD)
    idname, kind = shader_info_node_type()
    sun = link(bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')), scene)
    sun.rotation_euler = (0.55, 0.0, 0.9)
    sun.data.use_shadow = True
    key = link(bpy.data.objects.new('Key', bpy.data.lights.new('Key', 'POINT')), scene)
    key.location = (0.5, -0.5, 2.0)
    key.data.energy = 40.0
    add_named_group(key.data, INFO_FALLBACK_GROUP)
    if idname == 'FuzionTestShaderInfo':
        key.data.light_group_bits = INFO_FALLBACK_BITS
    record = {'node': idname, 'kind': kind, 'materials': {}}
    i = 0
    for name, (sets, output, twin) in INFO_FALLBACK_MATERIALS.items():
        for mname, what in ((name, sets), (twin, None)):
            o = cube(mname.replace('_Mat', ''), scene, 0.6, ((i % 4) * 1.2 - 1.8, (i // 4) * 1.2 - 0.6, 0.3))
            o.data.materials.append(fallback_material(mname, what, output, idname))
            i += 1
        record['materials'][name] = {'sets': sets, 'output': output, 'twin': twin}
    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    wrd.arm_minimize = renderer == 'deferred'
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    set_parity_render_path(rpdat, renderer.capitalize())
    rpdat.rp_shadows = True
    apply_probe_option(rpdat)
    bpy.context.view_layer.update()
    record['light_bits'] = {o.name: [int(v) for v in o.data.light_group_bits] for o in (sun, key)
                            if 'light_group_bits' in o.data.bl_rna.properties}
    REPORT['info_fallback'] = record


INFO_FALLBACK_STEP = 'D25 fallbacks warn and leave the shaders as without the setting'
# What each D25 warning must say (substrings), by fallback. 'groups' is the
# light-group fallback warning gate 2a gave; gate 2b applies light groups and
# removes it (D28), so none may appear.
INFO_FALLBACK_TEXT = {
    'self_shadows': ['the Self Shadows output is not implemented yet', 'gate 2c', 'D25', '1.0 (no shadow)'],
    'groups': ['light groups are not implemented yet'],
    'shadow_id': ['Shadow ID is not implemented yet', 'D12'],
}


def inline_constant(text: str, word: str):
    """`text` with the one declaration `float <v> = 1.0;` of a variable whose
    name contains `word` removed and <v> replaced by 1.0, as if the node
    graph held the constant; None unless exactly one such declaration."""
    decl = re.findall(r'^\s*float (\w*' + re.escape(word) + r'\w*) = 1\.0;\n', text, re.M)
    if len(decl) != 1:
        return None
    v = decl[0]
    text = re.sub(r'^\s*float ' + v + r' = 1\.0;\n', '', text, count=1, flags=re.M)
    return re.sub(r'\b' + v + r'\b', '1.0', text)


def fallback_warnings(name: str) -> dict:
    """The D25 warnings of material `name`'s Shader Info node, by kind."""
    where = f'Material "{name}", Shader Info node "Shader Info": '
    out = {'self_shadows': [], 'groups': [], 'shadow_id': [], 'other': []}
    for w in REPORT['warnings']:
        t = w['text']
        if not t.startswith(where):
            continue
        kind = next((k for k, parts in INFO_FALLBACK_TEXT.items() if parts[0] in t), 'other')
        out[kind].append(t)
    return out


def inspect_info_fallback(build_dir):
    """Each D25 fallback still in force (Self Shadows, Shadow ID): its
    warning, naming the material and the Shader Info node, once; and the
    material's generated shaders equal to its twin's (for Self Shadows, once
    its 1.0 is written in place of the output).

    The group cases (material groups, Use Own Light Groups) are applied since
    gate 2b (D26) and their fallback warning is gone (D28): no warning of
    that kind anywhere. Key keeps Use Default Group, so every node here still
    shares a group with every light and every twin's shaders stay equal; the
    exported Key carries its canonical set (default group and 'Fuzion Rim',
    the one name on a light: bit 0), the Sun, in the default group only,
    none."""
    rec = REPORT['info_fallback']
    shaders = os.path.join(build_dir, 'compiled', 'Shaders')
    problems, notes = [], []
    stale_group_warnings = [w['text'] for w in REPORT['warnings'] if INFO_FALLBACK_TEXT['groups'][0] in w['text']]
    if stale_group_warnings:
        problems.append(f'light-group fallback warning still given (D28 removes it): {stale_group_warnings[:2]}')
    excluded = [t for t in REPORT.get('fuzion_notes') or [] if '(light groups, Shader Info gate 2b)' in t]
    if excluded:
        problems.append(f'a node here leaves a light out, but every node shares the default group with every light: '
                        f'{excluded[:2]}')
    for name, m in rec['materials'].items():
        sets = m['sets']
        for mname, is_twin in ((name, False), (m['twin'], True)):
            got = fallback_warnings(mname)
            m.setdefault('warnings', {})[mname] = got
            want = {'self_shadows': int(sets == 'self_shadows' and not is_twin), 'groups': 0,
                    'shadow_id': int(sets == 'shadow_id' and not is_twin), 'other': 0}
            for kind, n in want.items():
                if len(got[kind]) != n:
                    problems.append(f'{mname}: {len(got[kind])} {kind} warnings, want {n}: {got[kind]}')
            for kind in ('self_shadows', 'shadow_id'):
                for t in got[kind]:
                    missing = [p for p in INFO_FALLBACK_TEXT[kind] if p not in t]
                    if missing:
                        problems.append(f'{mname}: {kind} warning lacks {missing}: {t}')
        files = []
        for f in sorted(os.listdir(shaders)) if os.path.isdir(shaders) else []:
            if f.startswith(name + '_') and f.endswith('.glsl'):
                tf = m['twin'] + f[len(name):]
                files.append(f)
                a = open(os.path.join(shaders, f), encoding='utf-8', errors='replace').read()
                b = open(os.path.join(shaders, tf), encoding='utf-8', errors='replace').read() \
                    if os.path.isfile(os.path.join(shaders, tf)) else None
                if sets == 'self_shadows' and f.endswith('.frag.glsl') and b is not None and a != b:
                    a = inline_constant(a, 'SelfShadows')
                if b is None:
                    problems.append(f'{tf} missing')
                elif a != b:
                    problems.append(f'{f} differs from {tf}')
        m['shader_files'] = files
        if not files:
            problems.append(f'{name}: no generated shader')
        if not any('fz_shader_info' in open(os.path.join(shaders, f), encoding='utf-8', errors='replace').read()
                   for f in files):
            problems.append(f'{name}: not drawn as a lit-node material (no fz_shader_info)')
        said = ('warned as expected' if sets in ('self_shadows', 'shadow_id')
                else 'no fallback warning (light groups implemented, gate 2b, D28)')
        notes.append(f'{name}: {said}; {len(files)} shaders equal to {m["twin"]}\'s')
    lights = {}
    scene_file = next((os.path.join(build_dir, 'compiled', 'Assets', 'InfoFallback' + e) for e in ('.json', '.arm')
                       if os.path.isfile(os.path.join(build_dir, 'compiled', 'Assets', 'InfoFallback' + e))), None)
    for ld in (load_scene_data(scene_file).get('light_datas') or []) if scene_file else []:
        lights[ld.get('name')] = [ld.get(f'fz_groups_{i}') for i in range(4)]
    want_lights = {'Key': [1, 0, 0, -2147483648], 'Sun': [None, None, None, None]}
    for lname, want in want_lights.items():
        got = lights.get(lname)
        if got != want:
            problems.append(f'light "{lname}" exported with fz_groups {got}, want {want}')
    notes.append(f'light group fields as exported: {lights}')
    # Information: the bits this build stored (Goo derives them from the
    # names, in a build-dependent encoding; M2_STATUS.md 16.9)
    if rec.get('light_bits'):
        notes.append('stored light-group bits (information): '
                     + ', '.join(f'{k} {tuple(v)}' for k, v in sorted(rec['light_bits'].items())))
    step(INFO_FALLBACK_STEP, not problems, '; '.join(problems) if problems else '; '.join(notes))


S2R_VIEW_LINE = 'vec3 vVec = fzProj[3][3] == 0.0 ? normalize(eye - wposition) : -fzEyeLook;'
S2R_FACE_NORMAL_LINE = 'n = normalize(cross(dFdx(wposition), dFdy(wposition)));'
S2R_VIEW_STEP = 'lit-node shaders compute the view vector per fragment (C15)'
S2R_NORMAL_STEP = 'flat-shaded skinned lit-node material shaded with deformed face normals'
S2R_INFO_STEP = 'Shader Info translated to GLSL (fz_shader_info)'


def inspect_info_groups(build_dir):
    """Records the group words each light was exported with (fz_groups_0..3;
    none for a light in the default group only); run_tests compares them
    with the sets the reference derives from the recorded names."""
    assets = os.path.join(build_dir, 'compiled', 'Assets')
    path = next((os.path.join(assets, 'LitS2R' + e) for e in ('.json', '.arm')
                 if os.path.isfile(os.path.join(assets, 'LitS2R' + e))), None)
    data = load_scene_data(path) if path else {}
    REPORT['s2r']['info']['groups']['exported'] = {
        ld.get('name'): [ld.get(f'fz_groups_{i}') for i in range(4)] for ld in data.get('light_datas') or []}


def info_group_calls(text):
    """The group sets of each fz_shader_info_g call in a shader: [[light set
    words 0-1 halves, words 2-3 halves, shadow set ..., ...]] as integer
    lists (the four ivec4 constants), in call order."""
    out = []
    for args in re.findall(r'(?<!void )\bfz_shader_info_g\(([^;]*)\);', text):
        vecs = re.findall(r'ivec4\(([-\d, ]+)\)', args)
        out.append([[int(v) for v in vec.split(',')] for vec in vecs])
    return out


def inspect_s2r(build_dir):
    """The exported scene carries Fuzion's light and world fields, and the
    lit-node materials' shaders call the Fuzion light library."""
    shaders = os.path.join(build_dir, 'compiled', 'Shaders')
    found = {}
    for f in sorted(os.listdir(shaders)) if os.path.isdir(shaders) else []:
        if f.startswith('S2R_') and re.search(r'_(mesh|fz_forward)\.frag\.glsl$', f):
            with open(os.path.join(shaders, f), encoding='utf-8', errors='replace') as fh:
                text = fh.read()
            vert = os.path.join(shaders, f.replace('.frag.glsl', '.vert.glsl'))
            vtext = ''
            if os.path.isfile(vert):
                with open(vert, encoding='utf-8', errors='replace') as fh:
                    vtext = fh.read()
            found[f] = {'fz_shade_calls': text.count('fz_shade(') - text.count('vec3 fz_shade('),
                        'fz_direct': 'void fz_direct(' in text,
                        # gate 2a's loop and its light-group variant (gate 2b)
                        'fz_shader_info_calls': len(re.findall(r'\bfz_shader_info(?:_g)?\(', text))
                                                - len(re.findall(r'\bvoid fz_shader_info(?:_g)?\(', text)),
                        'fz_shader_info_defined': bool(re.search(r'\bvoid fz_shader_info(?:_g)?\(', text)),
                        'grouped_calls': info_group_calls(text),
                        'view_vector_per_fragment': S2R_VIEW_LINE in text and 'eyeDir' not in text,
                        'vertex_outputs_read_before_written': outputs_read_before_written(vtext),
                        'face_normals': S2R_FACE_NORMAL_LINE in text,
                        'two_sided_flip_undone': text.count('if (!gl_FrontFacing) n = -n;') >= 1}
    REPORT['s2r']['shaders'] = found
    unsupported = [w['text'] for w in REPORT['warnings'] if 'not supported' in w['text']]
    REPORT['s2r']['unsupported_warnings'] = unsupported
    info = REPORT['s2r'].get('info')
    if info:
        # Shader Info scenes: each shader of a material with a Shader Info node
        # calls fz_shader_info once, or fz_shader_info_g where its light
        # groups leave a light out (one light loop per node, whichever
        # outputs it uses); a material without one (Shader
        # to RGB only), or one that uses Ambient Lighting alone, neither calls
        # nor defines it. Shader to RGB materials call fz_shade as in M1.
        def material_of(f):
            names = [m for m in REPORT['s2r'].get('materials') or [] if f.startswith(m + '_')]
            return max(names, key=len) if names else None
        bad, s2r_found = {}, {}
        for f, v in found.items():
            m = (info['materials'] or {}).get(material_of(f))
            want = m['loops'] if m else 0
            if v['fz_shader_info_calls'] != want or (want == 0 and v['fz_shader_info_defined']):
                bad[f] = {'calls': v['fz_shader_info_calls'], 'defined': v['fz_shader_info_defined'], 'want': want}
            if m is None or m['output'] == 'S2R':
                s2r_found[f] = v
        n_info = sum(1 for f in found if ((info['materials'] or {}).get(material_of(f)) or {}).get('loops'))
        ok = n_info >= 1 and not bad and not unsupported
        step(S2R_INFO_STEP, ok, f'{n_info} shaders with one fz_shader_info or fz_shader_info_g call each; {len(found) - n_info} '
             f'without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or '
             f'defining it' if ok
             else f'wrong fz_shader_info use: {bad}; unsupported: {unsupported}; shaders {sorted(found)}')
    else:
        s2r_found = found
    if info and not any(m['output'] == 'S2R' for m in (info['materials'] or {}).values()):
        pass  # no Shader to RGB material in this Shader Info scene (infomany): S2R_INFO_STEP only
    else:
        ok = len(s2r_found) >= (1 if info else 2) and not unsupported and \
            all(v['fz_shade_calls'] > 0 and v['fz_direct'] for v in s2r_found.values())
        step('Shader to RGB translated to GLSL (fz_shade)', ok,
             None if ok else f'shaders={s2r_found} warnings={unsupported}')
    # Fuzion C15: Armory writes eyeDir = eye - wposition in the vertex shader
    # before it assigns wposition (an output read before it is written). Lit-
    # node materials compute the view vector per fragment instead.
    bad = {f: v['vertex_outputs_read_before_written'] for f, v in found.items()
           if not v['view_vector_per_fragment'] or v['vertex_outputs_read_before_written']}
    step(S2R_VIEW_STEP, bool(found) and not bad,
         f'{len(found)} lit-node shaders' if not bad else
         f'without the per-fragment view vector, or with vertex outputs read before written: {bad}')
    rig = REPORT['s2r'].get('rig')
    if rig:
        # Flat-shaded skinned body: the deformed faces' normals, as Goo shades
        # it; the ground (not skinned) keeps its vertex normals
        want = {f: '_armskin_' in f for f in found}
        got = {f: v['face_normals'] for f, v in found.items()}
        flips = {f: v['two_sided_flip_undone'] for f, v in found.items() if '_armskin_' in f}
        ok = got == want and all(flips.values()) and rig.get('normals_domain') == 'FACE'
        step(S2R_NORMAL_STEP, ok, f'face normals: {got}; two-sided flip handled: {flips}; '
             f"body normals domain {rig.get('normals_domain')}")
    scene_file = None
    for ext in ('.json', '.arm'):
        p = os.path.join(build_dir, 'compiled', 'Assets', 'LitS2R' + ext)
        if os.path.isfile(p):
            scene_file = p
    if scene_file is None:
        step('Fuzion light and world fields exported', False, 'no LitS2R scene file')
        return
    data = load_scene_data(scene_file)
    lights = {l['name']: {k: v for k, v in l.items() if k.startswith('fz_')} for l in data.get('light_datas') or []}
    worlds = {w['name']: {k: v for k, v in w.items() if k.startswith('fz_')} for w in data.get('world_datas') or []}
    REPORT['s2r']['exported_light_fields'] = lights
    REPORT['s2r']['exported_world_fields'] = worlds
    missing = [n for n, f in lights.items() if not {'fz_radius', 'fz_diff', 'fz_spec', 'fz_infl'} <= set(f)]
    world_ok = any({'fz_ambient_r', 'fz_ambient_g', 'fz_ambient_b'} <= set(f) for f in worlds.values())
    # Only a uniform world exports its ambient colour (worlds.py); the C20 sky
    # and image worlds keep Armory's harmonics, so must export none
    world_kind = ((REPORT.get('c18') or {}).get('c20') or {}).get('world') \
        or (REPORT['s2r'].get('world_info') or {}).get('kind', 'plain')
    uniform = world_kind == 'plain'
    ok = bool(lights) and not missing and world_ok == uniform
    step('Fuzion light and world fields exported', ok,
         f'{len(lights)} lights, world ambient {world_ok} ({world_kind} world)' if ok else
         f'lights without Fuzion fields: {missing or "none"}; world ambient exported: {world_ok} '
         f'(must be {uniform} for a {world_kind} world); lights {lights}')


D15_STEP = "lit-node materials culled as Goo's Backface Culling says (D15)"


def expected_cull(mat, stock_shadow=False):
    """What the export must hold for a material (D15, SDK patch 0013 with
    hooks.cull_modes): a lit-node material follows Goo's Backface Culling
    (off: override_context cull none, every context both sides; on: camera
    contexts cull back faces, the shadow map draws both sides, or culls them
    in perf_cull_stockshadow); any other material keeps stock Armory's
    culling (Two-Sided: override none; else contexts 'clockwise')."""
    lit = any(n.type == 'SHADERTORGB' for n in (mat.node_tree.nodes if mat.use_nodes and mat.node_tree else []))
    if lit:
        if not mat.use_backface_culling:
            return {'lit': True, 'override': 'none', 'camera': 'clockwise', 'shadowmap': 'none'}
        return {'lit': True, 'override': None, 'camera': 'clockwise',
                'shadowmap': 'clockwise' if stock_shadow else 'none'}
    return {'lit': False, 'override': 'none' if mat.arm_two_sided else None, 'camera': 'clockwise',
            'shadowmap': 'clockwise'}


def inspect_cull(build_dir, scene_name, stock_shadow=False):
    """Every mesh material's exported cull modes against expected_cull:
    the scene's material_datas (override_context) and each shader context's
    own cull_mode. 'camera' covers every context but the shadow map."""
    want = {}
    for o in bpy.data.objects:
        if o.type == 'MESH':
            for m in o.data.materials:
                if m is not None:
                    want[m.name] = expected_cull(m, stock_shadow)
    scene_file = next((p for p in (os.path.join(build_dir, 'compiled', 'Assets', scene_name + e)
                                   for e in ('.json', '.arm')) if os.path.isfile(p)), None)
    if scene_file is None:
        step(D15_STEP, False, f'no {scene_name} scene file')
        return
    mats = {m['name']: m for m in load_scene_data(scene_file).get('material_datas') or []}
    got, bad = {}, {}
    for name, exp in sorted(want.items()):
        rec = {'override': ((mats.get(name) or {}).get('override_context') or {}).get('cull_mode')}
        base = os.path.join(build_dir, 'compiled', 'Shaders', f'{name}_data')
        path = next((base + e for e in ('.json', '.arm') if os.path.isfile(base + e)), None)
        contexts = (load_scene_data(path).get('shader_datas') or [{}])[0].get('contexts') or [] if path else []
        rec['contexts'] = {c['name']: c.get('cull_mode') for c in contexts}
        if exp['lit'] and exp['override'] == 'none':
            # drawn from both sides: n must face the viewer before the node graph
            # (fz_shade) reads it (lighting.write_forward_lighting)
            frags = [os.path.join(build_dir, 'compiled', 'Shaders', c['fragment_shader'] + '.glsl')
                     for c in contexts if c['name'] != 'shadowmap']
            flips = []
            for fpath in frags:
                text = open(fpath, encoding='utf-8', errors='replace').read() if os.path.isfile(fpath) else ''
                flip, call = text.find('if (!gl_FrontFacing) n = -n;'), text.find('= fz_shade(')
                flips.append(0 <= flip < call)
            rec['back_face_normal_before_node_graph'] = bool(flips) and all(flips)
            exp = dict(exp, back_face_normal_before_node_graph=True)
        cam = sorted({v for k, v in rec['contexts'].items() if k != 'shadowmap'})
        rec['camera'] = cam[0] if len(cam) == 1 else cam
        rec['shadowmap'] = rec['contexts'].get('shadowmap')
        got[name] = dict(rec, expected=exp)
        diff = [k for k in ('override', 'camera', 'shadowmap', 'back_face_normal_before_node_graph')
                if rec.get(k) != exp.get(k)]
        if diff or name not in mats or path is None:
            bad[name] = {k: (rec[k], exp[k]) for k in diff} or 'material or shader data not exported'
    REPORT['cull_modes'] = got
    step(D15_STEP, bool(want) and not bad,
         '; '.join(f"{n}: {'lit-node' if g['expected']['lit'] else 'stock'}, override {g['override']}, "
                   f"camera {g['camera']}, shadow map {g['shadowmap']}" for n, g in got.items())
         if not bad else f'(got, expected): {bad}')


def inspect_twirl(build_dir):
    shaders = os.path.join(build_dir, 'compiled', 'Shaders')
    found = {}
    for f in sorted(os.listdir(shaders)) if os.path.isdir(shaders) else []:
        if not os.path.isfile(os.path.join(shaders, f)):
            continue
        with open(os.path.join(shaders, f), encoding='utf-8', errors='replace') as fh:
            text = fh.read()
        if 'fz_twirl' in text:
            found[f] = {'defines_function': 'vec3 fz_twirl(' in text, 'calls': text.count('fz_twirl(') - text.count('vec3 fz_twirl(')}
    unsupported = [w['text'] for w in REPORT['warnings'] if 'not supported' in w['text']]
    REPORT['twirl'].update({'shaders_using_fz_twirl': found, 'unsupported_warnings': unsupported})
    ok = any(v['defines_function'] and v['calls'] > 0 for v in found.values()) and not unsupported
    step('Twirl node translated to GLSL', ok, None if ok else f'shaders={found} warnings={unsupported}')


def hash_outputs(build_dir):
    """sha256 of every generated file, for stock-vs-Fuzion regression comparison."""
    import hashlib
    hashes = {}
    project = os.path.dirname(build_dir)
    for root in (os.path.join(build_dir, 'compiled'), os.path.join(project, 'Sources')):
        for d, _, fs in os.walk(root):
            for f in fs:
                path = os.path.join(d, f)
                with open(path, 'rb') as fh:
                    hashes[os.path.relpath(path, project).replace(os.sep, '/')] = hashlib.sha256(fh.read()).hexdigest()
    REPORT['output_hashes'] = dict(sorted(hashes.items()))


# --------------------------------------------------------------------------
# 5. Run Armory's export stage (no khamake / Haxe / shader compiler).
# --------------------------------------------------------------------------
def record_armory_render_settings():
    """Saves the Armory render-path values a Goo reference render must match
    into the scene (scene["fuzion_armory"], a JSON string), so that
    tools/parity/goo_reference_render.py can read them without the Armory
    add-on: shadow-map sizes and cascade count, renderer, tonemap."""
    import arm.utils
    arm.utils.check_default_props()
    wrd = bpy.data.worlds['Arm']
    rpdat = wrd.arm_rplist[wrd.arm_rplist_index]
    values = {}
    for key, prop in (('shadowmap_cube', 'rp_shadowmap_cube'), ('shadowmap_cascade', 'rp_shadowmap_cascade'),
                      ('shadowmap_cascades', 'rp_shadowmap_cascades'), ('renderer', 'rp_renderer'),
                      ('tonemap', 'arm_tonemap'), ('shadows', 'rp_shadows')):
        if hasattr(rpdat, prop):
            values[key] = getattr(rpdat, prop)
    bpy.context.scene['fuzion_armory'] = json.dumps(values, sort_keys=True)
    REPORT['armory_render_settings'] = values
    # Max Lights and lights per cluster (D13: they apply without the atlas in
    # lit-node projects; run_tests checks compiled.inc against them)
    REPORT['armory_max_lights'] = {'max_lights': int(rpdat.rp_max_lights),
                                   'max_lights_cluster': int(rpdat.rp_max_lights_cluster),
                                   'shadowmap_atlas': bool(rpdat.rp_shadowmap_atlas)}


def apply_probe_option(rpdat):
    if ARGS.skip_world_probes:
        rpdat.arm_irradiance = False
        rpdat.arm_radiance = False
        HARNESS_NOTES.append('world irradiance/radiance probes disabled (--skip-world-probes)')


def armory_export():
    import arm.assets as assets
    import arm.make as make
    import arm.make_state as state
    import arm.utils
    state.target = ARGS.target
    state.is_play = False
    state.is_publish = False
    state.is_export = False
    wrd = bpy.data.worlds['Arm']
    fp = arm.utils.get_fp()
    os.chdir(fp)
    os.makedirs(os.path.join('Sources', arm.utils.safestr(wrd.arm_project_package)), exist_ok=True)
    # Armory's Play, Build and Publish operators switch cache invalidation off
    # for the whole build (props_ui.py: assets.invalidate_enabled = False).
    # Without that, setting a render-path property during export (the
    # exporter sets rpdat.arm_skin_max_bones for every scene) deletes
    # compiled/Shaders mid-export: a second scene then removes the material
    # shaders the first one wrote, and Iron waits for them forever (Fuzion H1).
    previous = assets.invalidate_enabled
    assets.invalidate_enabled = False
    if ARGS.skip_world_probes:
        env_irradiance_stand_in()
    try:
        make.export_data(fp, arm.utils.get_sdk_path())
    finally:
        assets.invalidate_enabled = previous
    return arm.utils.get_fp_build()


def env_irradiance_stand_in():
    """--skip-world-probes only: Armory's Environment Texture parser bakes
    the image's irradiance with kraffiti and cmft whatever the irradiance
    setting (write_probes.write_probes), and skips both when the irradiance
    file is already in the build. Where those binaries cannot run, write
    that file first, as write_color_irradiance writes a plain colour's: the
    image's mean linear colour x 1.13, no higher bands. Both SDKs get the
    same file; the C20 scenes that use it (orthoenv*) show no surface it
    lights. Never used in a full run (the user's machine bakes it)."""
    import arm.utils
    import numpy as np
    for world in bpy.data.worlds:
        if world.node_tree is None:
            continue
        for node in world.node_tree.nodes:
            if node.bl_idname != 'ShaderNodeTexEnvironment' or node.image is None:
                continue
            name = arm.utils.extract_filename(node.image.filepath)
            base, ext = name.rsplit('.', 1)
            if ext.lower() != 'hdr':
                raise RuntimeError(f'--skip-world-probes stand-in irradiance handles .hdr images only, not {name}')
            px = np.array(node.image.pixels[:], dtype=np.float64).reshape(-1, 4)[:, :3]
            mean = px.mean(axis=0)
            envpath = os.path.join(arm.utils.get_fp_build(), 'compiled', 'Assets', 'envmaps')
            os.makedirs(envpath, exist_ok=True)
            data = {'irradiance': [float(c) * 1.13 for c in mean] + [0.0] * 24}
            path = os.path.join(envpath, base + '_irradiance.arm')
            arm.utils.write_arm(path, data)  # '.json' in a JSON project (arm_minimize off), as sh_to_json writes
            if not bpy.data.worlds['Arm'].arm_minimize:
                # write_probes' cache check looks for the '.arm' name whatever the
                # format, so a JSON project also gets the same data there (ArmPack)
                import arm.lib.armpack
                with open(path, 'wb') as f:
                    f.write(arm.lib.armpack.packb(data))
            HARNESS_NOTES.append(f'stand-in irradiance for {name} (--skip-world-probes: the mean colour, no '
                                 'kraffiti or cmft run)')


def summarize_build(build_dir):
    files = []
    for d, _, fs in os.walk(build_dir):
        for f in fs:
            files.append(os.path.relpath(os.path.join(d, f), build_dir))
    files.sort()
    REPORT['build_dir'] = build_dir
    REPORT['build_file_count'] = len(files)
    REPORT['build_files_sample'] = files[:400]
    shaders = [f for f in files if f.startswith('compiled/Shaders/') and f.endswith('.glsl')]
    REPORT['generated_glsl_count'] = len(shaders)
    sources = []
    for d, _, fs in os.walk(os.path.join(os.path.dirname(build_dir), 'Sources')):
        sources += [os.path.relpath(os.path.join(d, f), os.path.dirname(build_dir)) for f in fs]
    REPORT['generated_sources'] = sorted(sources)


def load_scene_data(path):
    """An exported scene/mesh/action file, JSON or binary ArmPack (.arm)."""
    if path.endswith('.json'):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return armpack_read.read_file(path)


def inspect_c18(build_dir, scene_name):
    """C18: the cameras as exported (camera_datas of the scene file), and the
    Fuzion notes Armory logged for them."""
    assets = os.path.join(build_dir, 'compiled', 'Assets')
    path = next((os.path.join(assets, scene_name + e) for e in ('.json', '.arm')
                 if os.path.isfile(os.path.join(assets, scene_name + e))), None)
    if path is None:
        REPORT['c18']['exported'] = None
        step('C18 cameras exported', False, f'no {scene_name} scene file')
        return
    data = load_scene_data(path)
    keys = ('near_plane', 'far_plane', 'ortho', 'fov', 'fz_ortho_world')

    def plain(v):
        return v if v is None or isinstance(v, (bool, int, float, str)) else [float(x) for x in v]
    REPORT['c18']['exported'] = {c['name']: {k: plain(c[k]) for k in keys if k in c}
                                 for c in data.get('camera_datas') or []}
    # cameras.describe ends '(C18; project settings ...)', cameras.declined_note
    # says '(C18 settings apply ...)'; material names such as S2R_C18_Far_Mat do not count
    REPORT['c18']['notes'] = [n for n in REPORT.get('fuzion_notes', []) if re.search(r'\(C18[; ]', n)]
    step('C18 cameras exported', True, json.dumps(REPORT['c18']['exported'], default=list))
    inspect_c20(build_dir, data)


def compiled_defines(build_dir):
    """The #define names of compiled/Shaders/compiled.inc (any line ending)."""
    path = os.path.join(build_dir, 'compiled', 'Shaders', 'compiled.inc')
    if not os.path.isfile(path):
        return None
    with open(path, encoding='utf-8', errors='replace') as f:
        return [line.split()[1] for line in f.read().splitlines() if line.startswith('#define ') and len(line.split()) > 1]


def inspect_c23(build_dir, scene_name):
    """C23: what the exported world's probe names (irradiance, radiance) and
    whether those files exist; whether the world shader draws the background
    colour (Armory's _EnvCol path) and whether any shader may sample a
    radiance map (the _Rad define)."""
    assets = os.path.join(build_dir, 'compiled', 'Assets')
    rec = REPORT['c23']
    path = next((os.path.join(assets, scene_name + e) for e in ('.json', '.arm')
                 if os.path.isfile(os.path.join(assets, scene_name + e))), None)
    if path is None:
        rec['exported'] = None
        return
    data = load_scene_data(path)
    world = next(iter(data.get('world_datas') or []), None) or {}
    probe = world.get('probe') or {}
    envmaps = os.path.join(assets, 'envmaps')

    def exists(name):
        return None if not name else any(os.path.isfile(os.path.join(envmaps, name + e)) for e in
                                         (('',) if os.path.splitext(name)[1] in ('.hdr', '.jpg', '.png')
                                          else ('', '.json', '.arm')))
    frag = os.path.join(build_dir, 'compiled', 'Shaders', f"World_{data.get('world_ref')}.frag.glsl")
    text = ''
    if os.path.isfile(frag):
        with open(frag, encoding='utf-8', errors='replace') as f:
            text = f.read()
    defines = compiled_defines(build_dir) or []
    rec['exported'] = {'world': world.get('name'), 'probe_irradiance': probe.get('irradiance'),
                       'probe_radiance': probe.get('radiance'), 'radiance_mipmaps': probe.get('radiance_mipmaps'),
                       'irradiance_exists': exists(probe.get('irradiance')),
                       'radiance_exists': exists(probe.get('radiance')),
                       'world_shader_background_colour': 'fragColor.rgb = backgroundCol;' in text,
                       'rad_define': '_Rad' in defines, 'irr_define': '_Irr' in defines}


C20_SUFFIX = '_fz_ortho'
C20_DEFINE = 'rp_fuzion_ortho_world'


def inspect_c20(build_dir, scene_data):
    """C20: what the export holds for the full-screen World pass: the world's
    shader contexts (World_<w>_data and shader_datas), the pass's vertex
    shader, the khafile define, and the extension's notes."""
    shaders = os.path.join(build_dir, 'compiled', 'Shaders')
    world = scene_data.get('world_ref')
    rec = {'world_ref': world, 'contexts': None, 'shader_datas_contexts': None}
    if world:
        for ext in ('.json', '.arm'):
            path = os.path.join(shaders, f'World_{world}_data{ext}')
            if os.path.isfile(path):
                d = load_scene_data(path)
                rec['contexts'] = [c.get('name') for c in d.get('contexts') or []]
                ortho = next((c for c in d.get('contexts') or [] if str(c.get('name', '')).endswith(C20_SUFFIX)), None)
                if ortho is not None:
                    rec['ortho_context'] = {k: ortho.get(k) for k in ('name', 'vertex_shader', 'fragment_shader',
                                                                       'depth_write', 'compare_mode', 'cull_mode',
                                                                       'vertex_elements')}
                    rec['ortho_context']['constants'] = [c.get('link') or c.get('name')
                                                         for c in ortho.get('constants') or []]
                break
    for ext in ('.json', '.arm'):
        path = os.path.join(shaders, 'shader_datas' + ext)
        if os.path.isfile(path):
            d = load_scene_data(path)
            rec['shader_datas_contexts'] = {s.get('name'): [c.get('name') for c in s.get('contexts') or []]
                                            for s in d.get('shader_datas') or []
                                            if str(s.get('name', '')).startswith('World_')}
            break
    rec['vertex_shaders'] = sorted(f for f in (os.listdir(shaders) if os.path.isdir(shaders) else [])
                                   if f.endswith(C20_SUFFIX + '.vert.glsl'))
    if rec['vertex_shaders']:
        with open(os.path.join(shaders, rec['vertex_shaders'][0]), encoding='utf-8') as f:
            rec['vertex_shader_text'] = f.read()
    khafile = os.path.join(os.path.dirname(build_dir), 'khafile.js')
    if not os.path.isfile(khafile):
        khafile = os.path.join(build_dir, '..', 'khafile.js')
    text = ''
    if os.path.isfile(khafile):
        with open(khafile, encoding='utf-8', errors='replace') as f:
            text = f.read()
    rec['khafile_define'] = f"'{C20_DEFINE}'" in text or f'"{C20_DEFINE}"' in text
    rec['khafile_found'] = os.path.isfile(khafile)
    rec['notes'] = [n for n in REPORT.get('fuzion_notes', []) if re.search(r'\(C20[; ]', n)]
    # Compositor flags (the post-processing scene: Armory's Vignette)
    inc = os.path.join(shaders, 'compiled.inc')
    if os.path.isfile(inc):
        with open(inc, encoding='utf-8', errors='replace') as f:
            itext = f.read()
        m = re.search(r'const float compoVignetteStrength = ([0-9.]+);', itext)
        rec['compositor'] = {'vignette_define': '#define _CVignette\n' in itext,
                             'vignette_strength': float(m.group(1)) if m else None,
                             'tone_standard': '#define _CToneStandard\n' in itext}
    winfo = (REPORT.get('s2r') or {}).get('world_info') or {}
    if winfo.get('kind') == 'env':
        rec['env_fixture'] = c20_env_fixture_record(build_dir, winfo)
    REPORT['c18']['c20_export'] = rec
    step('C20 World pass exported', True, json.dumps({k: v for k, v in rec.items() if k != 'vertex_shader_text'},
                                                       default=list))


def inspect_scene_arm(build_dir, scene_name):
    path = None
    for ext in ('.json', '.arm'):
        cand = os.path.join(build_dir, 'compiled', 'Assets', scene_name + ext)
        if os.path.isfile(cand):
            path = cand
            break
    if path is None:
        return {'found': False}
    data = load_scene_data(path)
    info = {'found': True, 'file': os.path.basename(path), 'objects': {}}

    def walk(objs):
        for o in objs or []:
            entry = {'type': o.get('type'), 'traits': [t.get('class_name') for t in o.get('traits', []) or []]}
            values = list((o.get('transform') or {}).get('values') or [])
            if len(values) == 16:  # row-major 4x4 (ArmoryExporter.write_matrix): translation in 3, 7, 11
                entry['loc'] = [round(float(values[i]), 5) for i in (3, 7, 11)]
            if o.get('anim'):
                entry['anim'] = {k: (len(v) if isinstance(v, list) else v) for k, v in o['anim'].items()
                                 if k in ('tracks', 'begin', 'end', 'has_delta')}
            if o.get('bone_actions'):
                entry['bone_actions'] = o['bone_actions']
            if o.get('object_actions'):
                entry['object_actions'] = o['object_actions']
            info['objects'][o.get('name')] = entry
            walk(o.get('children'))

    walk(data.get('objects'))
    info['has_physics_world'] = any('PhysicsWorld' in str(t) for t in data.get('traits', []) or [])
    info['scene_traits'] = [t.get('class_name') for t in data.get('traits', []) or []]
    return info


def inspect_actions(build_dir):
    """Check that baked animation actually moves (slotted-action regression check)."""
    result = {}
    assets = os.path.join(build_dir, 'compiled', 'Assets', 'meshes')
    if not os.path.isdir(assets):
        return result
    for f in sorted(os.listdir(assets)):
        if not f.startswith('action_') or not f.endswith(('.json', '.arm')):
            continue
        data = load_scene_data(os.path.join(assets, f))
        tracks = {}

        def walk(objs):
            for o in objs or []:
                for tr in (o.get('anim') or {}).get('tracks', []):
                    vals = list(tr.get('values') or [])
                    stride = 16 if tr.get('target') == 'transform' else 1
                    frames = [tuple(round(x, 4) for x in vals[i:i + stride]) for i in range(0, len(vals), stride)]
                    entry = {'frames': len(frames), 'distinct': len(set(frames))}
                    if stride == 16 and frames:
                        import math
                        # Bone rotation about its local X axis, read from the 4x4 local matrix.
                        angles = [math.atan2(m[9], m[5]) for m in frames]
                        entry['peak_x_angle'] = round(max(angles, key=abs), 3)
                    tracks[f"{o.get('name')}:{tr.get('target')}"] = entry
                walk(o.get('children'))

        walk(data.get('objects'))
        result[f] = {'tracks': tracks,
                     'tracks_with_motion': sum(1 for t in tracks.values() if t['distinct'] > 1),
                     'track_count': len(tracks)}
    return result


def check_transforms(scene_arm):
    """C12: each object's exported location equals its location in the scene.

    Exporting an armature's bone actions steps the scene through every action
    frame; stock Armory restores the frame only after all objects are
    written, so objects exported after the armature carry the pose of the last
    baked frame (PhysBox, authored at z = 4, came out at z = 0.94). After the
    export the scene is back on its own frame, so Blender's matrix_local is
    the reference."""
    problems, compared = [], {}
    for name, entry in (scene_arm.get('objects') or {}).items():
        ob = bpy.data.objects.get(name)
        if ob is None or 'loc' not in entry or entry.get('type') != 'mesh_object':
            continue
        want = [round(x, 5) for x in ob.matrix_local.to_translation()]
        compared[name] = {'exported': entry['loc'], 'scene': want}
        if any(abs(a - b) > 1e-4 for a, b in zip(entry['loc'], want)):
            problems.append(f'{name}: exported at {entry["loc"]}, scene has {want}')
    REPORT['transform_check'] = compared
    step('exported object transforms match the scene (C12)', bool(compared) and not problems,
         '; '.join(problems) if problems else f'{len(compared)} mesh objects at their scene positions')


def check_actions():
    """C2 regression: every baked bone action moves, with its authored peak angle."""
    expected = REPORT.get('rig', {}).get('authored_peak_angle', {})
    problems = []
    for f, a in REPORT.get('actions', {}).items():
        for name, angle in expected.items():
            if os.path.splitext(f)[0].endswith(f'_{name}'):
                arm_track = a['tracks'].get('Arm:transform', {})
                got = arm_track.get('peak_x_angle')
                if arm_track.get('distinct', 0) <= 1 or got is None or abs(got - angle) > 0.01:
                    problems.append(f'{name}: expected peak {angle} rad, got {got} ({arm_track.get("distinct")} distinct frames)')
    step('baked bone actions move as authored', not problems, '; '.join(problems) or None)


def classify_materials():
    by_mat = {}
    for w in REPORT['warnings'] + REPORT['errors']:
        by_mat.setdefault(w['material'], []).append(w['text'])
    # Warnings emitted outside material.parse still name the tree.
    for w in REPORT['warnings']:
        m = re.search(r'Node tree "([^"]+)"', w['text'])
        if m and w['material'] is None:
            by_mat.setdefault(m.group(1), []).append(w['text'])
    for idname, entry in REPORT['node_types'].items():
        if entry.get('status') != 'pending':
            continue
        mat = entry['material']
        msgs = by_mat.get(mat, [])
        if mat in MATERIAL_EXCEPTIONS:
            entry['status'] = 'export_exception'
            entry['detail'] = MATERIAL_EXCEPTIONS[mat].strip().splitlines()[-1]
        elif any('not supported' in t for t in msgs):
            entry['status'] = 'unsupported'
            entry['detail'] = msgs
        elif msgs:
            entry['status'] = 'accepted_with_warnings'
            entry['detail'] = msgs
        else:
            entry['status'] = 'accepted'


def compile_krom(build_dir):
    """Runs khamake exactly as Armory's make.compile() does for a Krom Play build."""
    import subprocess
    import arm.utils
    import arm.make_state as state
    fp = arm.utils.get_fp()
    node, khamake = arm.utils.get_node_path(), arm.utils.get_khamake_path()
    haxe = arm.utils.get_haxe_path()
    if ARGS.node:
        node = os.path.abspath(ARGS.node)
    if ARGS.kha:
        khamake = os.path.join(os.path.abspath(ARGS.kha), 'make')
    if ARGS.haxe:
        haxe = os.path.abspath(ARGS.haxe)
    missing = [p for p in (node, khamake + '.js', haxe) if not os.path.exists(p)]
    if missing:
        step('khamake compile (Krom)', False, 'toolchain missing: ' + ', '.join(missing))
        return False
    state.export_gapi = arm.utils.get_gapi()
    cmd = [node, khamake, arm.utils.get_kha_target('krom'), '-g', state.export_gapi,
           '--shaderversion', '330', '--to', arm.utils.build_dir() + '/debug']
    if ARGS.haxe:
        cmd += ['--haxe', os.path.abspath(ARGS.haxe)]
    if ARGS.stand_in_tools:
        cmd += stand_in_tool_args()
    log_path = os.path.join(OUT, 'khamake.log')
    t = time.time()
    with open(log_path, 'w', encoding='utf-8') as log:
        log.write(' '.join(cmd) + '\n\n')
        log.flush()
        try:
            rc = subprocess.run(cmd, cwd=fp, stdout=log, stderr=subprocess.STDOUT, timeout=1800).returncode
        except subprocess.TimeoutExpired:
            rc = 'timeout'
    krom_js = os.path.join(fp, arm.utils.build_dir(), 'debug', 'krom', 'krom.js')
    ok = rc == 0 and os.path.isfile(krom_js)
    REPORT['compile'] = {'command': cmd, 'returncode': rc, 'seconds': round(time.time() - t, 1),
                         'krom_js': os.path.isfile(krom_js), 'log': log_path,
                         'fuzion_markers': krom_js_markers(krom_js),
                         'iron_source': krom_runner.iron_source(
                             os.path.join(fp, arm.utils.build_dir(), 'debug', 'project-krom.hxml'), SDK),
                         'shader_files': sorted(f for f in os.listdir(os.path.dirname(krom_js))
                                                if not f.endswith(('.js', '.map', '.arm', '.json')))
                         if os.path.isdir(os.path.dirname(krom_js)) else []}
    if not ok:
        with open(log_path, encoding='utf-8', errors='replace') as f:
            REPORT['compile']['log_tail'] = f.read()[-4000:]
    step('khamake compile (Krom)', ok, None if ok else f'returncode {rc}, see {log_path}')
    return ok


STAND_IN_TOOL = os.path.join(FUZION_REPO, 'tools', 'tests', 'headless_krom', 'stand_in_tool.py')


def stand_in_tool_args():
    """khamake options that replace krafix, kraffiti and the ogg encoder with
    stand_in_tool.py (shell wrappers: khamake spawns these without a shell)."""
    if os.name == 'nt':
        raise RuntimeError('--stand-in-tools needs a POSIX shell (Linux or macOS)')
    d = os.path.join(OUT, 'stand-in-tools')
    os.makedirs(d, exist_ok=True)
    paths = {}
    for tool in ('krafix', 'kraffiti', 'ogg'):
        p = os.path.join(d, tool)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(f'#!/bin/sh\nexec "{sys.executable}" -I "{STAND_IN_TOOL}" {tool} "$@"\n')
        os.chmod(p, 0o755)
        paths[tool] = p
    HARNESS_NOTES.append('compiled with stand-in shader/image/sound tools: the build is for --headless only')
    return ['--krafix', paths['krafix'], '--kraffiti', paths['kraffiti'],
            '--ogg', paths['ogg'] + ' {in} -o {out} --quiet']


def krom_js_markers(krom_js):
    """Which Fuzion runtime patches the compiled krom.js contains."""
    text = krom_runner.read_text(krom_js)
    return {'c10_json_typed_arrays': 'parseJsonSceneRaw' in text} if text else {}


def f32(x):
    import struct
    return struct.unpack('<f', struct.pack('<f', float(x)))[0]


def exported_irradiance(build_dir):
    """The world's exported spherical-harmonics coefficients (JSON or .arm), or None."""
    env = os.path.join(build_dir, 'compiled', 'Assets', 'envmaps')
    if not os.path.isdir(env):
        return None, None
    for f in sorted(os.listdir(env)):
        if f.endswith(('_irradiance.json', '_irradiance.arm')):
            data = load_scene_data(os.path.join(env, f))
            return f, list(data.get('irradiance') or [])
    return None, None


# Seconds after Krom starts at which the GPU it renders on is sampled (Windows).
GPU_SAMPLE_AFTER_S = 1.5
# Long enough for the GPU sample (nvidia-smi, then 3 one-second counter samples)
# to fit inside the measured window; the plan's minimum is 4 s and 300 frames.
PERF_SECONDS = 8.0
PERF_WARMUP_SECONDS = 2.0


def probe_args(probe_json, capture):
    """FuzionProbe's arguments for this phase (engine/haxe/FuzionProbe.hx)."""
    if ARGS.phase.startswith('gameplay'):
        return ['--fuzion-probe=' + probe_json, '--fuzion-capture=' + capture]
    args = ['--fuzion-capture=' + capture]
    if phase_has_states():
        args.append('--fuzion-states=' + STATES_FILE)
    if ARGS.phase.startswith('perf_'):
        args += [f'--fuzion-perf-seconds={PERF_SECONDS:g}', f'--fuzion-warmup-seconds={PERF_WARMUP_SECONDS:g}']
    return args


def done_file(probe_json, capture):
    if ARGS.phase.startswith('gameplay'):
        return probe_json
    if phase_has_states():
        return capture + '.states.json'
    if ARGS.phase.startswith('perf_'):
        return capture + '.perf.json'
    return capture


def write_states_file(build_dir):
    """The probe's states, as a blob next to krom.js (loaded with Iron's Data.getBlob)."""
    path = os.path.join(build_dir, 'debug', 'krom', STATES_FILE)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(REPORT['states_spec'], f, indent=1)
    REPORT['states_file'] = path


def held_frame(build_dir):
    """The exported track values of the bone the pose_held state holds: the
    reference for the runtime pose (frame number, and rotation about the
    bone's X axis, atan2(row 2 col 1, row 1 col 1) of the row-major matrix)."""
    import math
    assets = os.path.join(build_dir, 'compiled', 'Assets', 'meshes')
    for f in sorted(os.listdir(assets)) if os.path.isdir(assets) else []:
        if not (f.startswith('action_') and STATE_HOLD['action'] in f):
            continue
        data = load_scene_data(os.path.join(assets, f))
        stack = list(data.get('objects') or [])
        while stack:
            o = stack.pop()
            stack += list(o.get('children') or [])
            if o.get('name') != STATE_HOLD['bone']:
                continue
            for tr in (o.get('anim') or {}).get('tracks', []):
                if tr.get('target') != 'transform':
                    continue
                vals, frames, k = list(tr.get('values') or []), list(tr.get('frames') or []), STATE_HOLD['frame_index']
                m = vals[k * 16:(k + 1) * 16]
                if len(m) < 16:
                    return {'file': f, 'error': f'track has {len(vals) // 16} frames'}
                return {'file': f, 'frame_index': k, 'frame_number': frames[k] if k < len(frames) else None,
                        'frames': len(frames), 'first_frame': frames[0] if frames else None,
                        'angle_x': math.atan2(m[9], m[5]), 'matrix': m}
    return {'error': f'no exported action named like {STATE_HOLD["action"]} with a track for bone {STATE_HOLD["bone"]}'}


def read_ppm_rgb(path):
    import numpy as np
    with open(path, 'rb') as f:
        data = f.read()
    parts, pos = [], 0
    while len(parts) < 4:
        while data[pos:pos + 1].isspace():
            pos += 1
        start = pos
        while not data[pos:pos + 1].isspace():
            pos += 1
        parts.append(data[start:pos])
    w, h = int(parts[1]), int(parts[2])
    return np.frombuffer(data[pos + 1:pos + 1 + w * h * 3], dtype=np.uint8).reshape(h, w, 3)


def evaluate_states(prefix, run, capture, images):
    """One step per state: the runtime holds the requested values (and, in
    Krom, the state's capture differs from the authored one)."""
    import math
    spec = REPORT.get('states_spec') or {}
    rep_ = run.get('states')
    end = run_end_text(run)
    if rep_ is None:
        step(prefix + 'probe states recorded', False, f'no {os.path.basename(capture)}.states.json; ' + end)
        return
    step(prefix + 'probe states recorded', not rep_.get('error') and len(rep_.get('states') or []) == len(spec.get('states') or []),
         rep_.get('error') or f"{len(rep_.get('states') or [])} of {len(spec.get('states') or [])} states")
    by_name = {r['name']: r for r in rep_.get('states') or []}
    hold = REPORT.get('state_hold') or {}
    base = None
    if images and by_name.get('authored', {}).get('capture'):
        try:
            base = read_ppm_rgb(by_name['authored']['capture'])
        except OSError:
            base = None
    for st in spec.get('states') or []:
        name = st['name']
        r = by_name.get(name)
        if r is None:
            step(f'{prefix}state {name}', False, NOT_REACHED + end)
            continue
        problems = list(r.get('problems') or [])
        notes = []
        for obj, want in (st.get('objects') or {}).items():
            got = (r.get('objects') or {}).get(obj)
            if got is None:
                problems.append(f'{obj}: not reported')
                continue
            if 'loc' in want and any(abs(a - b) > 1e-4 for a, b in zip(got['world_loc'], want['loc'])):
                problems.append(f"{obj}: at {got['world_loc']}, requested {want['loc']}")
            if 'rot' in want and abs(sum(a * b for a, b in zip(got['rot'], want['rot']))) < 1 - 1e-6:
                problems.append(f"{obj}: rotation {got['rot']}, requested {want['rot']}")
            notes.append(f'{obj} moved')
        for light, want in (st.get('lights') or {}).items():
            got = (r.get('lights') or {}).get(light)
            if got is None:
                problems.append(f'{light}: not reported')
                continue
            if 'color' in want and any(abs(a - f32(b)) > 1e-6 for a, b in zip(got['color'], want['color'])):
                problems.append(f"{light}: colour {got['color']}, requested {want['color']}")
            if 'strength_scale' in want:
                exp = got['authored_strength'] * want['strength_scale']
                if not math.isclose(got['strength'], exp, rel_tol=1e-5, abs_tol=1e-9):
                    problems.append(f"{light}: strength {got['strength']}, expected {exp}")
            notes.append(f'{light} colour/strength set')
        for obj, want in (st.get('actions') or {}).items():
            got = (r.get('actions') or {}).get(obj) or {}
            if got.get('error') or not got:
                problems.append(f"{obj}: {got.get('error') or 'no bone report'}")
                continue
            if got.get('frame_index') != want['frame_index'] or not got.get('paused'):
                problems.append(f"{obj}: frame index {got.get('frame_index')} (paused {got.get('paused')}), "
                                f"requested {want['frame_index']}")
            ref = hold.get('angle_x')
            if ref is None:
                problems.append(f"no exported reference pose: {hold.get('error')}")
            elif not isinstance(got.get('angle_x'), (int, float)):
                problems.append(f"{obj}: bone {want['bone']} has no finite rotation "
                                f"(angle {got.get('angle_x')!r}; NaN reads back as null)")
            elif abs(got['angle_x'] - ref) > 1e-4:
                problems.append(f"{obj}: bone {want['bone']} at {got['angle_x']:.5f} rad, exported frame "
                                f"{want['frame_index']} holds {ref:.5f} rad")
            else:
                notes.append(f"bone {want['bone']} held at {got['angle_x']:.4f} rad = exported frame {want['frame_index']}")
        if images and name != 'authored':
            path = r.get('capture')
            if not path or not os.path.isfile(path) or base is None:
                problems.append('no capture for this state or for the authored state')
            else:
                img = read_ppm_rgb(path)
                changed = float((img != base).any(axis=2).mean()) * 100 if img.shape == base.shape else 100.0
                r['changed_pixels_pct'] = round(changed, 3)
                # 'same_as_authored' is declared by the scene (C20 open views:
                # the camera moved along its own plane, the move itself
                # checked above; infogroups: a light no node sees)
                good, text = krom_runner.state_image_verdict(changed, (REPORT.get('state_images') or {}).get(name))
                (notes if good else problems).append(text)
        step(f'{prefix}state {name}', not problems, '; '.join(problems) if problems else ('; '.join(notes) or 'captured'))


def evaluate_light_uniforms(prefix, hk):
    """Lit-node scenes, headless: the light uniforms the game uploaded when it
    saved each state's capture hold every visible point and spot light of
    that state, at its position and with its colour (Fuzion C14: with an
    orthographic camera and the shadow-map atlas, Iron culled them all, so
    the frames showed the sun only and the moved or recoloured lights never
    reached the shader)."""
    want = (REPORT.get('s2r') or {}).get('states') or {}
    snaps = {}
    for s in hk.get('uniform_snapshots') or []:
        parts = os.path.basename(s.get('file') or '').split('.')
        if len(parts) >= 4 and parts[-1] == 'ppm':
            snaps[parts[-2]] = s.get('uniforms') or {}
    problems, notes, scale = [], [], {}
    for state in ['authored'] + [n for n in want if n != 'authored']:
        lights = [l for l in want.get(state) or [] if l['kind'] in ('POINT', 'SPOT') and l['energy'] > 0]
        u = snaps.get(state)
        if u is None:
            problems.append(f'{state}: no uniform snapshot for its capture')
            continue
        if 'pointPos' in u and 'fzLightCount' not in u:
            # Armory's single-light mode (_SinglePoint): one point or spot light
            # in pointPos and pointCol
            count = 1
            recs = [(u.get('pointPos') or [], u.get('pointCol') or [])]
        elif 'fzLightCount' in u:
            count = int((u.get('fzLightCount') or [0])[0])
            arr = u.get('lightsArray') or []
            recs = [(arr[i * 12:i * 12 + 3], arr[i * 12 + 4:i * 12 + 7]) for i in range(min(count, len(arr) // 12))]
        elif not lights:
            count, recs = 0, []  # sun only: no point or spot light uniform
        else:
            problems.append(f'{state}: neither fzLightCount nor pointPos was uploaded')
            continue
        if count != len(lights):
            problems.append(f'{state}: {count} point/spot lights uploaded, the state has {len(lights)}')
        for l in lights:
            rec = next((r for r in recs if len(r[0]) == 3 and max(abs(a - b) for a, b in zip(r[0], l['position'])) < 1e-3), None)
            if rec is None:
                problems.append(f"{state}: {l['name']} not uploaded at {[round(x, 4) for x in l['position']]}")
                continue
            want_col = [c * l['energy'] for c in l['color']]
            k = [g / w for g, w in zip(rec[1], want_col) if abs(w) > 1e-6]
            if state == 'authored':
                scale[l['name']] = sum(k) / len(k) if k else None
            elif scale.get(l['name']):
                exp = [w * scale[l['name']] for w in want_col]
                if any(abs(g - e) > 1e-4 * max(1.0, abs(e)) for g, e in zip(rec[1], exp)):
                    problems.append(f"{state}: {l['name']} colour {[round(x, 5) for x in rec[1]]}, "
                                    f"expected {[round(x, 5) for x in exp]}")
        notes.append(f'{state} {count}')
    step(prefix + 'uploaded light uniforms match every state (C14)', not problems,
         '; '.join(problems) if problems else 'point/spot lights uploaded per state: ' + ', '.join(notes))


def evaluate_perf(prefix, run):
    perf = run.get('perf')
    if not perf:
        step(prefix + 'frame times measured (VSync off)', False, 'no perf report; ' + run_end_text(run))
        return
    import gpu_info
    gpu = gpu_info.summary(run.get('gpu')) if run.get('kind') == 'krom' else 'headless run (simulated 1/60 s frames)'
    ok = perf.get('frames', 0) >= 300
    step(prefix + 'frame times measured (VSync off)', ok,
         f"{perf.get('frames')} frames over {perf.get('seconds')} s at {perf.get('width')}x{perf.get('height')}: "
         f"mean {perf.get('mean_ms', 0):.3f} ms, p50 {perf.get('p50_ms', 0):.3f}, p95 {perf.get('p95_ms', 0):.3f}, "
         f"p99 {perf.get('p99_ms', 0):.3f}, max {perf.get('max_ms', 0):.3f} ms; GPU: {gpu}")


def run_krom():
    """Starts the compiled game in Krom with the probe arguments and collects its results.

    Krom runs in a fresh folder inside the phase's results, not in the SDK's
    Krom folder as Armory's Play does: on Windows, Krom writes script
    exceptions to stderr.txt in its working folder, and its console output
    never reaches a redirected log (Kinc logs with WriteConsoleW), so the probe
    also writes everything the game logs to <probe>.log. Nothing is written
    into the SDK.
    """
    import arm.utils
    fp = arm.utils.get_fp()
    _, krom_path = arm.utils.krom_paths()
    build_dir = os.path.join(fp, arm.utils.build_dir())
    path = os.path.join(build_dir, 'debug', 'krom')
    gameplay = ARGS.phase.startswith('gameplay')
    probe_json = os.path.join(OUT, 'probe.json')
    capture = os.path.join(OUT, 'capture.ppm')
    probe_log = (probe_json if gameplay else capture) + '.log'
    progress_json = (probe_json if gameplay else capture) + '.progress.json'
    cwd = os.path.join(OUT, 'krom-cwd')
    # OUT is emptied at the start of each phase, so cwd starts empty.
    cmd = [krom_path, path, path + '-resources'] + probe_args(probe_json, capture)
    log_path = os.path.join(OUT, 'krom.log')
    if ARGS.phase.startswith('perf_'):
        # Sample the GPU inside the probe's frame-time window, not during loading or warm-up.
        def window_open():
            return (krom_runner.read_json(progress_json) or {}).get('last_event') == 'timing started'
        proc = krom_runner.run(cmd, cwd, log_path, ARGS.run_timeout, done_file=done_file(probe_json, capture),
                               gpu_sample_after=ARGS.run_timeout, gpu_sample_ready=window_open)
    else:
        proc = krom_runner.run(cmd, cwd, log_path, ARGS.run_timeout, done_file=done_file(probe_json, capture),
                               gpu_sample_after=GPU_SAMPLE_AFTER_S)
    rc, stderr_txt = proc['returncode'], proc['stderr_txt']
    errors = krom_runner.script_errors(log_path, stderr_txt)
    game_log = krom_runner.read_text(probe_log) or krom_runner.read_text(log_path)
    run = {'kind': 'krom', 'command': cmd, 'cwd': cwd, 'returncode': rc, 'seconds': proc['seconds'], 'log': log_path,
           'end': krom_runner.describe_returncode(rc), 'crashed': krom_runner.crashed(rc),
           'progress': krom_runner.read_json(progress_json),
           'probe_log': probe_log if os.path.isfile(probe_log) else None,
           'probe_lines': krom_runner.probe_lines(log_path, probe_log)[:200],
           'asset_errors': krom_runner.asset_errors(game_log)[:50],
           'last_log_lines': krom_runner.last_lines(probe_log if os.path.isfile(probe_log) else log_path),
           'script_errors': errors[:6000],
           'c10_signature': bool(krom_runner.C10_SIGNATURE.search(errors)),
           'capture': capture if os.path.isfile(capture) else None,
           'gpu': proc.get('gpu')}
    for key, f in (('probe', probe_json), ('frame_timings', capture + '.json'), ('capture_diag', capture + '.diag.json'),
                   ('states', capture + '.states.json'), ('perf', capture + '.perf.json')):
        if os.path.isfile(f):
            run[key] = krom_runner.read_json(f)
    REPORT['run'] = run
    first_error_line = krom_runner.first_error_line(errors) or None
    started = 'FUZION_PROBE start' in '\n'.join(run['probe_lines'])
    why = f'{run_end_text(run)}; no probe output'
    if first_error_line:
        why += f'; script exception: {first_error_line}'
    elif run['asset_errors']:
        why += '; files the game could not load: ' + ', '.join(u for u, _ in run['asset_errors'][:8])
    elif run['last_log_lines']:
        why += f'; last log line: {run["last_log_lines"][-1][:200]} (see {probe_log})'
    else:
        why += f', see {log_path}'
    step('Krom run (game started, probe active)', started, None if started else why)
    step('runtime: no script exceptions', not errors,
         None if not errors else (first_error_line or '') + f' (full text: {stderr_txt} / {log_path})')
    if gameplay:
        evaluate_gameplay('runtime: ', run, probe_json, build_dir)
    ok, detail = frame_captured_result(run)
    step('runtime: frame captured', ok, detail)
    if phase_has_states():
        evaluate_states('runtime: ', run, capture, images=True)
    if ARGS.phase.startswith('perf_'):
        evaluate_perf('runtime: ', run)
    # The probe ends every run itself (Krom.requestShutdown): from Level2 in
    # gameplay phases, after --fuzion-seconds in capture-only phases. Any other
    # end (a native crash, the runner's timeout) leaves the run unfinished.
    step('runtime: Krom quit by itself (exit code 0)', rc == 0,
         None if rc == 0 else run_end_text(run))
    return started


# The gameplay checks FuzionProbe reports (engine/haxe/FuzionProbe.hx, runStep).
PROBE_CHECKS = ('character_movement', 'traits_keyboard', 'object_animation', 'skeletal_animation',
                'logic_keyboard_spawn', 'physics_fall', 'logic_gamepad_impulse')
NOT_REACHED = 'not reached: '


def run_end_text(run):
    """How a run ended and how far the probe got: the detail for a step whose
    runtime assertion never executed."""
    if run.get('kind') == 'headless':
        end = (f"the headless run stopped ({run['stopped']})" if run.get('stopped')
               else 'the headless run ended when the game quit') + f" after {run.get('frames')} frames"
    else:
        rc = run.get('returncode')
        desc = krom_runner.describe_returncode(rc)
        end = f'Krom was {desc}' if isinstance(rc, str) or desc.startswith('killed') else f'Krom ended with {desc}'
        if run.get('seconds') is not None:
            end += f" after {run['seconds']} s"
    parts = [end]
    p = run.get('progress')
    if p:
        text = (f"the probe's last progress report: {p.get('frames')} frames, game time {p.get('game_time_s')} s, "
                f"{p.get('real_time_s')} s after its first frame")
        if p.get('steps'):
            text += f", {p.get('step')} of {p.get('steps')} steps done"
        if p.get('last_event'):
            text += f", last event: {p['last_event']}"
        parts.append(text)
    else:
        parts.append('the probe wrote no progress report')
    last = (run.get('last_log_lines') or [None])[-1]
    if last:
        parts.append(f'last log line: {last[:160]}')
    return '; '.join(parts)


def frame_captured_result(run):
    """(passed, detail) of 'runtime: frame captured' (krom_runner.frame_captured_verdict;
    REPORT['uniform_frame_expected'] is declared by the C20 open views)."""
    detail = capture_detail(run)
    ok, note = krom_runner.frame_captured_verdict(run.get('capture') is not None, run.get('capture_diag'),
                                                  REPORT.get('uniform_frame_expected'))
    if note:
        detail = (note + ': ' + detail.split(': ', 1)[-1]) if ok else f'{detail}; {note}'
    return ok, detail


def capture_detail(run):
    diag = run.get('capture_diag') or {}
    if run.get('capture') is None:
        return 'no capture written; ' + run_end_text(run)
    if not diag:
        return None
    text = (f"{diag.get('width')}x{diag.get('height')}, attempt {diag.get('attempts')}, "
            f"rgba min {diag.get('min_rgba')} max {diag.get('max_rgba')} mean {diag.get('mean_rgba')}, "
            f"read-back test {diag.get('readback_test')}")
    rb, r4 = diag.get('row_bytes'), diag.get('row_bytes_4px')
    if rb:
        text += f"; Krom copies {rb.get('copied')} bytes per {rb.get('width')}-pixel row (tight: {rb.get('tight')})"
    if r4:
        text += (f", {r4.get('copied')} per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by "
                 f"{r4.get('getpixels_overrun_4x4')} bytes: C13)")
    return ('uniform frame (nothing rendered or read back): ' + text) if diag.get('uniform') else text


def evaluate_gameplay(prefix, run, probe_json, build_dir):
    """Steps for the probe's gameplay results (real Krom or headless).

    Every check the probe makes is listed, also when the run ended before the
    probe got to it: such a step fails with "not reached" and how the run
    ended. A check the probe made before the run ended counts: its result is
    taken from the progress report when the final result file is missing."""
    lines = '\n'.join(run['probe_lines'])
    probe = run.get('probe') or {}
    progress = run.get('progress') or {}
    end = run_end_text(run)
    ok = 'FUZION_PROBE logic:init' in lines
    step(prefix + 'logic nodes On Init', ok, None if ok else 'no "FUZION_PROBE logic:init" line; ' + end)
    ok = 'FUZION_PROBE input:mouse' in lines
    step(prefix + 'mouse -> logic node', ok,
         None if ok else 'no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); ' + end)
    checks = probe.get('checks') if probe else progress.get('checks')
    by_id = {c['id']: c for c in (checks or [])}
    for cid in list(PROBE_CHECKS) + [c for c in by_id if c not in PROBE_CHECKS]:
        c = by_id.get(cid)
        if c is None:
            step(f'{prefix}{cid}', False, NOT_REACHED + end)
        else:
            step(f'{prefix}{cid}', c['ok'], None if c['ok'] else c['description'])
    ok = os.path.isfile(probe_json + '.level2.json')
    step(prefix + 'scene transition to Level2', ok,
         None if ok else f'no Level2 report ({os.path.basename(probe_json)}.level2.json); ' + end)
    irr_file, irr_expected = exported_irradiance(build_dir)
    if irr_file:
        got = probe.get('world_irradiance') if probe else progress.get('world_irradiance')
        problems = irradiance_problems(irr_file, irr_expected, got)
        if got is None:
            problems = [problems[0] + '; ' + end]
        REPORT.setdefault('irradiance_check', {})[prefix.strip(': ')] = {
            'file': irr_file, 'exported': irr_expected, 'runtime': got}
        step(prefix + 'world irradiance equals the exported SH coefficients', not problems,
             f'{irr_file}: 27 coefficients + padding' if not problems else '; '.join(problems))


def irradiance_problems(irr_file, irr_expected, got):
    import math
    if got is None:
        return ['the probe reported no world irradiance']
    if len(got) != 28:
        return [f'{len(got)} floats at runtime, expected 28']
    if len(irr_expected) < 27:
        return [f'{irr_file} holds {len(irr_expected)} coefficients']
    for i in range(27):
        if not math.isclose(got[i], f32(irr_expected[i]), rel_tol=1e-6, abs_tol=1e-12):
            return [f'coefficient {i}: runtime {got[i]}, file {irr_expected[i]}']
    if got[27] != 0:
        return [f'padding float is {got[27]}']
    return []


HEADLESS_RUNNER = os.path.join(FUZION_REPO, 'tools', 'tests', 'headless_krom', 'headless_krom.js')


def run_headless():
    """Runs the compiled krom.js under Node.js with a stand-in Krom (no GPU).

    Shows whether scene loading, traits, logic nodes, input, physics,
    animation and the scene switch work at the JavaScript level, and every
    file the game asks for. Rendering is not modelled: no frame is checked.
    """
    import subprocess
    import arm.utils
    build_dir = os.path.join(arm.utils.get_fp(), arm.utils.build_dir())
    path = os.path.join(build_dir, 'debug', 'krom')
    node = os.path.abspath(ARGS.node) if ARGS.node else arm.utils.get_node_path()
    gameplay = ARGS.phase.startswith('gameplay')
    out = os.path.join(OUT, 'headless')
    os.makedirs(out, exist_ok=True)
    probe_json = os.path.join(out, 'probe.json')
    capture = os.path.join(out, 'capture.ppm')
    report_path = os.path.join(out, 'report.json')
    cmd = [node, HEADLESS_RUNNER, path, report_path, '--frames', '1800', '--seconds', '300', '--'] + \
        probe_args(probe_json, capture)
    log_path = os.path.join(out, 'headless.log')
    with open(log_path, 'w', encoding='utf-8') as log:
        log.write(' '.join(cmd) + '\n\n')
        log.flush()
        try:
            rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, timeout=600).returncode
        except subprocess.TimeoutExpired:
            rc = 'timeout'
    hk = {}
    if os.path.isfile(report_path):
        with open(report_path, encoding='utf-8') as f:
            hk = json.load(f)
    probe_log = (probe_json if gameplay else capture) + '.log'
    run = {'kind': 'headless', 'command': cmd, 'returncode': rc, 'log': log_path, 'report': report_path,
           'probe_lines': krom_runner.probe_lines(log_path, probe_log)[:200],
           'frames': hk.get('frames'), 'stopped': hk.get('stopped'),
           'shutdown_requested': hk.get('shutdown_requested'),
           'progress': krom_runner.read_json((probe_json if gameplay else capture) + '.progress.json'),
           'native_errors': hk.get('native_errors', []), 'row_pitch_align': hk.get('row_pitch_align'),
           'missing_files': hk.get('missing_files', []), 'exceptions': hk.get('exceptions', []),
           'unimplemented_krom_calls': hk.get('unimplemented', []),
           'draw_calls': (hk.get('krom_calls') or {}).get('drawIndexedVertices', 0)}
    errors = '\n'.join(run['exceptions'])
    run['script_errors'] = errors[:6000]
    run['c10_signature'] = bool(krom_runner.C10_SIGNATURE.search(errors))
    if os.path.isfile(probe_json):
        run['probe'] = krom_runner.read_json(probe_json)
    REPORT['headless'] = run
    started = 'FUZION_PROBE start' in '\n'.join(run['probe_lines'])
    first = krom_runner.first_error_line(errors) or None
    why = f"returncode {rc}; {run_end_text(run)}"
    if first:
        why += f'; script exception: {first}'
    if run['missing_files']:
        why += '; missing files: ' + ', '.join(run['missing_files'][:8])
    step('headless: game started (probe active)', started, why if not started else f"{run['frames']} frames")
    step('headless: no script exceptions', not errors, first)
    step('headless: every file the game requested exists', not run['missing_files'],
         ', '.join(run['missing_files'][:20]) or None)
    # Fuzion C13: a render-target read whose copy (RowPitch * height bytes on
    # Direct3D 11) does not fit its buffer corrupts the native Krom's heap.
    step('headless: render-target pixel reads fit their buffers (C13)', not run['native_errors'],
         None if not run['native_errors'] else
         f"{run['native_errors'][0]} (rows padded to {run['row_pitch_align']} bytes, as Direct3D 11 drivers do; "
         'Krom would corrupt its heap here)')
    # Iron's RenderPath draws nothing until every shader it started loading
    # has loaded (RenderPath.ready). A shader file that never arrives leaves
    # every frame undrawn: a black window in Krom, with no exception.
    step('headless: the render path draws (draw calls issued)', run['draw_calls'] > 0,
         f"{run['draw_calls']} indexed draws in {run['frames']} frames" if run['draw_calls'] else
         f"no draw call in {run['frames']} frames: Iron's render path never became ready "
         '(a shader or other file it loads did not arrive)')
    if gameplay:
        evaluate_gameplay('headless: ', run, probe_json, build_dir)
    for key, f in (('states', capture + '.states.json'), ('perf', capture + '.perf.json')):
        if os.path.isfile(f):
            run[key] = krom_runner.read_json(f)
    if phase_has_states():
        evaluate_states('headless: ', run, capture, images=False)
    if (REPORT.get('s2r') or {}).get('states') and (REPORT.get('s2r') or {}).get('shaders'):
        evaluate_light_uniforms('headless: ', hk)
    if ARGS.phase.startswith('perf_'):
        evaluate_perf('headless: ', run)
    return started


# Phases exported only (no probe, no khamake build, no run)
EXPORT_ONLY_PREFIXES = ('identity_', 'info_fallback_', 'info_session_', 'groups_s2r_', 'f3_')


def record_group_properties(before, blend):
    """D26 requirement 6: the export writes no light-group property and
    leaves the .blend file as saved. On stock Blender (the stand-in
    properties nothing else writes) any change fails the step; Goo Engine's
    own handlers may resync its stored bits while Armory exports, so there
    the stored bits are recorded, and the names, flags and file must still
    not change."""
    props_before, hash_before = before
    props_after, hash_after = info_group_properties(), file_sha256(blend)
    goo = hasattr(bpy.types, 'ShaderNodeShaderInfo')
    same_names = {k: v for k, v in props_before.items() if k != 'stored'} == \
        {k: v for k, v in props_after.items() if k != 'stored'}
    same_bits = props_before['stored'] == props_after['stored']
    ok = hash_before == hash_after and same_names and (same_bits or goo)
    REPORT['group_properties'] = {'before': props_before, 'after': props_after, 'blend_sha256': [hash_before, hash_after],
                                  'names_and_flags_unchanged': same_names, 'stored_bits_unchanged': same_bits,
                                  'goo_engine': goo}
    detail = (f'.blend {"unchanged" if hash_before == hash_after else "CHANGED"} ({hash_before[:12]}); names and flags '
              f'{"unchanged" if same_names else "CHANGED"}; stored bits {"unchanged" if same_bits else "changed"}'
              + (' (recorded only: Goo Engine resyncs them itself)' if goo and not same_bits else ''))
    step(GROUP_UNCHANGED_STEP, ok, detail)


GROUP_UNCHANGED_STEP = 'export leaves the light-group properties and the .blend unchanged (D26)'


def main():
    try:
        check_icons()
        register_armory()
        hook_armory()
        record_sdk_identity()
        if ARGS.phase.startswith('gameplay'):
            ui_draw_check()
            build_gameplay_scene('Deferred' if ARGS.phase == 'gameplay_deferred' else 'Forward')
        elif ARGS.phase == 'npr_twirl':
            build_twirl_scene()
        elif ARGS.phase == 'lit_transfer':
            build_transfer_scene()
        elif ARGS.phase == 'lit_states':
            build_states_scene()
        elif ARGS.phase.startswith('perf_lights_'):
            build_perf_scene(int(ARGS.phase.rsplit('_', 1)[1]))
        elif ARGS.phase.startswith('perf_cull_'):
            build_perf_cull_scene(ARGS.phase[len('perf_cull_'):])
        elif ARGS.phase.startswith('perf_world_'):
            view, renderer, mode = ARGS.phase[len('perf_world_'):].rsplit('_', 2)
            build_perf_world_scene(view, renderer, mode)
        elif ARGS.phase.startswith('perf_info_'):
            n, renderer, mode = ARGS.phase[len('perf_info_'):].split('_')
            build_perf_info_scene(int(n), renderer, mode)
        elif ARGS.phase.startswith('identity_'):
            _, lights, renderer = ARGS.phase.split('_')
            build_identity_scene(lights, renderer)
        elif is_s2r_phase():
            _, _, lights, renderer = ARGS.phase.split('_')
            build_s2r_scene(lights, renderer)
        elif ARGS.phase.startswith('info_fallback_'):
            build_info_fallback_scene(ARGS.phase.rsplit('_', 1)[1])
        elif ARGS.phase in INFO_GROUP_SESSION_PHASES:
            build_s2r_scene('infogroups', 'forward')  # the same scene, another Blender session (D26)
        elif ARGS.phase.startswith('groups_s2r_'):
            build_groups_s2r_scene(ARGS.phase.rsplit('_', 1)[1])
        elif ARGS.phase.startswith('f3_'):
            f3_checks.build_scene(ARGS.phase)
        else:
            build_material_scene()
        record_armory_render_settings()
        blend = os.path.join(OUT, 'project', 'fuzion_baseline.blend')
        os.makedirs(os.path.dirname(blend), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=blend)
        import arm.utils
        arm.utils.check_default_props()  # project name now taken from the .blend name
        if ARGS.phase != 'materials' and not ARGS.phase.startswith(EXPORT_ONLY_PREFIXES):
            install_probe_source()
        step('build + save test scene', True, blend)
        group_before = (info_group_properties(), file_sha256(blend)) if GROUP_SCENE[0] else None
        if ARGS.phase.startswith('f3_'):
            f3_checks.before_main_export(ARGS.phase)  # the clean-start controls (A3, A10b-ctl)

        attempts = 0
        while True:
            attempts += 1
            try:
                build_dir = armory_export()
                step('Armory export_data', True, f'attempt {attempts}')
                break
            except Exception:
                tb = traceback.format_exc()
                bad = [m for m in MATERIAL_EXCEPTIONS if bpy.data.materials.get(m)]
                if ARGS.phase == 'materials' and bad and attempts < 40:
                    # Drop the material that broke export and retry, so one bad
                    # node does not hide the results for all the others.
                    for m in bad:
                        mat = bpy.data.materials[m]
                        for o in [o for o in bpy.data.objects if o.data and getattr(o.data, 'materials', None)
                                  and mat.name in [x.name for x in o.data.materials if x]]:
                            bpy.data.objects.remove(o)
                        bpy.data.materials.remove(mat)
                    os.chdir(OUT)
                    continue
                step('Armory export_data', False, tb.strip().splitlines()[-1])
                REPORT['export_traceback'] = tb
                build_dir = None
                break

        if group_before is not None:
            record_group_properties(group_before, blend)
        if build_dir:
            summarize_build(build_dir)
            hash_outputs(build_dir)
            # F3-A in every phase: A8's stored signatures, A11b's key-to-shader consistency
            f3_checks.record_signatures()
            f3_checks.key_consistency(build_dir)
            checked, missing = export_check.missing_references(build_dir)
            REPORT['export_references'] = {'checked': checked, 'missing': missing}
            step('exported data complete (every referenced file exists)', checked > 0 and not missing,
                 f'{checked} references, all present' if checked and not missing
                 else f'{len(missing)} of {checked} missing: ' + '; '.join(missing[:12]))
            if ARGS.phase == 'npr_twirl':
                inspect_twirl(build_dir)
            if is_s2r_phase():
                inspect_s2r(build_dir)
            if (((REPORT.get('s2r') or {}).get('info') or {}).get('groups')):
                inspect_info_groups(build_dir)
            if ARGS.phase.startswith('info_fallback_'):
                inspect_info_fallback(build_dir)
            if REPORT.get('c18') is not None:
                inspect_c18(build_dir, 'LitS2R' if is_s2r_phase() else 'Identity')
            if REPORT.get('c23') is not None:
                inspect_c23(build_dir, 'LitS2R' if is_s2r_phase() else 'Identity')
            if ARGS.phase in ('identity_toon_forward', 'identity_toon_deferred', 'lit_s2r_toon_forward',
                              'lit_s2r_toon_deferred'):
                inspect_toon(build_dir)
                if ARGS.phase == 'identity_toon_forward':
                    toon_cache_check()
            if ARGS.phase.startswith('lit_s2r_cull_'):
                inspect_cull(build_dir, 'LitS2R')
            if ARGS.phase.startswith('perf_cull_'):
                inspect_cull(build_dir, 'PerfCull', stock_shadow=ARGS.phase == 'perf_cull_stockshadow')
            if ARGS.phase.startswith('perf_world_'):
                inspect_perf_world(build_dir)
            if ARGS.phase.startswith('gameplay'):
                REPORT['scene_arm'] = inspect_scene_arm(build_dir, 'AVTest')
                check_transforms(REPORT['scene_arm'])
                REPORT['level2_arm_exported'] = any(os.path.isfile(
                    os.path.join(build_dir, 'compiled', 'Assets', 'Level2' + e)) for e in ('.json', '.arm'))
                REPORT['actions'] = inspect_actions(build_dir)
                check_actions()
            if ARGS.phase in ('lit_states', 'lit_s2r_rig_forward', 'lit_s2r_inforig_forward'):
                REPORT['state_hold'] = held_frame(build_dir)
            if ARGS.phase.startswith('f3_'):
                f3_checks.after_main_export(ARGS.phase, build_dir)  # the sub-runs, own project folders
            if (ARGS.compile or ARGS.run or ARGS.headless) and not ARGS.phase.startswith(EXPORT_ONLY_PREFIXES):
                if compile_krom(build_dir):
                    if phase_has_states():
                        write_states_file(build_dir)
                    if ARGS.headless:
                        run_headless()
                    if ARGS.run:
                        run_krom()
        if ARGS.phase == 'materials':
            REPORT['material_exceptions'] = MATERIAL_EXCEPTIONS
            classify_materials()
    except Exception:
        tb = traceback.format_exc()
        REPORT['fatal'] = tb
        step('fatal', False, tb.strip().splitlines()[-1])
    finally:
        write_report()
        print(f'[fuzion-baseline] report: {os.path.join(OUT, "report.json")}')


f3_checks.setup(globals())
main()
# Some Blender/bpy builds keep non-daemon threads alive after the script ends
# (observed with bpy 4.5.17), which hangs interpreter shutdown. The report is
# already on disk, so exit hard.
sys.stdout.flush()
sys.stderr.flush()
os._exit(0 if not REPORT.get('fatal') else 1)
