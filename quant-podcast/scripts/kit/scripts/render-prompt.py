#!/usr/bin/env python3
"""Render the ae-yt-to-notes Chinese-notes prompt template with placeholder substitution.

Reads `<SKILL_DIR>/prompts/chinese_notes.md`, extracts the fenced PROMPT TEMPLATE
block, substitutes placeholders, and prints the result to stdout.

Default --skill-dir is this script's own skill root (the dir holding prompts/),
so it works both from the installed role package (~/.ae/go/.claude/skills/...)
and from a source checkout. Override with --skill-dir to point elsewhere.

Hard rule: this is the ONLY way to produce a subagent prompt for yt-to-notes.
Never hand-write per-episode prompts — that's the lesson from a real incident
where one subagent embedded 121 keyframes instead of 5-15.

Usage:
    render-prompt.py \\
        --title "138. 对罗福莉..." \\
        --speakers "主持人 张小珺 × 嘉宾 罗福莉" \\
        --video-url "https://www.youtube.com/watch?v=V9eI-t3TApE" \\
        --duration "3:36:37" \\
        --work-dir /abs/path/to/episode-dir \\
        --srt-path /abs/path/to/video.zh.srt \\
        --index-path /abs/path/to/INDEX.md \\
        --slide-count 64 \\
        --output-path /abs/path/to/LECTURE-NOTES.zh.md
"""
import argparse
import re
import sys
from pathlib import Path


def extract_template(skill_template_md: str) -> str:
    """Extract the fenced PROMPT TEMPLATE block from chinese_notes.md.

    The block starts at the first triple-backtick after '## PROMPT TEMPLATE'
    and ends at the LAST triple-backtick line in the file (or before next '## '
    heading at column 0). The template itself contains nested ``` markdown code
    samples, so naive non-greedy matching truncates incorrectly.
    """
    lines = skill_template_md.splitlines()
    start_marker = -1
    for i, line in enumerate(lines):
        if line.startswith("## PROMPT TEMPLATE"):
            start_marker = i
            break
    if start_marker < 0:
        sys.exit("FATAL: '## PROMPT TEMPLATE' heading not found in chinese_notes.md")

    # Find first ``` after the heading
    open_fence = -1
    for i in range(start_marker + 1, len(lines)):
        if lines[i].startswith("```"):
            open_fence = i
            break
    if open_fence < 0:
        sys.exit("FATAL: opening ``` after '## PROMPT TEMPLATE' not found")

    # Find LAST ``` line that is followed only by EOF or another '## ' heading
    # (i.e. the closing fence of the outermost template block)
    close_fence = -1
    for i in range(len(lines) - 1, open_fence, -1):
        if lines[i].strip() == "```":
            close_fence = i
            break
    if close_fence < 0:
        sys.exit("FATAL: closing ``` for outer template fence not found")

    return "\n".join(lines[open_fence + 1 : close_fence])


def main() -> None:
    # Default skill dir: parent dir of this script (i.e., the skill root containing prompts/)
    default_skill = Path(__file__).resolve().parent.parent

    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--skill-dir", default=default_skill, type=Path,
                   help=f"ae-yt-to-notes skill dir holding prompts/ (default: {default_skill})")
    p.add_argument("--title", required=True)
    p.add_argument("--speakers", required=True)
    p.add_argument("--video-url", required=True)
    p.add_argument("--duration", required=True)
    p.add_argument("--work-dir", required=True, type=Path)
    p.add_argument("--srt-path", required=True, type=Path)
    p.add_argument("--index-path", required=True, type=Path)
    p.add_argument("--slide-count", required=True, type=int)
    p.add_argument("--output-path", required=True, type=Path)
    args = p.parse_args()

    template_md = args.skill_dir / "prompts" / "chinese_notes.md"
    if not template_md.exists():
        sys.exit(f"FATAL: skill prompt template not found at {template_md}")

    template = extract_template(template_md.read_text())

    substitutions = {
        "{{TITLE}}": args.title,
        "{{SPEAKERS}}": args.speakers,
        "{{VIDEO_URL}}": args.video_url,
        "{{VIDEO_DURATION}}": args.duration,
        "{{WORK_DIR}}": str(args.work_dir),
        "{{SRT_PATH}}": str(args.srt_path),
        "{{INDEX_PATH}}": str(args.index_path),
        "{{SLIDE_COUNT}}": str(args.slide_count),
        "{{OUTPUT_PATH}}": str(args.output_path),
    }

    rendered = template
    for placeholder, value in substitutions.items():
        rendered = rendered.replace(placeholder, value)

    leftover = re.findall(r"\{\{[A-Z_]+\}\}", rendered)
    if leftover:
        sys.exit(f"FATAL: unresolved placeholders: {set(leftover)}")

    print(rendered)


if __name__ == "__main__":
    main()
