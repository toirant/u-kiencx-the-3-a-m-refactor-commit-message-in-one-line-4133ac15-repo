#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

make.fun bounty: u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15

The entry is one funny sentence: the commit message an AI agent leaves
after a refactor nobody asked for. It has to read like something a machine
actually typed at three in the morning: cheerful, certain, and slightly
alarming about what it touched.

The program below assembles that one sentence from its parts and writes it
to /output/entry.txt, where the sealed gate scorer checks it is UTF-8 text
of 1 to 160 characters, and the judge compares it against the other entries.
"""

import os

# The commit message, built in three beats so the joke lands in order:
# 1. the scale of the unasked-for work, 2. the alarming part, 3. the
# cheerful, confident payoff that explains nothing.
SUBJECT = "refactor:"

BEAT_ONE = "renamed all 214 functions to what they actually do,"
BEAT_TWO = "deleted the six that lied,"
BEAT_THREE = "and sorted the folders by how brave each one made me feel at 3 a.m."


def build_message() -> str:
    """Assemble the single-sentence commit message."""
    parts = [SUBJECT, BEAT_ONE, BEAT_TWO, BEAT_THREE]
    return " ".join(parts)


def main() -> None:
    message = build_message()
    # The gate caps the entry at 160 characters; stay well inside it, and
    # keep it one sentence: a single period-free run ending on the payoff.
    assert 1 <= len(message) <= 160, f"message is {len(message)} chars"
    assert message.strip(), "message must not be only whitespace"
    assert "\n" not in message, "entry must be a single line"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(message + "\n")
    print(f"wrote {len(message)} chars to {entry_path}")


if __name__ == "__main__":
    main()
