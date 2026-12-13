#!/usr/bin/env python3
"""Creates the Fuzion SDK: a version-controlled copy of an installed
ArmorySDK-2026-2 with the Fuzion patch series and extension package applied.

    python tools/sdk/make_fuzion_sdk.py --source /path/to/ArmorySDK-2026-2 --dest /path/to/FuzionSDK
    python tools/sdk/make_fuzion_sdk.py --dest /path/to/FuzionSDK --update-extension
    python tools/sdk/make_fuzion_sdk.py --source /path/to/ArmorySDK-2026-2 --dest /path/to/StockCopy --stock
    python tools/sdk/make_fuzion_sdk.py --dest /path/to/FuzionSDK --verify [--deep]

What it does:
  1. Checks the source looks like ArmorySDK-2026-2 and reports any file the
     patches touch that differs from upstream 26.02 (sdk/BASE.json).
  2. Copies the whole SDK to --dest. The source is only read; its file list,
     sizes and modification times are compared before and after the copy to
     prove it was not changed. Python bytecode caches and the source's own
     top-level .git are not copied.
  3. Initialises a git repository in --dest. armory.py and armory/ are
     tracked; the large toolchain folders (Kha, Krom, lib, nodejs, ...) are
     git-ignored but recorded in FUZION_SDK_MANIFEST.tsv (path, size,
     sha256), so any later change to them can be detected.
  4. Commits the copy as "base", applies sdk/patches/*.patch with `git am`
     (one commit each), installs engine/fuzion_armory into
     armory/blender/fuzion_armory and commits it, then writes FUZION_SDK.json.

--stock makes the same verified, version-controlled copy but stops after the
base commit (no patches, no extension). The regression tests use such a copy
as the "stock Armory" side of the stock-versus-Fuzion comparison, so the
original installation is never loaded into Blender.

--verify checks an existing copy: tracked files unchanged since the last
commit (git status) and every untracked toolchain file still present with
its recorded size (--deep: and its recorded sha256).

Requires git on PATH. Never modifies --source.
"""
import argparse
import datetime
import fnmatch
import hashlib
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
GIT_ID = ['-c', 'user.name=Fuzion SDK builder', '-c', 'user.email=fuzion-sdk@localhost',
          '-c', 'core.autocrlf=false', '-c', 'commit.gpgsign=false']
TRACKED_TOP = ('armory.py', 'armory')
NEVER_COPY = ('__pycache__', '*.pyc')


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def snapshot(root):
    """Cheap fingerprint of a tree: relative path -> (size, mtime_ns)."""
    snap = {}
    for dirpath, dirnames, filenames in os.walk(root):
        for name in filenames:
            p = os.path.join(dirpath, name)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            snap[os.path.relpath(p, root)] = (st.st_size, st.st_mtime_ns)
    return snap


def git(dest, *args, check=True):
    r = subprocess.run(['git', *GIT_ID, *args], cwd=dest, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f'git {" ".join(args)} failed:\n{r.stdout}\n{r.stderr}')
    return r


def fuzion_commit():
    r = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True)
    dirty = subprocess.run(['git', 'status', '--porcelain', '--', 'engine', 'sdk'], cwd=REPO,
                           capture_output=True, text=True).stdout.strip()
    return (r.stdout.strip() or 'unknown') + ('-dirty' if dirty else '')


def check_source(src, base):
    problems, notes = [], []
    for rel in base['required_paths']:
        if not os.path.exists(os.path.join(src, rel)):
            (problems if rel.startswith('armory') else notes).append(f'missing: {rel}')
    for rel, digest in base['sha256'].items():
        p = os.path.join(src, rel)
        if os.path.isfile(p) and sha256(p) != digest:
            notes.append(f'differs from upstream {base["tag"]}: {rel}')
    return problems, notes


def ignore_for_copy(src_root):
    def _ignore(dirpath, names):
        out = {n for n in names if any(fnmatch.fnmatch(n, pat) for pat in NEVER_COPY)}
        if os.path.abspath(dirpath) == src_root and '.git' in names:
            out.add('.git')
        return out
    return _ignore


def write_manifest(dest, top_entries):
    rows = []
    for top in sorted(top_entries):
        base = os.path.join(dest, top)
        paths = [base] if os.path.isfile(base) else [
            os.path.join(dp, f) for dp, _, fs in os.walk(base) for f in fs]
        for p in sorted(paths):
            if os.path.islink(p) or not os.path.isfile(p):
                continue
            rows.append(f'{os.path.relpath(p, dest).replace(os.sep, "/")}\t{os.path.getsize(p)}\t{sha256(p)}')
    with open(os.path.join(dest, 'FUZION_SDK_MANIFEST.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Untracked SDK files as copied: path<TAB>size<TAB>sha256\n')
        f.write('\n'.join(rows) + '\n')
    return len(rows)


# Fuzion files installed into an SDK copy: (source in this repository, path in the SDK).
# The exporter package, and the runtime Haxe sources (compiled into a game only when
# its exporter adds the rp_fuzion_* defines that reference them).
EXTENSION_TREES = (
    (('engine', 'fuzion_armory'), 'armory/blender/fuzion_armory'),
    (('engine', 'Sources', 'fuzion'), 'armory/Sources/fuzion'),
)


def install_extension(dest):
    for src_parts, rel in EXTENSION_TREES:
        src = os.path.join(REPO, *src_parts)
        dst = os.path.join(dest, *rel.split('/'))
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns(*NEVER_COPY))
    return [rel for _, rel in EXTENSION_TREES]


def write_info(dest, info):
    with open(os.path.join(dest, 'FUZION_SDK.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(info, f, indent=2)
        f.write('\n')


def verify(dest, deep=False):
    """Returns a list of problems (empty when the copy is intact)."""
    problems = []
    if not os.path.isfile(os.path.join(dest, 'FUZION_SDK.json')):
        return [f'{dest} is not a copy made by this tool (no FUZION_SDK.json)']
    r = git(dest, 'status', '--porcelain', '--untracked-files=normal', check=False)
    if r.returncode != 0:
        problems.append(f'git status failed: {r.stderr.strip()}')
    else:
        problems += [f'tracked file changed: {ln}' for ln in r.stdout.splitlines() if ln.strip()]
    manifest = os.path.join(dest, 'FUZION_SDK_MANIFEST.tsv')
    with open(manifest, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            rel, size, digest = line.rstrip('\n').split('\t')
            p = os.path.join(dest, *rel.split('/'))
            if not os.path.isfile(p):
                problems.append(f'toolchain file missing: {rel}')
            elif os.path.getsize(p) != int(size):
                problems.append(f'toolchain file size changed: {rel}')
            elif deep and sha256(p) != digest:
                problems.append(f'toolchain file content changed: {rel}')
    return problems


def build(args):
    stock = args.stock
    src = os.path.abspath(args.source)
    dest = os.path.abspath(args.dest)
    with open(os.path.join(REPO, 'sdk', 'BASE.json'), encoding='utf-8') as f:
        base = json.load(f)
    patches = sorted(p for p in os.listdir(os.path.join(REPO, 'sdk', 'patches')) if p.endswith('.patch'))

    if not os.path.isfile(os.path.join(src, 'armory.py')):
        raise SystemExit(f'{src} does not look like an Armory SDK (no armory.py)')
    if os.path.exists(dest):
        raise SystemExit(f'{dest} already exists; choose a new folder (or use --update-extension on a Fuzion SDK)')
    if dest == src or dest.startswith(src + os.sep) or src.startswith(dest + os.sep):
        raise SystemExit('--dest must be outside --source and must not contain it')
    if shutil.which('git') is None:
        raise SystemExit('git is required on PATH')

    problems, notes = check_source(src, base)
    for n in notes:
        print('note:', n)
    if problems:
        raise SystemExit('source SDK is incomplete:\n  ' + '\n  '.join(problems))

    print(f'Snapshotting source {src} ...')
    before = snapshot(src)
    print(f'Copying {len(before)} files to {dest} ...')
    shutil.copytree(src, dest, symlinks=True, ignore=ignore_for_copy(src))
    after = snapshot(src)
    if before != after:
        changed = sorted(set(before.items()) ^ set(after.items()))[:10]
        raise SystemExit(f'source changed while copying (someone else writing to it?): {changed}')
    print('Source unchanged by the copy: verified (paths, sizes, mtimes).')

    tops = [e for e in os.listdir(dest) if e not in TRACKED_TOP + ('.git', '.gitignore')]
    with open(os.path.join(dest, '.gitignore'), 'a', encoding='utf-8', newline='\n') as f:
        f.write('\n# Fuzion SDK: toolchain folders are verified via FUZION_SDK_MANIFEST.tsv, not tracked\n')
        for e in sorted(tops):
            f.write(f'/{e}\n')
        f.write('__pycache__/\n*.pyc\n')
    print('Hashing untracked toolchain files into FUZION_SDK_MANIFEST.tsv ...')
    n = write_manifest(dest, tops)
    tops_unignore = ['.gitignore', 'FUZION_SDK_MANIFEST.tsv']

    git(dest, 'init', '-q')
    git(dest, 'add', '--', *TRACKED_TOP, *tops_unignore)
    git(dest, 'commit', '-q', '-m', f'Base: ArmorySDK-2026-2 as installed\n\nCopied from {src}\nUntracked toolchain files: {n} (see FUZION_SDK_MANIFEST.tsv)')

    if stock:
        info = {
            'created': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
            'source': src,
            'base': {k: base[k] for k in ('name', 'tag', 'commit')},
            'source_notes': notes,
            'fuzion_commit': fuzion_commit(),
            'stock': True,
            'patches': [],
            'extension': None,
        }
        write_info(dest, info)
        git(dest, 'add', '--', 'FUZION_SDK.json')
        git(dest, 'commit', '-q', '-m', 'Record stock copy identity (no Fuzion patches)')
        print(f'Stock SDK copy ready (unpatched): {dest}')
        return

    for p in patches:
        path = os.path.join(REPO, 'sdk', 'patches', p)
        r = git(dest, 'am', '-q', '--keep-cr', path, check=False)
        if r.returncode != 0:
            git(dest, 'am', '--abort', check=False)
            r = git(dest, 'am', '-q', '--ignore-whitespace', path, check=False)
        if r.returncode != 0:
            git(dest, 'am', '--abort', check=False)
            raise SystemExit(f'Patch {p} does not apply to this SDK:\n{r.stdout}{r.stderr}\n'
                             f'The copy at {dest} is left at the last applied patch for inspection.')
        print('applied', p)

    install_extension(dest)
    info = {
        'created': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'source': src,
        'base': {k: base[k] for k in ('name', 'tag', 'commit')},
        'source_notes': notes,
        'fuzion_commit': fuzion_commit(),
        'patches': [{'file': p, 'sha256': sha256(os.path.join(REPO, 'sdk', 'patches', p))} for p in patches],
        'stock': False,
        'extension': 'armory/blender/fuzion_armory',
        'runtime_sources': 'armory/Sources/fuzion',
    }
    write_info(dest, info)
    git(dest, 'add', '--', *[rel for _, rel in EXTENSION_TREES], 'FUZION_SDK.json')
    git(dest, 'commit', '-q', '-m', f'Install fuzion_armory extension (Fuzion {info["fuzion_commit"]})')
    print(git(dest, 'log', '--oneline').stdout)
    print(f'Fuzion SDK ready: {dest}')
    print('Use it from a separate Blender profile (tools/sdk/fuzion_profile.py) so the original')
    print('Armory setup used by AV TEST keeps pointing at the original SDK.')


def update_extension(args):
    dest = os.path.abspath(args.dest)
    if not os.path.isfile(os.path.join(dest, 'FUZION_SDK.json')):
        raise SystemExit(f'{dest} is not a Fuzion SDK (no FUZION_SDK.json)')
    install_extension(dest)
    with open(os.path.join(dest, 'FUZION_SDK.json'), encoding='utf-8') as f:
        info = json.load(f)
    if info.get('stock'):
        raise SystemExit(f'{dest} is a stock copy; it has no extension to update')
    info['fuzion_commit'] = fuzion_commit()
    info.setdefault('runtime_sources', 'armory/Sources/fuzion')
    write_info(dest, info)
    git(dest, 'add', '-A', '--', *[rel for _, rel in EXTENSION_TREES], 'FUZION_SDK.json')
    if git(dest, 'diff', '--cached', '--quiet', check=False).returncode == 0:
        print('fuzion_armory already up to date')
        return
    git(dest, 'commit', '-q', '-m', f'Update fuzion_armory extension (Fuzion {info["fuzion_commit"]})')
    print(git(dest, 'log', '--oneline', '-1').stdout.strip())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--source', help='installed ArmorySDK-2026-2 (read only)')
    ap.add_argument('--dest', required=True, help='new folder for the Fuzion SDK')
    ap.add_argument('--update-extension', action='store_true',
                    help='re-install engine/fuzion_armory into an existing Fuzion SDK and commit')
    ap.add_argument('--stock', action='store_true',
                    help='make an unpatched, version-controlled copy (the stock side of the regression tests)')
    ap.add_argument('--verify', action='store_true', help='check an existing copy against its git history and manifest')
    ap.add_argument('--deep', action='store_true', help='with --verify: also compare sha256 of toolchain files')
    args = ap.parse_args(argv)
    if args.verify:
        problems = verify(os.path.abspath(args.dest), args.deep)
        for p in problems[:50]:
            print('problem:', p)
        print('SDK copy intact: ' + ('YES' if not problems else f'NO ({len(problems)} problems)'))
        sys.exit(1 if problems else 0)
    if args.update_extension:
        update_extension(args)
    else:
        if not args.source:
            ap.error('--source is required to create a Fuzion SDK')
        build(args)


if __name__ == '__main__':
    main()
