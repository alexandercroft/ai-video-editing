#!/usr/bin/env python3
"""YouTube chapters from a Whisper transcript.

  chapters.py blocks talk.tsv                      minute-by-minute text for choosing chapters
  chapters.py check chapters.txt talk.tsv 5400     check the list; 5400 is the video length in seconds

talk.tsv is the output of mlx_whisper with --output-format tsv (start, end in ms, text).
"""
import re
import sys

LINE = re.compile(r"^(?:(\d+):)?(\d{1,2}):(\d{2})\s+(?:[—–-]\s*)?(\S.*)$")


def load(path):
    with open(path, encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t", 2) for line in f][1:]
    return [(int(start) / 1000, int(end) / 1000, text.strip()) for start, end, text in rows]


def stamp(seconds):
    m, s = divmod(int(seconds), 60)
    return f"{m // 60}:{m % 60:02d}:{s:02d}" if m >= 60 else f"{m}:{s:02d}"


def blocks(rows, size=60):
    start, words = None, []
    for begin, _end, text in rows:
        if words and begin - start >= size:
            print(f"[{stamp(start)}] {' '.join(words)}")
            words = []
        if not words:
            start = begin
        words.append(text)
    if words:
        print(f"[{stamp(start)}] {' '.join(words)}")


def check(path, rows, duration):
    errors, times = [], []
    with open(path, encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    for line in lines:
        match = LINE.match(line)
        if not match:
            errors.append(f"cannot read: {line}")
            continue
        t = int(match[1] or 0) * 3600 + int(match[2]) * 60 + int(match[3])
        if times and t - times[-1] < 10:
            errors.append(f"out of order or shorter than 10 s before: {line}")
        times.append(t)
        spoken = " ".join(text for _begin, end, text in rows if end > t)[:70]
        print(f"{line}\n    said there: {spoken}")
    if not times or times[0] != 0:
        errors.append("the first chapter must be 0:00")
    if len(times) < 3:
        errors.append("YouTube needs at least 3 chapters")
    if times and duration - times[-1] < 10:
        errors.append("the last chapter is shorter than 10 s or outside the video")
    print(f"\nchapters: {len(times)}, errors: {len(errors)}")
    for error in errors:
        print("  !", error)
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "blocks":
        blocks(load(sys.argv[2]))
    elif len(sys.argv) == 5 and sys.argv[1] == "check":
        sys.exit(check(sys.argv[2], load(sys.argv[3]), float(sys.argv[4])))
    else:
        sys.exit(__doc__)
