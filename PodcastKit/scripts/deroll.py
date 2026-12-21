#!/usr/bin/env python3
"""Deroll a YouTube auto-caption SRT into a clean, timestamped, sentence-flow transcript.

YouTube `--write-auto-sub` output is a *rolling* caption: adjacent cues overlap
heavily (each phrase re-appears across 2-3 cues with drifting timestamps), and each
cue is a ~4-word fragment. `build_index.py`'s coarse subtitle window is fine for the
INDEX, but translation needs a clean per-sentence transcript with no duplication.

deroll.py:
  1. Parses all cues (start, end, words)
  2. Removes rolling-window duplication by contiguous-overlap dedup between adjacent
     cues (the tail of what we've emitted vs the head of the next cue)
  3. Re-segments the deduped token stream into readable lines, each prefixed with the
     timestamp of the first word on that line: `[HH:MM:SS] clean text ...`

The timestamp prefix is what lets `split_chunks.py` slice the transcript by official
chapter boundaries. Pass --no-timestamps for a prose-only transcript.

Idempotent: feeding an already-clean transcript back in just re-segments it.

Usage:
  deroll.py <input.srt> [-o output.clean.txt] [--window SECONDS] [--no-timestamps]
  # default output: sibling <input-stem-without-.en>.clean.txt
"""
import argparse
import re
import sys
from pathlib import Path

DEFAULT_WINDOW = 12  # seconds of speech per output line
MAX_WORDS_PER_LINE = 45
OVERLAP_LOOKBACK = 14  # max tokens to consider for rolling-dup overlap


def to_sec(s: str) -> float:
    h, m, rest = s.split(":")
    sec, ms = rest.replace(".", ",").split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def fmt_ts(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 3600:02d}:{(sec % 3600) // 60:02d}:{sec % 60:02d}"


def parse_srt(path: Path):
    """Return list of (start_sec, [words])."""
    cues = []
    for block in re.split(r"\n\n+", path.read_text(encoding="utf-8", errors="replace").strip()):
        lines = block.strip().split("\n")
        if len(lines) < 2:
            continue
        # find the timing line (may be lines[0] or lines[1] depending on index presence)
        ts_idx = None
        for i, ln in enumerate(lines[:2]):
            if "-->" in ln:
                ts_idx = i
                break
        if ts_idx is None:
            continue
        m = re.match(r"([\d:,.]+)\s*-->\s*([\d:,.]+)", lines[ts_idx])
        if not m:
            continue
        start = to_sec(m.group(1))
        text = " ".join(lines[ts_idx + 1:])
        # strip inline vtt tags / speaker markup that sometimes survives conversion
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\[[^\]]*\]", " ", text)  # [Music] etc.
        words = text.split()
        if words:
            cues.append((start, words))
    return cues


def dedup_stream(cues):
    """Merge cues into a single (word, start_time) stream, removing rolling-window
    duplication via longest contiguous overlap between the emitted tail and each
    incoming cue's head."""
    tokens = []  # list of (word, start_time)

    def norm(w):
        return re.sub(r"[^\w']", "", w.lower())

    for start, words in cues:
        tail = [norm(w) for (w, _) in tokens[-OVERLAP_LOOKBACK:]]
        head = [norm(w) for w in words[:OVERLAP_LOOKBACK]]
        overlap = 0
        # longest k such that tail[-k:] == head[:k]
        for k in range(min(len(tail), len(head)), 0, -1):
            if tail[-k:] == head[:k]:
                overlap = k
                break
        for w in words[overlap:]:
            tokens.append((w, start))
    return tokens


def segment(tokens, window, with_ts):
    lines = []
    if not tokens:
        return lines
    cur_words = []
    line_start = tokens[0][1]
    for word, t in tokens:
        if cur_words and (t - line_start >= window or len(cur_words) >= MAX_WORDS_PER_LINE):
            text = " ".join(cur_words)
            lines.append(f"[{fmt_ts(line_start)}] {text}" if with_ts else text)
            cur_words = []
            line_start = t
        cur_words.append(word)
    if cur_words:
        text = " ".join(cur_words)
        lines.append(f"[{fmt_ts(line_start)}] {text}" if with_ts else text)
    return lines


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("srt", type=Path)
    p.add_argument("-o", "--output", type=Path, default=None)
    p.add_argument("--window", type=float, default=DEFAULT_WINDOW,
                   help=f"seconds of speech per output line (default {DEFAULT_WINDOW})")
    p.add_argument("--no-timestamps", action="store_true", help="prose only, no [HH:MM:SS] prefix")
    args = p.parse_args()

    if not args.srt.exists():
        print(f"FATAL: srt not found: {args.srt}", file=sys.stderr)
        return 3

    out = args.output
    if out is None:
        stem = args.srt.name
        for suf in (".en.srt", ".en-orig.srt", ".srt"):
            if stem.endswith(suf):
                stem = stem[: -len(suf)]
                break
        out = args.srt.parent / f"{stem}.clean.txt"

    cues = parse_srt(args.srt)
    if not cues:
        print(f"FATAL: no cues parsed from {args.srt}", file=sys.stderr)
        return 3
    tokens = dedup_stream(cues)
    lines = segment(tokens, args.window, not args.no_timestamps)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    raw_words = sum(len(w) for _, w in cues)
    kept_words = len(tokens)
    dup_pct = (1 - kept_words / raw_words) * 100 if raw_words else 0
    print(f"deroll: {len(cues)} cues → {kept_words} words ({len(lines)} lines), "
          f"dropped {dup_pct:.0f}% rolling-dup")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
