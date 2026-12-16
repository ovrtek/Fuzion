#!/usr/bin/env python3
"""Read-only scan of Blender logs for Python errors (H11 step S0, and the
trial of the S4 design: docs/phase3/H11_DIAGNOSTIC_PLAN.md).

  python3 h11_log_scan.py --root <results folder or log> [...] --out <report.json>

It reads every *.log under each --root and writes one JSON report (and prints
a table). It never writes inside --root; --out must lie outside every root.
Investigation only: it is not part of the test suite.

What it classifies (the S4 design):
  - a block starts at a line `Error in bpy.app.handlers.<name>[<i>]:` and
    holds the traceback, the C-level `object ...` dump and `lost sys.stderr`
    lines that follow it;
  - H11 (known): a depsgraph_update_post block whose traceback frames are
    all in Goo Engine's goo_engine_light_groups.py; also one whose only
    detail is a RecursionError or MemoryError dump, or that has no detail at
    all, but only in a log that has at least one traceback through Goo's
    script (otherwise it is UNATTRIBUTED: nothing shows where it failed);
  - any other handler block, and any `Traceback` outside a handler block, is
    UNKNOWN: a future harness check would fail on it;
  - `lost sys.stderr` and headers without detail are counted on their own,
    because they mean messages were lost and the counts are a lower bound.

Each log is also labelled from its path (the harness writes
<results>/<goo-...>/{fuzion,stock,previous}/<phase>.log and Goo render logs
named *goo_render.log), and the position of its first handler error relative
to Blender's render progress lines (`Fra:`, flushed as they are printed) is
recorded: before the first render, between renders, or after the last.
"""
import argparse
import json
import os
import re
import sys

HEADER = re.compile(r'^Error in bpy\.app\.handlers\.(\w+)\[(\d+)\]:')
GROUP_PHASE = re.compile(r'(group|info_session|info_fallback)')


def classify_path(path, assume=None):
    """Only the file name and its own folder count (the harness writes
    <results>/<goo-...>/{fuzion,stock,previous}/<phase>.log, and Goo render
    logs <results>/<goo-...>/parity/.../*goo_render.log)."""
    parts = [p.lower() for p in re.split(r'[\\/]', path)]
    name, parent = parts[-1], parts[-2] if len(parts) > 1 else ''
    kind = {'fuzion': 'fuzion_sdk', 'stock': 'stock_sdk', 'previous': 'previous_sdk'}.get(parent, assume or 'other')
    if 'goo_render' in name:
        kind = 'goo_render'
    phase = name[:-4] if name.endswith('.log') else name
    return kind, phase, bool(GROUP_PHASE.search(phase))


def scan_text(text):
    lines = text.splitlines()
    is_blender = any(l.startswith('Blender ') for l in lines[:5]) or any(
        HEADER.match(l) or l.startswith('Fra:') or l.startswith('[fuzion-baseline]') for l in lines)
    blocks, unknown_tracebacks = [], []
    i = 0
    in_block = set()
    while i < len(lines):
        m = HEADER.match(lines[i])
        if not m:
            i += 1
            continue
        start = i
        j = i + 1
        body = []
        while j < len(lines) and not HEADER.match(lines[j]):
            l = lines[j]
            if (l.startswith('Traceback') or l.startswith('  ') or l.startswith('object ') or
                    l.strip() == 'lost sys.stderr' or re.match(r'^\w*(Error|Exception)\b', l)):
                body.append(l)
                j += 1
            else:
                break
        in_block.update(range(start, j))
        frames = [l for l in body if l.startswith('  File ')]
        exc = next((l.split(':', 1)[0] for l in body if re.match(r'^\w*(Error|Exception)\b', l)), None)
        dumped = next((l.split(':', 1)[1].strip() for l in body if l.startswith('object type name')), None)
        blk = {'line': start + 1, 'handler': m.group(1), 'index': int(m.group(2)),
               'traceback': any(l.startswith('Traceback') for l in body), 'exception': exc or dumped,
               'lost_stderr': any(l.strip() == 'lost sys.stderr' for l in body),
               'no_detail': not body,
               'goo_frames': bool(frames) and all('goo_engine_light_groups.py' in f for f in frames),
               'last_frame': frames[-1].strip() if frames else None}
        if m.group(1) == 'depsgraph_update_post' and blk['goo_frames']:
            blk['class'] = 'H11'
        elif m.group(1) == 'depsgraph_update_post' and (
                blk['no_detail'] or (not frames and (exc or dumped) in ('RecursionError', 'MemoryError'))):
            blk['class'] = 'H11?'  # nothing to attribute it by; settled below
        else:
            blk['class'] = 'UNKNOWN'
        blocks.append(blk)
        i = j
    # A block with no traceback cannot show where it failed. It counts as H11
    # only in a log that also has a traceback through Goo's script; anywhere
    # else it is UNATTRIBUTED, and a check would fail on it.
    goo_seen = any(b['class'] == 'H11' for b in blocks)
    for b in blocks:
        if b['class'] == 'H11?':
            b['class'] = 'H11' if goo_seen else 'UNATTRIBUTED'
    for k, l in enumerate(lines):
        if l.startswith('Traceback') and k not in in_block:
            tail = next((lines[t] for t in range(k + 1, min(k + 60, len(lines)))
                         if re.match(r'^\w*(Error|Exception)\b', lines[t])), None)
            unknown_tracebacks.append({'line': k + 1, 'exception': tail})
    fra = [k for k, l in enumerate(lines) if l.startswith('Fra:')]
    first = blocks[0]['line'] - 1 if blocks else None
    if first is None:
        when = None
    elif not fra:
        when = 'no render in log'
    elif first < fra[0]:
        when = 'before the first render'
    elif first > fra[-1]:
        when = 'after the last render'
    else:
        when = 'between renders'
    counts = {}
    for b in blocks:
        key = f"{b['handler']}[{b['index']}] {b['class']}"
        counts[key] = counts.get(key, 0) + 1
    return {
        'blender_log': is_blender,
        'handler_errors': len(blocks),
        'h11_blocks': sum(b['class'] == 'H11' for b in blocks),
        'unknown_blocks': sum(b['class'] == 'UNKNOWN' for b in blocks),
        'unattributed_blocks': sum(b['class'] == 'UNATTRIBUTED' for b in blocks),
        'by_handler': counts,
        'recursion_errors': sum(b['exception'] == 'RecursionError' for b in blocks),
        'memory_errors': sum(b['exception'] == 'MemoryError' for b in blocks),
        'lost_sys_stderr': sum(b['lost_stderr'] for b in blocks),
        'headers_without_detail': sum(b['no_detail'] for b in blocks),
        'tracebacks_outside_handlers': unknown_tracebacks,
        'first_error_vs_renders': when,
        'unknown_examples': [b for b in blocks if b['class'] in ('UNKNOWN', 'UNATTRIBUTED')][:5],
    }


SELF_TEST = {
    # name: (log text, expected {field: value})
    'clean log': ('Blender 4.4.3\n[fuzion-baseline] OK   Armory export_data\n',
                  {'handler_errors': 0, 'h11_blocks': 0, 'unknown_blocks': 0, 'tracebacks_outside_handlers': 0}),
    'H11, Goo frames': ('Blender 4.4.3\nError in bpy.app.handlers.depsgraph_update_post[0]:\n'
                        'Traceback (most recent call last):\n'
                        '  File "C:\\x\\4.4\\scripts\\startup\\goo_engine_light_groups.py", line 100, in sync_dg_handler\n'
                        '    sync_light_groups()\n'
                        '  File "C:\\x\\4.4\\scripts\\startup\\goo_engine_light_groups.py", line 30, in map_bits\n'
                        'RecursionError: maximum recursion depth exceeded while calling a Python object\n',
                        {'handler_errors': 1, 'h11_blocks': 1, 'unknown_blocks': 0, 'recursion_errors': 1}),
    'H11, dump only and no detail beside a Goo traceback': ('Blender 4.4.3\n'
                                     'Error in bpy.app.handlers.depsgraph_update_post[0]:\n'
                                     'Traceback (most recent call last):\n'
                                     '  File "C:\\x\\4.4\\scripts\\startup\\goo_engine_light_groups.py", line 25, in set_bit\n'
                                     'RecursionError: maximum recursion depth exceeded\n'
                                     'Error in bpy.app.handlers.depsgraph_update_post[1]:\n'
                                     'object address  : 0x1\nobject refcount : 1\nobject type     : 0x2\n'
                                     'object type name: MemoryError\nobject repr     : \nlost sys.stderr\n'
                                     'Error in bpy.app.handlers.depsgraph_update_post[0]:\n',
                                     {'handler_errors': 3, 'h11_blocks': 3, 'lost_sys_stderr': 1,
                                      'headers_without_detail': 1, 'memory_errors': 1, 'unattributed_blocks': 0}),
    'dump only and no detail, no Goo traceback': ('Blender 4.4.3\nError in bpy.app.handlers.depsgraph_update_post[1]:\n'
                                                  'object type name: MemoryError\nlost sys.stderr\n'
                                                  'Error in bpy.app.handlers.depsgraph_update_post[0]:\n',
                                                  {'handler_errors': 2, 'h11_blocks': 0, 'unattributed_blocks': 2}),
    'other module in depsgraph handler': ('Blender 4.4.3\nError in bpy.app.handlers.depsgraph_update_post[1]:\n'
                                          'Traceback (most recent call last):\n'
                                          '  File "C:\\sdk\\armory\\blender\\arm\\handlers.py", line 61, in on_depsgraph_update_post\n'
                                          "KeyError: 'bpy_prop_collection[key]: key \"Arm\" not found'\n",
                                          {'handler_errors': 1, 'h11_blocks': 0, 'unknown_blocks': 1}),
    'RecursionError in another module': ('Blender 4.4.3\nError in bpy.app.handlers.depsgraph_update_post[1]:\n'
                                         'Traceback (most recent call last):\n'
                                         '  File "C:\\sdk\\armory\\blender\\arm\\handlers.py", line 39, in on_depsgraph_update_post\n'
                                         'RecursionError: maximum recursion depth exceeded\n',
                                         {'h11_blocks': 0, 'unknown_blocks': 1}),
    'other handler list': ('Blender 4.4.3\nError in bpy.app.handlers.load_post[0]:\nTraceback (most recent call last):\n'
                           '  File "x.py", line 1, in f\nValueError: boom\n',
                           {'handler_errors': 1, 'h11_blocks': 0, 'unknown_blocks': 1}),
    'ordinary traceback': ('Blender 4.4.3\nTraceback (most recent call last):\n  File "x.py", line 3, in <module>\n'
                           'ZeroDivisionError: division by zero\n',
                           {'handler_errors': 0, 'tracebacks_outside_handlers': 1}),
}


def self_test():
    bad = 0
    for name, (text, want) in SELF_TEST.items():
        got = scan_text(text)
        got['tracebacks_outside_handlers'] = len(got['tracebacks_outside_handlers'])
        diff = {k: (got[k], v) for k, v in want.items() if got[k] != v}
        print(('ok  ' if not diff else 'FAIL') + f' {name}' + (f': {diff}' if diff else ''))
        bad += bool(diff)
    return 1 if bad else 0


def main(argv):
    if argv == ['--self-test']:
        sys.exit(self_test())
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--root', action='append', required=True, help='results folder or one log (repeatable)')
    ap.add_argument('--out', required=True, help='report JSON (outside every --root)')
    ap.add_argument('--assume-kind', help='label for logs outside a fuzion/stock/previous folder (e.g. fuzion_sdk)')
    args = ap.parse_args(argv)
    roots = [os.path.abspath(r) for r in args.root]
    out = os.path.abspath(args.out)
    for r in roots:
        base = r if os.path.isdir(r) else os.path.dirname(r)
        if os.path.commonpath([out, base]) == base:
            raise SystemExit(f'--out must not be inside {base}')
    files = []
    for r in roots:
        if os.path.isfile(r):
            files.append(r)
            continue
        for d, dirs, fs in os.walk(r):
            dirs.sort()
            files += [os.path.join(d, f) for f in sorted(fs) if f.lower().endswith('.log')]
    report = {'roots': roots, 'logs': []}
    for p in files:
        with open(p, 'rb') as f:  # read only
            text = f.read().decode('utf-8', errors='replace')
        res = scan_text(text)
        if not res['blender_log']:
            continue
        kind, phase, groups = classify_path(p, args.assume_kind)
        res.update({'path': p, 'kind': kind, 'phase': phase, 'group_scene': groups})
        report['logs'].append(res)
    tot = {}
    for r in report['logs']:
        t = tot.setdefault((r['kind'], r['group_scene']), {'logs': 0, 'with_h11': 0, 'handler_errors': 0,
                                                            'unknown': 0, 'unattributed': 0, 'lost_sys_stderr': 0,
                                                            'no_detail': 0, 'tracebacks_outside': 0})
        t['logs'] += 1
        t['with_h11'] += bool(r['h11_blocks'])
        t['handler_errors'] += r['handler_errors']
        t['unknown'] += r['unknown_blocks']
        t['unattributed'] += r['unattributed_blocks']
        t['lost_sys_stderr'] += r['lost_sys_stderr']
        t['no_detail'] += r['headers_without_detail']
        t['tracebacks_outside'] += len(r['tracebacks_outside_handlers'])
    report['totals'] = [{'kind': k, 'group_scene': g, **v} for (k, g), v in sorted(tot.items())]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=1)
    print('| Log kind | Light-group scene | Blender logs | Logs with H11 | Handler errors | Unknown | Unattributed | '
          'lost sys.stderr | Headers without detail | Tracebacks outside handlers |')
    print('|---|---|---:|---:|---:|---:|---:|---:|---:|---:|')
    for t in report['totals']:
        print(f"| {t['kind']} | {'yes' if t['group_scene'] else 'no'} | {t['logs']} | {t['with_h11']} | "
              f"{t['handler_errors']} | {t['unknown']} | {t['unattributed']} | {t['lost_sys_stderr']} | "
              f"{t['no_detail']} | {t['tracebacks_outside']} |")
    print(f'report: {out}')


if __name__ == '__main__':
    main(sys.argv[1:])
