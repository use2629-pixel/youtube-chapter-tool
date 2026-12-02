#!/usr/bin/env python3
"""Convert a plain list of timestamps and titles into YouTube chapters.

Usage:
    python youtube_chapters.py chapters.txt
    python youtube_chapters.py < chapters.txt
    python youtube_chapters.py --check chapters.txt

Input format, one chapter per line:

    0:00 Introduction
    0:45 Why chapters matter
    2:10 The main point

Timestamps may be M:SS or H:MM:SS. Blank lines and lines starting
with "#" are ignored.

YouTube chapter rules checked here:
  * at least 3 chapters
  * the first chapter starts at 0:00
  * chapters are in increasing order and at least 10 seconds apart

Only the Python standard library is used.
"""

import argparse
import re
import sys

TIMESTAMP_RE = re.compile(r"^(\d+):([0-5]\d)(?::([0-5]\d))?$")
MIN_CHAPTERS = 3
MIN_GAP_SECONDS = 10


def parse_timestamp(text):
    """Return the number of seconds for an M:SS or H:MM:SS timestamp."""
    match = TIMESTAMP_RE.match(text.strip())
    if not match:
        raise ValueError(f"bad timestamp: {text!r} (expected M:SS or H:MM:SS)")
    first, second, third = match.groups()
    if third is None:
        minutes, seconds = int(first), int(second)
        return minutes * 60 + seconds
    hours, minutes, seconds = int(first), int(second), int(third)
    return hours * 3600 + minutes * 60 + seconds


def format_timestamp(total_seconds):
    """Format seconds as H:MM:SS if needed, otherwise M:SS."""
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    return f"{minutes}:{seconds:02d}"


def parse_lines(text):
    """Parse chapter lines into a list of (seconds, title) tuples."""
    chapters = []
    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        timestamp_text, sep, title = line.partition(" ")
        if not sep or not title.strip():
            raise ValueError(
                f"line {line_number}: expected '<timestamp> <title>', got {raw_line!r}"
            )
        chapters.append((parse_timestamp(timestamp_text), title.strip()))
    return chapters


def check_chapters(chapters):
    """Return a list of problems found, empty when the chapters are valid."""
    problems = []
    if len(chapters) < MIN_CHAPTERS:
        problems.append(
            f"need at least {MIN_CHAPTERS} chapters for YouTube, found {len(chapters)}"
        )
    if chapters and chapters[0][0] != 0:
        problems.append("the first chapter must start at 0:00")
    for (prev_seconds, _), (seconds, title) in zip(chapters, chapters[1:]):
        if seconds <= prev_seconds:
            problems.append(f"timestamps must increase: {format_timestamp(seconds)} {title!r}")
        elif seconds - prev_seconds < MIN_GAP_SECONDS:
            problems.append(
                f"chapters must be at least {MIN_GAP_SECONDS} seconds apart: "
                f"{format_timestamp(seconds)} {title!r}"
            )
    return problems


def format_chapters(chapters):
    """Format chapters the way they are pasted into a YouTube description."""
    return "\n".join(f"{format_timestamp(seconds)} {title}" for seconds, title in chapters)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", nargs="?", help="chapter list file (default: stdin)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="only check the chapters, do not print the formatted output",
    )
    args = parser.parse_args(argv)

    if args.input:
        with open(args.input, encoding="utf-8") as handle:
            text = handle.read()
    else:
        text = sys.stdin.read()

    try:
        chapters = parse_lines(text)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    problems = check_chapters(chapters)
    for problem in problems:
        print(f"warning: {problem}", file=sys.stderr)
    if problems:
        return 1
    if args.check:
        print(f"OK: {len(chapters)} chapters")
        return 0
    print(format_chapters(chapters))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
