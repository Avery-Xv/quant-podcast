#!/usr/bin/env python3
"""Strip sponsor placeholders from a LECTURE-NOTES.zh.md.

只删「赞助口播的占位」，不因为正文里出现「广告 / 赞助 / sponsor」字样就删。
一块括注要同时满足两条才删：

  1. 位置：独立成段 —— 整行（可带 `> ` 引用前缀、`**说话人：**` 前缀）就是这一对括号，
     可以跨多行，但不跨空行。
  2. 内容：括号里是在「标记赞助」，不是「提到广告」——
       - 以赞助标签开头：`（赞助：WorkOS — …）` `[赞助商片段：…]` `(Sponsor: …)` `（广告时间）`
       - 或是一句略去说明：`（此处略去 DX 赞助口播）` `（节目此处插入 sponsor 段：…）`

写在一轮发言行内的括注只认第二种（略去说明），如 `……我们马上回来。（此处略去 WorkOS 赞助口播）`。

任何情况下都不动：标题行（`#`）、列表行（目录就是列表行）、代码块。
所以章名叫「为 Python 打个广告」、括注里解释「Meta 的广告系统怎么运作」都不会被删（ae-go#1116）。

提到了这些字样但没删的括注会列在输出里（kept），里面如果有真的赞助口播，
或者主持人念的赞助段落是多段叙述（Lenny's Podcast 的 WorkOS / Vanta / DX 那种，没有括号），
正则不可靠 —— 按 README「多段广告：派 subagent」处理。

Usage:
  strip-ads.py <file> [--dry-run]
  exit 0 = OK; prints "removed N ad block(s)"
"""
import argparse
import re
import sys
from pathlib import Path

# 历史（2026-05-15）：关键词集合里有过 `Ad`，搭配 IGNORECASE 把 admiral / Maduro / paradox
# 的括注全删了，当时只去掉了那个词。
# 历史（2026-12-07，ae-go#1116）：判定一直是「任何一对括号里出现关键词就整块删」，
# 目录行 `[…打个广告…](#…广告…)` 和解释广告系统的括注都中招。现在改成上面的两条。

_CLOSERS = {"（": "）)", "(": "）)", "[": "]"}
_OPENERS = {"（": "（(", "(": "（(", "[": "["}

_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_HEADING_RE = re.compile(r"^\s{0,3}#{1,6}(\s|$)")
_LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")
_QUOTE_RE = re.compile(r"^\s{0,3}(?:>\s?)+")
_SPEAKER_RE = re.compile(r"^\*\*[^*\n]{1,40}\*\*\s*[：:]?\s*")

# 标签开头：赞助 / 赞助商 / Sponsor(ed) / Ad，可带「口播 / 片段 / read / break」，后面是分隔符或到此为止。
# 单独的「广告」不算标签（`（广告：Meta、TikTok；自然：…）` 是正文），要带「口播 / 时间 / 片段」这类词，
# 或者整块就只有「广告」两个字。英文 `Ad-hoc` 这种连字符不算分隔符。
_SEP = r"(?:\s*[：:—–]|\s+-\s|\s+by(?![A-Za-z])|\s*$)"
_LABEL_RE = re.compile(
    r"^\s*(?:"
    r"赞助商?(?:口播|广告|片段|段落|段|信息|内容)?"
    r"|广告(?:口播|时间|时段|插播|片段|段落|段)"
    r"|插播广告"
    r"|sponsor(?:ed|s)?(?:\s+(?:read|break|message|segment|spot)s?)?"
    r"|ads?(?:\s+(?:read|break)s?)?"
    r"|advertisements?"
    r")" + _SEP + r"|^\s*广告\s*$",
    re.IGNORECASE,
)

# 略去说明：「略去 / 跳过 / 插入…」后面同一句里跟着一个指「赞助段落」的名词短语。
# 「广告」必须是「广告口播 / 两段广告」这种指一段广告的说法，「广告系统」「投广告」不算。
_ELIDE = r"(?:略去|略过|省略|跳过|删去|插入|插播)"
_SPONSOR_NP = (
    r"(?:"
    r"赞助商?[^，,。；;\n]{0,20}?(?:口播|广告|片段|段落|read)"
    r"|赞助商?(?:内容|部分|信息|段)?(?=\s*(?:[：:，,。.；;—–、]|$))"
    r"|(?<![A-Za-z])sponsor(?:ed|s)?(?![A-Za-z])"
    r"|广告(?:口播|时间|时段|段落|片段|插播)"
    r"|(?:段|条|则)\s*广告(?![一-鿿])"
    r")"
)
_ELISION_RE = re.compile(
    _ELIDE + r"[^。；;\n]{0,40}?" + _SPONSOR_NP          # 此处略去 DX 赞助口播
    + r"|" + _SPONSOR_NP + r"[^。；;\n]{0,12}?" + _ELIDE,  # WorkOS 赞助口播，此处略去
    re.IGNORECASE,
)

# 行内不嵌套的一对括号
_INLINE_RE = re.compile(r"[ \t]*[（(\[]([^（(\[）)\]\n]*)[）)\]]")
# 「提到了但没删」的清单用：括号里出现过这些字样
_MENTION_RE = re.compile(
    r"[（(\[][^）)\]\n]*?(?:赞助|广告|(?<![A-Za-z])sponsor)[^）)\]\n]*?[）)\]]", re.IGNORECASE
)


def is_elision(inner: str) -> bool:
    return bool(_ELISION_RE.search(inner))


def is_sponsor_placeholder(inner: str) -> bool:
    """括号里的内容是不是在标记赞助（而不只是提到广告）。"""
    return bool(_LABEL_RE.search(inner)) or is_elision(inner)


def _protected(line: str) -> bool:
    return bool(_HEADING_RE.match(line) or _LIST_RE.match(line))


def _strip_prefix(line: str) -> str:
    """去掉引用前缀，剩下这一行真正的内容。"""
    s = _QUOTE_RE.sub("", line.rstrip("\r\n"), count=1)
    return s.lstrip()


def _block_end(lines, i, in_fence):
    """lines[i] 起是不是一块独立成段的括注；是就返回 (末行下标, 括号内文本)，否则 None。"""
    first = _SPEAKER_RE.sub("", _strip_prefix(lines[i]), count=1)
    if not first or first[0] not in _CLOSERS:
        return None
    opener = first[0]
    openers, closers = _OPENERS[opener], _CLOSERS[opener]
    depth, inner = 0, []
    for j in range(i, len(lines)):
        if j > i:
            raw = lines[j]
            if in_fence[j] or not raw.strip() or _protected(raw):
                return None  # 括号没在本段里闭合
            text = _strip_prefix(raw)
        else:
            text = first
        for k, ch in enumerate(text):
            if ch in openers:
                depth += 1
            elif ch in closers:
                depth -= 1
                if depth == 0:
                    if text[k + 1:].strip():
                        return None  # 括号后面还有正文，不是独立成段
                    inner.append(text[: k + 1])
                    return j, "\n".join(inner)[1:-1]
        inner.append(text)
    return None


def strip_ads(text: str):
    """返回 (新文本, 删掉的块列表, 提到广告字样但保留的 [(行号, 预览)])。"""
    lines = text.splitlines(keepends=True)
    in_fence, fenced = [], False
    for line in lines:
        if _FENCE_RE.match(line):
            in_fence.append(True)
            fenced = not fenced
        else:
            in_fence.append(fenced)

    out = list(lines)  # 删掉的行置 None
    removed = []

    i = 0
    while i < len(lines):
        line = lines[i]
        if in_fence[i] or not line.strip() or _protected(line):
            i += 1
            continue
        # 1) 独立成段的括注
        found = _block_end(lines, i, in_fence)
        if found and is_sponsor_placeholder(found[1]):
            j = found[0]
            removed.append("".join(lines[i: j + 1]).strip())
            for k in range(i, j + 1):
                out[k] = None
            i = j + 1
            continue
        # 2) 行内的略去说明
        hits = [m for m in _INLINE_RE.finditer(line) if is_elision(m.group(1))]
        if hits:
            eol = line[len(line.rstrip("\r\n")):]
            body = line.rstrip("\r\n")
            for m in reversed(hits):
                removed.append(m.group(0).strip())
                body = body[: m.start()] + body[m.end():]
            rest = _SPEAKER_RE.sub("", _strip_prefix(body), count=1)
            out[i] = (body.rstrip() + eol) if rest.strip() else None
        i += 1

    # 拼回去；删掉的块两边都是空行时只留一个
    result = []
    dropped = False
    for item in out:
        if item is None:
            dropped = True
            continue
        if dropped and not item.strip() and (not result or not result[-1].strip()):
            continue
        dropped = False
        result.append(item)
    while dropped and result and not result[-1].strip():
        result.pop()  # 删的是文末那一块：不留一串结尾空行
    new_text = "".join(result)

    kept = []
    fenced = False
    for n, line in enumerate(new_text.splitlines(), 1):
        if _FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced or _protected(line):
            continue
        for m in _MENTION_RE.finditer(line):
            kept.append((n, m.group(0)))
    return new_text, removed, kept


def _preview(s: str, width: int = 80) -> str:
    s = s.replace("\n", " ")
    return s if len(s) <= width else s[:width] + "..."


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", type=Path)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    if not args.file.exists():
        sys.exit(f"file not found: {args.file}")

    text = args.file.read_text(encoding="utf-8")
    new_text, removed, kept = strip_ads(text)
    name = args.file.name

    if not removed:
        print(f"{name}: 0 ad blocks found (no-op)")
        print("  for multi-paragraph sponsor reads, dispatch a Claude subagent (see skill/README.md)")
    else:
        verb = "would remove" if args.dry_run else "removed"
        print(f"{name}: {verb} {len(removed)} ad block(s):")
        for block in removed:
            print(f"  - {_preview(block)}")
        if not args.dry_run:
            args.file.write_text(new_text, encoding="utf-8")

    if kept:
        print(f"{name}: kept {len(kept)} bracketed mention(s) of 广告/赞助/sponsor (body text, not a sponsor placeholder)."
              " If one IS a sponsor read, remove it via subagent:")
        for n, s in kept[:10]:
            print(f"  L{n}: {_preview(s, 60)}")
        if len(kept) > 10:
            print(f"  ... and {len(kept) - 10} more")


if __name__ == "__main__":
    main()
