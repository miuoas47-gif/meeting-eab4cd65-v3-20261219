#!/usr/bin/env python3
"""Write a one-sentence excuse for forgetting an important meeting.

The joke turns on the employee misreading their own sarcastic reminder:
"genius" was meant for them, yet they spent the meeting waiting for a
person called Genius to arrive. It is short, sayable to a boss, and
the punchline lands on the final words.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, my reminder said 'meeting, genius,' so I spent it "
    "wondering when Genius would show up."
)


def validate(entry: str) -> None:
    """Fail loudly rather than emit an entry outside the spec."""
    if not 1 <= len(entry.encode("utf-8")) <= 150:
        raise ValueError("entry must be 1-150 UTF-8 characters")
    if len(entry.split()) > 20:
        raise ValueError("entry must be at most 20 words")
    if "\n" in entry or not entry.endswith("."):
        raise ValueError("entry must be one sentence on one line")


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    validate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
