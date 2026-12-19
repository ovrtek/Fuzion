"""Read-only privacy screen for archive candidates. Prints counts only, never matched text.

Usage: python3 -I privacy_scan.py LABEL=PATH [LABEL=PATH ...]
PATH may be a file or a folder (walked recursively).
"""
import os, re, sys, collections

PATS = {
    'ovrtek (any case)': re.compile(r'ovrtek', re.I),
    'email-like': re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'),
    'drive:\\Users\\': re.compile(r'[A-Za-z]:(\\\\|\\|/)Users(\\\\|\\|/)', re.I),
    '/home/<other than user>': re.compile(r'/home/(?!user/)[A-Za-z0-9_.-]+'),
    'DESKTOP-/LAPTOP- host': re.compile(r'\b(DESKTOP|LAPTOP)-[A-Z0-9]{4,}'),
    'hostname/user env key': re.compile(r'\b(hostname|COMPUTERNAME|USERNAME|USERDOMAIN)\b', re.I),
    'AppData': re.compile(r'AppData', re.I),
    '%USERPROFILE%': re.compile(r'%USERPROFILE%'),
    'scratchpad path': re.compile(r'/tmp/claude-0/s/\d+'),
    'session URL': re.compile(r'claude\.ai/code/session_'),
}


def files_of(p):
    if os.path.isfile(p):
        yield p
        return
    for dp, dn, fn in os.walk(p):
        dn.sort()
        for f in sorted(fn):
            yield os.path.join(dp, f)


for arg in sys.argv[1:]:
    label, path = arg.split('=', 1)
    tot = collections.Counter(); nf = collections.Counter(); n = 0; size = 0
    for f in files_of(path):
        b = open(f, 'rb').read()
        n += 1; size += len(b)
        t = b.decode('utf-8', errors='replace')
        for k, r in PATS.items():
            c = len(r.findall(t))
            if c:
                tot[k] += c; nf[k] += 1
    print(f'{label}: {n} files, {size} bytes')
    for k in PATS:
        print(f'   {k:26s} {tot[k]:8d} in {nf[k]} files')
