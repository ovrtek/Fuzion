#!/usr/bin/env python3
"""Fuzion Engine - automated regression and parity tests.

Runs the baseline harness (tools/baseline/fuzion_baseline.py) against an
unpatched *stock* copy of ArmorySDK-2026-2 and against the *Fuzion* SDK copy,
with the same Blender / Goo Engine build, and checks:

  unit.*         extension contract, Twirl maths, patch scope, image tools
  sdk.*          the original SDK is unchanged; both copies intact; the Fuzion
                 SDK was built from this checkout's patches and extension;
                 (--compile) Haxe compiled Iron from that SDK and nowhere else
  export.*       Armory's export stage succeeds for every phase on both SDKs,
                 and every file an exported scene refers to was written
  c1.* / c2.*    the two Blender 4.4 compatibility bugs reproduce on stock
                 and are fixed in Fuzion
  c12.*          objects exported after an animated armature keep their
                 scene position (stock writes them at the last baked frame)
  c10.*          JSON scene data in Krom: Iron's own loaders (compiled from
                 each SDK with Haxe, run under Node.js) read irradiance and
                 exported scene files into the typed arrays the engine
                 expects, from JSON and from binary ArmPack data; the stock
                 runtime shows the known crash and Fuzion's does not
  regression.*   for scenes without Goo nodes, Fuzion's exported files are
                 byte-identical to stock's, apart from the files a fix is
                 meant to change and the JPEG comment metadata Blender writes
                 into rendered env maps; no material node lost support
  npr.twirl.*    the Twirl node is translated by Fuzion (and not by stock)
  parity.twirl.* image comparisons: generated GLSL on a software GPU vs the
                 analytic reference and vs Goo Engine's own node GLSL; Krom
                 capture and Goo Engine render where available
  runtime.*      (--compile/--run) khamake build, Krom start, gameplay probe
                 checks (traits, logic nodes, input, physics, animation,
                 scene switch), frame capture
  headless.*     (--headless) the compiled krom.js under Node.js with a
                 stand-in Krom (tools/tests/headless_krom): the same gameplay
                 checks without a GPU, plus every file the game asked for;
                 no image is checked
  perf.*         (--run) frame times, stock vs Fuzion (informational)

    python tools/tests/run_tests.py --blender /path/to/goo-engine \\
        --original-sdk /path/to/ArmorySDK-2026-2 --fuzion-sdk /path/to/FuzionSDK \\
        --work /path/to/test-work [--compile --run] [--goo-render] [--goo-source /path/to/goo-src]

    python tools/tests/run_tests.py --python /venv-with-bpy/bin/python --stock-sdk ... --fuzion-sdk ... --work ...

The original SDK is only read: a stock copy is made from it once
(<work>/stock-sdk, via make_fuzion_sdk.py --stock) and reused afterwards.
Blender runs with an isolated profile inside the work folder.

Stock results that show a known, documented stock defect (C10 on the JSON
phases; C12 for the physics check) are XFAIL (expected failure), not FAIL: they are the reference the
Fuzion fix is measured against. Any other failure, on either SDK, is FAIL.

Writes <work>/<label>/results.json, junit.xml and RESULTS.md, where <label>
names the Blender build. Exit code: 0 all passed, 1 failures, 2 usage error.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True  # keep engine/ and tools/ free of __pycache__

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
HARNESS = os.path.join(REPO, 'tools', 'baseline', 'fuzion_baseline.py')
sys.path.insert(0, os.path.join(REPO, 'tools', 'sdk'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'parity'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'baseline'))
import make_fuzion_sdk  # noqa: E402
import krom_runner  # noqa: E402
import envmap_compare  # noqa: E402
import shader_text  # noqa: E402

LIT_PHASES = ('lit_transfer', 'lit_states')
PERF_LIGHT_COUNTS = (1, 4, 16)
PERF_PHASES = tuple(f'perf_lights_{n}' for n in PERF_LIGHT_COUNTS)
# D15 frame times (fuzion_baseline.build_perf_cull_scene): lit-node materials,
# so Fuzion only (stock exports them, STOCK_EXPORT_ONLY_PHASES)
PERF_CULL_MODES = ('off', 'on', 'stockshadow')
PERF_CULL_PHASES = tuple(f'perf_cull_{m}' for m in PERF_CULL_MODES)
# C20 frame times (fuzion_baseline.build_perf_world_scene, SDK patch 0016):
# the setting off and on, for an orthographic camera (plain colour and
# Nishita sky worlds) and a perspective one (Nishita), forward and deferred.
# Lit-node materials: Fuzion only, as the D15 scenes.
PERF_WORLD_VIEWS = ('ortho_plain', 'ortho_sky', 'persp_sky')
PERF_WORLD_PHASES = tuple(f'perf_world_{v}_{r}_{m}' for v in PERF_WORLD_VIEWS for r in ('forward', 'deferred')
                          for m in ('off', 'on'))
# Shader Info frame times (fuzion_baseline.build_perf_info_scene, gate 2a): a
# Shader Info toon material ('info') against a Shader to RGB one ('s2r') at
# 1, 4 and 16 lights. Lit-node materials: Fuzion only, as the D15 scenes.
PERF_INFO_PHASES = tuple(f'perf_info_{n}_{r}_{m}' for n in PERF_LIGHT_COUNTS for r in ('forward', 'deferred')
                         for m in ('info', 's2r'))
# Gate 2b (D26): the 'info' frame-time scene with every other light in a named
# group the materials share without its shadows, so each Shader Info node
# takes the grouped light loop (fz_shader_info_g); compared with 'info'
PERF_INFO_GROUP_PHASES = tuple(f'perf_info_{n}_{r}_groups' for n in PERF_LIGHT_COUNTS
                               for r in ('forward', 'deferred'))
IDENTITY_LIGHTS = ('sun', 'point', 'spot', 'points', 'atlas', 'many', 'ortho', 'toon', 'transparent', 'groups')
IDENTITY_PHASES = tuple(f'identity_{lights}_{r}' for lights in IDENTITY_LIGHTS for r in ('forward', 'deferred'))
# Phase 3 M1: Shader to RGB scenes (fuzion_baseline.build_s2r_scene). The four
# unshadowed light sets, the Diffuse/Emission mixes and (from M2) the shadowed
# sets have an analytic reference (the report's s2r.analytic; shadowed ones
# with Goo's hard shadows); the skinned rig and the Principled BSDF are
# compared with Goo Engine's render only.
S2R_LIGHT_SETS = ('sun', 'point', 'spot', 'lights')
S2R_EXACT_PHASES = tuple(f'lit_s2r_{lights}_{r}' for lights in S2R_LIGHT_SETS for r in ('forward', 'deferred'))
S2R_EXTRA_PHASES = ('lit_s2r_shadows_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_shadowspot_forward',
                    'lit_s2r_shadowpoint_deferred', 'lit_s2r_rig_forward',
                    'lit_s2r_mix_forward', 'lit_s2r_mix_deferred', 'lit_s2r_principled_forward',
                    'lit_s2r_many_forward', 'lit_s2r_many_deferred',
                    'lit_s2r_cull_forward', 'lit_s2r_cull_deferred')
# C18 (SDK patch 0014, D16 and D17; fuzion_baseline.C18_SCENES): panels at
# depths either side of an orthographic camera's stock and corrected planes,
# the four on/off combinations of the two settings (check_c18), and the
# shadowed sphere scene with D16 on and off, which must look the same.
C18_COVERAGE_SCENES = ('orthoclip', 'orthoshift', 'orthoshiftonly', 'orthooff')
C18_COVERAGE_PHASES = tuple(f'lit_s2r_{n}_{r}' for n in C18_COVERAGE_SCENES for r in ('forward', 'deferred'))
C18_SHADOW_PHASES = tuple(f'lit_s2r_{n}_{r}' for n in ('orthoshadow', 'orthoshadowoff') for r in ('forward', 'deferred'))
# C20 (stock Armory): the World background (sky dome) in an orthographic view;
# 'orthoworld' is 'orthoclip' with the World background (check_c20). The C18
# coverage scenes use the Clear background, so C20 stays out of them. The
# other orthoworld* scenes are the C18 combinations of D16 and D17 with the
# World background and the C20 setting off (fuzion_baseline.C20_SCENES): the
# negative controls of SDK patch 0016, which must still show C20 as
# documented.
C20_SCENES_OFF = ('orthoworld', 'orthoworldshift', 'orthoworldshiftonly', 'orthoworldoff')
C20_PHASES = tuple(f'lit_s2r_{n}_{r}' for n in C20_SCENES_OFF for r in ('forward', 'deferred'))
# SDK patch 0016 (D19, D20): the setting on. The panel scenes are checked as
# the C18 coverage scenes (check_c18_coverage), with the pixels where nothing
# is drawn compared too: they must show the world colour (orthofill =
# orthoclip's D16/D17 settings, and so on; orthofilltransparent has Film >
# Transparent). The open views (check_c20_open) show nothing but the world:
# a Nishita sky, and an environment image with the setting on and off.
C20_FILL_SCENES = ('orthofill', 'orthofillshift', 'orthofillshiftonly', 'orthofilloff', 'orthofilltransparent')
C20_FILL_PHASES = tuple(f'lit_s2r_{n}_{r}' for n in C20_FILL_SCENES for r in ('forward', 'deferred'))
C20_OPEN_SCENES = ('orthosky', 'orthoenv', 'orthoenvoff')
C20_OPEN_PHASES = tuple(f'lit_s2r_{n}_{r}' for n in C20_OPEN_SCENES for r in ('forward', 'deferred'))
# Post-processing (check_c20_post): 'orthofill' with Armory's Vignette in the
# compositor. Its Krom captures must equal orthofill's with the vignette
# applied to every pixel, the World pass's included; no GLSL or Goo
# comparison (neither has Armory's compositor), orthofill has those.
C20_POST_SCENES = ('orthofillpost',)
C20_POST_PHASES = tuple(f'lit_s2r_{n}_{r}' for n in C20_POST_SCENES for r in ('forward', 'deferred'))
C20_ALL_PHASES = C20_PHASES + C20_FILL_PHASES + C20_OPEN_PHASES + C20_POST_PHASES
# Shadows (check_c18_shadow_twins): the shadowed sphere scene 'orthoshadow'
# with the C20 setting on. It keeps the shadowed scenes' own checks (GLSL,
# Krom and Goo against the analytic reference) and must give orthoshadow's
# images.
C20_SHADOW_PHASES = tuple(f'lit_s2r_orthofillshadow_{r}' for r in ('forward', 'deferred'))
# D18 (SDK patch 0015, check_toon): Toon BSDF. In a Goo-free project (the
# identity scenes) Fuzion leaves it to stock Armory; in a Goo-node project
# (the 'lights' scene with Toon BSDFs in its lit-node materials, plus a Toon
# BSDF material on Armory's own path and its Diffuse twin, out of view) it is
# shaded as Goo shades it, a Diffuse BSDF.
TOON_IDENTITY_PHASES = tuple(f'identity_toon_{r}' for r in ('forward', 'deferred'))
# Stock defect C23: Film > Transparent with Armory's default probes. The
# Goo-free identity scene keeps Radiance on and documents the defect; the C20
# transparent scenes turn Radiance off (fuzion_baseline.build_s2r_scene)
C23_PHASES = tuple(f'identity_transparent_{r}' for r in ('forward', 'deferred'))
C23_WORKAROUND_PHASES = tuple(f'lit_s2r_orthofilltransparent_{r}' for r in ('forward', 'deferred'))
# fuzion_baseline toon_cache_check: (shader, written) after each export into
# one build folder with the cache on; 'control' disables patch 0015's
# signature hook, so the stale stock shader must be kept there
TOON_CACHE_EXPECTED = {'fresh': ('stock', True), 'again': ('stock', False), 'goo': ('fuzion', True),
                       'goo_free': ('stock', True), 'control': ('stock', False), 'restored': ('fuzion', True)}
TOON_S2R_PHASES = tuple(f'lit_s2r_toon_{r}' for r in ('forward', 'deferred'))
TOON_IDENTITY_MATERIALS = ('Toon_Diffuse_Mat', 'Toon_Mix_Mat')
TOON_DIRECT_MATERIAL = 'Toon_Direct_Mat'
# Shader Info, gate 2a (fuzion_baseline INFO_SETS; check_shader_info): its
# four outputs under shadowed lights (info), Goo's rules for the spot cone and
# the distance window in Cast Shadows (infospot, infowindow), the max(sum w,
# 1) floor (infodim), 16 lights (infomany), each forward and deferred
# (binary scene data); the skinned rig and an environment-image world
# (Ambient Lighting from Armory's harmonics) are compared with Goo only. The
# export-only info_fallback_* scenes hold the D25 fallbacks and warnings.
INFO_SETS = ('info', 'infospot', 'infowindow', 'infodim', 'infomany', 'infogroups')
INFO_PHASES = (tuple(f'lit_s2r_{n}_{r}' for n in INFO_SETS for r in ('forward', 'deferred'))
               + ('lit_s2r_inforig_forward', 'lit_s2r_infoenv_forward'))
INFO_FALLBACK_PHASES = ('info_fallback_forward', 'info_fallback_deferred')
# Gate 2b (D26, SHADER_INFO_PLAN.md 14; check_info_groups): light groups in
# Shader Info. 'infogroups' holds each group case in its own column (material
# groups, the node's own, Ignore Shadow, the default group's options, a name
# no light has) under four grouped lights and a default one. The two session
# scenes are its forward scene exported again with other stored group
# numberings (a shuffled one, and one with stale bits on a material): they
# must export byte for byte as lit_s2r_infogroups_forward (export only).
INFO_GROUP_PHASES = tuple(f'lit_s2r_infogroups_{r}' for r in ('forward', 'deferred'))
INFO_SESSION_PHASES = ('info_session_b', 'info_session_c')
INFO_SESSION_TWIN = 'lit_s2r_infogroups_forward'
# D27: Goo-node projects where light groups mask a material's own lighting
# (Phase 3 M3): the export warns, naming material and lights, and nothing
# exported changes (export only; stock exports them for the comparison)
GROUPS_S2R_PHASES = ('groups_s2r_forward', 'groups_s2r_deferred')
GROUPS_IDENTITY_PHASES = tuple(f'identity_groups_{r}' for r in ('forward', 'deferred'))
# F3-A (docs/phase3/F3_A_DESIGN.md section 6, SDK patch 0018; check_f3): the
# light-group key in Armory's material signature, measured over cached
# export steps run inside the harness (tools/baseline/f3_checks.py). All
# export only. The stock SDK runs the Goo-free f3_nested only (A8's deeply
# nested material; the Goo-free cached-export comparison, candidate stock
# defect C27); --previous-fuzion-sdk runs every F3 phase except the two
# clean-start controls, which unregister this SDK's own hooks.
F3_PHASES = ('f3_cache', 'f3_control', 'f3_changes_json', 'f3_changes_binary', 'f3_live', 'f3_batch_fresh',
             'f3_batch_cached', 'f3_batch_control', 'f3_batch_clean', 'f3_nested', 'f3_perf_groups',
             'f3_perf_goofree')
F3_STOCK_PHASES = ('f3_nested',)
F3_CONTROL_PHASES = ('f3_control', 'f3_batch_control')
F3_GOO_FREE_PHASES = ('f3_nested', 'f3_perf_goofree')
F3_LIT_PHASES = tuple(p for p in F3_PHASES if p not in F3_GOO_FREE_PHASES)
S2R_EXTRA_PHASES += (C18_COVERAGE_PHASES + C18_SHADOW_PHASES + C20_PHASES + TOON_S2R_PHASES + C20_FILL_PHASES
                     + C20_OPEN_PHASES + C20_POST_PHASES + C20_SHADOW_PHASES + INFO_PHASES)
S2R_PHASES = S2R_EXACT_PHASES + S2R_EXTRA_PHASES
ALL_PHASES = (('gameplay_forward', 'gameplay_deferred', 'gameplay_binary', 'materials', 'npr_twirl')
              + LIT_PHASES + PERF_PHASES + PERF_CULL_PHASES + PERF_WORLD_PHASES + IDENTITY_PHASES + S2R_PHASES
              + PERF_INFO_PHASES + INFO_FALLBACK_PHASES + PERF_INFO_GROUP_PHASES + INFO_SESSION_PHASES
              + GROUPS_S2R_PHASES + F3_PHASES)
# The scenes gate 2b adds whose light groups the previous SDK
# (FuzionSDK-si-2a-r2) cannot export as this one does: every other scene must
# export byte for byte as --previous-fuzion-sdk exports it
# (PREVIOUS_SDK_PHASES), identity_groups_* and groups_s2r_* included (Goo-free
# and D27 informational: nothing exported changes). info_fallback_* may
# differ in its lights' fz_groups fields only (check_previous_fuzion).
GATE_2B_PHASES = INFO_GROUP_PHASES + INFO_SESSION_PHASES + PERF_INFO_GROUP_PHASES
# Scenes whose materials are lit-node (Shader to RGB, Shader Info)
LIT_NODE_PHASES = (S2R_PHASES + PERF_CULL_PHASES + PERF_WORLD_PHASES + PERF_INFO_PHASES + INFO_FALLBACK_PHASES
                   + PERF_INFO_GROUP_PHASES + INFO_SESSION_PHASES + GROUPS_S2R_PHASES + F3_LIT_PHASES)
# Export-only phases: no khamake build, no Krom or headless run.
EXPORT_ONLY_PHASES = (('materials',) + IDENTITY_PHASES + INFO_FALLBACK_PHASES + INFO_SESSION_PHASES + GROUPS_S2R_PHASES
                      + F3_PHASES)
# Stock Armory rejects the lit-node materials of these scenes ("node type
# SHADERTORGB not supported"), so its builds are export-only: the rejection
# and the byte comparison of everything else.
STOCK_EXPORT_ONLY_PHASES = (S2R_PHASES + PERF_CULL_PHASES + PERF_WORLD_PHASES + PERF_INFO_PHASES
                            + PERF_INFO_GROUP_PHASES)
# C18: exported and recorded camera values match the expected ones within this
# (relative; binary scene data and Krom hold 32-bit floats)
C18_TOL = 1e-5
# Node types that make a material lit-node (engine/fuzion_armory/litnodes.py,
# LIT_NODE_TYPES; unit test PhaseLists keeps the two equal).
LIT_NODE_TYPES = ('SHADERTORGB', 'SHADERINFO')
# Materials of the Shader to RGB scenes (lit-node materials).
S2R_MATERIAL = re.compile(r'^S2R_')
GAMEPLAY_PHASES = ('gameplay_forward', 'gameplay_deferred', 'gameplay_binary')
# Phases whose scene data is JSON ("Binary Scene Data" off): stock Krom builds
# of these crash while loading the world (C10).
JSON_RUNTIME_PHASES = ('gameplay_forward', 'gameplay_deferred', 'npr_twirl')
C10_SIGNATURE = re.compile(r'\b(getFloat32|getUint32|getInt16) is not a function')
# Exported files a Fuzion fix is expected to change in Goo-free scenes.
# C2: the slotted action that stock Armory bakes from the wrong slot.
ALLOWED_GAMEPLAY_DIFFS = (re.compile(r'compiled/Assets/meshes/action_.*AV_Shared_Dodge\.(json|arm)$'),)
# Environment maps Armory renders with Cycles and saves as JPEG. Blender writes
# render metadata (the .blend path, date, render times) into JPEG comment
# segments, so two exports never match byte for byte; the image data must.
ENVMAP_JPEG = re.compile(r'compiled/Assets/envmaps/[^/]+\.jpe?g$')
# C9 (sdk/patches/0006): the compositor shader gains an #ifdef _CToneStandard
# block that is inactive unless the Standard tonemap is chosen; lit_transfer
# chooses it (stock has no such option and falls back to Off), so there
# compiled.inc also gains that one define.
COMPOSITOR_SHADER = re.compile(r'(^|/)compiled/Shaders/compositor_pass\.frag\.glsl$')
COMPILED_INC = re.compile(r'(^|/)compiled/Shaders/compiled\.inc$')
C9_BLOCK = re.compile(r'[ \t]*#ifdef _CToneStandard\r?\n.*?#endif[^\n]*\n', re.S)
C9_DEFINE = re.compile(r'#define _CToneStandard[^\n]*\n')
# D13 (sdk/patches/0012): a clustered lit-node project's light limits
D13_LIMITS = re.compile(r'const int maxLights = (\d+);\r?\nconst int maxLightsCluster = (\d+);')
# Exported scene files (compiled/Assets/<scene>.json|.arm); with the C12 fix
# only object transforms may differ from stock's.
# A material's compiled shader data (check_identical: may name another
# material's identical shader file, shader_text.compare_materials)
SHADER_DATA = re.compile(r'(^|/)compiled/Shaders/(?P<mat>[^/]+)_data\.(json|arm)$')
SCENE_FILE = re.compile(r'(^|/)compiled/Assets/[^/]+\.(json|arm)$')
STATUS_RANK = {'accepted': 3, 'accepted_with_warnings': 2, 'unsupported': 1, 'export_exception': 0}


class Results:
    def __init__(self):
        self.cases = []

    def add(self, cid, status, detail=None, data=None):
        assert status in ('pass', 'fail', 'skip', 'info', 'xfail'), status
        self.cases.append({'id': cid, 'status': status, 'detail': detail, 'data': data})
        mark = {'pass': 'PASS', 'fail': 'FAIL', 'skip': 'SKIP', 'info': 'INFO', 'xfail': 'XFAIL'}[status]
        print(f'  [{mark}] {cid}' + (f' - {detail}' if detail else ''), flush=True)

    def check(self, cid, ok, detail_ok=None, detail_fail=None, data=None):
        self.add(cid, 'pass' if ok else 'fail', detail_ok if ok else detail_fail, data)

    def counts(self):
        c = {'pass': 0, 'fail': 0, 'skip': 0, 'info': 0, 'xfail': 0}
        for x in self.cases:
            c[x['status']] += 1
        return c


# --------------------------------------------------------------------------
# Running things.
# --------------------------------------------------------------------------
def isolated_env(profile_dir):
    env = dict(os.environ)
    for sub, var in (('config', 'BLENDER_USER_CONFIG'), ('scripts', 'BLENDER_USER_SCRIPTS'),
                     ('datafiles', 'BLENDER_USER_DATAFILES'), ('extensions', 'BLENDER_USER_EXTENSIONS')):
        path = os.path.join(profile_dir, sub)
        os.makedirs(path, exist_ok=True)
        env[var] = path
    return env


def blender_cmd(args, script, script_args, blend=None):
    if args.blender:
        cmd = [args.blender, '-b', '--factory-startup']
        if blend:
            cmd.append(blend)
        return cmd + ['--python-exit-code', '1', '--python', script, '--'] + script_args
    return [args.python, script] + script_args


def probe_blender(args, work):
    code = ('import bpy, json; print("FUZION_VERSION " + json.dumps({"version": list(bpy.app.version), '
            '"version_string": bpy.app.version_string, "goo": hasattr(bpy.types, "ShaderNodeShaderInfo")}))')
    if args.blender:
        cmd = [args.blender, '-b', '--factory-startup', '--python-expr', code]
    else:
        cmd = [args.python, '-c', code]
    env = isolated_env(os.path.join(work, '_isolated_profile', 'probe'))
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=600)
    for line in (r.stdout + '\n' + r.stderr).splitlines():
        if line.startswith('FUZION_VERSION '):
            return json.loads(line[len('FUZION_VERSION '):])
    raise SystemExit(f'could not start Blender/bpy:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}')


def run_harness(args, sdk, out, phase, compile_run):
    script_args = ['--sdk', sdk, '--out', out, '--phase', phase, '--target', args.target]
    if args.skip_world_probes:
        script_args.append('--skip-world-probes')
    if args.cmft_opencl_off:
        script_args += ['--cmft-opencl', 'off']
    if compile_run and args.compile:
        script_args.append('--compile')
        if args.kha:
            script_args += ['--kha', os.path.abspath(args.kha)]
        if args.haxe:  # the harness hands khamake the folder that holds haxe
            script_args += ['--haxe', os.path.dirname(os.path.abspath(args.haxe))]
        if args.node:
            script_args += ['--node', os.path.abspath(args.node)]
        if args.stand_in_tools:
            script_args.append('--stand-in-tools')
    if compile_run and args.headless:
        script_args.append('--headless')
    if compile_run and args.run:
        script_args += ['--run', '--run-timeout', str(args.run_timeout)]
    os.makedirs(out, exist_ok=True)
    env = isolated_env(os.path.join(out, '_isolated_profile', phase))
    log = os.path.join(out, phase + '.log')
    t = time.time()
    with open(log, 'w', encoding='utf-8') as f:
        try:
            subprocess.run(blender_cmd(args, HARNESS, script_args), stdout=f, stderr=subprocess.STDOUT, env=env,
                           timeout=args.phase_timeout)
        except subprocess.TimeoutExpired:
            f.write(f'\n[run_tests] phase timed out after {args.phase_timeout} s\n')
    report_path = os.path.join(out, phase, 'report.json')
    report = None
    if os.path.isfile(report_path):
        with open(report_path, encoding='utf-8') as f:
            report = json.load(f)
    print(f'    {os.path.basename(out)}/{phase}: {"report written" if report else "NO REPORT"} '
          f'({time.time() - t:.0f} s, log {log})', flush=True)
    return report


def step_ok(report, name):
    """True/False for a harness step, None when the step did not run."""
    for s in (report or {}).get('steps', []):
        if s['step'] == name:
            return s['ok']
    return None


def step_detail(report, name):
    for s in (report or {}).get('steps', []):
        if s['step'] == name:
            return s.get('detail')
    return None


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def tree_hashes(root):
    out = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x != '__pycache__']
        for f in files:
            if f.endswith('.pyc'):
                continue
            p = os.path.join(d, f)
            out[os.path.relpath(p, root).replace(os.sep, '/')] = sha256_file(p)
    return out


# --------------------------------------------------------------------------
# Test groups.
# --------------------------------------------------------------------------
def unit_tests(res):
    import unittest
    sys.path.insert(0, HERE)
    import unit_tests as ut
    suite = unittest.defaultTestLoader.loadTestsFromModule(ut)

    class Collector(unittest.TestResult):
        def __init__(self):
            super().__init__()
            self.outcomes = []

        def addSuccess(self, test):
            self.outcomes.append((test, 'pass', None))

        def addFailure(self, test, err):
            self.outcomes.append((test, 'fail', self._exc_info_to_string(err, test).strip().splitlines()[-1]))

        def addError(self, test, err):
            self.outcomes.append((test, 'fail', self._exc_info_to_string(err, test).strip().splitlines()[-1]))

        def addSkip(self, test, reason):
            self.outcomes.append((test, 'skip', reason))

    col = Collector()
    suite.run(col)
    for test, status, detail in col.outcomes:
        if hasattr(test, '_testMethodName'):
            name = f'{test.__class__.__name__}.{test._testMethodName}'
        else:  # an error in setUpClass/setUpModule: unittest reports it as an _ErrorHolder
            name = re.sub(r'[^A-Za-z0-9_.]+', '_', test.id()).strip('_')
        res.add(f'unit.{name}', status, detail)
    # The unit tests install stand-in "arm" (and, without Blender, "bpy") modules; drop them again.
    for m in [m for m in sys.modules if m == 'arm' or m.startswith('arm.') or m.startswith('fuzion_armory')
              or (m == 'bpy' and getattr(sys.modules[m], '__fuzion_stub__', False))]:
        del sys.modules[m]


def fuzion_identity(res, fuzion_sdk):
    info_path = os.path.join(fuzion_sdk, 'FUZION_SDK.json')
    if not os.path.isfile(info_path):
        res.add('sdk.fuzion_identity', 'fail', f'{fuzion_sdk} has no FUZION_SDK.json; build it with make_fuzion_sdk.py')
        return
    with open(info_path, encoding='utf-8') as f:
        info = json.load(f)
    pdir = os.path.join(REPO, 'sdk', 'patches')
    want = [{'file': p, 'sha256': sha256_file(os.path.join(pdir, p))} for p in sorted(os.listdir(pdir))
            if p.endswith('.patch')]
    res.check('sdk.fuzion_built_from_these_patches', info.get('patches') == want,
              f'{len(want)} patches match sdk/patches',
              'the Fuzion SDK was built from a different patch series; rebuild it with make_fuzion_sdk.py')
    ext = os.path.join(fuzion_sdk, 'armory', 'blender', 'fuzion_armory')
    same = os.path.isdir(ext) and tree_hashes(ext) == tree_hashes(os.path.join(REPO, 'engine', 'fuzion_armory'))
    res.check('sdk.fuzion_extension_current', same, 'armory/blender/fuzion_armory matches engine/fuzion_armory',
              'extension differs from engine/fuzion_armory: run make_fuzion_sdk.py --dest <sdk> --update-extension')
    hx = os.path.join(fuzion_sdk, 'armory', 'Sources', 'fuzion')
    same = os.path.isdir(hx) and tree_hashes(hx) == tree_hashes(os.path.join(REPO, 'engine', 'Sources', 'fuzion'))
    res.check('sdk.fuzion_runtime_sources_current', same, 'armory/Sources/fuzion matches engine/Sources/fuzion',
              'runtime sources differ from engine/Sources/fuzion: run make_fuzion_sdk.py --dest <sdk> --update-extension')
    exporter = os.path.join(fuzion_sdk, 'armory', 'blender', 'arm', 'exporter.py')
    if os.path.isfile(exporter):
        ok, text = c18_hook_scope(exporter)
        res.check('sdk.c18_hook_only_for_scene_ortho_cameras', ok, text, text)


def c18_hook_scope(exporter_path):
    """(ok, text): in the SDK's exporter the C18 hook (patch 0014) is called
    once, in export_camera's orthographic branch right after extract_ortho;
    the viewport camera (create_default_camera) and the perspective branch
    never call it."""
    import ast
    with open(exporter_path, encoding='utf-8') as f:
        tree = ast.parse(f.read())

    def calls(node, attr):
        return [c for c in ast.walk(node) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)
                and c.func.attr == attr]
    hook_in = {}
    funcs = {f.name: f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef)}
    for name, f in funcs.items():
        n = sum(1 for c in calls(f, 'call_extension_hook')
                if c.args and isinstance(c.args[0], ast.Constant) and c.args[0].value == 'export_ortho_camera')
        if n:
            hook_in[name] = n
    problems = []
    if hook_in != {'export_camera': 1}:
        problems.append(f"'export_ortho_camera' is called in {hook_in or 'no function'} (expected export_camera, once)")
    ec = funcs.get('export_camera')
    branch = None
    for node in ast.walk(ec) if ec else ():
        if isinstance(node, ast.If) and calls(ast.Module(body=node.orelse, type_ignores=[]), 'extract_ortho'):
            branch = node
    if branch is None:
        problems.append('export_camera has no if/else with extract_ortho in its else branch')
    else:
        body = [s for s in branch.orelse if isinstance(s, ast.Expr)]
        names = [s.value.func.attr for s in body if isinstance(s.value, ast.Call) and isinstance(s.value.func, ast.Attribute)]
        if names[:2] != ['extract_ortho', 'call_extension_hook']:
            problems.append(f'the orthographic branch calls {names} (expected extract_ortho, then the hook)')
        if calls(ast.Module(body=branch.body, type_ignores=[]), 'call_extension_hook'):
            problems.append('the perspective branch calls an extension hook')
    dc = funcs.get('create_default_camera')
    if dc is None or not calls(dc, 'extract_ortho'):
        problems.append('create_default_camera (the viewport camera) no longer calls extract_ortho: recheck C18 scope')
    elif calls(dc, 'call_extension_hook'):
        problems.append('create_default_camera (the viewport camera) calls an extension hook')
    if problems:
        return False, '; '.join(problems)
    return True, ('export_camera calls the hook once, after extract_ortho in its orthographic branch; the '
                  'perspective branch and create_default_camera (the viewport camera) do not')


def ensure_stock_copy(args, work):
    if args.stock_sdk:
        return os.path.abspath(args.stock_sdk)
    if not args.original_sdk:
        return None
    dest = os.path.join(work, 'stock-sdk')
    if os.path.isfile(os.path.join(dest, 'FUZION_SDK.json')):
        return dest
    print(f'Making a stock (unpatched) copy of {args.original_sdk} at {dest} ...', flush=True)
    make_fuzion_sdk.main(['--source', args.original_sdk, '--dest', dest, '--stock'])
    return dest


def check_exports(res, reports):
    for side, by_phase in reports.items():
        for phase, rep in by_phase.items():
            ok = step_ok(rep, 'Armory export_data')
            if rep is None:
                res.add(f'export.{side}.{phase}', 'fail', 'harness wrote no report (see the phase log)')
            else:
                res.check(f'export.{side}.{phase}', ok is True and not rep.get('fatal'), None,
                          step_detail(rep, 'Armory export_data') or (rep.get('fatal') or '').strip()[-300:])
                name = 'exported data complete (every referenced file exists)'
                complete = step_ok(rep, name)
                if complete is not None:
                    c23 = c23_missing_only(rep) if complete is False and phase in C23_PHASES else None
                    if c23:
                        res.add(f'export.{side}.{phase}.references_complete', 'pass', c23)
                    else:
                        res.check(f'export.{side}.{phase}.references_complete', complete,
                                  step_detail(rep, name), step_detail(rep, name))


def c23_missing_only(rep):
    """In the C23 scene: a text when the one missing reference is the radiance
    map the exported world's probe names (stock defect C23), else None."""
    missing = (rep.get('export_references') or {}).get('missing') or []
    exported = (rep.get('c23') or {}).get('exported') or {}
    radiance = exported.get('probe_radiance')
    if not radiance or exported.get('radiance_exists') or len(missing) != 1:
        return None
    target = missing[0].rsplit(': ', 1)[-1].replace('\\', '/')
    if target != f'compiled/Assets/envmaps/{radiance}':
        return None
    return (f"{(rep['export_references'] or {}).get('checked')} references; the one missing is {radiance}, the "
            "radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect "
            "C23, documented (c23.*), not fixed by Fuzion")


def check_c23(res, reports):
    """Stock defect C23 (Film > Transparent with Radiance on: the scene names a
    radiance map that is never written, so Iron never finishes loading the
    world and the game does not start).

      c23.<side>.identity_transparent_<R>.as_documented
          Radiance on: the world draws its background colour (Armory's _EnvCol
          path), its irradiance file exists, its probe names a radiance map
          that does not exist, and no shader may sample one (no _Rad define).
          Passes while the defect is as documented, on either SDK; fails when
          it changes (e.g. a fixed Armory). Skipped with world probes off.
      c23.lit_s2r_orthofilltransparent_<R>.workaround
          The C20 transparent scenes turn Radiance off: the probe names no
          radiance map, every reference exists, and there is no _Rad define,
          so no shader would have sampled one anyway."""
    for side, by_phase in reports.items():
        for phase in [p for p in C23_PHASES if p in by_phase]:
            rec = ((by_phase[phase] or {}).get('c23') or {})
            ex = rec.get('exported')
            cid = f'c23.{side}.{phase}.as_documented'
            if ex is None:
                res.add(cid, 'fail', 'no C23 record in the export report')
                continue
            if not rec.get('radiance'):
                res.add(cid, 'skip', 'Radiance is off (world probes off): Armory names no radiance map')
                continue
            problems = []
            if not ex.get('world_shader_background_colour'):
                problems.append('the world shader does not draw the background colour (not the _EnvCol path)')
            if not ex.get('irradiance_exists'):
                problems.append(f"the irradiance file {ex.get('probe_irradiance')} is missing")
            if not ex.get('probe_radiance'):
                problems.append('the probe names no radiance map (C23 no longer happens: recheck)')
            elif ex.get('radiance_exists'):
                problems.append(f"{ex['probe_radiance']} exists (C23 no longer happens: recheck)")
            if ex.get('rad_define'):
                problems.append('_Rad is defined: shaders may sample the missing radiance map')
            res.check(cid, not problems,
                      f"stock defect C23 as documented: the world draws its background colour, "
                      f"{ex.get('probe_irradiance')} exists, the probe names {ex.get('probe_radiance')} "
                      f"({ex.get('radiance_mipmaps')} mips), which does not exist, and no shader samples it (no _Rad)",
                      '; '.join(problems), data=ex)
    for phase in [p for p in C23_WORKAROUND_PHASES if p in reports.get('fuzion', {})]:
        for side in [s for s in ('fuzion', 'stock') if phase in reports.get(s, {})]:
            rep = reports[side][phase] or {}
            rec = rep.get('c23') or {}
            ex = rec.get('exported')
            cid = f'c23.{side}.{phase}.workaround'
            if ex is None:
                res.add(cid, 'fail', 'no C23 record in the export report')
                continue
            missing = (rep.get('export_references') or {}).get('missing')
            problems = []
            if rec.get('radiance') or not rec.get('workaround'):
                problems.append('Radiance is on')
            if ex.get('probe_radiance'):
                problems.append(f"the probe names {ex['probe_radiance']}")
            if missing:
                problems.append(f'missing references: {missing[:4]}')
            if ex.get('rad_define'):
                problems.append('_Rad is defined')
            if not ex.get('world_shader_background_colour'):
                problems.append('the world shader does not draw the background colour')
            res.check(cid, not problems,
                      'Radiance off (C23 workaround): the probe names no radiance map, every reference exists, '
                      'no _Rad define' + ('' if rec.get('irradiance') else '; irradiance off too (world probes off)'),
                      '; '.join(problems), data=ex)


def check_c1(res, reports, version):
    for phase in [p for p in GAMEPLAY_PHASES if p in reports.get('fuzion', {})]:
        fz = step_ok(reports['fuzion'][phase], 'UI draw check (game running)')
        res.check(f'c1.fixed.{phase}', fz is True, 'Armory player UI draws in the game-running state',
                  step_detail(reports['fuzion'][phase], 'UI draw check (game running)') or 'UI check did not run')
        if 'stock' not in reports:
            continue
        st = step_ok(reports['stock'][phase], 'UI draw check (game running)')
        if tuple(version[:2]) != (4, 4):
            res.add(f'c1.reproduced_on_stock.{phase}', 'skip',
                    f'C1 affects Blender 4.4.x only (stock Armory switches icon names at 4.5); this is {version}')
        elif st is False:
            res.add(f'c1.reproduced_on_stock.{phase}', 'pass',
                    step_detail(reports['stock'][phase], 'UI draw check (game running)'))
        else:
            res.add(f'c1.reproduced_on_stock.{phase}', 'skip',
                    'stock SDK did not show C1; is the original SDK already patched or a different version?')


def check_c2(res, reports, version):
    for phase in [p for p in GAMEPLAY_PHASES if p in reports.get('fuzion', {})]:
        fz = step_ok(reports['fuzion'][phase], 'baked bone actions move as authored')
        peaks = {f: a['tracks'].get('Arm:transform', {}).get('peak_x_angle')
                 for f, a in (reports['fuzion'][phase].get('actions') or {}).items()}
        res.check(f'c2.fixed.{phase}', fz is True, f'baked peak angles {peaks}',
                  step_detail(reports['fuzion'][phase], 'baked bone actions move as authored'), data=peaks)
        if 'stock' not in reports:
            continue
        st = step_ok(reports['stock'][phase], 'baked bone actions move as authored')
        if tuple(version[:2]) < (4, 4):
            res.add(f'c2.reproduced_on_stock.{phase}', 'skip', f'slotted actions start with Blender 4.4; this is {version}')
        elif st is False:
            res.add(f'c2.reproduced_on_stock.{phase}', 'pass',
                    step_detail(reports['stock'][phase], 'baked bone actions move as authored'))
        else:
            res.add(f'c2.reproduced_on_stock.{phase}', 'skip', 'stock SDK baked all actions correctly here')


C12_STEP = 'exported object transforms match the scene (C12)'
C12_TEXT = ('known stock defect C12 (objects exported after an animated armature carry the last baked '
            'frame; fixed by sdk/patches/0005)')


def check_c12(res, reports):
    for phase in [p for p in GAMEPLAY_PHASES if p in reports.get('fuzion', {})]:
        fz = reports['fuzion'][phase]
        res.check(f'c12.fixed.{phase}', step_ok(fz, C12_STEP) is True, step_detail(fz, C12_STEP),
                  step_detail(fz, C12_STEP) or 'transform check did not run', data=(fz or {}).get('transform_check'))
        st = reports.get('stock', {}).get(phase)
        if st is None:
            continue
        ok = step_ok(st, C12_STEP)
        if ok is False:
            res.add(f'c12.reproduced_on_stock.{phase}', 'pass', step_detail(st, C12_STEP),
                    data=st.get('transform_check'))
        else:
            res.add(f'c12.reproduced_on_stock.{phase}', 'skip',
                    'stock exported every object at its scene position here' if ok else 'transform check did not run')


def lit_coverage_materials(fz_rep):
    """Coverage materials (materials phase) whose node makes them lit-node
    materials in Fuzion. Stock rejects the node; Fuzion lights the material
    (or, where bpy cannot parse the closure it lights, gets further than
    stock before rejecting it, as with C7 on bpy 4.4.0), and the scene's
    lights and world get the Fuzion fields."""
    return sorted(n['material'] for n in fz_rep.get('node_types', {}).values()
                  if n.get('node_type') in LIT_NODE_TYPES and n.get('material'))


def lit_project(phase, fz_rep):
    """Whether a phase's project has lit-node materials, as Fuzion's
    max_lights hook decides it (D13): the lit-node scenes, and the materials
    phase, whose coverage scene holds the lit nodes."""
    return phase in LIT_NODE_PHASES or bool(lit_coverage_materials(fz_rep or {}))


def improved_node_files(stock_rep, fz_rep):
    """Exported-file name patterns for material nodes Fuzion newly supports."""
    pats, improved = [], []
    st_nodes, fz_nodes = stock_rep.get('node_types', {}), fz_rep.get('node_types', {})
    for idname, fz in fz_nodes.items():
        st = st_nodes.get(idname, {})
        if STATUS_RANK.get(fz.get('status'), -1) > STATUS_RANK.get(st.get('status'), -1):
            improved.append(idname)
            if fz.get('material'):
                pats.append(re.compile(r'compiled/Shaders/' + re.escape(fz['material']) + r'_'))
            if fz.get('object'):
                pats.append(re.compile(r'compiled/Assets/meshes/mesh_' + re.escape(fz['object']) + r'\.'))
    return pats, improved


def jpeg_parts(path):
    """(JPEG bytes without COM segments, [comment texts]) or (None, None) if not a JPEG."""
    with open(path, 'rb') as f:
        data = f.read()
    if data[:2] != b'\xff\xd8':
        return None, None
    out, comments, i = bytearray(data[:2]), [], 2
    while i + 4 <= len(data):
        if data[i] != 0xff:
            return None, None
        marker = data[i + 1]
        if marker == 0xda:  # start of scan: everything after it is image data
            out += data[i:]
            return bytes(out), comments
        length = int.from_bytes(data[i + 2:i + 4], 'big')
        if marker == 0xfe:
            comments.append(data[i + 4:i + 2 + length].rstrip(b'\0').decode('latin-1'))
        else:
            out += data[i:i + 2 + length]
        i += 2 + length
    return None, None


# Stamp fields Blender writes into every render that change from run to run
# without changing the image: the .blend path, the wall-clock date, timings and
# memory use. Any other comment field (camera, scene, frame, samples, ...) that
# differs, or any byte outside the comment segments, is a real difference.
VOLATILE_STAMP = re.compile(r'^Blender:(File|Date|RenderTime|Memory|PeakMemory|Hostname|cycles\.[^:]+_time)$')


def envmap_metadata_only(stock_project, fuzion_project, rel):
    """Explains an env map difference: None if real, else the comment fields that differ.

    Real means: the JPEG data outside its COM segments (headers, quantisation
    and Huffman tables, the entropy-coded scan) is not byte-identical, so the
    decoded pixels can differ; or a differing comment field is not one of
    Blender's per-run stamp fields (VOLATILE_STAMP)."""
    a, ca = jpeg_parts(os.path.join(stock_project, rel))
    b, cb = jpeg_parts(os.path.join(fuzion_project, rel))
    if a is None or b is None or a != b:
        return None
    def fields(comments):  # Blender writes "Blender:<Field>:<value>"
        out = {}
        for c in comments:
            parts = c.split(':', 2)
            out[':'.join(parts[:2]) if parts[0] == 'Blender' and len(parts) > 2 else parts[0]] = c
        return out
    ka, kb = fields(ca), fields(cb)
    differ = sorted(k for k in set(ka) | set(kb) if ka.get(k) != kb.get(k))
    if any(not VOLATILE_STAMP.match(k) for k in differ):
        return None
    return differ


def load_exported(path):
    if path.endswith('.json'):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    import armpack_read
    return armpack_read.read_file(path)


def transforms_only(stock_project, fuzion_project, rel):
    """Explains a scene-file difference: None if real, else the objects whose
    transform alone differs (the C12 fix moves objects exported after an
    armature back to their scene position; nothing else may change)."""
    found = scene_only(stock_project, fuzion_project, rel, transforms=True)
    return found['moved'] if found and found['moved'] and not found['fuzion_fields'] else None


def strip_lit_scene_fields(data, lit_material):
    """Removes from Fuzion's export of a scene with lit-node materials what the
    extension adds (patches 0007 and 0008, engine/fuzion_armory/hooks.py):
    the fz_* fields of lights and worlds, and the 'fz_forward' name of a
    lit-node material's context in a deferred project (stock: 'mesh').
    Returns what was removed."""
    removed = []
    for key in ('light_datas', 'world_datas'):
        for d in data.get(key) or []:
            for k in sorted(k for k in d if k.startswith('fz_')):
                del d[k]
                removed.append(f"{d.get('name')}.{k}")
    for m in data.get('material_datas') or []:
        if lit_material.search(m.get('name') or ''):
            for c in m.get('contexts') or []:
                if c.get('name') == 'fz_forward':
                    c['name'] = 'mesh'
                    removed.append(f"{m['name']}: context fz_forward")
    return removed


def strip_d15_override(stock, fuzion, lit_material):
    """D15 (SDK patch 0013, hooks.cull_modes): a lit-node material with Goo's
    Backface Culling off is drawn from both sides, which Fuzion exports as
    the material's override_context {'cull_mode': 'none'} (what Armory's
    Two-Sided writes). Removes that from the Fuzion export where stock's
    material has no override_context at all; returns what was removed."""
    have = {m.get('name'): m for m in stock.get('material_datas') or []}
    removed = []
    for m in fuzion.get('material_datas') or []:
        name = m.get('name') or ''
        if lit_material.search(name) and m.get('override_context') == {'cull_mode': 'none'} \
                and name in have and 'override_context' not in have[name]:
            del m['override_context']
            removed.append(f"{name}: override_context cull_mode none (D15, Backface Culling off)")
    return removed


def c18_close(a, b, tol=C18_TOL):
    """Equal within tol (relative, absolute below 1): scalars or sequences.
    Binary scene data stores 32-bit floats."""
    if a is None or b is None:
        return a is None and b is None
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)) or hasattr(a, '__len__') or hasattr(b, '__len__'):
        a, b = list(a), list(b)
        return len(a) == len(b) and all(c18_close(x, y, tol) for x, y in zip(a, b))
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def strip_c18_camera(a, b, c18):
    """C18 (patch 0014): the orthographic camera's near_plane, far_plane and
    ortho may differ from stock, only where the Fuzion export holds the
    expected corrected value and the stock export the stock one (both from
    Blender's matrix, fuzion_baseline.c18_camera_record). Puts stock's values
    into b and returns the fields; None if a camera differs otherwise."""
    cam = c18.get('camera') or {}
    want, stock = c18.get('expected_fuzion') or {}, cam.get('stock') or {}
    fields = []
    for ca, cb in zip(a.get('camera_datas') or [], b.get('camera_datas') or []):
        if ca.get('name') != cam.get('data') or cb.get('name') != cam.get('data'):
            continue
        for key in ('near_plane', 'far_plane', 'ortho'):
            if json.dumps(ca.get(key), default=list) == json.dumps(cb.get(key), default=list):
                continue
            if not (c18_close(ca.get(key), stock.get(key)) and c18_close(cb.get(key), want.get(key))):
                return None
            cb[key] = ca[key]
            fields.append(f"C18 camera {cam['data']}.{key}")
    return fields


def c20_fill(c18):
    """True where the C20 setting takes effect (SDK patch 0016): the setting
    on in a Goo-node project (the report's expected_flag)."""
    return bool(((c18 or {}).get('c20') or {}).get('expected_flag'))


def c20_record(report):
    """The record the identity check reads the C18 and C20 settings from: a
    C18 scene's own ('c18'), or for the C20 frame-time scenes (perf_world_*)
    one made from their scene report (camera data name, expected flag);
    None elsewhere."""
    if report.get('c18'):
        return report['c18']
    ps = report.get('perf_scene') or {}
    if ps.get('kind') == 'world' and ps.get('camera_data'):
        return {'camera': {'data': ps['camera_data']}, 'c20': {'expected_flag': bool(ps.get('expected_flag'))}}
    return None


def strip_c20_camera(a, b, c18):
    """C20 (patch 0016): the orthographic scene camera carries
    'fz_ortho_world': true where the setting takes effect, and no camera
    carries it anywhere else (stock never does). Removes it from b and
    returns the field; None if it is where it must not be."""
    cam = (c18.get('camera') or {}).get('data')
    fields = []
    if any('fz_ortho_world' in ca for ca in a.get('camera_datas') or []):
        return None
    for cb in b.get('camera_datas') or []:
        if 'fz_ortho_world' not in cb:
            continue
        if not c20_fill(c18) or cb.get('name') != cam or cb['fz_ortho_world'] is not True:
            return None
        del cb['fz_ortho_world']
        fields.append(f'C20 camera {cam}.fz_ortho_world')
    return fields


C20_CONTEXT_SUFFIX = '_fz_ortho'
C20_WORLD_DEFINE = re.compile(r'#define _FzOrthoWorld\r?\n')
C20_VERTEX_SHADER = re.compile(r'(^|/)compiled/Shaders/World_[^/]+_fz_ortho\.vert\.glsl$')
SHADER_DATAS = re.compile(r'(^|/)compiled/Shaders/shader_datas\.(json|arm)$')


def strip_c20_contexts(contexts):
    """(the contexts without the C20 world pass's, how many were removed)."""
    kept = [c for c in contexts or [] if not str(c.get('name', '')).endswith(C20_CONTEXT_SUFFIX)]
    return kept, len(contexts or []) - len(kept)


def c20_only(stock_project, fuzion_project, rel, hs):
    """How a file differs from stock when the only difference is SDK patch
    0016's (C20, the setting in effect), else None: the world pass's vertex
    shader (a new file), and one '<world>_fz_ortho' context more in the
    world's shader data and in shader_datas, everything else equal. (The
    camera flag: strip_c20_camera; the world define in compiled.inc: c9_only.)"""
    if C20_VERTEX_SHADER.search(rel):
        return 'the World pass vertex shader (new file)' if rel not in hs else None
    m = SHADER_DATA.search(rel)
    if not ((m and m.group('mat').startswith('World_')) or SHADER_DATAS.search(rel)):
        return None
    try:
        a = load_exported(os.path.join(stock_project, rel))
        b = load_exported(os.path.join(fuzion_project, rel))
    except Exception:
        return None
    if m:
        if strip_c20_contexts(a.get('contexts'))[1]:
            return None
        kept, n = strip_c20_contexts(b.get('contexts'))
        if n != 1:
            return None
        b = dict(b, contexts=kept)
        what = 'one context more: the World pass'
    else:
        n = 0
        datas = []
        for s in b.get('shader_datas') or []:
            if str(s.get('name', '')).startswith('World_'):
                kept, k = strip_c20_contexts(s.get('contexts'))
                if k > 1:
                    return None
                n += k
                s = dict(s, contexts=kept)
            datas.append(s)
        if not n or any(strip_c20_contexts(s.get('contexts'))[1] for s in a.get('shader_datas') or []):
            return None
        b = dict(b, shader_datas=datas)
        what = f'{n} World pass context(s) more'
    if json.dumps(a, sort_keys=True, default=list) != json.dumps(b, sort_keys=True, default=list):
        return None
    return what + ' (C20, patch 0016)'


def scene_only(stock_project, fuzion_project, rel, transforms=False, lit_material=None, c18=None):
    """Explains a scene-file difference, or None if it is real. With
    transforms, objects whose transform alone differs are allowed (C12); with
    lit_material (a regex of lit-node material names), what Fuzion adds for
    lit-node materials is allowed (strip_lit_scene_fields; stock must not have
    any of it); with c18 (the report's C18 record), the corrected camera
    fields (strip_c18_camera). Returns {'moved': [...], 'fuzion_fields': [...]}."""
    try:
        a = load_exported(os.path.join(stock_project, rel))
        b = load_exported(os.path.join(fuzion_project, rel))
    except Exception:
        return None
    if not isinstance(a, dict) or not isinstance(b, dict) or 'objects' not in a or 'objects' not in b:
        return None
    fields = []
    if lit_material is not None:
        if strip_lit_scene_fields(json.loads(json.dumps(a, default=list)), lit_material):
            return None  # stock data carrying Fuzion fields is not explained by Fuzion
        fields = strip_lit_scene_fields(b, lit_material)
        fields += strip_d15_override(a, b, lit_material)
    if c18 is not None:
        c18_fields = strip_c18_camera(a, b, c18)
        if c18_fields is None:
            return None
        fields += c18_fields
        c20_fields = strip_c20_camera(a, b, c18)
        if c20_fields is None:
            return None
        fields += c20_fields

    def strip(objs, record):
        out = []
        for o in objs or []:
            o = dict(o)
            t = o.pop('transform', None)
            if record is not None:
                record[o.get('name')] = t
            o['children'] = strip(o.get('children'), record)
            out.append(o)
        return out

    ta, tb = {}, {}
    moved = []
    if transforms:
        a = dict(a, objects=strip(a['objects'], ta))
        b = dict(b, objects=strip(b['objects'], tb))
        moved = sorted(n for n in set(ta) | set(tb)
                       if json.dumps(ta.get(n), sort_keys=True, default=list) != json.dumps(tb.get(n), sort_keys=True, default=list))
    if json.dumps(a, sort_keys=True, default=list) != json.dumps(b, sort_keys=True, default=list):
        return None
    if not moved and not fields:
        return None
    return {'moved': moved, 'fuzion_fields': fields}


def material_entries_only(a_project, b_project, rel, names):
    """The material names (of `names`) whose scene entries (material_datas)
    alone make a scene file differ, or None if anything else differs."""
    try:
        a = load_exported(os.path.join(a_project, rel))
        b = load_exported(os.path.join(b_project, rel))
    except Exception:
        return None
    if not isinstance(a, dict) or not isinstance(b, dict):
        return None
    a, b = json.loads(json.dumps(a, default=list)), json.loads(json.dumps(b, default=list))

    def entries(d):
        return {m.get('name'): json.dumps(m, sort_keys=True) for m in d.get('material_datas') or []
                if m.get('name') in names}
    ea, eb = entries(a), entries(b)
    for d in (a, b):
        d['material_datas'] = [m for m in d.get('material_datas') or [] if m.get('name') not in names]
    if json.dumps(a, sort_keys=True) != json.dumps(b, sort_keys=True):
        return None
    changed = sorted(n for n in set(ea) | set(eb) if ea.get(n) != eb.get(n))
    return changed or None


def c9_only(stock_project, fuzion_project, rel, define_allowed=False, max_lights_allowed=False, c20_allowed=False):
    """How a file differs from stock when the only difference is C9 (patch 0006)
    or, in compiled.inc of a lit-node project, D13 (patch 0012), else None.
    The compositor shader may differ by the #ifdef _CToneStandard block alone;
    compiled.inc by the _CToneStandard define, only where the scene selects
    the Standard tonemap (define_allowed), and by the values of maxLights and
    maxLightsCluster where stock has Armory's 4 (max_lights_allowed), and by
    the _FzOrthoWorld world define where the C20 setting takes effect
    (c20_allowed, patch 0016)."""
    if not (COMPOSITOR_SHADER.search(rel) or
            (COMPILED_INC.search(rel) and (define_allowed or max_lights_allowed or c20_allowed))):
        return None
    try:
        with open(os.path.join(stock_project, rel), 'rb') as f:
            stock = f.read().decode('utf-8')
        with open(os.path.join(fuzion_project, rel), 'rb') as f:
            fuzion = f.read().decode('utf-8')
    except (OSError, UnicodeDecodeError):
        return None
    if COMPOSITOR_SHADER.search(rel):
        stripped, n = C9_BLOCK.subn('', fuzion, count=1)
        if n == 1 and stripped == stock and not C9_BLOCK.search(stock):
            return 'only the inactive _CToneStandard block added'
        return None
    what = []
    if c20_allowed and not C20_WORLD_DEFINE.search(stock):
        fuzion, n = C20_WORLD_DEFINE.subn('', fuzion, count=1)
        if n:
            what.append('#define _FzOrthoWorld added (C20, patch 0016: the World pass)')
    if define_allowed and not C9_DEFINE.search(stock):
        fuzion, n = C9_DEFINE.subn('', fuzion, count=1)
        if n:
            what.append('#define _CToneStandard added (stock falls back to Off)')
    if max_lights_allowed:
        ms, mf = D13_LIMITS.search(stock), D13_LIMITS.search(fuzion)
        if ms and mf and ms.groups() == ('4', '4') and mf.groups() != ms.groups():
            fuzion = fuzion[:mf.start()] + ms.group(0) + fuzion[mf.end():]
            what.append(f'maxLights {mf.group(1)} and maxLightsCluster {mf.group(2)} in place of 4 '
                        f'(D13, patch 0012: Max Lights without the atlas in lit-node projects)')
    return 'only ' + ' and '.join(what) if what and fuzion == stock else None


def explain_envmaps(a, b, keys, generator, require_identity=False):
    """Env-map differences between two exports (reports a and b) that are not
    real: ({JPEG differing only in Blender's comment fields: the fields},
    {radiance map within cmft's run-to-run jitter: details},
    {radiance map that differs and is not explained: details}).
    require_identity: the run asked for cmft without OpenCL (--cmft-opencl-off,
    D21): no radiance-map difference is explained, whatever the reports say."""
    ha, hb = a['output_hashes'], b['output_hashes']
    da, db = os.path.dirname(a['build_dir']), os.path.dirname(b['build_dir'])
    metadata_only = {}
    for k in [k for k in keys if ENVMAP_JPEG.search(k) and k in ha and k in hb]:
        fields = envmap_metadata_only(da, db, k)
        if fields is not None:
            metadata_only[k] = fields
    # cmft's radiance maps: accepted only as its CPU/GPU jitter (envmap_compare);
    # HDR mips are compared decoded for the evidence but never accepted; with
    # cmft's OpenCL off on both sides (--cmft-opencl-off, D21 option a) none is
    opencl_off = require_identity or (a.get('cmft_opencl') is False and b.get('cmft_opencl') is False)
    cmft, rejected = {}, {}
    for k in [k for k in keys if k not in metadata_only and k in ha and k in hb
              and (envmap_compare.RADIANCE_MIP.search(k) or envmap_compare.RADIANCE_HDR_MIP.search(k))]:
        found = envmap_compare.explain_radiance_difference(da, db, k, ha, hb, generator, opencl_off=opencl_off)
        (cmft if found['explained'] else rejected)[k] = found
    return metadata_only, cmft, rejected


def check_identical(res, reports, generator=(False, 'not checked'), require_identity=False):
    """`generator`: envmap_compare.generator_identical(stock SDK, Fuzion SDK).
    require_identity: --cmft-opencl-off (D21), radiance maps must be byte-identical."""
    if 'stock' not in reports:
        return
    for phase in reports['fuzion']:
        if phase in F3_PHASES and phase not in F3_STOCK_PHASES:
            continue  # not exported on the stock SDK (check_f3)
        st, fz = reports['stock'].get(phase), reports['fuzion'].get(phase)
        if not st or not fz or 'output_hashes' not in st or 'output_hashes' not in fz:
            res.add(f'regression.identical_output.{phase}', 'skip', 'export did not complete on both SDKs')
            continue
        # scenes with the AV_Rig armature
        rigged = phase.startswith('gameplay') or phase in ('lit_states', 'lit_s2r_rig_forward', 'lit_s2r_inforig_forward')
        lit = phase in LIT_NODE_PHASES
        lit_cov_material = None
        if lit:  # the lit-node materials' shaders (stock rejects Shader to RGB); C2 in the rig scene
            allowed = [re.compile(r'compiled/Shaders/S2R_')] + (list(ALLOWED_GAMEPLAY_DIFFS) if rigged else [])
            why = 'the lit-node materials\' shader files' + (' and the C2 action file' if rigged else '')
            if phase in TOON_S2R_PHASES:  # D18: Fuzion shades the Toon BSDF, stock does not read it
                allowed.append(re.compile(r'compiled/Shaders/' + TOON_DIRECT_MATERIAL + '_'))
                why += f' and the Toon BSDF material {TOON_DIRECT_MATERIAL}\'s shader files (D18)'
        elif rigged:
            allowed, why = list(ALLOWED_GAMEPLAY_DIFFS), 'C2 action file'
        elif phase == 'materials':
            allowed, improved = improved_node_files(st, fz)
            why = f'files of newly supported nodes {improved}' if improved else 'none'
            lit_cov = lit_coverage_materials(fz)
            if lit_cov:  # their shader files, and the scene's Fuzion light/world fields
                allowed += [re.compile(r'compiled/Shaders/' + re.escape(m) + r'_') for m in lit_cov]
                why = (why + '; ' if improved else '') + f'lit-node coverage materials {lit_cov}'
                lit_cov_material = re.compile('^(' + '|'.join(re.escape(m) for m in lit_cov) + ')$')
        elif phase == 'npr_twirl':  # everything except the Twirl material and the mesh it shades
            mat = (fz.get('twirl') or {}).get('material', 'NPR_Twirl_Mat')
            allowed = [re.compile(r'compiled/Shaders/' + re.escape(mat) + '_'),
                       re.compile(r'compiled/Assets/meshes/mesh_TwirlPlane\.')]
            why = 'Twirl material and its mesh'
        else:  # lit_transfer, perf_lights_*, identity_*: Goo-free, no Fuzion fix applies
            allowed, why = [], 'none'
        hs, hf = st['output_hashes'], fz['output_hashes']
        diff = sorted(k for k in set(hs) | set(hf) if hs.get(k) != hf.get(k))
        unexpected = [k for k in diff if not any(p.search(k) for p in allowed)]
        metadata_only, cmft, cmft_rejected = explain_envmaps(st, fz, unexpected, generator, require_identity)
        unexpected = [k for k in unexpected if k not in metadata_only and k not in cmft]
        if cmft:
            res.add(f'regression.envmap_cmft_jitter.{phase}', 'info',
                    '; '.join(f"{k.rsplit('/', 1)[-1]}: {v['pixels_differing']} of {v['pixels']} pixels differ, "
                              f"at most {v['max_level_diff']} levels, mean {v['mean_level_diff']} levels"
                              for k, v in cmft.items())
                    + f' - cmft radiance filter run-to-run difference: same generator ({generator[1]}), same '
                      'input map and irradiance, same JPEG coding (docs/phase3/M1_RETEST_ANALYSIS.md section 9)',
                    data=cmft)
        # C20 (patch 0016), only where the setting takes effect: the World
        # pass's context, its vertex shader, the camera flag and the define
        c20_on = lit and c20_fill(c20_record(fz))
        c20 = {}
        if c20_on:
            for k in [k for k in unexpected if k in hf]:
                what = c20_only(os.path.dirname(st['build_dir']), os.path.dirname(fz['build_dir']), k, hs)
                if what:
                    c20[k] = what
        unexpected = [k for k in unexpected if k not in c20]
        c9 = {}
        for k in [k for k in unexpected if k in hs and k in hf]:
            what = c9_only(os.path.dirname(st['build_dir']), os.path.dirname(fz['build_dir']), k,
                           define_allowed=phase == 'lit_transfer' or lit,
                           max_lights_allowed=lit_project(phase, fz), c20_allowed=c20_on)
            if what:
                c9[k] = what
        unexpected = [k for k in unexpected if k not in c9]
        # Armory reuses an identical vertex shader of an earlier material under
        # that material's name: when an earlier material's shaders change (a
        # Toon BSDF Fuzion now shades, D18), a later material can name a
        # different file with the same text. Explained only when the shader
        # data match and every shader each context uses has the same text.
        # Everything else in the data must be equal (shader_text.shared_shader_names).
        shared = {}
        for k in [k for k in unexpected if SHADER_DATA.search(k) and k in hs and k in hf]:
            renamed = shader_text.shared_shader_names(os.path.join(st['build_dir'], 'compiled', 'Shaders'),
                                                      os.path.join(fz['build_dir'], 'compiled', 'Shaders'),
                                                      SHADER_DATA.search(k).group('mat'))
            if renamed:
                shared[k] = renamed
        unexpected = [k for k in unexpected if k not in shared]
        moved, lit_fields = {}, {}
        if rigged or lit or lit_cov_material:
            for k in [k for k in unexpected if SCENE_FILE.search(k) and k in hs and k in hf]:
                found = scene_only(os.path.dirname(st['build_dir']), os.path.dirname(fz['build_dir']), k,
                                   transforms=rigged,
                                   lit_material=S2R_MATERIAL if lit else lit_cov_material,
                                   c18=c20_record(fz) if lit else None)
                if found:
                    if found['moved']:
                        moved[k] = found['moved']
                    if found['fuzion_fields']:
                        lit_fields[k] = found['fuzion_fields']
            unexpected = [k for k in unexpected if k not in moved and k not in lit_fields]
        note = ''
        if metadata_only:
            note = ('; env maps identical except Blender\'s JPEG comment metadata ('
                    + ', '.join(f'{k.rsplit("/", 1)[-1]}: {", ".join(v)}' for k, v in metadata_only.items()) + ')')
        if cmft_rejected:
            note += ('; radiance maps NOT explained by cmft jitter ('
                     + ', '.join(f"{k.rsplit('/', 1)[-1]}: {'; '.join(v['reasons'])}" for k, v in cmft_rejected.items())
                     + ')')
        if c9:
            note += ('; identical except the C9 Standard output transform'
                     + (' and the D13 light limits' if any('D13' in v for v in c9.values()) else '') + ' ('
                     + ', '.join(f'{k.rsplit("/", 1)[-1]}: {v}' for k, v in c9.items()) + ')')
        if moved:
            note += ('; scene files identical except C12 object transforms ('
                     + ', '.join(f'{k.rsplit("/", 1)[-1]}: {", ".join(v)}' for k, v in moved.items()) + ')')
        if lit_fields:
            note += ('; scene files identical except the Fuzion light/world fields and context names of lit-node '
                     'materials (' + ', '.join(f'{k.rsplit("/", 1)[-1]}: {len(v)} fields' for k, v in lit_fields.items()) + ')')
            c18_seen = sorted({f for v in lit_fields.values() for f in v if f.startswith('C18 ')})
            if c18_seen:
                note += f'; corrected camera fields (C18, as expected): {c18_seen}'
            c20_seen = sorted({f for v in lit_fields.values() for f in v if f.startswith('C20 ')})
            if c20_seen:
                note += f'; camera flag (C20, as expected): {c20_seen}'
        if cmft:
            note += ('; radiance maps within cmft\'s run-to-run jitter ('
                     + ', '.join(f"{k.rsplit('/', 1)[-1]}: max {v['max_level_diff']}, mean {v['mean_level_diff']} levels"
                                 for k, v in cmft.items()) + ')')
        if c20:
            note += ('; World pass of the C20 setting (patch 0016, as expected): '
                     + ', '.join(f"{k.rsplit('/', 1)[-1]}: {v}" for k, v in c20.items()))
        if shared:
            note += ('; shader data identical except the names of shared shader files with the same text ('
                     + ', '.join(f"{k.rsplit('/', 1)[-1]}: " + ', '.join(f'{c} {a} -> {b}' for c, (a, b) in v.items())
                                 for k, v in shared.items()) + ')')
        explained = set(metadata_only) | set(moved) | set(c9) | set(lit_fields) | set(cmft) | set(shared) | set(c20)
        res.check(f'regression.identical_output.{phase}', not unexpected,
                  f'{len(hf)} files compared; differences limited to {why}: '
                  f'{[k for k in diff if k not in explained] or "none"}{note}',
                  f'unexpected differences: {unexpected[:20]}{note}',
                  data={'differences': diff, 'envmap_metadata_only': metadata_only, 'c12_transforms_only': moved,
                        'c9_only': c9, 'lit_scene_fields': lit_fields, 'envmap_cmft_jitter': cmft,
                        'shared_shader_names_only': shared, 'c20_world_pass': c20,
                        'envmap_not_explained': cmft_rejected})


def check_material_coverage(res, reports):
    st = reports.get('stock', {}).get('materials')
    fz = reports.get('fuzion', {}).get('materials')
    if not fz:
        return
    if not st:
        res.add('regression.material_coverage', 'skip', 'no stock materials report to compare with')
        return
    worse, better = [], []
    for idname, f in fz.get('node_types', {}).items():
        s = st.get('node_types', {}).get(idname, {})
        rf, rs = STATUS_RANK.get(f.get('status'), -1), STATUS_RANK.get(s.get('status'), -1)
        if rf < rs:
            worse.append(f"{idname}: {s.get('status')} -> {f.get('status')}")
        elif rf > rs:
            better.append(f"{idname}: {s.get('status')} -> {f.get('status')}")
    counts = {}
    for f in fz.get('node_types', {}).values():
        counts[f.get('status')] = counts.get(f.get('status'), 0) + 1
    res.check('regression.material_coverage', not worse, f'no node lost support; improved: {better or "none"}; '
              f'Fuzion status counts {counts}', f'nodes lost support: {worse}', data={'improved': better, 'counts': counts})


def _toon_nodes(t):
    return ', '.join(f"{k}: {'extension' if v else 'stock path'}" for k, v in sorted((t.get('nodes') or {}).items()))


def check_toon(res, reports):
    """D18 (SDK patch 0015): the Toon BSDF.

      toon.identity_toon_<R>.left_to_stock   Goo-free project: the extension
                     is registered for BSDF_TOON with a condition, the
                     condition declines every Toon BSDF, and Armory warns
                     "not supported" for each Toon material, as stock does
                     (regression.identical_output: byte-identical to stock)
      toon.identity_toon_<R>.stock_warns     the stock reference does the same
      toon.lit_s2r_toon_<R>.parsed_in_goo_project
                     Goo-node project: every Toon BSDF goes to the extension,
                     no "not supported" warning
      toon.lit_s2r_toon_<R>.armory_path_shaders_equal_diffuse
                     the Toon BSDF material on Armory's own path generates
                     the shaders of its Diffuse BSDF twin, except the clamp
                     of the Toon colour to non-negative values
      toon.lit_s2r_toon_<R>.lit_node_shaders_equal_diffuse
                     the lit-node materials (Toon BSDF -> Shader to RGB)
                     generate the shaders of the same materials with a
                     Diffuse BSDF (lit_s2r_lights_<R>), except the clamp
      toon.identity_toon_forward.cache_follows_eligibility
                     with Armory's build cache on and the Toon material
                     untouched, its shader follows the project gaining and
                     losing a Goo-node material (patch 0015's signature);
                     with that signature hook disabled the stale shader is
                     kept, so the check can fail (fuzion_baseline
                     toon_cache_check)
    The images (Goo vs Krom, both vs the analytic Diffuse reference) are
    check_s2r's, with the other lit-node scenes."""
    for phase in TOON_IDENTITY_PHASES:
        fz = reports.get('fuzion', {}).get(phase)
        if fz is None:
            continue
        t = fz.get('toon') or {}
        ok = (t.get('extension_registered') is True and t.get('conditional') is True
              and t.get('project_has_goo_nodes') is False and bool(t.get('nodes'))
              and not any(t['nodes'].values())
              and set(t.get('materials') or []) == set(TOON_IDENTITY_MATERIALS)
              and set(t.get('warned_materials') or []) == set(TOON_IDENTITY_MATERIALS))
        res.check(f'toon.{phase}.left_to_stock', ok,
                  f"BSDF_TOON registered with a condition; no Goo-node materials, so it declines every Toon BSDF "
                  f"({_toon_nodes(t)}); Armory warns 'not supported' for {t.get('warned_materials')}, as stock does",
                  f'not left to stock Armory: {t or "no Toon record (the export did not complete)"}', data=t)
        st = reports.get('stock', {}).get(phase)
        if st is not None:
            ts = st.get('toon') or {}
            res.check(f'toon.{phase}.stock_warns',
                      set(ts.get('warned_materials') or []) == set(TOON_IDENTITY_MATERIALS)
                      and ts.get('extension_registered') is False,
                      f"stock Armory: 'not supported' for {ts.get('warned_materials')}",
                      f'stock reference unexpected (is --stock-sdk really unpatched?): {ts}', data=ts)
    fz = reports.get('fuzion', {}).get('identity_toon_forward')
    if fz is not None:
        tc = fz.get('toon_cache') or {}
        steps = tc.get('steps') or []
        got = {st['step']: (st['shader'], st['written']) for st in steps}
        suffixes_ok = bool(steps) and all(
            (st['signature_suffix'] == '|ext:BSDF_TOON') == st['project_has_goo_nodes'] for st in steps)
        ok = tc.get('available') is True and tc.get('cache_build') is True and got == TOON_CACHE_EXPECTED \
            and suffixes_ok
        res.check('toon.identity_toon_forward.cache_follows_eligibility', ok,
                  f"build cache on, {tc.get('material')} untouched: "
                  + '; '.join(f"{st['step']}: {st['shader']} shader, {'written' if st['written'] else 'kept'}"
                              for st in steps)
                  + ' (control: patch 0015\'s signature hook disabled, so the stale shader is kept)',
                  'the Toon shader does not follow the project\'s Goo-node materials through the build cache: '
                  + (f'{got} (expected {TOON_CACHE_EXPECTED}; signature suffixes '
                     f"{[(st['step'], st['signature_suffix']) for st in steps]})"
                     if tc.get('available') else f'check not run: {tc or "no record (the export did not complete)"}'),
                  data=tc)
    for phase in TOON_S2R_PHASES:
        fz = reports.get('fuzion', {}).get(phase)
        if fz is None:
            continue
        t = fz.get('toon') or {}
        ok = (t.get('extension_registered') is True and t.get('conditional') is True
              and t.get('project_has_goo_nodes') is True and bool(t.get('nodes')) and all(t['nodes'].values())
              and not t.get('warnings') and TOON_DIRECT_MATERIAL in (t.get('materials') or []))
        res.check(f'toon.{phase}.parsed_in_goo_project', ok,
                  f'Goo-node project: every Toon BSDF goes to the extension ({_toon_nodes(t)}), no warning',
                  f'Toon BSDF not handled as D18 requires: {t or "no Toon record (the export did not complete)"}',
                  data=t)
        twins = t.get('twins') or {}
        res.check(f'toon.{phase}.armory_path_shaders_equal_diffuse', twins.get('ok') is True,
                  f"{TOON_DIRECT_MATERIAL} draws with its Diffuse BSDF twin's shader data and shaders "
                  f"({', '.join(sorted(twins.get('shaders') or {}))}) except {twins.get('extra_clamps')} clamp(s) "
                  f"of the colour to >= 0",
                  f'Toon vs Diffuse twin shaders: {twins or "not compared (the export did not complete)"}',
                  data=twins)
        twin_phase = phase.replace('_toon_', '_lights_')
        lf = reports.get('fuzion', {}).get(twin_phase)
        if not (lf and lf.get('build_dir') and fz.get('build_dir')):
            res.add(f'toon.{phase}.lit_node_shaders_equal_diffuse', 'skip',
                    f'needs a completed {twin_phase} export in the same run')
        else:
            found = {mat: shader_text.compare_materials(
                os.path.join(fz['build_dir'], 'compiled', 'Shaders'), mat,
                os.path.join(lf['build_dir'], 'compiled', 'Shaders'), mat)
                for mat in ('S2R_Sphere_Mat', 'S2R_Plane_Mat')}
            res.check(f'toon.{phase}.lit_node_shaders_equal_diffuse', all(v['ok'] for v in found.values()),
                      '; '.join(f"{mat}: {len(v['shaders'])} shaders equal {twin_phase}'s (Diffuse BSDF) except "
                                f"{v['extra_clamps']} clamp(s)" for mat, v in found.items()),
                      f'lit-node Toon vs Diffuse shaders: {found}', data=found)
        st = reports.get('stock', {}).get(phase)
        if st is not None:
            ts = st.get('toon') or {}
            res.check(f'toon.{phase}.stock_warns', TOON_DIRECT_MATERIAL in (ts.get('warned_materials') or []),
                      f"stock Armory: 'not supported' for {ts.get('warned_materials')}",
                      f'stock reference unexpected: {ts}', data=ts)


# Exported with --previous-fuzion-sdk too (gate 2b: FuzionSDK-si-2a-r2, the
# accepted gate 2a SDK): every scene but the ones gate 2b adds with light
# groups must export byte for byte as the previous validated Fuzion SDK
# exports it - gameplay, identity, every lit-node, Toon, C18, C20 and gate 2a
# Shader Info scene and the frame-time scenes (export only). Allowed
# differences (check_previous_fuzion): the materials phase's coverage
# materials of nodes the previous SDK rejected (none expected against
# si-2a-r2; kept for an older --previous-fuzion-sdk), and in info_fallback_*
# the fz_groups fields of its grouped light (D26, D28), nothing else.
# F3-A (A9): the F3 phases' main exports (fresh, Batch Materials off) are in
# it too, with no allowance; their sub-runs are compared in check_f3. The
# two controls run on the previous SDK too: their main export, with this
# SDK's hooks unregistered, must equal the previous SDK's.
PREVIOUS_SDK_PHASES = tuple(p for p in ALL_PHASES if p not in GATE_2B_PHASES)


GROUP_FIELD = re.compile(r'^fz_groups_[0-3]$')


def group_fields_only(prev_project, fz_project, rel):
    """Gate 2b (D26, D28) in info_fallback_*: a scene file that differs from
    the previous SDK's only in the fz_groups_0..3 fields this SDK adds to
    light data entries (the canonical light-group words of a light in a
    named group). Returns ['<light>.fz_groups_<i>', ...], or None when
    anything else differs, when the previous export already has such a field
    or when a value is not a 32-bit integer."""
    try:
        a = load_exported(os.path.join(prev_project, rel))
        b = load_exported(os.path.join(fz_project, rel))
    except Exception:
        return None
    if not isinstance(a, dict) or not isinstance(b, dict):
        return None
    a, b = json.loads(json.dumps(a, default=list)), json.loads(json.dumps(b, default=list))
    if any(GROUP_FIELD.match(k) for ld in a.get('light_datas') or [] for k in ld):
        return None
    found = []
    for ld in b.get('light_datas') or []:
        for k in sorted(k for k in ld if GROUP_FIELD.match(k)):
            v = ld.pop(k)
            if not isinstance(v, int) or isinstance(v, bool) or not -2 ** 31 <= v < 2 ** 31:
                return None
            found.append(f"{ld.get('name')}.{k}")
    return found if found and a == b else None


def check_previous_fuzion(res, reports, generator, require_identity=False):
    """regression.previous_fuzion_identical.<phase>: byte-identical exports
    on this Fuzion SDK and on --previous-fuzion-sdk (env maps: Blender's JPEG
    comment metadata and cmft's jitter only, as in check_identical)."""
    for phase, pr in sorted((reports.get('previous') or {}).items()):
        fz = reports.get('fuzion', {}).get(phase)
        cid = f'regression.previous_fuzion_identical.{phase}'
        if not pr or not fz or 'output_hashes' not in pr or 'output_hashes' not in fz:
            res.add(cid, 'fail', 'the export did not complete on both Fuzion SDKs')
            continue
        hp, hf = pr['output_hashes'], fz['output_hashes']
        diff = sorted(k for k in set(hp) | set(hf) if hp.get(k) != hf.get(k))
        metadata_only, cmft, rejected = explain_envmaps(pr, fz, diff, generator, require_identity)
        unexpected = [k for k in diff if k not in metadata_only and k not in cmft]
        improved_note = ''
        if phase == 'materials':
            # Nodes this SDK newly translates (gate 2a: Shader Info on Goo): their
            # coverage materials' shader files and scene entries, nothing else
            pats, improved = improved_node_files(pr, fz)
            names = sorted(fz['node_types'][i]['material'] for i in improved
                           if (fz.get('node_types') or {}).get(i, {}).get('material'))
            files = [k for k in unexpected if any(p.search(k) for p in pats)]
            shared = {k: r for k in unexpected if k not in files and SHADER_DATA.search(k) and k in hp and k in hf
                      for r in [shader_text.shared_shader_names(
                          os.path.join(pr['build_dir'], 'compiled', 'Shaders'),
                          os.path.join(fz['build_dir'], 'compiled', 'Shaders'), SHADER_DATA.search(k).group('mat'))]
                      if r}
            entries = {k: e for k in unexpected if names and SCENE_FILE.search(k) and k in hp and k in hf
                       for e in [material_entries_only(os.path.dirname(pr['build_dir']),
                                                       os.path.dirname(fz['build_dir']), k, names)] if e}
            # H10: Armory writes one file per identical shader text and names it
            # after the first material that writes it (assets.shader_equal links
            # the later ones, make_shader.write_shader skips linked shaders). A
            # newly translated coverage material that sorts first can produce a
            # shader identical to an existing material's, which then refers to
            # the new file and no longer writes its own. Only that absent old file
            # is explained: its material's data differs only in the name
            # (shared_shader_names compared both texts), the new file is a newly
            # translated material's, and the old file is gone, not changed.
            merged = {}
            for k, ren in shared.items():
                prefix = k.rsplit('/', 1)[0] + '/'
                for old_name, new_name in ren.values():
                    old, new = prefix + old_name, prefix + new_name
                    if (old in unexpected and old in hp and old not in hf and new in hf
                            and any(p.search(new) for p in pats)):
                        merged[old] = new
            explained = set(files) | set(shared) | set(entries) | set(merged)
            unexpected = [k for k in unexpected if k not in explained]
            if explained:
                improved_note = (f'; newly translated nodes {improved}: their materials\' files {files}'
                                 + (f', shared shader names {sorted(shared)}' if shared else '')
                                 + (', shader files no longer written because Armory reuses the identical '
                                    f'file of a newly translated material {merged}' if merged else '')
                                 + (f', scene entries of {sorted({m for v in entries.values() for m in v})}'
                                    if entries else ''))
        groups = {}
        if phase in INFO_FALLBACK_PHASES:
            # D26/D28: the grouped light's canonical group words, nothing else
            for k in [k for k in unexpected if SCENE_FILE.search(k) and k in hp and k in hf]:
                found = group_fields_only(os.path.dirname(pr['build_dir']), os.path.dirname(fz['build_dir']), k)
                if found:
                    groups[k] = found
            unexpected = [k for k in unexpected if k not in groups]
            if groups:
                improved_note += ('; scene files identical except the light-group fields gate 2b adds (D26): '
                                  + ', '.join(f"{k.rsplit('/', 1)[-1]}: {v}" for k, v in groups.items()))
        note = improved_note
        if metadata_only:
            note += f'; env maps differing in JPEG comment metadata only: {sorted(metadata_only)}'
        if cmft:
            note += f'; radiance maps within cmft\'s run-to-run jitter: {sorted(cmft)}'
        res.check(cid, not unexpected, f'{len(hf)} files identical to the previous Fuzion SDK\'s export{note}',
                  f'differs from the previous Fuzion SDK\'s export: {unexpected[:20]}{note}',
                  data={'differences': diff, 'envmap_metadata_only': metadata_only, 'envmap_cmft_jitter': cmft,
                        'envmap_not_explained': rejected, 'group_fields_only': groups})


# Every radiance map Armory writes for a world probe: cmft's mips and the
# base map, JPEG or Radiance HDR
RADIANCE_ANY = re.compile(r'(^|/)compiled/Assets/envmaps/[^/]+_radiance(_\d+)?\.(jpe?g|hdr)$')


def radiance_pairs(reports):
    """[(label, report a, report b)] of the export pairs whose radiance maps the
    suite compares: stock and Fuzion, and the previous and this Fuzion SDK."""
    pairs = []
    for other in ('stock', 'previous'):
        for phase, rep in sorted((reports.get(other) or {}).items()):
            fz = (reports.get('fuzion') or {}).get(phase)
            if rep and fz and 'output_hashes' in rep and 'output_hashes' in fz:
                pairs.append((f'{other}/{phase}', rep, fz))
    return pairs


def check_cmft_mode(res, reports, opencl_off):
    """D21: the cmft mode of every export, and with --cmft-opencl-off whether
    cmft's CPU path wrote the same radiance maps in every compared pair.

      sdk.cmft_mode
          with --cmft-opencl-off: every export recorded Armory's preference
          'CMFT: Use OpenCL' off (set in the harness's isolated Blender
          profile); fails if any export recorded it on or not at all.
          Otherwise INFO: Armory's default (OpenCL on).
      regression.radiance_maps_reproducible
          with --cmft-opencl-off: every radiance map present in both exports
          of a compared pair is byte-identical (two independent cmft runs on
          the same world); fails naming the maps that differ. Skipped when no
          export wrote radiance maps (world probes off). Without the option
          INFO: the same count, for the record."""
    modes = {}
    for side, by_phase in reports.items():
        for phase, rep in (by_phase or {}).items():
            if rep is not None:
                modes[f'{side}/{phase}'] = rep.get('cmft_opencl')
    on = sorted(k for k, v in modes.items() if v is True)
    unknown = sorted(k for k, v in modes.items() if v is None)
    if opencl_off:
        res.check('sdk.cmft_mode', not on and not unknown and bool(modes),
                  f"cmft without OpenCL (--cmft-opencl-off, D21): Armory's preference 'CMFT: Use OpenCL' recorded "
                  f"off in all {len(modes)} exports",
                  f"--cmft-opencl-off was given, but {len(on)} export(s) recorded OpenCL on {on[:6]} and "
                  f"{len(unknown)} recorded no cmft mode {unknown[:6]}", data={'exports': modes})
    else:
        res.add('sdk.cmft_mode', 'info',
                f"Armory's default, cmft with OpenCL, in {sum(1 for v in modes.values() if v)} of {len(modes)} "
                f"exports; this run does not establish byte-identical radiance maps (D21: --cmft-opencl-off)",
                data={'exports': modes})
    compared, same, differing = 0, 0, []
    for label, a, b in radiance_pairs(reports):
        ha, hb = a['output_hashes'], b['output_hashes']
        for k in sorted(k for k in set(ha) & set(hb) if RADIANCE_ANY.search(k)):
            compared += 1
            if ha[k] == hb[k]:
                same += 1
            else:
                differing.append(f"{label}: {k.rsplit('/', 1)[-1]}")
    cid = 'regression.radiance_maps_reproducible'
    text = f'{same} of {compared} radiance maps byte-identical in {len(radiance_pairs(reports))} compared export pairs'
    if not compared:
        res.add(cid, 'skip', 'no export wrote radiance maps (world probes off)')
    elif opencl_off:
        res.check(cid, not differing, text + ' (cmft on the CPU in every export)',
                  text + f'; cmft without OpenCL still wrote different maps: {differing[:12]}',
                  data={'compared': compared, 'identical': same, 'differing': differing})
    else:
        res.add(cid, 'info', text + " (Armory's default, OpenCL on; not the D21 acceptance mode)"
                + (f'; differing: {differing[:12]}' if differing else ''),
                data={'compared': compared, 'identical': same, 'differing': differing})


def check_twirl_export(res, reports):
    fz = reports.get('fuzion', {}).get('npr_twirl')
    if fz is None:
        return
    ok = step_ok(fz, 'Twirl node translated to GLSL')
    kind = (fz.get('twirl') or {}).get('kind')
    res.check('npr.twirl.fuzion_translates', ok is True,
              f"node {fz.get('twirl', {}).get('node')} ({kind}); shaders {list((fz.get('twirl') or {}).get('shaders_using_fz_twirl', {}))}",
              step_detail(fz, 'Twirl node translated to GLSL'))
    st = reports.get('stock', {}).get('npr_twirl')
    if st is not None:
        sok = step_ok(st, 'Twirl node translated to GLSL')
        res.check('npr.twirl.stock_rejects', sok is False, 'stock Armory reports the node as not supported',
                  'stock SDK translated Twirl: is --stock-sdk really unpatched?')


def run_glsl_check(args, build, out, extra=()):
    cmd = [args.gl_python or sys.executable, os.path.join(HERE, 'glsl_exec_check.py'), '--build', build,
           '--material', 'NPR_Twirl_Mat', '--mesh', 'TwirlPlane', '--scene', 'NPRTwirl', '--out', out, *extra]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if r.returncode == 0:
        return 0, r.stdout.strip().splitlines()[-1]  # the JSON summary line
    return r.returncode, (r.stdout + r.stderr).strip()


def compare(ref, test, out_prefix, band=None, exclude=None):
    """Plan 6.4 tolerances; with `band` (pixels near shadow edges) the main
    tolerances apply outside it and the band has its own (S2R_BAND_*).
    `exclude`: pixels counted nowhere (stock-material objects in a lit-node
    scene, whose shading is stock Armory's; references.s2r_exclude_mask)."""
    import parity_lib
    if band is None:
        return parity_lib.compare_files(ref, test, out_prefix, exclude=exclude)
    return parity_lib.compare_files(ref, test, out_prefix, band=band, band_threshold=S2R_BAND_THRESHOLD,
                                    band_max_over_pct=S2R_BAND_MAX_OVER_PCT, exclude=exclude)


def check_parity(args, res, reports, work, blender_info):
    fz = reports.get('fuzion', {}).get('npr_twirl')
    if not fz or not fz.get('build_dir'):
        return
    try:
        import numpy  # noqa: F401
        import parity_lib
        import references
    except ImportError:
        res.add('parity.twirl', 'skip', 'numpy not installed for the test runner')
        return
    pdir = os.path.join(work, 'parity')
    os.makedirs(pdir, exist_ok=True)
    tw = fz.get('twirl') or {}
    analytic = os.path.join(pdir, 'twirl_analytic.png')
    parity_lib.write_png(analytic, references.npr_twirl(512, 512, tw.get('amount', 8.0), tw.get('checker_scale', 8.0)))
    metrics = {}

    def record(cid, ref, test, expect_ok=True, note=''):
        r = compare(ref, test, os.path.join(pdir, cid.replace('parity.twirl.', '')))
        metrics[cid] = r['metrics']
        m = r['metrics']
        summary = (f"{note}identical pixels {m['identical_pixels_pct']}%, mean dE_OK {m['delta_e_ok_mean']}, "
                   f"over-threshold {m['pixels_over_threshold_pct']}%, SSIM {m['ssim_lightness']}")
        if expect_ok:
            res.check(cid, r['ok'], summary, '; '.join(r['reasons']) + ' | ' + summary, data=m)
        else:
            res.check(cid, not r['ok'], 'differs as expected: ' + summary, 'unexpectedly matched: ' + summary, data=m)
        return r

    # 1. Generated GLSL executed on a software/desktop GPU.
    glsl_fz = os.path.join(pdir, 'twirl_glsl_fuzion.ppm')
    rc, out = run_glsl_check(args, fz['build_dir'], glsl_fz)
    if rc == 3:
        res.add('parity.twirl.glsl_fuzion_vs_analytic', 'skip', out[-300:])
    elif rc != 0:
        res.add('parity.twirl.glsl_fuzion_vs_analytic', 'fail', out[-500:])
    else:
        record('parity.twirl.glsl_fuzion_vs_analytic', analytic, glsl_fz,
               note='Armory-generated vert+frag on ' + json.loads(out)['gl']['GL_RENDERER'] + ': ')
        st = reports.get('stock', {}).get('npr_twirl')
        if st and st.get('build_dir'):
            glsl_st = os.path.join(pdir, 'twirl_glsl_stock.ppm')
            if run_glsl_check(args, st['build_dir'], glsl_st)[0] == 0:
                record('parity.twirl.sensitivity_stock_differs', analytic, glsl_st, expect_ok=False)
        if args.goo_source:
            glsl_goo = os.path.join(pdir, 'twirl_glsl_goo_nodes.ppm')
            rc2, out2 = run_glsl_check(args, fz['build_dir'], glsl_goo, ('--goo-source', args.goo_source,
                                       '--amount', str(tw.get('amount', 8.0)), '--scale', str(tw.get('checker_scale', 8.0))))
            if rc2 == 0:
                record('parity.twirl.glsl_goo_nodes_vs_fuzion', glsl_goo, glsl_fz,
                       note="Goo Engine's node_twirl/node_tex_checker vs Fuzion, same GPU: ")
                record('parity.twirl.glsl_goo_nodes_vs_analytic', analytic, glsl_goo)
            else:
                res.add('parity.twirl.glsl_goo_nodes_vs_fuzion', 'fail', out2[-500:])
        else:
            res.add('parity.twirl.glsl_goo_nodes_vs_fuzion', 'skip', 'no --goo-source given')

    # 2. Krom runtime capture.
    capture = ((fz.get('run') or {}).get('capture'))
    if capture and os.path.isfile(capture):
        record('parity.twirl.krom_vs_analytic', analytic, capture, note='Krom runtime capture: ')
    else:
        res.add('parity.twirl.krom_vs_analytic', 'skip', 'no Krom capture (run with --compile --run on a desktop)')

    # 3. Goo Engine render of the same .blend.
    goo_png = None
    if args.goo_render:
        if not (args.blender and blender_info.get('goo')):
            res.add('parity.twirl.goo_render_vs_analytic', 'skip', '--goo-render needs --blender pointing at Goo Engine')
        else:
            blend = os.path.join(os.path.dirname(fz['build_dir']), 'fuzion_baseline.blend')
            goo_png = os.path.join(pdir, 'twirl_goo_render.png')
            env = isolated_env(os.path.join(work, '_isolated_profile', 'goo_render'))
            cmd = blender_cmd(args, os.path.join(REPO, 'tools', 'parity', 'goo_reference_render.py'),
                              ['--out', goo_png], blend=blend)
            r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=1800)
            with open(os.path.join(pdir, 'goo_render.log'), 'w', encoding='utf-8') as f:
                f.write(r.stdout + r.stderr)
            if os.path.isfile(goo_png + '.ppm'):
                record('parity.twirl.goo_render_vs_analytic', analytic, goo_png + '.ppm', note='Goo Engine render: ')
                if capture and os.path.isfile(capture):
                    record('parity.twirl.krom_vs_goo_render', goo_png + '.ppm', capture)
            else:
                res.add('parity.twirl.goo_render_vs_analytic', 'fail', (r.stdout + r.stderr)[-500:])
    else:
        res.add('parity.twirl.goo_render_vs_analytic', 'skip', 'no --goo-render requested')
    return metrics


def shadow_bias_note(images):
    """'shadow maps for the <convention> bias ...; ' from the GLSL renders'
    records (lit_scene_check, shadow_maps.build): which of Armory's shadow
    bias matrices (OpenGL or Direct3D 11, read from the build's krom.js) the
    maps were drawn for, and which uploaded light matrices confirmed it.
    Empty for scenes without shadow maps."""
    conventions, checked, unchecked = set(), set(), set()
    for img in images:
        try:
            with open(img + '.json', encoding='utf-8') as f:
                bias = (json.load(f).get('shadows') or {}).get('bias')
        except (OSError, ValueError, AttributeError):
            continue
        if not bias:
            continue
        conventions.add(bias.get('convention'))
        for name, result in (bias.get('verified') or {}).items():
            (checked if str(result).startswith('matches') else unchecked).add(name)
    if not conventions:
        return ''
    text = f"shadow maps for the {'/'.join(sorted(map(str, conventions)))} bias compiled into the game"
    if checked:
        text += f" (confirmed by {', '.join(sorted(checked))})"
    else:
        text += ' (no single sun or spot shadow matrix in this scene to confirm it with)'
    if unchecked:
        text += f"; not confirmed: {', '.join(sorted(unchecked))}"
    return text + '; '


def run_lit_scene_check(args, rep, state, out):
    """Draws a lit_s2r build with its generated shaders and the light uniforms
    its headless run uploaded for `state` (tools/tests/lit_scene_check.py).
    Returns (returncode, text): 3 when there is no OpenGL 4.5 context."""
    headless = (rep.get('headless') or {}).get('report')
    if not headless or not os.path.isfile(headless):
        return None, 'no headless run report (run the suite with --headless: the uniforms come from it)'
    s2r = rep.get('s2r') or {}
    if (s2r.get('shadows') or {}).get('atlas'):
        return None, 'the shadow-map atlas is not modelled by lit_scene_check (this scene is checked in Krom)'
    context = 'fz_forward' if s2r.get('renderer') == 'Deferred' else 'mesh'
    cmd = [args.gl_python or sys.executable, os.path.join(HERE, 'lit_scene_check.py'), '--build', rep['build_dir'],
           '--scene', 'LitS2R', '--context', context, '--headless-report', headless, '--state', state, '--out', out]
    if s2r.get('shadows'):  # draws the shadow maps too, with each light's matrix from the probe's states file
        cmd.append('--shadows')
    for ob in s2r.get('objects') or []:  # mixed scene (D15): stock objects only cast shadows here
        if ob.get('stock'):
            cmd += ['--stock-material', ob['material']]
    for mat in s2r.get('stock_materials') or []:  # C18 stock panels, Toon scenes' Armory-path cubes: left out
        cmd += ['--stock-material', mat]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if r.returncode == 0:
        return 0, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ''
    return r.returncode, (r.stdout + r.stderr).strip()


def state_captures(rep, source='run'):
    """{state name: capture path} of a probe run with states (only files that exist)."""
    st = ((rep or {}).get(source) or {}).get('states') or {}
    return {s['name']: s['capture'] for s in st.get('states') or []
            if s.get('capture') and os.path.isfile(s['capture'])}


# Shader to RGB parity: what each kind of scene is held to.
#   exact      the analytic scenes (no shadows, Diffuse/Emission closures) and
#              the skinned rig: Krom and Goo within the plan 6.4 tolerances
#   shadowed   shadowed scenes with Diffuse/Emission closures (Phase 3 M2):
#              the plan 6.4 tolerances outside a band of S2R_BAND_PX pixels
#              around the shadow boundaries of Goo's shadow model
#              (references.s2r_shadow_edge_band), the band held to
#              S2R_BAND_THRESHOLD / S2R_BAND_MAX_OVER_PCT
#   measured   the Principled BSDF (approximate, D10): metrics reported, no
#              pass mark
# Band limits (docs/phase3/PHASE3_PLAN.md 6.4): Armory's 3x3 PCF against the
# hard analytic shadow, drawn with the generated shaders and the compiled
# games' uniforms, puts 0.3-3.3% of band pixels over dE_OK 10 (12 states of
# the three non-atlas shadowed scenes, M2_STATUS.md); EEVEE's own filter is
# narrower than Armory's, so Krom vs Goo should not exceed that. A shadow
# that is missing, or whose edge is more than S2R_BAND_PX pixels out, fails
# the tolerances outside the band; an edge one or two pixels out along its
# length fails the band limit.
S2R_BAND_PX = 3
S2R_BAND_THRESHOLD = 10.0
S2R_BAND_MAX_OVER_PCT = 10.0


# Every light of an analytic scene must matter: leaving it out of the
# reference must put more than this share of pixels over dE_OK 2, twice the
# 1% the comparisons allow, so a light the game drops fails them (D8:
# lights are not discarded silently; D13: all 16 of lit_s2r_many).
S2R_LIGHT_VISIBLE_MIN_PCT = 2.0


def s2r_light_visibility(s2r, states):
    """{state: {light: % of pixels over dE_OK 2 without that light}} of an
    analytic scene's reference. A light the scene's light groups exclude
    from every Shader Info node (gate 2b: GrpLost in infogroups) cannot be
    seen missing; for it the share is that of the reference with the light
    also in Goo's default group, so a game that lights with it anyway fails
    the comparisons (the key gets ' (if lit anyway)')."""
    import parity_lib
    import references
    w, h = (s2r.get('camera') or {}).get('resolution') or (512, 512)
    excluded = set(references.group_excluded_lights(s2r))
    out = {}
    for state in states:
        lights = s2r['states'][state]
        full = references.lit_s2r8(s2r, state, w, h)
        out[state] = {}
        for li in lights:
            if li['name'] in excluded:
                other = references.lit_s2r8(references.with_light_in_default_group(s2r, li['name']), state, w, h)
                key = f"{li['name']} (if lit anyway)"
            else:
                other = references.lit_s2r8(dict(s2r, states={state: [x for x in lights if x is not li]}),
                                            state, w, h)
                key = li['name']
            m, _ = parity_lib.compare(full, other, 2.0)
            out[state][key] = m['pixels_over_threshold_pct']
    return out


def s2r_kind(rep):
    s2r = (rep or {}).get('s2r') or {}
    if any(not c.get('exact', True) for c in (s2r.get('closures') or {}).values()):
        return 'measured', 'Principled BSDF: specular approximate (D10), measured only'
    if (s2r.get('info') or {}).get('measured_only'):
        return 'measured', ("Shader Info's Ambient Lighting under an environment-image world: Armory's harmonics, "
                            "not Goo's probe; measured, not gating (SHADER_INFO_PLAN.md 7)")
    if s2r.get('shadows'):
        return 'shadowed', None
    return 'exact', None


def summarise(metrics):
    worst = max(metrics.values(), key=lambda m: (m['delta_e_ok_mean'], m['pixels_over_threshold_pct']))
    return (f"{len(metrics)} states; worst mean dE_OK {worst['delta_e_ok_mean']}, worst over-threshold "
            f"{max(m['pixels_over_threshold_pct'] for m in metrics.values())}%, lowest identical pixels "
            f"{min(m['identical_pixels_pct'] for m in metrics.values())}%"
            + ('' if not all('band' in m for m in metrics.values()) else
               f" (outside the {S2R_BAND_PX} px shadow-edge band); band: worst "
               f"{max(m['band']['pixels_over_threshold_pct'] for m in metrics.values())}% over dE_OK "
               f"{S2R_BAND_THRESHOLD} (limit {S2R_BAND_MAX_OVER_PCT}%), worst mean "
               f"{max(m['band']['delta_e_ok_mean'] for m in metrics.values())}")
            + ('' if not any('excluded_pixels' in m for m in metrics.values()) else
               f"; {max(m.get('excluded_pixels', 0) for m in metrics.values())} pixels of stock-material objects "
               f"left out"))


def check_s2r(args, res, reports, work, blender_info):
    """Shader to RGB with the Fuzion light library (Phase 3 M1), per scene:
    the export (Fuzion translates the node and exports its light data; stock
    rejects it), then per probe state:

      glsl_vs_analytic   the generated shaders drawn with the uniforms the
                         compiled game uploaded (headless run, Mesa) vs the
                         analytic reference (exact scenes)
      krom_vs_analytic   the Krom capture vs the analytic reference
      goo_vs_analytic    Goo Engine's render vs the analytic reference: shows
                         the reference is Goo's own model
      krom_vs_goo        the Krom capture vs Goo Engine's render: the
                         acceptance check for exact and shadowed scenes;
                         metrics only for measured ones (s2r_kind)

    Shadowed scenes are compared outside a band around the shadow boundaries
    of Goo's shadow model, the band held to its own limit (S2R_BAND_*)."""
    phases = [p for p in S2R_PHASES if p in reports.get('fuzion', {})]
    if not phases:
        return None
    out = {}
    for phase in phases:
        fz = reports['fuzion'][phase] or {}
        tr = step_ok(fz, 'Shader to RGB translated to GLSL (fz_shade)')
        lf = step_ok(fz, 'Fuzion light and world fields exported')
        info = (fz.get('s2r') or {}).get('info')
        if info and not any(m.get('output') == 'S2R' for m in (info.get('materials') or {}).values()):
            # A Shader Info scene without a Shader to RGB material (infomany):
            # translation is shaderinfo.<phase>.fuzion_translates's (INFO_STEP)
            tr = step_ok(fz, INFO_STEP) if tr is None else False
        res.check(f'npr.s2r.{phase}.fuzion_translates', tr is True and lf is True,
                  f"lit-node shaders {sorted(((fz.get('s2r') or {}).get('shaders') or {}))}; "
                  f"{step_detail(fz, 'Fuzion light and world fields exported')}",
                  '; '.join(x for x in (step_detail(fz, 'Shader to RGB translated to GLSL (fz_shade)'),
                                        step_detail(fz, 'Fuzion light and world fields exported')) if x)
                  or 'the export did not reach these checks')
        for step_name, check in (('lit-node shaders compute the view vector per fragment (C15)', 'view_vector'),
                                 ('flat-shaded skinned lit-node material shaded with deformed face normals',
                                  'skinned_face_normals')):
            ok = step_ok(fz, step_name)
            if ok is not None or (check == 'view_vector' and tr is True):
                res.check(f'npr.s2r.{phase}.{check}', ok is True, step_detail(fz, step_name),
                          step_detail(fz, step_name) or 'the export did not reach this check')
        st = reports.get('stock', {}).get(phase)
        if st is not None and not info:  # Shader Info scenes: shaderinfo.<phase>.stock_rejects
            warn = (st.get('s2r') or {}).get('unsupported_warnings') or []
            rejected = step_ok(st, 'Shader to RGB translated to GLSL (fz_shade)') is False and \
                any('SHADERTORGB' in w for w in warn)
            res.check(f'npr.s2r.{phase}.stock_rejects', rejected, 'stock Armory reports Shader to RGB as not supported',
                      f'stock SDK did not reject Shader to RGB (is --stock-sdk really unpatched?): {warn}')
    try:
        import numpy  # noqa: F401
        import parity_lib
        import references
    except ImportError:
        res.add('parity.s2r', 'skip', 'numpy not installed for the test runner')
        return None
    pdir = os.path.join(work, 'parity', 's2r')
    os.makedirs(pdir, exist_ok=True)
    for phase in phases:
        if phase in C18_COVERAGE_PHASES + C20_ALL_PHASES:  # their own references and checks (check_c18, check_c20*)
            continue
        fz = reports['fuzion'][phase] or {}
        s2r = fz.get('s2r') or {}
        if not s2r.get('states') or not fz.get('build_dir'):
            res.add(f'parity.s2r.{phase}', 'skip', 'the build did not complete')
            continue
        kind, why = s2r_kind(fz)
        states = list(s2r['states'])
        if s2r.get('rig'):  # the authored state plays an action: only held poses are compared with Goo
            held = {st['name'] for st in (fz.get('states_spec') or {}).get('states') or [] if st.get('actions')}
            states = [st for st in states if st in held]
        found = out.setdefault(phase, {'kind': kind})
        analytic, bands, excludes = {}, {}, {}
        if s2r.get('analytic'):
            for state in states:
                path = os.path.join(pdir, f'{phase}.{state}.analytic.png')
                parity_lib.write_png(path, references.lit_s2r8(s2r, state))
                analytic[state] = path
        if analytic:
            vis = s2r_light_visibility(s2r, states)
            least = min(((pct, f'{state}/{name}') for state, by in vis.items() for name, pct in by.items()),
                        default=(None, None))
            found['light_visibility'] = vis
            n_lights = max(len(by) for by in vis.values()) if vis else 0
            res.check(f'parity.s2r.{phase}.every_light_visible',
                      least[0] is not None and least[0] > S2R_LIGHT_VISIBLE_MIN_PCT,
                      f'{n_lights} lights; without any one of them at least {least[0]}% of pixels change by more '
                      f'than dE_OK 2 (least: {least[1]}; must exceed {S2R_LIGHT_VISIBLE_MIN_PCT}%), so a light '
                      f'the game leaves out fails the comparisons'
                      + ('; lights the light groups exclude from every node, compared lit anyway: a game that '
                         'lights with them fails the comparisons' if any('(if lit anyway)' in k for by in vis.values()
                                                                          for k in by) else ''),
                      f'without {least[1]} only {least[0]}% of pixels change by more than dE_OK 2 '
                      f'(must exceed {S2R_LIGHT_VISIBLE_MIN_PCT}%): the comparisons would not see it missing'
                      + (' (or, for a light the groups exclude, lit anyway)' if '(if lit anyway)' in str(least[1])
                         else ''),
                      data=vis)
        if kind == 'shadowed':
            w, h = (s2r.get('camera') or {}).get('resolution') or (512, 512)
            bands = {state: references.s2r_shadow_edge_band(s2r, state, w, h, px=S2R_BAND_PX) for state in states}
            found['band'] = {'px': S2R_BAND_PX, 'threshold': S2R_BAND_THRESHOLD, 'max_over_pct': S2R_BAND_MAX_OVER_PCT,
                             'pixels': {state: int(b.sum()) for state, b in bands.items()}}
        if s2r.get('objects') and s2r.get('analytic'):
            # Mixed scene (D15): stock-material objects cast shadows on lit-node
            # surfaces, but their own pixels are stock Armory's shading
            w, h = (s2r.get('camera') or {}).get('resolution') or (512, 512)
            for state in states:
                mask = references.s2r_exclude_mask(s2r, state, w, h)
                if mask is not None:
                    excludes[state] = mask
            found['excluded'] = {state: int(m.sum()) for state, m in excludes.items()}

        def judge(cid, pairs, exact=True, note=''):
            """pairs: {state: (reference, test)}; one case over every state."""
            metrics, failed = {}, []
            for state, (ref, test) in pairs.items():
                # <phase>.<check>.<state>: scenes share state names
                r = compare(ref, test, os.path.join(pdir, f"{cid.split('.', 2)[-1]}.{state}"), band=bands.get(state),
                            exclude=excludes.get(state))
                metrics[state] = r['metrics']
                if not r['ok']:
                    failed.append(f"{state}: {'; '.join(r['reasons'])}")
            found[cid.rsplit('.', 1)[-1]] = metrics
            text = note + summarise(metrics)
            if not exact:
                res.add(cid, 'info', f'{text} - {why}', data=metrics)
            else:
                res.check(cid, not failed, text, '; '.join(failed) + ' | ' + text, data=metrics)

        # 1. Generated GLSL with the uploaded uniforms (exact scenes; not the rig: no skinning here)
        if analytic:
            pairs, problem = {}, None
            for state in states:
                img = os.path.join(pdir, f'{phase}.{state}.glsl.ppm')
                rc, text = run_lit_scene_check(args, fz, state, img)
                if rc != 0:
                    problem = (rc, text)
                    break
                pairs[state] = (analytic[state], img)
            cid = f'parity.s2r.{phase}.glsl_vs_analytic'
            if problem is None:
                found['images'] = {'analytic': dict(analytic), 'glsl': {st: t for st, (_r, t) in pairs.items()}}
                judge(cid, pairs, note='Armory-generated shaders, uniforms from the compiled game: '
                                       + shadow_bias_note(img for _ref, img in pairs.values()))
            elif problem[0] in (None, 3):  # no headless run, or no OpenGL 4.5 context
                res.add(cid, 'skip', problem[1][-300:])
            else:
                res.add(cid, 'fail', problem[1][-500:])
        # 2. Krom captures
        caps = state_captures(fz)
        if analytic:
            cid = f'parity.s2r.{phase}.krom_vs_analytic'
            if caps and set(caps) >= set(states):
                judge(cid, {s: (analytic[s], caps[s]) for s in states}, note='Krom captures: ')
            elif args.run:
                res.add(cid, 'fail', f'Krom captured {sorted(caps)} of the states {states}')
            else:
                res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
        # 3. Goo Engine renders of every state
        if not args.goo_render:
            res.add(f'parity.s2r.{phase}.krom_vs_goo', 'skip', 'no --goo-render requested')
            continue
        states_file = fz.get('states_file')
        ppm = goo_render(args, fz, os.path.join(work), blender_info, phase, extra=('--states', states_file)) \
            if states_file and os.path.isfile(states_file) else ('fail', 'no states file')
        if ppm is None:
            res.add(f'parity.s2r.{phase}.krom_vs_goo', 'skip', '--goo-render needs --blender pointing at Goo Engine')
            continue
        if not isinstance(ppm, str):
            res.add(f'parity.s2r.{phase}.goo_renders', 'fail', ppm[1])
            continue
        with open(ppm[:-len('.ppm')] + '.json', encoding='utf-8') as f:
            info = json.load(f)
        done = {d['name']: d for d in info.get('states') or []}
        bad = [f"{n}: {'; '.join(d['problems'])}" for n, d in done.items() if d.get('problems')]
        goo = {n: d['ppm'] for n, d in done.items() if os.path.isfile(d.get('ppm') or '') and not d.get('problems')}
        found.setdefault('images', {})['goo'] = dict(goo)
        found['goo_light_group_bits'] = info.get('light_group_bits')  # gate 2b (check_info_groups)
        res.check(f'parity.s2r.{phase}.goo_renders', not bad and set(goo) >= set(states),
                  f'{len(goo)} states rendered by Goo Engine',
                  f'rendered {sorted(goo)} of {states}; problems: {bad or "none"}')
        if analytic and set(goo) >= set(states):
            judge(f'parity.s2r.{phase}.goo_vs_analytic', {s: (analytic[s], goo[s]) for s in states},
                  note='Goo Engine renders: ')
        cid = f'parity.s2r.{phase}.krom_vs_goo'
        if caps and set(caps) >= set(states) and set(goo) >= set(states):
            judge(cid, {s: (goo[s], caps[s]) for s in states}, exact=kind != 'measured', note='Krom vs Goo Engine: ')
        elif args.run:
            res.add(cid, 'fail', f'Krom captures {sorted(caps)}, Goo renders {sorted(goo)}, states {states}')
        else:
            res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
    return out


# Shader Info, gate 2a (SHADER_INFO_PLAN.md 6.1 and 7)
INFO_TOON_MAX_WRONG_PCT = 0.5   # toon pixels on the wrong side of a constant ramp's threshold
INFO_TOON_MARGIN = 1e-3         # |ramp input - threshold| below this: either side is right (float precision)
INFO_TOON_ERODE_PX = 2          # silhouettes left out (rasterisation, not shading)
INFO_MUTATION_MIN_PCT = 1.0     # a negative control applies to a state when it moves this share over dE_OK 2
INFO_FALLBACK_STEP = 'D25 fallbacks warn and leave the shaders as without the setting'
INFO_STEP = 'Shader Info translated to GLSL (fz_shader_info)'


def _erode(mask, px):
    import numpy as np
    out = mask.copy()
    for _ in range(px):
        m = out.copy()
        m[1:, :] &= out[:-1, :]
        m[:-1, :] &= out[1:, :]
        m[:, 1:] &= out[:, :-1]
        m[:, :-1] &= out[:, 1:]
        out = m
    return np.asarray(out, dtype=bool)


def info_toon_wrong(s2r, state, img_path):
    """{material: (wrong pixels, counted pixels)} of the constant-ramp
    materials of a Shader Info scene in an image: a pixel is on the wrong
    side when its colour is nearer the other stop's than the side the
    reference's ramp input puts it on (silhouettes and inputs within
    INFO_TOON_MARGIN of the threshold left out)."""
    import numpy as np
    import parity_lib
    import references
    img = parity_lib.read_image(img_path).astype(np.float64)
    h, w = img.shape[:2]
    out = {}
    for name, (mask, signed) in references.info_ramp_margin(s2r, state, w, h).items():
        stops = s2r['info']['materials'][name]['ramp']['stops']
        lo, hi = (np.rint(references.srgb_encode(np.asarray(stops[i][1], dtype=np.float64)) * 255.0) for i in (0, 1))
        keep = _erode(mask, INFO_TOON_ERODE_PX) & (np.abs(signed) >= INFO_TOON_MARGIN)
        near_hi = np.linalg.norm(img - hi, axis=-1) < np.linalg.norm(img - lo, axis=-1)
        wrong = keep & (near_hi != (signed > 0))
        out[name] = (int(wrong.sum()), int(keep.sum()))
    return out


# The D25 fallback warnings (engine/fuzion_armory/nodes/shader_info.py): each
# names a material and its Shader Info node. Gate 2a's light-group fallback
# ("light groups are not implemented yet") is removed by gate 2b (D28), so
# it must never appear again; it still counts here so that it would fail.
D25_WARNING_TEXTS = ('the Self Shadows output is not implemented yet', 'Shadow ID is not implemented yet',
                     'light groups are not implemented yet')


def is_d25_warning(text: str) -> bool:
    return 'Shader Info node "' in text and any(t in text for t in D25_WARNING_TEXTS)


def check_shader_info(res, reports, work, s2r_out):
    """Shader Info, gate 2a, beyond check_s2r's image comparisons (which
    cover every Shader Info scene with the analytic reference and Goo):

      shaderinfo.<phase>.fuzion_translates   one fz_shader_info call per node
          using a light-loop output; none (and no definition) in materials
          without one (the plain Shader to RGB control, Ambient Lighting alone)
      shaderinfo.<phase>.stock_rejects       stock Armory reports the node as
          not supported
      shaderinfo.<phase>.no_fallback_warnings  no D25 warning (Self Shadows,
          Shadow ID; gate 2a's light-group fallback, which gate 2b removes,
          D28) where none of them is used. D27's M3 warning is not a D25
          warning and is checked by check_groups_m3
      shaderinfo.<phase>.toon_threshold      fewer than 0.5 % of constant-ramp
          pixels on the wrong side of the threshold, per image source (plan 7.3)
      shaderinfo.<phase>.negative_controls   the reference with one of Goo's
          rules broken (references.INFO_MUTATIONS; also the World's Strength
          ignored, C21's stock behaviour) fails the comparison
          wherever it changes the image (plan 6.1)
      shaderinfo.negative_controls_cover_every_rule  each broken rule changes
          at least one state of the gating scenes
      shaderinfo.<fallback phase>.d25_fallbacks  each fallback warns, naming
          material and node, and leaves the shaders as without the setting"""
    fz_all, st_all = reports.get('fuzion', {}), reports.get('stock', {})
    for phase in [p for p in INFO_PHASES if p in fz_all]:
        fz = fz_all[phase] or {}
        ok = step_ok(fz, INFO_STEP)
        res.check(f'shaderinfo.{phase}.fuzion_translates', ok is True, step_detail(fz, INFO_STEP),
                  step_detail(fz, INFO_STEP) or 'the export did not reach this check')
        kind = ((fz.get('s2r') or {}).get('info') or {}).get('kind')
        token = 'CUSTOM' if kind == 'python_stand_in' else 'SHADERINFO'
        st = st_all.get(phase)
        if st is not None:
            warn = (st.get('s2r') or {}).get('unsupported_warnings') or []
            rejected = step_ok(st, INFO_STEP) is False and any(token in w for w in warn)
            res.check(f'shaderinfo.{phase}.stock_rejects', rejected,
                      f'stock Armory reports the Shader Info node ({token}) as not supported',
                      f'stock SDK did not reject Shader Info (is --stock-sdk really unpatched?): {warn}')
        d25 = [w['text'] for w in fz.get('warnings') or [] if is_d25_warning(w['text'])]
        res.check(f'shaderinfo.{phase}.no_fallback_warnings', 'warnings' in fz and not d25,
                  'no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in '
                  'gate 2b, D28)',
                  f'D25 warnings where nothing unsupported is set: {d25[:3]}')
    for phase in [p for p in INFO_FALLBACK_PHASES if p in fz_all]:
        fz = fz_all[phase] or {}
        ok = step_ok(fz, INFO_FALLBACK_STEP)
        res.check(f'shaderinfo.{phase}.d25_fallbacks', ok is True, step_detail(fz, INFO_FALLBACK_STEP),
                  step_detail(fz, INFO_FALLBACK_STEP) or 'the export did not reach this check',
                  data=(fz.get('info_fallback') or {}).get('materials'))
    try:
        import numpy  # noqa: F401
        import parity_lib
        import references
    except ImportError:
        res.add('shaderinfo.images', 'skip', 'numpy not installed for the test runner')
        return
    ndir = os.path.join(work, 'parity', 's2r', 'negative')
    os.makedirs(ndir, exist_ok=True)
    applied = {m: [] for m in references.INFO_MUTATIONS}
    for phase in [p for p in INFO_PHASES if p in fz_all and p in (s2r_out or {})]:
        fz = fz_all[phase] or {}
        s2r = fz.get('s2r') or {}
        found = s2r_out[phase]
        images = dict(found.get('images') or {})
        caps = state_captures(fz)
        if caps:
            images['krom'] = caps
        states = [st for st in s2r.get('states') or [] if all(st in (images.get(k) or {}) for k in images)] \
            if images else []
        ramps = [n for n, m in ((s2r.get('info') or {}).get('materials') or {}).items() if m.get('ramp')]
        # 1. Toon thresholds (constant ramps) in every image source
        if ramps and s2r.get('analytic'):
            per, worst = {}, 0.0
            for src in ('glsl', 'krom', 'goo'):
                for state in [st for st in s2r['states'] if st in (images.get(src) or {})]:
                    for name, (wrong, n) in info_toon_wrong(s2r, state, images[src][state]).items():
                        pct = 100.0 * wrong / max(n, 1)
                        per.setdefault(src, {})[f'{state}/{name}'] = {'wrong': wrong, 'pixels': n,
                                                                      'pct': round(pct, 4)}
                        worst = max(worst, pct)
            cid = f'shaderinfo.{phase}.toon_threshold'
            if per:
                text = (f"sources {sorted(per)}: worst {round(worst, 4)}% of constant-ramp pixels on the wrong side "
                        f"(limit {INFO_TOON_MAX_WRONG_PCT}%; {INFO_TOON_ERODE_PX} px silhouettes and inputs within "
                        f"{INFO_TOON_MARGIN} of the threshold left out)")
                res.check(cid, worst < INFO_TOON_MAX_WRONG_PCT, text, text, data=per)
            else:
                res.add(cid, 'skip', 'no GLSL, Krom or Goo image of this scene')
        # 2. Negative controls: the reference with a rule broken must fail
        if not s2r.get('analytic') or not states:
            continue
        w, h = (s2r.get('camera') or {}).get('resolution') or (512, 512)
        tests = {src: images[src] for src in ('glsl', 'krom') if src in images}
        results, missed = {}, []
        for mut in references.INFO_MUTATIONS:
            for state in states:
                ref = parity_lib.read_image(images['analytic'][state]) if 'analytic' in images else None
                mutated = references.lit_info8(s2r, state, w, h, mutate=mut)
                if ref is None:
                    break
                band = references.s2r_shadow_edge_band(s2r, state, w, h, px=S2R_BAND_PX) if s2r.get('shadows') \
                    else None
                de = numpy.linalg.norm(parity_lib.srgb8_to_oklab(ref) - parity_lib.srgb8_to_oklab(mutated),
                                       axis=-1) * 100.0
                keep = ~band if band is not None else numpy.ones(de.shape, dtype=bool)
                moved = float((de[keep] > 2.0).mean() * 100.0)
                if moved < INFO_MUTATION_MIN_PCT:
                    continue
                applied[mut].append(f'{phase}/{state}')
                mpath = os.path.join(ndir, f'{phase}.{state}.{mut}.png')
                parity_lib.write_png(mpath, mutated)
                for src, by_state in tests.items():
                    r = compare(mpath, by_state[state], os.path.join(ndir, f'{phase}.{mut}.{src}.{state}'), band=band)
                    results[f'{mut}/{state}/{src}'] = {'moved_pct': round(moved, 3), 'rejected': not r['ok']}
                    if r['ok']:
                        missed.append(f'{mut} ({state}, {src}): {round(moved, 2)}% of pixels moved, yet the '
                                      f'{src} image passes against it')
        cid = f'shaderinfo.{phase}.negative_controls'
        if not tests:
            res.add(cid, 'skip', 'no GLSL or Krom image of this scene')
        elif not results:
            res.add(cid, 'info', f'no broken rule changes this scene by {INFO_MUTATION_MIN_PCT}% of pixels', data={})
        else:
            n = len(results)
            res.check(cid, not missed, f'{n} comparisons against a reference with one of Goo\'s rules broken, '
                      f'every one rejected ({", ".join(sorted({k.split("/")[0] for k in results}))})',
                      '; '.join(missed[:6]), data=results)
    gating = [p for p in INFO_PHASES if p != 'lit_s2r_infoenv_forward']
    if any(p in fz_all for p in gating) and not all(p in fz_all for p in gating):
        res.add('shaderinfo.negative_controls_cover_every_rule', 'skip',
                f'needs every gating Shader Info phase; this run has {sorted(p for p in gating if p in fz_all)}')
    elif gating and all(p in fz_all for p in gating):
        none = sorted(m for m, where in applied.items() if not where)
        res.check('shaderinfo.negative_controls_cover_every_rule', not none,
                  '; '.join(f'{m}: {len(where)} states' for m, where in sorted(applied.items())),
                  f'no scene state tells these rules apart: {none}', data=applied)


# Shader Info gate 2b: light groups (D26; SHADER_INFO_PLAN.md 14.4)
INFO_GROUP_CHANGED_LEVELS = 3     # a pixel changed: a channel moved by more than this many 8-bit levels
INFO_GROUP_STILL_MAX_PCT = 1.0    # a surface the light must not reach: at most this share of its pixels changed
INFO_GROUP_MOVED_MIN_PCT = 20.0   # a Diffuse Shading sphere the light reaches: at least this share changed
INFO_GROUP_ERODE_PX = 2           # silhouettes left out (rasterisation, not shading)
INFO_STALE_TEXT = ('do not match the named groups', 're-synced', 'numbers the groups differently in each Blender session')
STORED_BITS_NOTE = 'Fuzion: stored light-group bits read (D26; compared only, never used for shading): '
M3_TEXT = ('Light groups on a material\'s own lighting are not implemented yet (Phase 3 M3)', 'D27',
           'nothing exported changes')


def _bits_meet(a, b):
    return any((int(x) & int(y)) & 0xFFFFFFFF for x, y in zip(a, b))


def _signed32(word):
    """A 32-bit word as the signed integer the exporter writes (JSON numbers,
    ArmPack int32)."""
    word = int(word) & 0xFFFFFFFF
    return word - (1 << 32) if word & 0x80000000 else word


def _halves(words):
    """The eight 16-bit halves (low, high of each word) of a set: the layout
    of fz_in_groups' ivec4 constants (engine/fuzion_armory/glsl/fz_groups.glsl)."""
    out = []
    for w in words:
        w = int(w) & 0xFFFFFFFF
        out += [w & 0xFFFF, w >> 16]
    return [out[0:4], out[4:8]]


def stored_group_bits(rep):
    """The stored light-group bits the Fuzion exporter logged (D26), or None."""
    for t in (rep or {}).get('fuzion_notes') or []:
        if t.startswith(STORED_BITS_NOTE):
            try:
                return json.loads(t[len(STORED_BITS_NOTE):])
            except ValueError:
                return None
    return None


def group_owner_labels(groups):
    """{stored-bits label: (material, owner record)} of a light-group scene
    record: each material, and each Shader Info node with its own groups."""
    out = {}
    for mat, m in groups['materials'].items():
        out[f'material "{mat}"'] = (mat, m['material'])
        if m.get('own'):
            out[f'Shader Info node "Shader Info" of material "{mat}"'] = (mat, m['own'])
    return out


def stale_owners(groups, stored):
    """{material: [reason]} where stored bits (Goo's, or the stand-in's) do
    not give the light and shadow tests the named groups give, computed from
    the scene record (independently of the exporter's own comparison)."""
    import references
    numbering = references.group_numbering(groups)
    out = {}
    for label, (mat, owner) in group_owner_labels(groups).items():
        if label not in (stored.get('owners') or {}):
            continue
        s_light, s_shadow = stored['owners'][label]
        c_light, c_shadow = references.group_owner_words(numbering, owner)
        for name, rec in groups['lights'].items():
            if name not in (stored.get('lights') or {}):
                continue
            lw = references.group_light_words(numbering, rec)
            for test, sw, cw in (('light', s_light, c_light), ('shadow', s_shadow, c_shadow)):
                if _bits_meet(stored['lights'][name], sw) != references.groups_meet(lw, cw):
                    out.setdefault(mat, []).append(f'{label}: {name} ({test} set)')
    return out


def info_group_masks(s2r, w, h):
    """{material: pixel mask, silhouettes eroded} of a light-group scene's
    surfaces (a Cast Shadows material: its sphere and its ground strip)."""
    import numpy as np
    import references
    pos, _nrm, which = references.cull_geometry(s2r, w, h)
    raw = {}
    for mask, name in references.info_surfaces(s2r, which, pos):
        raw[name] = raw.get(name, np.zeros(mask.shape, dtype=bool)) | _erode(mask, INFO_GROUP_ERODE_PX)
    return raw


def _quoted_after(text, lead, stops):
    """Names in double quotes after `lead` in text, up to the first of `stops`."""
    if lead not in text:
        return []
    seg = text.split(lead, 1)[1]
    for stop in stops:
        seg = seg.split(stop, 1)[0]
    return sorted(re.findall(r'"([^"]+)"', seg))


def info_group_contribution(s2r, images):
    """Per image source, what each solo state (one light recoloured and
    doubled) changes against 'authored', surface by surface: problems where
    a surface whose node leaves the light out changes, where a Diffuse
    Shading sphere the light reaches does not, or where a Cast Shadows
    surface whose node takes the light without its shadows changes
    (Goo: such a light is in neither Cast Shadows sum). Returns
    ({source: {state/material: pct}}, [problems])."""
    import numpy as np
    import parity_lib
    import references
    info = s2r['info']
    groups = info['groups']
    names = sorted(groups['lights'])
    by_lower = {n.lower(): n for n in names}
    roles = {m: references.node_light_roles(info, m, names) for m in groups['materials']}
    stats, problems = {}, []
    for src, by_state in sorted(images.items()):
        if 'authored' not in by_state:
            continue
        base = parity_lib.read_image(by_state['authored']).astype(np.int32)
        h, w = base.shape[:2]
        masks = info_group_masks(s2r, w, h)
        for state in sorted(st for st in by_state if st.startswith('solo_')):
            light = by_lower.get(state[len('solo_'):])
            if light is None:
                problems.append(f'{src}/{state}: no light of that name')
                continue
            img = parity_lib.read_image(by_state[state]).astype(np.int32)
            changed = np.abs(img - base).max(axis=-1) > INFO_GROUP_CHANGED_LEVELS
            for mat, role in sorted((m, r[light]) for m, r in roles.items()):
                mask = masks.get(mat)
                if mask is None or not mask.any():
                    continue
                pct = round(float(changed[mask].mean() * 100.0), 3)
                stats.setdefault(src, {})[f'{state}/{mat}'] = pct
                out = info['materials'][mat]['output']
                if role is None and pct > INFO_GROUP_STILL_MAX_PCT:
                    problems.append(f'{src}/{state}: {mat} shares no light group with {light}, yet {pct}% of '
                                    f'its pixels change (limit {INFO_GROUP_STILL_MAX_PCT}%)')
                elif role == 'lit' and out == 'Cast Shadows' and pct > INFO_GROUP_STILL_MAX_PCT:
                    problems.append(f'{src}/{state}: {mat} takes {light} without its shadows (in neither Cast '
                                    f'Shadows sum), yet {pct}% of its pixels change')
                elif role is not None and out == 'Diffuse Shading' and pct < INFO_GROUP_MOVED_MIN_PCT:
                    problems.append(f'{src}/{state}: {mat} shares a light group with {light}, yet only {pct}% '
                                    f'of its pixels change (at least {INFO_GROUP_MOVED_MIN_PCT}%)')
    return stats, problems


def goo_group_numbering(stored, groups):
    """The stored bit positions (word * 32 + bit) of each group name held by
    exactly one light alone (the session's numbering of those names, in the
    build's own encoding), from a stored-bits record; None without one."""
    if not stored or not stored.get('lights'):
        return None
    out = {}
    for name, rec in sorted(groups['lights'].items()):
        if len(rec['names']) != 1 or name not in stored['lights']:
            continue
        words = stored['lights'][name]
        # the default group's bit is shared with every default-group light;
        # leave out bits the Sun (default group too) also has
        others = [stored['lights'][n] for n, r in groups['lights'].items() if n != name and n in stored['lights']]
        bits = [wi * 32 + b for wi, wv in enumerate(words) for b in range(32)
                if (int(wv) >> b) & 1 and not any((int(o[wi]) >> b) & 1 for o in others)]
        out[rec['names'][0]] = bits
    return out


def session_export_differences(twin, session):
    """The compiled files of two exports of one .blend in different sessions
    (infogroups.sessions.identical_exports): (real, metadata_only). real: the
    files that differ, or exist on one side only, beyond what is allowed;
    metadata_only: {env map JPEG: the comment fields that differ}. The one
    allowance is envmap_metadata_only's: a world's env map JPEG (not a
    radiance map) whose image data (everything outside its COM segments) is
    byte for byte the same and
    whose differing comment fields are only Blender's per-run stamp fields
    (VOLATILE_STAMP: the .blend's file name, the date, the render time).
    Windows gate 2b run 1: env_S2R_World.jpg, with world probes on. Radiance
    maps and every other file must be byte-identical (D21)."""
    ha = {k: v for k, v in (twin.get('output_hashes') or {}).items() if '/compiled/' in k}
    hb = {k: v for k, v in (session.get('output_hashes') or {}).items() if '/compiled/' in k}
    da = os.path.dirname(twin.get('build_dir') or '')
    db = os.path.dirname(session.get('build_dir') or '')
    real, metadata_only = [], {}
    for k in sorted(set(ha) | set(hb)):
        if ha.get(k) == hb.get(k):
            continue
        world_jpeg = ENVMAP_JPEG.search(k) and '_radiance' not in os.path.basename(k)  # radiance maps: D21
        fields = envmap_metadata_only(da, db, k) if k in ha and k in hb and world_jpeg and da and db else None
        if fields:
            metadata_only[k] = fields
        else:
            real.append(k)
    return real, metadata_only


def check_info_groups(res, reports, s2r_out):
    """Shader Info gate 2b (D26, SHADER_INFO_PLAN.md 14.4):

      infogroups.<phase>.reference_sets_match_expected  the reference's light
          and shadow sets per case (references.node_light_roles, from the
          recorded names) equal the scene's hand-written expectation
      infogroups.<phase>.exported_bits  each light's fz_groups words equal
          the canonical words of its names (sorted by code point, bit i in
          word i // 32 as 1 << (i % 32), default bit 127; no fields for a
          light in the default group only), crossing a word boundary and
          using the sign bit
      infogroups.<phase>.generated_sets  every node that leaves a light out
          calls fz_shader_info_g with its light and shadow sets as the
          canonical halves, and the export notes name the lights it leaves out
      infogroups.<phase>.contribution  per solo state and image source, a
          light changes the Diffuse Shading spheres it reaches, nothing whose
          node leaves it out, and no Cast Shadows surface that takes it
          without its shadows (Goo's rules 1 and 2)
      infogroups.<phase>.goo_session_sets  Goo Engine's own stored bits in its
          render session meet exactly where the canonical sets meet; the
          session's numbering is recorded
      infogroups.<phase>.properties_unchanged  the export leaves the
          light-group properties and the .blend as they were (D26 req. 6)
      infogroups.<phase>.stale_bits_warning  a warning naming exactly the
          materials whose stored bits disagree with the names (computed here
          from the record), worded as Goo's session numbering, and none
          otherwise
      infogroups.sessions.identical_exports  the session scenes (other stored
          numberings; one with stale bits) export byte for byte as
          lit_s2r_infogroups_forward
      infogroups.sessions.numberings_differ  the export sessions' stored
          numberings differ (else INCONCLUSIVE: a failure, never a pass)"""
    import references
    fz_all = reports.get('fuzion', {})
    numberings = {}
    for phase in [p for p in INFO_GROUP_PHASES + INFO_SESSION_PHASES if p in fz_all]:
        fz = fz_all[phase] or {}
        info = (fz.get('s2r') or {}).get('info') or {}
        groups = info.get('groups')
        pre = f'infogroups.{phase}'
        if not groups:
            res.add(f'{pre}.reference_sets_match_expected', 'fail', 'the export did not record the light groups')
            continue
        names = sorted(groups['lights'])
        roles = {m: references.node_light_roles(info, m, names) for m in groups['materials']}
        # 1. The reference's sets against the scene's expectation
        wrong = []
        for case, mats in sorted(groups['cases'].items()):
            want_lit, want_shadow = (sorted(x) for x in groups['expected'][case])
            for mat in mats:
                got_lit = sorted(n for n, r in roles[mat].items() if r is not None)
                got_shadow = sorted(n for n, r in roles[mat].items() if r == 'shadow')
                if (got_lit, got_shadow) != (want_lit, want_shadow):
                    wrong.append(f'{mat}: light set {got_lit}, shadow set {got_shadow}; expected {want_lit}, '
                                 f'{want_shadow}')
        res.check(f'{pre}.reference_sets_match_expected', not wrong,
                  f'{len(groups["cases"])} cases, {len(roles)} materials: the reference\'s light and shadow sets '
                  'equal the expected ones', '; '.join(wrong[:6]),
                  data={c: groups['expected'][c] for c in groups['cases']})
        stored = stored_group_bits(fz)
        numberings[phase] = {'stored_numbering': goo_group_numbering(stored, groups),
                             'stand_in_order': (groups.get('stand_in_sync') or {}).get('order')}
        numbering = references.group_numbering(groups)
        # 2. Exported light words, as signed 32-bit integers (absent for the default set)
        exported = groups.get('exported') or {}
        bad, seen = [], {}
        for name in names:
            want = [_signed32(w) for w in references.group_light_words(numbering, groups['lights'][name])]
            want = [None] * 4 if tuple(want) == (0, 0, 0, -2 ** 31) else want
            got = exported.get(name)
            seen[name] = got
            if got != want:
                bad.append(f'{name}: exported {got}, canonical {want}')
        crossing = sorted({wi for v in seen.values() if v and None not in v for wi, x in enumerate(v) if x})
        sign = sorted(n for n, v in seen.items() if v and None not in v and any(int(x) < 0 for x in v[:3]))
        res.check(f'{pre}.exported_bits', not bad and len(crossing) >= 3 and bool(sign),
                  f'{len(names)} lights carry their canonical words ({len(numbering)} names; words used {crossing}; '
                  f'sign bit of a named group in {sign}): {seen}',
                  '; '.join(bad[:6]) or f'the scene does not exercise word boundaries {crossing} or a named '
                  f'group\'s sign bit {sign}', data={'exported': seen, 'numbering': numbering})
        # 3. Generated shaders: each node's sets as constants, and the notes.
        # Not for the export-only sessions: step 8 requires their compiled
        # files to equal the twin's byte for byte, so the twin's check covers them.
        if phase not in INFO_SESSION_PHASES:
            shaders = (fz.get('s2r') or {}).get('shaders') or {}
            notes = [t for t in fz.get('fuzion_notes') or [] if '(light groups, Shader Info gate 2b)' in t]
            bad, grouped = [], 0
            for mat in sorted(groups['materials']):
                key = next((k for k in (f'{mat}_mesh.frag.glsl', f'{mat}_fz_forward.frag.glsl') if k in shaders), None)
                if key is None:
                    bad.append(f'{mat}: no fragment shader recorded')
                    continue
                sh = shaders[key]
                m = groups['materials'][mat]
                owner = m['own'] or m['material']
                lw, sw = references.group_owner_words(numbering, owner)
                want = _halves(lw) + _halves(sw)
                excluded = any(r != 'shadow' for r in roles[mat].values())
                calls = sh.get('grouped_calls') or []
                if excluded:
                    if calls != [want]:
                        bad.append(f'{mat}: fz_shader_info_g sets {calls}, canonical {[want]}')
                    else:
                        grouped += 1
                    left = sorted(n for n, r in roles[mat].items() if r is None)
                    unshadowed = sorted(n for n, r in roles[mat].items() if r == 'lit')
                    mine = [t for t in notes if f'Material "{mat}"' in t]
                    said = (_quoted_after(mine[0], 'no light from', (' and no shadow', '(light groups')),
                            _quoted_after(mine[0], 'no shadow weight from', ('(light groups',))) if len(mine) == 1 \
                        else None
                    if said != (left, unshadowed):
                        bad.append(f'{mat}: notes {mine} should name {left} (no light) and {unshadowed} (no shadow '
                                   f'weight)')
                elif calls or sh.get('fz_shader_info_calls') != 1:
                    bad.append(f'{mat}: every light passes, so gate 2a\'s call expected; got {sh}')
            res.check(f'{pre}.generated_sets', not bad and grouped > 0,
                      f'{grouped} of {len(groups["materials"])} nodes call fz_shader_info_g with their canonical light '
                      'and shadow sets; the export notes name the lights each leaves out',
                      '; '.join(bad[:6]) or 'no grouped node', data={'notes': notes})
        # 4. Light-group properties and the .blend unchanged by the export
        ok = step_ok(fz, 'export leaves the light-group properties and the .blend unchanged (D26)')
        res.check(f'{pre}.properties_unchanged', ok is True,
                  step_detail(fz, 'export leaves the light-group properties and the .blend unchanged (D26)'),
                  step_detail(fz, 'export leaves the light-group properties and the .blend unchanged (D26)')
                  or 'the export did not reach this check')
        # 5. Stale stored bits: a warning exactly when they are stale
        if stored is None:
            res.add(f'{pre}.stale_bits_warning', 'fail', 'the exporter logged no stored light-group bits')
        else:
            stale = stale_owners(groups, stored)
            warned = [w['text'] for w in fz.get('warnings') or [] if INFO_STALE_TEXT[0] in w['text']]
            named = sorted({m for m in groups['materials'] for t in warned if f'material "{m}"' in t})
            lacking = [t for t in warned if not all(x in t for x in INFO_STALE_TEXT)]
            ok = named == sorted(stale) and len(warned) == len(stale) and not lacking
            res.check(f'{pre}.stale_bits_warning', ok,
                      (f'stored bits stale for {sorted(stale)}, warned for exactly those, worded as Goo\'s session '
                       f'numbering' if stale else 'stored bits agree with the names; no stale-bits warning'),
                      f'stale (computed from the record): {stale}; warned for {named}; warnings lacking '
                      f'{list(INFO_STALE_TEXT)}: {lacking[:2]}', data={'stale': stale, 'warnings': warned})
        if phase in INFO_SESSION_PHASES:
            continue
        # 6. Per-light contribution in every image source
        found = (s2r_out or {}).get(phase) or {}
        images = {k: v for k, v in (found.get('images') or {}).items() if k in ('analytic', 'glsl', 'goo')}
        caps = state_captures(fz)
        if caps:
            images['krom'] = caps
        cid = f'{pre}.contribution'
        if not images:
            res.add(cid, 'skip', 'no image of this scene')
        else:
            try:
                stats, problems = info_group_contribution(fz['s2r'], images)
            except ImportError:
                res.add(cid, 'skip', 'numpy not installed for the test runner')
            else:
                srcs = sorted(stats)
                res.check(cid, not problems and bool(stats),
                          f'sources {srcs}: each solo light changes the Diffuse Shading spheres it reaches (at '
                          f'least {INFO_GROUP_MOVED_MIN_PCT}% of pixels), nothing whose node leaves it out and no '
                          f'Cast Shadows surface that takes it without its shadows (at most '
                          f'{INFO_GROUP_STILL_MAX_PCT}%)', '; '.join(problems[:6]) or 'no solo state', data=stats)
        # 7. Goo's own sets in its render session
        goo_bits = found.get('goo_light_group_bits')
        cid = f'{pre}.goo_session_sets'
        if 'goo' not in (found.get('images') or {}):
            res.add(cid, 'skip', 'no Goo Engine render (--goo-render with Goo Engine)')
        elif not goo_bits:
            res.add(cid, 'fail', 'the Goo Engine render recorded no light-group bits')
        else:
            bad = []
            for label, (mat, owner) in group_owner_labels(groups).items():
                if label not in goo_bits.get('owners', {}):
                    bad.append(f'{label}: not in Goo\'s record')
                    continue
                gl, gs = goo_bits['owners'][label]
                cl, cs = references.group_owner_words(numbering, owner)
                for name in names:
                    if name not in goo_bits.get('lights', {}):
                        bad.append(f'light {name}: not in Goo\'s record')
                        continue
                    lw = references.group_light_words(numbering, groups['lights'][name])
                    want = (references.groups_meet(lw, cl), references.groups_meet(lw, cs))
                    got = (_bits_meet(goo_bits['lights'][name], gl), _bits_meet(goo_bits['lights'][name], gs))
                    if got != want:
                        bad.append(f'{label} / {name}: Goo\'s bits meet (light set, shadow set) {got}, the '
                                   f'canonical sets {want}')
            numberings[f'goo render {phase}'] = {'stored_numbering': goo_group_numbering(goo_bits, groups)}
            res.check(cid, not bad and bool(goo_bits.get('owners')),
                      f"Goo Engine's stored bits meet as the canonical sets do for {len(goo_bits.get('owners', {}))} "
                      f"owners and {len(names)} lights; its session numbering of the single-name groups: "
                      f"{numberings[f'goo render {phase}']['stored_numbering']}",
                      '; '.join(bad[:6]) or 'no owner recorded', data=goo_bits)
    # 8. Cross-session: the same file under other stored numberings
    twin = fz_all.get(INFO_SESSION_TWIN) or {}
    sessions = [p for p in INFO_SESSION_PHASES if p in fz_all]
    if sessions:
        th = {k: v for k, v in (twin.get('output_hashes') or {}).items() if '/compiled/' in k}
        bad, stamps = [], {}
        for p in sessions:
            sh = {k: v for k, v in ((fz_all[p] or {}).get('output_hashes') or {}).items() if '/compiled/' in k}
            if not th or not sh:
                bad.append(f'{p}: no export to compare (needs {INFO_SESSION_TWIN} in the same run)')
                continue
            real, stamped = session_export_differences(twin, fz_all[p] or {})
            if real:
                bad.append(f'{p}: differs from {INFO_SESSION_TWIN} in {real[:8]}')
            if stamped:
                stamps[p] = stamped
        stamp_note = ('; env map JPEGs equal but for Blender\'s per-run comment fields (file name, date, render '
                      'time; image data byte for byte): ' + '; '.join(f'{p}: {v}' for p, v in stamps.items())
                      if stamps else '')
        res.check('infogroups.sessions.identical_exports', not bad,
                  f'{sessions} export every compiled file byte for byte as {INFO_SESSION_TWIN} ({len(th)} files)'
                  + stamp_note, '; '.join(bad), data={'metadata_only': stamps})
        export_sessions = {p: v for p, v in numberings.items() if p in (INFO_SESSION_TWIN,) + tuple(sessions)}
        prints = {p: json.dumps(v['stored_numbering'], sort_keys=True) for p, v in export_sessions.items()}
        if len(prints) < 2 or any(v['stored_numbering'] is None for v in export_sessions.values()):
            res.add('infogroups.sessions.numberings_differ', 'fail',
                    f'INCONCLUSIVE: the stored numbering of every export session is needed: {export_sessions}',
                    data=numberings)
        elif len(set(prints.values())) < 2:
            res.add('infogroups.sessions.numberings_differ', 'fail',
                    'INCONCLUSIVE: every export session stored the same numbering, so identical exports do not '
                    f'show independence of it (SHADER_INFO_PLAN.md 14.4): {prints}', data=numberings)
        else:
            res.add('infogroups.sessions.numberings_differ', 'pass',
                    f'{len(set(prints.values()))} different stored numberings among {len(prints)} export sessions '
                    f'(bit positions of the single-name groups: {prints}); every session recorded: {numberings}',
                    data=numberings)


def check_groups_m3(res, reports):
    """D27: in every project where light groups would make Goo light a
    material's own BSDF differently (Phase 3 M3), one informational warning
    per such material, naming the lights it excludes from lighting and from
    shadows separately; none for a material that meets every light; none
    in any other phase. Nothing exported changes (the identity checks).

      groups.<phase>.m3_warnings"""
    fz_all = reports.get('fuzion', {})
    for phase, fz in sorted(fz_all.items()):
        fz = fz or {}
        warns = [w['text'] for w in fz.get('warnings') or [] if M3_TEXT[0] in w['text']]
        exp = fz.get('groups_m3')
        if not exp:
            if warns:
                res.add(f'groups.{phase}.m3_warnings', 'fail', f'D27 warnings where none is expected: {warns[:3]}')
            continue
        bad = []
        for mat, want in sorted(exp['expected'].items()):
            mine = [t for t in warns if f'material "{mat}" in scene "{exp["scene"]}"' in t]
            if len(mine) != 1:
                bad.append(f'{mat}: {len(mine)} warnings, want 1')
                continue
            t = mine[0]
            if not all(x in t for x in M3_TEXT):
                bad.append(f'{mat}: warning lacks {list(M3_TEXT)}')
            for part, key in (('excluded lighting', 'unlit'), ('excluded shadows', 'unshadowed')):
                named = _quoted_after(t, part + ':', ('; excluded', '. Light groups'))
                if named != sorted(want[key]):
                    bad.append(f'{mat}: {part} names {named}, want {sorted(want[key])}')
        for mat in exp.get('no_warning') or []:
            if any(f'material "{mat}"' in t for t in warns):
                bad.append(f'{mat} meets every light but is named')
        if len(warns) != len(exp['expected']):
            bad.append(f'{len(warns)} D27 warnings, want {len(exp["expected"])} (one per material)')
        res.check(f'groups.{phase}.m3_warnings', not bad,
                  f'{len(warns)} D27 warnings, one per material Goo would light differently, naming excluded '
                  f'lighting and excluded shadows apart; {exp.get("no_warning")} not named',
                  '; '.join(bad[:6]), data={'warnings': warns, 'expected': exp})


# C18 coverage scenes: what counts as an empty pixel (nothing drawn: the
# world colour, whatever way the engine fills it) and what counts as drawn.
C18_EMPTY_DE = 5.0        # an empty pixel is within this of the image's own empty colour
C18_EMPTY_MAX_PCT = 1.0   # share of predicted-empty pixels allowed further away (edges)
C18_DRAWN_DE = 10.0       # the empty colour must be at least this far from every panel colour
C18_DETECT_MIN_PCT = 2.0  # a wrong export (other planes or box) must change this share of pixels


def c18_runtime_records(rep, source):
    return (((rep or {}).get(source) or {}).get('states') or {}).get('states') or []


def c18_panel_colours8(ref_path, which_map, quads):
    """{panel name: its 8-bit colour in the reference image} (the median over
    the pixels where the reference draws it)."""
    import numpy as np
    import parity_lib
    img = parity_lib.read_image(ref_path)
    out = {}
    for i, q in enumerate(quads):
        m = which_map == i
        if m.any():
            out[q['name']] = np.median(img[m].reshape(-1, 3), axis=0).round().astype(int).tolist()
    return out


def c18_empty_check(img_path, empty, always_empty, panel_colours8):
    """(ok, text, data): pixels predicted empty match the image's own empty
    colour (its median over pixels empty in every prediction), and that
    colour is not any panel's (as the reference draws them), so a panel
    drawn where it must not be fails."""
    import numpy as np
    import parity_lib
    img = parity_lib.read_image(img_path)
    lab = parity_lib.srgb8_to_oklab(img)
    if always_empty.sum() < 1000:
        return False, f'only {int(always_empty.sum())} pixels are empty in every prediction', {}
    ref8 = np.median(img[always_empty].reshape(-1, 3), axis=0).round().astype(np.uint8)
    ref = parity_lib.srgb8_to_oklab(ref8.reshape(1, 1, 3))[0, 0]
    de = np.linalg.norm(lab - ref, axis=2) * 100.0
    over = float((de[empty] > C18_EMPTY_DE).mean() * 100.0) if empty.any() else 0.0
    nearest = min(((float(np.linalg.norm(parity_lib.srgb8_to_oklab(np.asarray(c, dtype=np.uint8).reshape(1, 1, 3))[0, 0]
                                         - ref) * 100.0), name) for name, c in panel_colours8.items()),
                  default=(float('inf'), 'none'))
    ok = over <= C18_EMPTY_MAX_PCT and nearest[0] >= C18_DRAWN_DE
    text = (f'empty colour {ref8.tolist()} (nearest panel colour: {nearest[1]}, dE_OK {round(nearest[0], 2)}; '
            f'must be >= {C18_DRAWN_DE}); {int(empty.sum())} pixels predicted empty, {round(over, 4)}% of them '
            f'over dE_OK {C18_EMPTY_DE} from it (limit {C18_EMPTY_MAX_PCT}%)')
    return ok, text, {'empty_colour': ref8.tolist(), 'nearest_panel': nearest[1], 'nearest_panel_de': nearest[0],
                      'empty_pixels': int(empty.sum()), 'empty_over_pct': over}


def c18_stock_panel_check(img_path, stock_mask, rect_mask, empty_colour8):
    """(ok, text): the stock-material panel's pixels are drawn (not the empty
    colour) where predicted, and empty elsewhere in its rectangle."""
    import numpy as np
    import parity_lib
    img = parity_lib.read_image(img_path)
    ref = parity_lib.srgb8_to_oklab(np.asarray(empty_colour8, dtype=np.uint8).reshape(1, 1, 3))[0, 0]
    de = np.linalg.norm(parity_lib.srgb8_to_oklab(img) - ref, axis=2) * 100.0
    drawn = de > C18_DRAWN_DE
    want = rect_mask & stock_mask
    clipped = rect_mask & ~stock_mask
    miss = float((~drawn[want]).mean() * 100.0) if want.any() else 0.0
    extra = float(drawn[clipped].mean() * 100.0) if clipped.any() else 0.0
    ok = miss <= C18_EMPTY_MAX_PCT and extra <= C18_EMPTY_MAX_PCT
    return ok, (f'stock panel predicted {"drawn" if want.any() else "clipped"} ({int(want.sum())} pixels drawn, '
                f'{int(clipped.sum())} clipped in its rectangle): {round(miss, 4)}% of the drawn ones look empty, '
                f'{round(extra, 4)}% of the clipped ones look drawn (limit {C18_EMPTY_MAX_PCT}% each)')


# --------------------------------------------------------------------------
# F3-A (docs/phase3/F3_A_DESIGN.md section 6, SDK patch 0018)
# --------------------------------------------------------------------------
# Shader Info materials in each F3 fixture (21 grouped in infogroups; the A4
# scene adds the nested, repeated and linked-group fixtures; B-1 has two)
F3_INFO_MATERIALS = {'f3_cache': 21, 'f3_control': 21, 'f3_changes_json': 24, 'f3_changes_binary': 24,
                     'f3_live': 21, 'f3_batch_fresh': 2, 'f3_batch_cached': 21, 'f3_batch_control': 21,
                     'f3_batch_clean': 21}
# A1, A3, A10b-ctl: the stale count S2b measured on the Linux stand-ins
# (18 of 21: the named-group materials; the 3 default-only keep their sets)
F3_LINUX_STALE = 18
# A4 cases whose edit changes no material's expected sets by design (the key
# must still be computed correctly; the fixture check does not ask for a change)
F3_NO_CHANGE_CASES = ('again_cached', 'group_renamed_order_kept', 'light_deleted', 'light_moved_between_scenes')
# A6: the steps where no material shader file may be written, and the
# material each edits (its own files may be written)
# (step, the material it edits, whether C27-A duplicates may be written):
# only the first cached export after a fresh one writes them (F3A-10 (a));
# the two repeated no-edit exports after it are strict (requirement 3)
F3_A6_STEPS = (('again_cached', None, True), ('again_cached_2', None, False), ('again_cached_3', None, False),
               ('rename_order_kept', None, False), ('light_edit_no_input', None, False),
               ('unrelated_material_edit', 'F3_Unrelated_Mat', False))
F3_C27_REPEAT = ('again_cached', 'again_cached_2', 'again_cached_3')
# The steps f3_checks.py records, in order: A4's change cases (sub_changes;
# each exactly once in the JSON run and in the binary run) and A6's rewrites
# sub-run (sub_cache; every step after 'fresh' is a cached export compared
# with a fresh one). Missing, duplicated, extra or reordered steps fail.
F3_A4_STEPS = ('fresh', 'again_cached', 'group_added', 'group_renamed_order_kept', 'group_renamed_order_changed',
               'group_deleted', 'light_deleted', 'light_moved_between_groups', 'light_use_default_toggled',
               'scene_export_toggled_on', 'light_moved_between_scenes', 'node_use_own_toggled',
               'node_own_groups_changed', 'material_groups_changed', 'grouped_to_ungrouped', 'ungrouped_to_grouped',
               'nested_instance_changed', 'repeated_instances_changed', 'local_group_changed_beside_linked_same_name')
F3_A6_ALL_STEPS = ('fresh', 'again_cached', 'again_cached_2', 'again_cached_3', 'rename_order_kept',
                   'light_edit_no_input', 'unrelated_material_edit', 'shift_cached')
F3_C27_KINDS = ('C27-A', 'C27-B', 'C27-C')
# c27_compare.negative_controls: every case must reject its mutation
F3_C27_CONTROL_CASES = ('duplicate_differs_by_one_byte', 'fragment_shader_changed', 'light_group_constant_stale',
                        'shader_reference_unresolved', 'reference_to_different_content', 'scene_file_changed',
                        'unexpected_file', 'shader_metadata_changed', 'expected_file_missing', 'expected_file_empty',
                        'duplicate_not_attributable', 'unreferenced_copy_not_attributable')
F3_A15_REVIEW = 1.10  # A15: total export time above this ratio is flagged for review (F3-A's own threshold)
F3_KEY_TAIL = re.compile(r'\|fzgroups:[0-9a-f]{64}$')


def _f3(rep):
    return (rep or {}).get('f3') or {}


def _f3_steps(rep, sub):
    return {s['step']: s for s in (_f3(rep).get(sub) or {}).get('steps') or []}


def _f3_step_list(res, cid, rep, sub, expected):
    """Every expected step of a sub-run recorded exactly once, in order, and
    no other. Checked on the recorded list: _f3_steps keeps one record per
    name, so a duplicated step would otherwise hide its other records.
    Returns {step: times recorded}."""
    raw = [s.get('step') for s in (_f3(rep).get(sub) or {}).get('steps') or []]
    times = {n: raw.count(n) for n in set(raw)}
    missing = [n for n in expected if n not in times]
    dup = sorted(f'{n} x{k}' for n, k in times.items() if k > 1)
    extra = sorted(str(n) for n in times if n not in expected)
    order = not (missing or dup or extra) and tuple(raw) != tuple(expected)
    res.check(cid, not (missing or dup or extra or order),
              f'all {len(expected)} expected steps recorded exactly once, in order',
              f'{len(raw)} steps recorded, {len(expected)} expected: missing {missing}, duplicated {dup}, '
              f'not expected {extra}' + ('; not in the expected order' if order else ''),
              data={'recorded': raw, 'expected': list(expected)})
    return times


def _c27_problems(c):
    """Why a c27_compare.compare record is not a complete, equivalent
    comparison: [] when every field is present and consistent, the verdict
    is equivalent, no unexpected difference is recorded and every
    shader-content check passed (F3A-10 review: A4 and A6)."""
    if not isinstance(c, dict) or not c:
        return ['no C27 comparison recorded']
    lack = [k for k in ('raw', 'recognised', 'counts', 'unexpected', 'shader_content', 'no_unexpected',
                        'equivalent') if k not in c]
    if lack:
        return [f'incomplete comparison: {lack} not recorded']
    raw, rec, counts, un, sc = c['raw'], c['recognised'], c['counts'], c['unexpected'], c['shader_content']
    bad = []
    if not isinstance(raw, dict) or any(k not in raw for k in ('identical', 'files_cached', 'files_fresh')) \
            or any(not isinstance(raw.get(k), list) for k in ('differ', 'only_cached', 'only_fresh')):
        bad.append('raw')
    if not isinstance(sc, dict) or any(k not in sc for k in ('equal', 'references')) \
            or any(not isinstance(sc.get(k), list) for k in ('unresolved', 'mismatch')):
        bad.append('shader_content')
    if not isinstance(rec, list) or any(not isinstance(r, dict) or r.get('kind') not in F3_C27_KINDS
                                        or not r.get('file') for r in rec):
        bad.append('recognised')
    if not isinstance(counts, dict) or set(counts) != set(F3_C27_KINDS):
        bad.append('counts')
    if not isinstance(un, list):
        bad.append('unexpected')
    if bad:
        return [f'incomplete comparison: {bad} malformed']
    p = []
    if not raw['files_cached'] or not raw['files_fresh']:
        p.append(f"no files compared (cached {raw['files_cached']}, fresh {raw['files_fresh']})")
    if not sc['references']:
        p.append('no shader reference compared')
    tally = {k: sum(1 for r in rec if r['kind'] == k) for k in F3_C27_KINDS}
    if tally != counts:
        p.append(f'counts {counts} do not match the recognised list {tally}')
    lists = (raw['differ'], raw['only_cached'], raw['only_fresh'])
    if raw['identical'] is not (not any(lists)):
        p.append('raw.identical disagrees with the raw differences')
    diff = set(raw['differ']) | set(raw['only_cached'])
    files = {r['file'] for r in rec}
    if diff - files:
        p.append(f'raw differences no C27 kind covers: {sorted(diff - files)[:3]}')
    if files - diff:
        p.append(f'recognised files that are not raw differences: {sorted(files - diff)[:3]}')
    if raw['only_fresh']:
        p.append(f"missing from the cached export: {raw['only_fresh'][:3]}")
    if c['no_unexpected'] is not True or un:
        p.append(f"{len(un)} unexpected difference(s) (no_unexpected {c['no_unexpected']}): "
                 f"{[str(u.get('file')) + ' - ' + str(u.get('reason')) for u in un[:3] if isinstance(u, dict)]}")
    if sc['equal'] is not True or sc['unresolved'] or sc['mismatch']:
        p.append(f"shader content not equal: unresolved {sc['unresolved'][:3]}, mismatch {sc['mismatch'][:3]}")
    if c['equivalent'] is not True:
        p.append(f"verdict not equivalent ({c['equivalent']})")
    return p


def _f3_correct(step, want):
    """(ok, text): A2's pass condition for one step: every Shader Info
    material's decoded constants equal the independent oracle's and, where
    the step ran a fresh export, the fresh export's."""
    fr = step.get('fresh') or {}
    cdiff = fr.get('constants_differ') if fr else None
    ok = (step['info_materials'] == want and step['correct'] == want and not step['stale']
          and (not fr or (not cdiff and not fr.get('fresh_stale'))))
    text = f"{step['correct']} of {step['info_materials']} correct by the oracle (want {want})"
    if fr:
        text += ("; every material's constants equal the fresh export's" if not cdiff
                 else f"; constants differ from the fresh export's: {cdiff[:8]}")
        if fr.get('fresh_stale'):
            text += f"; the fresh export itself stale: {fr['fresh_stale'][:6]}"
    else:
        text += '; no fresh export in this step'
    if step['stale']:
        text += f"; stale: {step['stale'][:8]}{' ...' if len(step['stale']) > 8 else ''}"
    return ok, text


def _c27_raw_text(raw):
    """The byte-for-byte result: never 'identical' unless every file is."""
    if raw.get('identical'):
        return f"byte-identical: {raw.get('files_cached')} files, names and bytes"
    return (f"NOT byte-identical: {len(raw.get('differ') or [])} differ {(raw.get('differ') or [])[:3]}, "
            f"{len(raw.get('only_cached') or [])} only in the cached export {(raw.get('only_cached') or [])[:3]}, "
            f"{len(raw.get('only_fresh') or [])} only in the fresh one {(raw.get('only_fresh') or [])[:3]}")


def _c27_example(r):
    if r.get('kind') == 'C27-B':
        f = (r.get('fields') or [{}])[0]
        return f"{r.get('file')}: vertex_shader {f.get('cached')} (cached) / {f.get('fresh')} (fresh)"
    return f"{r.get('file')} = {r.get('original')} byte for byte, owner {r.get('owner')}"


def _c27_recognised_text(c):
    rec = c.get('recognised') or []
    if not rec:
        return 'none (' + ('byte-identical' if (c.get('raw') or {}).get('identical') else 'nothing recognised') + ')'
    counts = c.get('counts') or {}
    ex = {}
    for r in rec:
        ex.setdefault(r['kind'], _c27_example(r))
    return '; '.join(f"{k} {counts.get(k, 0)}" + (f" (e.g. {ex[k]})" if k in ex else '') for k in sorted(counts))


def _c27_text(c):
    """c27_compare's four results in one line (diagnostic text)."""
    if not c:
        return 'no C27 comparison recorded'
    sc = c.get('shader_content') or {}
    un = c.get('unexpected') or []
    return (f"F3A-10 comparison: raw {_c27_raw_text(c.get('raw') or {})}; recognised C27: "
            f"{_c27_recognised_text(c)}; shader content {'equal' if sc.get('equal') else 'NOT equal'} "
            f"({sc.get('references')} references); unexpected {len(un)}"
            + (f": {[u['file'] + ' - ' + u['reason'] for u in un[:3]]}" if un else ''))


def _f3_c27_records(res, base, s):
    """A4 (F3A-10 option (a)): four records per step, kept apart; and
    (F3A-10 review) the comparison complete and equivalent."""
    c = (s.get('fresh') or {}).get('c27')
    if not c:
        for k in ('comparison', 'shader_content', 'no_unexpected_difference'):
            res.add(f'{base}.{k}', 'fail', 'no C27 comparison recorded for this step')
        return
    probs = _c27_problems(c)
    res.check(f'{base}.comparison', not probs, 'complete and equivalent to the fresh export: ' + _c27_text(c),
              '; '.join(probs) + ' | ' + _c27_text(c))
    raw = c.get('raw') or {}
    res.add(f'{base}.raw_byte_identity', 'info', _c27_raw_text(raw),
            data={k: raw.get(k) for k in ('identical', 'differ', 'only_cached', 'only_fresh')})
    res.add(f'{base}.c27_recognised', 'info', _c27_recognised_text(c),
            data={'counts': c.get('counts'), 'recognised': (c.get('recognised') or [])[:40]})
    sc = c.get('shader_content') or {}
    res.check(f'{base}.shader_content', sc.get('equal') is True,
              f"all {sc.get('references')} shader references (each material's shader data, pass and context, "
              f"every stage) resolve in both exports and name files with the same bytes",
              f"shader content not equal: unresolved {(sc.get('unresolved') or [])[:3]}, "
              f"mismatch {(sc.get('mismatch') or [])[:3]}", data={'unresolved': sc.get('unresolved'),
                                                                  'mismatch': sc.get('mismatch')})
    un = c.get('unexpected') or []
    res.check(f'{base}.no_unexpected_difference', c.get('no_unexpected') is True and not un,
              ('byte-identical, nothing to recognise' if raw.get('identical') else
               f"every raw difference is a recognised C27 kind ({sum((c.get('counts') or {}).values())} files); "
               f"every other file byte-identical"),
              f"{len(un)} unexpected difference(s): {[u['file'] + ' - ' + u['reason'] for u in un[:4]]}",
              data={'unexpected': un[:40]})


def _f3_strict(step):
    """(ok, text): the incremental export's compiled/Assets and
    compiled/Shaders equal the fresh export's, names and bytes (A4, A5),
    with the expected scene file present and non-empty in both."""
    fr = step.get('fresh') or {}
    if not fr:
        return False, 'no fresh export recorded'
    if fr.get('equal'):
        return True, (f"{fr.get('files')} files equal the fresh export's, names and bytes; scene file "
                      f"{fr.get('expected_scene_file')} present and non-empty in both")
    n = sum(len(fr.get(k) or []) for k in ('differ', 'only_incremental', 'only_fresh'))
    text = (f"{n} file(s) not equal to the fresh export's: differ {fr.get('differ', [])[:4]}, only incremental "
            f"{fr.get('only_incremental', [])[:4]}, only fresh {fr.get('only_fresh', [])[:4]}")
    if fr.get('missing_scene_file') or fr.get('empty_scene_files'):
        text += f"; missing scene file {fr.get('missing_scene_file')}, empty {fr.get('empty_scene_files')}"
    return False, text + '; ' + _c27_text(fr.get('c27'))


def _f3_stale_count(res, cid, step, goo, what):
    """A1, A3, A10b, A10b-ctl: the reproduction. Linux: the measured 18;
    Goo Engine: recorded, and 0 stops the run for review (the test could
    not fail there)."""
    if step is None:
        res.add(cid, 'fail', f'{what}: step not run')
        return
    n = len(step['stale'])
    want = 'at least 1 (0 stops the run for review: the test could not fail)' if goo else \
        f'{F3_LINUX_STALE}, as measured on the Linux stand-ins'
    ok = n >= 1 if goo else n == F3_LINUX_STALE
    res.check(cid, ok, f"{what}: {n} of {step['info_materials']} stale (want {want}): {step['stale'][:4]} ...",
              f"{what}: {n} of {step['info_materials']} stale, want {want}" + (
                  ' - STOP FOR REVIEW: the reproduction did not show the failure' if n == 0 else ''),
              data={'stale': step['stale']})


def check_f3(res, reports, blender):
    """F3-A acceptance (docs/phase3/F3_A_DESIGN.md 6.3) from the F3 phases'
    sub-runs (tools/baseline/f3_checks.py), and A8 and A11b over every
    phase of the suite. A9 is regression.previous_fuzion_identical.*.

      f3.<side>.<phase>.subruns             the sub-runs completed, no export error
      f3.a1.previous.*                      the reproduction on --previous-fuzion-sdk
      f3.a2.<step>.correct, f3.a2.rewrite_targets (INFO: predicted targets)
      f3.a3.*                               clean-start control, hooks unregistered
      f3.a4.<json|binary>.steps             every change case recorded exactly once, in order, in both runs
      f3.a4.<json|binary>.<case>.*          correct, scene_file, dimensions, fixture (0 changed oracle
                                            entries for a no-change case, at least 1 otherwise); F3A-10 (a):
                                            raw_byte_identity (INFO), c27_recognised (INFO), comparison
                                            (complete and equivalent), shader_content, no_unexpected_difference
      f3.a5.<case>.*                        live-patch emulation
      f3.a6.*                               steps (each once, in order); <step>.comparison (every cached
                                            export's comparison complete and equivalent); no unnecessary
                                            rewrites (verified C27-A duplicates allowed in the first cached
                                            export only); c27_stability over two more no-edit cached exports
                                            (the same duplicates, none added, gone or written again);
                                            F3A-9's conservative case
      f3.a7.measurements                    the three measurements in every step
      f3.a8.signature_identity, f3.a8.deep_goo_free
      f3.a10a.*, f3.a10b.*, f3.a10b_ctl.*, f3.a10c.*
      f3.a11b.*                             key-to-shader consistency
      f3.a15.*                              INFO: export and hook times
      f3.c27.*                              candidate stock defect C27: evidence (INFO); controls.* the
                                            negative controls on real exports; previous_stale_detected"""
    fz_all = reports.get('fuzion') or {}
    pr_all = reports.get('previous') or {}
    st_all = reports.get('stock') or {}
    goo = bool((blender or {}).get('goo'))
    if not any(p in fz_all for p in F3_PHASES):
        return
    have_prev = bool(pr_all)

    for side, by_phase in (('fuzion', fz_all), ('previous', pr_all), ('stock', st_all)):
        for phase in F3_PHASES:
            rep = by_phase.get(phase)
            if phase not in by_phase:
                continue
            rec = _f3(rep)
            ok = step_ok(rep, 'F3 sub-runs')
            errs = rec.get('subrun_errors') or []
            res.check(f'f3.{side}.{phase}.subruns', ok is True and not errs and not rec.get('error'),
                      f"sub-runs completed in {rec.get('seconds')} s; no export error logged",
                      f"sub-runs: step {ok}; errors {errs[:3]}; {(rec.get('error') or '').strip()[-300:]}")
            if side == 'fuzion' and phase not in F3_CONTROL_PHASES:
                hooks = rec.get('sdk_hooks') or {}
                res.check(f'f3.fuzion.{phase}.hooks', hooks.get('extension_signature') and hooks.get(
                    'extension_recache') and hooks.get('registered') == ['material_recache', 'material_signature']
                    and rec.get('engine_key'),
                    'SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered '
                    'material_signature and material_recache',
                    f'hooks {hooks}, engine key {rec.get("engine_key")}')

    # A1: the reproduction on the previous SDK
    pr = pr_all.get('f3_cache')
    if pr is None:
        res.add('f3.a1.previous', 'skip', 'no --previous-fuzion-sdk run of f3_cache')
    else:
        st = _f3_steps(pr, 'cache')
        _f3_stale_count(res, 'f3.a1.previous.shift_cached_stale', st.get('shift_cached'), goo,
                        'FuzionSDK-si-2b (previous SDK), shift_cached, flags forced')
        for name in ('fresh', 'again_cached'):
            if name in st:
                ok, t = _f3_correct(st[name], F3_INFO_MATERIALS['f3_cache'])
                res.check(f'f3.a1.previous.{name}.correct', ok, t, t)
        if 'clean' in st:
            ok, t = _f3_correct(st['clean'], F3_INFO_MATERIALS['f3_cache'])
            res.check('f3.a1.previous.clean_correct', ok,
                      "after Armory's Clean (arm.make.clean()) and an export: " + t
                      + ' - Clean verified as a workaround without batching on this platform', t)
        else:
            res.add('f3.a1.previous.clean_correct', 'fail', 'the Clean step did not run')

    # A2, A6, A7 on this SDK
    fz = fz_all.get('f3_cache')
    if fz is not None:
        st = _f3_steps(fz, 'cache')
        want = F3_INFO_MATERIALS['f3_cache']
        for name in ('fresh', 'again_cached', 'shift_cached', 'shift_cleared', 'unshift_cached', 'reshift_cached',
                     'clean'):
            if name not in st:
                res.add(f'f3.a2.{name}.correct', 'fail', 'step not run')
                continue
            ok, t = _f3_correct(st[name], want)
            res.check(f'f3.a2.{name}.correct', ok, t, t)
            if name != 'fresh':
                sok, stext = _f3_strict(st[name])
                res.add(f'f3.a2.{name}.identical_to_fresh', 'info',
                        ('equal: ' if sok else 'NOT equal (not an A2 pass condition; recorded): ') + stext)
        targets = []
        if 'again_cached' in st:
            fw = st['again_cached']['frag_written']
            targets.append(('again_cached: no material fragment shader written', not fw, fw))
        for name in ('shift_cached', 'unshift_cached'):
            s = st.get(name)
            if s:
                changed = set(s.get('oracle_changed') or [])
                targets.append((f'{name}: fragment shaders written only for the {len(changed)} materials whose sets '
                                f'changed, none of the others', set(s['frag_written']) == changed and len(changed) == 18,
                                f"written {len(s['frag_written'])}: {sorted(set(s['frag_written']) - changed)[:4]} "
                                f"beyond the changed ones, {sorted(changed - set(s['frag_written']))[:4]} missing"))
                targets.append((f'{name}: content changed in the fragment shaders of those materials only',
                                set(s.get('frag_changed') or []) == changed,
                                f"changed {len(s.get('frag_changed') or [])}"))
        if 'shift_cleared' in st:
            s = st['shift_cleared']
            targets.append(('shift_cleared: all 21 written', len(s['frag_written']) == want,
                            f"written {len(s['frag_written'])}"))
        missed = [f'{t} ({d})' for t, ok, d in targets if not ok]
        res.add('f3.a2.rewrite_targets', 'info',
                ('optimisation targets (predicted, R3 A2) all met as measured: ' + '; '.join(t for t, _, _ in targets))
                if not missed else ('TARGET MISSED, for review (not a pass condition): ' + '; '.join(missed)),
                data={'targets': [{'target': t, 'met': ok, 'measured': d} for t, ok, d in targets]})
        check_f3_a6(res, fz)
        for side, rep in (('fuzion', fz), ('previous', pr)):
            if rep is not None:
                s = _f3_steps(rep, 'cache')
                res.add(f'f3.a7.{side}.f3_cache', 'info', '; '.join(
                    f"{n}: correct {x['correct']}/{x['info_materials']}, fragments written {len(x['frag_written'])}, "
                    f"changed {len(x['frag_changed']) if x.get('frag_changed') is not None else '-'}, files written "
                    f"{len(x['written'])}, changed {len(x['changed']) if x.get('changed') is not None else '-'}"
                    for n, x in s.items()))

    # A3: the clean-start control
    fz = fz_all.get('f3_control')
    if fz is not None:
        rec = _f3(fz)
        st = _f3_steps(fz, 'control')
        unreg = sorted(rec.get('unregistered_before_first_export') or [])
        res.check('f3.a3.hooks_unregistered', unreg == ['material_recache', 'material_signature']
                  and (rec.get('sdk_hooks') or {}).get('registered') == [],
                  'material_signature and material_recache unregistered before the process\'s first export; new '
                  'project and build folder; every signature reset and every flag cleared at the start',
                  f'unregistered {unreg}, still registered {(rec.get("sdk_hooks") or {}).get("registered")}')
        _f3_stale_count(res, 'f3.a3.shift_cached_stale', st.get('shift_cached'), goo,
                        'this SDK with both hooks unregistered, shift_cached, flags forced')
        keyed = {n: s.get('signatures_with_key') for n, s in st.items() if s.get('signatures_with_key')}
        main_keyed = sorted(m for m, v in (fz.get('material_signatures') or {}).items()
                            if '|fzgroups:' in (v.get('signature') or ''))
        res.check('f3.a3.no_stored_key', not keyed and not main_keyed,
                  f'no stored signature holds |fzgroups: in the main export or any of {len(st)} steps',
                  f'stored keys found: steps {keyed}, main export {main_keyed[:6]}')
        if 'clean' in st:
            ok, t = _f3_correct(st['clean'], F3_INFO_MATERIALS['f3_control'])
            res.check('f3.a3.clean_correct', ok, 'after Clean: ' + t, t)

    # A4: change cases, JSON and binary scene data; both runs, each with
    # every expected step exactly once (F3A-10 review)
    a4 = (('f3_changes_json', 'json'), ('f3_changes_binary', 'binary'))
    a4_run = any(p in fz_all for p, _ in a4)
    for phase, fmt in a4:
        fz = fz_all.get(phase)
        if fz is None:
            if a4_run:
                res.add(f'f3.a4.{fmt}.steps', 'fail', f'{phase} not run, while the other A4 run was: A4 needs both '
                        f'JSON and binary scene data')
            continue
        rec = _f3(fz)
        if rec.get('scene_data') != fmt:
            res.add(f'f3.a4.{fmt}.scene_data', 'fail', f"phase exported {rec.get('scene_data')} scene data, want {fmt}")
        _f3_step_list(res, f'f3.a4.{fmt}.steps', fz, 'changes', F3_A4_STEPS)
        st = _f3_steps(fz, 'changes')
        want = F3_INFO_MATERIALS[phase]
        ext = '.arm' if fmt == 'binary' else '.json'
        for name, s in st.items():
            base = f'f3.a4.{fmt}.{name}'
            ok, t = _f3_correct(s, want)
            res.check(f'{base}.correct', ok, t, t)
            if name == 'fresh':
                continue
            fr = s.get('fresh') or {}
            scene = fr.get('expected_scene_file') or ''
            sizes = s.get('scene_files') or {}
            ok = (scene.endswith(ext) and scene in sizes and sizes[scene] > 0 and not fr.get('missing_scene_file')
                  and not fr.get('empty_scene_files'))
            res.check(f'{base}.scene_file', ok,
                      f'{scene} present and non-empty in the incremental export ({sizes.get(scene)} bytes) and the '
                      f'fresh one; compared byte for byte below',
                      f"expected {scene} ({ext}); incremental scene files {sizes}; missing in either "
                      f"{fr.get('missing_scene_file')}; empty {fr.get('empty_scene_files')}")
            dims = fr.get('dimension_differences') or []
            res.check(f'{base}.dimensions', not dims, 'no object dimension differs from the fresh export',
                      f'object dimensions differ from the fresh export (for investigation; not put down to C26): '
                      f'{dims[:4]}')
            # F3A-10 option (a): raw bytes (INFO), recognised C27 (INFO),
            # shader content and unexpected differences (pass conditions)
            _f3_c27_records(res, base, s)
            # the fixture did what the case needs: the oracle's changed
            # materials, recorded as a list, are none for a no-change case
            # and at least one for a change case (F3A-10 review)
            oc = s.get('oracle_changed')
            if not isinstance(oc, list):
                res.add(f'{base}.fixture', 'fail', f'the oracle\'s changed materials not recorded as a list: {oc!r}')
            elif name in F3_NO_CHANGE_CASES:
                res.check(f'{base}.fixture', not oc,
                          'no material\'s expected sets change, as designed: 0 changed oracle entries',
                          f'{len(oc)} material(s) with changed expected sets in a case designed to change none: '
                          f'{oc[:4]} (misclassified case or changed fixture)')
            else:
                res.check(f'{base}.fixture', len(oc) >= 1,
                          f'the edit changes the expected sets of {len(oc)} material(s): {oc[:4]} ...',
                          'the edit changed no material\'s expected sets: the case tests nothing')
        pr = pr_all.get(phase)
        if pr is not None:
            ps = _f3_steps(pr, 'changes')
            res.add(f'f3.a4.{fmt}.previous', 'info',
                    'FuzionSDK-si-2b, stale per step (recorded, not a pass condition): '
                    + ', '.join(f"{n} {len(x['stale'])}" for n, x in ps.items()))

    # A5: live-patch emulation
    for side, rep in (('fuzion', fz_all.get('f3_live')), ('previous', pr_all.get('f3_live'))):
        if rep is None:
            continue
        st = _f3_steps(rep, 'live')
        for name, s in st.items():
            if name == 'fresh':
                continue
            r = s.get('retained') or {}
            if side == 'previous':
                res.add(f'f3.a5.previous.{name}', 'info',
                        f"FuzionSDK-si-2b (recorded, not a pass condition): {len(s['stale'])} stale; flag set at "
                        f"entry {len(r.get('flag_set_at_entry') or [])}, at the signature check "
                        f"{len(r.get('reached_check_with_flag_set') or [])} of {len(r.get('key_changed') or [])} "
                        f"materials whose sets changed")
                continue
            base = f'f3.a5.{name}'
            ok, t = _f3_correct(s, F3_INFO_MATERIALS['f3_live'])
            res.check(f'{base}.correct', ok, t, t)
            ok, t = _f3_strict(s)
            res.check(f'{base}.identical_to_fresh', ok, 'within what live patching rewrites (the current scene and '
                      'its materials): ' + t, t)
            dims = (s.get('fresh') or {}).get('dimension_differences') or []
            res.check(f'{base}.dimensions', not dims, 'no object dimension differs from the fresh export',
                      f'object dimensions differ (for investigation): {dims[:4]}')
            text = (f"flag set at the exporter's entry for {len(r.get('flag_set_at_entry') or [])} and at the "
                    f"signature check for {len(r.get('reached_check_with_flag_set') or [])} of the "
                    f"{len(r.get('key_changed') or [])} materials whose sets changed")
            if r.get('exercised'):
                res.add(f'{base}.retained_cache', 'pass', 'retained-cache behaviour exercised: ' + text)
            else:
                res.add(f'{base}.retained_cache', 'skip', 'retained-cache behaviour not exercised (this case is no '
                        'evidence on this platform): ' + text)

    check_f3_batch(res, fz_all, pr_all, goo, have_prev)

    # A7: the three measurements in every step of every sub-run
    missing = []
    steps = 0
    for phase in F3_PHASES:
        for sub, val in _f3(fz_all.get(phase)).items():
            if not isinstance(val, dict) or not isinstance(val.get('steps'), list):
                continue
            for i, s in enumerate(val['steps']):
                steps += 1
                need = ['correct', 'info_materials', 'written', 'frag_written', 'glsl_written']
                if i:
                    need += ['changed', 'frag_changed']
                lack = [k for k in need if s.get(k) is None]
                if lack:
                    missing.append(f'{phase}/{sub}/{s["step"]}: {lack}')
    res.check('f3.a7.measurements', steps and not missing,
              f'correctness, content changed and files written recorded separately in all {steps} steps',
              f'measurements missing: {missing[:6]}')

    check_f3_a8(res, fz_all, pr_all)
    check_f3_a11b(res, fz_all)
    check_f3_a15(res, fz_all, pr_all)
    check_f3_c27(res, fz_all, pr_all, st_all, have_prev)


def check_f3_a6_repeat(res, st, times=None):
    """F3A-10 requirement 3 (corrected after the F3A-10 review): after the
    first cached export, two more with no edit. Each of the three records
    one complete, equivalent comparison; the C27 duplicates (C27-A, C27-C)
    are the same files, of the same kind, in all three (none added, none
    gone) and the whole recognised classification is the same; neither
    repeated export writes a duplicate again. times: {step: times recorded}."""
    steps = [st.get(n) for n in F3_C27_REPEAT]
    if any(x is None for x in steps):
        res.add('f3.a6.c27_stability', 'fail', f'repeated steps not run: {[n for n, x in zip(F3_C27_REPEAT, steps) if x is None]}')
        return
    twice = [f'{n} x{times[n]}' for n in F3_C27_REPEAT if times is not None and times.get(n) != 1]
    cs = [(x.get('fresh') or {}).get('c27') for x in steps]
    probs = {n: _c27_problems(c) for n, c in zip(F3_C27_REPEAT, cs)}
    probs = {n: p for n, p in probs.items() if p}

    def recognised(c, kinds):
        rec = (c or {}).get('recognised') if isinstance(c, dict) else None
        return sorted((str(r.get('file')), r.get('kind')) for r in rec or [] if isinstance(r, dict) and r.get('kind') in kinds)
    dups = [recognised(c, ('C27-A', 'C27-C')) for c in cs]
    every = [recognised(c, F3_C27_KINDS) for c in cs]
    glsl = [x.get('glsl_written') or [] for x in steps]
    files = [x.get('written') or [] for x in steps]
    added, gone = [], []
    for i in (1, 2):
        added += [f'{F3_C27_REPEAT[i]}: {f} ({k})' for f, k in sorted(set(dups[i]) - set(dups[i - 1]))]
        gone += [f'{F3_C27_REPEAT[i]}: {f} ({k})' for f, k in sorted(set(dups[i - 1]) - set(dups[i]))]
    reclassified = every[1] != every[0] or every[2] != every[0]
    dup_files = {f for d in dups for f, _ in d}
    rewritten = sorted({f for fs in files[1:] for f in fs if f in dup_files})
    text = (f"C27 duplicates per export: {[len(d) for d in dups]} ({[f.split('/')[-1] + ' ' + k for f, k in dups[0]]}); "
            f"recognised per export: {[len(e) for e in every]}; .glsl files written in the repeated exports: "
            f"{[len(g) for g in glsl[1:]]}; all files written: {[len(f) for f in files]}")
    why = []
    if twice:
        why.append(f'repeated steps not recorded exactly once: {twice}')
    if probs:
        why.append('comparison missing, incomplete or not equivalent: ' + '; '.join(
            f'{n}: {", ".join(p[:2])}' for n, p in probs.items()))
    if added:
        why.append(f'duplicates added {added[:4]}')
    if gone:
        why.append(f'duplicates disappeared {gone[:4]}')
    if reclassified and not (added or gone):
        why.append('the recognised C27 classification differs between the no-edit exports')
    if rewritten:
        why.append(f'duplicates written again {rewritten[:4]}')
    if why:
        res.add('f3.a6.c27_stability', 'fail', 'STOP FOR REVIEW: the no-edit cached exports are not stable ('
                + '; '.join(why) + '): ' + text)
    else:
        res.add('f3.a6.c27_stability', 'pass', 'stable: one complete, equivalent comparison per export; the same '
                'duplicates, of the same kind, in all three no-edit cached exports, none added, none gone, none '
                'written again; the same recognised classification: ' + text)
    res.add('f3.a6.c27_repeat_writes', 'info', 'files each no-edit cached export writes (recorded): ' + '; '.join(
        f"{n}: {len(f)} files, .glsl {[g.split('/')[-1] for g in gs]}" for n, f, gs in zip(F3_C27_REPEAT, files, glsl)),
        data={n: f for n, f in zip(F3_C27_REPEAT, files)})


def check_f3_c27(res, fz_all, pr_all, st_all, have_prev):
    """C27 records (INFO), the negative controls on real exports, and the
    previous SDK's stale steps still rejected (F3A-10 requirements 4, 7)."""
    for side, by_phase in (('stock', st_all), ('previous', pr_all), ('fuzion', fz_all)):
        rep = by_phase.get('f3_nested')
        if rep is not None:
            for name in ('again_cached', 'again_cleared'):
                s = _f3_steps(rep, 'goo_free_cache').get(name)
                if s:
                    res.add(f'f3.c27.{side}.goo_free.{name}', 'info',
                            'candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): '
                            + _c27_text((s.get('fresh') or {}).get('c27')))
    rep = pr_all.get('f3_cache')
    if rep is not None:
        s = _f3_steps(rep, 'cache').get('again_cached')
        if s:
            res.add('f3.c27.previous.f3_cache.again_cached', 'info',
                    'FuzionSDK-si-2b, the light-group scene, first cached export (evidence; recorded): '
                    + _c27_text((s.get('fresh') or {}).get('c27')))
    # negative controls: every mutation rejected, the unmutated pair accepted
    covered = set()
    for side, by_phase in (('fuzion', fz_all), ('previous', pr_all), ('stock', st_all)):
        for phase in F3_PHASES:
            for sub, val in _f3(by_phase.get(phase)).items():
                if not isinstance(val, dict) or not isinstance(val.get('steps'), list):
                    continue
                for x in val['steps']:
                    ctl = (x.get('fresh') or {}).get('c27_controls')
                    if not ctl:
                        continue
                    app = [c for c in ctl if c.get('applicable')]
                    wrong = [c['case'] for c in app if not c.get('ok')]
                    na = [c['case'] for c in ctl if not c.get('applicable')]
                    if side == 'fuzion':
                        covered |= {c['case'] for c in app if c.get('ok')}
                    res.check(f"f3.c27.controls.{side}.{phase}.{sub}.{x['step']}", not wrong,
                              f"unmutated pair accepted; {len(app) - 1} mutation(s) all rejected"
                              + (f"; not applicable here: {na}" if na else ''),
                              f"NOT as expected: {wrong}; " + '; '.join(
                                  f"{c['case']}: {c.get('detail')}" for c in app if not c.get('ok'))[:600],
                              data={'controls': ctl})
    if covered or fz_all.get('f3_cache') is not None:
        miss = [c for c in F3_C27_CONTROL_CASES if c not in covered]
        res.check('f3.c27.controls.coverage', not miss and 'unmutated' in covered,
                  f'every negative control applied and rejected at least once on this SDK ({len(F3_C27_CONTROL_CASES)} '
                  f'cases), and every unmutated pair accepted',
                  f'never applied or never rejected: {miss}' + ('' if 'unmutated' in covered else '; no unmutated pair '
                                                                'accepted'))
    # independent: the comparison does not hide F3 itself
    if not have_prev:
        res.add('f3.c27.previous_stale_detected', 'skip', 'no --previous-fuzion-sdk run')
        return
    found, missed = [], []
    for phase, subs in (('f3_cache', ('cache', 'rewrites')), ('f3_changes_json', ('changes',)),
                        ('f3_changes_binary', ('changes',))):
        for sub in subs:
            for name, x in _f3_steps(pr_all.get(phase), sub).items():
                c = (x.get('fresh') or {}).get('c27')
                if not x.get('stale') or not c:
                    continue
                frag = [u for u in c.get('unexpected') or [] if u['file'].endswith('.frag.glsl')]
                (found if not c.get('equivalent') and frag else missed).append(f'{phase}/{sub}/{name}')
    res.check('f3.c27.previous_stale_detected', bool(found) and not missed,
              f'FuzionSDK-si-2b: all {len(found)} cached steps with stale materials are rejected by the F3A-10 '
              f'comparison, each with unexpected fragment-shader differences (the C27 allowance does not hide F3)',
              f'stale steps the comparison accepted: {missed}; rejected: {len(found)}')


def _f3_written_text(g, c):
    """A written .glsl file and what is known about it (A6's detail)."""
    parts = [('fragment of ' + ', '.join(c['fragment_of'])) if c.get('fragment_of') else 'not a fragment shader']
    if c.get('new_file'):
        parts.append('new file')
    parts.append('content changed' if c.get('content_changed') else 'content unchanged')
    if c.get('identical_text_in'):
        parts.append(f"identical text in {c['identical_text_in'][:2]} (unmerged duplicate: candidate stock defect "
                     f"C27)")
    return f"{g} ({', '.join(parts)})"


def check_f3_a6(res, fz):
    st = _f3_steps(fz, 'rewrites')
    rec = (_f3(fz).get('rewrites') or {})
    # F3A-10 review: every step recorded once; every cached export's
    # comparison with its fresh export present, complete and equivalent
    times = _f3_step_list(res, 'f3.a6.steps', fz, 'rewrites', F3_A6_ALL_STEPS)
    for name in F3_A6_ALL_STEPS[1:]:
        s = st.get(name)
        c = ((s or {}).get('fresh') or {}).get('c27')
        probs = ['step not run'] if s is None else _c27_problems(c)
        res.check(f'f3.a6.{name}.comparison', not probs, 'complete and equivalent to the fresh export: ' + _c27_text(c),
                  '; '.join(probs) + ' | ' + _c27_text(c))
    for name, edited, c27_allowed in F3_A6_STEPS:
        s = st.get(name)
        if s is None:
            res.add(f'f3.a6.{name}.no_shader_rewrite', 'fail', 'step not run')
            continue
        own = (f'Shaders/{edited}_',) if edited else ()
        cl = s.get('glsl_written_classified') or {}
        # a material shader file is one a material's shader data names, or
        # one named after a material's shader data; a file not classified so
        # counts as one (strict). The render path's own shaders
        # (compositor_pass) are written by stock on every export.
        other = [g for g in s['glsl_written'] if (cl.get(g) or {}).get('material_shader') is False]
        written = [g for g in s['glsl_written'] if g not in other and not (own and g.startswith(own))]
        # F3A-10 option (a), requirement 3: in the first cached export only,
        # a written file may be a C27-A duplicate: a new .vert.glsl file that
        # this step's comparison recognised (same bytes as the fresh
        # export's original, named after the material and context that use
        # it). Never a fragment shader; never in the repeated exports.
        c = (s.get('fresh') or {}).get('c27') or {}
        verified = not _c27_problems(c)  # complete and equivalent (F3A-10 review)
        dup = {r['file'] for r in c.get('recognised') or [] if r['kind'] == 'C27-A'} if verified else set()
        c27 = [g for g in written if c27_allowed and g in dup and g.endswith('.vert.glsl')
               and (cl.get(g) or {}).get('new_file')]
        bad = [g for g in written if g not in c27]
        detail = '; '.join(_f3_written_text(g, cl.get(g) or {}) for g in bad[:6])
        res.check(f'f3.a6.{name}.no_shader_rewrite', not bad,
                  ('no material shader file (.glsl) written' if not written else
                   f'{len(written)} material shader file(s) written (raw), each a new C27-A duplicate vertex shader '
                   f'recognised by this step\'s comparison: {[g.split("/")[-1] for g in c27]}')
                  + (f' except {edited}\'s' if edited else '')
                  + f"; fragment shaders written {len(s['frag_written'])}; render-path shaders written as on "
                  f"every export: {[g.split('/')[-1] for g in other]}",
                  f'{len(bad)} material shader file(s) written'
                  + (' (no C27 allowance in this step)' if not c27_allowed else
                     '' if verified else ' (no C27 allowance: this step\'s comparison is not a complete, equivalent '
                     'one)') + f': {detail}',
                  data={'written_raw': written, 'c27_duplicates': c27, 'not_allowed': bad, 'render_path': other,
                        'classified': {g: cl.get(g) for g in written}})
    check_f3_a6_repeat(res, st, times)
    # F3A-9: a Shader Info loop output linked to a node the Material Output
    # does not reach: in the key (conservative), its files written with
    # identical content after a shift
    cons, ctl = rec.get('conservative'), rec.get('control')
    shift = st.get('shift_cached')
    if shift is None or not cons:
        res.add('f3.a6.conservative', 'fail', 'shift_cached or the conservative material not recorded')
        return
    m = (shift.get('materials') or {}).get(cons) or {}
    a = m.get('a11b') or {}
    entries = a.get('conservative') or []
    written = cons in shift['frag_written']
    changed = cons in (shift.get('frag_changed') or [])
    ok = bool(a.get('key')) and entries and all(e.get('graph_unreachable') for e in entries) and not changed
    res.check('f3.a6.conservative', ok,
              f"{cons}: key non-empty, {len(entries)} conservative entry (linked, not reachable from the Material "
              f"Output, no call emitted); after the shift its files {'were written' if written else 'were not written'}"
              f" with identical content (F3A-9: accepted, recorded)",
              f"{cons}: key {a.get('key')!r}, entries {entries}, written {written}, content changed {changed}")
    m = (shift.get('materials') or {}).get(ctl) or {}
    a = m.get('a11b') or {}
    written = ctl in shift['frag_written']
    res.check('f3.a6.ambient_only', a.get('key') == '' and not written,
              f"{ctl} (only Ambient Lighting linked): key '', not written after the shift",
              f"{ctl}: key {a.get('key')!r}, written {written}")


def check_f3_batch(res, fz_all, pr_all, goo, have_prev):
    # A10a: B-1, fresh export with Batch Materials on
    fz, pr = fz_all.get('f3_batch_fresh'), pr_all.get('f3_batch_fresh')
    if fz is not None:
        s = _f3_steps(fz, 'batch_fresh').get('fresh')
        if s is None:
            res.add('f3.a10a.correct', 'fail', 'step not run')
        else:
            frags = {n: tuple(m['frags']) for n, m in (s.get('materials') or {}).items()}
            mesh = {n: [f for f in fs if '_mesh.' in f] for n, fs in frags.items()}
            distinct = len({tuple(v) for v in mesh.values()}) == len(mesh) == 2
            ok, t = _f3_correct(s, F3_INFO_MATERIALS['f3_batch_fresh'])
            res.check('f3.a10a.correct', ok and distinct,
                      f'two mesh fragment shaders {sorted(mesh.values())}; ' + t,
                      f'mesh fragment shaders {mesh} (distinct {distinct}); ' + t)
            ps = _f3_steps(pr, 'batch_fresh').get('fresh') if pr is not None else None
            if ps is None:
                res.add('f3.a10a.previous_sharing', 'skip' if not have_prev else 'fail',
                        'no --previous-fuzion-sdk run' if not have_prev else 'step not run on the previous SDK')
            else:
                shared = _f3(pr).get('batch_signatures_shared') or []
                pm = ps.get('materials') or {}
                a, b = pm.get('F3_BatchA_Mat') or {}, pm.get('F3_BatchB_Mat') or {}
                sharing = (bool(shared) and a.get('frags') and a.get('frags') == b.get('frags')
                           and 'F3_BatchB_Mat' in ps['stale'] and b.get('calls') == a.get('calls'))
                res.check('f3.a10a.previous_sharing', sharing,
                          f'FuzionSDK-si-2b: batch signatures shared {shared}; F3_BatchB_Mat uses '
                          f'{b.get("shader_data")} with F3_BatchA_Mat\'s constants (stale): the predicted B-1 sharing',
                          f'FuzionSDK-si-2b: the predicted sharing did not appear (shared {shared}, stale '
                          f'{ps["stale"]}) - STOP FOR REVIEW')
                inv_a, inv_b = ps.get('inventory') or {}, s.get('inventory') or {}
                only_new = sorted(set(inv_b) - set(inv_a))
                only_prev = sorted(set(inv_a) - set(inv_b))
                differ = sorted(k for k in set(inv_a) & set(inv_b) if inv_a[k] != inv_b[k])
                fb = (s.get('materials') or {}).get('F3_BatchB_Mat') or {}
                allowed_new = {f'Shaders/{fb.get("shader_data")}'} | {f'Shaders/{f}' for f in fb.get('frags') or []
                                                                       if f.startswith('F3_BatchB_Mat_')}
                scenes = sorted(set(s.get('scene_without_refs') or {}) | set(ps.get('scene_without_refs') or {}))
                scene_ok = all((s.get('scene_without_refs') or {}).get(f) == (ps.get('scene_without_refs') or {}).get(f)
                               for f in scenes)
                refs_new = {f: r for f, r in (s.get('scene_material_refs') or {}).items()}
                refs_prev = {f: r for f, r in (ps.get('scene_material_refs') or {}).items()}
                ref_diff = sorted((f, n) for f in scenes for n in set(refs_new.get(f, {})) | set(refs_prev.get(f, {}))
                                  if refs_new.get(f, {}).get(n) != refs_prev.get(f, {}).get(n))
                ok = (not only_prev and set(only_new) == allowed_new
                      and set(differ) <= {f'Assets/{f}' for f in scenes} and scene_ok
                      and ref_diff == [(f, 'F3_BatchB_Mat') for f in scenes if f'Assets/{f}' in differ]
                      and fb.get('correct') and b.get('calls') != fb.get('calls'))
                res.check('f3.a10a.sdk_differences', ok,
                          f'differences from FuzionSDK-si-2b limited to the explicit list: new {only_new} (the second '
                          f'material\'s shader data and its own mesh fragment shader) and, in {differ}, only '
                          f'F3_BatchB_Mat\'s shader reference; explained by the decoded constants (this SDK '
                          f'{fb.get("calls")}, oracle-correct; FuzionSDK-si-2b {b.get("calls")}, F3_BatchA_Mat\'s); '
                          f'everything else byte-identical ({len(set(inv_a) & set(inv_b)) - len(differ)} files)',
                          f'unexpected differences: only new {only_new} (allowed {sorted(allowed_new)}), only previous '
                          f'{only_prev}, differ {differ}, scene beyond references equal {scene_ok}, references '
                          f'{ref_diff}')

    # A10b, A10b-ctl, A10c
    for phase, label, sub in (('f3_batch_cached', 'a10b', 'batch_cached'), ('f3_batch_control', 'a10b_ctl',
                                                                            'batch_control'),
                              ('f3_batch_clean', 'a10c', 'batch_clean')):
        for side, rep in (('fuzion', fz_all.get(phase)), ('previous', pr_all.get(phase))):
            if rep is None:
                if side == 'previous':
                    res.add(f'f3.{label}.previous', 'skip' if not have_prev else 'fail',
                            'no --previous-fuzion-sdk run' if not have_prev else 'not run on the previous SDK')
                continue
            rec = _f3(rep)
            st = _f3_steps(rep, sub)
            pre = rec.get('pre_edit') or {}
            pfx = f'f3.{label}' + ('.previous' if side == 'previous' else '')
            res.check(f'{pfx}.pre_edit', pre.get('ok') is True,
                      f"pre-edit state {pre.get('correct')} of {pre.get('of')} correct; no two materials share a "
                      f"batch signature (fixture isolation, requirement 1)",
                      f"pre-edit {pre} - STOP: the cached reproduction would be contaminated; "
                      f"{rec.get('stopped') or ''}")
            if not pre.get('ok'):
                continue
            want = F3_INFO_MATERIALS[phase]
            if label == 'a10b_ctl' and side == 'previous':
                # the previous SDK has neither hook; its run of the control
                # fixture is recorded only (its main export is compared in A9)
                s = st.get('shift_cached') or {}
                res.add('f3.a10b_ctl.previous.shift_cached', 'info',
                        f"FuzionSDK-si-2b on the control fixture (recorded): {len(s.get('stale') or [])} of "
                        f"{s.get('info_materials')} stale after shift_cached")
                continue
            if label == 'a10b_ctl':
                regs = (rec.get('sdk_hooks') or {}).get('registered')
                unreg = rec.get('unregistered_before_first_export')
                res.check('f3.a10b_ctl.hooks', regs == ['material_signature'] and unreg == ['material_recache'],
                          'material_signature registered, material_recache unregistered before the first export; '
                          'new project and build folder',
                          f'registered {regs}, unregistered {unreg}')
                _f3_stale_count(res, 'f3.a10b_ctl.shift_cached_stale', st.get('shift_cached'), goo,
                                'key on, recheck off, Batch Materials, shift_cached')
                s = st.get('live_light_group_change')
                if s is not None:
                    r = s.get('retained') or {}
                    res.add('f3.a10b_ctl.live_light_group_change', 'info',
                            f"{len(s['stale'])} stale after the live edit; flag set at the signature check for "
                            f"{len(r.get('reached_check_with_flag_set') or [])} of {len(r.get('key_changed') or [])}")
                continue
            if side == 'previous':
                if label == 'a10b':
                    _f3_stale_count(res, 'f3.a10b.previous.shift_cached_stale', st.get('shift_cached'), goo,
                                    'FuzionSDK-si-2b, Batch Materials, shift_cached (the B-2 reproduction)')
                else:
                    _f3_stale_count(res, 'f3.a10c.previous.shift_cached_stale', st.get('shift_cached'), goo,
                                    'FuzionSDK-si-2b, Batch Materials, shift_cached (the state Clean starts from)')
                    if 'clean' in st:
                        ok, t = _f3_correct(st['clean'], want)
                        res.check('f3.a10c.previous.clean_correct', ok,
                                  "after Armory's Clean: " + t + ' - Clean verified as a workaround for cached Batch '
                                  'Materials on this platform', t)
                    else:
                        res.add('f3.a10c.previous.clean_correct', 'fail', 'the Clean step did not run')
                continue
            for name, s in st.items():
                if name == 'fresh':
                    continue
                ok, t = _f3_correct(s, want)
                res.check(f'{pfx}.{name}.correct', ok, t,
                          t + (' - returns for review (F3A-8)' if label == 'a10b' else ''))
                sok, stext = _f3_strict(s)
                res.add(f'{pfx}.{name}.identical_to_fresh', 'info',
                        ('equal: ' if sok else 'NOT equal (not an A10 pass condition; recorded): ') + stext)
                r = s.get('retained')
                if r is not None:
                    res.add(f'{pfx}.{name}.retained_cache', 'info',
                            ('exercised' if r.get('exercised') else 'NOT exercised')
                            + f": flag set at entry for {len(r.get('flag_set_at_entry') or [])}, at the signature check "
                            f"for {len(r.get('reached_check_with_flag_set') or [])} of {len(r.get('key_changed') or [])} "
                            f"(Batch Materials: the recheck runs between the two)")


def check_f3_a8(res, fz_all, pr_all):
    """A8: every material signature of every phase the previous SDK also
    exported equals its signature there, or, for a material with a grouped
    Shader Info instance, that signature plus |fzgroups: and 64 hex digits."""
    if not pr_all:
        res.add('f3.a8.signature_identity', 'skip', 'no --previous-fuzion-sdk run')
    else:
        phases, mats, keyed, bad, missing = 0, 0, 0, [], []
        for phase in sorted(set(fz_all) & set(pr_all)):
            a = (pr_all.get(phase) or {}).get('material_signatures')
            b = (fz_all.get(phase) or {}).get('material_signatures')
            if a is None or b is None:
                missing.append(phase)
                continue
            phases += 1
            for name in sorted(set(a) | set(b)):
                mats += 1
                pa, pb = (a.get(name) or {}).get('signature'), (b.get(name) or {}).get('signature')
                # where this SDK's signature hook was unregistered (A3's
                # control) no key may be appended: the signature must equal
                # the previous one
                off = 'material_signature' in (_f3(fz_all.get(phase)).get('unregistered_before_first_export') or [])
                key = None if off else (b.get(name) or {}).get('key')
                if pa is None or pb is None:
                    bad.append(f'{phase}/{name}: signed on one SDK only')
                elif key:
                    keyed += 1
                    if not (F3_KEY_TAIL.fullmatch(key) and pb == pa + key):
                        bad.append(f'{phase}/{name}: not the previous signature plus its key')
                elif pb != pa:
                    bad.append(f'{phase}/{name}: differs, no grouped instance')
        res.check('f3.a8.signature_identity', not bad and not missing and phases > 0,
                  f'{mats} material signatures in {phases} phases: {mats - keyed} equal to FuzionSDK-si-2b\'s '
                  f'(where the signature hook was unregistered, every one), {keyed} (grouped Shader Info) equal to it '
                  f'plus |fzgroups: and 64 hex digits',
                  f'{len(bad)} signature(s) not as expected: {bad[:6]}; phases without a signature record: '
                  f'{missing[:6]}')
    rep = fz_all.get('f3_nested')
    if rep is not None:
        n = _f3(rep).get('nested') or {}
        ok = step_ok(rep, 'Armory export_data') is True and n.get('key') == '' and n.get('relevant_groups') == 0
        res.check('f3.a8.deep_goo_free', ok,
                  f"{n.get('levels')} levels of nested node groups and {n.get('repeat')} repeated instances, no Shader "
                  f"Info: exported without error; key '' ({n.get('key_seconds')} s, no relevant group walked)",
                  f'export {step_ok(rep, "Armory export_data")}, nested {n}')


def check_f3_a11b(res, fz_all):
    """A11b over every phase's main export and every F3 sub-run step."""
    phases, mats, problems, cons, oracle_bad, errors = 0, 0, [], 0, [], []
    for phase, rep in sorted(fz_all.items()):
        kc = (rep or {}).get('f3_key_consistency')
        if kc is None:
            continue
        if kc.get('error'):
            errors.append(f"{phase}: {kc['error']}")
            continue
        phases += 1
        mats += kc.get('materials') or 0
        problems += [f'{phase}/{n}: {p}' for n, p in (kc.get('a11b_problems') or {}).items()]
        cons += len(kc.get('conservative') or {})
        if kc.get('oracle_correct') != kc.get('with_calls'):
            oracle_bad.append(f"{phase}: {kc.get('oracle_correct')}/{kc.get('with_calls')} "
                              f"{list((kc.get('oracle_problems') or {}).items())[:2]}")
    res.check('f3.a11b.main_exports', phases > 0 and not problems and not errors,
              f'{mats} Shader Info materials in {phases} phases: every emitted instance in the key with the oracle\'s '
              f'and the decoded constants\' value; {cons} material(s) with conservative entries only where graph-'
              f'unreachable (F3A-9); all-ungrouped materials keep key \'\'',
              f'problems {problems[:6]}; errors {errors[:3]}')
    res.check('f3.oracle.main_exports', phases > 0 and not oracle_bad and not errors,
              f'every Shader Info call written in {phases} phases\' main exports equals the independent oracle',
              f'oracle disagreements: {oracle_bad[:6]}; errors {errors[:3]}')
    # In the two controls (hooks unregistered) a stale shader's constants
    # differ from the key's entries: that is the defect they demonstrate
    # (A3, A10b-ctl), counted there. Here such a material may differ from its
    # constants only, and only when the step also counts it stale; its
    # entries must still equal the oracle.
    steps, smats, sprob, ctl_stale = 0, 0, [], 0
    for phase in F3_PHASES:
        for sub, val in _f3(fz_all.get(phase)).items():
            if not isinstance(val, dict) or not isinstance(val.get('steps'), list):
                continue
            for s in val['steps']:
                steps += 1
                stale = set(s.get('stale') or [])
                for n, m in (s.get('materials') or {}).items():
                    a = m.get('a11b')
                    if a is None:
                        continue
                    smats += 1
                    if a.get('ok'):
                        continue
                    probs = a.get('problems') or []
                    if phase in F3_CONTROL_PHASES and n in stale and probs and all(
                            p.endswith('does not match the shader constants') for p in probs):
                        ctl_stale += 1
                        continue
                    sprob.append(f"{phase}/{sub}/{s['step']}/{n}: {probs[:2]}")
    res.check('f3.a11b.subruns', steps > 0 and not sprob,
              f'{smats} material records in {steps} sub-run steps consistent; in the controls (hooks '
              f'unregistered) {ctl_stale} stale material record(s) whose constants differ from entries that equal '
              f'the oracle (the demonstrated defect)',
              f'{len(sprob)} inconsistent: {sprob[:6]}')


def check_f3_a15(res, fz_all, pr_all):
    """A15 (INFO): median export time of 5 and the time inside the hooks,
    this SDK against the previous; above F3_A15_REVIEW flagged."""
    for phase in ('f3_perf_groups', 'f3_perf_goofree'):
        a = _f3(pr_all.get(phase)).get('perf') or {}
        b = _f3(fz_all.get(phase)).get('perf') or {}
        for mode in sorted(set(a) | set(b)):
            pa, pb = a.get(mode) or {}, b.get(mode) or {}
            ta, tb = pa.get('total_median'), pb.get('total_median')
            ratio = tb / ta if ta and tb else None
            hooks = '; '.join(f"{k} {v * 1000:.3f} ms over {(pb.get('hook_calls') or {}).get(k)} calls"
                              for k, v in sorted((pb.get('hook_median') or {}).items())) or 'no hook timed'
            flag = '' if ratio is None or ratio <= F3_A15_REVIEW else \
                f' - ABOVE {F3_A15_REVIEW:.2f} TIMES: flagged for review'
            spread = '; '.join(f"{lbl} runs {min(r['total'] for r in p['runs']):.4f}-"
                               f"{max(r['total'] for r in p['runs']):.4f} s"
                               for lbl, p in (('this SDK', pb), ('previous', pa)) if p.get('runs'))
            made = '; '.join(f"{lbl}: {p['shader_data_used']} shader data file(s) for {p['materials_exported']} "
                             f"material(s), {p['glsl_files']} .glsl files"
                             for lbl, p in (('this SDK', pb), ('previous', pa)) if 'shader_data_used' in p)
            res.add(f'f3.a15.{phase}.{mode}', 'info',
                    f"total export (median of {len(pb.get('runs') or [])}): this SDK "
                    f"{tb if tb is None else round(tb, 4)} s, FuzionSDK-si-2b {ta if ta is None else round(ta, 4)} s, "
                    f"ratio {'-' if ratio is None else round(ratio, 3)}{flag}; hook cost (this SDK, median): {hooks}; "
                    f"{spread}; generated: {made or 'not recorded'}",
                    data={'this': pb, 'previous': pa, 'ratio': ratio})


def check_c18(args, res, reports, work, blender_info):
    """C18 (SDK patch 0014; D16, D17), per scene with a C18 record:

      settings_registered  both settings are Fuzion project settings
      exported_camera      the exported near, far and box are the expected
                           ones (corrected where the setting is on and the
                           project has Goo-node materials, stock otherwise),
                           next to the authored clip range and shift
      stock_export         stock Armory exports the stock (C18) values
      perspective_camera_unchanged  the scene's perspective camera exports
                           exactly as stock exports it
      export_notes         the correction, or the declined settings, logged
      runtime_camera_*     Iron used the exported values (probe records,
                           headless and Krom runs)
      get_camera_scale_*   the stock Get Camera Scale node's result at run
                           time: 2 x the box's right edge

    Coverage scenes (C18_COVERAGE_PHASES), per probe state: GLSL, Krom and
    Goo images against references drawn for the expected export ('krom')
    and for Blender's camera ('goo'), outside the pixels where nothing or a
    stock panel is drawn; those are checked apart (empty_*, stock_panel_*).
    Krom vs Goo is a pass/fail check where the expected export equals
    Blender's camera, and metrics only (the documented stock behaviour)
    where a setting is off. The shadow twins (C18_SHADOW_PHASES) must give
    the same images with D16 on and off."""
    fzs = reports.get('fuzion', {})
    phases = [p for p in fzs if (fzs[p] or {}).get('c18')]
    if not phases:
        return None
    out = {}
    for phase in phases:
        fz = fzs[phase]
        c = fz['c18']
        cam = c['camera']
        st = (reports.get('stock', {}).get(phase) or {})
        exported = c.get('exported') or {}
        got = exported.get(cam['data'])
        want = c['expected_fuzion']
        regs = {k: (v or {}).get('registered') for k, v in (c.get('settings') or {}).items()}
        panel = c.get('panel_registered')
        res.check(f'c18.{phase}.settings_registered', bool(regs) and all(regs.values()) and panel is not False,
                  f'{sorted(regs)} are registered project settings, and the Fuzion panel under Armory Project '
                  f'{"is registered" if panel else "was not recorded"} (patch 0014 register_ui)',
                  f'not registered: settings {regs}, panel {panel}')
        goo = c.get('goo_nodes', True)

        def fmt(v):
            return None if v is None else ([round(float(x), 6) for x in v] if hasattr(v, '__len__') else round(float(v), 6))
        desc = (f"authored clip {fmt(cam['clip'])}, lens shift {fmt(cam['shift'])}, scale {cam['ortho_scale']}; "
                f"settings D16 {'on' if c['clip'] else 'off'}, D17 {'on' if c['shift'] else 'off'}"
                f"{'' if goo else ', no Goo-node materials (stock export expected)'}: exported near "
                f"{fmt((got or {}).get('near_plane'))}, far {fmt((got or {}).get('far_plane'))}, box "
                f"{fmt((got or {}).get('ortho'))}; expected {fmt(want['near_plane'])}, {fmt(want['far_plane'])}, "
                f"{fmt(want['ortho'])}; stock Armory {fmt(cam['stock']['near_plane'])}, {fmt(cam['stock']['far_plane'])}, "
                f"{fmt(cam['stock']['ortho'])}")
        res.check(f'c18.{phase}.exported_camera',
                  got is not None and all(c18_close(got.get(k), want[k]) for k in ('near_plane', 'far_plane', 'ortho')),
                  desc, desc if got is not None else f'no exported camera {cam["data"]}: {exported}',
                  data={'exported': got, 'expected': want, 'stock': cam['stock'], 'authored_clip': cam['clip'],
                        'shift': cam['shift']})
        sexp = (st.get('c18') or {}).get('exported') or {}
        if st:
            sgot = sexp.get(cam['data'])
            res.check(f'c18.{phase}.stock_export',
                      sgot is not None and all(c18_close(sgot.get(k), cam['stock'][k])
                                               for k in ('near_plane', 'far_plane', 'ortho')),
                      f"stock Armory exports near {fmt((sgot or {}).get('near_plane'))}, far "
                      f"{fmt((sgot or {}).get('far_plane'))}, box {fmt((sgot or {}).get('ortho'))}: C18 as documented",
                      f'stock export {sgot} is not the expected stock value {cam["stock"]} (is --stock-sdk unpatched?)')
        pname = c.get('perspective_camera')
        if pname:
            pf, ps = exported.get(pname), sexp.get(pname)
            if not st or ps is None:
                res.add(f'c18.{phase}.perspective_camera_unchanged', 'skip', 'no stock export to compare with')
            else:
                res.check(f'c18.{phase}.perspective_camera_unchanged', pf == ps,
                          f'{pname}: {pf} in both exports', f'{pname}: Fuzion {pf}, stock {ps}')
        notes = c.get('notes') or []
        if not goo and (c['clip'] or c['shift']):
            ok = any('no Goo-node materials' in n for n in notes)
            what = 'the settings are on without Goo-node materials: the declined note'
        elif c['clip'] or c['shift']:
            ok = any(f'orthographic camera "{cam["data"]}"' in n for n in notes)
            what = 'the correction is logged'
        else:
            ok = not notes
            what = 'both settings off: no C18 note'
        res.check(f'c18.{phase}.export_notes', ok, f'{what}: {notes}', f'expected: {what}; got {notes}')
        if c.get('c20') is not None:
            check_c20_export(args, res, phase, fz, c)
        if phase in C18_COVERAGE_PHASES + C20_ALL_PHASES + C20_SHADOW_PHASES:
            # Scene condition (fuzion_baseline.C18_SCENES): the coverage scenes
            # use the Clear background so that C20 stays out of their images
            want_bg = 'World' if phase in C20_ALL_PHASES + C20_SHADOW_PHASES else 'Clear'
            res.check(f'c18.{phase}.background', c.get('background') == want_bg,
                      f"Armory background '{want_bg}'" + ('' if want_bg == 'World' else
                                                         ' (C20: the World background cannot fill an orthographic view)'),
                      f"Armory background {c.get('background')!r}, expected {want_bg!r}")
        # Export-only phases (identity_ortho_*) are never built or run, so they
        # have no run-time records to check (EXPORT_ONLY_PHASES)
        for source, label in (() if phase in EXPORT_ONLY_PHASES else (('headless', 'headless'), ('run', 'krom'))):
            recs = c18_runtime_records(fz, source)
            if not recs:
                if source == 'run' and args.run:
                    res.add(f'c18.{phase}.runtime_camera_{label}', 'fail', 'no probe state records from Krom')
                continue
            bad = []
            # C20 open views: a state that switches the camera to perspective
            # at run time (Set Camera Type; s2r camera_types) must show
            # exactly that type and those planes; every other state the export
            types = (fz.get('s2r') or {}).get('camera_types') or {}
            persp = [r.get('name') for r in recs if (types.get(r.get('name')) or {}).get('type') == 'perspective']
            for r in recs:
                rc = r.get('camera') or {}
                typ = types.get(r.get('name')) or {}
                if typ.get('type') == 'perspective':
                    ok = (rc.get('ortho') is None and c18_close(rc.get('near'), typ['near'])
                          and c18_close(rc.get('far'), typ['far']) and c18_close(rc.get('fov'), typ['fov']))
                else:
                    ok = (c18_close(rc.get('near'), want['near_plane']) and c18_close(rc.get('far'), want['far_plane'])
                          and c18_close(rc.get('ortho'), want['ortho']))
                if not ok:
                    bad.append(f"{r.get('name')}: near {rc.get('near')}, far {rc.get('far')}, box {rc.get('ortho')}"
                               + (f", fov {rc.get('fov')} (expected perspective {typ})" if typ else ''))
            ortho_recs = [r for r in recs if r.get('name') not in persp]
            res.check(f'c18.{phase}.runtime_camera_{label}', not bad and bool(ortho_recs),
                      f'{len(ortho_recs)} states: Iron used near {fmt(want["near_plane"])}, far {fmt(want["far_plane"])}, '
                      f'box {fmt(want["ortho"])}'
                      + (f'; {len(persp)} state(s) switched to perspective as set ({persp})' if persp else ''),
                      '; '.join(bad[:4]) or 'no orthographic state recorded')
            recs = ortho_recs
            if c.get('scale_property'):
                expect = c['expected_camera_scale']
                vals = [((r.get('camera') or {}).get('properties') or {}).get(c['scale_property']) for r in recs]
                ok = all(v is not None and c18_close(v, expect, 1e-4) for v in vals)
                res.check(f'c18.{phase}.get_camera_scale_{label}', ok,
                          f'Get Camera Scale returned {sorted({round(float(v), 4) for v in vals})} in {len(vals)} '
                          f'states; expected {round(expect, 4)} (scale {cam["ortho_scale"]}, shift '
                          f'{fmt(cam["shift"])}, D17 {"on" if c["shift"] else "off"})',
                          f'Get Camera Scale returned {vals}; expected {round(expect, 4)}')
    out['coverage'] = check_c18_coverage(args, res, reports, work, blender_info)
    out['shadows'] = check_c18_shadow_twins(args, res, reports, work)
    out['c20'] = check_c20(args, res, reports, work)
    out['c20_open'] = check_c20_open(args, res, reports, work, blender_info)
    out['c20_post'] = check_c20_post(args, res, reports, work)
    return out


def check_c18_coverage(args, res, reports, work, blender_info):
    try:
        import numpy as np
        import parity_lib
        import references
    except ImportError:
        res.add('parity.c18', 'skip', 'numpy not installed for the test runner')
        return None
    pdir = os.path.join(work, 'parity', 'c18')
    os.makedirs(pdir, exist_ok=True)
    found = {}
    for phase in [p for p in C18_COVERAGE_PHASES + C20_FILL_PHASES if p in reports.get('fuzion', {})]:
        fz = reports['fuzion'][phase] or {}
        s2r = fz.get('s2r') or {}
        c = fz.get('c18') or {}
        group = 'c20' if phase in C20_FILL_PHASES else 'c18'
        if not s2r.get('states') or not s2r.get('quads') or not fz.get('build_dir') or not c:
            res.add(f'parity.{group}.{phase}', 'skip', 'the build did not complete')
            continue
        # C20 setting on (SDK patch 0016): Krom and Goo draw the world colour
        # wherever no panel is, so those pixels are compared too; the GLSL
        # check draws the materials only (no world pass) and leaves them out
        fill = bool((c.get('c20') or {}).get('fill'))
        gdir = os.path.join(work, 'parity', group)
        os.makedirs(gdir, exist_ok=True)
        states = list(s2r['states'])
        w, h = s2r['camera']['resolution']
        cam = c['camera']
        # References and panel maps per camera model and state: 'krom' is the
        # export the Fuzion SDK should produce, 'goo' Blender's camera
        ref, mask = {'krom': {}, 'goo': {}}, {'krom': {}, 'goo': {}}
        for which in ('krom', 'goo'):
            for state in states:
                mask[which][state] = references.quad_masks(s2r, w, h, which, state)
                path = os.path.join(gdir, f'{phase}.{state}.analytic_{which}.png')
                parity_lib.write_png(path, references.lit_quads8(s2r, state, w, h, which))
                ref[which][state] = path
        excl = {k: {st: (mask[k][st]['stock'] if fill else mask[k][st]['empty'] | mask[k][st]['stock'])
                    for st in states} for k in mask}
        excl['both'] = {st: excl['krom'][st] | excl['goo'][st] for st in states}
        excl['glsl'] = {st: mask['krom'][st]['empty'] | mask['krom'][st]['stock'] for st in states}
        # Where Krom and Goo should differ: pixels compared in both whose panel differs
        differ_pct = {st: round(float((~excl['both'][st] & (mask['krom'][st]['which'] != mask['goo'][st]['which'])
                                       ).mean() * 100.0), 4) for st in states}
        info = found.setdefault(phase, {'krom_goo_predicted_difference_pct': differ_pct})
        # The scene must tell the expected export from the wrong ones: the other
        # planes, and (with a lens shift) the other box, change the panel seen
        exp = c['expected_fuzion']
        alts = {'other planes': dict(exp, near_plane=cam['stock' if c['clip'] else 'corrected']['near_plane'],
                                     far_plane=cam['stock' if c['clip'] else 'corrected']['far_plane'])}
        if any(abs(x) > 1e-9 for x in cam['shift']):
            alts['other box'] = dict(exp, ortho=cam['stock' if c['shift'] else 'corrected']['ortho'])
        detect = {name: {st: round(float((references.quad_masks(s2r, w, h, model, st)['which']
                                          != mask['krom'][st]['which']).mean() * 100.0), 4) for st in states}
                  for name, model in alts.items()}
        info['wrong_export_changes_pct'] = detect
        res.check(f'parity.{group}.{phase}.scene_detects_wrong_export',
                  all(max(v.values()) > C18_DETECT_MIN_PCT for v in detect.values()),
                  f'a wrong export changes the panel seen at {detect}% of pixels per state (must exceed '
                  f'{C18_DETECT_MIN_PCT}% in a state)',
                  f'a wrong export changes too few pixels: {detect} (must exceed {C18_DETECT_MIN_PCT}% in a state)',
                  data=detect)
        stock_quads = [q for q in s2r['quads'] if q.get('stock')]

        def rect_mask(which, state):
            pos, _n, _w = references.quad_geometry(dict(s2r, quads=[]), w, h, which, state)
            m = np.zeros((h, w), dtype=bool)
            for x0, x1, y0, y1 in stock_quads[0]['rects']:
                m |= (pos[..., 0] >= x0) & (pos[..., 0] < x1) & (pos[..., 1] >= y0) & (pos[..., 1] < y1)
            return m

        def judge(cid, pairs, which, note='', expect_fail=None):
            """Compares every state; `expect_fail`: states where the two
            images are predicted to differ (they must fail the comparison)."""
            metrics, wrong = {}, []
            for state, (r, t) in pairs.items():
                result = compare(r, t, os.path.join(gdir, f"{cid.split('.', 2)[-1]}.{state}"),
                                 exclude=excl[which][state])
                metrics[state] = result['metrics']
                should_fail = state in (expect_fail or ())
                if result['ok'] == should_fail:
                    wrong.append(f"{state}: {'passed, predicted to differ' if should_fail else '; '.join(result['reasons'])}")
            info[cid.rsplit('.', 1)[-1]] = metrics
            text = note + summarise(metrics).replace('pixels of stock-material objects left out',
                                                     'pixels left out (the stock panels)' if fill and which != 'glsl'
                                                     else 'pixels left out (nothing drawn, or the stock panel)')
            res.check(cid, not wrong, text, '; '.join(wrong) + ' | ' + text, data=metrics)

        def empties(cid, images, which, stock=True):
            bad, texts, data = [], [], {}
            for state, img in images.items():
                m = mask[which][state]
                colours = c18_panel_colours8(ref[which][state], m['which'], s2r['quads'])
                ok, text, d = c18_empty_check(img, m['empty'], m['empty'], colours)
                data[state] = d
                texts.append(f'{state}: {text}')
                if not ok:
                    bad.append(f'{state}: {text}')
                if stock and stock_quads and d.get('empty_colour') is not None:
                    ok2, text2 = c18_stock_panel_check(img, m['stock'], rect_mask(which, state), d['empty_colour'])
                    texts.append(f'{state}: {text2}')
                    if not ok2:
                        bad.append(f'{state}: {text2}')
            res.check(cid, not bad, ' | '.join(texts), ' | '.join(bad), data=data)

        world8 = np.rint(references.srgb_encode(np.array(s2r['world'])) * 255.0)
        edge_index = [i for i, q in enumerate(s2r['quads']) if q['name'] == C20_EDGE_PANEL]
        if fill:
            # Scene condition: with D16 on, the panel just inside Clip End is
            # drawn in some state (the World pass must not cover it)
            # drawn in some state (the World pass must not cover it). It is a
            # stock material, so in deferred projects the pass's depth test
            # meets it in the G-buffer (fuzion_baseline.C20_EDGE)
            seen = {st: int(np.isin(mask['krom'][st]['which'], edge_index).sum()) for st in states}
            stock_edge = bool(edge_index) and all(s2r['quads'][i].get('stock') for i in edge_index)
            if c['clip']:
                res.check(f'parity.c20.{phase}.far_panel_in_view', max(seen.values()) > 1000 and stock_edge,
                          f'the stock-material panel at 0.999 x Clip End is drawn in {seen} px per state',
                          f'the panel at 0.999 x Clip End is drawn in too few pixels ({seen}) or is not a stock '
                          f'material (stock: {stock_edge})', data=seen)

        def backgrounds(cid, images, which):
            """C20 setting in effect: the world colour exactly where nothing is drawn."""
            bad, texts, data = [], [], {}
            for state, img in images.items():
                ok, text, d = c20_background_check(img, mask[which][state], edge_index, world8)
                data[state] = d
                texts.append(f'{state}: {text}')
                if not ok:
                    bad.append(f'{state}: {text}')
            res.check(cid, not bad, ' | '.join(texts), ' | '.join(bad), data=data)

        # 1. Generated GLSL with the uploaded uniforms (the stock panel is not drawn there)
        pairs, problem = {}, None
        for state in states:
            img = os.path.join(gdir, f'{phase}.{state}.glsl.ppm')
            rc, text = run_lit_scene_check(args, fz, state, img)
            if rc != 0:
                problem = (rc, text)
                break
            pairs[state] = (ref['krom'][state], img)
        cid = f'parity.{group}.{phase}.glsl_vs_analytic'
        if problem is None:
            judge(cid, pairs, 'glsl', note='Armory-generated shaders, uniforms and camera from the compiled game: ')
            empties(f'parity.{group}.{phase}.empty_glsl', {s: t for s, (_r, t) in pairs.items()}, 'krom', stock=False)
        elif problem[0] in (None, 3):
            res.add(cid, 'skip', problem[1][-300:])
        else:
            res.add(cid, 'fail', problem[1][-500:])
        # 2. Krom captures
        caps = state_captures(fz)
        cid = f'parity.{group}.{phase}.krom_vs_analytic'
        if caps and set(caps) >= set(states):
            judge(cid, {s: (ref['krom'][s], caps[s]) for s in states}, 'krom',
                  note='Krom captures' + (', the world colour where nothing is drawn included: ' if fill else ': '))
            empties(f'parity.{group}.{phase}.empty_krom', {s: caps[s] for s in states}, 'krom')
            if fill:
                backgrounds(f'parity.c20.{phase}.background_krom', {s: caps[s] for s in states}, 'krom')
        elif args.run:
            res.add(cid, 'fail', f'Krom captured {sorted(caps)} of the states {states}')
        else:
            res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
        # 3. Goo Engine renders
        if not args.goo_render:
            res.add(f'parity.{group}.{phase}.krom_vs_goo', 'skip', 'no --goo-render requested')
            continue
        states_file = fz.get('states_file')
        ppm = goo_render(args, fz, work, blender_info, phase, extra=('--states', states_file)) \
            if states_file and os.path.isfile(states_file) else ('fail', 'no states file')
        if ppm is None:
            res.add(f'parity.{group}.{phase}.krom_vs_goo', 'skip', '--goo-render needs --blender pointing at Goo Engine')
            continue
        if not isinstance(ppm, str):
            res.add(f'parity.{group}.{phase}.goo_renders', 'fail', ppm[1])
            continue
        with open(ppm[:-len('.ppm')] + '.json', encoding='utf-8') as f:
            ginfo = json.load(f)
        done = {d['name']: d for d in ginfo.get('states') or []}
        bad = [f"{n}: {'; '.join(d['problems'])}" for n, d in done.items() if d.get('problems')]
        goo = {n: d['ppm'] for n, d in done.items() if os.path.isfile(d.get('ppm') or '') and not d.get('problems')}
        res.check(f'parity.{group}.{phase}.goo_renders', not bad and set(goo) >= set(states),
                  f'{len(goo)} states rendered by Goo Engine', f'rendered {sorted(goo)} of {states}; problems: {bad or "none"}')
        if set(goo) >= set(states):
            judge(f'parity.{group}.{phase}.goo_vs_analytic', {s: (ref['goo'][s], goo[s]) for s in states}, 'goo',
                  note="Goo Engine renders vs Blender's camera: ")
            empties(f'parity.{group}.{phase}.empty_goo', {s: goo[s] for s in states}, 'goo')
            if fill:
                backgrounds(f'parity.c20.{phase}.background_goo', {s: goo[s] for s in states}, 'goo')
        cid = f'parity.{group}.{phase}.krom_vs_goo'
        if caps and set(caps) >= set(states) and set(goo) >= set(states):
            # Where a setting is off Krom draws with stock Armory's planes or
            # centred box (C18, as documented): in states where that shows on
            # pixels both draw, Krom vs Goo must fail (the negative control)
            expect_fail = [st for st in states if differ_pct[st] > C18_DETECT_MIN_PCT]
            unclear = [st for st in states if 0.0 < differ_pct[st] <= C18_DETECT_MIN_PCT]
            if unclear:
                res.add(cid, 'fail', f'states {unclear}: Krom and Goo are predicted to differ at only '
                        f'{[differ_pct[s] for s in unclear]}% of the pixels both draw; the scene cannot tell')
            else:
                stock_parts = ([] if c['clip'] else ['clip planes']) + \
                    ([] if c['shift'] or not any(abs(x) > 1e-9 for x in cam['shift']) else ['centred box'])
                note = 'Krom vs Goo Engine: ' if not expect_fail else (
                    f"Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's "
                    f"{' and '.join(stock_parts)}; predicted to differ in {expect_fail} at {differ_pct}% of the "
                    f"pixels both draw, and must; the same in the other states): ")
                judge(cid, {s: (goo[s], caps[s]) for s in states}, 'both', note=note, expect_fail=expect_fail)
        elif args.run:
            res.add(cid, 'fail', f'Krom captures {sorted(caps)}, Goo renders {sorted(goo)}, states {states}')
        else:
            res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
    return found


# C20: the world-colour pixels of a capture may differ from the predicted sky
# dome at most at this % of the predicted ones (rasterisation of the dome's
# edges), and a pixel has the world colour within this many 8-bit levels
C20_MATCH_MAX_PCT = 1.0
C20_COLOUR_TOL = 4


def check_c20(args, res, reports, work):
    """C20 (stock Armory, not fixed in the Fuzion SDK): Armory's World
    background in an orthographic view. Per probe state of the orthoworld
    scenes (C20_PHASES: 'orthoclip' with the World background), Krom's
    pixels of the world colour must be the sky-dome pixels predicted from
    Iron's own dome mesh (references.sky_dome_visible), and in forward every
    other pixel where nothing is drawn must still hold the previous state's
    capture (under the World background the forward path clears depth only).
    A pass means the stock behaviour is as documented (M2_STATUS.md 13.3);
    the counts are in the record."""
    phases = [p for p in C20_PHASES if p in reports.get('fuzion', {})]
    if not phases:
        return None
    try:
        import numpy as np
        import parity_lib
        import references
    except ImportError:
        res.add('c20', 'skip', 'numpy not installed for the test runner')
        return None
    try:
        mesh = references.sky_dome_mesh(os.path.abspath(args.fuzion_sdk))
    except (OSError, ValueError) as e:
        res.add('c20.sky_dome_mesh', 'fail', f"Iron's sky dome mesh could not be read: {e}")
        return None
    pdir = os.path.join(work, 'parity', 'c20')
    os.makedirs(pdir, exist_ok=True)
    out = {}
    for phase in phases:
        fz = reports['fuzion'][phase] or {}
        s2r = fz.get('s2r') or {}
        cid = f'c20.{phase}.sky_dome_as_documented'
        if not s2r.get('states') or not s2r.get('quads') or not fz.get('build_dir'):
            res.add(cid, 'skip', 'the build did not complete')
            continue
        renderer = 'forward' if phase.endswith('_forward') else 'deferred'
        states = list(s2r['states'])
        caps = state_captures(fz)
        if not (caps and set(caps) >= set(states)):
            if args.run:
                res.add(cid, 'fail', f'Krom captured {sorted(caps)} of the states {states}')
            else:
                res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
            continue
        w, h = s2r['camera']['resolution']
        world8 = np.rint(references.srgb_encode(np.array(s2r['world'])) * 255.0)
        data, bad, texts, prev = {}, [], [], None
        for state in [s for s in caps if s in states]:  # the order Krom captured them in
            img = parity_lib.read_image(caps[state]).astype(np.int64)
            m = references.quad_masks(s2r, w, h, 'krom', state)
            dome = references.sky_dome_visible(s2r, mesh, renderer, w, h, 'krom', state)
            seen = np.abs(img - world8).max(axis=2) <= C20_COLOUR_TOL
            d = {'dome_px': int(dome.sum()), 'world_colour_px': int(seen.sum()),
                 'predicted_only_px': int((dome & ~seen).sum()), 'seen_only_px': int((seen & ~dome).sum()),
                 'dome_over_panels_px': int((dome & ~m['empty']).sum()),
                 'empty_px': int(m['empty'].sum())}
            limit = max(2.0, d['dome_px'] * C20_MATCH_MAX_PCT / 100.0)
            if d['predicted_only_px'] + d['seen_only_px'] > limit:
                bad.append(f"{state}: world colour at {d['world_colour_px']} px, dome predicted at {d['dome_px']}, "
                           f"{d['predicted_only_px']} predicted only and {d['seen_only_px']} seen only (limit "
                           f"{limit:.0f})")
            text = (f"{state}: dome {d['dome_px']} px ({d['dome_over_panels_px']} over panels), world colour "
                    f"{d['world_colour_px']} px")
            if renderer == 'forward' and prev is not None:
                rest = m['empty'] & ~dome
                kept = rest & (np.abs(img - prev).max(axis=2) <= 1)
                d['other_empty_px'], d['kept_previous_frame_px'] = int(rest.sum()), int(kept.sum())
                text += f", {d['kept_previous_frame_px']} of {d['other_empty_px']} other empty px hold the previous frame"
                if d['other_empty_px'] and d['kept_previous_frame_px'] < 0.99 * d['other_empty_px']:
                    bad.append(f"{state}: only {d['kept_previous_frame_px']} of {d['other_empty_px']} empty pixels "
                               f"outside the dome hold the previous state's frame")
            data[state] = d
            texts.append(text)
            # Capture | prediction (red: dome; grey: empty elsewhere)
            pred = np.zeros(img.shape, dtype=np.uint8)
            pred[m['empty']] = (40, 40, 40)
            pred[dome] = (255, 60, 60)
            gap = np.full((h, 8, 3), 255, dtype=np.uint8)
            parity_lib.write_png(os.path.join(pdir, f'{phase}.{state}.krom_vs_dome.png'),
                                 np.concatenate([img.astype(np.uint8), gap, pred], axis=1))
            prev = img
        note = ('stock C20: the World background drawn as Iron\'s sky dome covers only a ring of an orthographic '
                'view' + (' and the forward path never clears colour' if renderer == 'forward' else '') + ' | ')
        res.check(cid, not bad, note + '; '.join(texts), '; '.join(bad) + ' | ' + note + '; '.join(texts), data=data)
        out[phase] = data
    return out


C20_SETTING_NAME = 'fz_ortho_world_fill'
C20_NOTE = re.compile(r'\(C20[; ]')
# Where the C20 setting takes effect, a pixel where nothing is drawn has the
# world colour within this many 8-bit levels (C20_PROPOSAL.md 7.3: 1/255)
C20_FILL_TOL = 1
# A filled orthographic view of a world with no geometry is one colour: every
# pixel within this many levels of its median
C20_UNIFORM_TOL = 2
# The panel just inside Clip End (fuzion_baseline.C20_EDGE): never covered by
# the World pass
C20_EDGE_PANEL = 'C20_Edge'
# Open views (check_c20_open): a sky-dome pixel is judged only where its
# direction lies at least this far (in cells) from a cell edge of the
# environment image, and at least this % of the judged pixels must show the
# predicted cell
C20_ENV_MARGIN = 0.05
C20_DOME_MATCH_MIN_PCT = 99.0


def c20_env_fixture_problems(rec):
    """H7: (passed, text) for fuzion_baseline.c20_env_fixture_record. Every
    pixel of every cell of the image Krom loads decodes (as stb_image does)
    to the authored linear colour, and Blender read the project's file as
    the same colours; nothing else passes."""
    where = f"{rec.get('path')} ({'compiled copy' if rec.get('compiled_copy') else 'project file'})"
    if rec.get('error'):
        return False, f'{where}: {rec["error"]}'
    if not rec.get('cells_checked'):
        return False, f'{where}: no cell checked'
    bad = []
    if rec.get('krom_mismatch'):
        bad.append(f"{len(rec['krom_mismatch'])} cells differ from the authored linear colour as Krom decodes "
                   f"them, e.g. {rec['krom_mismatch'][0]}")
    if rec.get('blender_mismatch'):
        bad.append(f"{len(rec['blender_mismatch'])} cells differ as Blender read them, e.g. "
                   f"{rec['blender_mismatch'][0]}")
    if bad:
        return False, f'{where}: ' + '; '.join(bad)
    return True, (f"{where}: all {rec['cells_checked']} cells hold the authored linear colours exactly, "
                  f"as Krom (stb_image) decodes them and as Blender read them")


def check_c20_export(args, res, phase, fz, c):
    """C20 (SDK patch 0016; D19, D20), per scene with a C20 record:

      c20.<phase>.setting_registered  the setting is a Fuzion project setting
      c20.<phase>.camera_flag         'fz_ortho_world' on the orthographic
                                      scene camera exactly where the setting
                                      takes effect (on, Goo-node materials,
                                      World background); never on the
                                      scene's perspective camera
      c20.<phase>.world_pass          the '<world>_fz_ortho' context (in the
                                      world's shader data and shader_datas),
                                      its vertex shader and the khafile
                                      define, all exactly there
      c20.<phase>.export_notes        the pass logged, or the declined note
                                      (setting on, no Goo-node materials)
      c20.<phase>.env_fixture         environment-image scenes: the image
                                      holds the authored linear cells (H7)
      c20.<phase>.runtime_flag_*      the probe read the flag Iron loaded"""
    c20 = c['c20']
    on = bool(c20.get('expected_flag'))
    setting = bool(c20.get('fill'))
    goo = c.get('goo_nodes', True)
    cam = c['camera']['data']
    reg = (c20.get('setting') or {}).get(C20_SETTING_NAME) or {}
    res.check(f'c20.{phase}.setting_registered', reg.get('registered') is True,
              f"'{C20_SETTING_NAME}' is a registered project setting, set {reg.get('value')}",
              f'not registered (is patch 0016\'s extension installed?): {reg}')
    exported = c.get('exported') or {}
    flags = {n: v.get('fz_ortho_world') for n, v in exported.items() if 'fz_ortho_world' in v}
    want = {cam: True} if on else {}
    res.check(f'c20.{phase}.camera_flag', flags == want,
              f"camera flags {flags or 'none'}" + (f' (the orthographic scene camera {cam})' if on else
                                                  ' (the setting does not take effect here)'),
              f'camera flags {flags}, expected {want}', data={'flags': flags, 'expected': want})
    ex = c.get('c20_export') or {}
    world = ex.get('world_ref')
    ctx = [n for n in ex.get('contexts') or [] if str(n).endswith(C20_CONTEXT_SUFFIX)]
    sd = sorted(n for v in (ex.get('shader_datas_contexts') or {}).values() for n in v
                if str(n).endswith(C20_CONTEXT_SUFFIX))
    oc = ex.get('ortho_context') or {}
    vtext = ex.get('vertex_shader_text') or ''
    if on:
        problems = []
        if ctx != [f'World_{world}{C20_CONTEXT_SUFFIX}'] or sd != ctx:
            problems.append(f'contexts {ctx}, in shader_datas {sd}')
        expect = {'fragment_shader': f'World_{world}.frag', 'vertex_shader': f'World_{world}{C20_CONTEXT_SUFFIX}.vert',
                  'depth_write': False, 'compare_mode': 'less_equal', 'cull_mode': 'none',
                  'vertex_elements': [{'name': 'pos', 'data': 'float2'}]}
        for k, v in expect.items():
            if oc.get(k) != v:
                problems.append(f'{k} {oc.get(k)!r}, expected {v!r}')
        if '_cameraLook' not in (oc.get('constants') or []) or '_skydomeMatrix' in (oc.get('constants') or []):
            problems.append(f"constants {oc.get('constants')}")
        if 'normal = -cameraLook;' not in vtext or 'gl_Position = vec4(pos, 1.0, 1.0);' not in vtext:
            problems.append('vertex shader text: ' + vtext.replace('\n', ' ')[:200])
        if not ex.get('khafile_define'):
            problems.append(f"khafile define missing (khafile found: {ex.get('khafile_found')})")
        res.check(f'c20.{phase}.world_pass', not problems,
                  f"context {ctx[0] if ctx else None}: fragment shader {oc.get('fragment_shader')}, full-screen "
                  f"triangle, depth test {oc.get('compare_mode')}, no depth write, no culling, constants "
                  f"{oc.get('constants')}; vertex shader {ex.get('vertex_shaders')}; khafile define",
                  '; '.join(problems), data=ex)
    else:
        found = ctx or sd or ex.get('vertex_shaders') or ex.get('khafile_define')
        res.check(f'c20.{phase}.world_pass', not found,
                  'no World pass context, vertex shader or define: the world exported as stock Armory exports it',
                  f"World pass exported where the setting does not take effect: contexts {ctx}, shader_datas "
                  f"{sd}, vertex shaders {ex.get('vertex_shaders')}, define {ex.get('khafile_define')}", data=ex)
    notes = ex.get('notes') or []
    if on:
        ok, what = any(f'orthographic camera "{cam}"' in n for n in notes), 'the World pass is logged'
    elif setting and not goo:
        ok, what = any('C20 setting applies only' in n for n in notes) and len(notes) == 1, 'the declined note'
    else:
        ok, what = not notes, 'the setting off: no C20 note'
    res.check(f'c20.{phase}.export_notes', ok, f'{what}: {notes}', f'expected: {what}; got {notes}')
    if 'env_fixture' in ex:
        good, text = c20_env_fixture_problems(ex['env_fixture'])
        res.check(f'c20.{phase}.env_fixture', good, text, text, data=ex['env_fixture'])
    for source, label in (() if phase in EXPORT_ONLY_PHASES else (('headless', 'headless'), ('run', 'krom'))):
        recs = c18_runtime_records(fz, source)
        if not recs:
            if source == 'run' and args.run:
                res.add(f'c20.{phase}.runtime_flag_{label}', 'fail', 'no probe state records from Krom')
            continue
        vals = {r.get('name'): (r.get('camera') or {}).get('fz_ortho_world') for r in recs}
        res.check(f'c20.{phase}.runtime_flag_{label}', all(v is on for v in vals.values()),
                  f'{len(vals)} states: the active camera {"carries" if on else "does not carry"} fz_ortho_world',
                  f'flag per state {vals}, expected {on}')


def c20_background_check(img_path, m, edge_index, world8):
    """(ok, text, data) for an image of a C20 scene with the setting in
    effect: every pixel where nothing is drawn has the world colour
    (C20_FILL_TOL), no drawn pixel has it, and the panel just inside the far
    plane is drawn (never the world colour). C18_EMPTY_MAX_PCT of each set
    may miss (edges of panels, the camera turned about its axis)."""
    import numpy as np
    import parity_lib
    img = parity_lib.read_image(img_path).astype(np.int64)
    off = np.abs(img - world8).max(axis=2)
    world = off <= C20_FILL_TOL
    empty = m['empty']
    edge = np.isin(m['which'], edge_index)

    def pct(mask):
        return round(float(mask.mean() * 100.0), 4) if mask.size else 0.0
    d = {'empty_px': int(empty.sum()), 'empty_not_world_pct': pct(~world[empty]),
         'empty_max_level_diff': int(off[empty].max()) if empty.any() else None,
         'drawn_px': int((~empty).sum()), 'drawn_world_pct': pct(world[~empty]),
         'edge_px': int(edge.sum()), 'edge_world_pct': pct(world[edge])}
    bad = []
    if d['empty_not_world_pct'] > C18_EMPTY_MAX_PCT:
        bad.append(f"{d['empty_not_world_pct']}% of the pixels where nothing is drawn are not the world colour "
                   f"{world8.astype(int).tolist()} (largest difference {d['empty_max_level_diff']} levels)")
    if d['drawn_world_pct'] > C18_EMPTY_MAX_PCT:
        bad.append(f"{d['drawn_world_pct']}% of the drawn pixels have the world colour (the World pass covers geometry)")
    if d['edge_px'] and d['edge_world_pct'] > C18_EMPTY_MAX_PCT:
        bad.append(f"{d['edge_world_pct']}% of the panel at 0.999 x Clip End shows the world colour")
    text = (f"{d['empty_px']} px where nothing is drawn: {d['empty_not_world_pct']}% not the world colour "
            f"{world8.astype(int).tolist()} (+-{C20_FILL_TOL}; largest difference {d['empty_max_level_diff']}); "
            f"{d['drawn_world_pct']}% of {d['drawn_px']} drawn px have it; panel at 0.999 x Clip End "
            f"{d['edge_px']} px, {d['edge_world_pct']}% world colour (limits {C18_EMPTY_MAX_PCT}%)")
    return not bad, text if not bad else '; '.join(bad) + ' | ' + text, d


# Post-processing (check_c20_post, the 'orthofillpost' scenes): a pixel of the
# vignetted capture may differ from orthofill's capture with the vignette
# applied by C20_POST_TOL 8-bit levels (decoding, multiplying and encoding an
# 8-bit capture again rounds by up to 1 level; the scene buffer is half
# float), on at most C20_POST_MAX_PCT of the pixels compared. The vignette must
# change at least C20_POST_CHANGED_MIN_PCT of the background's pixels by more
# than that, so the scene shows the effect on the World pass.
C20_POST_TOL = 2
C20_POST_MAX_PCT = 0.1
C20_POST_CHANGED_MIN_PCT = 25.0


def c20_vignette(w, h, strength):
    """Armory's vignette factor per pixel (compositor_pass.frag.glsl,
    vignette(), with texCoord at pixel centres). It is symmetric in x and y,
    so the row order of a capture (Direct3D or OpenGL) does not matter."""
    import numpy as np
    xx, yy = np.meshgrid((np.arange(w) + 0.5) / w, (np.arange(h) + 0.5) / h)
    return (1.0 - strength) + strength * np.power(16.0 * xx * yy * (1.0 - xx) * (1.0 - yy), 0.2)


def c20_post_compare(base_path, post_path, strength, world8):
    """(ok, text, data): a capture with Armory's vignette against the capture
    of the same scene without it, with the vignette applied: decoded to
    linear, multiplied, clipped and encoded as the Standard output transform
    does (the compositor applies the vignette before it). Pixels saturated
    in the base capture are left out. The background (the base's
    world-colour pixels) is reported on its own, and the base capture as it
    is must fail the same comparison (the effect shows)."""
    import numpy as np
    import parity_lib
    import references
    base = parity_lib.read_image(base_path)
    post = parity_lib.read_image(post_path)
    if base.shape != post.shape:
        return False, f'image sizes differ: {base.shape} and {post.shape}', {}
    h, w = base.shape[:2]
    v = c20_vignette(w, h, strength)[..., None]
    expect = np.rint(references.srgb_encode(parity_lib.srgb_to_linear(base) * v) * 255.0).astype(np.int64)
    got = post.astype(np.int64)
    keep = ~(base >= 255).any(axis=2)
    off = np.abs(got - expect).max(axis=2)
    raw = np.abs(got - base.astype(np.int64)).max(axis=2)
    bg = (np.abs(base.astype(np.int64) - np.asarray(world8, dtype=np.int64)).max(axis=2) <= C20_FILL_TOL) & keep

    def pct(m, sel):
        return round(float(m[sel].mean() * 100.0), 4) if sel.any() else 0.0
    d = {'compared_px': int(keep.sum()), 'over_pct': pct(off > C20_POST_TOL, keep),
         'max_level_diff': int(off[keep].max()) if keep.any() else None,
         'background_px': int(bg.sum()), 'background_over_pct': pct(off > C20_POST_TOL, bg),
         'background_changed_pct': pct(raw > C20_POST_TOL, bg),
         'unvignetted_over_pct': pct(raw > C20_POST_TOL, keep),
         'vignette_range': [round(float(v.min()), 4), round(float(v.max()), 4)]}
    bad = []
    if d['over_pct'] > C20_POST_MAX_PCT:
        bad.append(f"{d['over_pct']}% of the pixels differ from the vignetted base by more than {C20_POST_TOL} "
                   f"levels (largest {d['max_level_diff']})")
    if d['background_px'] < 1000:
        bad.append(f"only {d['background_px']} background pixels in the base capture")
    elif d['background_over_pct'] > C20_POST_MAX_PCT:
        bad.append(f"{d['background_over_pct']}% of the background pixels are not the vignetted world colour")
    if d['background_changed_pct'] < C20_POST_CHANGED_MIN_PCT:
        bad.append(f"the vignette changes only {d['background_changed_pct']}% of the background pixels (must reach "
                   f"{C20_POST_CHANGED_MIN_PCT}%): the effect does not show on the World pass")
    if d['unvignetted_over_pct'] <= C20_POST_MAX_PCT:
        bad.append('the base capture without the vignette passes too: the comparison cannot tell')
    text = (f"{d['compared_px']} px against the vignetted base (factor {d['vignette_range'][0]}-"
            f"{d['vignette_range'][1]}): {d['over_pct']}% over {C20_POST_TOL} levels (largest "
            f"{d['max_level_diff']}); background {d['background_px']} px, {d['background_over_pct']}% over, "
            f"{d['background_changed_pct']}% changed by the vignette; without the vignette "
            f"{d['unvignetted_over_pct']}% over (must fail); limit {C20_POST_MAX_PCT}%")
    return not bad, text if not bad else '; '.join(bad) + ' | ' + text, d


def check_c20_post(args, res, reports, work):
    """Post-processing with the C20 World pass (SDK patch 0016; the
    'orthofillpost' scenes, C20_POST_PHASES): 'orthofill' with Armory's
    Vignette in the compositor.

      c20.<phase>.vignette_exported     the compositor flags: _CVignette at the
                                        set strength, and the Standard output
      parity.c20.<phase>.vignette_krom  each state's Krom capture equals the
                                        same state of lit_s2r_orthofill_<r>
                                        with the vignette applied, the World
                                        pass's pixels included"""
    fzs = reports.get('fuzion', {})
    phases = [p for p in C20_POST_PHASES if p in fzs]
    if not phases:
        return None
    try:
        import numpy as np
        import references
    except ImportError:
        res.add('parity.c20.post', 'skip', 'numpy not installed for the test runner')
        return None
    out = {}
    for phase in phases:
        fz = fzs[phase] or {}
        c = fz.get('c18') or {}
        post = (c.get('c20') or {}).get('post') or {}
        comp = (c.get('c20_export') or {}).get('compositor') or {}
        strength = comp.get('vignette_strength')
        want = round(float(post.get('strength') or 0.0), 2)
        ok = (post.get('effect') == 'vignette' and comp.get('vignette_define') is True
              and comp.get('tone_standard') is True and strength is not None and abs(strength - want) < 1e-9)
        res.check(f'c20.{phase}.vignette_exported', ok,
                  f'compositor: _CVignette, strength {strength}, Standard output (render path {post})',
                  f'compositor flags {comp}, scene {post}', data={'compositor': comp, 'scene': post})
        base_phase = phase.replace('_orthofillpost_', '_orthofill_')
        base = fzs.get(base_phase) or {}
        s2r = fz.get('s2r') or {}
        states = list(s2r.get('states') or [])
        caps, bcaps = state_captures(fz), state_captures(base)
        cid = f'parity.c20.{phase}.vignette_krom'
        if not states or not set(states) <= set(caps) or not set(states) <= set(bcaps) or strength is None:
            if args.run:
                res.add(cid, 'fail', f'Krom captured {sorted(caps)} here and {sorted(bcaps)} in {base_phase}; '
                        f'states {states}; vignette strength {strength}')
            else:
                res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
            continue
        world8 = np.rint(references.srgb_encode(np.array(s2r['world'])) * 255.0)
        bad, texts, data = [], [], {}
        for state in states:
            good, text, d = c20_post_compare(bcaps[state], caps[state], strength, world8)
            data[state] = d
            texts.append(f'{state}: {text}')
            if not good:
                bad.append(f'{state}: {text}')
        out[phase] = data
        res.check(cid, not bad, f'against {base_phase}: ' + ' | '.join(texts), ' | '.join(bad), data=data)
    return out


def c20_open_camera(s2r, c, state):
    """The camera of an open-view state, for references.sky_dome_rays: the
    exported orthographic box and planes, or the perspective type a state
    sets (field of view, far) as Set Camera Type does."""
    loc = (s2r.get('camera_states') or {}).get(state) or c['camera']['location']
    axes = (s2r.get('camera_axes') or {}).get(state) or {}
    typ = (s2r.get('camera_types') or {}).get(state)
    cam = {'location': loc, 'right': axes['right'], 'up': axes['up'], 'forward': axes['forward']}
    if typ and typ.get('type') == 'perspective':
        cam.update(fov=typ['fov'], near=typ['near'], far=typ['far'])
    else:
        exp = c['expected_fuzion']
        cam.update(box=list(exp['ortho']), near=exp['near_plane'], far=exp['far_plane'])
    return cam


def check_c20_open(args, res, reports, work, blender_info):
    """C20 open views (C20_OPEN_PHASES): an orthographic camera with nothing
    in view, moved, turned and switched to perspective at run time. Per
    state of the Krom captures:

      orthographic, the setting in effect (orthosky, orthoenv): one colour
        (C20_UNIFORM_TOL); moving the camera keeps it, turning it changes
        it; with the environment image it is the cell along the camera's
        forward axis (C20_FILL_TOL), with the sky Krom's own sky colour,
        which the perspective state shows at the centre of the view
      perspective (every scene): stock Armory's sky dome, as predicted from
        Iron's dome mesh (references.sky_dome_rays; environment image: the
        predicted cell per pixel), the same with the setting on and off
      the setting off (orthoenvoff): C20 as documented, the dome predicted
        per pixel, and none of it in the authored view

    Goo: Krom vs Goo is a pass/fail check for the orthographic states of
    orthoenv; elsewhere (Armory's own sky model, the dome's facets, C20 with
    the setting off) metrics only."""
    phases = [p for p in C20_OPEN_PHASES if p in reports.get('fuzion', {})]
    if not phases:
        return None
    try:
        import numpy as np
        import parity_lib
        import references
    except ImportError:
        res.add('c20.open', 'skip', 'numpy not installed for the test runner')
        return None
    try:
        mesh = references.sky_dome_mesh_normals(os.path.abspath(args.fuzion_sdk))
    except (OSError, ValueError) as e:
        res.add('c20.sky_dome_mesh', 'fail', f"Iron's sky dome mesh could not be read: {e}")
        return None
    pdir = os.path.join(work, 'parity', 'c20')
    os.makedirs(pdir, exist_ok=True)
    out, persp_images = {}, {}
    for phase in phases:
        fz = reports['fuzion'][phase] or {}
        s2r = fz.get('s2r') or {}
        c = fz.get('c18') or {}
        c20 = c.get('c20') or {}
        cid = f'c20.{phase}.open_view'
        if not s2r.get('states') or not c20 or not fz.get('build_dir'):
            res.add(cid, 'skip', 'the build did not complete')
            continue
        states = list(s2r['states'])
        caps = state_captures(fz)
        if not (caps and set(caps) >= set(states)):
            if args.run:
                res.add(cid, 'fail', f'Krom captured {sorted(caps)} of the states {states}')
            else:
                res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
            continue
        w, h = s2r['camera']['resolution']
        winfo = s2r.get('world_info') or {}
        env = winfo.get('kind') == 'env'
        fill = bool(c20.get('expected_flag'))
        imgs = {st: parity_lib.read_image(caps[st]).astype(np.int64) for st in states}
        cams = {st: c20_open_camera(s2r, c, st) for st in states}
        ortho = [st for st in states if 'box' in cams[st]]
        data, bad, texts = {}, [], []

        def cell8(i, j):
            col = np.array(winfo['cell_colours'][f'{i},{j}']) * winfo.get('strength', 1.0)
            return np.rint(references.srgb_encode(col) * 255.0)

        def dome_check(state, label):
            """The capture against the stock dome predicted per pixel."""
            depth, direction = references.sky_dome_rays(mesh, cams[state], w, h)
            cam = cams[state]
            drawn = np.isfinite(depth) & (depth >= cam['near']) & (depth <= cam['far'])
            d = {'dome_px': int(drawn.sum())}
            if env:
                col, row, margin = references.env_cells(direction, winfo['cells'])
                judged = drawn & (margin >= C20_ENV_MARGIN)
                table = np.stack([np.stack([cell8(i, j) for j in range(winfo['cells'][1])])
                                  for i in range(winfo['cells'][0])])
                want = table[col, row]
                ok = np.abs(imgs[state] - want).max(axis=2) <= C20_COLOUR_TOL
                d.update(judged_px=int(judged.sum()), match_pct=round(float(ok[judged].mean() * 100.0), 4)
                         if judged.any() else None, cells_seen=int(len({(int(a), int(b)) for a, b in
                                                                       zip(col[judged], row[judged])})))
                # nothing to judge where the dome lies outside the clip range
                # (C20 itself); a perspective view must see it
                good = (d['match_pct'] is None or d['match_pct'] >= C20_DOME_MATCH_MIN_PCT) and \
                    (judged.any() or 'box' in cam)
                text = (f"{label}: stock sky dome at {d['dome_px']} px, {d['cells_seen']} cells; {d['match_pct']}% "
                        f"of {d['judged_px']} judged px show the predicted cell (limit {C20_DOME_MATCH_MIN_PCT}%)")
                pred = np.where(drawn[..., None], want, 0).astype(np.uint8)
            else:
                good, text, pred = d['dome_px'] > 0 or 'box' in cam, f"{label}: stock sky dome at {d['dome_px']} px", None
            if pred is not None:
                gap = np.full((h, 8, 3), 255, dtype=np.uint8)
                parity_lib.write_png(os.path.join(pdir, f'{phase}.{state}.krom_vs_dome.png'),
                                     np.concatenate([imgs[state].astype(np.uint8), gap, pred], axis=1))
            return good, text, d, drawn

        for st in states:
            img = imgs[st]
            med = np.median(img.reshape(-1, 3), axis=0)
            spread = int(np.abs(img - med).max())
            data[st] = {'median': med.astype(int).tolist(), 'spread': spread}
            if st in ortho and fill:
                if spread > C20_UNIFORM_TOL:
                    bad.append(f'{st}: not one colour (pixels up to {spread} levels from the median '
                               f'{med.astype(int).tolist()}; limit {C20_UNIFORM_TOL})')
                text = f'{st}: one colour {med.astype(int).tolist()} (spread {spread})'
                if env:
                    i, j, margin = (int(x) if k < 2 else float(x) for k, x in
                                    enumerate(references.env_cells(np.array(cams[st]['forward']), winfo['cells'])))
                    want = cell8(i, j)
                    diff = int(np.abs(med - want).max())
                    data[st].update(cell=[i, j], cell_margin=round(margin, 4), expected=want.astype(int).tolist())
                    text += f', cell ({i}, {j}) along the forward axis {want.astype(int).tolist()} (+-{C20_FILL_TOL})'
                    if margin < 0.25:
                        bad.append(f'{st}: the forward axis lies {margin:.3f} cells from a cell edge (scene condition)')
                    if diff > C20_FILL_TOL:
                        bad.append(f'{st}: colour {med.astype(int).tolist()}, the cell along the forward axis is '
                                   f'{want.astype(int).tolist()} ({diff} levels)')
                texts.append(text)
            else:
                good, text, d, drawn = dome_check(st, st)
                data[st].update(d)
                texts.append(text)
                if not good:
                    bad.append(text)
                if st in ortho and not fill:  # C20 as documented
                    if 'authored' == st and d['dome_px']:
                        bad.append(f'authored: the stock dome was predicted visible ({d["dome_px"]} px); the scene '
                                   'must show C20 (none of it)')
                    if env and not d['dome_px']:
                        auth = cams['authored']
                        i, j, _m = references.env_cells(np.array(auth['forward']), winfo['cells'])
                        fillc = cell8(int(i), int(j))
                        n = int((np.abs(img - fillc).max(axis=2) <= C20_COLOUR_TOL).sum())
                        data[st]['fill_colour_px'] = n
                        texts.append(f'{st}: {n} px have the colour the World pass would draw')
                        if n > 0.01 * w * h:
                            bad.append(f'{st}: {n} px have the World pass colour with the setting off')
            if st not in ortho:
                persp_images.setdefault(phase.replace('orthoenvoff', 'orthoenv'), {})[phase] = caps[st]
        if fill and len(ortho) >= 2:
            a, b = 'authored', 'camera_moved'
            if a in ortho and b in ortho and int(np.abs(np.array(data[a]['median']) - data[b]['median']).max()) > 1:
                bad.append(f'moving the camera changed the background: {data[a]["median"]} -> {data[b]["median"]}')
            t = 'camera_turned'
            if t in ortho and int(np.abs(np.array(data[a]['median']) - data[t]['median']).max()) <= C20_COLOUR_TOL:
                bad.append(f'turning the camera did not change the background ({data[a]["median"]}): the scene '
                           'cannot tell the forward axis')
            persp = [st for st in states if st not in ortho]
            if not env and persp and t in ortho:
                cy, cx = h // 2, w // 2
                centre = np.median(imgs[persp[0]][cy - 1:cy + 2, cx - 1:cx + 2].reshape(-1, 3), axis=0)
                diff = int(np.abs(centre - data[t]['median']).max())
                data[persp[0]]['centre'] = centre.astype(int).tolist()
                texts.append(f'{persp[0]}: centre {centre.astype(int).tolist()} vs the turned orthographic view '
                             f'{data[t]["median"]} ({diff} levels; limit {C20_COLOUR_TOL})')
                if diff > C20_COLOUR_TOL:
                    bad.append(f'the sky along the forward axis: perspective centre {centre.astype(int).tolist()}, '
                               f'orthographic fill {data[t]["median"]} ({diff} levels)')
        note = ('the World pass: one colour along the forward axis; perspective: the stock dome | ' if fill else
                'the setting off: stock C20 as documented | ')
        res.check(cid, not bad, note + '; '.join(texts), '; '.join(bad) + ' | ' + note + '; '.join(texts), data=data)
        out[phase] = data
        # Goo Engine renders the same states
        if not args.goo_render:
            res.add(f'parity.c20.{phase}.krom_vs_goo', 'skip', 'no --goo-render requested')
            continue
        states_file = fz.get('states_file')
        ppm = goo_render(args, fz, work, blender_info, phase, extra=('--states', states_file)) \
            if states_file and os.path.isfile(states_file) else ('fail', 'no states file')
        if ppm is None:
            res.add(f'parity.c20.{phase}.krom_vs_goo', 'skip', '--goo-render needs --blender pointing at Goo Engine')
            continue
        if not isinstance(ppm, str):
            res.add(f'parity.c20.{phase}.goo_renders', 'fail', ppm[1])
            continue
        with open(ppm[:-len('.ppm')] + '.json', encoding='utf-8') as f:
            ginfo = json.load(f)
        done = {d['name']: d for d in ginfo.get('states') or []}
        gbad = [f"{n}: {'; '.join(d['problems'])}" for n, d in done.items() if d.get('problems')]
        goo = {n: d['ppm'] for n, d in done.items() if os.path.isfile(d.get('ppm') or '') and not d.get('problems')}
        res.check(f'parity.c20.{phase}.goo_renders', not gbad and set(goo) >= set(states),
                  f'{len(goo)} states rendered by Goo Engine', f'rendered {sorted(goo)} of {states}; problems: {gbad or "none"}')
        if not set(goo) >= set(states):
            continue
        hard = [st for st in ortho if env and fill]
        metrics, wrong = {}, []
        for st in states:
            result = compare(goo[st], caps[st], os.path.join(pdir, f'{phase}.krom_vs_goo.{st}'))
            metrics[st] = result['metrics']
            if st in hard and not result['ok']:
                wrong.append(f"{st}: {'; '.join(result['reasons'])}")
        text = summarise(metrics)
        if hard:
            res.check(f'parity.c20.{phase}.krom_vs_goo', not wrong,
                      f'orthographic states {hard} (pass/fail), the others for information: ' + text,
                      '; '.join(wrong) + ' | ' + text, data=metrics)
        else:
            why = ('Armory\'s own sky model' if not env else 'the setting off: C20 as documented' if not fill
                   else 'the stock dome\'s facets in perspective')
            res.add(f'parity.c20.{phase}.krom_vs_goo', 'info', f'for information ({why}): ' + text, data=metrics)
    # The perspective state draws the stock dome whatever the setting
    for key, pair in persp_images.items():
        if len(pair) != 2:
            continue
        (pa, a), (pb, b) = sorted(pair.items())
        ia, ib = parity_lib.read_image(a).astype(np.int64), parity_lib.read_image(b).astype(np.int64)
        diff = np.abs(ia - ib).max(axis=2)
        pct = round(float((diff > 1).mean() * 100.0), 4)
        res.check(f'c20.{key}.perspective_same_on_and_off', pct <= 0.1,
                  f'{pa} and {pb}, camera switched to perspective: {pct}% of pixels differ by more than 1 level '
                  '(limit 0.1%): the setting leaves perspective cameras to the stock dome',
                  f'{pct}% of pixels differ by more than 1 level between {pa} and {pb} (limit 0.1%)')
    return out


def check_c18_shadow_twins(args, res, reports, work):
    """Shadowed sphere scenes that must give the same images as a twin:
    'orthoshadow' with D16 on and 'orthoshadowoff' with it off (every object is
    inside both clip ranges and Armory fits shadows to the light's own clip
    range); 'orthofillshadow' (the C20 setting on, SDK patch 0016) and
    'orthoshadow' (the setting off): the ground covers the view, so the World
    pass must change no pixel, and in deferred the lit-node materials drawn
    after it (fz_forward) must keep their shadows. Exact pass marks."""
    out = {}
    fzs = reports.get('fuzion', {})
    twins = (('orthoshadow', 'orthoshadowoff', 'c18', 'D16 on vs off'),
             ('orthofillshadow', 'orthoshadow', 'c20', 'C20 World pass on vs off'))
    for name, twin, group, what in twins:
        pdir = os.path.join(work, 'parity', group)
        for r in ('forward', 'deferred'):
            on, off = fzs.get(f'lit_s2r_{name}_{r}'), fzs.get(f'lit_s2r_{twin}_{r}')
            if not on or not off:
                continue
            os.makedirs(pdir, exist_ok=True)
            for source, label in (('glsl', 'glsl'), ('run', 'krom')):
                if source == 'glsl':
                    pr = os.path.join(work, 'parity', 's2r')
                    a = {st: os.path.join(pr, f'lit_s2r_{name}_{r}.{st}.glsl.ppm')
                         for st in (on.get('s2r') or {}).get('states') or {}}
                    b = {st: os.path.join(pr, f'lit_s2r_{twin}_{r}.{st}.glsl.ppm') for st in a}
                    a = {k: v for k, v in a.items() if os.path.isfile(v) and os.path.isfile(b[k])}
                else:
                    ca, cb = state_captures(on), state_captures(off)
                    a = {k: v for k, v in ca.items() if k in cb}
                    b = cb
                cid = f'{group}.lit_s2r_{name}_{r}.same_as_setting_off_{label}'
                if not a:
                    if source == 'run' and args.run:
                        res.add(cid, 'fail', 'no Krom captures of both scenes')
                    else:
                        res.add(cid, 'skip', 'no images of both scenes' + ('' if source == 'run' else
                                                                           ' (GLSL check did not run)'))
                    continue
                metrics, failed = {}, []
                for st, img in a.items():
                    result = compare(b[st], img, os.path.join(pdir, f'{name}_{r}.on_vs_off_{label}.{st}'))
                    metrics[st] = result['metrics']
                    if not result['ok']:
                        failed.append(f"{st}: {'; '.join(result['reasons'])}")
                out[f'{name}_{r}_{label}'] = metrics
                text = f'{what} ({label}, against lit_s2r_{twin}_{r}): ' + summarise(metrics)
                res.check(cid, not failed, text, '; '.join(failed) + ' | ' + text, data=metrics)
    return out


def known_stock_defect(side, phase, rep, step_name, source='run', detail=None):
    """The documented stock defect a failed stock runtime step shows, or None.

    C10: the stock game crashed loading JSON scene data (every step of that
    run fails with it). C12: the physics check fails because the stock export
    put PhysBox at the last baked frame's height (only when the same report's
    transform check found that, and only when the check ran: a check the run
    never reached is not explained by C12)."""
    if side != 'stock':
        return None
    run = (rep or {}).get(source) or {}
    errors = run.get('script_errors') or ''
    if phase in JSON_RUNTIME_PHASES and (run.get('c10_signature') or C10_SIGNATURE.search(errors)):
        first = krom_runner.first_error_line(errors)
        return f'known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): {first.strip()[:200]}'
    if step_name.endswith(': physics_fall') and step_ok(rep, C12_STEP) is False and \
            not (detail or '').startswith('not reached'):
        return f'{C12_TEXT}: {step_detail(rep, C12_STEP)}'
    return None


D15_STEP = "lit-node materials culled as Goo's Backface Culling says (D15)"


def check_d15(res, reports):
    """D15 (SDK patch 0013, hooks.cull_modes), from the export: every lit-node
    material culled as its Backface Culling setting says (off: both sides
    everywhere; on: the camera culls back faces, the shadow maps draw both
    sides), every stock material as stock Armory culls it
    (fuzion_baseline.inspect_cull). Fuzion only: stock rejects Shader to RGB."""
    for phase, rep in (reports.get('fuzion') or {}).items():
        ok = step_ok(rep or {}, D15_STEP)
        if ok is not None:
            res.check(f'd15.fuzion.{phase}.cull_modes', ok, step_detail(rep, D15_STEP), step_detail(rep, D15_STEP))


def read_max_lights(rep):
    """(maxLights, maxLightsCluster, khafile rp_max_lights define or None) of
    a clustered build, or None when the build has no clustered lighting."""
    inc = os.path.join(rep.get('build_dir') or '', 'compiled', 'Shaders', 'compiled.inc')
    if not os.path.isfile(inc):
        return None
    with open(inc, encoding='utf-8', errors='replace') as f:
        text = f.read()
    m = re.search(r'const int maxLights = (\d+);\s*const int maxLightsCluster = (\d+);', text)
    if not m:
        return None
    define = None
    khafile = os.path.join(os.path.dirname(rep['build_dir']), 'khafile.js')
    if os.path.isfile(khafile):
        with open(khafile, encoding='utf-8', errors='replace') as f:
            d = re.search(r"addDefine\('rp_max_lights=(\d+)'\)", f.read())
        define = int(d.group(1)) if d else None
    return int(m.group(1)), int(m.group(2)), define


def check_max_lights(res, reports):
    """D13 (SDK patch 0012): a clustered project with lit-node materials
    lights up to the render path's Max Lights without the shadow-map atlas
    (compiled.inc for the shaders, the rp_max_lights define for Iron); a
    Goo-free one keeps Armory's 4 (and stays byte-identical to stock, which
    the identity checks show)."""
    for phase, rep in (reports.get('fuzion') or {}).items():
        rep = rep or {}
        got = read_max_lights(rep)
        want = rep.get('armory_max_lights')
        if got is None or not want or want.get('shadowmap_atlas'):
            continue
        if lit_project(phase, rep):
            n, k = want['max_lights'], min(want['max_lights_cluster'], want['max_lights'])
            expect, why = (n, k, n), 'lit-node project: Max Lights without the atlas (D13)'
        else:
            expect, why = (4, 4, None), "Goo-free project: Armory's limit without the atlas, as stock"
        res.check(f'd13.fuzion.{phase}.max_lights', got == expect,
                  f'maxLights {got[0]}, per cluster {got[1]}, Iron define {got[2]} - {why}',
                  f'maxLights {got[0]}, per cluster {got[1]}, Iron define {got[2]}; expected {expect} - {why}')


def check_c15(res, reports):
    """Fuzion C15 (stock, tracked): Armory's generated vertex shaders read
    wposition (eyeDir = eye - wposition) before they assign it. Reported for
    the gameplay scenes on both sides, informational: lit-node materials do
    not use eyeDir (npr.s2r.*.view_vector checks them), stock materials keep
    Armory's shaders unchanged."""
    from glsl_checks import shaders_reading_outputs_early
    for side, by_phase in reports.items():
        for phase in ('gameplay_forward', 'gameplay_deferred'):
            rep = by_phase.get(phase) or {}
            if not rep.get('build_dir'):
                continue
            sdir = os.path.join(rep['build_dir'], 'compiled', 'Shaders')
            total = len([f for f in os.listdir(sdir) if f.endswith('.vert.glsl')]) if os.path.isdir(sdir) else 0
            bad = shaders_reading_outputs_early(sdir)
            res.add(f'c15.{side}.{phase}', 'info',
                    f'{len(bad)} of {total} vertex shaders read an output before writing it'
                    + (f": {', '.join(f'{f} ({chr(44).join(v)})' for f, v in list(bad.items())[:6])}" if bad else '')
                    + ' - stock Armory defect C15, tracked, not changed in stock materials',
                    data=bad)


def check_runtime(res, reports):
    perf = {}
    for side, by_phase in reports.items():
        for phase, rep in by_phase.items():
            for s in (rep or {}).get('steps', []):
                name = s['step']
                if name.startswith(('khamake compile', 'Krom run', 'runtime:', 'headless:')):
                    headless = name.startswith('headless:')
                    slug = re.sub(r'[^a-z0-9]+', '_', name.lower().replace('runtime:', '').replace('headless:', '')).strip('_')
                    cid = f"{'headless' if headless else 'runtime'}.{side}.{phase}.{slug}"
                    known = None if s['ok'] else known_stock_defect(side, phase, rep, name, 'headless' if headless else 'run',
                                                                    s.get('detail'))
                    if not s['ok'] and known and not name.startswith('khamake compile'):
                        res.add(cid, 'xfail', f"{known}; {s.get('detail') or ''}".rstrip('; '))
                    else:
                        res.check(cid, s['ok'], s.get('detail'), s.get('detail'))
            run = (rep or {}).get('run') or {}
            if phase in PERF_PHASES or phase in PERF_CULL_PHASES or phase in PERF_WORLD_PHASES \
                    or phase in PERF_INFO_PHASES + PERF_INFO_GROUP_PHASES:
                continue  # reported below, with VSync off
            timings = run.get('frame_timings') or (run.get('probe') or {}).get('frame_timings')
            if timings:
                perf.setdefault(phase, {})[side] = timings
    for phase, sides in perf.items():
        desc = '; '.join(f"{side}: {t.get('frames')} frames, mean {t.get('mean_ms', 0):.2f} ms, "
                         f"p95 {t.get('p95_ms', 0):.2f} ms, max {t.get('max_ms', 0):.2f} ms ({t.get('width')}x{t.get('height')})"
                         for side, t in sorted(sides.items()))
        res.add(f'perf.{phase}', 'info', desc + ' - vsync-limited, informational', data=sides)
    perf.update(check_perf_lights(res, reports))
    perf.update(check_perf_cull(res, perf))
    perf.update(check_perf_world(res, perf, reports))
    perf.update(check_perf_info(res, perf))
    check_gpu(res, reports)
    return perf


def check_perf_lights(res, reports):
    """Frame times with VSync off at 1, 4 and 16 point lights (plus a shadowed
    sun), stock vs Fuzion, from real Krom runs only: headless frame times are
    simulated. Informational: no pass mark is set for frame times in M0."""
    import gpu_info
    out = {}
    for phase in PERF_PHASES + PERF_CULL_PHASES + PERF_WORLD_PHASES + PERF_INFO_PHASES + PERF_INFO_GROUP_PHASES:
        sides = {}
        for side, by_phase in reports.items():
            rep = by_phase.get(phase) or {}
            run = rep.get('run') or {}
            if run.get('perf'):
                g = run.get('gpu') or {}
                sides[side] = dict(run['perf'], gpu=gpu_info.summary(run.get('gpu')),
                                   gpu_adapter=gpu_info.adapter_key(run.get('gpu')),
                                   gpu_per_adapter=g.get('per_adapter'),
                                   gpu_sampled_in_window=g.get('window_open_at_end'),
                                   krom_cpu_percent_of_one_core=g.get('cpu_percent_of_one_core'),
                                   scene=rep.get('perf_scene'))
        if not sides:
            continue
        out[phase] = sides
        desc = '; '.join(f"{side}: mean {t.get('mean_ms', 0):.3f} ms, p50 {t.get('p50_ms', 0):.3f}, "
                         f"p95 {t.get('p95_ms', 0):.3f}, p99 {t.get('p99_ms', 0):.3f}, max {t.get('max_ms', 0):.3f} ms "
                         f"over {t.get('frames')} frames ({t.get('width')}x{t.get('height')})"
                         for side, t in sorted(sides.items()))
        gpus = '; '.join(f"{side}: {t['gpu']}" + ('' if t.get('gpu_sampled_in_window') is not False
                                                   else ' (sample ran past the measured window)')
                         for side, t in sorted(sides.items()))
        res.add(f'perf.{phase}', 'info', f'{desc}; VSync off; GPU, sampled while frames were timed: {gpus}', data=sides)
    return out


def check_perf_world(res, perf, reports):
    """C20 (patch 0016): per frame-time scene, the camera flag as exported
    (only the orthographic camera with the setting on), and the cost of the
    setting, on - off, from real Krom runs (informational, like every frame
    time in Phase 3; the perspective camera's should be noise)."""
    for phase in [p for p in PERF_WORLD_PHASES if p in reports.get('fuzion', {})]:
        scene = (reports['fuzion'][phase] or {}).get('perf_scene') or {}
        ex = scene.get('export')
        if ex is None:
            res.add(f'c20.{phase}.camera_flag', 'skip', 'the export did not complete')
            continue
        want = bool(scene.get('expected_flag'))
        flags = ex.get('camera_flags') or {}
        ctx = [n for n in ex.get('world_contexts') or [] if str(n).endswith(C20_CONTEXT_SUFFIX)]
        # The World pass context only where a camera is marked: the
        # perspective scenes export as with the setting off
        ok = (list(flags.values()) == [True] if want else not flags) and (len(ctx) == 1 if want else not ctx)
        res.check(f'c20.{phase}.camera_flag', ok,
                  f"{scene.get('camera')} camera, setting {scene.get('mode')}: camera flags {flags or 'none'}, World "
                  f"pass contexts {ctx or 'none'}",
                  f"{scene.get('camera')} camera, setting {scene.get('mode')}: camera flags {flags}, World pass "
                  f"contexts {ctx} (expected the flag {want})", data=ex)
    cost, texts = {}, []
    for view in PERF_WORLD_VIEWS:
        for r in ('forward', 'deferred'):
            t = {m: (perf.get(f'perf_world_{view}_{r}_{m}') or {}).get('fuzion') for m in ('off', 'on')}
            if not all(t.values()) or None in [t[m].get('mean_ms') for m in t] + [t[m].get('p50_ms') for m in t]:
                continue
            k = f'{view}_{r}'
            cost[k] = {'mean_ms': round(t['on']['mean_ms'] - t['off']['mean_ms'], 4),
                       'p50_ms': round(t['on']['p50_ms'] - t['off']['p50_ms'], 4),
                       'off_mean_ms': t['off']['mean_ms'], 'on_mean_ms': t['on']['mean_ms'],
                       'gpu': sorted({t[m].get('gpu_adapter') or '?' for m in t})}
            texts.append(f"{view.replace('_', ' ')} {r}: {cost[k]['mean_ms']:+.3f} ms mean, {cost[k]['p50_ms']:+.3f} ms "
                         f"median ({t['off']['mean_ms']:.3f} -> {t['on']['mean_ms']:.3f} ms)")
    if cost:
        res.add('perf.c20_cost', 'info', 'the C20 setting on vs off (World pass in place of the sky dome; '
                'perspective: should be noise): ' + '; '.join(texts)
                + f"; GPU: {', '.join(sorted({g for v in cost.values() for g in v['gpu']}))}", data=cost)
    return {'c20_cost': cost} if cost else {}


def check_perf_info(res, perf):
    """Shader Info's second light loop (gate 2a): perf_info 'info' (a Shader
    Info toon material) minus 's2r' (the same toon through Shader to RGB) at
    1, 4 and 16 lights, forward and deferred, from real Krom runs.
    Informational, like every frame time in Phase 3 (SHADER_INFO_PLAN.md 8)."""
    cost, texts = {}, []
    for n in PERF_LIGHT_COUNTS:
        for r in ('forward', 'deferred'):
            t = {m: (perf.get(f'perf_info_{n}_{r}_{m}') or {}).get('fuzion') for m in ('info', 's2r')}
            if not all(t.values()) or None in [t[m].get('mean_ms') for m in t] + [t[m].get('p50_ms') for m in t]:
                continue
            k = f'{n}_{r}'
            cost[k] = {'mean_ms': round(t['info']['mean_ms'] - t['s2r']['mean_ms'], 4),
                       'p50_ms': round(t['info']['p50_ms'] - t['s2r']['p50_ms'], 4),
                       's2r_mean_ms': t['s2r']['mean_ms'], 'info_mean_ms': t['info']['mean_ms'],
                       'gpu': sorted({t[m].get('gpu_adapter') or '?' for m in t})}
            texts.append(f"{n} light{'s' if n > 1 else ''} {r}: {cost[k]['mean_ms']:+.3f} ms mean, "
                         f"{cost[k]['p50_ms']:+.3f} ms median ({t['s2r']['mean_ms']:.3f} -> {t['info']['mean_ms']:.3f} ms)")
    if cost:
        res.add('perf.info_cost', 'info', 'Shader Info toon vs Shader to RGB toon (the second light loop): '
                + '; '.join(texts) + f"; GPU: {', '.join(sorted({g for v in cost.values() for g in v['gpu']}))}",
                data=cost)
    # Gate 2b: the grouped light loop (fz_shader_info_g, every other light in a
    # named group the materials take without its shadows) against 'info'
    gcost, gtexts = {}, []
    for n in PERF_LIGHT_COUNTS:
        for r in ('forward', 'deferred'):
            t = {m: (perf.get(f'perf_info_{n}_{r}_{m}') or {}).get('fuzion') for m in ('groups', 'info')}
            if not all(t.values()) or None in [t[m].get('mean_ms') for m in t] + [t[m].get('p50_ms') for m in t]:
                continue
            k = f'{n}_{r}'
            gcost[k] = {'mean_ms': round(t['groups']['mean_ms'] - t['info']['mean_ms'], 4),
                        'p50_ms': round(t['groups']['p50_ms'] - t['info']['p50_ms'], 4),
                        'info_mean_ms': t['info']['mean_ms'], 'groups_mean_ms': t['groups']['mean_ms'],
                        'gpu': sorted({t[m].get('gpu_adapter') or '?' for m in t})}
            gtexts.append(f"{n} light{'s' if n > 1 else ''} {r}: {gcost[k]['mean_ms']:+.3f} ms mean, "
                          f"{gcost[k]['p50_ms']:+.3f} ms median ({t['info']['mean_ms']:.3f} -> "
                          f"{t['groups']['mean_ms']:.3f} ms)")
    if gcost:
        res.add('perf.info_groups_cost', 'info',
                'Shader Info with light groups (fz_shader_info_g, half the lights in a named group without their '
                'shadows) vs without: ' + '; '.join(gtexts)
                + f"; GPU: {', '.join(sorted({g for v in gcost.values() for g in v['gpu']}))}", data=gcost)
    out = {}
    if cost:
        out['info_cost'] = cost
    if gcost:
        out['info_groups_cost'] = gcost
    return out


def check_perf_cull(res, perf):
    """D15 cost from the perf_cull_* frame times (Fuzion, real Krom runs):
    camera two-sided = off - on; two-sided shadow maps = on - stockshadow.
    Informational, like every frame time in Phase 3."""
    t = {m: (perf.get(f'perf_cull_{m}') or {}).get('fuzion') for m in PERF_CULL_MODES}
    if not all(t.values()):
        return {}
    mean = {m: t[m].get('mean_ms') for m in PERF_CULL_MODES}
    p50 = {m: t[m].get('p50_ms') for m in PERF_CULL_MODES}
    if None in mean.values() or None in p50.values():
        return {}
    cost = {'camera_two_sided_mean_ms': round(mean['off'] - mean['on'], 4),
            'camera_two_sided_p50_ms': round(p50['off'] - p50['on'], 4),
            'shadow_two_sided_mean_ms': round(mean['on'] - mean['stockshadow'], 4),
            'shadow_two_sided_p50_ms': round(p50['on'] - p50['stockshadow'], 4)}
    adapters = sorted({t[m].get('gpu_adapter') or '?' for m in PERF_CULL_MODES})
    res.add('perf.d15_cost', 'info',
            f"Backface Culling off vs on (camera draws back faces): {cost['camera_two_sided_mean_ms']:+.3f} ms mean, "
            f"{cost['camera_two_sided_p50_ms']:+.3f} ms median; two-sided vs stock-culled shadow maps: "
            f"{cost['shadow_two_sided_mean_ms']:+.3f} ms mean, {cost['shadow_two_sided_p50_ms']:+.3f} ms median "
            f"(frame means {mean['off']:.3f} / {mean['on']:.3f} / {mean['stockshadow']:.3f} ms for off / on / "
            f"stockshadow; GPU: {', '.join(adapters)})", data={'cost': cost, 'mean_ms': mean, 'p50_ms': p50})
    return {'d15_cost': cost}


def check_gpu(res, reports):
    """Which adapter Krom rendered on, from every real Krom run that was sampled
    (Windows: per-process GPU memory and engine counters, DXGI adapter names and
    displays, nvidia-smi). Runs are grouped by the rendering adapter; each run's
    full sample is in the data. Informational: the adapter is a property of the
    test machine."""
    import gpu_info
    groups, details = {}, {}
    for side, by_phase in reports.items():
        for phase, rep in by_phase.items():
            run = (rep or {}).get('run') or {}
            if run.get('kind') == 'krom' or 'gpu' in run:
                groups.setdefault(gpu_info.adapter_key(run.get('gpu')), []).append(f'{side}/{phase}')
                details[f'{side}/{phase}'] = gpu_info.summary(run.get('gpu'))
    if not groups:
        return
    identified = [k for k in groups if not k.startswith('not ')]
    text = '; '.join(f'{key}: {len(runs)} runs ({", ".join(sorted(runs)[:6])}{" ..." if len(runs) > 6 else ""})'
                     for key, runs in sorted(groups.items()))
    if len(identified) > 1:
        text = 'Krom did not render on the same adapter in every run where it was identified: ' + text
    elif identified:
        text = f'Krom rendered on {identified[0]} in every run where the adapter was identified: ' + text
    else:
        text = 'The rendering adapter was not identified in any run: ' + text
    res.add('runtime.gpu', 'info', text, data={'by_adapter': groups, 'runs': details})


def check_transfer(args, res, reports, work, blender_info):
    """C9 colour transfer (lit_transfer): every grey patch of the Krom capture,
    and of the Goo Engine render, within one 8-bit step of Blender's Standard
    view transform (exact sRGB). The stock capture (tonemap Off, linear output)
    must not pass: it shows the check can fail."""
    fz = reports.get('fuzion', {}).get('lit_transfer')
    if not fz:
        return None
    try:
        import numpy  # noqa: F401
        import parity_lib
        import references
    except ImportError:
        res.add('parity.transfer', 'skip', 'numpy not installed for the test runner')
        return None
    pdir = os.path.join(work, 'parity')
    os.makedirs(pdir, exist_ok=True)
    parity_lib.write_png(os.path.join(pdir, 'transfer_analytic.png'), references.lit_transfer(512, 512))
    tf = fz.get('transfer') or {}
    if tf.get('tonemap') != 'Standard':
        res.add('parity.transfer.fuzion_tonemap_standard', 'fail',
                f"the Fuzion export used tonemap {tf.get('tonemap')!r}, not Standard (patch 0006 missing?)")
    else:
        res.add('parity.transfer.fuzion_tonemap_standard', 'pass', 'lit_transfer exported with tonemap Standard (sRGB)')
    out = {}

    def judge(cid, image_path, expect_ok=True, note=''):
        r = references.compare_transfer(parity_lib.read_image(image_path))
        out[cid] = r
        w = r['worst'] or {}
        text = (f"{note}max error {r['max_error_steps']:.1f} steps (tolerance {r['tolerance_steps']:.0f}) at "
                f"{w.get('half')} column {w.get('column')} (linear {w.get('linear', 0):.5f}); "
                f"{r['patches_over_tolerance']} of 64 patches over")
        if expect_ok:
            res.check(cid, r['ok'], text, text, data=r)
        else:
            res.check(cid, not r['ok'], 'differs as expected: ' + text, 'unexpectedly within tolerance: ' + text, data=r)

    for side in ('fuzion', 'stock'):
        rep = reports.get(side, {}).get('lit_transfer') or {}
        capture = (rep.get('run') or {}).get('capture')
        cid = 'parity.transfer.krom_vs_standard' if side == 'fuzion' else 'parity.transfer.sensitivity_stock_differs'
        if capture and os.path.isfile(capture):
            judge(cid, capture, expect_ok=side == 'fuzion',
                  note='Krom capture: ' if side == 'fuzion' else 'stock Krom capture (tonemap Off): ')
        elif side == 'fuzion':
            res.add(cid, 'skip', 'no Krom capture (run with --compile --run on a desktop)')
    if args.goo_render:
        png = goo_render(args, fz, work, blender_info, 'transfer')
        if isinstance(png, str):
            judge('parity.transfer.goo_render_vs_standard', png, note='Goo Engine render: ')
            fz_cap = (fz.get('run') or {}).get('capture')
            if fz_cap and os.path.isfile(fz_cap):
                g = references.transfer_patches(parity_lib.read_image(png))
                k = references.transfer_patches(parity_lib.read_image(fz_cap))
                worst = max(abs(g[0] - k[0]).max(), abs(g[1] - k[1]).max())
                res.check('parity.transfer.krom_vs_goo_render', worst <= 1.0,
                          f'every patch within {worst:.1f} steps of the Goo Engine render',
                          f'a patch is {worst:.1f} steps from the Goo Engine render',
                          data={'goo': [x.tolist() for x in g], 'krom': [x.tolist() for x in k]})
        else:
            res.add('parity.transfer.goo_render_vs_standard', 'fail' if png else 'skip',
                    'no Goo Engine render' if png is None else png[1])
    else:
        res.add('parity.transfer.goo_render_vs_standard', 'skip', 'no --goo-render requested')
    return out


def check_goo_states(args, res, reports, work, blender_info):
    """Goo Engine references for the lit_states scene: every state of the
    probe's states file rendered by Goo with the pinned settings. M0 only
    checks that each state renders and was applied without problems; the
    comparison with Krom starts with lit-node materials in M1 (stock Armory
    lighting is not expected to match Goo's)."""
    fz = reports.get('fuzion', {}).get('lit_states')
    if not fz or not args.goo_render:
        return
    states = fz.get('states_file')
    if not states or not os.path.isfile(states):
        res.add('parity.states.goo_renders', 'skip', 'no states file (the lit_states build did not complete)')
        return
    ppm = goo_render(args, fz, work, blender_info, 'states', extra=('--states', states))
    if ppm is None:
        res.add('parity.states.goo_renders', 'skip', '--goo-render needs --blender pointing at Goo Engine')
        return
    if not isinstance(ppm, str):
        res.add('parity.states.goo_renders', 'fail', ppm[1])
        return
    with open(ppm[:-len('.ppm')] + '.json', encoding='utf-8') as f:
        info = json.load(f)
    done = info.get('states') or []
    bad = [f"{d['name']}: {'; '.join(d['problems'])}" for d in done if d.get('problems')]
    missing = [d['name'] for d in done if not os.path.isfile(d.get('ppm') or '')]
    wanted = len((fz.get('states_spec') or {}).get('states') or [])
    res.check('parity.states.goo_renders', not bad and not missing and len(done) == wanted,
              f"{len(done)} states rendered by Goo Engine ({', '.join(d['name'] + (' frame ' + str(d['frame']) if d['frame'] is not None else '') for d in done)}); "
              'references for M1, not compared in M0',
              f'{len(done)} of {wanted} states rendered; problems: {bad or "none"}; missing images: {missing or "none"}',
              data={'states': done, 'settings_missing': info.get('settings_missing')})


def same_setting(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return abs(a - b) <= 1e-6 * max(1.0, abs(b))
    return a == b


# C20 open views (fuzion_baseline.c20_sky_world, c20_env_world): the world
# kinds a scene may declare, and the node Goo must find feeding the
# Background node's Color for each. Any other non-uniform world still fails.
GOO_DECLARED_WORLDS = {'sky': 'ShaderNodeTexSky', 'env': 'ShaderNodeTexEnvironment'}


def goo_settings_problems(info, declared_world=None):
    """What makes a Goo reference render's settings record unacceptable: a
    setting the build lacks, a pinned setting that did not take its value, or a
    world that is not one uniform colour, unless the scene declares that
    world (declared_world: 'sky' or 'env', from its report's world_info) and
    the render found exactly that texture feeding the Background colour, with
    Strength not linked."""
    problems = []
    if info.get('settings_missing'):
        problems.append(f"settings this build lacks: {info['settings_missing']}")
    unset = [f"{x['setting']} is {x.get('value')!r}, not {x['target']!r}" for x in info.get('settings', [])
             if 'target' in x and not same_setting(x.get('value'), x['target'])]
    if unset:
        problems.append(f"settings that did not take the pinned value: {unset}")
    world = info.get('world') or {}
    if not world.get('uniform', True):
        want = GOO_DECLARED_WORLDS.get(declared_world)
        if want is None:
            problems.append(f"world not uniform: {world.get('detail', '')}")
        elif world.get('color_from') != want or world.get('strength_linked') is not False:
            problems.append(f"world not uniform and not the declared {declared_world} world ({want} into the "
                            f"Background colour, Strength not linked): {world.get('detail', '')}")
    return problems


def check_goo_settings(res, work, reports=None):
    """Every Goo reference render records its pinned settings; a setting the
    build lacks, or one that did not take its value, is a failure, so a
    deviation can never be silently skipped. A non-uniform world passes only
    where the phase's report declares it (C20 open views)."""
    pdir = os.path.join(work, 'parity')
    if not os.path.isdir(pdir):
        return
    declared = {}
    for phase, rep in ((reports or {}).get('fuzion') or {}).items():
        kind = (((rep or {}).get('s2r') or {}).get('world_info') or {}).get('kind')
        if kind in GOO_DECLARED_WORLDS:
            declared[phase] = kind
    for f in sorted(os.listdir(pdir)):
        if not f.endswith('_goo_render.png.json'):
            continue
        with open(os.path.join(pdir, f), encoding='utf-8') as fh:
            info = json.load(fh)
        name = f[:-len('_goo_render.png.json')]
        changed = [x['setting'] for x in info.get('settings', []) if x.get('pinned', True)
                   and x.get('goo_default') is not None and x['value'] != x['goo_default']]
        world = info.get('world') or {}
        problems = goo_settings_problems(info, declared.get(name))
        notes = '; '.join(info.get('notes') or [])
        wtext = f"world uniform: {world.get('uniform')}"
        if not world.get('uniform', True) and name in declared:
            wtext += f" (the scene's declared {declared[name]} world: {world.get('detail', '')})"
        res.check(f'parity.goo_settings.{name}', not problems,
                  f"pinned as documented; differs from Goo's defaults in: {', '.join(sorted(set(changed))) or 'nothing'}; "
                  + wtext + (f'; notes: {notes}' if notes else ''),
                  '; '.join(problems), data={'settings': info.get('settings'), 'world': world, 'notes': info.get('notes')})


def goo_render(args, rep, work, blender_info, name, extra=()):
    """Renders the phase's saved .blend with Goo Engine (tools/parity/goo_reference_render.py).
    Returns the .ppm path, None when not possible, or ('fail', text)."""
    if not (args.blender and blender_info.get('goo')):
        return None
    pdir = os.path.join(work, 'parity')
    blend = os.path.join(os.path.dirname(rep['build_dir']), 'fuzion_baseline.blend')
    png = os.path.join(pdir, f'{name}_goo_render.png')
    env = isolated_env(os.path.join(work, '_isolated_profile', 'goo_render'))
    cmd = blender_cmd(args, os.path.join(REPO, 'tools', 'parity', 'goo_reference_render.py'),
                      ['--out', png, *extra], blend=blend)
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=1800)
    with open(os.path.join(pdir, f'{name}_goo_render.log'), 'w', encoding='utf-8') as f:
        f.write(r.stdout + r.stderr)
    if os.path.isfile(png + '.ppm'):
        return png + '.ppm'
    return ('fail', (r.stdout + r.stderr)[-500:])


def check_c10_runtime(res, reports):
    """C10 in the running game: the stock crash reproduces, Fuzion's builds contain the fix and start."""
    for side, by_phase in reports.items():
        compiled = {p: ((r or {}).get('compile') or {}) for p, r in by_phase.items() if (r or {}).get('compile')}
        sources = {p: c['iron_source'] for p, c in compiled.items() if c.get('iron_source')}
        if sources:
            bad = {p: (s.get('modules') if s.get('found') else f"no {s.get('hxml')}") for p, s in sources.items()
                   if not s.get('ok')}
            expected = next(iter(sources.values())).get('expected')
            res.check(f'sdk.iron_source_compiled.{side}', not bad,
                      f'Haxe compiled iron.data.WorldData/Data (Probe) only from {expected} in {sorted(sources)}',
                      f'Iron compiled from somewhere else: {bad} (expected only {expected}; '
                      'a Libraries/iron or Libraries/armory folder in the project replaces the SDK\'s Iron)')
        if compiled:
            have = {p: c.get('fuzion_markers', {}).get('c10_json_typed_arrays') for p, c in compiled.items()}
            if side == 'fuzion':
                res.check('c10.krom_js_has_fix.fuzion', all(have.values()),
                          f'Data.parseJsonSceneRaw compiled into krom.js of {sorted(have)}',
                          f'krom.js without the C10 loader: {[p for p, v in have.items() if not v]} '
                          '(was the Fuzion SDK rebuilt with patch 0004?)')
            else:
                res.check('c10.krom_js_has_fix.stock', not any(have.values()), 'stock krom.js has no C10 loader',
                          f'stock krom.js contains the C10 loader in {[p for p, v in have.items() if v]}: '
                          'is the stock copy really unpatched?')
        for phase in [p for p in JSON_RUNTIME_PHASES if p in by_phase]:
            run = ((by_phase[phase] or {}).get('run'))
            if run is None:
                continue
            errors = run.get('script_errors') or ''
            first = krom_runner.first_error_line(errors)
            hit = bool(run.get('c10_signature') or C10_SIGNATURE.search(errors))
            if side == 'stock':
                if hit:
                    res.add(f'c10.reproduced_on_stock.{phase}', 'pass', first[:300])
                else:
                    res.add(f'c10.reproduced_on_stock.{phase}', 'skip',
                            'stock Krom build did not show C10' + (f' (other error: {first[:200]})' if first else ''))
            else:
                started = step_ok(by_phase[phase], 'Krom run (game started, probe active)')
                res.check(f'c10.fixed.{phase}', not hit and started is True,
                          'JSON scene data loaded; game started' + ('' if not first else f' (other script error: {first[:200]})'),
                          ('C10 crash: ' + first[:300]) if hit else
                          (f'game did not start: {first[:300]}' if first else 'game did not start (see runtime.*)'))


def run_iron_loader(args, sdk, work, scene_dirs):
    cmd = [sys.executable, os.path.join(HERE, 'iron_loader', 'iron_loader.py'), '--sdk', sdk, '--work', work]
    for d in scene_dirs:
        cmd += ['--scene-dir', d]
    for opt in ('kha', 'haxe', 'node'):
        if getattr(args, opt):
            cmd += [f'--{opt}', getattr(args, opt)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=1800)
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {'status': 'crashed', 'detail': (r.stdout + r.stderr)[-2000:], 'cases': []}


def check_iron_loader(args, res, reports, sides, out_root):
    """C10 at the source: the SDK's Iron loaders, compiled with Haxe, run under Node.js."""
    for side, sdk in sides:
        dirs = {}
        for phase, rep in reports.get(side, {}).items():
            if rep and rep.get('build_dir') and phase not in EXPORT_ONLY_PHASES:
                d = os.path.join(rep['build_dir'], 'compiled')
                if os.path.isdir(d):
                    dirs[phase] = d
        rep = run_iron_loader(args, sdk, os.path.join(out_root, 'iron_loader', side), list(dirs.values()))
        if rep.get('status') != 'ran':
            status = 'skip' if rep.get('status') == 'skipped' else 'fail'
            res.add(f'c10.loader.{side}', status, f"{rep.get('status')}: {str(rep.get('detail'))[-600:]}")
            continue
        cases = rep.get('cases', [])
        irr = {c['name']: c for c in cases if c['kind'] in ('irradiance', 'skip')}
        if side == 'fuzion':
            problems = rep.get('patch_rule_problems')
            if problems is None:
                res.add('c10.loader.rules_match_sceneformat', 'fail', 'Data.hx has no C10 field table (patch 0004 missing)')
            else:
                res.check('c10.loader.rules_match_sceneformat', not problems,
                          f"patch converts exactly the {len(rep['typed_field_rules'])} typed-array fields of "
                          f"SceneFormat.hx (unreferenced: {rep.get('unreachable_typed_fields') or 'none'})",
                          '; '.join(problems[:6]))
            for name, c in irr.items():
                if c['ok'] is None:
                    res.add(f'c10.loader.irradiance.{name}', 'skip', c['detail'])
                else:
                    res.check(f'c10.loader.irradiance.{name}', c['ok'], c['detail'], c['detail'])
        else:
            j, a = irr.get('sh27_json'), irr.get('sh27_armpack')
            if j is not None:
                hit = bool(C10_SIGNATURE.search(j.get('error') or ''))
                res.add('c10.reproduced_on_stock.loader', 'pass' if hit else 'skip',
                        j.get('error') if hit else f"stock Iron loaded JSON irradiance ({j['detail']}): is the copy patched?")
            if a is not None and a['ok'] is not None:
                res.check('c10.loader.stock_armpack_irradiance', a['ok'],
                          'stock Iron reads ArmPack irradiance correctly (the binary path the fix leaves unchanged)',
                          a['detail'])
        for phase, d in dirs.items():
            mine = [c for c in cases if c['kind'] == 'scene' and os.path.normpath(c['ref']).startswith(os.path.normpath(d))]
            if not mine:
                continue
            bad = [c for c in mine if not c['ok']]
            fields = sum((c.get('stats') or {}).get('typed_fields', 0) for c in mine)
            objects = sum((c.get('stats') or {}).get('objects', 0) for c in mine)
            cid = f'c10.loader.{side}.scenes.{phase}'
            ok_text = (f'{len(mine)} exported files through Data.getSceneRaw: {fields} typed-array fields hold the '
                       f'file\'s values, {objects} object transforms load')
            bad_text = '; '.join(f"{os.path.basename(c['ref'])}: {c['detail']}" for c in bad[:3])
            # C10 hits every JSON scene file, whichever phase exported it
            if bad and side == 'stock' and all(c['ref'].endswith('.json') for c in bad) and \
                    all(C10_SIGNATURE.search(c['detail'] or '') or 'plain Array' in (c['detail'] or '') for c in bad):
                res.add(cid, 'xfail', f'known stock defect C10: {len(bad)}/{len(mine)} files fail, e.g. {bad_text[:300]}')
            else:
                res.check(cid, not bad, ok_text, f'{len(bad)}/{len(mine)} files fail: {bad_text}')


# --------------------------------------------------------------------------
# Reports.
# --------------------------------------------------------------------------
def is_stock_case(cid):
    """Results about the stock reference copy rather than the Fuzion SDK."""
    return '.stock.' in cid or cid.endswith('.stock') or '.stock_' in cid or 'reproduced_on_stock' in cid \
        or cid.startswith('export.stock') or cid.startswith('sdk.stock')


def write_junit(path, res, label):
    suites = ET.Element('testsuites', name=f'fuzion-{label}')
    groups = {}
    for c in res.cases:
        groups.setdefault(c['id'].split('.')[0], []).append(c)
    for g, cases in groups.items():
        suite = ET.SubElement(suites, 'testsuite', name=f'{label}.{g}', tests=str(len(cases)),
                              failures=str(sum(c['status'] == 'fail' for c in cases)),
                              skipped=str(sum(c['status'] in ('skip', 'xfail') for c in cases)))
        for c in cases:
            tc = ET.SubElement(suite, 'testcase', classname=f'{label}.{g}', name=c['id'])
            if c['status'] == 'fail':
                ET.SubElement(tc, 'failure', message=str(c['detail'] or '')[:1000])
            elif c['status'] in ('skip', 'xfail'):
                prefix = 'expected failure (known stock defect): ' if c['status'] == 'xfail' else ''
                ET.SubElement(tc, 'skipped', message=(prefix + str(c['detail'] or ''))[:1000])
            elif c['detail']:
                ET.SubElement(tc, 'system-out').text = str(c['detail'])
    ET.ElementTree(suites).write(path, encoding='utf-8', xml_declaration=True)


def md_cell(text, limit=400):
    text = ' '.join(str(text if text is not None else '').split())
    text = text.replace('|', '\\|')
    return text if len(text) <= limit else text[:limit - 1] + '…'


def write_markdown(path, summary, res):
    c = res.counts()
    lines = [
        f"# Fuzion regression results - {summary['label']}",
        '',
        f"- Date (UTC): {summary['date']}",
        f"- Blender build: {summary['blender']['version_string']} "
        f"({'Goo Engine' if summary['blender']['goo'] else 'no Goo Engine nodes'})",
        f"- Stock SDK copy: {summary.get('stock_sdk') or 'not used'}",
        f"- Test code: Fuzion checkout {summary.get('checkout_commit') or 'unknown'}",
        f"- Fuzion SDK: {summary['fuzion_sdk']} (built from Fuzion commit {summary.get('fuzion_commit')})",
        f"- Phases: {', '.join(summary['phases'])}; target {summary['target']}; "
        f"compile {summary['compile']}; run {summary['run']}; headless {summary.get('headless')}"
        f"{' (stand-in shader/image tools)' if summary.get('stand_in_tools') else ''}; world probes "
        f"{'off' if summary['skip_world_probes'] else 'on'}; cmft OpenCL "
        f"{'off (--cmft-opencl-off, D21 option a)' if summary.get('cmft_opencl_off') else 'Armory default (on)'}",
        f"- Totals: **{c['pass']} passed, {c['fail']} failed, {c['skip']} skipped, "
        f"{c['xfail']} expected failures (known stock defects), {c['info']} informational**",
        f"- Failures on the Fuzion SDK: **{summary['fuzion_failures']}**; on the stock reference: "
        f"{summary['stock_failures']} (XFAIL = the stock copy shows a documented defect that Fuzion fixes)",
        '',
        '| Test | Result | Detail |',
        '|---|---|---|',
    ]
    for case in res.cases:
        lines.append(f"| `{case['id']}` | {case['status'].upper()} | {md_cell(case['detail'])} |")
    lines.append('')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))


# --------------------------------------------------------------------------
def checkout_commit():
    """The commit of this Fuzion checkout (the test code that ran), with
    '-dirty' when tracked files differ from it; None outside git."""
    repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    try:
        head = subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True,
                              text=True, timeout=30)
        if head.returncode != 0:
            return None
        dirty = subprocess.run(['git', '-C', repo, 'status', '--porcelain', '--untracked-files=no'],
                               capture_output=True, text=True, timeout=60)
        return head.stdout.strip() + ('-dirty' if dirty.stdout.strip() else '')
    except (OSError, subprocess.SubprocessError):
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--blender', help='Blender / Goo Engine executable')
    g.add_argument('--python', help='Python interpreter with the bpy module')
    ap.add_argument('--original-sdk', help='installed ArmorySDK-2026-2 (only read; a stock copy is made from it)')
    ap.add_argument('--stock-sdk', help='existing stock copy (make_fuzion_sdk.py --stock) instead of --original-sdk')
    ap.add_argument('--fuzion-sdk', help='Fuzion SDK copy (make_fuzion_sdk.py)')
    ap.add_argument('--previous-fuzion-sdk',
                    help='a previous, validated Fuzion SDK copy (only read): the Goo-node scenes in '
                         'PREVIOUS_SDK_PHASES are exported with it too and must be byte-identical')
    ap.add_argument('--work', help='folder for copies, results and isolated Blender profiles')
    ap.add_argument('--label', help='results subfolder (default: derived from the Blender build)')
    ap.add_argument('--phases', default=','.join(ALL_PHASES), help='comma-separated harness phases')
    ap.add_argument('--target', default='krom', choices=['krom', 'html5'])
    ap.add_argument('--skip-world-probes', action='store_true', help='pass through to the harness (no cmft/kraffiti)')
    ap.add_argument('--cmft-opencl-off', action='store_true',
                    help="D21 option (a), only if approved: every export runs cmft with Armory's own preference "
                         "'CMFT: Use OpenCL' off (in the harness's isolated Blender profile; the SDKs are not "
                         'changed), and radiance maps must then be byte-identical (no cmft jitter allowance). '
                         "Default: Armory's default (OpenCL on)")
    ap.add_argument('--compile', action='store_true', help='also compile each gameplay/twirl build with khamake')
    ap.add_argument('--run', action='store_true', help='also run each compiled build in Krom with the probe')
    ap.add_argument('--run-timeout', type=float, default=120.0)
    ap.add_argument('--phase-timeout', type=float, default=3600.0)
    ap.add_argument('--goo-render', action='store_true', help='render Goo Engine references of npr_twirl, lit_transfer and the lit_states states (needs --blender = Goo)')
    ap.add_argument('--goo-source', help='Goo Engine source checkout, read at test time only: the Twirl node-GLSL cross-check and the sphere-integral table')
    ap.add_argument('--gl-python', help='interpreter with moderngl for glsl_exec_check.py (default: this one)')
    ap.add_argument('--headless', action='store_true',
                    help='also run each compiled build under Node.js with a stand-in Krom (no GPU; implies --compile)')
    ap.add_argument('--stand-in-tools', action='store_true',
                    help='compile with copy-only stand-ins for krafix/kraffiti/oggenc (Linux/macOS; for --headless '
                         'where the SDK\'s shader and image tools cannot run; the build cannot render)')
    ap.add_argument('--kha', help='Kha checkout for khamake and the Iron loader test (default <SDK>/Kha)')
    ap.add_argument('--haxe', help='Haxe compiler for khamake and the Iron loader test (default <Kha>/Tools/<platform>/haxe)')
    ap.add_argument('--node', help='Node.js for khamake, the headless run and the Iron loader test (default <SDK>/nodejs/node)')
    ap.add_argument('--unit-only', action='store_true', help='run only the unit tests')
    args = ap.parse_args(argv)

    res = Results()
    print('== unit tests', flush=True)
    # The Node.js unit tests use --node, else the Fuzion SDK's own Node.
    sys.path.insert(0, os.path.join(HERE, 'iron_loader'))
    import iron_loader
    node = iron_loader.find_node(os.path.abspath(args.fuzion_sdk), args.node) if args.fuzion_sdk else args.node
    if node:
        os.environ['FUZION_NODE'] = os.path.abspath(node) if os.path.exists(node) else node
    # The light-model tests compare with Goo's own table when a Goo source checkout
    # is given, and run the runtime GLSL with the moderngl interpreter.
    if args.goo_source:
        os.environ['FUZION_GOO_SOURCE'] = os.path.abspath(args.goo_source)
    if args.gl_python:
        os.environ['FUZION_GL_PYTHON'] = args.gl_python
    if args.fuzion_sdk:  # C20SkyDome reads Iron's sky dome mesh from it
        os.environ['FUZION_SDK'] = os.path.abspath(args.fuzion_sdk)
    if args.blender:  # C18Blender checks the camera maths against this Blender's (Goo Engine's) cameras
        os.environ['FUZION_BLENDER'] = os.path.abspath(args.blender) if os.path.exists(args.blender) else args.blender
    unit_tests(res)
    if args.unit_only:
        c = res.counts()
        print(f"\n{c['pass']} passed, {c['fail']} failed, {c['skip']} skipped")
        return 1 if c['fail'] else 0
    if not (args.blender or args.python) or not args.fuzion_sdk or not args.work:
        ap.error('need --blender or --python, --fuzion-sdk and --work (or --unit-only)')
    if args.run or args.headless:
        args.compile = True
    if args.stand_in_tools and args.run:
        ap.error('--stand-in-tools builds cannot render: use them with --headless, not --run')
    phases = [p for p in args.phases.split(',') if p]
    bad = [p for p in phases if p not in ALL_PHASES]
    if bad:
        ap.error(f'unknown phases {bad}')

    work = os.path.abspath(args.work)
    os.makedirs(work, exist_ok=True)
    fuzion_sdk = os.path.abspath(args.fuzion_sdk)
    original = os.path.abspath(args.original_sdk) if args.original_sdk else None

    print('== SDK checks', flush=True)
    before = make_fuzion_sdk.snapshot(original) if original else None
    stock_sdk = ensure_stock_copy(args, work)
    fuzion_identity(res, fuzion_sdk)
    previous_sdk = os.path.abspath(args.previous_fuzion_sdk) if args.previous_fuzion_sdk else None
    if previous_sdk:
        if os.path.normcase(previous_sdk) == os.path.normcase(fuzion_sdk):
            ap.error('--previous-fuzion-sdk must be another SDK copy than --fuzion-sdk')
        problems = make_fuzion_sdk.verify(previous_sdk)
        res.check('sdk.previous_fuzion_intact_before_run', not problems, 'git status clean; toolchain files present',
                  '; '.join(problems[:10]))
    previous_before = make_fuzion_sdk.snapshot(previous_sdk) if previous_sdk else None

    blender = probe_blender(args, work)
    label = args.label or re.sub(r'[^A-Za-z0-9.]+', '-', ('goo-' if blender['goo'] else 'blender-')
                                 + blender['version_string']).strip('-')
    out_root = os.path.join(work, label)
    os.makedirs(out_root, exist_ok=True)
    print(f"== harness runs ({blender['version_string']}, goo={blender['goo']}) -> {out_root}", flush=True)
    sides = [('fuzion', fuzion_sdk)] + ([('stock', stock_sdk)] if stock_sdk else [])
    reports = {}
    for side, sdk in sides:
        for phase in phases:
            if side == 'stock' and phase in F3_PHASES and phase not in F3_STOCK_PHASES:
                continue  # Shader Info scenes: stock rejects the node; f3_nested is Goo-free
            compile_run = phase not in EXPORT_ONLY_PHASES and not (side == 'stock' and phase in STOCK_EXPORT_ONLY_PHASES)
            reports.setdefault(side, {})[phase] = run_harness(args, sdk, os.path.join(out_root, side), phase,
                                                             compile_run=compile_run)
    if previous_sdk:  # export only
        for phase in [p for p in PREVIOUS_SDK_PHASES if p in phases]:
            reports.setdefault('previous', {})[phase] = run_harness(args, previous_sdk,
                                                                    os.path.join(out_root, 'previous'), phase,
                                                                    compile_run=False)

    print('== checks', flush=True)
    check_exports(res, reports)
    check_c1(res, reports, blender['version'])
    check_c2(res, reports, blender['version'])
    check_c12(res, reports)
    generator = (envmap_compare.generator_identical(stock_sdk, fuzion_sdk) if stock_sdk
                 else (False, 'no stock SDK copy'))
    if stock_sdk:
        # informational: a different generator is no Fuzion failure by itself, but
        # then no radiance-map difference can be put down to cmft's jitter
        res.add('sdk.envmap_generator_identical', 'info',
                ('identical: ' if generator[0] else 'NOT identical, so radiance maps must match byte for byte: ')
                + generator[1])
    check_identical(res, reports, generator, args.cmft_opencl_off)
    if previous_sdk:
        check_previous_fuzion(res, reports, envmap_compare.generator_identical(previous_sdk, fuzion_sdk),
                              args.cmft_opencl_off)
    check_cmft_mode(res, reports, args.cmft_opencl_off)
    check_toon(res, reports)
    check_c23(res, reports)
    check_material_coverage(res, reports)
    check_twirl_export(res, reports)
    perf = check_runtime(res, reports)
    check_c15(res, reports)
    check_max_lights(res, reports)
    check_d15(res, reports)
    check_c10_runtime(res, reports)
    check_iron_loader(args, res, reports, sides, out_root)
    parity = check_parity(args, res, reports, out_root, blender) or {}
    transfer = check_transfer(args, res, reports, out_root, blender)
    if transfer:
        parity['transfer'] = transfer
    check_goo_states(args, res, reports, out_root, blender)
    s2r = check_s2r(args, res, reports, out_root, blender)
    check_shader_info(res, reports, out_root, s2r)
    check_info_groups(res, reports, s2r)
    check_groups_m3(res, reports)
    check_f3(res, reports, blender)
    if s2r:
        parity['s2r'] = s2r
    c18 = check_c18(args, res, reports, out_root, blender)
    if c18:
        parity['c18'] = c18
    check_goo_settings(res, out_root, reports)

    for side, sdk in sides:
        problems = make_fuzion_sdk.verify(sdk)
        res.check(f'sdk.{side}_copy_intact_after_run', not problems, 'git status clean; toolchain files present',
                  '; '.join(problems[:10]))
    if previous_sdk:
        after = make_fuzion_sdk.snapshot(previous_sdk)
        changed = sorted(set(previous_before.items()) ^ set(after.items()))
        problems = make_fuzion_sdk.verify(previous_sdk)
        res.check('sdk.previous_fuzion_unchanged', not changed and not problems,
                  f'{len(after)} files: paths, sizes and mtimes unchanged; git status clean',
                  f'previous Fuzion SDK changed: {changed[:10]} {problems[:5]}')
    if original:
        after = make_fuzion_sdk.snapshot(original)
        changed = sorted(set(before.items()) ^ set(after.items()))
        res.check('sdk.original_unchanged', not changed, f'{len(after)} files: paths, sizes and mtimes unchanged',
                  f'original SDK changed: {changed[:10]}')
    else:
        res.add('sdk.original_unchanged', 'skip', 'no --original-sdk given')
    if not args.run:
        res.add('runtime', 'skip', 'Krom run not requested (needs the complete Kha toolchain and a desktop session)'
                + ('; headless runs above' if args.headless else ''))

    info = {}
    if os.path.isfile(os.path.join(fuzion_sdk, 'FUZION_SDK.json')):
        with open(os.path.join(fuzion_sdk, 'FUZION_SDK.json'), encoding='utf-8') as f:
            info = json.load(f)
    summary = {
        'label': label,
        'date': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'blender': blender,
        'stock_sdk': stock_sdk,
        'fuzion_sdk': fuzion_sdk,
        'previous_fuzion_sdk': previous_sdk,
        'fuzion_commit': info.get('fuzion_commit'),
        'checkout_commit': checkout_commit(),
        'phases': phases,
        'target': args.target,
        'compile': args.compile,
        'run': args.run,
        'headless': args.headless,
        'stand_in_tools': args.stand_in_tools,
        'skip_world_probes': args.skip_world_probes,
        'cmft_opencl_off': args.cmft_opencl_off,
        'counts': res.counts(),
        'fuzion_failures': sum(1 for x in res.cases if x['status'] == 'fail' and not is_stock_case(x['id'])),
        'stock_failures': sum(1 for x in res.cases if x['status'] == 'fail' and is_stock_case(x['id'])),
        'perf': perf,
        'parity': parity,
        'cases': res.cases,
    }
    with open(os.path.join(out_root, 'results.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
    write_junit(os.path.join(out_root, 'junit.xml'), res, label)
    write_markdown(os.path.join(out_root, 'RESULTS.md'), summary, res)
    c = res.counts()
    print(f"\n{c['pass']} passed, {c['fail']} failed, {c['skip']} skipped, "
          f"{c['xfail']} expected failures (known stock defects), {c['info']} informational")
    print(f"Failures on the Fuzion SDK: {summary['fuzion_failures']}; on the stock reference: {summary['stock_failures']}")
    print(f'Results: {os.path.join(out_root, "RESULTS.md")}')
    return 1 if c['fail'] else 0


if __name__ == '__main__':
    sys.exit(main())
