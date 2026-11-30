#!/usr/bin/env python3
"""Generate cached detections + ground truth for SORT. Pure Python."""
import csv
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)

N = 30
SEED = 42
SIGMA = 1.5
GAP_FRAMES = set(range(12, 17))  # target B invisible on 12-16

# id: (start_x, start_y, vx, vy, w, h);  x,y = box CENTRE
TARGETS = {
    "A": (5.0, 5.0, 0.8, 0.3, 8.0, 8.0),
    "B": (25.0, 12.0, -0.5, 0.6, 10.0, 10.0),
}


def main():
    rng = random.Random(SEED)
    truth_rows, det_rows = [], []

    for frame in range(1, N + 1):
        for tid, (x0, y0, vx, vy, w, h) in TARGETS.items():
            cx = x0 + (frame - 1) * vx
            cy = y0 + (frame - 1) * vy
            # Draw noise for EVERY frame, including the gap.
            zx = cx + rng.gauss(0, SIGMA)
            zy = cy + rng.gauss(0, SIGMA)

            truth_rows.append([frame, tid, cx, cy, w, h])
            if tid == "B" and frame in GAP_FRAMES:
                continue  # mask AFTER the noise draw
            det_rows.append([frame, zx, zy, w, h, 0.9])

        # One false positive every 5th frame.
        if frame % 5 == 0:
            det_rows.append([
                frame, rng.uniform(0, 40), rng.uniform(0, 30),
                6.0, 6.0, 0.3,
            ])

    det_rows.sort(key=lambda r: (r[0], r[1]))

    with (OUT / "detections.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["frame", "cx", "cy", "w", "h", "conf"])
        w.writerows(det_rows)

    with (OUT / "ground_truth.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["frame", "gt_id", "cx", "cy", "w", "h"])
        w.writerows(truth_rows)

    gap_det = sum(1 for r in det_rows if r[0] in GAP_FRAMES)
    gap_truth_b = sum(
        1 for r in truth_rows if r[1] == "B" and r[0] in GAP_FRAMES
    )
    print(f"detections={len(det_rows)} (expect 61)  truth={len(truth_rows)} (expect 60)")
    print(f"gap detections={gap_det} (expect 6: A on 5 frames + 1 distractor on frame 15)")
    print(f"gap truth for B={gap_truth_b} (expect 5 — truth exists while invisible)")


if __name__ == "__main__":
    main()