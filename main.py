#!/usr/bin/env python3
"""J'adore-inspired kitchen perfumery: one measured 25.00 g batch.

Design notes (why the numbers are what they are):
- The batch is built backwards from the bottle, not forwards from drops.
  A 25.00 g fill at 20% concentrate means exactly 5.00 g of fragrance
  oils and 20.00 g of perfumer's alcohol; every note below is weighed
  on a 0.01 g kitchen scale, so a beginner can repeat the batch and
  land on the same scent instead of counting unreliable drops.
- The pyramid is weighted heart-first (top 2.00 g, heart 2.20 g,
  base 0.80 g) because the public J'adore character is a luminous
  floral bouquet: fruit only opens the door, jasmine/tuberose/rose
  carry the middle, and musk/vanilla/cedar/blackberry stay a soft
  cushion rather than a heavy base that would bury the flowers.
- Mixing order is base, then heart, then top, each family stirred
  into the alcohol before the next joins. Heavy, slow materials get
  the longest contact with the solvent; the volatile pear/melon/
  citrus top goes in last so less of it flashes off while mixing.
- Fourteen days of maceration with a shake schedule (daily for the
  first 3 days, then every second day) is long enough for the floral
  heart to knit, short enough that a beginner actually finishes.
- Safety is part of the recipe, not a footnote: a 24-hour patch test
  on the inner elbow before first wear, keep off broken skin and
  away from eyes, and stop if it itches or burns. Undiluted fragrance
  oils are never worn straight; the 20% dilution is the ceiling here.
All arithmetic is asserted with Decimal below, so the printed recipe
can never silently drift from the formula that was checked.
"""
from decimal import Decimal
import os

D = Decimal

# (family, note, grams) -- grams are fragrance oil, weighed, not drops.
NOTES = [
    ("base", "musk", D("0.35")),
    ("base", "vanilla", D("0.25")),
    ("base", "cedar", D("0.10")),
    ("base", "blackberry", D("0.10")),
    ("heart", "jasmine", D("0.45")),
    ("heart", "lily-of-the-valley", D("0.30")),
    ("heart", "tuberose", D("0.35")),
    ("heart", "freesia", D("0.25")),
    ("heart", "rose", D("0.30")),
    ("heart", "orchid", D("0.20")),
    ("heart", "plum", D("0.20")),
    ("heart", "violet", D("0.15")),
    ("top", "pear", D("0.45")),
    ("top", "melon", D("0.30")),
    ("top", "magnolia", D("0.25")),
    ("top", "peach", D("0.35")),
    ("top", "mandarin", D("0.30")),
    ("top", "bergamot", D("0.35")),
]
ALCOHOL_G = D("20.00")          # perfumer's alcohol (ethanol, cosmetic grade)
TOTAL_G = D("25.00")            # one small bottle, filled by weight
CONCENTRATE_PCT = D("20")       # fragrance oils as % of the finished batch
MACERATION_DAYS = 14
CHAR_LIMIT = 900                # gate: entry.txt must be 1..900 characters


def family_total(family):
    return sum(g for fam, _name, g in NOTES if fam == family)


def check_arithmetic():
    """Fail loudly if any printed number stops being true."""
    concentrate = sum(g for _fam, _name, g in NOTES)
    assert concentrate == D("5.00"), concentrate
    assert family_total("base") == D("0.80"), family_total("base")
    assert family_total("heart") == D("2.20"), family_total("heart")
    assert family_total("top") == D("2.00"), family_total("top")
    # Family shares of the concentrate: 16% / 44% / 40%, summing to 100%.
    shares = [family_total(f) / concentrate * 100
              for f in ("base", "heart", "top")]
    assert shares == [D("16"), D("44"), D("40")], shares
    assert sum(shares) == D("100")
    # The whole batch: oils + alcohol = total, at exactly 20% concentrate.
    assert concentrate + ALCOHOL_G == TOTAL_G
    assert concentrate / TOTAL_G * 100 == CONCENTRATE_PCT
    # Every named public note appears exactly once: 4 + 8 + 6 = 18 notes.
    names = [name for _fam, name, _g in NOTES]
    assert len(names) == 18 and len(set(names)) == 18, names
    assert all(g > 0 for _fam, _name, g in NOTES)
    return concentrate


def fmt_family(family):
    """'musk 0.35g, vanilla 0.25g, ...' in mixing order."""
    return ", ".join(f"{name} {g}g" for fam, name, g in NOTES if fam == family)


def build_entry():
    """Assemble the judged text from the same numbers that were asserted.

    The title opens with the measured claim (batch weight + concentrate
    strength) so the formula's precision is visible before any prose,
    then each family lists its grams, then mixing order, maceration
    and the patch-test note close the recipe.
    """
    concentrate = check_arithmetic()
    lines = [
        f"{TOTAL_G}g at {CONCENTRATE_PCT}% concentrate: J'adore-inspired, "
        f"one small bottle ({concentrate}g oils + {ALCOHOL_G}g perfumer's "
        "alcohol).",
        f"Base (0.80g): {fmt_family('base')}.",
        f"Heart (2.20g): {fmt_family('heart')}.",
        f"Top (2.00g): {fmt_family('top')}.",
        "Stir base into the alcohol 30 seconds, add heart, stir 30 "
        "seconds, add top last so pear, melon and citrus do not flash off.",
        f"Cap, date-label, macerate {MACERATION_DAYS} days cool and dark, "
        "shaking 10 seconds daily for 3 days, then every second day; rest "
        "1 final day untouched before first spray.",
        "Safety: patch-test one spray on your inner elbow, wait 24 hours "
        "before wearing; keep off broken skin and eyes, stop if it itches "
        "or burns, never wear oils undiluted.",
    ]
    entry = "\n".join(lines)
    assert 1 <= len(entry) <= CHAR_LIMIT, len(entry)
    # Every weighed note must be named in the text the judge reads.
    for _fam, name, g in NOTES:
        assert f"{name} {g}g" in entry, name
    return entry


def main():
    entry = build_entry()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"wrote {len(entry)} chars to {out}")


if __name__ == "__main__":
    main()
