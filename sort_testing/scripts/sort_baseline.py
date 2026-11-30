#!/usr/bin/env python3
"""No-KF baseline: nearest-IoU tracking on identical cached detections."""
import csv
from pathlib import Path

from sort_associate import associate

ROOT = Path(__file__).resolve().parent.parent
DET = ROOT / "results" / "detections.csv"
OUT = ROOT / "results" / "baseline_tracks.csv"

MIN_IOU = 0.3
MIN_HITS = 3
MAX_AGE = 5


class Track:
    def __init__(self, tid, det):
        self.id = tid
        self.x, self.y, self.w, self.h, self.conf = det
        self.hits, self.missed = 0, 0

    def box(self):
        return self.x, self.y, self.w, self.h   # no prediction: stays frozen

    def update(self, det):
        self.x, self.y, self.w, self.h, self.conf = det
        self.hits += 1
        self.missed = 0

    def mark_missed(self):
        self.missed += 1


def load_detections():
    by_frame = {}
    with DET.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            det = (
                float(row["cx"]), float(row["cy"]),
                float(row["w"]), float(row["h"]), float(row["conf"]),
            )
            by_frame.setdefault(int(row["frame"]), []).append(det)
    return by_frame


def main():
    by_frame = load_detections()
    tracks, next_id, out_rows = [], 1, []

    for frame in range(1, max(by_frame) + 1):
        dets = by_frame.get(frame, [])
        pred_boxes = [t.box() for t in tracks]   # no prediction step
        det_boxes = [(d[0], d[1], d[2], d[3]) for d in dets]
        matched, unmatched_tracks, unmatched_dets, _ = associate(
            pred_boxes, det_boxes, MIN_IOU
        )

        for ti, di in matched:
            tracks[ti].update(dets[di])
        for ti in unmatched_tracks:
            tracks[ti].mark_missed()
        for di in unmatched_dets:
            tracks.append(Track(next_id, dets[di]))
            next_id += 1

        before = len(tracks)
        tracks = [t for t in tracks if t.missed <= MAX_AGE]
        deleted = before - len(tracks)

        for t in tracks:
            if t.hits >= MIN_HITS:
                out_rows.append([frame, t.id, t.x, t.y, t.w, t.h, t.conf])

        print(
            f"frame={frame} tracks={len(tracks)} matched={len(matched)} "
            f"new={len(unmatched_dets)} deleted={deleted}"
        )

    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["frame", "id", "x", "y", "w", "h", "conf"])
        w.writerows(out_rows)
    print(f"Saved {OUT} ({len(out_rows)} rows)")


if __name__ == "__main__":
    main()
