#!/usr/bin/env python3
"""Step 6c: sweep SORT parameters on identical cached detections."""
import csv
from collections import defaultdict
from pathlib import Path

from sort_runner import ROOT, main as run_sort
from sort_metrics import (
    load_gt, load_detections, detected_gt_frames,
    filter_tracks_to_detected_gt, score,
)

RES = ROOT / "results"
SWEEP_TRACKS = RES / "sweep_tracks.csv"
SWEEP_CSV = RES / "sweep.csv"
SWEEP_SUMMARY = RES / "sweep_summary.txt"

DEFAULTS = dict(min_iou=0.3, min_hits=3, max_age=5, q=0.01, r=1.0)
CONFIGS = [
    ("default", {}),
    ("min_iou=0.1", {"min_iou": 0.1}),
    ("min_iou=0.5", {"min_iou": 0.5}),
    ("max_age=1", {"max_age": 1}),
    ("max_age=3", {"max_age": 3}),
    ("max_age=10", {"max_age": 10}),
    ("q=0.001 r=1", {"q": 0.001, "r": 1.0}),
    ("q=0.1 r=1", {"q": 0.1, "r": 1.0}),
    ("q=0.001 r=25", {"q": 0.001, "r": 25.0}),
    ("q=0.01 r=25", {"q": 0.01, "r": 25.0}),
    ("q=0.1 r=25", {"q": 0.1, "r": 25.0}),
]
HEADER = ["config", "min_iou", "max_age", "q", "r", "rows",
          "RMSE_all", "RMSE_det", "IDsw", "false_tracks", "match_rate"]


def load_tracks_from(path):
    by = defaultdict(list)
    with Path(path).open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by[int(row["frame"])].append(
                (int(row["id"]), float(row["x"]), float(row["y"]))
            )
    return by


def main():
    gt = load_gt()
    dets = load_detections()
    gt_det = detected_gt_frames(gt, dets)
    rows = []

    for name, changes in CONFIGS:
        params = dict(DEFAULTS)
        params.update(changes)
        run_sort(
            min_iou=params["min_iou"], min_hits=params["min_hits"],
            max_age=params["max_age"], q=params["q"], r=params["r"],
            out_path=SWEEP_TRACKS, quiet=True,
        )
        tracks = load_tracks_from(SWEEP_TRACKS)
        tracks_det = filter_tracks_to_detected_gt(gt_det, tracks)
        a = score(gt, tracks)
        b = score(gt_det, tracks_det)
        row = [
            name, params["min_iou"], params["max_age"], params["q"], params["r"],
            sum(len(v) for v in tracks.values()),
            f"{a['rmse']:.6f}", f"{b['rmse']:.6f}",
            a["switches"], a["false_tracks"],
            f"{a['matched'] / a['total']:.4f}",
        ]
        rows.append(row)
        print("  ".join(str(v) for v in row))

    with SWEEP_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(rows)

    widths = [max(len(str(h)), *(len(str(r[i])) for r in rows)) for i, h in enumerate(HEADER)]
    lines = [
        "SORT parameter sweep - identical detections.csv in every run",
        "",
        "  ".join(str(h).ljust(widths[i]) for i, h in enumerate(HEADER)),
        "  ".join("-" * w for w in widths),
    ]
    for r in rows:
        lines.append("  ".join(str(v).ljust(widths[i]) for i, v in enumerate(r)))
    lines += [
        "",
        "RMSE_all includes occlusion predictions; RMSE_det excludes them.",
        "References:",
        "- ./sort_testing/results/detections.csv",
        "- ./sort_testing/results/sweep.csv",
        "- ./sort_testing/scripts/sort_runner.py",
    ]
    SWEEP_SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Saved {SWEEP_CSV}")
    print(f"Saved {SWEEP_SUMMARY}")


if __name__ == "__main__":
    main()
