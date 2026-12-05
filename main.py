#!/usr/bin/env python3
"""Write the entry text to entry.txt (second version, with validation)."""
import os
from pathlib import Path

TEXT_BODY = "Bitcoin closes at $43,341 on 7 December, the midpoint of 6 December's washout range, as thin Sunday liquidity pins the post-liquidation market between exhausted sellers below and short-covering buyers above."
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 240
LINES = 1


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if len(body.split("\n")) != LINES:
        raise ValueError("entry line count out of range")
    if body.count("$") != 1 or "$43,341" not in body:
        raise ValueError("entry must hold exactly one exact price")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
