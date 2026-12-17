#!/usr/bin/env python3
"""Writes one cold brew concentrate recipe line to entry.txt.

Exact grams, a grind cue, steep time, dilution ratio, and the
no-squeeze secret that keeps bitterness out -- all inside the
180-character limit, single line, plain English.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Stir 100g coarse, breadcrumb-size coffee into 800g cold water; "
    "steep covered 16h, strain gently—never squeeze, bitterness "
    "hides there—then dilute 1:2 with water or milk."
)
MAX_CHARS = 180


def validate(line: str) -> str:
    """Self-checks: single line, within limit, every required element present."""
    assert line == line.strip(), "entry must not have padding"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    # The recipe only works if all five elements survive any future edit:
    # coffee grams, water grams, grind cue, steep time, dilution ratio.
    for token in ("100g", "800g", "coarse", "16h", "1:2"):
        assert token in line, f"recipe is missing required element: {token}"
    return line


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.txt"
    target.write_text(validate(LINE) + "\n", encoding="utf-8")
    # Read back so a partial or mangled write fails loudly, not silently.
    assert target.read_text(encoding="utf-8") == LINE + "\n", "entry.txt mismatch"
    print(f"Wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
