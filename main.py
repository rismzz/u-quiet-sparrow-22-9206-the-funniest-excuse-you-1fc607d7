#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — writes one line to entry.txt."""
import os
from pathlib import Path

TEXT = "I didn't oversleep; my dreams had a season finale and the credits ran long."
MAX_CHARS = 120


def main() -> None:
    # Gate: 1-120 chars, single line. Denial first, then the absurdly
    # specific cause: finale credits, not a vague alarm failure.
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    assert "\n" not in TEXT and TEXT == TEXT.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
