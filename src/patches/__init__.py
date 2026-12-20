"""Annotated patch modules, applied in address order by build.py.

Each entry is (address, sha256(stock_bytes)[:16], new_bytes, note).
The builder verifies the stock slice before writing.

Only our own code/bound/pointer patches remain literal here.  Icon
payloads, message entries, menu surfaces and the conversion/colour
tables are generated at build time (src/icons.py, src/messages.py,
src/surfaces.py, src/tables.py), extracting any stock-derived
template/row bytes from the user-supplied stock image.
"""
from . import resource, seg0_hooks, seg1_fx_code

ALL_PATCHES = sorted(
    seg0_hooks.PATCHES + seg1_fx_code.PATCHES + resource.PATCHES,
    key=lambda p: p[0],
)

# No two patches may overlap.
for _a, _b in zip(ALL_PATCHES, ALL_PATCHES[1:]):
    assert _a[0] + len(_a[2]) <= _b[0], (hex(_a[0]), hex(_b[0]))
