#!/usr/bin/env python3
"""Fuzion Engine - show which Iron source an Armory Krom build compiled.

Iron (iron.data.Probe, WorldData, Data, ...) ships inside the SDK at
armory/Sources/iron; there is no separate Probe.hx: class Probe is declared in
iron/data/WorldData.hx. Armory's khafile adds <SDK>/armory as a library unless
the project has its own Libraries/armory or Libraries/iron folder, which then
replaces it. khamake records the classpaths it passed to Haxe in
<build>/debug/project-krom.hxml; this script reads that file (read-only) and
reports where iron/data/WorldData.hx and iron/data/Data.hx came from, which
Kha was compiled (a Kha folder inside the project replaces the SDK's), and
whether the compiled krom.js contains the Fuzion C10 loader.

    python tools/sdk/which_iron.py --build <project>/build_<name> [--sdk <FuzionSDK>]

Exit code 0 when Iron came from exactly one place (and, with --sdk, from that
SDK's armory/Sources), 1 otherwise, 2 when the build files are missing.

Written for Fuzion; MIT, see docs/PROVENANCE.md.
"""
import argparse
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'baseline'))
import krom_runner  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--build', required=True,
                    help='the Armory build folder (build_<name>) or its debug/release folder')
    ap.add_argument('--sdk', help='the SDK Iron is expected to come from')
    args = ap.parse_args(argv)

    root = os.path.abspath(args.build)
    cands = [root, os.path.join(root, 'debug'), os.path.join(root, 'release')]
    hxml = next((os.path.join(d, 'project-krom.hxml') for d in cands
                 if os.path.isfile(os.path.join(d, 'project-krom.hxml'))), None)
    if hxml is None:
        print(f'no project-krom.hxml under {root} (build the project for Krom first)')
        return 2
    cps = krom_runner.hxml_classpaths(hxml)
    print(f'hxml: {hxml}')
    print('Haxe classpaths, in the order khamake wrote them:')
    for cp in cps:
        print(f'  {cp}' + ('' if os.path.isdir(cp) else '   (does not exist)'))
    ok = True
    for module in krom_runner.IRON_MODULES:
        found = krom_runner.module_sources(cps, module)
        print(f'{module}: ' + (', '.join(found) if found else 'NOT FOUND on the classpath'))
        if len(found) != 1:
            ok = False
            if len(found) > 1:
                print('  more than one copy: the project is not compiling a single, known Iron')
        elif args.sdk and not krom_runner.same_path(found[0], os.path.join(args.sdk, 'armory', 'Sources')):
            ok = False
            print(f"  expected {os.path.normpath(os.path.join(args.sdk, 'armory', 'Sources'))}")
    kha = krom_runner.module_sources(cps, krom_runner.KHA_MODULE)
    print(f"Kha sources (kha/System.hx): {', '.join(kha) if kha else 'NOT FOUND on the classpath'}")
    if args.sdk and kha and not any(krom_runner.same_path(k, os.path.join(args.sdk, 'Kha', 'Sources')) for k in kha):
        print('  note: not the SDK\'s Kha (a Kha folder in the project replaces it)')
    krom_js = os.path.join(os.path.dirname(hxml), 'krom', 'krom.js')
    text = krom_runner.read_text(krom_js)
    if text:
        has = 'parseJsonSceneRaw' in text
        print(f"krom.js: {krom_js}\n  Fuzion C10 loader (Data.parseJsonSceneRaw): {'present' if has else 'ABSENT'}")
    else:
        print(f'krom.js: not found at {krom_js}')
    print('OK' if ok else 'CHECK FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
