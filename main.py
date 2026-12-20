#!/usr/bin/env python3
"""Entry: What the Fridge Grumbles at 2 AM."""
import os

LINE = (
    "At 2 AM I am the only one still awake, judging your choices through the "
    "door light, one cold sigh at a time. Again."
)

OUTPUT_FILE = "entry.txt"


def output_path():
    """Resolve the deliverable path inside the output directory."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out, OUTPUT_FILE)


def compose_line():
    """Return the finished line, trimmed of stray whitespace."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 139-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 139, "line must be 1..139 characters"
    assert "\n" not in compose_line(), "line must be a single line"
    # Write the single judged line to the deliverable path.
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
