#!/usr/bin/env python3
"""Find sudden speed jumps in an animated point (hand, foot, hip, camera).

Input CSV with header: name,frame,x,y,z   (z optional; positions in metres)
Usage: measure_motion.py motion.csv --fps 24 [--jump 5] [--all]

Reports frame-to-frame speed changes above --jump m/s. A real hit also shows up
as a jump: check that each one is intended. In Blender, export world positions:
  for f in range(s.frame_start, s.frame_end + 1):
      s.frame_set(f)
      p = rig.matrix_world @ rig.pose.bones["hand.L"].head
      writer.writerow(["hand.L", f, *p])
"""
import argparse, csv, math
from collections import defaultdict

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("csv")
ap.add_argument("--fps", type=float, required=True)
ap.add_argument("--jump", type=float, default=5.0, help="speed change in m/s between frames that counts as a jump")
ap.add_argument("--all", action="store_true", help="print the speed of every frame")
a = ap.parse_args()

tracks = defaultdict(list)
with open(a.csv, newline="") as fh:
    for r in csv.DictReader(fh):
        tracks[r["name"]].append((int(r["frame"]), float(r["x"]), float(r["y"]), float(r.get("z") or 0)))

for name, pts in tracks.items():
    pts.sort()
    speed = [(q[0], math.dist(p[1:], q[1:]) * a.fps / (q[0] - p[0])) for p, q in zip(pts, pts[1:]) if q[0] > p[0]]
    if not speed:
        print(f"{name}: needs at least 2 frames")
        continue
    jumps = [(f1, v0, v1) for (_, v0), (f1, v1) in zip(speed, speed[1:]) if abs(v1 - v0) >= a.jump]
    print(f"{name}: fastest {max(v for _, v in speed):.1f} m/s, {len(jumps)} jumps")
    if a.all:
        for f, v in speed:
            print(f"  frame {f}: {v:.1f} m/s")
    for f, v0, v1 in jumps:
        print(f"  JUMP frame {f} ({(f - pts[0][0]) / a.fps:.2f}s): {v0:.1f} to {v1:.1f} m/s")
