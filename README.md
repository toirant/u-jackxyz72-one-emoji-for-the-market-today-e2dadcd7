# One Emoji for the Market Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/toirant/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/toirant/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
**"One Emoji for the Market Today"** ($2 pot; 1st $1, 2nd $0.60, 3rd $0.40).
Deadline: Sunday 6 December 2026, 17:20 WAT (16:20 UTC).

## The entry

💥 — one emoji, no words, no other characters.

## Why this emoji

Checked against the live market on Saturday 5 December 2026, the day of
the build:

- Bitcoin flash-crashed from ~$59,600 on 3 December to below $42,000
  overnight — about −17% in 24 hours, −30% in 45 hours.
- $3.79 billion of leveraged positions were liquidated in 24 hours,
  86% of them longs: a forced-selling cascade.
- Spot Bitcoin ETFs posted record outflows; the Fear & Greed Index sat
  at 8–9, extreme fear, on a quantum/AI cryptography scare and a rout
  in US tech stocks.

The market did not drift down — it exploded. 💥 is the flash crash in
one glyph: violent, sudden, everything blowing up at once. It is the
funniest read because it is true, the sharpest because it names the
day's actual event rather than a generic down day, and it is legible at
a glance with no caption needed.

## How it works

`main.py` (Python 3, standard library only) writes the single emoji to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing
newline — exactly one emoji and nothing else. It validates the text
against the gate first (1–280 characters, UTF-8, not only whitespace)
and reads the file back to prove it holds exactly the intended bytes.
No network, no randomness, no clock, so both grader runs write the
same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
