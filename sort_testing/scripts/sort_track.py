#!/usr/bin/env python3
"""SORT analysis on synthetic 2D tracking data. Pure Python, no dependencies."""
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

class TrackKF:
    """Same maths as your Kalman lesson: state [cx, cy, vx, vy], z = (cx, cy)."""

    def __init__(self, cx, cy, q=0.01, r=1.0, vx=0.0, vy=0.0):
        self.F = [[1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.H = [[1, 0, 0, 0], [0, 1, 0, 0]]
        self.FT, self.HT = transpose(self.F), transpose(self.H)
        self.Q = [
            [0.25*q, 0, 0.5*q, 0], [0, 0.25*q, 0, 0.5*q],
            [0.5*q, 0, q, 0], [0, 0.5*q, 0, q],
        ]
        self.R = [[r, 0], [0, r]]
        self.I = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.x = [[cx], [cy], [vx], [vy]]
        self.P = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 10, 0], [0, 0, 0, 10]]

    def predict(self):
        self.x = matmul(self.F, self.x)
        self.P = add(matmul(matmul(self.F, self.P), self.FT), self.Q)

    def update(self, z):
        PHt = [[self.P[i][0], self.P[i][1]] for i in range(4)]
        S = add([[self.P[0][0], self.P[0][1]],
                 [self.P[1][0], self.P[1][1]]], self.R)
        K = matmul(PHt, inv2(S))
        y = [[z[0] - self.x[0][0]], [z[1] - self.x[1][0]]]
        self.x = add(self.x, matmul(K, y))
        self.P = matmul(sub(self.I, matmul(K, self.H)), self.P)

    def pos(self):
        return self.x[0][0], self.x[1][0]


class Track:
    """One detection tuple is (cx, cy, w, h, conf)."""

    def __init__(self, tid, det, q=0.01, r=1.0):
        self.id = tid
        self.conf = det[4]
        self.kf = TrackKF(det[0], det[1], q=q, r=r)
        self.w, self.h = det[2], det[3]
        self.hits, self.age, self.missed = 0, 0, 0

    def predict_box(self):
        self.kf.predict()
        self.age += 1
        cx, cy = self.kf.pos()
        return cx, cy, self.w, self.h

    def update(self, det):
        self.conf = det[4]
        self.kf.update((det[0], det[1]))
        self.w, self.h = det[2], det[3]
        self.hits += 1
        self.missed = 0

    def mark_missed(self):
        self.missed += 1


def main():
    t = Track(1, (5.0, 5.0, 8.0, 8.0, 0.9))
    t.kf.x[2][0] = 0.8
    t.kf.x[3][0] = 0.3
    t.update((5.2, 4.8, 8.0, 8.0, 0.9))   # gives hits = 1

    for frame in range(1, 7):
        cx, cy, w, h = t.predict_box()
        print(
            f"frame={frame} cx={cx:.4f} cy={cy:.4f} "
            f"P00={t.kf.P[0][0]:.4f} hits={t.hits} missed={t.missed}"
        )


if __name__ == "__main__":
    main()