#!/usr/bin/env python3
"""Step 5: score SORT output against ground truth. Pure Python."""
import csv
import math
from collections import defaultdict
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
GT = RES / "ground_truth.csv"
TRACKS = Path(sys.argv[1]) if len(sys.argv) > 1 else RES / "tracks.csv"
DET = RES / "detections.csv"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else RES / "sort_summary.txt"
MAX_DIST = 5.0


def load_gt():
    by = defaultdict(dict)
    with GT.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by[int(row["frame"])][row["gt_id"]] = (
                float(row["cx"]), float(row["cy"])
            )
    return by


def load_tracks():
    by = defaultdict(list)
    with TRACKS.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by[int(row["frame"])].append(
                (int(row["id"]), float(row["x"]), float(row["y"]))
            )
    return by


def load_detections():
    by = defaultdict(list)
    with DET.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by[int(row["frame"])].append((float(row["cx"]), float(row["cy"])))
    return by


def detected_gt_frames(gt, dets):
    """Keep only GT objects that had a real detection near their centre."""
    out = defaultdict(dict)
    for frame, objs in gt.items():
        for gid, (gx, gy) in objs.items():
            if any(
                math.hypot(dx - gx, dy - gy) <= MAX_DIST
                for dx, dy in dets.get(frame, [])
            ):
                out[frame][gid] = (gx, gy)
    return out


def filter_tracks_to_detected_gt(gt_det, tracks):
    """Ignore predicted rows on frames where no GT object was detected."""
    out = defaultdict(list)
    for frame, objs in gt_det.items():
        centres = list(objs.values())
        for tid, x, y in tracks.get(frame, []):
            if any(
                math.hypot(x - gx, y - gy) <= MAX_DIST for gx, gy in centres
            ):
                out[frame].append((tid, x, y))
    return out


def match_frame(gt, tracks):
    """Nearest unused track per GT object, within MAX_DIST."""
    remaining = list(tracks)
    pairs = []
    for gid, (gx, gy) in sorted(gt.items()):
        best = None
        for idx, (tid, x, y) in enumerate(remaining):
            d = math.hypot(x - gx, y - gy)
            if best is None or d < best[0]:
                best = (d, idx, tid)
        if best and best[0] <= MAX_DIST:
            d, idx, tid = best
            pairs.append((gid, tid, d))
            remaining.pop(idx)
    return pairs, remaining


def score(gt, tracks):
    last_id = {}
    switches = 0
    dists = []
    matched = 0
    false_tracks = 0
    total = sum(len(v) for v in gt.values())

    for frame in sorted(set(gt) | set(tracks)):
        pairs, leftovers = match_frame(gt.get(frame, {}), tracks.get(frame, []))
        false_tracks += len(leftovers)
        for gid, tid, d in pairs:
            matched += 1
            dists.append(d)
            if gid in last_id and last_id[gid] != tid:
                switches += 1
            last_id[gid] = tid

    rmse = math.sqrt(sum(d * d for d in dists) / len(dists)) if dists else 0.0
    return {
        "total": total,
        "matched": matched,
        "rmse": rmse,
        "switches": switches,
        "false_tracks": false_tracks,
        "last_id": dict(sorted(last_id.items())),
    }


def main():
    gt = load_gt()
    tracks = load_tracks()
    dets = load_detections()

    gt_det = detected_gt_frames(gt, dets)
    tracks_det = filter_tracks_to_detected_gt(gt_det, tracks)

    all_rows = score(gt, tracks)
    detected_only = score(gt_det, tracks_det)

    lines = [
        "SORT metrics vs ground truth",
        f"MAX_DIST={MAX_DIST}",
        "",
        "All output rows (occlusion predictions included):",
        f"  GT objects={all_rows['total']} matched={all_rows['matched']} "
        f"match_rate={all_rows['matched'] / all_rows['total']:.4f}",
        f"  RMSE={all_rows['rmse']:.6f}  IDsw={all_rows['switches']} "
        f"false_tracks={all_rows['false_tracks']}",
        f"  final mapping={all_rows['last_id']}",
        "",
        "Detected frames only (occlusion predictions excluded):",
        f"  GT objects={detected_only['total']} matched={detected_only['matched']} "
        f"match_rate={detected_only['matched'] / detected_only['total']:.4f}",
        f"  RMSE={detected_only['rmse']:.6f}  IDsw={detected_only['switches']} "
        f"false_tracks={detected_only['false_tracks']}",
        f"  final mapping={detected_only['last_id']}",
        "",
        "References:",
        f"- {TRACKS.relative_to(ROOT) if TRACKS.is_relative_to(ROOT) else TRACKS}",
        "- ./sort_testing/results/ground_truth.csv",
        "- ./sort_testing/results/detections.csv",
    ]

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"Saved {OUT}")


if __name__ == "__main__":
    main()
