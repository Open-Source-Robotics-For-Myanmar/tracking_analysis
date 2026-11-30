#!/usr/bin/env python3
"""Step 4: run SORT over cached detections and write tracks.csv."""
import csv
from pathlib import Path

from sort_associate import associate
from sort_track import Track

ROOT = Path(__file__).resolve().parent.parent
DET = ROOT / "results" / "detections.csv"
OUT = ROOT / "results" / "tracks.csv"

MIN_IOU = 0.3
MIN_HITS = 3
MAX_AGE = 5
Q = 0.01
R = 1.0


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


def main(min_iou=MIN_IOU, min_hits=MIN_HITS, max_age=MAX_AGE,
         q=Q, r=R, out_path=OUT, quiet=False):
    by_frame = load_detections()
    tracks, next_id, out_rows = [], 1, []

    for frame in range(1, max(by_frame) + 1):
        dets = by_frame.get(frame, [])
        pred_boxes = [t.predict_box() for t in tracks]   # predict first
        det_boxes = [(d[0], d[1], d[2], d[3]) for d in dets]
        matched, unmatched_tracks, unmatched_dets, _ = associate(
            pred_boxes, det_boxes, min_iou
        )

        for ti, di in matched:
            tracks[ti].update(dets[di])
        for ti in unmatched_tracks:
            tracks[ti].mark_missed()
        for di in unmatched_dets:
            tracks.append(Track(next_id, dets[di], q=q, r=r))
            next_id += 1

        before = len(tracks)
        tracks = [t for t in tracks if t.missed <= max_age]
        deleted = before - len(tracks)

        for t in tracks:
            if t.hits >= min_hits:
                cx, cy = t.kf.pos()
                out_rows.append([frame, t.id, cx, cy, t.w, t.h, t.conf])

        if not quiet:
            print(
                f"frame={frame} tracks={len(tracks)} matched={len(matched)} "
                f"new={len(unmatched_dets)} deleted={deleted}"
            )

    with Path(out_path).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["frame", "id", "x", "y", "w", "h", "conf"])
        w.writerows(out_rows)
    if not quiet:
        print(f"Saved {out_path} ({len(out_rows)} rows)")


if __name__ == "__main__":
    main()
