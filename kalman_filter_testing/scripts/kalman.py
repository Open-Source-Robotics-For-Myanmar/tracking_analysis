#!/usr/bin/env python3
"""Kalman filter analysis on synthetic 2D tracking data. Pure Python, no dependencies."""
import csv
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)


def matmul(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def add(A, B):
    return [[a + b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def sub(A, B):
    return [[a - b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def inv2(M):
    a, b = M[0]
    c, d = M[1]
    det = a * d - b * c
    return [[d / det, -b / det], [-c / det, a / det]]


class KalmanFilter2D:
    """Constant-velocity 2D Kalman filter: state [cx, cy, vx, vy]."""

    def __init__(self, q=0.01, r=1.0, dt=1.0):
        self.F = [[1, 0, dt, 0], [0, 1, 0, dt], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.H = [[1, 0, 0, 0], [0, 1, 0, 0]]
        self.FT = transpose(self.F)
        self.HT = transpose(self.H)
        self.Q = [
            [0.25 * q * dt**4, 0, 0.5 * q * dt**3, 0],
            [0, 0.25 * q * dt**4, 0, 0.5 * q * dt**3],
            [0.5 * q * dt**3, 0, q * dt**2, 0],
            [0, 0.5 * q * dt**3, 0, q * dt**2],
        ]
        self.R = [[r, 0], [0, r]]
        self.I = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.x = [[0.0], [0.0], [1.0], [1.0]]
        self.P = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 10, 0], [0, 0, 0, 10]]
        self.last_K00 = None

    def predict(self):
        self.x = matmul(self.F, self.x)
        self.P = add(matmul(matmul(self.F, self.P), self.FT), self.Q)

    def update(self, z):
        PHt = [[self.P[i][0], self.P[i][1]] for i in range(4)]
        S = add(
            [[self.P[0][0], self.P[0][1]], [self.P[1][0], self.P[1][1]]],
            self.R,
        )
        K = matmul(PHt, inv2(S))
        self.last_K00 = K[0][0]
        y = [[z[0] - self.x[0][0]], [z[1] - self.x[1][0]]]
        self.x = add(self.x, matmul(K, y))
        self.P = matmul(sub(self.I, matmul(K, self.H)), self.P)

    def pos(self):
        return (self.x[0][0], self.x[1][0])


def make_data(n=20, gap=None, seed=42, meas_sigma=1.0):
    """Build one truth/measurement sequence, then mask the gap frames.

    Skipping noise draws on gap frames shifts the random stream and silently
    changes the truth after the gap. Generate everything first, then mask.
    """
    rng = random.Random(seed)
    truth, meas = [], []
    x = [0.0, 0.0, 1.0, 1.0]
    for _ in range(1, n + 1):
        x[2] += rng.gauss(0, 0.05)
        x[3] += rng.gauss(0, 0.05)
        x[0] += x[2]
        x[1] += x[3]
        truth.append((x[0], x[1]))
        meas.append(
            (x[0] + rng.gauss(0, meas_sigma), x[1] + rng.gauss(0, meas_sigma))
        )
    if gap:
        for t in gap:
            if 1 <= t <= n:
                meas[t - 1] = None
    return truth, meas


def run(truth, meas, q=0.01, r=1.0):
    kf = KalmanFilter2D(q=q, r=r)
    rows = []
    prev_meas = prev2_meas = None
    for i, z in enumerate(meas, 1):
        kf.predict()
        x_pred = kf.pos()
        P_pred = kf.P[0][0]
        if z is not None:
            kf.update(z)
        K00 = kf.last_K00 if z is not None else None
        kf_pos = kf.pos()

        # Detector-only baselines: never fall back to the Kalman estimate.
        naive = z if z is not None else prev_meas
        if prev_meas and prev2_meas:
            cv = (
                prev_meas[0] + (prev_meas[0] - prev2_meas[0]),
                prev_meas[1] + (prev_meas[1] - prev2_meas[1]),
            )
        else:
            cv = z

        gt = truth[i - 1]

        def err(p):
            return None if p is None else math.hypot(p[0] - gt[0], p[1] - gt[1])

        rows.append(
            dict(
                t=i,
                z=z,
                x_pred=x_pred,
                P_pred=P_pred,
                K00=K00,
                x=kf_pos,
                P=kf.P[0][0],
                ek=err(kf_pos),
                en=err(naive),
                ec=err(cv),
            )
        )
        if z is not None:
            prev2_meas, prev_meas = prev_meas, z
    return rows


def rmse(rows, key):
    vals = [r[key] for r in rows if r[key] is not None]
    return math.sqrt(sum(v ** 2 for v in vals) / len(vals)) if vals else 0.0


def fmt(v, n=6):
    return "None" if v is None else f"{v:.{n}f}"


def report(name, rows):
    print(f"\n=== {name} ===")
    print(" t   z(cx,cy)        x-(cx)    P-[0,0]   K[0,0]   x(cx,cy)         P[0,0]")
    for r in rows[:5]:
        z = "None" if r["z"] is None else f"{r['z'][0]:.1f},{r['z'][1]:.1f}"
        print(
            f" {r['t']:2d}  {z:14s}  {r['x_pred'][0]:8.4f}  {r['P_pred']:9.4f}  "
            f"{fmt(r['K00']):>7s}  {r['x'][0]:7.4f},{r['x'][1]:7.4f}  {r['P']:8.4f}"
        )
    print(
        f" RMSE  Kalman={rmse(rows,'ek'):.4f}  "
        f"Naive={rmse(rows,'en'):.4f}  ConstVel={rmse(rows,'ec'):.4f}"
    )
    return [
        f"RMSE Kalman={rmse(rows,'ek'):.6f} Naive={rmse(rows,'en'):.6f} ConstVel={rmse(rows,'ec'):.6f}"
    ]


def main():
    lines = []
    truth, meas = make_data()
    normal = run(truth, meas)
    lines += report("Normal: 20 frames, measurement every frame", normal)

    truth2, meas2 = make_data(gap=set(range(10, 15)))
    gap = run(truth2, meas2)
    lines += report("Occlusion: no measurement on frames 10-14", gap)
    print("\nOcclusion gap: P-[0,0] on frames 9-16")
    for r in gap:
        if 9 <= r["t"] <= 16:
            print(
                f"  t={r['t']:2d}  z={'None' if r['z'] is None else 'present':>7s}"
                f"  P-[0,0]={r['P_pred']:9.4f}  K[0,0]={fmt(r['K00']):>7s}"
                f"  error={r['ek']:.4f}"
            )
            lines.append(
                f"gap t={r['t']} Ppred={r['P_pred']:.6f} error={r['ek']:.6f}"
            )

    with (OUT / "kalman_trace.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(
            ["experiment", "t", "z", "x_pred_cx", "P_pred_00", "K_00",
             "x_cx", "x_cy", "P_00", "err_kalman", "err_naive", "err_cv"]
        )
        for exp, rows in (("normal", normal), ("gap", gap)):
            for r in rows:
                w.writerow(
                    [exp, r["t"], r["z"], r["x_pred"][0], r["P_pred"], r["K00"],
                     r["x"][0], r["x"][1], r["P"], r["ek"], r["en"], r["ec"]]
                )

    (OUT / "kalman_summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nSaved: {OUT / 'kalman_trace.csv'}")
    print(f"Saved: {OUT / 'kalman_summary.txt'}")


if __name__ == "__main__":
    main()
