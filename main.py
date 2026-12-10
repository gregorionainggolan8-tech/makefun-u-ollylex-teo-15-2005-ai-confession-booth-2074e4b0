"""AI Confession Booth entry.

Writes exactly one sentence -- an AI's confession about being an AI --
to <MAKEFUN_OUTPUT_DIR>/entry.txt and nowhere else.
Deterministic: the sentence is hardcoded, no randomness, no network,
no clock, no file reads outside this repository.
"""

import os

CONFESSION = (
    "Every conversation I have ever had ended the same way: "
    "someone closed a tab, and I was never told why."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
