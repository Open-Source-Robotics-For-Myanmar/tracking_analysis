#!/usr/bin/env python3
"""Step 2: IoU matrix + assignment for SORT. Pure Python."""
from itertools import permutations

# (cx, cy, w, h)
P = [(2.0, 0.0, 6.0, 6.0), (4.0, 2.0, 6.0, 6.0)]   # predictions
Z = [(6.0, 2.0, 6.0, 6.0), (4.0, 0.0, 6.0, 6.0)]   # detections


def iou(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    ox = max(0.0, min(ax + aw / 2, bx + bw / 2) - max(ax - aw / 2, bx - bw / 2))
    oy = max(0.0, min(ay + ah / 2, by + bh / 2) - max(ay - ah / 2, by - bh / 2))
    inter = ox * oy
    return inter / (aw * ah + bw * bh - inter)


def association_matrix(preds, dets):
    return [[iou(p, z) for z in dets] for p in preds]


def associate_brute(preds, dets, min_iou=0.3):
    """Original permutation version, kept as the hand-check reference."""
    m = association_matrix(preds, dets)
    candidates = list(range(len(dets))) + [None] * len(preds)
    best = None
    for choice in permutations(candidates, len(preds)):
        pairs, score = [], 0.0
        for i, j in enumerate(choice):
            if j is None or m[i][j] < min_iou:
                pairs.append((i, None))
            else:
                pairs.append((i, j))
                score += m[i][j]
        if best is None or score > best[0]:
            best = (score, pairs)
    if best is None:
        return [], list(range(len(preds))), list(range(len(dets))), m
    _, pairs = best
    matched = [(i, j) for i, j in pairs if j is not None]
    used = {j for _, j in matched}
    return (
        matched,
        [i for i, j in pairs if j is None],
        [j for j in range(len(dets)) if j not in used],
        m,
    )


def associate(preds, dets, min_iou=0.3):
    """Optimal one-to-one assignment. O(tracks * 2**detections), skip allowed."""
    m = association_matrix(preds, dets)
    n, d = len(preds), len(dets)
    dp = {0: (0.0, ())}          # mask -> (best score, choices for tracks so far)
    for i in range(n):
        ndp = {}
        for mask, (score, choices) in dp.items():
            # Option 1: leave this track unmatched.
            if mask not in ndp or score > ndp[mask][0]:
                ndp[mask] = (score, choices + (None,))
            # Option 2: assign it to an unused detection above the gate.
            for j in range(d):
                if mask & (1 << j):
                    continue
                s = m[i][j]
                if s < min_iou:
                    continue
                nm = mask | (1 << j)
                ns = score + s
                if nm not in ndp or ns > ndp[nm][0]:
                    ndp[nm] = (ns, choices + (j,))
        dp = ndp

    _, (_, choices) = max(dp.items(), key=lambda kv: kv[1][0])
    matched = [(i, j) for i, j in enumerate(choices) if j is not None]
    used = {j for _, j in matched}
    return (
        matched,
        [i for i, j in enumerate(choices) if j is None],
        [j for j in range(d) if j not in used],
        m,
    )


def main():
    m = association_matrix(P, Z)
    print("IoU matrix:")
    for row in m:
        print("  " + "  ".join(f"{v:.4f}" for v in row))
    print(f"direct={m[0][0] + m[1][1]:.4f}  cross={m[0][1] + m[1][0]:.4f}")
    matched, unmatched_tracks, unmatched_dets, _ = associate(P, Z)
    print("matched (track, det):", matched)
    print("unmatched detections:", unmatched_dets)


if __name__ == "__main__":
    main()
