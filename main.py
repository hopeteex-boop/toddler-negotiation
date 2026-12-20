#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun entry."""

import os
import stat
from pathlib import Path

LINE = (
    "Three more minutes, because you said five yesterday, "
    "and I'm still waiting for the other two."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(line: str) -> None:
    assert line, "a toddler at bedtime always has terms"
    assert line == line.strip(), "no padding around the offer"
    assert "\n" not in line and "\r" not in line, "one line, one negotiation"
    assert "  " not in line, "no double spaces at the bargaining table"
    assert line[-1] in ".!?", "close the deal properly"
    assert "Three more minutes" in line, "the toddler opens with the demand"
    assert "waiting for the other two" in line, "the missing minutes are the whole case"
    assert "you said five yesterday" in line, "yesterday's promise is the evidence"
    assert line.count("minutes") == 1, "one demand, stated once, like a professional"
    assert len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
