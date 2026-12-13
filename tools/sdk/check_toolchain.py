#!/usr/bin/env python3
"""Checks that an ArmorySDK-2026-2 install (or a Fuzion copy of it) contains
the complete toolchain Armory needs to build and run a Krom game.

Read-only: it never writes into the SDK. With --run-versions it also runs
the version command of Haxe and Node.js from the SDK (the same binaries
Armory runs when you press Play).

    python tools/sdk/check_toolchain.py --sdk /path/to/ArmorySDK [--run-versions] [--json out.json]

The expected paths are the ones Armory 26.02 itself uses
(armory.py apply_unix_permissions, arm/utils.py get_*_path, krom_paths).
"""
import argparse
import json
import os
import platform
import subprocess
import sys


def host_os():
    s = platform.system()
    return 'win' if s == 'Windows' else 'mac' if s == 'Darwin' else 'linux'


def expected_paths(os_name):
    """(label, relative path, required) for the host OS."""
    common = [
        ('Armory add-on entry', 'armory.py', True),
        ('Armory exporter', 'armory/blender/arm/make.py', True),
        ('Armory runtime sources', 'armory/Sources/armory', True),
        ('Iron runtime sources', 'armory/Sources/iron', True),
        ('Armory shaders', 'armory/Shaders/std', True),
        ('Kha', 'Kha/Sources/kha', True),
        ('Kha Krom backend', 'Kha/Backends/Krom', True),
        ('khamake entry', 'Kha/make.js', True),
        ('khamake', 'Kha/Tools/khamake/khamake.js', True),
        ('Kinc', 'Kha/Kinc', True),
        ('haxebullet (physics)', 'lib/haxebullet', True),
        ('haxerecast (navigation)', 'lib/haxerecast', False),
        ('zui (UI)', 'armory/Sources/zui', False),
        ('armory2d (canvas editor)', 'lib/armory2d', False),
    ]
    per_os = {
        'linux': [
            ('Haxe compiler', 'Kha/Tools/linux_x64/haxe', True),
            ('Haxe std library', 'Kha/Tools/linux_x64/std', True),
            ('Node.js', 'nodejs/node-linux64', True),
            ('krafix (shader compiler)', 'Kha/Kinc/Tools/linux_x64/krafix', True),
            ('kraffiti (image tool)', 'Kha/Kinc/Tools/linux_x64/kraffiti', True),
            ('kmake', 'Kha/Kinc/Tools/linux_x64/kmake', False),
            ('lame (audio)', 'Kha/Tools/linux_x64/lame', False),
            ('oggenc (audio)', 'Kha/Tools/linux_x64/oggenc', False),
            ('Krom runtime', 'Krom/Krom', True),
            ('cmft (probes)', 'lib/armory_tools/cmft/cmft-linux64', False),
        ],
        'mac': [
            ('Haxe compiler', 'Kha/Tools/macos/haxe', True),
            ('Haxe std library', 'Kha/Tools/macos/std', True),
            ('Node.js', 'nodejs/node-osx', True),
            ('krafix (shader compiler)', 'Kha/Kinc/Tools/macos/krafix', True),
            ('kraffiti (image tool)', 'Kha/Kinc/Tools/macos/kraffiti', True),
            ('kmake', 'Kha/Kinc/Tools/macos/kmake', False),
            ('lame (audio)', 'Kha/Tools/macos/lame', False),
            ('oggenc (audio)', 'Kha/Tools/macos/oggenc', False),
            ('Krom runtime', 'Krom/Krom.app/Contents/MacOS/Krom', True),
            ('cmft (probes)', 'lib/armory_tools/cmft/cmft-osx', False),
        ],
        'win': [
            ('Haxe compiler', 'Kha/Tools/windows_x64/haxe.exe', True),
            ('Haxe std library', 'Kha/Tools/windows_x64/std', True),
            ('Node.js', 'nodejs/node.exe', True),
            ('krafix (shader compiler)', 'Kha/Kinc/Tools/windows_x64/krafix.exe', True),
            ('kraffiti (image tool)', 'Kha/Kinc/Tools/windows_x64/kraffiti.exe', True),
            ('kmake', 'Kha/Kinc/Tools/windows_x64/kmake.exe', False),
            ('lame (audio)', 'Kha/Tools/windows_x64/lame.exe', False),
            ('oggenc (audio)', 'Kha/Tools/windows_x64/oggenc.exe', False),
            ('Krom runtime', 'Krom/Krom.exe', True),
            ('cmft (probes)', 'lib/armory_tools/cmft/cmft.exe', False),
        ],
    }
    return common + per_os[os_name]


def run_version(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (out.stdout + out.stderr).strip().splitlines()[0] if (out.stdout or out.stderr) else f'exit {out.returncode}'
    except Exception as e:  # noqa: BLE001 - report any failure as text
        return f'failed: {e}'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sdk', required=True)
    ap.add_argument('--os', choices=['linux', 'mac', 'win'], default=host_os(), help='check the layout for another OS')
    ap.add_argument('--run-versions', action='store_true', help='run haxe --version and node --version from the SDK')
    ap.add_argument('--json', help='also write the result as JSON')
    args = ap.parse_args(argv)

    sdk = os.path.abspath(args.sdk)
    result = {'sdk': sdk, 'os': args.os, 'items': [], 'versions': {}, 'complete': True}
    for label, rel, required in expected_paths(args.os):
        p = os.path.join(sdk, rel)
        present = os.path.exists(p)
        nonempty = present and (os.path.isfile(p) or any(True for _ in os.scandir(p)))
        executable = present and os.path.isfile(p) and (args.os == 'win' or os.access(p, os.X_OK))
        item = {'label': label, 'path': rel, 'required': required, 'present': bool(nonempty)}
        if os.path.isfile(p):
            item['executable'] = bool(executable)
        result['items'].append(item)
        if required and not nonempty:
            result['complete'] = False

    if args.run_versions and args.os == host_os():
        haxe = next(i for i in result['items'] if i['label'] == 'Haxe compiler')
        node = next(i for i in result['items'] if i['label'] == 'Node.js')
        if haxe['present']:
            result['versions']['haxe'] = run_version([os.path.join(sdk, haxe['path']), '--version'])
        if node['present']:
            result['versions']['node'] = run_version([os.path.join(sdk, node['path']), '--version'])

    width = max(len(i['label']) for i in result['items'])
    print(f'ArmorySDK toolchain check ({args.os}): {sdk}')
    for i in result['items']:
        state = 'ok' if i['present'] else ('MISSING' if i['required'] else 'missing (optional)')
        if i['present'] and i.get('executable') is False and args.os != 'win' and i['label'] not in ('Armory add-on entry',) \
                and not i['path'].endswith(('.js', '.py')):
            state = 'ok, not executable (Armory chmods it on start)'
        print(f'  {i["label"]:<{width}}  {state:<10}  {i["path"]}')
    for k, v in result['versions'].items():
        print(f'  {k} version: {v}')
    print('Complete toolchain: ' + ('YES' if result['complete'] else 'NO'))
    if args.json:
        with open(args.json, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2)
    return 0 if result['complete'] else 1


if __name__ == '__main__':
    sys.exit(main())
