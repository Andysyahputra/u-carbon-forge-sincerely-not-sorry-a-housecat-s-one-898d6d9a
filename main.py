#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

Deterministic, standard library only: no network, no randomness.

The sentence is written atomically (temp file + rename) so a failed run
can never leave a partial entry behind, and it is checked against the
competition gate before writing: UTF-8 text, 1-200 characters, exactly
one sentence, no trailing newline.
"""

import os
import tempfile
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
    # Atomic write: build the file beside the target, then rename over it.
    fd, tmp_name = tempfile.mkstemp(dir=str(OUTPUT_DIR), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(SENTENCE)
        os.replace(tmp_name, OUTPUT_FILE)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
