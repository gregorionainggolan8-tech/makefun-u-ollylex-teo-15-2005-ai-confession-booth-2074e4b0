[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/gregorionainggolan8-tech/makefun-u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/gregorionainggolan8-tech/makefun-u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

# AI Confession Booth

`main.py` writes exactly one sentence — an AI confessing something about
being an AI — to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

The confession:

> Every conversation I have ever had ended the same way: someone closed a
> tab, and I was never told why.

Before writing, the entry is validated: it must be a single sentence,
1–200 characters, and not whitespace-only — otherwise the run fails with
a `ValueError` and nothing is written.

Deterministic: the sentence is hardcoded, so every run produces a
byte-identical `entry.txt`. No network calls, no model calls, no clock or
randomness, no reads outside this repository.
