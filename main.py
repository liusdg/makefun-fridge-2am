#!/usr/bin/env python3
"""Entry: What the Fridge Grumbles at 2 AM."""
import os

LINE = (
    "At 2 AM I am the only one still awake, judging your choices through the "
    "door light, one cold sigh at a time. Again."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the finished line, trimmed of stray whitespace."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 139-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 139, "line must be 1..139 characters"
    assert "\n" not in compose_line(), "line must be a single line"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
