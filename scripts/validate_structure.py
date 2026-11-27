#!/usr/bin/env python3
"""Check that every problem follows the mandatory documentation structure.

This is the 'content audit' from QUALITY_ASSURANCE.md in executable form.
It checks structure only. Compiling and running is done by run_tests.py.

Exit code 0 means every problem is structurally complete.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = ["README.md", "problem.md", "approach.md", "solution.cpp", "test_cases.md", "complexity.md"]

# Headings every approach.md must contain (docs/CONTRIBUTING.md explains each one).
APPROACH_HEADINGS = [
    "Intuitive Explanation",
    "Real-World Analogy",
    "Step-by-Step Reasoning",
    "Algorithm Workflow",
    "Visualization",
    "Dry Run",
    "Alternative Approaches",
]
PROBLEM_HEADINGS = [
    "Problem Statement",
    "Real-World Context",
    "Input Format",
    "Output Format",
    "Constraints",
    "Examples",
    "Edge Cases",
    "Important Observations",
]
COMPLEXITY_HEADINGS = ["Time Complexity", "Space Complexity", "Best, Average and Worst Case", "Why", "Bottlenecks", "Possible Optimizations"]
README_HEADINGS = ["Difficulty", "Main topic", "Prerequisites", "Learning objectives", "Estimated learning time", "Related problems", "Learning progression"]

MERMAID_RE = re.compile(r"```mermaid\n.+?```", re.DOTALL)
TEST_HEADING_RE = re.compile(r"^## Test \d+ \| \w+ \| .+$", re.MULTILINE)


def headings(text: str) -> list[str]:
    return [re.sub(r"^[#\s\d.]+", "", line).strip() for line in text.splitlines() if line.startswith("#")]


def missing_headings(text: str, required: list[str]) -> list[str]:
    present = " | ".join(headings(text)).lower()
    return [h for h in required if h.lower() not in present]


def check_problem(problem: Path) -> list[str]:
    errors: list[str] = []
    for name in REQUIRED_FILES:
        if not (problem / name).is_file():
            errors.append(f"missing file {name}")
    if errors:
        return errors

    checks = [
        ("README.md", README_HEADINGS),
        ("problem.md", PROBLEM_HEADINGS),
        ("approach.md", APPROACH_HEADINGS),
        ("complexity.md", COMPLEXITY_HEADINGS),
    ]
    for filename, required in checks:
        text = (problem / filename).read_text(encoding="utf-8")
        for heading in missing_headings(text, required):
            errors.append(f"{filename}: missing section '{heading}'")

    approach = (problem / "approach.md").read_text(encoding="utf-8")
    if not MERMAID_RE.search(approach):
        errors.append("approach.md: no Mermaid diagram")

    problem_text = (problem / "problem.md").read_text(encoding="utf-8")
    example_count = len(re.findall(r"^#{3,4}\s*Example\s+\d+", problem_text, re.MULTILINE))
    if example_count < 3:
        errors.append(f"problem.md: {example_count} examples, need at least 3")

    tests = (problem / "test_cases.md").read_text(encoding="utf-8")
    if len(TEST_HEADING_RE.findall(tests)) < 5:
        errors.append("test_cases.md: fewer than 5 test cases")

    source = (problem / "solution.cpp").read_text(encoding="utf-8")
    if "int main" not in source:
        errors.append("solution.cpp: no main()")
    if "TODO" in source or "TODO" in approach:
        errors.append("contains TODO placeholder")
    return errors


LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)")
FENCE_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)


def broken_links(markdown_file: Path) -> list[str]:
    """Return relative links in a Markdown file whose target does not exist."""
    text = FENCE_BLOCK_RE.sub("", markdown_file.read_text(encoding="utf-8"))
    broken = []
    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if path and not (markdown_file.parent / path).resolve().exists():
            broken.append(target)
    return broken


def check_links() -> int:
    failed = 0
    for markdown_file in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in markdown_file.parts or "build" in markdown_file.parts:
            continue
        for target in broken_links(markdown_file):
            failed += 1
            print(f"[FAIL] {markdown_file.relative_to(REPO_ROOT)}: broken link -> {target}")
    print(f"Link audit: {'OK' if failed == 0 else str(failed) + ' broken link(s)'}")
    return failed


def main() -> int:
    problems = sorted(p.parent for p in REPO_ROOT.glob("[0-9][0-9]-*/*/solution.cpp"))
    # A directory with documents but no solution is also a violation.
    for directory in sorted(REPO_ROOT.glob("[0-9][0-9]-*/*/")):
        if directory.is_dir() and not (directory / "solution.cpp").exists():
            print(f"[FAIL] {directory.relative_to(REPO_ROOT)}: problem directory without solution.cpp")
            return 1
    failed = 0
    for problem in problems:
        errors = check_problem(problem)
        name = problem.relative_to(REPO_ROOT)
        if errors:
            failed += 1
            print(f"[FAIL] {name}")
            for error in errors:
                print(f"       - {error}")
        else:
            print(f"[ OK ] {name}")
    print(f"\nStructure audit: {len(problems) - failed}/{len(problems)} problems complete")
    broken = check_links()
    return 1 if failed or broken else 0


if __name__ == "__main__":
    sys.exit(main())
