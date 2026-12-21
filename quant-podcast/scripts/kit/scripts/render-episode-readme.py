#!/usr/bin/env python3
"""Render an episode README.md from metadata + auto-parsed LECTURE-NOTES.zh.md.

Run AFTER subagent finishes generating LECTURE-NOTES.zh.md and AFTER
trim-anchors.py / verify-output.py have passed. Pulls chapter list and stats
directly from the lecture notes file so we never hand-write them.

Usage:
  render-episode-readme.py \\
      --dir /abs/path/to/episode-dir \\
      --title "..." \\
      --speakers-line "主持人 X × 嘉宾 Y (机构)" \\
      --video-url "https://www.youtube.com/watch?v=..." \\
      --duration "1:27:45" \\
      --upload-date "2026-04-23" \\
      --channel "Lenny's Podcast"

Optional flags:
  --prefix video                                              # subtitle prefix
  --highlight "key takeaway 1" --highlight "key takeaway 2"   # echo into README
"""
import argparse
import re
from pathlib import Path

# Keep in sync with verify-output.py: translate-mode hard floor is 170 cn-chars/min.
TRANSLATE_HARD_FLOOR_PER_MIN = 170

# Keep in sync with verify-output.py: 说话人标签只认行首的 `**姓名：**`，否则会把
# 正文相邻加粗之间以「：」结尾的普通文字误算成说话人标签（见该文件的注释）。
SPEAKER_TAG_RE = re.compile(r"^\*\*[^*\n]{1,40}：\*\*", re.M)


CHAPTER_HEADING_RE = re.compile(
    r"^##\s+(?:<a\s+[^>]+></a>)?Chapter\s+(\d+)[:：]?\s*(.+?)(?:[（(]([0-9:]+)\s*[-–—]\s*([0-9:]+)[)）])?\s*$"
)


def chinese_count(s: str) -> int:
    return len(re.findall(r"[一-鿿]", s))


def parse_chapters(notes_text: str) -> list[tuple[int, str, str, str]]:
    """Return list of (n, title, start, end) tuples extracted from chapter headings."""
    out = []
    for line in notes_text.splitlines():
        m = CHAPTER_HEADING_RE.match(line)
        if not m:
            continue
        n = int(m.group(1))
        title = m.group(2).strip()
        # Strip the time range if already in the title body (some subagents include it via different separators)
        title = re.sub(r"\s*[（(][\d:]+\s*[-–—]\s*[\d:]+[)）]\s*$", "", title).strip()
        start = m.group(3) or ""
        end = m.group(4) or ""
        out.append((n, title, start, end))
    return out


def count_anchors(notes_text: str) -> int:
    return len(re.findall(r"^!\[\]\(slides/slide_\d+\.jpg\)", notes_text, flags=re.M))


def count_content_bolds(notes_text: str) -> int:
    all_bolds = len(re.findall(r"\*\*[^*]+\*\*", notes_text))
    speaker_tags = len(SPEAKER_TAG_RE.findall(notes_text))
    return max(all_bolds - speaker_tags, 0)


def detect_mode(episode_dir: Path, prefix: str = "video") -> tuple[str, str]:
    """Return (mode, source_lang) where mode ∈ {cleanup, translate} and source_lang ∈ {zh, en}."""
    zh_srt = episode_dir / f"{prefix}.zh.srt"
    if zh_srt.exists():
        zh_chars = chinese_count(zh_srt.read_text(errors="ignore"))
        # If zh.srt has substantial Chinese, it's cleanup mode
        if zh_chars > 1000:
            return "cleanup", "zh"
    if (episode_dir / f"{prefix}.en.srt").exists():
        return "translate", "en"
    return "unknown", "en"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dir", required=True, type=Path)
    p.add_argument("--title", required=True)
    p.add_argument("--speakers-line", required=True, help="Full speakers description line for header")
    p.add_argument("--video-url", required=True)
    p.add_argument("--duration", required=True)
    p.add_argument("--upload-date", required=True, help="YYYY-MM-DD")
    p.add_argument("--channel", required=True)
    p.add_argument("--prefix", default="video", help="subtitle filename prefix (default: video)")
    p.add_argument("--highlight", action="append", default=[], help="Optional bullet point for 核心叙事 section; repeat flag")
    args = p.parse_args()

    d = args.dir
    notes_path = d / "LECTURE-NOTES.zh.md"
    if not notes_path.exists():
        raise SystemExit(f"FATAL: {notes_path} not found — generate LECTURE-NOTES first")

    notes_text = notes_path.read_text()
    chapters = parse_chapters(notes_text)
    if not chapters:
        raise SystemExit("FATAL: no Chapter headings parsed from LECTURE-NOTES.zh.md")

    cn_chars = chinese_count(notes_text)
    anchors = count_anchors(notes_text)
    content_bolds = count_content_bolds(notes_text)
    mode, source_lang = detect_mode(d, args.prefix)

    slide_dir = d / "slides"
    n_slides = len(list(slide_dir.glob("slide_*.jpg"))) if slide_dir.exists() else 0

    # Mode-specific target line
    if mode == "translate":
        # Parse duration to seconds then minutes
        parts = [int(x) for x in args.duration.split(":")]
        if len(parts) == 3:
            dur_sec = parts[0] * 3600 + parts[1] * 60 + parts[2]
        else:
            dur_sec = parts[0] * 60 + parts[1]
        minutes = dur_sec // 60
        hard_floor = (TRANSLATE_HARD_FLOOR_PER_MIN * dur_sec + 59) // 60
        ok = "✓" if cn_chars >= hard_floor else "✗"
        target_line = (f"中文字符：{cn_chars:,} / hard floor {hard_floor:,}"
                       f"（{TRANSLATE_HARD_FLOOR_PER_MIN} 字符/分钟节奏底线）{ok}")
    elif mode == "cleanup":
        # Find SRT Chinese
        zh_srt = d / f"{args.prefix}.zh.srt"
        srt_zh_chars = chinese_count(zh_srt.read_text(errors="ignore")) if zh_srt.exists() else 0
        target_line = f"中文字符：{cn_chars:,} / SRT {srt_zh_chars:,} × 0.9 = {int(srt_zh_chars*0.9):,}（cleanup 覆盖率 {cn_chars/srt_zh_chars:.1%}）" if srt_zh_chars else f"中文字符：{cn_chars:,}"
    else:
        target_line = f"中文字符：{cn_chars:,}"

    # SRT lines for "辅助材料" and 文件清单
    helper_srt = f"{args.prefix}.{source_lang}.srt"
    extra_srt = f"{args.prefix}.{'en' if source_lang == 'zh' else 'zh'}.srt"

    chapter_table = "\n".join(
        f"| {n} | {title} | {start} – {end} |" if start and end else f"| {n} | {title} | — |"
        for n, title, start, end in chapters
    )

    src_lang_desc = "中文字幕原文（核对原话）" if source_lang == "zh" else "英文 ASR 字幕原文（核对原话）"
    extra_lang_desc = "英文字幕（AI 翻译，可对照）" if source_lang == "zh" else "（无中文字幕）"

    files_rows = [
        f"| [LECTURE-NOTES.zh.md](LECTURE-NOTES.zh.md) | ★ 完整中文讲稿（{len(chapters)} 章 · {anchors} 张关键帧锚点） |",
        f"| [{helper_srt}]({helper_srt}) | {src_lang_desc} |",
    ]
    if (d / extra_srt).exists():
        files_rows.append(f"| [{extra_srt}]({extra_srt}) | {extra_lang_desc} |")
    files_rows.append(f"| [INDEX.md](INDEX.md) | 关键帧 ↔ 时间戳 ↔ 字幕窗口 |")
    files_rows.append(f"| [slides/](slides/) | {n_slides} 张关键帧 |")

    highlights_block = ""
    if args.highlight:
        highlights_block = "\n## 核心叙事\n\n" + "\n".join(f"- {h}" for h in args.highlight) + "\n"

    helper_lines = [
        f"- [{helper_srt}]({helper_srt}) — 原始字幕（核对原话）",
        f"- [INDEX.md](INDEX.md) — 关键帧 + 时间戳跳转表（想跳着看视频时用）",
        f"- [slides/](slides/) — 全部关键帧 JPG",
    ]

    readme = f"""# {args.title} — 离线学习包

> {args.speakers_line}
>
> 视频：[YouTube]({args.video_url}) · 时长 {args.duration} · 上传日期 {args.upload_date} · 频道 {args.channel}

## 推荐阅读路径

直接读 [LECTURE-NOTES.zh.md](LECTURE-NOTES.zh.md) — 完整中文讲稿。文中数字和专名可按时间戳回看原片核对。

辅助材料：
{chr(10).join(helper_lines)}

## 文件清单

| 文件 | 说明 |
|------|------|
{chr(10).join(files_rows)}

## 章节速览

| # | 主题 | 时段 |
|---|------|------|
{chapter_table}
{highlights_block}
## 验收 / 模式

- 模式：**{mode}**（{('英文源 → 中文译稿' if mode == 'translate' else '中文源 → 切轮次+段落化')}）
- {target_line}
- 章节 {len(chapters)} / 锚点 {anchors} / 正文加粗 {content_bolds}（< 200 {'✓' if content_bolds < 200 else '✗'}）
"""

    out_path = d / "README.md"
    out_path.write_text(readme)
    print(f"wrote {out_path}")
    print(f"  mode: {mode} | chapters: {len(chapters)} | anchors: {anchors} | CN chars: {cn_chars:,}")


if __name__ == "__main__":
    main()
