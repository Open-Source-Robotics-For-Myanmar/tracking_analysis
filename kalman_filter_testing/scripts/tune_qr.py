#!/usr/bin/env python3
"""Sweep process noise q and measurement noise r for the 2D Kalman filter."""
import csv
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalman

OUT = Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)

Q_VALUES = [0.001, 0.01, 0.1, 1.0]
R_VALUES = [0.25, 1.0, 4.0, 25.0]
GAP = set(range(10, 15))


def jitter(rows, truth):
    """Mean deviation of estimated step from true step: low = smooth."""
    vals = []
    for i in range(1, len(rows)):
        dx = rows[i]["x"][0] - rows[i - 1]["x"][0]
        dy = rows[i]["x"][1] - rows[i - 1]["x"][1]
        tx = truth[i][0] - truth[i - 1][0]
        ty = truth[i][1] - truth[i - 1][1]
        vals.append(math.hypot(dx - tx, dy - ty))
    return sum(vals) / len(vals)


def main():
    truth_n, meas_n = kalman.make_data()
    truth_g, meas_g = kalman.make_data(gap=GAP)
    results = []

    print(f"{'q':>7} {'r':>7} | {'RMSE normal':>11} {'RMSE gap':>9} "
          f"{'mean K':>8} {'jitter':>8}")
    print("-" * 62)
    for q in Q_VALUES:
        for r in R_VALUES:
            normal = kalman.run(truth_n, meas_n, q=q, r=r)
            gap = kalman.run(truth_g, meas_g, q=q, r=r)
            ks = [row["K00"] for row in normal if row["K00"] is not None]
            mean_k = sum(ks) / len(ks)
            j = jitter(normal, truth_n)
            rm_n = kalman.rmse(normal, "ek")
            rm_g = kalman.rmse(gap, "ek")
            results.append((q, r, rm_n, rm_g, mean_k, j))
            print(f"{q:7.3f} {r:7.2f} | {rm_n:11.4f} {rm_g:9.4f} "
                  f"{mean_k:8.4f} {j:8.4f}")

    with (OUT / "qr_sweep.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["q", "r", "rmse_normal", "rmse_gap", "mean_K00", "jitter"])
        w.writerows(results)

    best = min(results, key=lambda row: row[2])
    worst = max(results, key=lambda row: row[2])
    lines = [
        f"Best RMSE (normal): q={best[0]}, r={best[1]}, RMSE={best[2]:.6f}",
        f"Worst RMSE (normal): q={worst[0]}, r={worst[1]}, RMSE={worst[2]:.6f}",
        f"At q=0.01,r=1: RMSE normal={[x for x in results if x[0]==0.01 and x[1]==1.0][0][2]:.6f}",
    ]
    (OUT / "qr_summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(lines))
    print(f"\nSaved: {OUT / 'qr_sweep.csv'}")


if __name__ == "__main__":
    main()
