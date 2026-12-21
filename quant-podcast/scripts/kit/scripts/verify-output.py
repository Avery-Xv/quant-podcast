#!/usr/bin/env python3
"""Verify a LECTURE-NOTES.zh.md meets ae-yt-to-notes acceptance criteria.

Acceptance (per skill template):
  - Chinese chars ≥ SRT Chinese chars × 0.9 (cleanup mode dynamic target)
  - Chapter count in 5-8
  - Anchor count depends on --mode:
      podcast (default): 5-15 (talking-head with few real visual changes)
      keynote          : 10-40 (demo-heavy single-speaker, each frame is info)
      lecture          : derived from slides/ — SKILL.md's 单讲师 rule is
                         "每张关键帧独立成段", i.e. anchors ≈ SLIDE_COUNT, which
                         for a scene-detected 40-min talk is 40-80 and would
                         fail a fixed 10-40 budget. Budget = (0.8×N, N).
    Override either end with --anchor-min / --anchor-max.
  - Non-speaker bold count < 200

Usage:
  verify-output.py <episode-dir> [--prefix video] [--mode podcast|keynote|lecture]
  verify-output.py --check-deps
  exit 0 = pass; exit 1 = invalid content; exit 2 = unavailable dependency or invalid arguments
"""
import argparse
import math
import hashlib
import re
import sys
from pathlib import Path


# 说话人标签形如行首的 `**主持人张三：** 正文…`（见 prompts/chinese_notes.md 的对话体）。
# 必须行首锚定 + 限长：不锚定的 `\*\*[^*]+：\*\*` 会吃到 markdown 粗体的配对歧义 ——
# 正文里两个相邻加粗之间的普通文字若以「：」结尾，会被算成一个说话人标签
# （Bret Victor 那集实测 17 个全是这种幻影），把正文加粗数虚低、门虚松。
# 与 render-episode-readme.py 的同名常量保持一致。
SPEAKER_TAG_RE = re.compile(r"^\*\*[^*\n]{1,40}：\*\*", re.M)

ANCHOR_BUDGETS = {
    "podcast": (5, 15),
    "keynote": (10, 40),
    "lecture": None,   # derived from slides/ count at runtime
}


def chinese_count(text: str) -> int:
    return len(re.findall(r"[一-鿿]", text))


def cues(path):
    if not path.exists():
        return []
    out = set()
    for block in re.split(r"\n\s*\n", path.read_text().strip()):
        parts = block.splitlines()
        if len(parts) < 3:
            continue
        times = re.findall(r"(\d+:\d+:\d+)[,.](\d+)", parts[1])
        if len(times) != 2:
            continue
        start, end = [parse_hms(t) + float("0." + ms) for t, ms in times]
        text = "".join(parts[2:]).strip()
        if end > start and text:
            out.add((start, end, text))
    return sorted(out)


def valid_frame(path, image):
    if not path.is_file():
        return False
    try:
        with image.open(path) as im:
            im.load()
            return im.format == 'JPEG'
    except (OSError, ValueError):
        return False


def srt_text_only(srt_text: str) -> str:
    """Strip timecodes + index lines from SRT, leaving only spoken text."""
    out = []
    for block in re.split(r"\n\n+", srt_text.strip()):
        lines = block.strip().split("\n")
        if len(lines) >= 3:
            out.extend(lines[2:])
    return "\n".join(out)


def parse_hms(s: str) -> int:
    """Parse 'H:MM:SS' or 'MM:SS' into seconds. Returns 0 if unparseable."""
    parts = s.strip().split(":")
    try:
        nums = [int(x) for x in parts]
    except ValueError:
        return 0
    if len(nums) == 3:
        return nums[0] * 3600 + nums[1] * 60 + nums[2]
    if len(nums) == 2:
        return nums[0] * 60 + nums[1]
    return 0


def duration_seconds(notes_text: str) -> int:
    """Extract duration from header line like '时长 1:27:45'. Returns seconds, or 0 if not found."""
    m = re.search(r"时长\s*(\d+):(\d+):(\d+)", notes_text)
    if m:
        return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
    m = re.search(r"时长\s*(\d+):(\d+)", notes_text)
    if m:
        return int(m.group(1)) * 60 + int(m.group(2))
    return 0


def translate_target(duration_sec: int) -> tuple[int, int]:
    """Return (floor, ceil) Chinese char target for translate mode by duration.

    Empirical density from 8 Lenny / Google for Developers eps (Boris 230,
    Cat Wu 205, Koray 246, Jenny 200, Brian 210, Amol 181 cn-chars/min) shows
    sub-agent output sits in 180-230 cn-chars/min band, with the lower end
    appearing for longer (>90 min) English podcasts (likely context-fatigue
    in the model). 180/min is the empirical floor below which translation
    is clearly compressed; anything above is faithful enough for study use.

    Count the partial last minute proportionally.
    """
    hard_floor = math.ceil(170 * duration_sec / 60)
    soft_floor = math.ceil(350 * duration_sec / 60)
    return hard_floor, soft_floor


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    target = p.add_mutually_exclusive_group(required=True)
    target.add_argument("episode_dir", type=Path, nargs="?")
    target.add_argument("--check-deps", action="store_true", help="只检查 Pillow 和 JPEG 解码支持")
    p.add_argument("--prefix", default="video",
                   help="subtitle filename prefix used by prepare.sh (default: video)")
    p.add_argument("--mode", choices=list(ANCHOR_BUDGETS), default="podcast",
                   help="format preset: podcast (default, 5-15) | keynote (10-40) "
                        "| lecture (derived from slides/ count)")
    p.add_argument("--anchor-min", type=int, default=None, help="override mode's anchor floor")
    p.add_argument("--anchor-max", type=int, default=None, help="override mode's anchor ceiling")
    p.add_argument("--duration", default=None,
                   help="H:MM:SS — translate 模式的时长来源，覆盖从 LECTURE-NOTES 头部解析的值")
    args = p.parse_args()

    try:
        from PIL import Image, features
    except (ImportError, OSError) as exc:
        print(f"无法加载 Pillow（{sys.executable}，{exc}）。请运行 python -m pip install -r requirements.txt，"
              "再用 同一 Python复验。", file=sys.stderr)
        return 2
    if not features.check_codec("jpg"):
        print(f"{sys.executable} 的 Pillow 缺少 JPEG 解码支持，请安装支持 JPEG 的 Pillow。", file=sys.stderr)
        return 2
    if args.check_deps:
        return 0

    d = args.episode_dir
    notes = d / "LECTURE-NOTES.zh.md"
    zh_srt = d / f"{args.prefix}.zh.srt"
    en_srt = d / f"{args.prefix}.en.srt"

    if args.mode == "lecture":
        slide_dir = d / "slides"
        n_slides = len(list(slide_dir.glob("slide_*.jpg"))) if slide_dir.exists() else 0
        if n_slides == 0:
            print(f"FAIL: --mode lecture needs {slide_dir}/slide_*.jpg to derive the anchor budget")
            return 1
        anchor_min, anchor_max = math.ceil(n_slides * 0.8), n_slides
    else:
        anchor_min, anchor_max = ANCHOR_BUDGETS[args.mode]
    if args.anchor_min is not None:
        anchor_min = args.anchor_min
    if args.anchor_max is not None:
        anchor_max = args.anchor_max

    if not notes.exists():
        print(f"FAIL: {notes} not found")
        return 1

    notes_text = notes.read_text()
    notes_cn = chinese_count(notes_text)
    chapters = len(re.findall(r"^##\s+(?:<a\s+[^>]+></a>)?Chapter ", notes_text, flags=re.M))
    links = set(re.findall(r"^!\[[^\]]*\]\((slides/slide_\d+\.jpg)\)", notes_text, flags=re.M))
    invalid = [link for link in links if not valid_frame(d / link, Image)]
    anchors = len({hashlib.sha256((d / name).read_bytes()).digest() for name in links if name not in invalid})
    all_bolds = len(re.findall(r"\*\*[^*]+\*\*", notes_text))
    speaker_tag_bolds = len(SPEAKER_TAG_RE.findall(notes_text))
    content_bolds = max(all_bolds - speaker_tag_bolds, 0)

    en = cues(en_srt)
    zh = [c for c in cues(zh_srt) if chinese_count(c[2])]
    dur = max(parse_hms(args.duration) if args.duration else duration_seconds(notes_text),
              math.ceil(max((end for _, end, _ in en + zh), default=0)))
    # 中文存在不代表全片中文。以原语时间段为准，合并重叠和重复字幕。
    covered = []
    for start, end, _ in zh:
        if covered and start <= covered[-1][1]:
            covered[-1][1] = max(covered[-1][1], end)
        else:
            covered.append([start, end])
    gaps = []
    cursor = 0
    for start, end, _ in en:
        while cursor < len(covered) and covered[cursor][1] <= start:
            cursor += 1
        left = start
        for i in range(cursor, len(covered)):
            a, b = covered[i]
            if a >= end:
                break
            if a > left:
                gaps.append((left, a))
            left = max(left, b)
        if left < end:
            gaps.append((left, end))
    if gaps:
        print("  中文未覆盖的原语片段（秒）", gaps[:20])
    # 若只有中文而最后一条明显早于已知片长，不能拿这一截作全片分母。
    partial_zh = bool(zh and dur and max(b for _, b, _ in zh) < dur * 0.9)
    if zh and not en_srt.exists() and not partial_zh:
        mode = "cleanup"
        srt_cn = sum(chinese_count(text) for _,_,text in zh)
        coverage = notes_cn / srt_cn
        target_desc = f"SRT {srt_cn:,} × 0.9 = {int(srt_cn * 0.9):,}"
    elif en_srt.exists() or partial_zh:
        if partial_zh and not en:
            print("  中文字幕仅覆盖到", max(b for _, b, _ in zh), "秒，已知片长", dur, "秒，改按全片检查")
        mode = "translate"
        if dur <= 0:
            # Silently falling back to a 0 floor would turn the word-count gate into a
            # no-op that always passes — the exact failure mode this script exists to
            # prevent. Fail loudly instead.
            print(f"FAIL: translate 模式无法确定时长 — {notes.name} 头部没有可解析的 "
                  f"`时长 H:MM:SS`，字数门无法判定。补上该行，或传 --duration H:MM:SS。")
            return 1
        hard_floor, soft_floor = translate_target(dur)
        target_desc = f"duration {dur} s → hard floor {hard_floor:,} / soft floor {soft_floor:,}"
        coverage = None
    else:
        print(f"FAIL: neither {zh_srt.name} nor {en_srt.name} found in {d}")
        return 1

    print(f"== {d.name} ==")
    print(f"  mode: {mode}")
    print(f"  Chinese chars: {notes_cn:,}  (target: {target_desc})")
    print(f"  chapters: {chapters}")
    print(f"  anchors: {anchors}")
    print(f"  content bolds: {content_bolds} (+ {speaker_tag_bolds} speaker tags)")

    failures = []
    if invalid:
        failures.append(f"图片不存在或无法解码 {sorted(invalid)}")
    if mode == "cleanup":
        if coverage < 0.9:
            failures.append(f"coverage {coverage:.1%} < 0.9 target")
    else:  # translate
        if notes_cn < hard_floor:
            failures.append(f"Chinese chars {notes_cn:,} < hard floor {hard_floor:,} (170 chars/min)")
    if not (5 <= chapters <= 8):
        failures.append(f"chapters {chapters} not in 5-8")
    if not (anchor_min <= anchors <= anchor_max):
        failures.append(f"anchors {anchors} not in {anchor_min}-{anchor_max} ({args.mode} mode)")
    if content_bolds >= 200:
        failures.append(f"content bolds {content_bolds} ≥ 200")

    if failures:
        for f in failures:
            print(f"  FAIL: {f}")
        return 1
    print("  PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
