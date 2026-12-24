#!/usr/bin/env python3
"""Cut a take by an edit list and join the pieces.

    python3 scripts/cut.py take.mp4 edl.json rough.mp4

edl.json: [{"in": 10.95, "out": 16.0}, {"in": 18.2, "out": 23.45}]
Times are seconds in the source. The source file is never changed.
"""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

FADE = 0.01  # seconds, removes clicks at the joins


def main(src, edl, out):
    if Path(out).resolve() == Path(src).resolve():
        sys.exit("Output must not overwrite the source")
    rate = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", src],
        check=True, capture_output=True, text=True).stdout.strip().strip(",")
    fps = Fraction(rate)
    filters, pads = [], ""
    for i, seg in enumerate(json.loads(Path(edl).read_text(encoding="utf-8"))):
        start = float(round(seg["in"] * fps) / fps)
        end = float(round(seg["out"] * fps) / fps)
        if end - start <= 2 * FADE:
            sys.exit(f"Segment {i} is empty or reversed: {seg}")
        filters.append(f"[0:v]trim={start:.6f}:{end:.6f},setpts=PTS-STARTPTS[v{i}]")
        filters.append(
            f"[0:a]atrim={start:.6f}:{end:.6f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:d={FADE},afade=t=out:st={end - start - FADE:.6f}:d={FADE}[a{i}]")
        pads += f"[v{i}][a{i}]"
    filters.append(f"{pads}concat=n={pads.count('[v')}:v=1:a=1[v][a]")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(filters),
         "-map", "[v]", "-map", "[a]", "-r", rate, "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out],
        check=True)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
