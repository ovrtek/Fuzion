"""Independent read-only analysis of the F3-A Windows results (sanitized review ZIP, extracted) against the committed
section 6 groups, the accepted corrected Linux full suites (F3A-11) and the accepted gate 2b Windows R2 run."""
import collections, json, re, sys
RV = '/tmp/claude-0/s/417775232687/scratchpad/f3a-win/review'
S = '/tmp/claude-0/s/417775232687/scratchpad'
W = json.load(open(f'{RV}/in/results.json'))
L = {'4.4.0': json.load(open(f'{S}/f3a11/full3-44/blender-4.4.0/results.json')),
     '4.5.17': json.load(open(f'{S}/f3a11/full3-45/blender-4.5.17-LTS/results.json'))}
G2 = json.load(open('/home/user/Fuzion/docs/phase3/test-results/goo-4.4.3-windows-si-2b-r2/results.json'))
out = []
P = out.append

def groups():
    g = [('F3 sub-runs, this SDK', r'^f3\.fuzion\.[^.]+\.subruns$', 12, 'pass'),
         ('F3 sub-runs, previous SDK', r'^f3\.previous\.[^.]+\.subruns$', 12, 'pass'),
         ('F3 sub-run, stock (f3_nested)', r'^f3\.stock\.f3_nested\.subruns$', 1, 'pass'),
         ('Patch 0018 hooks, this SDK', r'^f3\.fuzion\.[^.]+\.hooks$', 10, 'pass'),
         ('A1 reproduction, previous SDK', r'^f3\.a1\.previous\.shift_cached_stale$', 1, 'pass'),
         ('A3 reproduction, hooks off', r'^f3\.a3\.shift_cached_stale$', 1, 'pass'),
         ('A10a sharing, previous SDK', r'^f3\.a10a\.previous_sharing$', 1, 'pass'),
         ('A10b reproduction, previous SDK', r'^f3\.a10b\.previous\.shift_cached_stale$', 1, 'pass'),
         ('A10b-ctl reproduction', r'^f3\.a10b_ctl\.shift_cached_stale$', 1, 'pass'),
         ('A10c reproduction, previous SDK', r'^f3\.a10c\.previous\.shift_cached_stale$', 1, 'pass')]
    for a in ('a2', 'a7', 'a8', 'a10a', 'a10b', 'a10b_ctl', 'a10c', 'a11b', 'oracle'):
        g.append((f'F3 {a} checks', rf'^f3\.{a}\.', 0, 'pass,info'))
    g.append(('A5 live-patch, retained cache', r'^f3\.a5\.[^.]+\.retained_cache$', 3, 'pass'))
    g.append(('A15 timing records', r'^f3\.a15\.', 3, 'info'))
    for fmt in ('json', 'binary'):
        g.append((f'A4 {fmt} steps', rf'^f3\.a4\.{fmt}\.steps$', 1, 'pass'))
        g.append((f'A4 {fmt} correct', rf'^f3\.a4\.{fmt}\.[^.]+\.correct$', 19, 'pass'))
        for k in ('comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file'):
            g.append((f'A4 {fmt} {k}', rf'^f3\.a4\.{fmt}\.[^.]+\.{k}$', 18, 'pass'))
        for k in ('raw_byte_identity', 'c27_recognised'):
            g.append((f'A4 {fmt} {k}', rf'^f3\.a4\.{fmt}\.[^.]+\.{k}$', 18, 'info'))
    g += [('A6 steps', r'^f3\.a6\.steps$', 1, 'pass'), ('A6 comparison', r'^f3\.a6\.[^.]+\.comparison$', 7, 'pass'),
          ('A6 no_shader_rewrite', r'^f3\.a6\.[^.]+\.no_shader_rewrite$', 6, 'pass'), ('A6 c27_stability', r'^f3\.a6\.c27_stability$', 1, 'pass'),
          ('C27 negative controls, per step', r'^f3\.c27\.controls\.(fuzion|previous|stock)\.', 0, 'pass'),
          ('C27 controls coverage', r'^f3\.c27\.controls\.coverage$', 1, 'pass'),
          ('C27 previous_stale_detected', r'^f3\.c27\.previous_stale_detected$', 1, 'pass'),
          ('A9 previous-SDK identity', r'^regression\.previous_fuzion_identical\.', 0, 'pass')]
    for k in ('original_unchanged', 'fuzion_copy_intact_after_run', 'previous_fuzion_intact_before_run', 'previous_fuzion_unchanged',
              'cmft_mode', 'fuzion_extension_current', 'fuzion_built_from_these_patches'):
        g.append((f'sdk.{k}', rf'^sdk\.{k}$', 1, 'pass'))
    return g

def check_groups(d, label):
    cs = d['cases']; probs = []; rows = []; ids = {}
    for name, rx, want, allowed in groups():
        ok = allowed.split(','); r = re.compile(rx)
        m = [c for c in cs if r.search(c['id'])]
        wrong = [c for c in m if c['status'] not in ok]
        cnt = (len(m) == want) if want else (len(m) >= 1)
        res = 'OK' if m and cnt and not wrong else 'NOT OK'
        if res != 'OK': probs.append(name)
        rows.append((name, len(m), want or '>=1', allowed, res)); ids[name] = [c['id'] for c in m]
    # A4 step names one to one; A6 relations
    for fmt in ('json', 'binary'):
        allst = [i.split('.')[3] for i in ids[f'A4 {fmt} correct']]
        cached = [s for s in allst if s != 'fresh']
        if 'fresh' not in allst: probs.append(f'A4 {fmt}: no fresh')
        for k in ('comparison', 'shader_content', 'no_unexpected_difference', 'fixture', 'dimensions', 'scene_file', 'raw_byte_identity', 'c27_recognised'):
            have = [i.split('.')[3] for i in ids[f'A4 {fmt} {k}']]
            if sorted(have) != sorted(cached): probs.append(f'A4 {fmt} {k} steps differ')
    cmp_ = [i.split('.')[2] for i in ids['A6 comparison']]; nsr = [i.split('.')[2] for i in ids['A6 no_shader_rewrite']]
    if [s for s in nsr if s not in cmp_]: probs.append('A6 no_shader_rewrite without comparison')
    if 'fresh' in cmp_: probs.append('A6 comparison includes fresh')
    p = [c for c in cs if c['id'] == 'sdk.fuzion_built_from_these_patches']
    if len(p) != 1 or '17 patches' not in str(p[0]['detail']): probs.append('17 patches')
    return rows, probs, ids

# --- 1. header and totals
P('== 1. Run header and totals (Windows)')
for k in ('label', 'date', 'fuzion_sdk', 'previous_fuzion_sdk', 'stock_sdk', 'fuzion_commit', 'checkout_commit', 'target', 'compile', 'run',
          'headless', 'stand_in_tools', 'skip_world_probes', 'cmft_opencl_off', 'counts', 'fuzion_failures', 'stock_failures'):
    P(f'  {k}: {W[k]}')
P(f"  blender: {W['blender']}")
cs = W['cases']
st = collections.Counter(c['status'] for c in cs)
P(f'  cases {len(cs)}; statuses recount {dict(st)}; equals counts: {all(st.get(k, 0) == v for k, v in W["counts"].items()) and set(st) <= set(W["counts"])}')
P(f"  duplicate ids: {len(cs) - len({c['id'] for c in cs})}; FAIL ids: {[c['id'] for c in cs if c['status'] == 'fail']}")
P(f"  skips: {[(c['id'], c['detail']) for c in cs if c['status'] == 'skip']}")
P(f"  phases listed: {len(W['phases'])}")

# --- 2. committed section 6 groups, recomputed
P('\n== 2. The 56 required groups of committed section 6, recomputed here in Python')
for lab, d in (('Windows', W), ('Linux 4.4.0', L['4.4.0']), ('Linux 4.5.17', L['4.5.17'])):
    rows, probs, ids = check_groups(d, lab)
    P(f'  {lab}: {len(rows)} groups, {sum(r[4] == "OK" for r in rows)} OK; problems: {probs}')
    if lab == 'Windows':
        WIDS = ids
        for r in rows: P(f'    {r[0]:<36} {r[1]:>4}  expected {str(r[2]):<5} {r[3]:<10} {r[4]}')
rows_md = sum(1 for l in open(f'{RV}/in/RESULTS.md', encoding='utf-8') if l.startswith('| `f3.'))
f3w = [c for c in cs if c['id'].startswith('f3.')]
P(f'  F3 checks {len(f3w)} in results.json, {rows_md} F3 rows in RESULTS.md')
rev = [(k, c['id'], c['status']) for c in cs for k in ('STOP FOR REVIEW', 'not exercised', 'TARGET MISSED', 'ABOVE 1.10') if k in str(c['detail'])]
P(f'  review markers: {rev}')

# --- 3. F3 checks against Linux, one by one
P('\n== 3. F3 checks: Windows against the accepted Linux suites (ids and statuses)')
def f3map(d): return {c['id']: c for c in d['cases'] if c['id'].startswith('f3.')}
fw = f3map(W)
for v, d in L.items():
    fl = f3map(d)
    only_w = sorted(set(fw) - set(fl)); only_l = sorted(set(fl) - set(fw))
    diff = sorted(i for i in set(fw) & set(fl) if fw[i]['status'] != fl[i]['status'])
    P(f'  Linux {v}: {len(fl)} F3 ids; only Windows {len(only_w)} {only_w[:5]}; only Linux {len(only_l)} {only_l[:5]}; status differs {len(diff)} {diff[:8]}')
    same_detail = sum(1 for i in set(fw) & set(fl) if str(fw[i]['detail']) == str(fl[i]['detail']))
    P(f'    identical detail text: {same_detail} of {len(set(fw) & set(fl))}')

def num(detail, rx):
    m = re.search(rx, str(detail)); return m.group(1) if m else None
P('\n== 4. Key measurements, Windows vs Linux 4.4.0 vs Linux 4.5.17')
keys = ['f3.a1.previous.shift_cached_stale', 'f3.a3.shift_cached_stale', 'f3.a10b.previous.shift_cached_stale', 'f3.a10b_ctl.shift_cached_stale',
        'f3.a10c.previous.shift_cached_stale', 'f3.a10b_ctl.previous.shift_cached', 'f3.a5.previous.live_light_group_change',
        'f3.a5.previous.live_light_deleted', 'f3.a5.previous.live_scene_export_toggled', 'f3.a10b_ctl.live_light_group_change']
for k in keys:
    vals = [num(m[k]['detail'], r'(\d+) (?:of 21 )?stale') if k in m else '-' for m in (fw, f3map(L['4.4.0']), f3map(L['4.5.17']))]
    P(f'  {k:<44} stale W/L44/L45: {vals}')
for k in ('f3.a5.live_light_group_change.retained_cache', 'f3.a5.live_light_deleted.retained_cache', 'f3.a5.live_scene_export_toggled.retained_cache',
          'f3.a10b.live_light_group_change.retained_cache'):
    vals = [re.sub(r'\s+', ' ', str(m[k]['detail']))[:120] for m in (fw, f3map(L['4.4.0']), f3map(L['4.5.17']))]
    P(f'  {k}:'); [P(f'      {x}') for x in vals]
for k in ('f3.a8.signature_identity', 'f3.a11b.main_exports', 'f3.a11b.subruns', 'f3.oracle.main_exports', 'f3.a7.measurements', 'f3.a2.rewrite_targets',
          'f3.c27.previous_stale_detected', 'f3.c27.controls.coverage', 'f3.a6.c27_stability', 'f3.a8.deep_goo_free'):
    for lab, m in (('W', fw), ('L44', f3map(L['4.4.0'])), ('L45', f3map(L['4.5.17']))):
        P(f'  {k} [{lab}] {m[k]["status"]}: {str(m[k]["detail"])[:400]}')
# A2 rewrite targets in full (Windows)
P('\n  A2 rewrite targets (Windows, full text):'); P('    ' + str(fw['f3.a2.rewrite_targets']['detail']))
P('  A7 f3_cache (Windows, full text):'); P('    ' + str(fw['f3.a7.fuzion.f3_cache']['detail']))
P('  A7 f3_cache previous (Windows, full text):'); P('    ' + str(fw['f3.a7.previous.f3_cache']['detail']))

# --- 5. C27 records and controls
P('\n== 5. C27 (F3A-10): recognised kinds and controls')
kinds = collections.Counter()
for c in f3w:
    if c['id'].endswith('.c27_recognised'):
        for k in re.findall(r'C27-[A-Z]', str(c['detail'])): kinds[k] += 1
P(f'  A4 c27_recognised records: {len([c for c in f3w if c["id"].endswith(".c27_recognised")])}; kind mentions: {dict(kinds)}')
raw = collections.Counter(('byte-identical' if 'NOT byte-identical' not in str(c['detail']) else 'NOT') for c in f3w if c['id'].endswith('.raw_byte_identity'))
P(f'  A4 raw_byte_identity: {dict(raw)}')
for v, d in L.items():
    fl = f3map(d)
    rawl = collections.Counter(('byte-identical' if 'NOT byte-identical' not in str(c['detail']) else 'NOT') for i, c in fl.items() if i.endswith('.raw_byte_identity'))
    P(f'  Linux {v} raw_byte_identity: {dict(rawl)}')
mut = 0; na = collections.Counter()
for c in f3w:
    if c['id'].startswith('f3.c27.controls.') and c['id'] != 'f3.c27.controls.coverage':
        mut += int(num(c['detail'], r'(\d+) mutation') or 0)
        for x in re.findall(r"'([a-z_]+)'", str(c['detail']).split('not applicable here:')[-1]) if 'not applicable' in str(c['detail']) else []: na[x] += 1
P(f'  C27 control steps: {len([c for c in f3w if c["id"].startswith("f3.c27.controls.") and c["id"] != "f3.c27.controls.coverage"])}; mutations applied and rejected: {mut}; not-applicable mentions: {dict(na)}')
nud = [c['id'] for c in f3w if c['id'].endswith('.no_unexpected_difference') and c['status'] != 'pass']
P(f'  no_unexpected_difference not passing: {nud}')
# kinds per A4 record (Windows) vs Linux
def kindmap(m): return {i: tuple(sorted(set(re.findall(r'C27-[A-Z]', str(c['detail']))))) for i, c in m.items() if i.endswith('.c27_recognised')}
kw = kindmap(fw)
for v, d in L.items():
    kl = kindmap(f3map(d)); dif = [i for i in kw if kl.get(i) != kw[i]]
    P(f'  C27 kinds per A4 step, Windows vs Linux {v}: {len(kw) - len(dif)} of {len(kw)} the same; differ {dif[:6]}')

# --- 6. A9, D21, A14
P('\n== 6. A9, D21, A14')
a9 = [c for c in cs if c['id'].startswith('regression.previous_fuzion_identical.')]
P(f'  A9: {len(a9)} checks, statuses {dict(collections.Counter(c["status"] for c in a9))}')
for v, d in L.items():
    a9l = [c for c in d['cases'] if c['id'].startswith('regression.previous_fuzion_identical.')]
    P(f'  A9 Linux {v}: {len(a9l)}; phases only Windows {sorted({c["id"] for c in a9} - {c["id"] for c in a9l})[:6]}; only Linux {sorted({c["id"] for c in a9l} - {c["id"] for c in a9})[:6]}')
allow = [c['id'] for c in a9 if re.search(r'allow|jitter|tolera', str(c['detail']), re.I)]
P(f'  A9 details mentioning an allowance/jitter/tolerance: {len(allow)} {allow[:5]}')
for k in ('sdk.cmft_mode', 'sdk.original_unchanged', 'sdk.previous_fuzion_unchanged', 'sdk.fuzion_copy_intact_after_run', 'sdk.previous_fuzion_intact_before_run',
          'sdk.stock_copy_intact_after_run', 'sdk.fuzion_built_from_these_patches', 'sdk.fuzion_extension_current', 'sdk.fuzion_runtime_sources_current'):
    c = [x for x in cs if x['id'] == k]
    P(f'  {k}: {c[0]["status"] if c else "MISSING"} - {str(c[0]["detail"])[:200] if c else ""}')
d21 = [c for c in cs if 'cmft' in c['id'] or 'radiance' in c['id']]
P(f'  checks with cmft/radiance in the id: {len(d21)}, statuses {dict(collections.Counter(c["status"] for c in d21))}')

# --- 7. A15
P('\n== 7. A15 (INFO)')
for c in f3w:
    if c['id'].startswith('f3.a15.'): P(f'  W {c["id"]}: {c["detail"]}')
for v, d in L.items():
    for i, c in f3map(d).items():
        if i.startswith('f3.a15.'): P(f'  L{v} {i}: {str(c["detail"])[:150]}')

# --- 8. Non-F3 checks against the accepted gate 2b Windows R2 run
P('\n== 8. Whole suite: Windows F3-A run against the accepted gate 2b Windows R2 run')
P(f"  gate 2b R2 counts {G2['counts']}, fuzion {G2['fuzion_failures']}, stock {G2['stock_failures']}, cases {len(G2['cases'])}")
g2 = {c['id']: c for c in G2['cases']}; wm = {c['id']: c for c in cs}
new = sorted(set(wm) - set(g2)); gone = sorted(set(g2) - set(wm))
P(f'  ids new in F3-A: {len(new)} (F3 {sum(i.startswith("f3.") for i in new)}, other {len([i for i in new if not i.startswith("f3.")])})')
P(f'  other new ids: {[i for i in new if not i.startswith("f3.")][:40]}')
P(f'  ids gone since gate 2b R2: {len(gone)} {gone[:20]}')
chg = collections.Counter((g2[i]['status'], wm[i]['status']) for i in set(g2) & set(wm) if g2[i]['status'] != wm[i]['status'])
P(f'  status changes on common ids: {dict(chg)}')
for i in sorted(set(g2) & set(wm)):
    if g2[i]['status'] != wm[i]['status']: P(f'    {i}: {g2[i]["status"]} -> {wm[i]["status"]}: {str(wm[i]["detail"])[:160]}')
passed_before = [i for i in g2 if g2[i]['status'] == 'pass']
P(f'  passed in gate 2b R2: {len(passed_before)}; still pass {sum(1 for i in passed_before if i in wm and wm[i]["status"] == "pass")}; now missing {sum(1 for i in passed_before if i not in wm)}')
xf = collections.Counter(c['id'].split('.')[0] for c in cs if c['status'] == 'xfail')
P(f'  XFAIL by first id part: {dict(xf)}; same xfail ids as gate 2b R2: {sorted(i for i in wm if wm[i]["status"] == "xfail") == sorted(i for i in g2 if g2[i]["status"] == "xfail")}')
open(f'{RV}/analysis.txt', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
