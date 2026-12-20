"""Fastboot differential patch table generation.

The mini ffboot carries a checksummed table of patch hunks grouped by
the segment they belong to. The low-RAM executor (src/asm/executor.s)
applies each group when that segment has finished loading from the
internal flash, so the camera cold-boots its stock firmware and the
29-film target image is reconstructed in RAM only. Nothing is ever
written to internal storage.
"""
import struct

CODE_VA = 0x24200
STATE_VA = 0x24C00
TABLE_VA = 0x24D00
FFBOOT_LEN = 0x31000
HEADER_LEN = 64
DESC_LEN = 48
GROUP_COUNT = 8
PAYLOAD_OFF = HEADER_LEN + GROUP_COUNT * DESC_LEN  # 448
TABLE_MAGIC = 0x46325458  # 'XT2F'
STATE_MAGIC = 0x53525458  # 'XT2S'
END_MAGIC = 0x45425458    # 'XTBE'
VERSION = 1

HOOK_LOADER = 0x69C
HOOK_B = [0xCF7514, 0xCF757C, 0xCF75BC]
ENTRY = [CODE_VA, CODE_VA + 0x20, CODE_VA + 0x40, CODE_VA + 0x60]

SEG_RANGES = {
    "seg0": (0xB51000, 0xFB1000),
    "seg1": (0x13D4000, 0x1AAA000),
    "gvff": (0x1E0000, 0x5FD28C),
    "resource": (0x24B7000, 0x2C5A000),
}
# FujiMod preload edits in seg0: never overwritten by the differential.
EXCLUSIONS = [(0xCE4358, 0xCE435C), (0xCE5050, 0xCE50A0),
              (0xCE51AC, 0xCE51B0)]
HOOK_SITES = [(h, h + 4) for h in HOOK_B]

# group: name, segment, prerequisite applied-mask, anchors
# [(address, expected word)] checked before the group is applied.
GROUPS = [
    ("A_seg0", "seg0", 0x00, [(0xB51004, 0x00B51000), (0xCF7514, 0xE1A09000)]),
    ("B1_seg1", "seg1", 0x01, [(0x13D4004, 0x0013D4000), (0x1800000, 0xE1D530B4)]),
    ("B2_gvff_body", "gvff", 0x01, [(0x1E0000, 0x00180014), (0x3DA61C, 0x46465647)]),
    ("commit_seg0_lx32", "seg0", 0x05, [(0x3DA61C, 0x46465647), (0xB51004, 0x00B51000)]),
    ("commit_seg1_stub_bases", "seg1", 0x06, [(0x3DA61C, 0x46465647), (0x13D4004, 0x0013D4000)]),
    ("B3_resource_base", "resource", 0x01, [(0x24C0000, 0xE3A02000), (0x2600000, 0xE14B29DC)]),
    ("commit_resource_lx32", "resource", 0x24, [(0x3DA61C, 0x46465647), (0x24C0000, 0xE3A02000)]),
    ("commit_iq_parent", "seg0", 0x22, [(0x13D4004, 0x0013D4000), (0x24C0000, 0xE3A02000)]),
]

# Deferred intervals: (start, end, group). Pointers into the LX32 table
# area must only be published after the GVFF body group has landed, so
# these words are moved from their segment group to a commit group.
DEFERRED = []
for _s in (0xEBCE0C, 0xEDBA08, 0xEE5158, 0xEEA344, 0xEDAABC, 0xED9F04,
           0xE8DE50, 0xEDBAFC):
    DEFERRED.append((_s, _s + 8, 3))          # menu node val/disp -> LX32
for _s in (0xF9A64C, 0xF9A650, 0xF9A654, 0xF9A660, 0xF9A664, 0xF9A668,
           0xF9A66C, 0xF9A670, 0xF9A674):
    DEFERRED.append((_s, _s + 4, 3))          # conversion slots -> LX32
for _s in (0xE7C5F8, 0xE7C888, 0xE7C890, 0xE7C898):
    DEFERRED.append((_s, _s + 4, 3))          # capability slots -> LX32
for _s in (0x190BD1C, 0x190BDA4, 0x190BE40):
    DEFERRED.append((_s, _s + 8, 4))          # cave-A stub bases -> LX32
for _s in (0x2758AEC, 0x2758B7C, 0x2758C58, 0x2758CE4, 0x2758D70,
           0x27590CC):
    DEFERRED.append((_s, _s + 8, 6))          # MSG base movw/movt -> LX32
DEFERRED.append((0x2781CD4, 0x2781CD4 + 53 * 12, 6))  # ICO_EXT icons
DEFERRED.append((0xEB53CC, 0xEB53D4, 7))      # IQ parent pointers


def fnv1a(data: bytes, h: int = 0x811C9DC5) -> int:
    for x in data:
        h ^= x
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def align4(x: int) -> int:
    return (x + 3) & ~3


def enc_bl(src: int, dst: int) -> int:
    d = (dst - (src + 8)) >> 2
    assert -0x800000 <= d <= 0x7FFFFF, (hex(src), hex(dst))
    return 0xEB000000 | (d & 0xFFFFFF)


def segment_group(addr: int) -> int:
    for name, gid in (("seg0", 0), ("seg1", 1), ("gvff", 2),
                      ("resource", 5)):
        lo, hi = SEG_RANGES[name]
        if lo <= addr < hi:
            return gid
    raise AssertionError(f"diff outside staged segments: {addr:#x}")


def build_groups(stock: bytes, target: bytes):
    """Split the stock->target diff into per-segment hunk groups."""
    regs = []
    for i in range(len(stock)):
        if stock[i] != target[i]:
            if regs and i - regs[-1][1] <= 8:
                regs[-1][1] = i + 1
            else:
                regs.append([i, i + 1])
    groups = [[] for _ in range(GROUP_COUNT)]
    for s, e in regs:
        cuts = [(s, e, segment_group(s))]
        for ds, de, g in DEFERRED:
            nxt = []
            for a, b, gg in cuts:
                if de <= a or ds >= b:
                    nxt.append((a, b, gg))
                else:
                    if a < ds:
                        nxt.append((a, ds, gg))
                    nxt.append((max(a, ds), min(b, de), g))
                    if de < b:
                        nxt.append((de, b, gg))
            cuts = nxt
        for a, b, g in cuts:
            if b > a and stock[a:b] != target[a:b]:
                groups[g].append((a, b))
    # Audit: every diff byte covered exactly once, no exclusion/hook
    # overlap, hunks inside their segment.
    covered = bytearray(len(stock))
    for g, hunks in enumerate(groups):
        lo, hi = SEG_RANGES[GROUPS[g][1]]
        for a, b in hunks:
            assert lo <= a < b <= hi, (g, hex(a), hex(b))
            assert b - a <= 0x10000
            for xs, xe in EXCLUSIONS + HOOK_SITES:
                assert b <= xs or a >= xe, (g, hex(a), hex(b), hex(xs))
            for i in range(a, b):
                covered[i] += 1
    for i in range(len(stock)):
        if stock[i] != target[i]:
            assert covered[i] == 1, f"diff byte coverage != 1 at {i:#x}"
        else:
            assert covered[i] <= 1, f"hunk overlap at {i:#x}"
    return groups


def group_payload(hunks, target: bytes) -> bytes:
    out = bytearray()
    for a, b in hunks:
        data = target[a:b]
        out += struct.pack("<II", a, len(data))
        out += data
        out += b"\0" * (align4(len(data)) - len(data))
    out += struct.pack("<II", 0, 0)
    return bytes(out)


def build_table(groups, target: bytes):
    """Serialise groups into the checksummed executor table.

    Commit groups (3, 4, 6, 7) are folded into their primary groups
    by the caller (see build.py MERGE), so their payloads here are the
    empty terminator; descriptors and prerequisite masks are kept so
    the executor state machine is unchanged from the approved build.
    """
    full_payloads = [group_payload(h, target) for h in groups]
    offsets, pos = [], PAYLOAD_OFF
    for p in full_payloads:
        offsets.append(pos)
        pos += len(p)
    table_len = pos + 4  # end sentinel
    assert TABLE_VA + table_len <= FFBOOT_LEN, (hex(table_len),
                                                hex(TABLE_VA + table_len))
    table = bytearray(table_len)
    # Deterministic reserved fill so Stage-A proves the whole reserved
    # area survived in low RAM (payload checksum covers it).
    for i in range(PAYLOAD_OFF, table_len - 4):
        table[i] = (0xA5 ^ (i * 37) ^ (i >> 3)) & 0xFF
    struct.pack_into("<I", table, table_len - 4, END_MAGIC ^ table_len)
    descs = []
    for gid, (name, seg, prereq, anchors) in enumerate(GROUPS):
        payload = full_payloads[gid]
        off = offsets[gid]
        table[off:off + len(payload)] = payload
        lo, hi = SEG_RANGES[seg]
        desc = struct.pack(
            "<12I", gid, prereq, off, len(payload), len(groups[gid]),
            fnv1a(payload), anchors[0][0], anchors[0][1],
            anchors[1][0], anchors[1][1], lo, hi,
        )
        assert len(desc) == DESC_LEN
        table[HEADER_LEN + gid * DESC_LEN:
              HEADER_LEN + (gid + 1) * DESC_LEN] = desc
        descs.append({
            "id": gid, "name": name, "segment": seg,
            "prereq_mask": prereq, "payload_offset": off,
            "payload_len": len(payload), "hunks": len(groups[gid]),
            "span_bytes": sum(b - a for a, b in groups[gid]),
            "checksum": hex(fnv1a(payload)),
            "anchors": [[hex(a), hex(v)] for a, v in anchors],
        })
    header = struct.pack(
        "<16I", TABLE_MAGIC, VERSION, HEADER_LEN, GROUP_COUNT, table_len,
        0, 0, 2, CODE_VA, STATE_VA, FFBOOT_LEN, DESC_LEN,
        0x58544231, 0x58544232, 0x58544233, END_MAGIC,
    )
    table[0:HEADER_LEN] = header
    struct.pack_into("<I", table, 24,
                     fnv1a(bytes(table[PAYLOAD_OFF:table_len])))
    hdr = bytearray(table[:PAYLOAD_OFF])
    struct.pack_into("<I", hdr, 20, 0)
    struct.pack_into("<I", table, 20, fnv1a(bytes(hdr)))
    return bytes(table), descs
