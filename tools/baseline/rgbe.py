"""Radiance HDR (RGBE) files in pure Python, for the test fixtures and the
envmap evidence: no NumPy, no Blender.

  encode(r, g, b)       one pixel, as Greg Ward's float2rgbe (truncating)
  decode(rgbe)          one pixel, as stb_image (Krom) and OpenImageIO
                        (Blender, Goo) read it: mantissa * 2^(e - 136)
  write_hdr(path, rows) a 32-bit_rle_rgbe file, new-style run-length
                        scanlines, rows listed top to bottom (-Y H +X W)
  read_hdr(path)        (width, height, rows of (r, g, b)), run-length or
                        flat scanlines

Why the fixtures write their own file (H7): Blender 4.4/4.5 Image.save() of
a float image to HDR stored the C20 environment cells sRGB-encoded (0.5 as
about 0.735) although the image was linear. A value on a 1/64 grid inside
(1/16, 1) encodes exactly here, so Krom and Goo read back the very linear
colour the test predicts."""

import math

HEADER = b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n'


def encode(r, g, b):
    """(r, g, b) linear -> 4 bytes."""
    m = max(r, g, b)
    if m < 1e-32:
        return bytes((0, 0, 0, 0))
    f, e = math.frexp(m)
    scale = f * 256.0 / m
    return bytes((int(r * scale), int(g * scale), int(b * scale), e + 128))


def decode(rgbe):
    """4 bytes -> (r, g, b) linear."""
    if rgbe[3] == 0:
        return (0.0, 0.0, 0.0)
    f = math.ldexp(1.0, rgbe[3] - (128 + 8))
    return (rgbe[0] * f, rgbe[1] * f, rgbe[2] * f)


def _rle_channel(data):
    """One channel of a scanline: runs of 4 or more equal bytes as
    (128 + n, value) with n <= 127, everything else as literal blocks
    (n <= 128, then n bytes)."""
    out = bytearray()
    i, n = 0, len(data)
    while i < n:
        run = 1
        while i + run < n and run < 127 and data[i + run] == data[i]:
            run += 1
        if run >= 4:
            out += bytes((128 + run, data[i]))
            i += run
            continue
        start = i
        while i < n and i - start < 128:
            run = 1
            while i + run < n and run < 4 and data[i + run] == data[i]:
                run += 1
            if run >= 4:
                break
            i += 1
        out.append(i - start)
        out += data[start:i]
    return bytes(out)


def write_hdr(path, rows):
    """rows: top to bottom, each a list of (r, g, b). Widths 8..32767 get
    run-length scanlines (as Blender and stb write them), others flat."""
    height = len(rows)
    width = len(rows[0]) if rows else 0
    body = bytearray()
    for row in rows:
        if len(row) != width:
            raise ValueError('rows of different widths')
        pixels = [encode(*p) for p in row]
        if 8 <= width <= 0x7fff:
            body += bytes((2, 2, width >> 8, width & 0xff))
            for c in range(4):
                body += _rle_channel(bytes(p[c] for p in pixels))
        else:
            for p in pixels:
                body += p
    with open(path, 'wb') as f:
        f.write(HEADER + f'-Y {height} +X {width}\n'.encode('ascii') + bytes(body))


def read_hdr(path):
    """-> (width, height, rows top to bottom of (r, g, b))."""
    with open(path, 'rb') as f:
        data = f.read()
    if not data.startswith(b'#?'):
        raise ValueError(f'{path}: not a Radiance HDR file')
    end = data.find(b'\n\n')
    if end < 0:
        raise ValueError(f'{path}: no end of header')
    header = data[:end].decode('ascii', 'replace').splitlines()
    fmt = [h for h in header if h.startswith('FORMAT=')]
    if fmt and fmt[0] != 'FORMAT=32-bit_rle_rgbe':
        raise ValueError(f'{path}: {fmt[0]} is not read here')
    pos = end + 2
    nl = data.index(b'\n', pos)
    res = data[pos:nl].decode('ascii').split()
    if len(res) != 4 or res[0] != '-Y' or res[2] != '+X':
        raise ValueError(f'{path}: resolution line {data[pos:nl]!r} is not read here')
    height, width = int(res[1]), int(res[3])
    pos = nl + 1
    rows = []
    for _ in range(height):
        if 8 <= width <= 0x7fff and data[pos:pos + 2] == b'\x02\x02' and data[pos + 2] < 128:
            if (data[pos + 2] << 8 | data[pos + 3]) != width:
                raise ValueError(f'{path}: scanline width does not match')
            pos += 4
            chans = []
            for _c in range(4):
                ch = bytearray()
                while len(ch) < width:
                    n = data[pos]
                    if n > 128:
                        ch += bytes((data[pos + 1],)) * (n - 128)
                        pos += 2
                    else:
                        if n == 0:
                            raise ValueError(f'{path}: bad run-length data')
                        ch += data[pos + 1:pos + 1 + n]
                        pos += 1 + n
                if len(ch) != width:
                    raise ValueError(f'{path}: run overruns the scanline')
                chans.append(ch)
            rows.append([decode((chans[0][x], chans[1][x], chans[2][x], chans[3][x])) for x in range(width)])
        else:
            if data[pos:pos + 3] == b'\x01\x01\x01':
                raise ValueError(f'{path}: old-style run-length scanlines are not read here')
            row = [decode(data[pos + 4 * x:pos + 4 * x + 4]) for x in range(width)]
            pos += 4 * width
            rows.append(row)
    if pos > len(data):
        raise ValueError(f'{path}: file ends inside the pixel data')
    return width, height, rows
