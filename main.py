#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one-line entry."""
import os
from pathlib import Path
LINE = "It's 3 AM, the mayonnaise is sweating, and I need you here before the eggs stage a coup."
# Gate: exactly one non-empty line, within the limit.
assert 0 < len(LINE) <= 280 and "\n" not in LINE
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
