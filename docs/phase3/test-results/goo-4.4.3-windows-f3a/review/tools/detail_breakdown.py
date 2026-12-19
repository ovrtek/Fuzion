"""Per-version breakdown of F3 detail-text differences, Windows vs each Linux suite (read-only)."""
import json, re, sys, collections
w, *ls = sys.argv[1:]
def load(p): return {c['id']: c for c in json.load(open(p))['cases'] if c['id'].startswith('f3.')}
W = load(w)
def norm(s): return re.sub(r'\d+(\.\d+)?(e-?\d+)?', '#', s)
for lp in ls:
    L = load(lp)
    assert set(W) == set(L)
    diff = [i for i in sorted(W) if str(W[i]['detail']) != str(L[i]['detail'])]
    cats = collections.defaultdict(list)
    for i in diff:
        a, b = str(W[i]['detail']), str(L[i]['detail'])
        fa, fb = 'ABOVE 1.10' in a, 'ABOVE 1.10' in b
        if norm(a) == norm(b):
            cats['numbers only'].append(i)
        elif 'want at least 1' in a and 'as measured on the Linux stand-ins' in b:
            cats['stale-count wording (Goo >=1 / Linux exactly 18)'].append(i)
        elif fa != fb:
            cats[f'A15 review flag differs (Windows {"flagged" if fa else "not flagged"}, Linux {"flagged" if fb else "not flagged"})'].append(i)
        else:
            cats['other text'].append(i)
    print(f'== Windows vs {lp.split("/")[-2]}: {len(diff)} differing of {len(W)}; status differences {sum(W[i]["status"] != L[i]["status"] for i in W)}')
    for k, v in cats.items():
        sub = collections.Counter(re.sub(r'^f3\.(fuzion|previous|stock)\.', r'f3.<\1>.', '.'.join(i.split('.')[:2])) for i in v)
        print(f'   {len(v):3d}  {k}')
        if k != 'numbers only' or True:
            print('        ', dict(sub) if k == 'numbers only' else v)
    a15 = [i for i in W if i.startswith('f3.a15.')]
    for i in sorted(a15):
        rw = re.search(r'ratio ([\d.]+)', str(W[i]['detail'])).group(1); rl = re.search(r'ratio ([\d.]+)', str(L[i]['detail'])).group(1)
        print(f'        {i}: Windows {rw}{" FLAG" if "ABOVE" in str(W[i]["detail"]) else ""}, Linux {rl}{" FLAG" if "ABOVE" in str(L[i]["detail"]) else ""}')
