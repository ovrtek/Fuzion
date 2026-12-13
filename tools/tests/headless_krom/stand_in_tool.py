#!/usr/bin/env python3
"""Fuzion Engine - stand-ins for khamake's external converters (headless Krom test).

khamake calls three native tools while it builds a Krom game: krafix (shader
compiler), kraffiti (image converter) and an ogg encoder. The headless test
only runs the game's JavaScript, which never looks inside shaders, images or
sounds, so each stand-in copies its input to the output khamake expects and
reports what khamake parses. The real tools are not run.

    stand_in_tool.py krafix   <type> <from> <to.temp> <tempdir> <platform> [...]
    stand_in_tool.py kraffiti from=<f> to=<t> format=<fmt> [donothing] [...]
    stand_in_tool.py ogg      <in> -o <out> [--quiet]

Provenance: original Fuzion code (docs/PROVENANCE.md).
"""
import os
import shutil
import struct
import sys


def image_size(path):
    """(width, height) of a PNG, JPEG or Radiance HDR file; (0, 0) if unknown."""
    try:
        with open(path, 'rb') as f:
            data = f.read()
    except OSError:
        return 0, 0
    if data[:8] == b'\x89PNG\r\n\x1a\n' and len(data) >= 24:
        return struct.unpack('>II', data[16:24])
    if data[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            seg = struct.unpack('>H', data[i + 2:i + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack('>HH', data[i + 5:i + 9])
                return w, h
            i += 2 + seg
        return 0, 0
    if data[:2] == b'#?':
        for line in data.split(b'\n')[:64]:
            parts = line.split()
            if len(parts) == 4 and parts[0] in (b'-Y', b'+Y') and parts[2] in (b'+X', b'-X'):
                return int(parts[3]), int(parts[1])
    return 0, 0


def main(argv):
    tool, args = argv[1], argv[2:]
    if tool == 'krafix':
        shutil.copyfile(args[1], args[2])
        return 0
    if tool == 'kraffiti':
        opts = dict(a.split('=', 1) for a in args if '=' in a)
        if 'donothing' not in args:
            shutil.copyfile(opts['from'], opts['to'])
        w, h = image_size(opts['from'])
        print(f'#{w}x{h}')
        return 0
    if tool == 'ogg':
        src = args[0]
        dst = args[args.index('-o') + 1]
        os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
        shutil.copyfile(src, dst)
        return 0
    print('unknown tool ' + tool, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
