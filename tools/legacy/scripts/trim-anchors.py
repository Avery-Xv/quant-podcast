#!/usr/bin/env python3
"""Trim keyframe anchors in a LECTURE-NOTES.zh.md to at most --max anchors,
preserving the first anchor of every Chapter.

Deterministic post-process that enforces a per-format anchor budget. Subagents
tend to over-embed (ep133 stress test produced 121 anchors for a 7h video despite
template saying 5-15). This script fixes that mechanically.

Format-aware caps via --mode:
  - podcast  (default): max 15 — talking-head format with few real visual changes
  - keynote :           max 35 — single-speaker demo-heavy talks (e.g. Bret Victor,
                        Stanford lectures) where each keyframe is a real demo state.
                        2026-05-15 incident: Bret Victor "Stop Drawing Dead Fish"
                        had 47 real scene-detected slides, trimming to 15 dropped
                        ~32 demo states from the lecture notes.

--max overrides the mode preset.

Algorithm:
  1. Find all anchor lines (pattern: `![](slides/slide_NNN.jpg) · [HH:MM:SS](...)`)
  2. Find all chapter headings (lines starting with `## Chapter `)
  3. Keep the first anchor inside each chapter
  4. From remaining anchors, evenly sample (chapter_first_count + extras) to
     reach the target
  5. Remove other anchor lines + their adjacent blank line

Usage:
  trim-anchors.py <file> [--mode podcast|keynote] [--max N] [--dry-run]
"""
import argparse
import re
import sys
from pathlib import Path


MODE_DEFAULTS = {
    "podcast": 15,   # talking-head: 1-2 cameras, few real visual changes
    "keynote": 35,   # demo-heavy single-speaker talks: each keyframe is informative
}


ANCHOR_RE = re.compile(r"^!\[\]\(slides/slide_\d+\.jpg\)\s+·\s+\[\d+:\d+:\d+\]")
# Match `## Chapter ...` or `## <a id="..."></a>Chapter ...` (subagents sometimes inject anchors)
CHAPTER_RE = re.compile(r"^##\s+(?:<a\s+[^>]+></a>)?Chapter ")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", type=Path)
    p.add_argument("--mode", choices=list(MODE_DEFAULTS), default="podcast",
                   help="format preset: podcast (default, max=15) | keynote (max=35)")
    p.add_argument("--max", type=int, default=None,
                   help="explicit max anchors (overrides --mode preset)")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    if args.max is None:
        args.max = MODE_DEFAULTS[args.mode]

    if not args.file.exists():
        sys.exit(f"file not found: {args.file}")

    lines = args.file.read_text().splitlines()

    # Index anchors and chapters by line number
    anchors = []  # list of line indices that are anchor lines
    chapter_starts = []  # list of (line index, chapter title)
    for i, line in enumerate(lines):
        if ANCHOR_RE.match(line):
            anchors.append(i)
        elif CHAPTER_RE.match(line):
            chapter_starts.append(i)

    if len(anchors) <= args.max:
        print(f"{args.file.name}: {len(anchors)} anchors ≤ max {args.max}, no trim needed")
        return

    # Assign each anchor to its containing chapter (chapter idx 0..N-1)
    def chapter_for(line_idx: int) -> int:
        for ci in range(len(chapter_starts) - 1, -1, -1):
            if chapter_starts[ci] < line_idx:
                return ci
        return -1  # before any chapter (in preamble)

    by_chapter: dict[int, list[int]] = {}
    for a in anchors:
        ci = chapter_for(a)
        by_chapter.setdefault(ci, []).append(a)

    # First anchor of each chapter is preserved
    must_keep = set()
    for ci, anchor_lines in by_chapter.items():
        if ci >= 0 and anchor_lines:
            must_keep.add(anchor_lines[0])

    # Fill remaining slots by evenly sampling across all anchors
    remaining_quota = args.max - len(must_keep)
    if remaining_quota < 0:
        # More chapters than max — keep only the first N chapter-firsts
        sorted_keeps = sorted(must_keep)[:args.max]
        must_keep = set(sorted_keeps)
    elif remaining_quota > 0:
        non_required = [a for a in anchors if a not in must_keep]
        if non_required:
            # Evenly sample remaining_quota of them
            step = len(non_required) / remaining_quota
            picks = [non_required[int(i * step)] for i in range(remaining_quota)]
            must_keep.update(picks)

    to_remove = set(anchors) - must_keep

    # Also remove the blank line immediately after a removed anchor (markdown style: blank line follows)
    lines_to_drop = set(to_remove)
    for a in to_remove:
        if a + 1 < len(lines) and lines[a + 1].strip() == "":
            lines_to_drop.add(a + 1)

    new_lines = [line for i, line in enumerate(lines) if i not in lines_to_drop]

    print(f"{args.file.name}: {len(anchors)} → {len(must_keep)} anchors")
    print(f"  chapters: {len(chapter_starts)}, each chapter-first preserved")
    print(f"  removed: {len(to_remove)} anchor lines + {len(lines_to_drop) - len(to_remove)} adjacent blank lines")

    if args.dry_run:
        print("(dry-run, file unchanged)")
        return

    args.file.write_text("\n".join(new_lines) + ("\n" if lines and lines[-1] == "" else ""))


if __name__ == "__main__":
    main()
