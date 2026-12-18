#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe (<=1000 chars).

Three original candidates drafted in this session:
A) 10g jojoba roll-on (coffee/vanilla oils in carrier). REJECTED: carrier
   grease mutes pear and pink pepper, white flowers turn soapy, and the
   bright top the brief wants is gone within minutes.
B) 50g vodka infusion of ground coffee, vanilla pod and dried flowers.
   REJECTED: weeks of steeping, sediment, watery and unrepeatable grams;
   pear and patchouli cannot be dosed honestly from raw kitchen solids.
C) CHOSEN: 30.00g spray at 15% aromatics, staged base-first (coffee,
   vanilla, cedar, patchouli rested 48h) then heart/top (jasmine, orange
   blossom, pear, pink pepper last). Every public note is present in a
   sensible proportion, grams sum exactly, and adding pear/pink pepper
   after the base rest is the twist that keeps the first spray bright.
"""
import os
import stat

TITLE = "Midnight Pear Espresso — 30.00g inspired-by spray"

# (ingredient, grams) -- aromatics sum to 4.50g = 15% of the 30.00g batch.
INGREDIENTS = [
    ("perfumer's alcohol (190-proof)", 25.50),
    ("coffee absolute", 0.90),
    ("vanilla absolute", 0.90),
    ("cedarwood EO", 0.90),
    ("patchouli EO", 0.60),
    ("jasmine absolute", 0.45),
    ("orange-blossom absolute", 0.30),
    ("pear accord (cosmetic-grade)", 0.30),
    ("pink-pepper EO", 0.15),
]

ENTRY = (
    "Midnight Pear Espresso - 30.00g spray, 15% aromatics (inspired-by, not a dupe)\n"
    "On a 0.01g scale, into glass: perfumer's alcohol (190-proof) 25.50g; "
    "coffee absolute 0.90g; vanilla absolute 0.90g; cedarwood EO 0.90g; "
    "patchouli EO 0.60g; jasmine absolute 0.45g; orange-blossom absolute 0.30g; "
    "pear accord (cosmetic) 0.30g; pink-pepper EO 0.15g. Total 30.00g.\n"
    "1) Warm 20.00g alcohol to 35C in a water bath (no flame); stir in "
    "coffee+vanilla 2 min until clear.\n"
    "2) Add cedar+patchouli, swirl 30s, seal, rest 48h dark: dry woody base first.\n"
    "3) Add jasmine, orange blossom, pear, pink pepper, last 5.50g alcohol; "
    "swirl 1 min. Pear/pink pepper last keeps the first spray bright over coffee.\n"
    "4) Macerate sealed, dark, 18-22C, 14 days; shake 5s daily days 1-3, then "
    "every 3 days. Chill 2h, paper-filter, cure 7 more days.\n"
    "Safety: cosmetic-grade oils only; patch-test inner elbow 24h, stop if "
    "itching/redness; avoid eyes/broken skin; flammable, keep from flame and "
    "children; label date+ingredients."
)


def main():
    total = round(sum(g for _, g in INGREDIENTS), 2)
    aromatics = round(total - INGREDIENTS[0][1], 2)
    assert total == 30.00, total
    assert aromatics == 4.50, aromatics
    assert len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
