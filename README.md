# 25.00g at 20% concentrate — J'adore-inspired kitchen perfume

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/bmbngn/jadore-kitchen-perfumery-1222/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/bmbngn/jadore-kitchen-perfumery-1222/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

One small bottle, weighed not dropped: 5.00g of fragrance oils (all 18
public J'adore notes — pear, melon, magnolia, peach, mandarin, bergamot;
jasmine, lily-of-the-valley, tuberose, freesia, rose, orchid, plum,
violet; musk, vanilla, cedar, blackberry) in 20.00g perfumer's alcohol,
for a 25.00g batch at exactly 20% concentrate. The pyramid is weighted
heart-first (top 2.00g / heart 2.20g / base 0.80g, i.e. 40/44/16% of the
concentrate) so the floral bouquet leads and the base stays a cushion.

## How it works

`main.py` (stdlib only) holds the formula as Decimal grams, asserts that
the notes sum to 5.00g, the families to 2.00/2.20/0.80g, and oils +
alcohol to exactly 25.00g at 20%, then writes the recipe to
`/output/entry.txt` (≤900 characters). Mixing order is base → heart →
top, 14 days maceration with a shake schedule, one final rest day, and
a 24-hour inner-elbow patch test before first wear.

Run it: `python3 main.py` (set `OUTPUT_PATH` to write somewhere else).

An original inspired-by blend from the public notes, not the proprietary
formula. Entered on make.fun: https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?ref=korbandrain
