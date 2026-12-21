"""Build INDEX.md: keyframe image + timestamp jump link + spoken subtitle window.

Usage: python3 build_index.py <dir> <video_id> [prefix]
  dir       — target directory containing slides/ and <prefix>.en.srt
  video_id  — YouTube video ID (for building &t=Xs jump links)
  prefix    — filename prefix used by prepare.sh (default: video)
"""
import json
import re
import sys
from pathlib import Path

WINDOW_SECONDS = 60


def parse_timestamps(log_path: Path) -> list[float]:
    text = log_path.read_text()
    return [float(m) for m in re.findall(r"pts_time:([0-9.]+)", text)]


def parse_srt(path: Path) -> list[tuple[float, float, str]]:
    blocks = re.split(r"\n\n+", path.read_text().strip())
    out = []
    for b in blocks:
        lines = b.strip().split("\n")
        if len(lines) < 3:
            continue
        m = re.match(r"(\d+:\d+:\d+,\d+) --> (\d+:\d+:\d+,\d+)", lines[1])
        if not m:
            continue
        out.append((to_sec(m.group(1)), to_sec(m.group(2)), " ".join(lines[2:]).strip()))
    return out


def to_sec(s: str) -> float:
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def fmt_ts(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def window_text(subs, start, end):
    lines = [t for (s, e, t) in subs if s >= start - 2 and s < end]
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    here = Path(sys.argv[1]).resolve()
    video_id = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "video"

    scene_log = here / "slides" / "scene.log"
    # 中文源优先（subagent 直接用中文 SRT 做语义窗口），fallback 到英文
    srt_zh = here / f"{prefix}.zh.srt"
    srt_en = here / f"{prefix}.en.srt"
    srt = srt_zh if srt_zh.exists() else srt_en
    slides_dir = here / "slides"
    out = here / "INDEX.md"

    if not scene_log.exists():
        sys.exit(f"missing {scene_log}")
    if not srt.exists():
        sys.exit(f"missing {srt_zh} / {srt_en}")

    timestamps = parse_timestamps(scene_log)
    if srt==srt_en:
        from deroll import parse_srt as read_cues,dedup_stream
        subs=[(t,t,w) for w,t in dedup_stream(read_cues(srt))]
    else:
        subs=parse_srt(srt)
    original = parse_srt(srt_en) if srt == srt_zh and srt_en.exists() else []
    # 按 ffmpeg 的 1 起始编号对齐，不能把缺图后的截图往前挪。
    manifest = slides_dir / "frame-map.json"
    known = json.loads(manifest.read_text()) if manifest.is_file() else None
    slide_files = {}
    for file in slides_dir.glob("slide_*.jpg"):
        match = re.fullmatch(r"slide_(\d+)\.jpg", file.name)
        if not match:
            continue
        i = int(match[1]) - 1
        if i < 0 or i >= len(timestamps):
            print(f"忽略本次时间表外的图片 {file.name}", file=sys.stderr)
            continue
        if known is not None and known.get(file.name) != timestamps[i]:
            sys.exit(f"与抽帧清单不符，请重新抽帧 {file.name}")
        if i in slide_files:
            sys.exit(f"重复帧号 {i+1}，请核对图片")
        slide_files[i] = file
    n = len(timestamps)
    missing = [i+1 for i in range(n) if i not in slide_files]
    if missing:
        print(f"缺少截图，未挪用后续图片 {missing}", file=sys.stderr)
    if not slide_files:
        sys.exit("没有可对应时间的截图")

    yt_base = f"https://www.youtube.com/watch?v={video_id}"

    lines = [
        f"# {here.name} — Slide Index",
        "",
        f"Video: [YouTube]({yt_base})  ",
        f"Slides auto-extracted via ffmpeg scene detection, {n} frames",
        "",
        "| # | Time | Slide | Spoken context |",
        "|---|------|-------|----------------|",
    ]
    for i in range(n):
        t = timestamps[i]
        t_next = timestamps[i + 1] if i + 1 < n else t + WINDOW_SECONDS
        t_end = min(t_next, t + WINDOW_SECONDS * 3)
        ctx = window_text(subs, t, t_end)
        if original:
            source = window_text(original, t, t_end)
            if source and not ctx:
                ctx = "此时段缺译文 · " + source
        if len(ctx) > 280:
            ctx = ctx[:277] + "..."
        ctx = ctx.replace("|", "\\|")
        picture = f"![](slides/{slide_files[i].name})" if i in slide_files else "缺少截图"
        lines.append(
            f"| {i+1:02d} | [{fmt_ts(t)}]({yt_base}&t={int(t)}s) | {picture} | {ctx or "此时段无字幕"} |"
        )

    out.write_text("\n".join(lines) + "\n")
    print(f"wrote {out} with {n} slides")


if __name__ == "__main__":
    main()