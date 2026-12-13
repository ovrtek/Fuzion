"""Minimal baseline JPEG reader and writer (NumPy only).

Used by the regression suite to compare the environment maps Armory writes
(Kinc's kraffiti: baseline, 8-bit, standard Huffman tables, 4:2:0) without
requiring Pillow, and by the unit tests to build JPEG pairs with known
differences.

Scope: baseline sequential DCT (SOF0/SOF1), 8-bit samples, Huffman coding,
1 or 3 components, sampling factors 1 or 2, restart intervals. Progressive,
arithmetic-coded and 12-bit JPEGs raise JpegError.

Decoding follows ITU-T T.81 / JFIF: dequantise, 8x8 inverse DCT in floating
point, level shift, round and clamp; chroma is upsampled by repetition;
YCbCr -> RGB with the JFIF matrix. The result can differ from libjpeg's by a
level where libjpeg interpolates chroma ("fancy upsampling"); two files
decoded here are always decoded the same way, which is what a comparison
needs.

Provenance: original Fuzion code written from ITU-T T.81 (Annex A, F, K) and
the JFIF specification; see docs/PROVENANCE.md.
"""
import numpy as np

ZIGZAG = np.array([
    0, 1, 8, 16, 9, 2, 3, 10, 17, 24, 32, 25, 18, 11, 4, 5,
    12, 19, 26, 33, 40, 48, 41, 34, 27, 20, 13, 6, 7, 14, 21, 28,
    35, 42, 49, 56, 57, 50, 43, 36, 29, 22, 15, 23, 30, 37, 44, 51,
    58, 59, 52, 45, 38, 31, 39, 46, 53, 60, 61, 54, 47, 55, 62, 63])

# T.81 Annex K: example quantisation tables and the standard Huffman tables
STD_LUMA_Q = [16, 11, 10, 16, 24, 40, 51, 61, 12, 12, 14, 19, 26, 58, 60, 55,
              14, 13, 16, 24, 40, 57, 69, 56, 14, 17, 22, 29, 51, 87, 80, 62,
              18, 22, 37, 56, 68, 109, 103, 77, 24, 35, 55, 64, 81, 104, 113, 92,
              49, 64, 78, 87, 103, 121, 120, 101, 72, 92, 95, 98, 112, 100, 103, 99]
STD_CHROMA_Q = [17, 18, 24, 47, 99, 99, 99, 99, 18, 21, 26, 66, 99, 99, 99, 99,
                24, 26, 56, 99, 99, 99, 99, 99, 47, 66, 99, 99, 99, 99, 99, 99] + [99] * 32
DC_LUMA = ([0, 1, 5, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0], list(range(12)))
DC_CHROMA = ([0, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0], list(range(12)))
AC_LUMA = ([0, 2, 1, 3, 3, 2, 4, 3, 5, 5, 4, 4, 0, 0, 1, 0x7d], bytes.fromhex(
    '01020300041105122131410613516107227114328191a1082342b1c11552d1f02433627282090a161718191a25262728292a'
    '3435363738393a434445464748494a535455565758595a636465666768696a737475767778797a838485868788898a9293'
    '9495969798999aa2a3a4a5a6a7a8a9aab2b3b4b5b6b7b8b9bac2c3c4c5c6c7c8c9cad2d3d4d5d6d7d8d9dae1e2e3e4e5e6'
    'e7e8e9eaf1f2f3f4f5f6f7f8f9fa'))
AC_CHROMA = ([0, 2, 1, 2, 4, 4, 3, 4, 7, 5, 4, 4, 0, 1, 2, 0x77], bytes.fromhex(
    '000102031104052131061241510761711322328108144291a1b1c109233352f0156272d10a162434e125f11718191a2627'
    '28292a35363738393a434445464748494a535455565758595a636465666768696a737475767778797a82838485868788'
    '898a92939495969798999aa2a3a4a5a6a7a8a9aab2b3b4b5b6b7b8b9bac2c3c4c5c6c7c8c9cad2d3d4d5d6d7d8d9dae2'
    'e3e4e5e6e7e8e9eaf2f3f4f5f6f7f8f9fa'))


class JpegError(ValueError):
    pass


def _dct_matrix():
    c = np.zeros((8, 8))
    for k in range(8):
        for n in range(8):
            c[k, n] = (np.sqrt(0.125) if k == 0 else 0.5) * np.cos((2 * n + 1) * k * np.pi / 16)
    return c


DCT = _dct_matrix()


def segments(data):
    """[(marker, payload)] from SOI up to and including SOS, and the entropy-coded
    data that follows SOS (up to EOI). Raises JpegError if `data` is not a JPEG."""
    if data[:2] != b'\xff\xd8':
        raise JpegError('not a JPEG (no SOI marker)')
    out, i = [], 2
    while i + 4 <= len(data):
        if data[i] != 0xff:
            raise JpegError(f'bad marker at byte {i}')
        marker = data[i + 1]
        if marker == 0xff:  # fill byte
            i += 1
            continue
        length = int.from_bytes(data[i + 2:i + 4], 'big')
        payload = bytes(data[i + 4:i + 2 + length])
        out.append((marker, payload))
        i += 2 + length
        if marker == 0xda:
            end = data.rfind(b'\xff\xd9')
            return out, bytes(data[i:end if end >= i else len(data)])
    raise JpegError('no start-of-scan marker')


def header_segments(data):
    """The segments that fix how the image is coded (everything before the scan
    except comments, COM, and application data, APPn): quantisation and Huffman
    tables, frame and scan headers, restart interval."""
    segs, _ = segments(data)
    return [(m, p) for m, p in segs if m != 0xfe and not 0xe0 <= m <= 0xef]


def _huffman_lookup(counts, symbols):
    table, code, k = {}, 0, 0
    for length in range(1, 17):
        for _ in range(counts[length - 1]):
            table[(length, code)] = symbols[k]
            code += 1
            k += 1
        code <<= 1
    return table


def _unstuff(scan):
    """Entropy-coded data split at restart markers, with stuffed 0xFF00 undone."""
    parts, cur, i = [], bytearray(), 0
    while i < len(scan):
        b = scan[i]
        if b == 0xff and i + 1 < len(scan):
            nxt = scan[i + 1]
            if nxt == 0x00:
                cur.append(0xff)
                i += 2
                continue
            if 0xd0 <= nxt <= 0xd7:
                parts.append(bytes(cur))
                cur = bytearray()
                i += 2
                continue
        cur.append(b)
        i += 1
    parts.append(bytes(cur))
    return parts


class _Bits:
    def __init__(self, data):
        self.bits = ''.join(format(b, '08b') for b in data)
        self.pos = 0

    def bit(self):
        if self.pos >= len(self.bits):
            return 1  # padding past the end decodes as 1-bits (T.81 F.1.2.3)
        b = self.bits[self.pos]
        self.pos += 1
        return 1 if b == '1' else 0

    def receive(self, n):
        v = 0
        for _ in range(n):
            v = (v << 1) | self.bit()
        return v

    def decode(self, table):
        code = 0
        for length in range(1, 17):
            code = (code << 1) | self.bit()
            sym = table.get((length, code))
            if sym is not None:
                return sym
        raise JpegError('invalid Huffman code')


def _extend(v, t):
    return v - (1 << t) + 1 if t and v < (1 << (t - 1)) else v


def decode(data):
    """Decode a baseline JPEG. Returns {'width', 'height', 'planes': [uint8 HxW per
    component, at the component's own resolution], 'rgb': uint8 HxWx3 (or the
    grey plane for 1 component), 'sampling': [(h, v)], 'qtables': {id: [64]}}."""
    segs, scan = segments(data)
    qt, huff, frame, restart, sos = {}, {}, None, 0, None
    for m, p in segs:
        if m == 0xdb:
            i = 0
            while i < len(p):
                pq, tq = p[i] >> 4, p[i] & 15
                n = 128 if pq else 64
                vals = (np.frombuffer(p[i + 1:i + 1 + n], '>u2') if pq else np.frombuffer(p[i + 1:i + 1 + n], 'u1'))
                qt[tq] = [int(v) for v in vals]
                i += 1 + n
        elif m == 0xc4:
            i = 0
            while i < len(p):
                tc, th = p[i] >> 4, p[i] & 15
                counts = list(p[i + 1:i + 17])
                nsym = sum(counts)
                huff[(tc, th)] = _huffman_lookup(counts, list(p[i + 17:i + 17 + nsym]))
                i += 17 + nsym
        elif m in (0xc0, 0xc1):
            if p[0] != 8:
                raise JpegError(f'{p[0]}-bit samples are not supported')
            h, w, nc = int.from_bytes(p[1:3], 'big'), int.from_bytes(p[3:5], 'big'), p[5]
            frame = (h, w, [(p[6 + 3 * k], p[7 + 3 * k] >> 4, p[7 + 3 * k] & 15, p[8 + 3 * k]) for k in range(nc)])
        elif m in (0xc2, 0xc3) or 0xc5 <= m <= 0xcf and m not in (0xc8, 0xcc):
            raise JpegError(f'unsupported JPEG process (SOF marker 0x{m:02x})')
        elif m == 0xdd:
            restart = int.from_bytes(p[:2], 'big')
        elif m == 0xda:
            sos = p
    if frame is None or sos is None:
        raise JpegError('missing frame or scan header')
    height, width, comps = frame
    if sos[0] != len(comps):
        raise JpegError('multi-scan JPEGs are not supported')
    scan_tables = {sos[1 + 2 * k]: (sos[2 + 2 * k] >> 4, sos[2 + 2 * k] & 15) for k in range(sos[0])}
    hmax = max(c[1] for c in comps)
    vmax = max(c[2] for c in comps)
    mcux = -(-width // (8 * hmax))
    mcuy = -(-height // (8 * vmax))
    coefs = [np.zeros((mcuy * c[2], mcux * c[1], 64)) for c in comps]
    parts = _unstuff(scan)
    nmcu = mcux * mcuy
    per = restart or nmcu
    for part_i, start in enumerate(range(0, nmcu, per)):
        if part_i >= len(parts):
            raise JpegError('scan ends early')
        bits = _Bits(parts[part_i])
        pred = [0] * len(comps)
        for mcu in range(start, min(start + per, nmcu)):
            my, mx = divmod(mcu, mcux)
            for ci, (cid, hs, vs, _tq) in enumerate(comps):
                td, ta = scan_tables[cid]
                dct, act = huff[(0, td)], huff[(1, ta)]
                for by in range(vs):
                    for bx in range(hs):
                        blk = coefs[ci][my * vs + by, mx * hs + bx]
                        t = bits.decode(dct)
                        pred[ci] += _extend(bits.receive(t), t)
                        blk[0] = pred[ci]
                        k = 1
                        while k < 64:
                            rs = bits.decode(act)
                            r, s = rs >> 4, rs & 15
                            if s == 0:
                                if r != 15:
                                    break
                                k += 16
                                continue
                            k += r
                            if k > 63:
                                raise JpegError('AC coefficient index past 63')
                            blk[ZIGZAG[k]] = _extend(bits.receive(s), s)
                            k += 1
    planes = []
    for ci, (cid, hs, vs, tq) in enumerate(comps):
        c = coefs[ci]
        q = np.zeros(64)
        q[ZIGZAG] = qt[tq]  # DQT lists zig-zag order; coefficients are stored in natural order
        blocks = (c * q).reshape(c.shape[0], c.shape[1], 8, 8)
        pix = np.einsum('ki,abkl,lj->abij', DCT, blocks, DCT) + 128.0
        plane = np.clip(np.round(pix), 0, 255).transpose(0, 2, 1, 3).reshape(c.shape[0] * 8, c.shape[1] * 8)
        ph, pw = -(-height * vs // vmax), -(-width * hs // hmax)
        planes.append(plane[:ph, :pw].astype(np.uint8))
    if len(comps) == 1:
        rgb = planes[0]
    else:
        full = []
        for (cid, hs, vs, _tq), pl in zip(comps, planes):
            up = np.repeat(np.repeat(pl.astype(float), vmax // vs, axis=0), hmax // hs, axis=1)
            full.append(up[:height, :width])
        y, cb, cr = full
        rgb = np.stack([y + 1.402 * (cr - 128),
                        y - 0.344136 * (cb - 128) - 0.714136 * (cr - 128),
                        y + 1.772 * (cb - 128)], axis=-1)
        rgb = np.clip(np.round(rgb), 0, 255).astype(np.uint8)
    return {'width': width, 'height': height, 'planes': planes, 'rgb': rgb,
            'sampling': [(c[1], c[2]) for c in comps], 'qtables': qt}


# ---------------------------------------------------------------- writer (tests)

def scaled_tables(quality):
    """IJG quality scaling of the Annex K tables (natural order)."""
    quality = min(max(int(quality), 1), 100)
    scale = 5000 / quality if quality < 50 else 200 - 2 * quality
    def scaled(t):
        return [min(max((v * scale + 50) // 100, 1), 255) for v in t]
    return [int(v) for v in scaled(STD_LUMA_Q)], [int(v) for v in scaled(STD_CHROMA_Q)]


def _huffman_codes(spec):
    counts, symbols = spec
    codes, code, k = {}, 0, 0
    for length in range(1, 17):
        for _ in range(counts[length - 1]):
            codes[symbols[k]] = (code, length)
            code += 1
            k += 1
        code <<= 1
    return codes


class _BitWriter:
    def __init__(self):
        self.out = bytearray()
        self.acc = 0
        self.n = 0

    def put(self, value, length):
        for i in range(length - 1, -1, -1):
            self.acc = (self.acc << 1) | ((value >> i) & 1)
            self.n += 1
            if self.n == 8:
                self.out.append(self.acc)
                if self.acc == 0xff:
                    self.out.append(0)
                self.acc = self.n = 0

    def flush(self):
        while self.n:
            self.put(1, 1)
        return bytes(self.out)


def _category(v):
    v = abs(int(v))
    return v.bit_length()


def _bits_of(v, t):
    return int(v) if v >= 0 else int(v) + (1 << t) - 1


def encode(rgb, quality=90, qtables=None, subsample=True):
    """Encode an HxWx3 uint8 image as a baseline JFIF JPEG with the standard
    Huffman tables (4:2:0 when `subsample`, else 4:4:4). `qtables` = (luma,
    chroma) in natural order overrides `quality`."""
    rgb = np.asarray(rgb, float)
    h, w = rgb.shape[:2]
    lq, cq = qtables if qtables is not None else scaled_tables(quality)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    y = 0.299 * r + 0.587 * g + 0.114 * b
    cb = -0.168736 * r - 0.331264 * g + 0.5 * b + 128
    cr = 0.5 * r - 0.418688 * g - 0.081312 * b + 128
    hs = 2 if subsample else 1
    mcu = 8 * hs
    ph, pw = -(-h // mcu) * mcu, -(-w // mcu) * mcu
    def pad(p):
        return np.pad(p, ((0, ph - h), (0, pw - w)), mode='edge')
    y, cb, cr = pad(y), pad(cb), pad(cr)
    if subsample:
        cb = cb.reshape(ph // 2, 2, pw // 2, 2).mean(axis=(1, 3))
        cr = cr.reshape(ph // 2, 2, pw // 2, 2).mean(axis=(1, 3))
    def blocks(p, q):
        bh, bw = p.shape[0] // 8, p.shape[1] // 8
        b8 = (p - 128.0).reshape(bh, 8, bw, 8).transpose(0, 2, 1, 3)
        c = np.einsum('ik,abkl,jl->abij', DCT, b8, DCT).reshape(bh, bw, 64)
        return np.round(c / np.array(q, float)[None, None, :]).astype(int)
    yq, cbq, crq = blocks(y, lq), blocks(cb, cq), blocks(cr, cq)
    dcl, acl = _huffman_codes(DC_LUMA), _huffman_codes(AC_LUMA)
    dcc, acc = _huffman_codes(DC_CHROMA), _huffman_codes(AC_CHROMA)
    bw = _BitWriter()
    pred = [0, 0, 0]
    def put_block(blk, ci, dc, ac):
        diff = blk[0] - pred[ci]
        pred[ci] = blk[0]
        t = _category(diff)
        bw.put(*dc[t])
        if t:
            bw.put(_bits_of(diff, t), t)
        zz = blk[ZIGZAG]
        run = 0
        last = max((k for k in range(1, 64) if zz[k]), default=0)
        for k in range(1, last + 1):
            if zz[k] == 0:
                run += 1
                continue
            while run > 15:
                bw.put(*ac[0xf0])
                run -= 16
            s = _category(zz[k])
            bw.put(*ac[(run << 4) | s])
            bw.put(_bits_of(zz[k], s), s)
            run = 0
        if last < 63:
            bw.put(*ac[0x00])
    for my in range(ph // mcu):
        for mx in range(pw // mcu):
            for by in range(hs):
                for bx in range(hs):
                    put_block(yq[my * hs + by, mx * hs + bx], 0, dcl, acl)
            put_block(cbq[my, mx], 1, dcc, acc)
            put_block(crq[my, mx], 2, dcc, acc)
    scan = bw.flush()
    def seg(marker, payload):
        return bytes([0xff, marker]) + (len(payload) + 2).to_bytes(2, 'big') + payload
    def dqt(tid, table):
        return bytes([tid]) + bytes(int(table[ZIGZAG[k]]) for k in range(64))
    def dht(tc, th, spec):
        return bytes([(tc << 4) | th]) + bytes(spec[0]) + bytes(spec[1])
    samp = 0x22 if subsample else 0x11
    out = b'\xff\xd8' + seg(0xe0, b'JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00')
    out += seg(0xdb, dqt(0, lq)) + seg(0xdb, dqt(1, cq))
    out += seg(0xc0, bytes([8]) + h.to_bytes(2, 'big') + w.to_bytes(2, 'big') + bytes([3, 1, samp, 0, 2, 0x11, 1, 3, 0x11, 1]))
    out += seg(0xc4, dht(0, 0, DC_LUMA)) + seg(0xc4, dht(1, 0, AC_LUMA))
    out += seg(0xc4, dht(0, 1, DC_CHROMA)) + seg(0xc4, dht(1, 1, AC_CHROMA))
    out += seg(0xda, bytes([3, 1, 0x00, 2, 0x11, 3, 0x11, 0, 63, 0]))
    return out + scan + b'\xff\xd9'
