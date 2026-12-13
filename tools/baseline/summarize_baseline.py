"""Summarize fuzion_baseline.py reports into <out>/summary.md (stdlib only)."""
import json
import os
import sys

out = sys.argv[1]
lines = ['# Fuzion baseline summary', '']


def cell(text, limit=110):
    """One markdown table cell: newlines and pipes would break the table."""
    return ' '.join(str(text or '').split()).replace('|', '/')[:limit]


for phase in ('gameplay_forward', 'gameplay_deferred', 'gameplay_binary', 'materials', 'npr_twirl'):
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
        lines.append(f"- {'PASS' if s['ok'] else 'FAIL'} {s['step']}" + ('' if s['ok'] else f" -- {cell(s['detail'], 400)}"))
    if r.get('fuzion_sdk'):
        fz = r['fuzion_sdk']
        lines.append(f"- SDK copy: {'stock (unpatched)' if fz.get('stock') else 'Fuzion'}; patches "
                     f"{[p['file'] for p in fz.get('patches', [])]}; Fuzion commit {fz.get('fuzion_commit')}")
    if r.get('extension') is not None:
        lines.append(f"- Material-node extension hook present: {r['extension']['hook_present']}; "
                     f"extension nodes: {r['extension']['extension_nodes']}")
    for name, v in (r.get('ui_draw_check') or {}).items():
        lines.append(f"- UI draw `{name}`: {'ok' if v['ok'] else 'FAILED: ' + cell(v.get('error'), 200)}")
    if r.get('twirl'):
        t = r['twirl']
        lines.append(f"- Twirl: node `{t.get('node')}` ({t.get('kind')}), shaders using fz_twirl "
                     f"{list((t.get('shaders_using_fz_twirl') or {}).keys())}, unsupported warnings "
                     f"{len(t.get('unsupported_warnings') or [])}")
    if r.get('compile'):
        c = r['compile']
        lines.append(f"- khamake: return code {c.get('returncode')} in {c.get('seconds')} s; krom.js "
                     f"{c.get('krom_js')}; log `{c.get('log')}`")
    if r.get('run'):
        run = r['run']
        lines.append(f"- Krom: return code {run.get('returncode')} in {run.get('seconds')} s; capture "
                     f"{run.get('capture')}; log `{run.get('log')}`")
        if run.get('script_errors'):
            first = run['script_errors'].strip().splitlines()[0]
            lines.append(f"- Krom script exception: `{first[:300]}`")
        timings = run.get('frame_timings') or (run.get('probe') or {}).get('frame_timings')
        if timings:
            lines.append(f"- Frame times: {json.dumps(timings)}")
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
            det = cell(det)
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
