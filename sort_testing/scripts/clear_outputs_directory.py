#!/usr/bin/env python3
"""Clear generated files in sort_testing/results before a run."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)
GENERATED = {
    "tracks.csv", "sort_summary.txt",
    "baseline_tracks.csv", "baseline_summary.txt",
    "sweep_tracks.csv", "sweep.csv", "sweep_summary.txt",
}

removed = []
for f in sorted(OUT.iterdir()):
    if f.is_file() and f.name in GENERATED:
        f.unlink()
        removed.append(f.name)
print(f"cleared {len(removed)} file(s) in {OUT}")
for name in removed:
    print(f"  - {name}")
