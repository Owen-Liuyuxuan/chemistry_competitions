"""Scan derived/ WebP segments for blank tail strips, top-edge clipped ink, and extreme fragmentation."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def analyze_image(path: Path):
    """Return dark-ink ratio and top-edge ink fraction for a WebP crop."""
    with Image.open(path) as im:
        gray = im.convert("L")
        w, h = gray.size
        pixels = gray.tobytes()

    dark = sum(1 for v in pixels if v < 210)
    ink_ratio = dark / max(1, w * h)

    top_rows = min(3, h)
    top_slice = pixels[: w * top_rows]
    top_dark = sum(1 for v in top_slice if v < 200)
    top_ratio = top_dark / max(1, w * top_rows)

    bottom_rows = min(3, h)
    bot_slice = pixels[w * (h - bottom_rows) :]
    bot_dark = sum(1 for v in bot_slice if v < 200)
    bot_ratio = bot_dark / max(1, w * bottom_rows)
    return w, h, ink_ratio, top_ratio, bot_ratio


def scan_ccho_theory():
    """Scan all CChO theory problem and solution crops without altering any files."""
    data = json.loads((ROOT / "catalog" / "questions.json").read_text(encoding="utf-8"))
    questions = data["questions"] if isinstance(data, dict) else data
    ccho = [q for q in questions if q["competition"] == "CChO" and "practical" not in q["paper_id"]]

    blank_strips = []
    top_clipped = []
    bottom_clipped = []
    thin_strips = []
    fragmented = []

    for q in ccho:
        qid = q["id"]
        for role in ("problem", "solution"):
            block = q.get(role) or {}
            segs = block.get("segments") or []
            if len(segs) >= 8:
                fragmented.append((qid, role, len(segs)))
            for seg in segs:
                rel = seg["image"]
                clip = seg["clip"]
                clip_h = clip[3] - clip[1]
                if clip_h < 45:
                    thin_strips.append((qid, role, seg["page"], clip_h, rel))
                w, h, ink, top_r, bot_r = analyze_image(ROOT / rel)
                if ink < 0.0015:
                    blank_strips.append((qid, role, seg["page"], ink, w, h, rel))
                if top_r > 0.015:
                    top_clipped.append((qid, role, seg["page"], top_r, rel))
                if bot_r > 0.015:
                    bottom_clipped.append((qid, role, seg["page"], bot_r, rel))

    return {
        "total_questions": len(ccho),
        "blank_strips": blank_strips,
        "top_clipped": top_clipped,
        "bottom_clipped": bottom_clipped,
        "thin_strips": thin_strips,
        "fragmented": fragmented,
    }


def format_markdown(res):
    """Format scan findings as a portable Markdown report."""
    lines = [
        "# CChO 理论卷面切片缺陷自动扫描报告",
        "",
        f"- **扫描范围**：CChO 理论题共 **{res['total_questions']}** 题（仅读取 `catalog/questions.json` 与 `derived/`，零模型调用）",
        f"- **疑似纯白/水印空条**（暗像素比例 `< 0.15%`）：**{len(res['blank_strips'])}** 张",
        f"- **疑似顶部截断残行**（顶部 3px 暗像素 `> 1.5%`）：**{len(res['top_clipped'])}** 张",
        f"- **疑似底部截断残行**（底部 3px 暗像素 `> 1.5%`）：**{len(res['bottom_clipped'])}** 张",
        f"- **极窄切片**（PDF 裁剪高度 `< 45 pt`）：**{len(res['thin_strips'])}** 张",
        f"- **高碎片化题目**（单题单侧切片 `>= 8` 张）：**{len(res['fragmented'])}** 项",
        "",
        "## 1. 疑似纯白 / 水印空条（优先清理）",
        "",
    ]
    if res["blank_strips"]:
        lines.append("| 题号 | 类别 | 页码 | 暗像素占比 | 图像尺寸 | 路径 |")
        lines.append("|---|---|---:|---:|---|---|")
        for qid, role, page, ink, w, h, rel in res["blank_strips"]:
            lines.append(f"| `{qid}` | {role} | {page} | {ink * 100:.3f}% | {w}×{h} | `{rel}` |")
    else:
        lines.append("无。")

    lines.extend(["", "## 2. 疑似顶部截断或上题残行侵入", ""])
    if res["top_clipped"]:
        lines.append("| 题号 | 类别 | 页码 | 顶边 3px 暗像素 | 路径 |")
        lines.append("|---|---|---:|---:|---|")
        for qid, role, page, top_r, rel in res["top_clipped"]:
            lines.append(f"| `{qid}` | {role} | {page} | {top_r * 100:.2f}% | `{rel}` |")
    else:
        lines.append("无。")

    lines.extend(["", "## 3. 疑似底部截断", ""])
    if res["bottom_clipped"]:
        lines.append("| 题号 | 类别 | 页码 | 底边 3px 暗像素 | 路径 |")
        lines.append("|---|---|---:|---:|---|")
        for qid, role, page, bot_r, rel in res["bottom_clipped"]:
            lines.append(f"| `{qid}` | {role} | {page} | {bot_r * 100:.2f}% | `{rel}` |")
    else:
        lines.append("无。")

    lines.extend(["", "## 4. 极窄切片与高碎片化统计（按卷汇总）", ""])
    by_paper = defaultdict(list)
    for qid, role, page, clip_h, rel in res["thin_strips"]:
        by_paper[qid.rsplit("-q", 1)[0]].append((qid, role, page, clip_h))
    if by_paper:
        lines.append("### 极窄切片（`< 45 pt`）按卷计数")
        lines.append("")
        for pid, rows in sorted(by_paper.items()):
            lines.append(f"- `{pid}`：**{len(rows)}** 张")
    if res["fragmented"]:
        lines.extend(["", "### 单题单侧切片 `>= 8` 张", ""])
        for qid, role, count in res["fragmented"]:
            lines.append(f"- `{qid}` ({role})：{count} 张")
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--output", type=Path, help="Optional output Markdown path")
    args = parser.parse_args()
    md = format_markdown(scan_ccho_theory())
    if args.output:
        args.output.write_text(md, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(md)


if __name__ == "__main__":
    main()
