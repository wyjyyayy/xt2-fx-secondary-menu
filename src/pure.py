"""Expand the pure internal-flash image from the official FWUP0010.DAT.

Used only for the offline equivalence simulation in build.py: it
reconstructs what the camera's own cold boot loads into RAM, so the
executor's group application can be simulated in every B-event order
without hardware. The DAT is byte-inverted; FFLZ segments use a token
stream (token < 128: that many literals; token >= 128: back-reference
with dist = ((token & 127) << 4) | (tail >> 4), count = tail & 15).
"""
import struct

BIAS = 0x25C                 # inverted-DAT offset = BIAS + flash offset
TABLE_FLASH = 0x120000       # segment table in flash
TABLE_VA = 0x950000          # segment table in RAM / SD image
LOADER_FLASH = 0x20000
LOADER_LEN = 0x40000
RESOURCE_VA = 0x24B7000
RESOURCE_LEN = 0x7A3000
IMAGE_LEN = 0x2C5A000        # SD ffboot length


def unpack_fflz(data: bytes, start: int) -> bytes:
    size, packed, pages, page_size, method = struct.unpack_from(
        "<5I", data, start)
    assert (page_size, method) == (0x4000, 4)
    assert pages == (packed + 0x3FFF) // 0x4000
    stream = data[start + 20:start + packed]
    out = bytearray()
    pos = 0
    while pos < len(stream):
        token = stream[pos]
        pos += 1
        if token < 128:
            out.extend(stream[pos:pos + token])
            pos += token
        else:
            tail = stream[pos]
            pos += 1
            dist = ((token & 127) << 4) | (tail >> 4)
            cnt = tail & 15
            src = len(out) - dist
            assert src >= 0
            if cnt:
                pat = bytes(out[src:src + min(dist, cnt)])
                out.extend((pat * ((cnt + len(pat) - 1) // len(pat)))[:cnt])
    assert pos == len(stream)
    assert len(out) == size
    return bytes(out)


def load_pure_image(dat: bytes) -> bytes:
    inv = dat.translate(bytes(range(255, -1, -1)))
    tbl_off = BIAS + TABLE_FLASH
    rows = []
    for n in range(16):
        r = struct.unpack_from("<9I", inv, tbl_off + 0x40 + n * 36)
        rows.append(r)
        if r[0] == 0xFF:
            break
    by_id = {r[0]: r for r in rows}
    pure = bytearray(IMAGE_LEN)
    pure[0:LOADER_LEN] = inv[BIAS + LOADER_FLASH:
                             BIAS + LOADER_FLASH + LOADER_LEN]
    for sid in (0, 1, 2, 3, 4):
        r = by_id[sid]
        pure[r[1]:r[1] + r[2]] = inv[BIAS + r[5]:BIAS + r[5] + r[2]]
    pure[TABLE_VA:TABLE_VA + 0x400] = inv[tbl_off:tbl_off + 0x400]
    for sid in (5, 6):
        r = by_id[sid]
        dec = unpack_fflz(inv, BIAS + r[5])
        pure[r[1]:r[1] + len(dec)] = dec
    pure[RESOURCE_VA:RESOURCE_VA + RESOURCE_LEN] = \
        inv[BIAS + by_id[7][5]:BIAS + by_id[7][5] + RESOURCE_LEN]
    return bytes(pure)
