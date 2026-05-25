#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
DEFAULT_TEMPLATE = SKILL_DIR / "assets" / "tencent-template-base.pptx"
REARRANGE_CANDIDATES = [
    Path.home() / ".workbuddy" / "skills" / "pptx" / "scripts" / "rearrange.py",
    Path.cwd() / ".workbuddy" / "skills" / "pptx" / "scripts" / "rearrange.py",
    Path.cwd() / ".codebuddy" / "skills" / "pptx" / "scripts" / "rearrange.py",
]
PYTHON = Path(sys.executable)


def resolve_rearrange_script() -> Path | None:
    for candidate in REARRANGE_CANDIDATES:
        if candidate.exists():
            return candidate.resolve()
    return None


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build a working PPTX from the Tencent template using 0-based slide mapping.")
    p.add_argument("--output", required=True, help="Output PPTX path")
    p.add_argument("--mapping", required=True, help='Comma-separated 0-based indices, e.g. "0,1,2,4,8,12"')
    p.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="Template PPTX path")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    template = Path(args.template).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()

    rearrange_script = resolve_rearrange_script()

    if not template.exists():
        print(f"Template not found: {template}", file=sys.stderr)
        return 1
    if rearrange_script is None:
        print(
            "rearrange.py not found. Checked: " + ", ".join(str(p) for p in REARRANGE_CANDIDATES),
            file=sys.stderr,
        )
        return 1

    output.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        str(PYTHON),
        str(rearrange_script),
        str(template),
        str(output),
        args.mapping,
    ]
    subprocess.run(cmd, check=True)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
