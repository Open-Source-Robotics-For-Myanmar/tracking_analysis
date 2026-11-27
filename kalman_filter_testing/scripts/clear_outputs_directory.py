#!/usr/bin/env python3
"""Clear generated files in kalman_filter_testing/results before a run."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)
removed = []
for f in sorted(OUT.iterdir()):
    if f.is_file():
        f.unlink()
        removed.append(f.name)
print(f"cleared {len(removed)} file(s) in {OUT}")
for name in removed:
    print(f"  - {name}")
