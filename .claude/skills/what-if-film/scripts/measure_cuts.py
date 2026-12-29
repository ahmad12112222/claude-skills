#!/usr/bin/env python3
"""List the cuts and shot lengths of a video. Needs ffmpeg/ffprobe.

Usage: measure_cuts.py video.mp4 [--threshold 0.3] [--start 0] [--seconds 60]
Flashes and fast motion can count as cuts, and dissolves can be missed: check
a few by eye. Cuts closer than --min-shot seconds are merged.
"""
import argparse, re, statistics, subprocess

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("video")
ap.add_argument("--threshold", type=float, default=0.3)
ap.add_argument("--start", type=float, default=0)
ap.add_argument("--seconds", type=float)
ap.add_argument("--min-shot", type=float, default=0.25)
a = ap.parse_args()

total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                             capture_output=True, text=True, check=True).stdout)
length = min(a.seconds or total, total - a.start)
if length <= 0:
    raise SystemExit("--start is past the end of the video")
r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(a.start), "-t", str(length), "-i", a.video, "-an", "-vf",
                    f"scale=320:-2,select='gt(scene,{a.threshold})',showinfo", "-f", "null", "-"],
                   capture_output=True, text=True)
if r.returncode:
    raise SystemExit(r.stderr[-800:])
cuts = [0.0]
for t in map(float, re.findall(r"pts_time:([0-9.]+)", r.stderr)):
    if t - cuts[-1] >= a.min_shot:
        cuts.append(t)
shots = [q - p for p, q in zip(cuts, cuts[1:] + [length])]
print("cuts (s):", " ".join(f"{a.start + t:.2f}" for t in cuts))
print(f"shots {len(shots)} | average {statistics.mean(shots):.2f}s | median {statistics.median(shots):.2f}s | "
      f"shortest {min(shots):.2f}s | longest {max(shots):.2f}s")
