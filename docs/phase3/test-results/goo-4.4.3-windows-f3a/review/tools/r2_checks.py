"""Read-only re-derivation of the figures behind report corrections 1, 2, 5 and 9.

Usage: python3 -I r2_checks.py WINDOWS_RESULTS_JSON L440_RESULTS_JSON L4517_RESULTS_JSON G2B_R2_RESULTS_JSON
Opens the four files for reading only and prints to stdout.
"""
import json, re, sys, statistics, collections

W, L44, L45, G2B = (json.load(open(p, encoding='utf-8')) for p in sys.argv[1:5])
RUNS = (('Windows', W), ('Linux 4.4.0', L44), ('Linux 4.5.17', L45))


def cases(R, pfx):
    return [c for c in R['cases'] if c['id'].startswith(pfx)]


print('== Correction 1: A9 regression.previous_fuzion_identical.*')
for name, R in RUNS + (('Gate 2b R2 Windows', G2B),):
    cs = cases(R, 'regression.previous_fuzion_identical.')
    st = collections.Counter(c['status'] for c in cs)
    raw_identical = meta_only = other = 0
    files = collections.Counter()
    fields = collections.Counter()
    for c in cs:
        d = c.get('data') or {}
        diff = d.get('differences') or []
        meta = d.get('envmap_metadata_only') or {}
        extra = [k for k in ('envmap_cmft_jitter', 'envmap_not_explained', 'group_fields_only') if d.get(k)]
        if not diff and not meta and not extra:
            raw_identical += 1
        elif diff and set(diff) == set(meta) and not extra:
            meta_only += 1
            for f, flds in meta.items():
                files[f.rsplit('/', 1)[-1]] += 1
                fields[tuple(sorted(x.replace('Blender:', '') for x in flds))] += 1
        else:
            other += 1
    print(f'{name}: {len(cs)} checks, statuses {dict(st)}; raw byte-identical (no difference) {raw_identical}; '
          f'differing only in JPEG stamp metadata {meta_only}; any other kind {other}')
    if files:
        print('   env-map files with stamp-only differences:', dict(files))
        print('   stamp-field sets that differed:')
        for k, v in fields.most_common():
            print(f'     {v:4d}  {", ".join(k)}')

print()
print('== Correction 2: C27 kinds in A4 cached comparisons (f3.a4.*.c27_recognised)')
for name, R in RUNS:
    cs = cases(R, 'f3.a4.')
    cs = [c for c in cs if c['id'].endswith('.c27_recognised')]
    combos = collections.Counter(json.dumps((c.get('data') or {}).get('counts'), sort_keys=True) for c in cs)
    reported = all(set(((c.get('data') or {}).get('counts') or {})) == {'C27-A', 'C27-B', 'C27-C'} for c in cs)
    text_ok = all(re.search(r'C27-A \d+ .*C27-B \d+ .*C27-C \d+', c['detail']) for c in cs)
    print(f'{name}: {len(cs)} records; all three kinds reported in data {reported}, in text {text_ok}; count sets {dict(combos)}')

print()
print('== Correction 5: A8 signature totals (f3.a8.signature_identity)')
tot = {}
for name, R in RUNS:
    c = cases(R, 'f3.a8.signature_identity')[0]
    m = re.match(r'(\d+) material signatures in (\d+) phases: (\d+) equal .*?, (\d+) \(grouped', c['detail'])
    tot[name] = int(m.group(1))
    print(f'{name}: status {c["status"]}; {m.group(1)} signatures in {m.group(2)} phases; {m.group(3)} equal; {m.group(4)} grouped plus key')
print('differences: Windows - 4.4.0 =', tot['Windows'] - tot['Linux 4.4.0'], '; Windows - 4.5.17 =', tot['Windows'] - tot['Linux 4.5.17'])

print()
print('== Correction 9: A15 Goo-free record on Windows (f3.a15.f3_perf_goofree.batch_off)')
c = cases(W, 'f3.a15.f3_perf_goofree.batch_off')[0]
d = c['data']
for side in ('this', 'previous'):
    s = d[side]
    runs = [r['total'] for r in s['runs']]
    med = statistics.median(runs)
    print(f'{side}: runs (s) {[round(x, 7) for x in runs]}; recomputed median {med!r} s = {med * 1000:.3f} ms; '
          f'recorded total_median {s.get("total_median")!r}')
    for k in s:
        if k not in ('runs',):
            print(f'   {k}: {json.dumps(s[k])[:300]}')
dt = statistics.median([r['total'] for r in d['this']['runs']]) - statistics.median([r['total'] for r in d['previous']['runs']])
print(f'difference of medians: {dt * 1000:.3f} ms; ratio {statistics.median([r["total"] for r in d["this"]["runs"]]) / statistics.median([r["total"] for r in d["previous"]["runs"]]):.4f}')
print('other data keys:', [k for k in d if k not in ('this', 'previous')])
for k in d:
    if k not in ('this', 'previous'):
        print(f'   {k}: {json.dumps(d[k])[:400]}')
print('detail:', c['detail'])
