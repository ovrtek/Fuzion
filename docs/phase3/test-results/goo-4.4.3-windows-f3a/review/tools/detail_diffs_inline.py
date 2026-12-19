import json, re, collections
RV = '/tmp/claude-0/s/417775232687/scratchpad/f3a-win/review'; S = '/tmp/claude-0/s/417775232687/scratchpad'
W = json.load(open(f'{RV}/in/results.json')); L = json.load(open(f'{S}/f3a11/full3-44/blender-4.4.0/results.json'))
L5 = json.load(open(f'{S}/f3a11/full3-45/blender-4.5.17-LTS/results.json'))
G2 = json.load(open('/home/user/Fuzion/docs/phase3/test-results/goo-4.4.3-windows-si-2b-r2/results.json'))
fw = {c['id']: c for c in W['cases'] if c['id'].startswith('f3.')}; fl = {c['id']: c for c in L['cases'] if c['id'].startswith('f3.')}
fl5 = {c['id']: c for c in L5['cases'] if c['id'].startswith('f3.')}
def norm(s): return re.sub(r'\d+(\.\d+)?(e-?\d+)?', '#', str(s))
cats = collections.Counter()
for i in sorted(fw):
    a, b = str(fw[i]['detail']), str(fl[i]['detail'])
    if a != b:
        same_shape = norm(a) == norm(b)
        cats['numbers only' if same_shape else 'text'] += 1
        print(f'--- {i} ({"numbers only" if same_shape else "TEXT DIFFERS"})')
        if not same_shape or not i.startswith(('f3.fuzion', 'f3.previous', 'f3.stock')):
            # show the differing segments
            import difflib
            sa, sb = re.split(r'(?<=[;,]) ', a), re.split(r'(?<=[;,]) ', b)
            for l in difflib.unified_diff(sb, sa, 'linux44', 'windows', n=0, lineterm=''):
                if not l.startswith(('---', '+++', '@@')): print('   ', l[:300])
print('CATEGORIES', dict(cats))
new = {c['id']: c for c in W['cases']}; g2 = {c['id'] for c in G2['cases']}
other = [new[i] for i in new if i not in g2 and not i.startswith('f3.')]
print('OTHER NEW', len(other), collections.Counter(c['status'] for c in other), collections.Counter('.'.join(c['id'].split('.')[:1]) + '.*.' + c['id'].split('.')[-1] for c in other))
for k in ('f3.a8.signature_identity', 'f3.a11b.main_exports'):
    for lab, m in (('W', fw), ('L44', fl), ('L45', fl5)):
        dd = m[k].get('data')
        print(k, lab, 'data type', type(dd).__name__, (list(dd)[:20] if isinstance(dd, dict) else (len(dd) if dd else dd)))
