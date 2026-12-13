"""Fuzion Engine - read Armory .arm (ArmPack) files in Python.

ArmPack is Armory's MessagePack variant with typed arrays: after an array
header, the marker 0xca means "all elements are little-endian float32",
0xd2 "all int32" and 0xd1 "all int16". This module mirrors the decoder the
game runs, iron/system/ArmPack.hx (ArmorySDK 26.02), so the harness and the
tests can read binary scene data ("Binary Scene Data" on, Armory's default)
the same way the engine does.

Typed arrays come back as TypedArray (a list subclass) whose .kind names the
kha.arrays type ArmPack.hx would create: 'Float32Array', 'Uint32Array' (from
int32 data) or 'Int16Array'. Only the Python standard library is needed.

Written for Fuzion (not copied from Armory); MIT, see docs/PROVENANCE.md.
"""
import struct

__all__ = ['TypedArray', 'decode', 'read_file', 'ArmPackError']


class ArmPackError(ValueError):
    pass


class TypedArray(list):
    """A list of numbers that ArmPack.hx decodes into a kha.arrays typed array."""

    def __init__(self, values, kind):
        super().__init__(values)
        self.kind = kind


class _Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0

    def take(self, n):
        if self.pos + n > len(self.data):
            raise ArmPackError(f'truncated ArmPack data at byte {self.pos} (need {n} more)')
        b = self.data[self.pos:self.pos + n]
        self.pos += n
        return b

    def unpack(self, fmt):
        size = struct.calcsize(fmt)
        return struct.unpack(fmt, self.take(size))[0]

    def string(self, n):
        return bytes(self.take(n)).decode('utf-8')


def _read(r):
    b = r.unpack('<B')
    if b == 0xc0:
        return None
    if b == 0xc2:
        return False
    if b == 0xc3:
        return True
    if b == 0xc4:
        return bytes(r.take(r.unpack('<B')))
    if b == 0xc5:
        return bytes(r.take(r.unpack('<H')))
    if b == 0xc6:
        return bytes(r.take(r.unpack('<i')))
    if b == 0xca:
        return r.unpack('<f')
    if b == 0xcc:
        return r.unpack('<B')
    if b == 0xcd:
        return r.unpack('<H')
    if b == 0xce:
        return r.unpack('<i')  # ArmPack.hx reads uint32 with readInt32
    if b == 0xd0:
        return r.unpack('<b')
    if b == 0xd1:
        return r.unpack('<h')
    if b == 0xd2:
        return r.unpack('<i')
    if b == 0xd9:
        return r.string(r.unpack('<B'))
    if b == 0xda:
        return r.string(r.unpack('<H'))
    if b == 0xdb:
        return r.string(r.unpack('<i'))
    if b == 0xdc:
        return _read_array(r, r.unpack('<H'))
    if b == 0xdd:
        return _read_array(r, r.unpack('<i'))
    if b == 0xde:
        return _read_map(r, r.unpack('<H'))
    if b == 0xdf:
        return _read_map(r, r.unpack('<i'))
    if b < 0x80:
        return b  # positive fixnum
    if b < 0x90:
        return _read_map(r, b & 0x0f)
    if b < 0xa0:
        return _read_array(r, b & 0x0f)
    if b < 0xc0:
        return r.string(b & 0x1f)
    if b > 0xdf:
        return b - 0x100  # negative fixnum (ArmPack.hx: 0xffffff00 | b as Int32)
    raise ArmPackError(f'ArmPack marker 0x{b:02x} at byte {r.pos - 1} is not supported by ArmPack.hx')


def _read_array(r, length):
    # ArmPack.hx peeks at the next byte to decide whether the array is typed.
    # For an empty array that byte belongs to whatever follows; mirror that.
    peek = r.data[r.pos] if r.pos < len(r.data) else None
    if peek == 0xca:
        r.pos += 1
        return TypedArray(struct.unpack(f'<{length}f', r.take(4 * length)), 'Float32Array')
    if peek == 0xd2:
        r.pos += 1
        ints = struct.unpack(f'<{length}i', r.take(4 * length))
        return TypedArray([v & 0xffffffff for v in ints], 'Uint32Array')
    if peek == 0xd1:
        r.pos += 1
        return TypedArray(struct.unpack(f'<{length}h', r.take(2 * length)), 'Int16Array')
    return [_read(r) for _ in range(length)]


def _read_map(r, length):
    out = {}
    for _ in range(length):
        k = _read(r)
        out[str(k)] = _read(r)
    return out


def decode(data):
    """Decode ArmPack bytes the way iron.system.ArmPack.decode does."""
    r = _Reader(memoryview(bytes(data)))
    return _read(r)


def read_file(path):
    with open(path, 'rb') as f:
        return decode(f.read())
