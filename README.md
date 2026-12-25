[![make.fun · u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/gdd-sys/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/gdd-sys/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Entry for the make.fun bounty: https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce

# Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe

Entry for `u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce`
($2 prize pool, top 3 paid; deadline 2026-12-26 18:00 CST).

## The entry

> Santal 33 at the Kitchen Table (inspired-by) — 100.00g batch
> Perfumer's alcohol (190-proof) 80.90g; sandalwood oil 6.00g; cedarwood oil 4.00g; ambroxan 3.00g; cardamom oil 1.50g; iris (alpha-isomethyl ionone) 1.50g; leather accord (10% in DPG) 1.00g; papyrus (cypriol oil) 0.80g; violet leaf absolute 0.30g; distilled water 1.00g. Total: 100.00g.
> Method: weigh all on a 0.01g scale into a glass bottle. Add ambroxan to the alcohol first; swirl in warm (not hot) water until dissolved. Add sandalwood, cedar, cypriol, leather accord, iris, cardamom, violet leaf, then water last. Cap, shake 1 minute.
> Maceration/curing: store dark and cool 4 weeks, shaking daily the first week, then weekly; rest 2 more weeks before use (6 weeks total) so spice softens and woods/ambrox fuse. Filter through a coffee filter if cloudy.
> Patch test: dab a drop on the inner elbow, wait 24 hours, and do not use if redness, itching or burning appears. Flammable — keep from flame, eyes, broken skin and children.

Every publicly known Santal 33 note is present and buildable at
kitchen-table scale: sandalwood and cedar form the woody core,
ambroxan gives the dry, skin-like radiance, cardamom the spicy
opening, iris and violet leaf the powdery-green heart, a pre-diluted
leather accord and cypriol (the papyrus stand-in) the leathery,
papery dry-down. Potent materials are kept at beginner-safe levels
(violet leaf 0.30g, leather pre-diluted), ambroxan is dissolved
first so nothing crystallises, and the grams sum to exactly
100.00g — checked arithmetically in code and in the tests, not by
eye. Maceration, a 6-week total cure, and a 24-hour patch-test
warning are all spelled out.

## What it does

`main.py` (Python 3 standard library only, no network, no external
files) validates the entry — non-blank, at most 1000 characters,
no surrounding whitespace or quotation marks, and the content the
brief requires — then writes it to `/output/entry.txt` with no
trailing newline and reads it back, failing loudly if the readback
differs.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest -v
```

The tests cover the exact entry and its length, the content beats
the brief requires, rejection of blank, overlong, padded and
quoted text, and a write/readback round trip.

## License

MIT — see `LICENSE`.
