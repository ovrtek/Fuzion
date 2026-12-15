"""Fuzion Engine - run a Krom build and collect what it reports.

Used by fuzion_baseline.py (run_krom); kept free of Blender so the unit tests
can drive it with a stand-in Krom.

Krom runs in a working folder chosen by the caller (the harness uses a fresh
folder inside the phase results, never the SDK's Krom folder):

* on Windows, Krom (armorcore) writes script exceptions to stderr.txt in its
  working folder, and its console output never reaches a redirected log,
  because Kinc logs with WriteConsoleW; on Linux/macOS exceptions appear in
  stdout as "Trace: <stack>";
* a script exception during start-up leaves Krom running with a frozen
  (often black) window, so the runner stops it ERROR_GRACE_S seconds after
  the first exception unless the probe's result file has appeared;
* a native crash leaves no script exception: its exit code says what
  happened (describe_returncode), and Windows' crash dialog, which would keep
  a crashed Krom open until the timeout, is switched off for the run.

It also reads the Haxe classpaths khamake used for a build, to show which
Iron source a build compiled (Iron ships inside the SDK at
armory/Sources/iron; a project's Libraries/iron or Libraries/armory folder
would replace it).

Provenance: original Fuzion code (docs/PROVENANCE.md).
"""
import json
import os
import re
import signal
import subprocess
import time

# Exceptions Iron raises when JSON scene data reaches typed-array code
# (Fuzion C10, fixed by sdk/patches/0004).
C10_SIGNATURE = re.compile(r'\b(getFloat32|getUint32|getInt16) is not a function')
ERROR_GRACE_S = 10.0


def read_text(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return f.read()
    except OSError:
        return ''


# Windows exit codes (NTSTATUS) of processes that crashed.
NTSTATUS = {
    0xC0000005: 'STATUS_ACCESS_VIOLATION (native crash: invalid memory access)',
    0xC0000374: 'STATUS_HEAP_CORRUPTION (native crash: the heap was corrupted)',
    0xC0000409: 'STATUS_STACK_BUFFER_OVERRUN (native fail-fast: memory corruption detected)',
    0xC00000FD: 'STATUS_STACK_OVERFLOW (native crash)',
    0xC000001D: 'STATUS_ILLEGAL_INSTRUCTION (native crash)',
    0xC0000094: 'STATUS_INTEGER_DIVIDE_BY_ZERO (native crash)',
    0xC0000017: 'STATUS_NO_MEMORY (out of memory)',
    0xC0000135: 'STATUS_DLL_NOT_FOUND (Krom could not start: a DLL is missing)',
    0xC0000142: 'STATUS_DLL_INIT_FAILED (Krom could not start)',
    0xC000013A: 'STATUS_CONTROL_C_EXIT (stopped with Ctrl+C or by closing the console)',
    0xE06D7363: 'unhandled C++ exception (native crash)',
    0x80000003: 'STATUS_BREAKPOINT (native crash: breakpoint or abort)',
    0x40010004: 'DBG_TERMINATE_PROCESS (terminated)',
}


def describe_returncode(rc):
    """A readable account of how Krom ended: 0, a Windows crash code, a POSIX
    signal, another exit code, or the runner's own reason for stopping it."""
    if isinstance(rc, str):
        return rc
    if rc is None:
        return 'no exit code (still running?)'
    if rc == 0:
        return 'exit code 0 (Krom quit normally)'
    if -128 < rc < 0 and os.name != 'nt':  # POSIX: killed by a signal
        try:
            return f'killed by signal {signal.Signals(-rc).name}'
        except ValueError:
            return f'killed by signal {-rc}'
    u = rc & 0xFFFFFFFF
    if u in NTSTATUS:
        return f'exit code 0x{u:08X} {NTSTATUS[u]}'
    if u >= 0xC0000000:
        return f'exit code 0x{u:08X} (a Windows native crash code)'
    return f'exit code {rc}'


def crashed(rc):
    """True when the exit code is a native crash (not a normal exit or the runner's stop)."""
    if isinstance(rc, str) or rc is None or rc == 0:
        return False
    if -128 < rc < 0 and os.name != 'nt':
        return -rc in (signal.SIGSEGV, signal.SIGABRT, signal.SIGBUS, signal.SIGILL, signal.SIGFPE)
    return (rc & 0xFFFFFFFF) >= 0xC0000000 or (rc & 0xFFFFFFFF) in NTSTATUS


def no_crash_dialogs():
    """Windows: makes processes started from now on terminate on a crash
    instead of waiting in Windows' crash dialog (the error mode is
    inherited). Returns the previous mode for restore_error_mode, or None."""
    if os.name != 'nt':
        return None
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        SEM_FAILCRITICALERRORS, SEM_NOGPFAULTERRORBOX, SEM_NOOPENFILEERRORBOX = 0x1, 0x2, 0x8000
        old = k32.SetErrorMode(0)
        k32.SetErrorMode(old | SEM_FAILCRITICALERRORS | SEM_NOGPFAULTERRORBOX | SEM_NOOPENFILEERRORBOX)
        return old
    except Exception:
        return None


def restore_error_mode(old):
    if old is None or os.name != 'nt':
        return
    try:
        import ctypes
        ctypes.windll.kernel32.SetErrorMode(old)
    except Exception:
        pass


def read_json(path):
    """The JSON in path, or None when it is missing or unreadable (a run
    that ended mid-write can leave a partial file)."""
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


# GPU identification needs Windows' counters and DXGI (gpu_info.sample); the
# unit tests switch it on elsewhere with a stand-in sampler.
GPU_SAMPLING = os.name == 'nt'


def run(cmd, cwd, log_path, timeout, done_file=None, error_grace=ERROR_GRACE_S, poll=0.25, gpu_sample_after=None,
        gpu_sample_ready=None):
    """Runs cmd in cwd with stdout/stderr to log_path. Returns a dict:

    returncode  the process exit code, or a text saying why it was stopped
    stopped     None, or why the runner stopped it
    seconds     wall time
    stderr_txt  <cwd>/stderr.txt (Krom's exception file on Windows)
    gpu         (Windows, with gpu_sample_after) which adapter the process
                rendered on (gpu_info.sample), sampled that many seconds after
                it started or, with gpu_sample_ready, as soon as
                gpu_sample_ready() is true (e.g. the probe's frame-time window
                has opened; gpu_sample_after is then the longest wait).
                window_open_at_end says whether gpu_sample_ready() was still
                true when the sample ended. None elsewhere.
    """
    os.makedirs(cwd, exist_ok=True)
    stderr_txt = os.path.join(cwd, 'stderr.txt')
    t = time.time()
    stopped = None
    with open(log_path, 'w', encoding='utf-8') as log:
        log.write(' '.join(cmd) + '\n\n')
        log.flush()
        old_mode = no_crash_dialogs()
        try:
            proc = subprocess.Popen(cmd, cwd=cwd, stdout=log, stderr=subprocess.STDOUT)
        finally:
            restore_error_mode(old_mode)
        first_error = None
        gpu = {}
        sampler = None
        if gpu_sample_after is not None and GPU_SAMPLING:
            import threading
            import gpu_info

            def take_sample():
                if gpu_sample_ready is None:
                    time.sleep(gpu_sample_after)
                    trigger = f'{gpu_sample_after:g} s after start'
                else:
                    while proc.poll() is None and not gpu_sample_ready() and time.time() - t < gpu_sample_after:
                        time.sleep(0.1)
                    trigger = 'window open' if gpu_sample_ready() else f'window not open after {gpu_sample_after:g} s'
                if proc.poll() is not None:
                    gpu.update({'pid': proc.pid, 'trigger': trigger, 'alive_throughout': False,
                                'errors': ['Krom ended before the GPU sample started']})
                    return
                started = round(time.time() - t, 1)
                info = gpu_info.sample(proc.pid, alive=lambda: proc.poll() is None)
                info.update({'trigger': trigger, 'started_s': started, 'ended_s': round(time.time() - t, 1)})
                if gpu_sample_ready is not None:
                    info['window_open_at_end'] = bool(gpu_sample_ready())
                gpu.update(info)
            sampler = threading.Thread(target=take_sample, daemon=True)
            sampler.start()
        while proc.poll() is None:
            now = time.time()
            if now - t > timeout:
                stopped = f'stopped after the {timeout:.0f} s timeout'
                break
            if first_error is None and os.path.isfile(stderr_txt) and os.path.getsize(stderr_txt) > 0:
                first_error = now
            if first_error is not None and now - first_error > error_grace and \
                    not (done_file and os.path.isfile(done_file)):
                stopped = f'stopped {error_grace:.0f} s after a script exception'
                break
            time.sleep(poll)
        if proc.poll() is None:
            proc.kill()
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                pass
        if sampler is not None:
            sampler.join(timeout=90)
    return {'returncode': proc.returncode if stopped is None else stopped, 'stopped': stopped,
            'seconds': round(time.time() - t, 1), 'stderr_txt': stderr_txt,
            'gpu': (dict(gpu) or None) if sampler is not None else None}


def script_errors(log_path, stderr_txt):
    """Script exceptions Krom reported: stderr.txt (Windows) and "Trace: " lines (stdout)."""
    traces = '\n'.join(ln for ln in read_text(log_path).splitlines() if ln.startswith('Trace: '))
    return '\n'.join(x for x in (read_text(stderr_txt).strip(), traces) if x).strip()


def probe_lines(log_path, probe_log):
    """FUZION_PROBE lines: from the probe's own log file if it wrote one (it
    holds every line the game logged), else from stdout."""
    text = read_text(probe_log)
    source = text if text.strip() else read_text(log_path)
    return [ln for ln in source.splitlines() if 'FUZION_PROBE' in ln]


# Kha reports a failed asset load only through trace(), e.g.
#   Sources/iron/data/Data.hx:510: {
#   	url : Ground_Mat_data.json,
#   	error : Could not load blob(s)
#   }
# and the load's callback never runs, so a missing file stalls scene loading
# without a script exception.
ASSET_ERROR = re.compile(r'url\s*:\s*(.*?),\s*\n\s*error\s*:\s*(Could not load[^\n]*)')


ERROR_LINE = re.compile(r'\b[A-Za-z]*(Error|Exception)\b')


def first_error_line(text):
    """The line that names the error in an exception text, else its first line.

    A script exception's text can start with a location and the source line
    (Node.js prints "krom.js:5152", the line, a caret, then the error), so
    the first line alone does not say what went wrong."""
    lines = [ln.strip() for ln in (text or '').splitlines() if ln.strip()]
    return next((ln for ln in lines if ERROR_LINE.search(ln) and not ln.startswith('at ')), lines[0] if lines else '')


def asset_errors(text):
    """[(url, error)] for every failed Kha asset load in a log text."""
    return [(m.group(1).strip(), m.group(2).strip()) for m in ASSET_ERROR.finditer(text or '')]


def last_lines(path, n=5):
    """The last n non-empty lines of a text file."""
    return [ln for ln in read_text(path).splitlines() if ln.strip()][-n:]


def hxml_classpaths(hxml_path):
    """The -cp entries of a khamake-written project-<system>.hxml, as absolute
    paths (khamake writes relative entries relative to the hxml's folder).
    None when the file is missing."""
    if not os.path.isfile(hxml_path):
        return None
    base = os.path.dirname(os.path.abspath(hxml_path))
    out = []
    for line in read_text(hxml_path).splitlines():
        line = line.strip()
        if line.startswith('-cp '):
            p = line[4:].strip()
            out.append(os.path.normpath(p if os.path.isabs(p) else os.path.join(base, p)))
    return out


def same_path(a, b):
    return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def module_sources(classpaths, module_rel):
    """Every classpath that contains module_rel (e.g. 'iron/data/WorldData.hx')."""
    return [cp for cp in classpaths if os.path.isfile(os.path.join(cp, *module_rel.split('/')))]


IRON_MODULES = ('iron/data/WorldData.hx', 'iron/data/Data.hx')


def iron_source(hxml_path, sdk):
    """Which folder each Iron data module was compiled from, and whether that is
    <sdk>/armory/Sources and nothing else."""
    cps = hxml_classpaths(hxml_path)
    expected = os.path.normpath(os.path.join(sdk, 'armory', 'Sources'))
    if cps is None:
        return {'hxml': hxml_path, 'found': False, 'expected': expected, 'ok': False}
    found = {m: module_sources(cps, m) for m in IRON_MODULES}
    ok = all(len(v) == 1 and same_path(v[0], expected) for v in found.values())
    return {'hxml': hxml_path, 'found': True, 'expected': expected, 'modules': found, 'ok': ok,
            'classpaths': cps, 'kha_sources': module_sources(cps, KHA_MODULE)}


# Armory uses a Kha folder inside the project instead of <SDK>/Kha when there is
# one (arm.utils.get_kha_path); recorded for information.
KHA_MODULE = 'kha/System.hx'


# What a capture must show (fuzion_baseline 'runtime: frame captured' and
# 'runtime: state <name>'); kept here, free of Blender, for the unit tests.
SAME_IMAGE_MAX_PCT = 0.1  # below this share of differing pixels two captures count as the same image


def readback_test_passed(diag):
    """The probe's read-back self-test (a known colour drawn and read back):
    True only when it ran and returned exactly what was drawn."""
    t = (diag or {}).get('readback_test') or {}
    return bool(t.get('expected_rgba')) and list(t.get('got') or []) == list(t['expected_rgba'])


def frame_captured_verdict(captured, diag, uniform_expected):
    """(passed, note) for 'runtime: frame captured'. A uniform frame fails
    (nothing rendered, or nothing read back) unless the scene declares one
    (the C20 open views: only the World in view of an orthographic camera)
    and the read-back self-test returned its colour exactly, which shows
    that read-back works. note: None, or why the verdict differs from the
    plain rule."""
    diag = diag or {}
    if not captured:
        return False, None
    if not diag.get('uniform'):
        return True, None
    if not uniform_expected:
        return False, None
    if not readback_test_passed(diag):
        return False, ('this scene expects a uniform frame, but the read-back self-test did not return its '
                       'colour, so the read-back cannot be trusted')
    return True, ('a uniform frame, as this scene expects (only the World in view of an orthographic camera), '
                  'and the read-back self-test returned its colour')


def state_image_verdict(changed_pct, expectation=None):
    """(passed, text) for a state's capture against the authored one.
    Default: the state must change the image (at least SAME_IMAGE_MAX_PCT %
    of pixels). expectation 'same_as_authored' (declared by the scene): it
    must not. The scene may give its reason as {'expect': 'same_as_authored',
    'why': ...}; the bare string is C20's open views (an orthographic camera
    moved along its own plane with only the World in view)."""
    why = 'the viewing direction is unchanged'
    if isinstance(expectation, dict):
        why = expectation.get('why') or why
        expectation = expectation.get('expect')
    if expectation == 'same_as_authored':
        if changed_pct >= SAME_IMAGE_MAX_PCT:
            return False, (f'{changed_pct:.3f}% of pixels differ from the authored capture; this state is expected '
                           f'to show the same image ({why})')
        return True, f'{changed_pct:.3f}% of pixels changed: the same image as authored, as expected ({why})'
    if expectation is not None:
        raise ValueError(f'unknown state image expectation {expectation!r}')
    if changed_pct < SAME_IMAGE_MAX_PCT:
        return False, f'the capture is identical to the authored one ({changed_pct:.3f}% of pixels differ)'
    return True, f'{changed_pct:.1f}% of pixels changed'
