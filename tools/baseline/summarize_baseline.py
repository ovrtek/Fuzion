"""Summarize fuzion_baseline.py reports into <out>/summary.md (stdlib only)."""
import json
import os
import sys

out = sys.argv[1]
lines = ['# Fuzion baseline summary', '']
for phase in ('gameplay_forward', 'gameplay_deferred', 'materials'):
    path = os.path.join(out, phase, 'report.json')
    if not os.path.isfile(path):
        continue
    r = json.load(open(path, encoding='utf-8'))
    b = r['blender']
    lines += [f'## {phase}', '',
              f"- Blender: `{b['version_string']}` hash `{b['build_hash']}` built {b['build_date']}"
              f" (Goo Engine nodes present: {b['is_goo_engine']})",
              f"- Elapsed: {r.get('elapsed_s')} s"]
    for s in r['steps']:
        lines.append(f"- {'PASS' if s['ok'] else 'FAIL'} {s['step']}" + ('' if s['ok'] else f" -- {s['detail']}"))
    if r.get('missing_icons'):
        lines.append(f"- Icon literals missing in this build: " +
                     ', '.join(f"`{m['icon']}` ({m['file']}:{m['line']})" for m in r['missing_icons']))
    if 'generated_glsl_count' in r:
        lines.append(f"- Generated GLSL files: {r['generated_glsl_count']}; build files: {r['build_file_count']}")
    if 'scene_arm' in r:
        sa = r['scene_arm']
        lines.append(f"- Scene exported: {sa.get('found')}; Level2 exported: {r.get('level2_arm_exported')}")
        for name, o in (sa.get('objects') or {}).items():
            extra = []
            if o.get('traits'):
                extra.append('traits=' + ','.join(str(t) for t in o['traits']))
            if o.get('anim'):
                extra.append('anim=' + json.dumps(o['anim']))
            if o.get('bone_actions'):
                extra.append('bone_actions=' + ','.join(o['bone_actions']))
            if o.get('object_actions'):
                extra.append('object_actions=' + ','.join(o['object_actions']))
            if extra:
                lines.append(f"  - `{name}` ({o.get('type')}): " + '; '.join(extra))
    if r.get('actions'):
        for f, a in r['actions'].items():
            lines.append(f"- Baked action `{f}`: {a['tracks_with_motion']}/{a['track_count']} tracks move "
                         f"({', '.join(k + ' ' + str(v['distinct']) + '/' + str(v['frames']) for k, v in a['tracks'].items())})")
    if r.get('rig'):
        lines.append(f"- Rig actions: {json.dumps(r['rig'])}")
    if r.get('node_types'):
        counts = {}
        for e in r['node_types'].values():
            counts[e['status']] = counts.get(e['status'], 0) + 1
        lines += ['', f"Shader node coverage: {json.dumps(counts)}", '',
                  '| Node | node.type | Goo-only | Armory status | Detail |', '|---|---|---|---|---|']
        for idname, e in sorted(r['node_types'].items()):
            det = e.get('detail')
            if isinstance(det, list):
                det = det[0] if det else ''
            det = (str(det or '')).replace('|', '/')[:110]
            lines.append(f"| {idname} | {e.get('node_type', '')} | {'yes' if e.get('goo_only') else ''} "
                         f"| {e['status']} | {det} |")
    if r.get('fatal'):
        lines += ['', '```', r['fatal'][-3000:], '```']
    if r.get('export_traceback'):
        lines += ['', '```', r['export_traceback'][-3000:], '```']
    lines.append('')
with open(os.path.join(out, 'summary.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('\n'.join(lines[:60]))
