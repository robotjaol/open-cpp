#!/usr/bin/env python3
"""Render every ```mermaid block in the repository to check its syntax.

Needs Mermaid CLI (mmdc) and a Chromium binary:
    npm install -g @mermaid-js/mermaid-cli
    python3 scripts/validate_mermaid.py --mmdc mmdc --chrome /path/to/chromium

A diagram that renders without an error is syntactically valid. Whether it
teaches well is a human review question (see QUALITY_ASSURANCE.md).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BLOCK_RE = re.compile(r"```mermaid\n(.*?)```", re.DOTALL)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mmdc", default="mmdc", help="path to the mmdc executable")
    parser.add_argument("--chrome", help="path to a Chromium/Chrome binary")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        config = {"args": ["--no-sandbox", "--disable-setuid-sandbox"]}
        if args.chrome:
            config["executablePath"] = args.chrome
        puppeteer_config = tmp_path / "puppeteer.json"
        puppeteer_config.write_text(json.dumps(config), encoding="utf-8")

        total = failed = 0
        for markdown in sorted(REPO_ROOT.rglob("*.md")):
            if ".git" in markdown.parts or "build" in markdown.parts:
                continue
            for index, block in enumerate(BLOCK_RE.findall(markdown.read_text(encoding="utf-8")), 1):
                total += 1
                source = tmp_path / "diagram.mmd"
                source.write_text(block, encoding="utf-8")
                result = subprocess.run(
                    [args.mmdc, "-i", str(source), "-o", str(tmp_path / "out.svg"),
                     "-p", str(puppeteer_config), "-q"],
                    capture_output=True, text=True)
                name = f"{markdown.relative_to(REPO_ROOT)} (diagram {index})"
                if result.returncode != 0:
                    failed += 1
                    print(f"[FAIL] {name}\n{result.stderr.strip()[:600]}")
                else:
                    print(f"[ OK ] {name}")
    print(f"\nMermaid audit: {total - failed}/{total} diagrams render")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
