#!/usr/bin/env python3
"""Build the X-T2 FX secondary-menu SD-boot package (v35 equivalent).

Inputs (you supply them locally; nothing Fujifilm is in this repo):
  input/ffboot.bin    stock X-T2 4.41 recovery SD image (Fujimod
                      recovery zip for X-T2 4.41)
  input/ffsys.bin     stock 2 KiB DDR configuration, same zip
  input/FWUP0010.DAT  official Fujifilm X-T2 firmware 4.41

Output: out/ffboot.bin + out/ffsys.bin -- copy exactly those two
files to the root of a FAT32 card, slot 1. See README.md.

Requires: Python 3.10+, clang and ld.lld (to assemble the executor).
The build is deterministic and self-auditing: input hashes, every
patch's stock bytes, the reconstructed target image hash, the final
ffboot hash and an offline executor simulation in all segment-load
orders are all verified before anything is written.
"""
import argparse
import hashlib
import itertools
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from table import (CODE_VA, END_MAGIC, ENTRY, EXCLUSIONS, FFBOOT_LEN,
                   GROUPS, HOOK_B, HOOK_LOADER, STATE_MAGIC, STATE_VA,
                   TABLE_VA, build_groups, build_table, enc_bl)
from pure import load_pure_image
from patches import ALL_PATCHES
import icons
import messages
import surfaces
import tables

EXPECTED = {
    # stock recovery ffboot.bin (46,505,984 B)
    "stock": "fff0913c8c9a51870e2e6e0da4aa5408a77c3ed508ea1c6157de0baa890006a2",
    # stock ffsys.bin (2,048 B), copied through unchanged
    "ffsys": "b1e52216d083b43b430b2abcb880ebf72ca055c0ff9623d23bc03bddcb539351",
    # official FWUP0010.DAT 4.41 (53,543,964 B)
    "dat": "dd02ec5a862cf0e6f03a519a600ed99435efa442848249945b13ca6d78fabb25",
    # reconstructed 29-film target image (RAM only, never written out)
    "target": "289d66713ee0e010c8d85f2a82046948ba47b5a95bb61cea6106b3570bb16a8c",
    # final mini ffboot.bin (200,704 B)
    "ffboot": "f516bc2d783357c23d0d596ae63bb5ac8737612e7f1a3ae284e7dd5297f80c07",
    # pure internal-flash image expanded from the DAT (simulation only)
    "pure": "2b134fc457ae9f6957dca509ee7e2fb5ed2ba8aecfbe906bc595976f8d798179",
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def check(name: str, data: bytes) -> None:
    got = sha(data)
    if got != EXPECTED[name]:
        raise SystemExit(f"{name}: SHA-256 mismatch\n  got      {got}\n"
                         f"  expected {EXPECTED[name]}\n"
                         "Wrong input file -- see README 'Build inputs'.")


def apply_patches(stock: bytes) -> bytes:
    """Apply the annotated patch modules to a copy of the stock image.

    Icon payloads, message entries, menu surfaces and the
    conversion/colour tables are not stored as literal bytes: they
    are generated here, with stock-derived template/row bytes
    extracted from the user-supplied stock image (see src/icons.py,
    src/messages.py, src/surfaces.py, src/tables.py)."""
    img = bytearray(stock)
    for addr, exp16, new, note in ALL_PATCHES:
        stock_slice = stock[addr:addr + len(new)]
        if sha(stock_slice)[:16] != exp16:
            raise SystemExit(f"patch at {addr:#x} ({note}): stock bytes "
                             "do not match the expected original")
        img[addr:addr + len(new)] = new
    regions = {}
    for gen in (icons.generated_regions(stock),
                messages.generated_regions(),
                surfaces.generated_regions(stock),
                tables.generated_regions()):
        for addr, data in gen.items():
            for other, odata in regions.items():
                if addr < other + len(odata) and other < addr + len(data):
                    raise SystemExit(
                        f"generated regions overlap at {addr:#x}")
            regions[addr] = data
    for addr, data in regions.items():
        img[addr:addr + len(data)] = data
    return bytes(img)


def assemble_executor() -> bytes:
    src = ROOT / "src/asm/executor.s"
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        ld = td / "executor.ld"
        ld.write_text(f"SECTIONS {{ . = {CODE_VA:#x}; "
                      ".text : { *(.text*) } .rodata : { *(.rodata*) } }\n")
        subprocess.run(["clang", "--target=armv7a-none-eabi", "-marm",
                        "-c", str(src), "-o", str(td / "executor.o")],
                       check=True)
        subprocess.run(["ld.lld", "-T", str(ld), str(td / "executor.o"),
                        "-o", str(td / "executor.elf")], check=True)
        data = (td / "executor.elf").read_bytes()
    e_phoff = struct.unpack_from("<I", data, 28)[0]
    e_phentsize, e_phnum = struct.unpack_from("<HH", data, 42)
    for i in range(e_phnum):
        p_type, p_offset, p_vaddr, _p, p_filesz = struct.unpack_from(
            "<IIIII", data, e_phoff + i * e_phentsize)
        if p_type == 1 and p_vaddr == CODE_VA and p_filesz:
            blob = data[p_offset:p_offset + p_filesz]
            assert CODE_VA + len(blob) <= STATE_VA, "executor too large"
            return blob
    raise SystemExit("executor PT_LOAD segment not found")


def make_mini(stock: bytes, dat: bytes, code: bytes, table: bytes) -> bytes:
    """Assemble the 200,704-byte mini ffboot.

    Layout: stock loader prefix (FujiMod preload edits reverted to
    pure-flash values from the DAT), Boot-0 at 0x24000 (MPIDR guard +
    boot_source=1 + power-hold trampoline copied from the stock image
    at 0x103000), executor at 0x24200, state at 0x24c00, patch table
    at 0x24d00, deterministic tail fill to 0x31000.
    """
    inv = dat.translate(bytes(range(255, -1, -1)))
    pure_loader = inv[0x2025C:0x2025C + 0x40000]
    mini = bytearray(b"\xff" * FFBOOT_LEN)
    mini[0:0x24000] = stock[0:0x24000]
    for a in range(0, 0x24000, 4):
        if pure_loader[a:a + 4] != stock[a:a + 4] and a != 0x20:
            mini[a:a + 4] = pure_loader[a:a + 4]
    # Boot-0 guard + norm, then the stock power-hold trampoline.
    guard = struct.pack("<5I", 0xEE100FB0, 0xE3100003, 0x0A000001,
                        0xE51FF004, 0x00000100)

    def movw(rd, imm):
        return 0x03000000 | (((imm >> 12) & 0xF) << 16) | (rd << 12) \
            | (imm & 0xFFF)

    def movt(rd, imm):
        return 0x03400000 | (((imm >> 12) & 0xF) << 16) | (rd << 12) \
            | (imm & 0xFFF)

    norm = struct.pack("<4I", movw(3, 0xE978), movt(3, 0),
                       0xE3A02001, 0xE5832000)
    tramp = stock[0x103000:0x1031D8]
    assert struct.unpack_from("<I", tramp, 0x50)[0] == 0x100
    blob = guard + norm + tramp
    mini[0x24000:0x24000 + len(blob)] = blob
    struct.pack_into("<I", mini, 0x20, 0x24000)  # reset literal -> Boot-0
    # Loader Stage-A hook.
    assert struct.unpack_from("<I", mini, HOOK_LOADER)[0] == 0xE1A06000
    struct.pack_into("<I", mini, HOOK_LOADER,
                     enc_bl(HOOK_LOADER, ENTRY[0]))
    mini[CODE_VA:CODE_VA + len(code)] = code
    # Zero the executor pad + state area, then state magics.
    for i in range(CODE_VA + len(code), TABLE_VA):
        mini[i] = 0
    struct.pack_into("<I", mini, STATE_VA, STATE_MAGIC)
    struct.pack_into("<I", mini, STATE_VA + 60, END_MAGIC)
    mini[TABLE_VA:TABLE_VA + len(table)] = table
    for i in range(TABLE_VA + len(table), FFBOOT_LEN):
        mini[i] = (0x5A ^ (i * 17) ^ (i >> 4)) & 0xFF
    return bytes(mini)


def simulate(pure: bytes, target: bytes, groups) -> int:
    """Mirror the executor state machine for every B-event order.

    Returns the residual diff vs the target image: the pure-vs-stock
    preload words plus the three installed hook words (283 bytes).
    """
    residual = None
    for order in itertools.permutations((1, 2, 3)):
        img = bytearray(pure)
        applied = [0]

        def apply(gid):
            if applied[0] & (1 << gid):
                return False
            if applied[0] & GROUPS[gid][2] != GROUPS[gid][2]:
                return False
            for a, b in groups[gid]:
                img[a:b] = target[a:b]
            applied[0] |= 1 << gid
            return True

        assert apply(0)
        for hook, entry in zip(HOOK_B, ENTRY[1:]):
            struct.pack_into("<I", img, hook, enc_bl(hook, entry))
        for event in order:
            assert apply({1: 1, 2: 2, 3: 5}[event])
            for gid in (3, 4, 6, 7):
                apply(gid)
        assert applied[0] == 0xFF
        residual = sum(1 for i in range(len(img)) if img[i] != target[i])
        assert residual == 283, residual
    return residual


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", default="input",
                    help="directory with stock ffboot.bin, ffsys.bin, "
                         "FWUP0010.DAT (default: input/)")
    ap.add_argument("--out", default="out",
                    help="output directory (default: out/)")
    args = ap.parse_args()
    inp, out = Path(args.input_dir), Path(args.out)

    stock = (inp / "ffboot.bin").read_bytes()
    ffsys = (inp / "ffsys.bin").read_bytes()
    dat = (inp / "FWUP0010.DAT").read_bytes()
    check("stock", stock)
    check("ffsys", ffsys)
    check("dat", dat)
    print("inputs verified")

    target = apply_patches(stock)
    check("target", target)
    for lo, hi in EXCLUSIONS:
        assert target[lo:hi] == stock[lo:hi]
    print(f"target image reconstructed ({len(ALL_PATCHES)} patches)")

    # Fold commit groups into their primary groups, exactly as the
    # hardware-approved v34/v35 build does: LX32 pointers are then
    # published by the primary group that loads their segment.
    groups_all = build_groups(stock, target)
    merge = {0: (0, 3, 7), 1: (1, 4), 2: (2,), 5: (5, 6)}
    groups = [[] for _ in range(8)]
    for gid, srcs in merge.items():
        for s in srcs:
            groups[gid] += groups_all[s]
        groups[gid].sort()
    table, descs = build_table(groups, target)
    margin = FFBOOT_LEN - TABLE_VA - len(table)
    print(f"patch table {len(table)} B, margin {margin} B, "
          f"hunks {[len(g) for g in groups]}")

    pure = load_pure_image(dat)
    check("pure", pure)
    residual = simulate(pure, target, groups)
    print(f"executor simulation: all 6 segment orders OK, "
          f"residual {residual} B (preload words + hook words)")

    code = assemble_executor()
    mini = make_mini(stock, dat, code, table)
    check("ffboot", mini)

    out.mkdir(parents=True, exist_ok=True)
    (out / "ffboot.bin").write_bytes(mini)
    (out / "ffsys.bin").write_bytes(ffsys)
    print(f"wrote {out}/ffboot.bin {len(mini)} B sha256 {sha(mini)}")
    print(f"wrote {out}/ffsys.bin  {len(ffsys)} B sha256 {sha(ffsys)}")
    print("Copy exactly these two files to the card root (slot 1).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
