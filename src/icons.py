"""Added-film canister icons: self-drawn glyphs, build-time templates.

Provenance (audited 2026-12-19): these icons were NOT copied from a
newer Fujifilm body.  The letter/digit glyphs below are self-drawn
unit-box polygons; the can+strip frame is a simplified outline whose
boxes/holes were measured from the stock X-T2 CLASSIC CHROME icon
geometry.  The only stock-derived bytes in each GVFF payload -- the
payload header, the white/black paint records and the two path
headers -- are extracted at build time from the stock CLASSIC CHROME
payloads inside the user-supplied stock image (load_templates), so
this repository contains no Fujifilm icon artwork.

Each added film gets VALS (150x42, film list) and MAIN (36x36,
main/Q/OL) payloads; OL and QGRID entries point at the MAIN payload.
Kodak films use the A layout: first letter in the can, full number
(P400/G200/K64) in one row at lower right.
"""
import struct

ICO_BASE = 0x337a90          # stock icon table in the stock image
ICO_EXT = 0x2781cd4          # extended icon table (added films)
CC_IDS = {"VALS": 0x6e4, "MAIN": 0x5b5}   # stock CLASSIC CHROME icons
DIMS = {"VALS": (150, 42), "MAIN": (36, 36)}


# Self-drawn unit-box glyphs (v=1 top, v=0 bottom; subpath 0 = outer,
# the rest are counters).
GLYPH = {'0': [[(0.2, 0),
        (0.8, 0),
        (1, 0.2),
        (1, 0.8),
        (0.8, 1),
        (0.2, 1),
        (0, 0.8),
        (0, 0.2)],
       [(0.28, 0.18), (0.72, 0.18), (0.72, 0.82), (0.28, 0.82)]],
 '1': [[(0.14, 0),
        (0.86, 0),
        (0.86, 0.18),
        (0.62, 0.18),
        (0.62, 1),
        (0.38, 1),
        (0.1, 0.66),
        (0.38, 0.66),
        (0.38, 0.18),
        (0.14, 0.18)]],
 '2': [[(0.06, 0.78),
        (0.3, 0.98),
        (0.74, 1),
        (1, 0.74),
        (0.86, 0.42),
        (0.3, 0.18),
        (1, 0.18),
        (1, 0),
        (0, 0),
        (0, 0.2),
        (0.6, 0.48),
        (0.52, 0.78),
        (0.24, 0.72),
        (0.06, 0.54)]],
 '4': [[(0.6, 0),
        (0.84, 0),
        (0.84, 0.36),
        (1, 0.36),
        (1, 0.54),
        (0.84, 0.54),
        (0.84, 1),
        (0.6, 1),
        (0, 0.54),
        (0, 0.36),
        (0.6, 0.36)]],
 '5': [[(0, 1),
        (1, 1),
        (1, 0.82),
        (0.26, 0.82),
        (0.26, 0.58),
        (0.8, 0.58),
        (1, 0.4),
        (0.78, 0),
        (0, 0),
        (0, 0.18),
        (0.74, 0.18),
        (0.74, 0.4),
        (0, 0.4)]],
 '6': [[(0.85, 0.95),
        (0.4, 1),
        (0.08, 0.78),
        (0, 0.4),
        (0.15, 0.12),
        (0.5, 0),
        (0.85, 0.1),
        (1, 0.32),
        (0.88, 0.55),
        (0.6, 0.64),
        (0.32, 0.56),
        (0.3, 0.72),
        (0.55, 0.82),
        (0.85, 0.78)],
       [(0.32, 0.2),
        (0.68, 0.2),
        (0.72, 0.38),
        (0.55, 0.48),
        (0.35, 0.42)]],
 '7': [[(0, 1),
        (1, 1),
        (1, 0.82),
        (0.58, 0),
        (0.3, 0),
        (0.72, 0.82),
        (0, 0.82)]],
 '8': [[(0.26, 0),
        (0.74, 0),
        (1, 0.24),
        (0.84, 0.5),
        (1, 0.76),
        (0.74, 1),
        (0.26, 1),
        (0, 0.76),
        (0.16, 0.5),
        (0, 0.24)],
       [(0.34, 0.2), (0.66, 0.2), (0.66, 0.38), (0.34, 0.38)],
       [(0.34, 0.62), (0.66, 0.62), (0.66, 0.8), (0.34, 0.8)]],
 '9': [[(0.42, 0),
        (0.72, 0),
        (0.72, 0.44),
        (0.94, 0.56),
        (1, 0.78),
        (0.78, 1),
        (0.22, 1),
        (0, 0.8),
        (0.06, 0.58),
        (0.3, 0.44),
        (0.42, 0.44)],
       [(0.28, 0.62), (0.7, 0.62), (0.7, 0.84), (0.28, 0.84)]],
 'A': [[(0, 0),
        (0.24, 0),
        (0.5, 0.72),
        (0.76, 0),
        (1, 0),
        (0.68, 1),
        (0.32, 1)],
       [(0.41, 0.42), (0.59, 0.42), (0.5, 0.68)]],
 'B': [[(0, 0),
        (0.65, 0),
        (1, 0.22),
        (0.84, 0.5),
        (1, 0.78),
        (0.65, 1),
        (0, 1)],
       [(0.26, 0.18), (0.6, 0.18), (0.6, 0.38), (0.26, 0.38)],
       [(0.26, 0.62), (0.58, 0.62), (0.58, 0.82), (0.26, 0.82)]],
 'C': [[(1, 0.8),
        (0.82, 1),
        (0.28, 1),
        (0, 0.72),
        (0, 0.28),
        (0.28, 0),
        (0.82, 0),
        (1, 0.2),
        (1, 0.38),
        (0.76, 0.24),
        (0.3, 0.24),
        (0.3, 0.76),
        (0.76, 0.76),
        (1, 0.62)]],
 'E': [[(0, 0),
        (1, 0),
        (1, 0.17),
        (0.19, 0.17),
        (0.19, 0.41),
        (0.86, 0.41),
        (0.86, 0.59),
        (0.19, 0.59),
        (0.19, 0.83),
        (1, 0.83),
        (1, 1),
        (0, 1)]],
 'F': [[(0, 0),
        (0.19, 0),
        (0.19, 0.41),
        (0.86, 0.41),
        (0.86, 0.59),
        (0.19, 0.59),
        (0.19, 0.83),
        (1, 0.83),
        (1, 1),
        (0, 1)]],
 'G': [[(1, 0.8),
        (0.82, 1),
        (0.28, 1),
        (0, 0.72),
        (0, 0.28),
        (0.28, 0),
        (0.82, 0),
        (1, 0.2),
        (1, 0.45),
        (0.52, 0.45),
        (0.52, 0.62),
        (0.74, 0.62),
        (0.74, 0.28),
        (0.3, 0.24),
        (0.3, 0.76),
        (0.76, 0.76),
        (1, 0.62)]],
 'K': [[(0, 0),
        (0.26, 0),
        (0.26, 0.38),
        (0.62, 0),
        (1, 0),
        (0.58, 0.48),
        (1, 1),
        (0.64, 1),
        (0.26, 0.6),
        (0.26, 1),
        (0, 1)]],
 'N': [[(0, 0),
        (0.19, 0),
        (0.19, 0.6),
        (0.81, 0),
        (1, 0),
        (1, 1),
        (0.81, 1),
        (0.81, 0.4),
        (0.19, 1),
        (0, 1)]],
 'P': [[(0, 0),
        (0.26, 0),
        (0.26, 0.4),
        (0.78, 0.4),
        (1, 0.62),
        (0.76, 1),
        (0, 1)],
       [(0.26, 0.6), (0.62, 0.6), (0.62, 0.82), (0.26, 0.82)]],
 'R': [[(0, 0),
        (0.26, 0),
        (0.26, 0.4),
        (0.52, 0.4),
        (0.8, 0),
        (1, 0),
        (0.68, 0.5),
        (1, 0.72),
        (0.76, 1),
        (0, 1)],
       [(0.26, 0.6), (0.6, 0.6), (0.6, 0.82), (0.26, 0.82)]],
 'T': [[(0, 1),
        (1, 1),
        (1, 0.83),
        (0.595, 0.83),
        (0.595, 0),
        (0.405, 0),
        (0.405, 0.83),
        (0, 0.83)]]}

# Letter boxes (x0, x1, y_top, y_bottom) and sprocket holes
# (count, w, h, x_start, step, y_top), measured from stock CC icons.
GEOM = {'MAIN': {'first': (6.5, 17.5, 10, 28),
          'holes': (3, 2, 2, 22, 4, 10),
          'second': (23, 33, 18, 32)},
 'OL': {'first': (6.5, 17.5, 10, 28),
        'holes': (3, 2, 2, 22, 4, 10),
        'second': (23, 33, 18, 32)},
 'QGRID': {'first': (12, 30, 14, 38),
           'holes': (4, 4, 4, 41, 9, 12),
           'second': (52.9, 74, 28, 46)},
 'VALS': {'first': (8.5, 23.4, 10.1, 34.6),
          'holes': (4, 4.1, 2.7, 30.9, 6.77, 8.8),
          'second': (40.4, 53.9, 21, 40)}}

# Simplified can+strip frame outline (screen coords, y down).
FRAME = {'MAIN': [(21, 16),
          (32, 16),
          (34, 11),
          (32, 8),
          (21, 8),
          (21, 6),
          (15, 6),
          (15, 4),
          (8, 4),
          (8, 6),
          (2, 6),
          (2, 32),
          (21, 32)],
 'OL': [(21, 16),
        (32, 16),
        (34, 11),
        (32, 8),
        (21, 8),
        (21, 6),
        (15, 6),
        (15, 4),
        (8, 4),
        (8, 6),
        (2, 6),
        (2, 32),
        (21, 32)],
 'QGRID': [(49, 24),
           (73, 24),
           (76, 16),
           (73, 10.2),
           (38, 10),
           (38, 6),
           (28, 6),
           (28, 2),
           (14, 2),
           (14, 6),
           (3, 6),
           (3, 46),
           (49, 46)],
 'VALS': [(36.3, 18.3),
          (55, 18.3),
          (58, 12),
          (55, 7.4),
          (29.5, 7.4),
          (29.5, 4.7),
          (20, 4.7),
          (20, 2),
          (10.5, 2),
          (10.5, 4.7),
          (1, 4.7),
          (1, 40),
          (36.3, 40)]}

# Boxes for characters 2-4 of 4-character labels (5207/5219/800T).
REST = {'MAIN': [(21.5, 27.0, 16.5, 23.5),
          (27.5, 33.0, 16.5, 23.5),
          (24.0, 29.5, 24.5, 31.5)],
 'OL': [(21.5, 27.0, 16.5, 23.5),
        (27.5, 33.0, 16.5, 23.5),
        (24.0, 29.5, 24.5, 31.5)],
 'QGRID': [(50, 57.6, 28, 46), (58.4, 66, 28, 46), (66.8, 74.4, 28, 46)],
 'VALS': [(37.5, 43.7, 21, 40), (44.4, 50.6, 21, 40), (51.3, 57.5, 21, 40)]}

# Digit boxes for the Kodak A layout, keyed by digit count.
DIGITS = {'MAIN': {2: [(22.2, 28.2, 17.5, 32), (28.8, 34.8, 17.5, 32)],
          3: [(21.4, 25.6, 17.5, 32),
              (26.0, 30.2, 17.5, 32),
              (30.6, 34.8, 17.5, 32)]},
 'OL': {2: [(22.2, 28.2, 17.5, 32), (28.8, 34.8, 17.5, 32)],
        3: [(21.4, 25.6, 17.5, 32),
            (26.0, 30.2, 17.5, 32),
            (30.6, 34.8, 17.5, 32)]},
 'QGRID': {2: [(51.5, 62.5, 26, 46), (64.0, 75.0, 26, 46)],
           3: [(50.0, 58.0, 26, 46),
               (58.8, 66.8, 26, 46),
               (67.6, 75.6, 26, 46)]},
 'VALS': {2: [(38.5, 47.5, 21, 40), (48.5, 57.5, 21, 40)],
          3: [(37.2, 43.7, 21, 40),
              (44.4, 50.9, 21, 40),
              (51.6, 58.1, 21, 40)]}}

# (label, kind, address in target image) -- our allocation in dead
# pools of the stock image; OL/QGRID share the MAIN payload.
ICON_ALLOCATION = [('ET', 'VALS', 4040220),
 ('ET', 'MAIN', 4040944),
 ('NC', 'VALS', 4042352),
 ('NC', 'MAIN', 4043112),
 ('EB', 'VALS', 4044592),
 ('EB', 'MAIN', 4045380),
 ('NN', 'VALS', 4046920),
 ('NN', 'MAIN', 4047644),
 ('RA', 'VALS', 4049052),
 ('RA', 'MAIN', 4049812),
 ('FC', 'VALS', 4051296),
 ('FC', 'MAIN', 4052056),
 ('NF', 'VALS', 4053536),
 ('NF', 'MAIN', 4054260),
 ('PF', 'VALS', 4055668),
 ('PF', 'MAIN', 4056400),
 ('5207', 'VALS', 26260800),
 ('5207', 'MAIN', 14645476),
 ('5219', 'VALS', 27827072),
 ('5219', 'MAIN', 4073516),
 ('800T', 'VALS', 4075504),
 ('800T', 'MAIN', 4076504),
 ('P400', 'VALS', 4061472),
 ('P400', 'MAIN', 4062768),
 ('G200', 'VALS', 4064064),
 ('G200', 'MAIN', 4067040),
 ('K64', 'VALS', 4071024),
 ('K64', 'MAIN', 4071936)]
FILM_LABELS = ['ET', 'NC', 'EB', 'NN', 'RA', 'FC', 'NF', 'PF', '5207', '5219', '800T', 'P400', 'G200', 'K64']

def _w(b, a):
    return struct.unpack_from("<I", b, a)[0]


def parse_gvff(data, base=0):
    """Parse a GVFF payload -> (length, paints, [(hdr, cmds, coords)])."""
    assert data[base:base + 4] == b"GVFF", hex(base)
    hdr, npaths, npaints = struct.unpack_from("<3I", data, base + 0x10)
    pos = base + hdr
    paints = [data[pos + i * 36:pos + (i + 1) * 36]
              for i in range(npaints)]
    pos += npaints * 36
    paths = []
    for _ in range(npaths):
        ph = data[pos:pos + 44]
        ncmd, cbytes = struct.unpack_from("<2I", data, pos + 44)
        pos += 52
        cmds = list(data[pos:pos + ncmd])
        pos += (ncmd + 4) & ~3
        coords = struct.unpack_from(f"<{cbytes // 4}f", data, pos)
        pos += cbytes
        paths.append((ph, cmds, coords))
    return pos - base, paints, paths


def load_templates(stock):
    """Extract header/paints/path-headers from the stock CLASSIC
    CHROME GVFF payloads in the user-supplied stock image.

    This is the build-time extraction step: no stock icon bytes are
    stored in this repository."""
    templates = {}
    for kind, cid in CC_IDS.items():
        w, h, flags, ptr = struct.unpack_from(
            "<HHII", stock, ICO_BASE + cid * 12)
        assert (w, h) == DIMS[kind], (kind, w, h)
        _ln, paints, paths = parse_gvff(stock, ptr)
        templates[kind] = dict(w=w, h=h, hdr=stock[ptr:ptr + 0x38],
                               paints=paints, paths=paths)
    return templates


def _area(pts):
    return .5 * sum(pts[i][0] * pts[(i + 1) % len(pts)][1]
                    - pts[(i + 1) % len(pts)][0] * pts[i][1]
                    for i in range(len(pts)))


def _map_poly(poly, box, sign):
    x0, x1, yt, yb = box
    m = [(x0 + u * (x1 - x0), -(yt + (1 - v) * (yb - yt)))
         for u, v in poly]
    if _area(m) * sign < 0:
        m.reverse()
    return m


def _encode_path(template, paint, subs):
    hdr = bytearray(template)
    struct.pack_into("<I", hdr, 0x10, paint)
    struct.pack_into("<I", hdr, 0x18, 0x1900)
    cmds, coords = [], []
    for s in subs:
        cmds += [2] + [4] * (len(s) - 1) + [0]
        for x, y in s:
            coords += [x, y]
    return (bytes(hdr) + struct.pack("<2I", len(cmds), len(coords) * 4)
            + bytes(cmds) + b"\0" * (((len(cmds) + 4) & ~3) - len(cmds))
            + struct.pack(f"<{len(coords)}f", *coords))


def _build(label, kind, templates, rest_boxes):
    st = templates[kind]
    w, h = st["w"], st["h"]
    g = GEOM[kind]
    bg_idx = _w(st["paths"][0][0], 0x10)
    fg_idx = _w(st["paths"][1][0], 0x10)
    paints = [st["paints"][bg_idx], st["paints"][fg_idx]]
    bg = [[(0, -h), (w, -h), (w, 0), (0, 0)]]
    frame = [(x, -y) for x, y in FRAME[kind]]
    if _area(frame) < 0:
        frame.reverse()
    subs = [frame]
    n, hw, hh, hx, step, hy = g["holes"]
    for i in range(n):
        hx0 = hx + i * step
        hole = [(hx0, -hy), (hx0 + hw, -hy),
                (hx0 + hw, -(hy + hh)), (hx0, -(hy + hh))]
        if _area(hole) > 0:
            hole.reverse()
        subs.append(hole)
    for j, poly in enumerate(GLYPH[label[0]]):
        subs.append(_map_poly(poly, g["first"], -1 if j == 0 else 1))
    for ch, box in zip(label[1:], rest_boxes):
        for j, poly in enumerate(GLYPH[ch]):
            subs.append(_map_poly(poly, box, 1 if j == 0 else -1))
    hdr = bytearray(st["hdr"])
    struct.pack_into("<2I", hdr, 0x14, 2, 2)   # n_paths=2, n_paints=2
    payload = (bytes(hdr) + b"".join(paints)
               + _encode_path(st["paths"][0][0], 0, bg)
               + _encode_path(st["paths"][1][0], 1, subs))
    ln, _paints, paths = parse_gvff(payload, 0)
    assert ln == len(payload) and len(paths) == 2
    for _hdr, _cmds, coords in paths:
        xs, ys = coords[0::2], coords[1::2]
        assert min(xs) >= 0 and max(xs) <= w, (label, kind)
        assert min(ys) >= -h and max(ys) <= 0, (label, kind)
    return payload


def build_icon(label, kind, templates):
    """2/4-char label icon (ET..PF, 5207/5219/800T)."""
    rest = [GEOM[kind]["second"]] if len(label) == 2 else REST[kind]
    return _build(label, kind, templates, rest)


def build_kodak_icon(label, kind, templates):
    """A-layout Kodak icon: P400 / G200 / K64, full number lower right."""
    return _build(label, kind, templates, DIGITS[kind][len(label) - 1])


def generated_regions(stock):
    """addr -> bytes for every icon payload plus the ICO_EXT table.

    ICO_EXT entries are (w, h, flags, payload_ptr); entry 0xb21 is a
    small stock-payload pointer kept as a plain tuple -- it points
    into the user-supplied stock image, no stock bytes are copied."""
    templates = load_templates(stock)
    regions = {}
    ptrs = {}
    for label, kind, addr in ICON_ALLOCATION:
        if label in ("P400", "G200", "K64"):
            data = build_kodak_icon(label, kind, templates)
        else:
            data = build_icon(label, kind, templates)
        regions[addr] = data
        ptrs[(label, kind)] = addr
    entries = [(20, 24, 1, 0x5417c8)]          # id 0xb21
    for label in FILM_LABELS:
        entries.append((150, 42, 1, ptrs[(label, "VALS")]))
        entries.append((36, 36, 1, ptrs[(label, "MAIN")]))
        entries.append((36, 36, 1, ptrs[(label, "MAIN")]))   # OL
        entries.append((36, 36, 1, ptrs[(label, "MAIN")]))   # QGRID
    regions[ICO_EXT] = b"".join(
        struct.pack("<HHII", *e) for e in entries)
    return regions
