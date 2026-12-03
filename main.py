#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes a single original sentence to /output/entry.txt.
Pure standard library, fully deterministic: the same sentence every run,
no clock, no randomness, no network, no reads of any other file.
"""

import os

SENTENCE = (
    "People aren't too busy for you, they've just quietly "
    "ranked you below everything else."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    # Gate self-check: 1-200 chars, not only whitespace, exactly one sentence.
    assert 1 <= len(text) <= 200, "sentence must be 1-200 characters"
    assert text.strip(), "sentence must not be only whitespace"
    assert text.endswith(".") and text.count(".") == 1, "exactly one sentence"
    assert "?" not in text and "!" not in text, "no second sentence terminator"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
