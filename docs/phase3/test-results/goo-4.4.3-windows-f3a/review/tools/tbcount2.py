"""Classify every occurrence of the Python traceback header in exported logs (read-only).
An occurrence is a line that equals 'Traceback (most recent call last):' ("own line")
or ends with it after other output ("embedded", e.g. after a coloured warning).
After it, indented lines (frames, source, carets) are skipped. The first
non-indented line decides: 'Name: ...' or 'Name' with Name ending in Error,
Exception, Exit or Interrupt, after at least one indented line, makes the
traceback complete, of that type. Anything else, or the end of the file, makes
the header incomplete (mid-log or EOF)."""
import re, sys, glob, os, collections
EXC = re.compile(r'^([A-Za-z_][\w.]*(?:Error|Exception|Exit|Interrupt))(?::.*)?$')
HDR = 'Traceback (most recent call last):'
def classify(path):
    with open(path, 'rb') as f:
        lines = f.read().decode('utf-8').replace('\r\n', '\n').split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    c = collections.Counter()
    for i, l in enumerate(lines):
        if HDR not in l:
            continue
        assert l.endswith(HDR), (path, i, l[-80:])
        c['occurrences'] += 1
        c['own_line' if l == HDR else 'embedded'] += 1
        j = i + 1
        while j < len(lines) and lines[j].startswith(' '):
            j += 1
        if j >= len(lines):
            c['incomplete_eof'] += 1
            continue
        m = EXC.match(lines[j])
        if m and j > i + 1:
            c['complete_' + m.group(1)] += 1
        else:
            c['incomplete_midlog'] += 1
    c['depsgraph_post_lines'] = sum('depsgraph_update_post' in l for l in lines)
    return c
if __name__ == '__main__':
    root = sys.argv[1]
    rows = {}
    for p in sorted(glob.glob(os.path.join(root, '*', '*.log'))):
        rows[os.path.relpath(p, root).replace(os.sep, '/')] = classify(p)
    keys = ['occurrences', 'own_line', 'embedded', 'complete_RecursionError', 'incomplete_midlog', 'incomplete_eof', 'depsgraph_post_lines']
    others = sorted({k for c in rows.values() for k in c} - set(keys))
    print('log'.ljust(30), *[k[:12].rjust(12) for k in keys + others])
    tot = collections.defaultdict(collections.Counter)
    for k, c in rows.items():
        tot[k.split('/')[0]].update(c)
        print(k.ljust(30), *[str(c[x]).rjust(12) for x in keys + others])
    for s, c in tot.items():
        print(('TOTAL ' + s).ljust(30), *[str(c[x]).rjust(12) for x in keys + others])
    for x in ('occurrences', 'complete_RecursionError'):
        v = [c[x] for c in rows.values()]
        print(x, 'per log: min', min(v), 'max', max(v))
    bad = [k for k, c in rows.items() if c['occurrences'] != sum(c[x] for x in c if x.startswith(('complete_', 'incomplete_')))]
    print('logs where occurrences != complete + incomplete:', bad)
    pair = [k.split('/', 1)[1] for k in rows if k.startswith('fuzion/')]
    print('fuzion vs previous: rows identical in', sum(rows['fuzion/' + p] == rows['previous/' + p] for p in pair), 'of', len(pair),
          'phases; rows that differ:', [(p, {x: (rows['fuzion/' + p][x], rows['previous/' + p][x]) for x in set(rows['fuzion/' + p]) | set(rows['previous/' + p]) if rows['fuzion/' + p][x] != rows['previous/' + p][x]}) for p in pair if rows['fuzion/' + p] != rows['previous/' + p]])
