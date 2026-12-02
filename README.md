# YouTube Chapter Tool

A tiny, dependency-free Python script that turns a plain list of
timestamps and titles into clean chapters for a YouTube video
description.

## Why

Writing chapters by hand is easy to get wrong: a missing `0:00`,
chapters out of order, or two chapters too close together, and
YouTube ignores them. This script checks those rules and prints
chapters in a consistent format.

## Usage

Write one chapter per line, timestamp first:

```text
0:00 Introduction
0:45 Why chapters matter
2:10 The main point
5:30 Wrap-up
```

Then run:

```sh
python youtube_chapters.py example.txt
```

Or pipe a list in:

```sh
python youtube_chapters.py < example.txt
```

To only check a list without printing it:

```sh
python youtube_chapters.py --check example.txt
```

Timestamps may be `M:SS` or `H:MM:SS`. Blank lines and lines
starting with `#` are ignored.

## Rules checked

- At least 3 chapters.
- The first chapter starts at `0:00`.
- Timestamps increase, with at least 10 seconds between chapters.

Problems are reported as warnings and the script exits non-zero,
so a bad list is not silently pasted into a description.

## Files

- `youtube_chapters.py` — the tool, standard library only.
- `example.txt` — a small example chapter list.
- `test_youtube_chapters.py` — unit tests, run with `python -m unittest`.

## License

MIT. See `LICENSE`.
