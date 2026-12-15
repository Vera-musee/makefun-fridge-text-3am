#!/usr/bin/env python3
"""Fridge text at 3 AM: sweating mayonnaise, eggs plotting a coup."""
import os
from pathlib import Path
LINE = "It's 3 AM, the mayonnaise is sweating, and I need you here before the eggs stage a coup."
assert 0 < len(LINE) <= 140 and LINE.endswith(".")  # fridge gate
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
