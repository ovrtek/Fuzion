#!/usr/bin/env python3
"""Fuzion Engine - automated regression and parity tests.

Runs the baseline harness (tools/baseline/fuzion_baseline.py) against an
unpatched *stock* copy of ArmorySDK-2026-2 and against the *Fuzion* SDK copy,
with the same Blender / Goo Engine build, and checks:

  unit.*         extension contract, Twirl maths, patch scope, image tools
  sdk.*          the original SDK is unchanged; both copies intact; the Fuzion
                 SDK was built from this checkout's patches and extension
  export.*       Armory's export stage succeeds for every phase on both SDKs
  c1.* / c2.*    the two Blender 4.4 compatibility bugs reproduce on stock
                 and are fixed in Fuzion
  regression.*   for scenes without Goo nodes, Fuzion's exported files are
                 byte-identical to stock's, apart from the files a fix is
                 meant to change; no material node lost support
  npr.twirl.*    the Twirl node is translated by Fuzion (and not by stock)
  parity.twirl.* image comparisons: generated GLSL on a software GPU vs the
                 analytic reference and vs Goo Engine's own node GLSL; Krom
                 capture and Goo Engine render where available
  runtime.*      (--compile/--run) khamake build, Krom start, gameplay probe
                 checks (traits, logic nodes, input, physics, animation,
                 scene switch), frame capture
  perf.*         (--run) frame times, stock vs Fuzion (informational)

    python tools/tests/run_tests.py --blender /path/to/goo-engine \\
        --original-sdk /path/to/ArmorySDK-2026-2 --fuzion-sdk /path/to/FuzionSDK \\
        --work /path/to/test-work [--compile --run] [--goo-render] [--goo-source /path/to/goo-src]

    python tools/tests/run_tests.py --python /venv-with-bpy/bin/python --stock-sdk ... --fuzion-sdk ... --work ...

The original SDK is only read: a stock copy is made from it once
(<work>/stock-sdk, via make_fuzion_sdk.py --stock) and reused afterwards.
Blender runs with an isolated profile inside the work folder.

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
import make_fuzion_sdk  # noqa: E402

ALL_PHASES = ('gameplay_forward', 'gameplay_deferred', 'materials', 'npr_twirl')
# Exported files a Fuzion fix is expected to change in Goo-free scenes.
# C2: the slotted action that stock Armory bakes from the wrong slot.
ALLOWED_GAMEPLAY_DIFFS = (re.compile(r'compiled/Assets/meshes/action_.*AV_Shared_Dodge\.json$'),)
STATUS_RANK = {'accepted': 3, 'accepted_with_warnings': 2, 'unsupported': 1, 'export_exception': 0}


class Results:
    def __init__(self):
        self.cases = []

    def add(self, cid, status, detail=None, data=None):
        assert status in ('pass', 'fail', 'skip', 'info'), status
        self.cases.append({'id': cid, 'status': status, 'detail': detail, 'data': data})
        mark = {'pass': 'PASS', 'fail': 'FAIL', 'skip': 'SKIP', 'info': 'INFO'}[status]
        print(f'  [{mark}] {cid}' + (f' - {detail}' if detail else ''), flush=True)

    def check(self, cid, ok, detail_ok=None, detail_fail=None, data=None):
        self.add(cid, 'pass' if ok else 'fail', detail_ok if ok else detail_fail, data)

    def counts(self):
        c = {'pass': 0, 'fail': 0, 'skip': 0, 'info': 0}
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
    if compile_run and args.compile:
        script_args.append('--compile')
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
        res.add(f'unit.{test.__class__.__name__}.{test._testMethodName}', status, detail)
    # The unit tests install stand-in "arm" modules; drop them again.
    for m in [m for m in sys.modules if m == 'arm' or m.startswith('arm.') or m.startswith('fuzion_armory')]:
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


def check_c1(res, reports, version):
    for phase in [p for p in ('gameplay_forward', 'gameplay_deferred') if p in reports.get('fuzion', {})]:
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
    for phase in [p for p in ('gameplay_forward', 'gameplay_deferred') if p in reports.get('fuzion', {})]:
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


def check_identical(res, reports):
    if 'stock' not in reports:
        return
    for phase in reports['fuzion']:
        st, fz = reports['stock'].get(phase), reports['fuzion'].get(phase)
        if not st or not fz or 'output_hashes' not in st or 'output_hashes' not in fz:
            res.add(f'regression.identical_output.{phase}', 'skip', 'export did not complete on both SDKs')
            continue
        if phase.startswith('gameplay'):
            allowed, why = list(ALLOWED_GAMEPLAY_DIFFS), 'C2 action file'
        elif phase == 'materials':
            allowed, improved = improved_node_files(st, fz)
            why = f'files of newly supported nodes {improved}' if improved else 'none'
        else:  # npr_twirl: everything except the Twirl material and the mesh it shades
            mat = (fz.get('twirl') or {}).get('material', 'NPR_Twirl_Mat')
            allowed = [re.compile(r'compiled/Shaders/' + re.escape(mat) + '_'),
                       re.compile(r'compiled/Assets/meshes/mesh_TwirlPlane\.')]
            why = 'Twirl material and its mesh'
        hs, hf = st['output_hashes'], fz['output_hashes']
        diff = sorted(k for k in set(hs) | set(hf) if hs.get(k) != hf.get(k))
        unexpected = [k for k in diff if not any(p.search(k) for p in allowed)]
        res.check(f'regression.identical_output.{phase}', not unexpected,
                  f'{len(hf)} files compared; differences limited to {why}: {diff or "none"}',
                  f'unexpected differences: {unexpected[:20]}', data={'differences': diff})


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


def compare(ref, test, out_prefix):
    import parity_lib
    return parity_lib.compare_files(ref, test, out_prefix)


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


def check_runtime(res, reports):
    perf = {}
    for side, by_phase in reports.items():
        for phase, rep in by_phase.items():
            for s in (rep or {}).get('steps', []):
                name = s['step']
                if name.startswith(('khamake compile', 'Krom run', 'runtime:')):
                    slug = re.sub(r'[^a-z0-9]+', '_', name.lower().replace('runtime:', '')).strip('_')
                    res.check(f'runtime.{side}.{phase}.{slug}', s['ok'], s.get('detail'), s.get('detail'))
            timings = ((rep or {}).get('run') or {}).get('frame_timings') or \
                (((rep or {}).get('run') or {}).get('probe') or {}).get('frame_timings')
            if timings:
                perf.setdefault(phase, {})[side] = timings
    for phase, sides in perf.items():
        desc = '; '.join(f"{side}: {t.get('frames')} frames, mean {t.get('mean_ms', 0):.2f} ms, "
                         f"p95 {t.get('p95_ms', 0):.2f} ms, max {t.get('max_ms', 0):.2f} ms ({t.get('width')}x{t.get('height')})"
                         for side, t in sorted(sides.items()))
        res.add(f'perf.{phase}', 'info', desc + ' - vsync-limited, informational', data=sides)
    return perf


# --------------------------------------------------------------------------
# Reports.
# --------------------------------------------------------------------------
def write_junit(path, res, label):
    suites = ET.Element('testsuites', name=f'fuzion-{label}')
    groups = {}
    for c in res.cases:
        groups.setdefault(c['id'].split('.')[0], []).append(c)
    for g, cases in groups.items():
        suite = ET.SubElement(suites, 'testsuite', name=f'{label}.{g}', tests=str(len(cases)),
                              failures=str(sum(c['status'] == 'fail' for c in cases)),
                              skipped=str(sum(c['status'] == 'skip' for c in cases)))
        for c in cases:
            tc = ET.SubElement(suite, 'testcase', classname=f'{label}.{g}', name=c['id'])
            if c['status'] == 'fail':
                ET.SubElement(tc, 'failure', message=str(c['detail'] or '')[:1000])
            elif c['status'] == 'skip':
                ET.SubElement(tc, 'skipped', message=str(c['detail'] or '')[:1000])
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
        f"- Fuzion SDK: {summary['fuzion_sdk']} (Fuzion commit {summary.get('fuzion_commit')})",
        f"- Phases: {', '.join(summary['phases'])}; target {summary['target']}; "
        f"compile {summary['compile']}; run {summary['run']}; world probes "
        f"{'off' if summary['skip_world_probes'] else 'on'}",
        f"- Totals: **{c['pass']} passed, {c['fail']} failed, {c['skip']} skipped, {c['info']} informational**",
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
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--blender', help='Blender / Goo Engine executable')
    g.add_argument('--python', help='Python interpreter with the bpy module')
    ap.add_argument('--original-sdk', help='installed ArmorySDK-2026-2 (only read; a stock copy is made from it)')
    ap.add_argument('--stock-sdk', help='existing stock copy (make_fuzion_sdk.py --stock) instead of --original-sdk')
    ap.add_argument('--fuzion-sdk', help='Fuzion SDK copy (make_fuzion_sdk.py)')
    ap.add_argument('--work', help='folder for copies, results and isolated Blender profiles')
    ap.add_argument('--label', help='results subfolder (default: derived from the Blender build)')
    ap.add_argument('--phases', default=','.join(ALL_PHASES), help='comma-separated harness phases')
    ap.add_argument('--target', default='krom', choices=['krom', 'html5'])
    ap.add_argument('--skip-world-probes', action='store_true', help='pass through to the harness (no cmft/kraffiti)')
    ap.add_argument('--compile', action='store_true', help='also compile each gameplay/twirl build with khamake')
    ap.add_argument('--run', action='store_true', help='also run each compiled build in Krom with the probe')
    ap.add_argument('--run-timeout', type=float, default=120.0)
    ap.add_argument('--phase-timeout', type=float, default=3600.0)
    ap.add_argument('--goo-render', action='store_true', help='render a Goo Engine reference of npr_twirl (needs --blender = Goo)')
    ap.add_argument('--goo-source', help='Goo Engine source checkout, for the node-GLSL cross-check')
    ap.add_argument('--gl-python', help='interpreter with moderngl for glsl_exec_check.py (default: this one)')
    ap.add_argument('--unit-only', action='store_true', help='run only the unit tests')
    args = ap.parse_args(argv)

    res = Results()
    print('== unit tests', flush=True)
    unit_tests(res)
    if args.unit_only:
        c = res.counts()
        print(f"\n{c['pass']} passed, {c['fail']} failed, {c['skip']} skipped")
        return 1 if c['fail'] else 0
    if not (args.blender or args.python) or not args.fuzion_sdk or not args.work:
        ap.error('need --blender or --python, --fuzion-sdk and --work (or --unit-only)')
    if args.run:
        args.compile = True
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
            reports.setdefault(side, {})[phase] = run_harness(args, sdk, os.path.join(out_root, side), phase,
                                                             compile_run=phase != 'materials')

    print('== checks', flush=True)
    check_exports(res, reports)
    check_c1(res, reports, blender['version'])
    check_c2(res, reports, blender['version'])
    check_identical(res, reports)
    check_material_coverage(res, reports)
    check_twirl_export(res, reports)
    perf = check_runtime(res, reports)
    parity = check_parity(args, res, reports, out_root, blender) or {}

    for side, sdk in sides:
        problems = make_fuzion_sdk.verify(sdk)
        res.check(f'sdk.{side}_copy_intact_after_run', not problems, 'git status clean; toolchain files present',
                  '; '.join(problems[:10]))
    if original:
        after = make_fuzion_sdk.snapshot(original)
        changed = sorted(set(before.items()) ^ set(after.items()))
        res.check('sdk.original_unchanged', not changed, f'{len(after)} files: paths, sizes and mtimes unchanged',
                  f'original SDK changed: {changed[:10]}')
    else:
        res.add('sdk.original_unchanged', 'skip', 'no --original-sdk given')
    if not args.run:
        res.add('runtime', 'skip', 'compile/run not requested (needs the complete Kha toolchain and a desktop session)')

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
        'fuzion_commit': info.get('fuzion_commit'),
        'phases': phases,
        'target': args.target,
        'compile': args.compile,
        'run': args.run,
        'skip_world_probes': args.skip_world_probes,
        'counts': res.counts(),
        'perf': perf,
        'parity': parity,
        'cases': res.cases,
    }
    with open(os.path.join(out_root, 'results.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
    write_junit(os.path.join(out_root, 'junit.xml'), res, label)
    write_markdown(os.path.join(out_root, 'RESULTS.md'), summary, res)
    c = res.counts()
    print(f"\n{c['pass']} passed, {c['fail']} failed, {c['skip']} skipped, {c['info']} informational")
    print(f'Results: {os.path.join(out_root, "RESULTS.md")}')
    return 1 if c['fail'] else 0


if __name__ == '__main__':
    sys.exit(main())
