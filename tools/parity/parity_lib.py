"""Fuzion Engine - image parity helpers (numpy only).

Reads and writes the image formats the Fuzion tools produce (binary PPM from
the Krom probe, PNG from Goo Engine renders), converts sRGB to OKLab, and
computes the parity metrics used by compare_images.py and the regression
tests:

  * OKLab colour difference per pixel (Euclidean distance in OKLab, reported
    x100 so 1.0 is roughly one just-noticeable difference),
  * mean, 95th percentile and maximum of that difference,
  * the share of pixels whose difference exceeds a threshold,
  * SSIM of the OKLab lightness channel (11x11 Gaussian window, sigma 1.5).

Only numpy is required, so this module also runs inside Blender/Goo Engine's
bundled Python. PNG decoding uses Pillow when it is installed and a small
pure-numpy decoder (non-interlaced 8/16-bit grey/RGB/RGBA/palette) otherwise.

Provenance: original Fuzion code. OKLab matrices are the published values from
Bjorn Ottosson's "A perceptual color space for image processing" (2020, public
domain / MIT reference implementation); SSIM follows Wang et al. 2004.
"""
import json
import os
import struct
import zlib

import numpy as np


# --------------------------------------------------------------------------
# Image I/O. Every reader returns uint8 RGB, shape (height, width, 3),
# top row first.
# --------------------------------------------------------------------------
def _ppm_tokens(data, count, pos):
    out = []
    while len(out) < count:
        while data[pos:pos + 1].isspace():
            pos += 1
        if data[pos:pos + 1] == b'#':
            while data[pos:pos + 1] not in (b'\n', b''):
                pos += 1
            continue
        start = pos
        while not data[pos:pos + 1].isspace():
            pos += 1
        out.append(int(data[start:pos]))
    return out, pos + 1  # exactly one whitespace byte ends the header


def read_ppm(path):
    with open(path, 'rb') as f:
        data = f.read()
    if data[:2] != b'P6':
        raise ValueError(f'{path}: not a binary PPM (P6)')
    (w, h, maxval), pos = _ppm_tokens(data, 3, 2)
    if maxval < 256:
        px = np.frombuffer(data, dtype=np.uint8, count=w * h * 3, offset=pos)
    else:
        px = np.frombuffer(data, dtype='>u2', count=w * h * 3, offset=pos)
        px = (px.astype(np.float64) * 255.0 / maxval + 0.5).astype(np.uint8)
        maxval = 255
    img = px.reshape(h, w, 3)
    if maxval != 255:
        img = (img.astype(np.float64) * 255.0 / maxval + 0.5).astype(np.uint8)
    return img


def write_ppm(path, rgb):
    rgb = np.ascontiguousarray(rgb, dtype=np.uint8)
    h, w = rgb.shape[:2]
    with open(path, 'wb') as f:
        f.write(f'P6\n{w} {h}\n255\n'.encode('ascii'))
        f.write(rgb[:, :, :3].tobytes())


def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def _png_decode_numpy(path):
    with open(path, 'rb') as f:
        data = f.read()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError(f'{path}: not a PNG')
    pos, idat, palette, trns = 8, [], None, None
    while pos < len(data):
        length, ctype = struct.unpack('>I4s', data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if ctype == b'IHDR':
            w, h, depth, color, _, _, interlace = struct.unpack('>IIBBBBB', chunk)
        elif ctype == b'PLTE':
            palette = np.frombuffer(chunk, dtype=np.uint8).reshape(-1, 3)
        elif ctype == b'tRNS':
            trns = chunk
        elif ctype == b'IDAT':
            idat.append(chunk)
        elif ctype == b'IEND':
            break
    del trns
    if interlace:
        raise ValueError(f'{path}: interlaced PNG not supported without Pillow')
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color]
    if depth not in (8, 16) and not (color == 3 and depth == 8):
        raise ValueError(f'{path}: {depth}-bit PNG not supported without Pillow')
    bpp = channels * depth // 8
    stride = w * bpp
    raw = np.frombuffer(zlib.decompress(b''.join(idat)), dtype=np.uint8).reshape(h, stride + 1)
    out = np.zeros((h, stride), dtype=np.uint8)
    prev = np.zeros(stride, dtype=np.int32)
    for y in range(h):
        ftype, line = raw[y, 0], raw[y, 1:].astype(np.int32)
        if ftype == 0:
            cur = line
        elif ftype == 1:  # Sub: cumulative sum per byte position within a pixel
            cur = line.reshape(w, bpp).cumsum(axis=0).reshape(-1) & 0xFF
        elif ftype == 2:  # Up
            cur = (line + prev) & 0xFF
        elif ftype == 3:  # Average
            cur = np.empty(stride, dtype=np.int32)
            for x in range(stride):
                left = cur[x - bpp] if x >= bpp else 0
                cur[x] = (line[x] + ((left + prev[x]) >> 1)) & 0xFF
        elif ftype == 4:  # Paeth
            cur = np.empty(stride, dtype=np.int32)
            pl = prev.tolist()
            ln = line.tolist()
            cl = [0] * stride
            for x in range(stride):
                a = cl[x - bpp] if x >= bpp else 0
                c = pl[x - bpp] if x >= bpp else 0
                cl[x] = (ln[x] + _paeth(a, pl[x], c)) & 0xFF
            cur = np.array(cl, dtype=np.int32)
        else:
            raise ValueError(f'{path}: bad PNG filter {ftype}')
        out[y] = cur
        prev = cur
    if depth == 16:
        px = out.reshape(h, w * channels, 2)
        img = ((px[:, :, 0].astype(np.uint16) << 8) | px[:, :, 1]).reshape(h, w, channels)
        img = (img.astype(np.float64) / 257.0 + 0.5).astype(np.uint8)
    else:
        img = out.reshape(h, w, channels)
    if color == 3:
        return palette[img[:, :, 0]]
    if channels in (1, 2):
        return np.repeat(img[:, :, :1], 3, axis=2)
    return img[:, :, :3]


def read_png(path):
    try:
        from PIL import Image  # optional
        with Image.open(path) as im:
            return np.asarray(im.convert('RGB'), dtype=np.uint8)
    except ImportError:
        return _png_decode_numpy(path)


def write_png(path, rgb):
    rgb = np.ascontiguousarray(rgb, dtype=np.uint8)[:, :, :3]
    h, w = rgb.shape[:2]
    raw = np.concatenate([np.zeros((h, 1), dtype=np.uint8), rgb.reshape(h, w * 3)], axis=1).tobytes()

    def chunk(tag, body):
        return struct.pack('>I', len(body)) + tag + body + struct.pack('>I', zlib.crc32(tag + body) & 0xFFFFFFFF)

    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)))
        f.write(chunk(b'IDAT', zlib.compress(raw, 6)))
        f.write(chunk(b'IEND', b''))


def read_image(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in ('.ppm', '.pnm'):
        return read_ppm(path)
    if ext == '.png':
        return read_png(path)
    raise ValueError(f'{path}: unsupported image type {ext} (use .ppm or .png)')


def write_image(path, rgb):
    (write_ppm if path.lower().endswith(('.ppm', '.pnm')) else write_png)(path, rgb)


# --------------------------------------------------------------------------
# Colour.
# --------------------------------------------------------------------------
def srgb_to_linear(rgb8):
    c = rgb8.astype(np.float64) / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


_M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929],
                [0.2119034982, 0.6806995451, 0.1073969566],
                [0.0883024619, 0.2817188376, 0.6299787005]])
_M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468],
                [1.9779984951, -2.4285922050, 0.4505937099],
                [0.0259040371, 0.7827717662, -0.8086757660]])


def srgb8_to_oklab(rgb8):
    lms = srgb_to_linear(rgb8) @ _M1.T
    return np.cbrt(lms) @ _M2.T


# --------------------------------------------------------------------------
# Metrics.
# --------------------------------------------------------------------------
def _gaussian_kernel(size=11, sigma=1.5):
    x = np.arange(size) - (size - 1) / 2.0
    k = np.exp(-(x * x) / (2 * sigma * sigma))
    return k / k.sum()


def _filter2(img, k):
    """Separable 'valid' convolution with a 1-D kernel along both axes."""
    from numpy.lib.stride_tricks import sliding_window_view
    t = sliding_window_view(img, len(k), axis=0) @ k
    return sliding_window_view(t, len(k), axis=1) @ k


def ssim(a, b, data_range=1.0):
    """Mean SSIM of two single-channel float images."""
    if min(a.shape) < 11:
        return float('nan')
    k = _gaussian_kernel()
    c1, c2 = (0.01 * data_range) ** 2, (0.03 * data_range) ** 2
    mu_a, mu_b = _filter2(a, k), _filter2(b, k)
    saa = _filter2(a * a, k) - mu_a ** 2
    sbb = _filter2(b * b, k) - mu_b ** 2
    sab = _filter2(a * b, k) - mu_a * mu_b
    num = (2 * mu_a * mu_b + c1) * (2 * sab + c2)
    den = (mu_a ** 2 + mu_b ** 2 + c1) * (saa + sbb + c2)
    return float(np.mean(num / den))


def _region_metrics(de, same, threshold, where):
    d = de[where]
    if d.size == 0:
        return {'pixels': 0, 'delta_e_ok_mean': 0.0, 'delta_e_ok_p95': 0.0, 'delta_e_ok_max': 0.0,
                'threshold': threshold, 'pixels_over_threshold_pct': 0.0, 'identical_pixels_pct': 100.0}
    return {'pixels': int(d.size),
            'delta_e_ok_mean': round(float(d.mean()), 4),
            'delta_e_ok_p95': round(float(np.percentile(d, 95)), 4),
            'delta_e_ok_max': round(float(d.max()), 4),
            'threshold': threshold,
            'pixels_over_threshold_pct': round(float((d > threshold).mean() * 100.0), 4),
            'identical_pixels_pct': round(float(same[where].mean() * 100.0), 4)}


def compare(ref, test, threshold=2.0, band=None, band_threshold=None, exclude=None):
    """Compares two uint8 RGB images of the same size. Returns (metrics, delta_e).

    With `band` (a boolean mask, e.g. pixels near shadow edges), the main
    metrics cover only the pixels outside it (SSIM still covers the whole
    image) and metrics['band'] the pixels inside, at `band_threshold`.
    With `exclude` (a boolean mask, e.g. objects with another engine's own
    shading), those pixels count nowhere: not in either region and not in
    SSIM (the test image takes the reference's pixels there for it); their
    number is metrics['excluded_pixels']."""
    if ref.shape != test.shape:
        raise ValueError(f'image sizes differ: reference {ref.shape[1]}x{ref.shape[0]}, '
                         f'test {test.shape[1]}x{test.shape[0]}')
    keep = np.ones(ref.shape[:2], dtype=bool)
    if exclude is not None:
        exclude = np.asarray(exclude, dtype=bool)
        keep = ~exclude
        test = np.where(exclude[..., None], ref, test)
    la, lb = srgb8_to_oklab(ref), srgb8_to_oklab(test)
    de = np.linalg.norm(la - lb, axis=2) * 100.0
    same = np.all(ref == test, axis=2)
    outside = np.ones(de.shape, dtype=bool) if band is None else ~np.asarray(band, dtype=bool)
    metrics = {'width': int(ref.shape[1]), 'height': int(ref.shape[0])}
    region = _region_metrics(de, same, threshold, outside & keep)
    metrics.update({k: v for k, v in region.items() if k != 'pixels'})
    metrics['ssim_lightness'] = round(ssim(la[:, :, 0], lb[:, :, 0]), 5)
    if exclude is not None:
        metrics['excluded_pixels'] = int(exclude.sum())
    if band is not None:
        metrics['outside_band_pixels'] = region['pixels']
        metrics['band'] = _region_metrics(de, same, threshold if band_threshold is None else band_threshold,
                                          ~outside & keep)
    return metrics, de


def heatmap(de, scale=20.0):
    """ΔE -> RGB heat map (black = equal, white/yellow = difference >= scale)."""
    t = np.clip(de / scale, 0.0, 1.0)
    r = np.clip(t * 3.0, 0, 1)
    g = np.clip(t * 3.0 - 1.0, 0, 1)
    b = np.clip(t * 3.0 - 2.0, 0, 1)
    return (np.stack([r, g, b], axis=2) * 255.0 + 0.5).astype(np.uint8)


def evaluate(metrics, max_mean=1.0, max_over_pct=1.0, min_ssim=None, band_max_over_pct=None):
    """Applies pass criteria; returns (ok, reasons)."""
    reasons = []
    where = ' outside the shadow-edge band' if 'band' in metrics else ''
    if metrics['delta_e_ok_mean'] > max_mean:
        reasons.append(f"mean dE_OK {metrics['delta_e_ok_mean']}{where} > {max_mean}")
    if metrics['pixels_over_threshold_pct'] > max_over_pct:
        reasons.append(f"{metrics['pixels_over_threshold_pct']}% of pixels{where} over dE_OK {metrics['threshold']} "
                       f"(limit {max_over_pct}%)")
    if min_ssim is not None and not (metrics['ssim_lightness'] >= min_ssim):
        reasons.append(f"SSIM {metrics['ssim_lightness']} < {min_ssim}")
    band = metrics.get('band')
    if band is not None and band_max_over_pct is not None and band['pixels_over_threshold_pct'] > band_max_over_pct:
        reasons.append(f"{band['pixels_over_threshold_pct']}% of the shadow-edge band over dE_OK {band['threshold']} "
                       f"(limit {band_max_over_pct}%)")
    return not reasons, reasons


def compare_files(ref_path, test_path, out_prefix=None, threshold=2.0, max_mean=1.0, max_over_pct=1.0,
                  min_ssim=None, band=None, band_threshold=None, band_max_over_pct=None, exclude=None):
    ref, test = read_image(ref_path), read_image(test_path)
    metrics, de = compare(ref, test, threshold, band=band, band_threshold=band_threshold, exclude=exclude)
    ok, reasons = evaluate(metrics, max_mean, max_over_pct, min_ssim, band_max_over_pct)
    result = {'reference': ref_path, 'test': test_path, 'ok': ok, 'reasons': reasons, 'metrics': metrics,
              'criteria': {'max_mean_delta_e_ok': max_mean, 'max_pixels_over_threshold_pct': max_over_pct,
                           'min_ssim_lightness': min_ssim}}
    if band is not None:
        result['criteria'].update({'band_threshold_delta_e_ok': band_threshold,
                                   'band_max_pixels_over_threshold_pct': band_max_over_pct})
    if out_prefix:
        os.makedirs(os.path.dirname(os.path.abspath(out_prefix)), exist_ok=True)
        heat = heatmap(de)
        if band is not None:  # the shadow-edge band, tinted blue in the heat map
            b = np.asarray(band, dtype=bool)
            heat[b] = (heat[b] // 2 + np.array([0, 0, 110], dtype=np.uint8)).astype(np.uint8)
        if exclude is not None:  # pixels left out of the comparison, dark green
            heat[np.asarray(exclude, dtype=bool)] = (0, 70, 0)
        write_png(out_prefix + '.diff.png', heat)
        result['diff_image'] = out_prefix + '.diff.png'
        if ref.shape == test.shape:
            # reference | test | heat map, so the folder alone shows what differs
            write_png(out_prefix + '.sbs.png', np.concatenate([ref, test, heat], axis=1))
            result['side_by_side_image'] = out_prefix + '.sbs.png'
        with open(out_prefix + '.json', 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2)
    return result
