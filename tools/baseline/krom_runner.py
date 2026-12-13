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
  the first exception unless the probe's result file has appeared.

It also reads the Haxe classpaths khamake used for a build, to show which
Iron source a build compiled (Iron ships inside the SDK at
armory/Sources/iron; a project's Libraries/iron or Libraries/armory folder
would replace it).

Written for Fuzion; MIT, see docs/PROVENANCE.md.
"""
import os
import re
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


def run(cmd, cwd, log_path, timeout, done_file=None, error_grace=ERROR_GRACE_S, poll=0.25):
    """Runs cmd in cwd with stdout/stderr to log_path. Returns a dict:

    returncode  the process exit code, or a text saying why it was stopped
    stopped     None, or why the runner stopped it
    seconds     wall time
    stderr_txt  <cwd>/stderr.txt (Krom's exception file on Windows)
    """
    os.makedirs(cwd, exist_ok=True)
    stderr_txt = os.path.join(cwd, 'stderr.txt')
    t = time.time()
    stopped = None
    with open(log_path, 'w', encoding='utf-8') as log:
        log.write(' '.join(cmd) + '\n\n')
        log.flush()
        proc = subprocess.Popen(cmd, cwd=cwd, stdout=log, stderr=subprocess.STDOUT)
        first_error = None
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
    return {'returncode': proc.returncode if stopped is None else stopped, 'stopped': stopped,
            'seconds': round(time.time() - t, 1), 'stderr_txt': stderr_txt}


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
