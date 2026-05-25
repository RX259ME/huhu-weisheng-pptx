#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
BUILD_SCRIPT = SKILL_DIR / "scripts" / "build_working_deck.py"
QA_SCRIPT = SKILL_DIR / "scripts" / "qa_deck.py"
DEFAULT_MAPPING = "0,1,2,4,8,9,12"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a Tencent-template smoke-test deck and run basic PPTX QA.")
    parser.add_argument("--output", required=True, help="Output PPTX path")
    parser.add_argument("--mapping", default=DEFAULT_MAPPING, help="Comma-separated 0-based template slide indices")
    parser.add_argument("--report", help="QA report path. Default: <output stem>-qa-report.md")
    return parser.parse_args()


def run(cmd: list[str]) -> None:
    print("$ " + " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> int:
    args = parse_args()
    output = Path(args.output).expanduser().resolve()
    report = Path(args.report).expanduser().resolve() if args.report else output.with_name(f"{output.stem}-qa-report.md")
    output.parent.mkdir(parents=True, exist_ok=True)

    run([sys.executable, str(BUILD_SCRIPT), "--output", str(output), "--mapping", args.mapping])
    run([sys.executable, str(QA_SCRIPT), str(output), "--report", str(report), "--warn-only"])

    print(f"Smoke test deck: {output}")
    print(f"QA report: {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
