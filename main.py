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

# Bounty limits for the confession: a single sentence, 1-200 characters.
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_confession(text: str) -> str:
    """Check the confession is one non-empty sentence within the limits.

    Raises ValueError on any violation, so a bad sentence can never
    reach the output file.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("confession must be a non-empty string")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"confession must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("confession must be exactly one sentence")
    return text


def write_entry(out_dir: str, text: str) -> str:
    """Write the validated confession to <out_dir>/entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    confession = validate_confession(CONFESSION)
    write_entry(out_dir, confession)


if __name__ == "__main__":
    main()
