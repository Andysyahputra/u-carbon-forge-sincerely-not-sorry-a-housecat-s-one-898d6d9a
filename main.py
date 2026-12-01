#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

Deterministic, standard library only: no network, no randomness.

The sentence is written directly to /output/entry.txt (no temp file, no
atomic swap), then the file mode is set to 0644. It is checked against the
competition gate before writing: UTF-8 text, 1-200 characters, exactly
one sentence, no trailing newline.
"""

import os
from pathlib import Path

SENTENCE = (
    "Sorry my paw knocked your full cup of coffee onto the keyboard; "
    "anything you pet that much should know how to lick itself dry."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def _validate(sentence):
    """Check the sentence against the competition gate; raise if invalid."""
    if not 1 <= len(sentence) <= 200:
        raise ValueError("sentence must be 1-200 characters, got %d" % len(sentence))
    if not sentence.strip():
        raise ValueError("sentence must not be only whitespace")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    sentence.encode("utf-8")  # raises if not valid UTF-8 text


def main():
    _validate(SENTENCE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Direct write: open the target itself, write, close, then chmod 0644.
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
