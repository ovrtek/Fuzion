#!/usr/bin/env python3
"""Fuzion Engine - start Goo Engine with a separate profile that uses the Fuzion SDK.

    python tools/sdk/fuzion_profile.py --blender /path/to/goo-engine --sdk /path/to/FuzionSDK \
        --profile /path/to/fuzion-profile [-- /path/to/project-copy.blend]

    python tools/sdk/fuzion_profile.py ... --setup-only            # prepare the profile, do not launch
    python tools/sdk/fuzion_profile.py ... --print-env powershell  # print variables for your own shortcut

Why: the AV TEST project and your normal Goo Engine profile keep using the
original ArmorySDK-2026-2 installation. This script gives Fuzion its own
Blender user folders (config, scripts, datafiles, extensions under
--profile, via Blender's BLENDER_USER_* variables) and points Armory at the
Fuzion SDK with Armory's own ARMSDK variable, which takes priority over the
add-on preference and over a project-local "armsdk" folder. Nothing in your
normal profile, the original SDK, or the Goo Engine installation changes.

First run: copies the Fuzion SDK's armory.py into <profile>/scripts/addons,
then starts Goo Engine once in the background to enable the Armory add-on and
save that profile's preferences (SDK path set to the Fuzion SDK).

Open a *copy* of a project in this profile (or a separate git branch): Armory
writes its build folders next to the .blend, and saving in a newer add-on
version can change the file.
"""
import argparse
import os
import shutil
import subprocess
import sys

SUBDIRS = (('config', 'BLENDER_USER_CONFIG'), ('scripts', 'BLENDER_USER_SCRIPTS'),
           ('datafiles', 'BLENDER_USER_DATAFILES'), ('extensions', 'BLENDER_USER_EXTENSIONS'))

SETUP_EXPR = r'''
import addon_utils, bpy, sys
mod = addon_utils.enable("armory", default_set=True, persistent=True)
if mod is None:
    sys.exit("could not enable the Armory add-on from " + bpy.utils.user_resource("SCRIPTS"))
bpy.context.preferences.addons["armory"].preferences.sdk_path = SDK_PATH
bpy.context.preferences.use_preferences_save = True
bpy.ops.wm.save_userpref()
print("FUZION_PROFILE ready")
'''


def profile_env(profile, sdk):
    env = dict(os.environ)
    for sub, var in SUBDIRS:
        env[var] = os.path.join(profile, sub)
    env['ARMSDK'] = sdk  # Armory: highest-priority SDK location (must be absolute)
    return env


def setup(blender, sdk, profile, force=False):
    for sub, _ in SUBDIRS:
        os.makedirs(os.path.join(profile, sub), exist_ok=True)
    addons = os.path.join(profile, 'scripts', 'addons')
    os.makedirs(addons, exist_ok=True)
    shutil.copy2(os.path.join(sdk, 'armory.py'), os.path.join(addons, 'armory.py'))
    marker = os.path.join(profile, 'FUZION_PROFILE.txt')
    if os.path.isfile(marker) and not force:
        return
    expr = SETUP_EXPR.replace('SDK_PATH', repr(sdk.rstrip('/\\') + os.sep))
    r = subprocess.run([blender, '-b', '--python-expr', expr], env=profile_env(profile, sdk),
                       capture_output=True, text=True, timeout=600)
    if 'FUZION_PROFILE ready' not in r.stdout:
        raise SystemExit(f'profile setup failed:\n{r.stdout[-3000:]}\n{r.stderr[-3000:]}')
    with open(marker, 'w', encoding='utf-8') as f:
        f.write(f'Fuzion Engine Blender profile\nblender: {blender}\nsdk: {sdk}\n')
    print(f'Profile ready: {profile}')


def print_env(profile, sdk, shell):
    env = profile_env(profile, sdk)
    names = [v for _, v in SUBDIRS] + ['ARMSDK']
    for n in names:
        if shell == 'sh':
            print(f"export {n}='{env[n]}'")
        elif shell == 'powershell':
            print(f'$env:{n} = "{env[n]}"')
        else:
            print(f'set "{n}={env[n]}"')


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    extra = []
    if '--' in argv:
        i = argv.index('--')
        argv, extra = argv[:i], argv[i + 1:]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--blender', required=True, help='Goo Engine executable (blender / blender.exe)')
    ap.add_argument('--sdk', required=True, help='Fuzion SDK made by make_fuzion_sdk.py')
    ap.add_argument('--profile', required=True, help='folder for the separate Blender profile')
    ap.add_argument('--setup-only', action='store_true')
    ap.add_argument('--force-setup', action='store_true', help='re-run the first-run setup')
    ap.add_argument('--print-env', choices=['sh', 'powershell', 'cmd'])
    args = ap.parse_args(argv)
    sdk = os.path.abspath(args.sdk)
    profile = os.path.abspath(args.profile)
    if not os.path.isfile(os.path.join(sdk, 'FUZION_SDK.json')):
        raise SystemExit(f'{sdk} is not a Fuzion SDK (no FUZION_SDK.json); create it with make_fuzion_sdk.py')
    if args.print_env:
        print_env(profile, sdk, args.print_env)
        return 0
    setup(args.blender, sdk, profile, args.force_setup)
    if args.setup_only:
        return 0
    return subprocess.call([args.blender, *extra], env=profile_env(profile, sdk))


if __name__ == '__main__':
    sys.exit(main())
