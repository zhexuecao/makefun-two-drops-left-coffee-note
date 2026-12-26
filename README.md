# Two Drops Left: The Passive-Aggressive Coffee Machine Note

[![make.fun bounty](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/zhexuecao/makefun-two-drops-left-coffee-note/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/zhexuecao/makefun-two-drops-left-coffee-note/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

Entry for the free make.fun bounty [Two Drops Left: The Passive-Aggressive Coffee Machine Note](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98).

`main.py` writes one hilariously polite, passive-aggressive coffee-machine note (171 characters, inside the 1–180 gate) to `/output/entry.txt`: two drops is not "leaving some for others" — it is leaving the work, the wait, and a tiny brown alibi.

## How it works

The note is built in five beats, documented in the `main.py` module docstring: a polite "Friendly reminder:" opener, a reframe that rejects the "leaving some for others" excuse, a triple escalation (the work, the wait, and a tiny brown alibi), a fair two-option ask (finish the pot or brew a new one), and a sweet "Thank you!" closer.

Before writing anything, `validate_entry()` enforces the entry rules — a single non-empty line, no leading/trailing whitespace, no line breaks, and 1–180 characters — and raises `ValueError` with the specific reason if an edit breaks them, so an invalid entry fails loudly instead of being submitted.

## Running locally

By default the note is written to `/output/entry.txt`, as the bounty expects. For a local check, point `OUTPUT_DIR` somewhere writable:

```sh
OUTPUT_DIR=/tmp/two-drops python3 main.py
cat /tmp/two-drops/entry.txt
```

Repository: `zhexuecao/makefun-two-drops-left-coffee-note`
