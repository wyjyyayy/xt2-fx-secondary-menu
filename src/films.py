"""Film lineup and FX Blue behaviour definition (v35).

29 films: all 15 stock films kept, 14 added. Reserved film-number
values 20-23 are never assigned (they are special instructions to the
settings engine, not free slots).
"""

# (display name, UI value, origin) in direct-list display order.
# Grouped surfaces collapse the monochrome/ACROS filter variants into
# group rows; the Q grid lists every row individually.
FILMS = [
    ("PROVIA/Standard", 0, "stock"),
    ("Velvia/Vivid", 3, "stock"),
    ("ASTIA/Soft", 1, "stock"),
    ("CLASSIC CHROME", 14, "stock"),
    ("ETERNA", 24, "added-fujifilm"),
    ("CLASSIC Neg.", 6, "added-fujifilm"),
    ("ETERNA BLEACH BYPASS", 4, "added-fujifilm"),
    ("NOSTALGIC Neg.", 25, "added-fujifilm"),
    ("REALA ACE", 26, "added-fujifilm"),
    ("FORTE CHROME", 27, "added-fujifilm"),
    ("RICOH NEGATIVE", 2, "added-other"),
    ("RICOH POSITIVE", 28, "added-other"),
    ("Kodak Vision3 5207", 29, "added-other"),
    ("Kodak Vision3 5219", 30, "added-other"),
    ("CineStill 800T", 31, "added-other"),
    ("KODAK PORTRA 400", 32, "added-other"),
    ("KODAK GOLD 200", 33, "added-other"),
    ("KODAK KODACHROME 64", 34, "added-other"),
    ("PRO Neg. Hi", 13, "stock"),
    ("PRO Neg. Std", 12, "stock"),
    # stock monochrome / ACROS filter variants and SEPIA (9 rows)
    ("MONOCHROME", None, "stock"),
    ("MONOCHROME + Ye FILTER", None, "stock"),
    ("MONOCHROME + R FILTER", None, "stock"),
    ("MONOCHROME + G FILTER", None, "stock"),
    ("ACROS", None, "stock"),
    ("ACROS + Ye FILTER", None, "stock"),
    ("ACROS + R FILTER", None, "stock"),
    ("ACROS + G FILTER", None, "stock"),
    ("SEPIA", None, "stock"),
]

assert len(FILMS) == 29
FILM_ORDER = [name for name, _ui, _origin in FILMS]

# COLOR CHROME FX BLUE: right-key secondary menu in the direct
# film-selection layer, Fujifilm colour films only. Non-Fujifilm films
# (RICOH pair, cine/Kodak films), monochrome and SEPIA have no
# secondary entry and FX Blue never stacks on them.
# Strength is remembered per film within the current boot only and
# defaults to OFF at every boot. COLOR CHROME EFFECT is separate:
# I.Q. menu only (between GRAIN EFFECT and FX BLUE), never in the
# secondary menu, global OFF/WEAK/STRONG, stackable with FX Blue.
FX_ELIGIBLE = [name for name, _ui, origin in FILMS
               if origin in ("stock", "added-fujifilm")
               and name not in ("MONOCHROME", "SEPIA")
               and "FILTER" not in name and not name.startswith("ACROS")]

# Per-film FX Blue strength multipliers (WEAK, STRONG), self-calibrated
# matrix approximations -- not Fujifilm stock parameters. OFF is
# identity for every film. CLASSIC CHROME / PRO Neg. Hi are halved
# (not bypassed) so they do not turn cyan; NOSTALGIC Neg. is stronger.
FX_MULTIPLIERS = {
    "CLASSIC CHROME": (0.25, 0.5),
    "PRO Neg. Hi": (0.25, 0.5),
    "NOSTALGIC Neg.": (1.5, 2.5),
}
FX_MULTIPLIER_DEFAULT = (1.0, 2.0)

RESERVED_VALUES = (20, 21, 22, 23)  # never assigned to any film
assert not ({ui for _n, ui, _o in FILMS if ui is not None}
            & set(RESERVED_VALUES))
