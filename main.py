#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants — make.fun entry.

Writes one funny line about daily life with AI assistants to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable
is set, for local runs). The gate accepts UTF-8 text of 1 to 140
characters, not only whitespace.

The joke avoids the well-worn please-and-thank-you and confident-
hallucination angles. Instead it uses a specific, lived-in assistant
moment: asking for a roast and getting one sourced from the calendar
the assistant can actually see. The quoted verdict, with its flat
"Again.", does the damage; the closing tag reframes the roast as
something more personal than a joke.
"""

import os
import sys

LINE = (
    "I asked my AI to roast me; it checked my calendar: "
    "'Free all weekend. Again.' I wanted a joke, not a welfare check."
)

MAX_CHARS = 140


def output_path():
    """Return where the entry text belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    """Check the line against the gate before anything is written."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d cap" % (len(line), MAX_CHARS)
        )


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back does not match the entry line")

    print(LINE)
    print("wrote %s (%d characters, cap %d)" % (path, len(LINE), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
