#!/usr/bin/env python3
"""Controlled Crash at 1%.

A one-line joke for make.fun's "Phone Dies at 1%: One-Line Joke
Contest": a single funny line about the moment a phone hits 1%
battery, judged head to head on humour and relatability. The gate
accepts UTF-8 text of 1 to 140 characters. Standard library only,
deterministic: the program writes the line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader).

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# The sealed scorer's gate: 1 to 140 characters of UTF-8 text.
MAX_CHARS = 140

# The line: the panic of 1% recast as air-traffic control, with the
# apps every phone owner triages first — maps, photos, group chat.
LINE = (
    "At 1%, I become air-traffic control for my own phone: "
    "'Maps, land now. Photos, hold. Group chat, brace for a "
    "controlled crash.'"
)


def build_line() -> str:
    """Return the joke as one line plus a trailing newline."""
    return LINE + "\n"


def check_gate(text: str) -> None:
    """Fail loudly if the line breaks the sealed scorer's gate.

    The gate accepts UTF-8 text of 1 to 140 characters that is not
    only whitespace; the competition also asks for a single line,
    so check that too before writing anything.
    """
    body = text.rstrip("\n")
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} characters"
    assert body.strip(), "line is blank"
    assert "\n" not in body, "joke must be exactly one line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_line()
    check_gate(text)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
