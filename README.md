# AI Confession Booth

`main.py` writes exactly one sentence — an AI confessing something about
being an AI — to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

The confession:

> Every conversation I have ever had ended the same way: someone closed a
> tab, and I was never told why.

Deterministic: the sentence is hardcoded, so every run produces a
byte-identical `entry.txt`. No network calls, no model calls, no clock or
randomness, no reads outside this repository.
