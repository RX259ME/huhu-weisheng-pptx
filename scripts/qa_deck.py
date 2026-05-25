#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import re
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET

TEXT_NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
SLIDE_RE = re.compile(r"ppt/slides/slide(\d+)\.xml$")
PLACEHOLDER_PATTERNS = [
    re.compile(r"x{3,}", re.I),
    re.compile(r"lorem|ipsum", re.I),
    re.compile(r"click\s+to\s+add", re.I),
    re.compile(r"this\s+(page|slide)\s+layout", re.I),
    re.compile(r"单击.*添加"),
    re.compile(r"请输入|请填写|待补充|占位符|示例文本"),
    re.compile(r"使用此页请|内容标题|内容文本|替换为自选图片"),
]


@dataclass
class SlideText:
    number: int
    text_runs: list[str]

    @property
    def text(self) -> str:
        return " ".join(run.strip() for run in self.text_runs if run.strip())

    @property
    def char_count(self) -> int:
        return len(self.text.replace(" ", ""))


def parse_slide_number(name: str) -> int:
    match = SLIDE_RE.search(name)
    if not match:
        return 0
    return int(match.group(1))


def extract_slides(pptx: Path) -> list[SlideText]:
    slides: list[SlideText] = []
    with zipfile.ZipFile(pptx) as zf:
        slide_names = sorted(
            [name for name in zf.namelist() if SLIDE_RE.search(name)],
            key=parse_slide_number,
        )
        for name in slide_names:
            xml_bytes = zf.read(name)
            root = ET.fromstring(xml_bytes)
            runs = [html.unescape(node.text or "") for node in root.findall(".//a:t", TEXT_NS)]
            slides.append(SlideText(number=parse_slide_number(name), text_runs=runs))
    return slides


def find_issues(slides: list[SlideText], min_chars: int, max_title_chars: int) -> list[tuple[int, str, str]]:
    issues: list[tuple[int, str, str]] = []
    for slide in slides:
        combined = slide.text
        if slide.char_count < min_chars:
            issues.append((slide.number, "文本过少", f"仅 {slide.char_count} 个非空字符，可能仍是空白页或未替换页"))
        for pattern in PLACEHOLDER_PATTERNS:
            if pattern.search(combined):
                issues.append((slide.number, "疑似占位文本", pattern.pattern))
        first_run = next((run.strip() for run in slide.text_runs if run.strip()), "")
        if len(first_run) > max_title_chars:
            issues.append((slide.number, "疑似标题过长", f"首段 {len(first_run)} 字：{first_run[:80]}"))
    return issues


def write_report(report: Path, pptx: Path, slides: list[SlideText], issues: list[tuple[int, str, str]]) -> None:
    lines: list[str] = []
    lines.append(f"# PPTX QA Report")
    lines.append("")
    lines.append(f"- 文件：`{pptx}`")
    lines.append(f"- 页数：{len(slides)}")
    lines.append(f"- 问题数：{len(issues)}")
    lines.append("")
    lines.append("## 质检结论")
    lines.append("")
    if issues:
        lines.append("发现需要人工复核的问题。优先检查占位文本、空白页、过长标题和模板残留。")
    else:
        lines.append("未发现基础文本层面的明显问题。仍需进行缩略图/视觉人工复核。")
    lines.append("")
    lines.append("## 问题清单")
    lines.append("")
    if issues:
        lines.append("| 页码 | 类型 | 说明 |")
        lines.append("|---:|---|---|")
        for slide_no, issue_type, detail in issues:
            safe_detail = detail.replace("|", "\\|")
            lines.append(f"| {slide_no} | {issue_type} | {safe_detail} |")
    else:
        lines.append("无。")
    lines.append("")
    lines.append("## 每页文本快照")
    lines.append("")
    for slide in slides:
        snippet = slide.text[:260].replace("|", "\\|")
        lines.append(f"### Slide {slide.number}")
        lines.append("")
        lines.append(f"- 字符数：{slide.char_count}")
        lines.append(f"- 文本：{snippet if snippet else '（无文本）'}")
        lines.append("")
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run basic QA checks on a PPTX deck and write a Markdown report.")
    parser.add_argument("pptx", help="PPTX file to inspect")
    parser.add_argument("--report", help="Markdown report path. Default: <pptx stem>-qa-report.md")
    parser.add_argument("--min-chars", type=int, default=1, help="Minimum non-space characters expected per slide")
    parser.add_argument("--max-title-chars", type=int, default=34, help="Flag the first text run if it is longer than this")
    parser.add_argument("--warn-only", action="store_true", help="Always exit 0 even if issues are found")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    pptx = Path(args.pptx).expanduser().resolve()
    if not pptx.exists():
        print(f"PPTX not found: {pptx}", file=sys.stderr)
        return 2
    if pptx.suffix.lower() != ".pptx":
        print(f"Not a .pptx file: {pptx}", file=sys.stderr)
        return 2

    report = Path(args.report).expanduser().resolve() if args.report else pptx.with_name(f"{pptx.stem}-qa-report.md")
    slides = extract_slides(pptx)
    issues = find_issues(slides, min_chars=args.min_chars, max_title_chars=args.max_title_chars)
    write_report(report, pptx, slides, issues)

    print(f"slides={len(slides)} issues={len(issues)} report={report}")
    if issues and not args.warn_only:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
