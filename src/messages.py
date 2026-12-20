"""Added-film name/intro message entries, as text source.

The strings below are our own short labels/descriptions (film names
themselves are trademarks of their owners -- see README).  They are
encoded at build time into the stock 66-byte MSG entry format
(28 UTF-16-ish code units, ASCII offset by 0xe100, then a 10-byte
property tail), so no stock message bytes are stored in this repo.

Two copies exist in the target image:
  * LX32 copy at 0x3debb0, ids 0xc93..0xcc1 -- Chinese names/intros
    following the stock localisation convention (localise only where
    stock localises), plus the FX Blue and COLOR CHROME EFFECT rows.
  * Resource-segment copy at 0x2781050, ids 0xc93..0xcae -- the
    earlier English name/intro set, followed by zeroed entries
    0xcaf..0xcbd.
"""
import struct

MSG_LX32 = 0x3DEBB0
MSG_RESOURCE = 0x2781050
MSG_FIRST_ID = 0xC8E

# Property tails by entry role: name / intro / bracket name.
PROPS = [bytes.fromhex(x) for x in (
    "7c01d8001e0024003000",
    "3c0038011e0024003000",
    "640060001e0024003000",
)]
PROPS_PLAIN = bytes.fromhex("000000001e0024003000")

# (name, intro) for the 14 added films, ids 0xc93.. in steps of 3
# (name, intro, bracket name = name again).
FILM_MESSAGES_ZH = [
    ("ETERNA/影院", "柔和色彩丰富阴影"),
    ("经典Neg.", "硬色调增强色彩"),
    ("ETERNA BLEACH BYPASS", "低饱和度高对比度"),
    ("NOSTALGIC Neg.", "琥珀高光丰富阴影"),
    ("REALA ACE", "忠实色彩硬色调"),
    ("FORTE CHROME", "超高饱和度高对比"),
    ("RICOH NEGATIVE", "褪色负片清晰色彩"),
    ("RICOH POSITIVE", "高饱和正片色彩"),
    ("KODAK VISION3 5207", "日光负片印片色彩"),
    ("KODAK VISION3 5219", "钨丝负片印片色彩"),
    ("CINESTILL 800T", "夜景钨丝负片色彩"),
    ("KODAK PORTRA 400", "柔和色彩自然肤色"),
    ("KODAK GOLD 200", "温暖金黄日常色彩"),
    ("KODAK KODACHROME 64", "浓郁红蓝经典反转"),
]
# FX Blue row + options (ids 0xcab..0xcae), then CCE name (0xcc1,
# after the Kodak entries above).
FX_MESSAGES_ZH = ["彩色FX蓝色", "关", "弱", "强"]
CCE_MESSAGE_ZH = "色彩效果"

FILM_MESSAGES_EN = [
    ("ETERNA", "Soft, low-saturation color"),
    ("CLASSIC Neg.", "Hard tonality, rich color"),
    ("ETERNA BLEACH BYPASS", "High contrast, low color"),
    ("NOSTALGIC Neg.", "Amber highlights, rich tone"),
    ("REALA ACE", "Faithful color, crisp tone"),
    ("FORTE CHROME", "Vivid reversal film"),
    ("RICOH NEGATIVE", "Ricoh negative film"),
    ("RICOH POSITIVE", "Ricoh positive film"),
]
FX_MESSAGES_EN = ["COLOR CHROME FX BLUE", "OFF", "WEAK", "STRONG"]


def msg_entry(text, props):
    enc = b"".join(
        struct.pack("<H", ord(c) + 0xE100 if ord(c) < 128 else ord(c))
        for c in text)
    assert len(enc) <= 56, text
    return enc + b"\0" * (56 - len(enc)) + props


def _film_entries(films):
    out = []
    for name, intro in films:
        out.append(msg_entry(name, PROPS[0]))
        out.append(msg_entry(intro, PROPS[1]))
        out.append(msg_entry(name, PROPS[2]))
    return out


# Placeholder entries 0xc8e..0xc92 heading both copies (stock-style
# debug names; first code unit is a plain '?', the rest use the
# usual ASCII offset, except "?AM?" which is plain throughout).
PLACEHOLDER_MESSAGES = [
    ("?AM?", True, "010001001e0024003000"),
    ("?MSG_ITEM_COPYRIGHT", False, "010001001e0024003000"),
    ("?MSG_TITLE_ADDRESS_SET", False, "010001001e0024003000"),
    ("?MSG_SH_CONNECT_INFO", False, "000000001e0024003000"),
    ("?MSG_LINKUP_ACCESS_POINT", False, "000000001e0024003000"),
]


def _placeholder_entries():
    out = []
    for text, plain, props in PLACEHOLDER_MESSAGES:
        units = [ord(text[0])]
        units += [ord(c) if plain else ord(c) + 0xE100
                  for c in text[1:]]
        enc = b"".join(struct.pack("<H", u) for u in units)
        out.append(enc + b"\0" * (56 - len(enc))
                   + bytes.fromhex(props))
    return b"".join(out)


def generated_regions():
    """addr -> bytes for both MSG copies."""
    regions = {}
    regions[MSG_LX32] = _placeholder_entries()
    regions[MSG_RESOURCE] = _placeholder_entries()
    # LX32 copy: 8 films, FX row, 6 Kodak/cine films, CCE name.
    entries = _film_entries(FILM_MESSAGES_ZH[:8])
    entries += [msg_entry(t, PROPS_PLAIN) for t in FX_MESSAGES_ZH]
    entries += _film_entries(FILM_MESSAGES_ZH[8:])
    entries.append(msg_entry(CCE_MESSAGE_ZH, PROPS_PLAIN))
    assert len(entries) == 0xCC1 - 0xC93 + 1
    regions[MSG_LX32 + (0xC93 - MSG_FIRST_ID) * 66] = b"".join(entries)
    # Resource copy: English set + FX row, then zeroed entries.
    entries = _film_entries(FILM_MESSAGES_EN)
    entries += [msg_entry(t, PROPS_PLAIN) for t in FX_MESSAGES_EN]
    assert len(entries) == 0xCAE - 0xC93 + 1
    regions[MSG_RESOURCE + (0xC93 - MSG_FIRST_ID) * 66] = b"".join(entries)
    regions[MSG_RESOURCE + (0xCAF - MSG_FIRST_ID) * 66] = \
        b"\0" * (66 * (0xCBD - 0xCAF + 1))
    return regions
