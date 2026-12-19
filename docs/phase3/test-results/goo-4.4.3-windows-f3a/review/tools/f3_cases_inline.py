import json, sys
d = json.load(open(sys.argv[1] + '/results.json'))
for c in d['cases']:
    if c['id'].startswith('f3.') or c['id'].startswith('sdk.') or c['status'] == 'skip':
        print(f"{c['status']:5} {c['id']} | {str(c['detail'])[:260]}")
