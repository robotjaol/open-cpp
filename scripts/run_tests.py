#!/usr/bin/env python3
"""Compile and test open-cpp solutions.

Each problem directory holds a solution.cpp and a test_cases.md. The test
cases live only in test_cases.md, so the documentation and the automated
tests can never drift apart.

Examples:
    python3 scripts/run_tests.py --problem 00-cpp-foundations/01-hello-world
    python3 scripts/run_tests.py --module 00-cpp-foundations
    python3 scripts/run_tests.py --all --compiler clang++
    python3 scripts/run_tests.py --all --sanitize
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STD = "c++20"
VALID_CATEGORIES = {"basic", "normal", "boundary", "edge", "invalid"}
MIN_TESTS = 5

HEADING_RE = re.compile(r"^## Test (\d+) \| (\w+) \| (.+?)\s*$", re.MULTILINE)
FENCE_RE = re.compile(r"```text\n(.*?)```", re.DOTALL)
STD_RE = re.compile(r"open-cpp:\s*std=(c\+\+\d\d)")
TIME_RE = re.compile(r"open-cpp:\s*timeout=(\d+)")


@dataclass
class TestCase:
    number: int
    category: str
    title: str
    stdin: str
    expected: str


def parse_test_cases(path: Path) -> list[TestCase]:
    """Read test cases from test_cases.md.

    Format of one case:
        ## Test 1 | basic | Short title
        **Input**
        ```text
        ...
        ```
        **Expected output**
        ```text
        ...
        ```
    """
    text = path.read_text(encoding="utf-8")
    matches = list(HEADING_RE.finditer(text))
    cases: list[TestCase] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks = FENCE_RE.findall(text[match.end():end])
        if len(blocks) != 2:
            raise ValueError(
                f"{path}: Test {match.group(1)} needs exactly 2 ```text blocks "
                f"(input, expected output), found {len(blocks)}"
            )
        category = match.group(2)
        if category not in VALID_CATEGORIES:
            raise ValueError(f"{path}: Test {match.group(1)} has unknown category '{category}'")
        cases.append(TestCase(int(match.group(1)), category, match.group(3), blocks[0], blocks[1]))
    return cases


def normalize(output: str) -> list[str]:
    """Ignore trailing spaces and trailing blank lines, nothing else."""
    lines = [line.rstrip() for line in output.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def read_source_options(source: Path) -> tuple[str, int]:
    """Read optional 'open-cpp: std=...' and 'open-cpp: timeout=...' header comments."""
    head = "\n".join(source.read_text(encoding="utf-8").splitlines()[:8])
    std = STD_RE.search(head)
    timeout = TIME_RE.search(head)
    return (std.group(1) if std else DEFAULT_STD), (int(timeout.group(1)) if timeout else 5)


def compile_solution(problem: Path, compiler: str, sanitize: bool, out_dir: Path) -> tuple[Path | None, str]:
    source = problem / "solution.cpp"
    std, _ = read_source_options(source)
    binary = out_dir / "solution"
    flags = [compiler, f"-std={std}", "-Wall", "-Wextra", "-pedantic", "-Werror", "-DOPEN_CPP_CROSSCHECK"]
    if sanitize:
        flags += ["-O1", "-g", "-fsanitize=address,undefined", "-fno-sanitize-recover=undefined"]
    else:
        flags += ["-O2"]
    flags += [str(source), "-o", str(binary)]
    result = subprocess.run(flags, capture_output=True, text=True)
    if result.returncode != 0:
        return None, result.stderr.strip()
    return binary, ""


def run_case(binary: Path, case: TestCase, timeout: int) -> tuple[bool, str]:
    try:
        result = subprocess.run(
            [str(binary)], input=case.stdin, capture_output=True, text=True, timeout=timeout
        )
    except subprocess.TimeoutExpired:
        return False, f"TIMEOUT after {timeout}s"
    if result.returncode != 0:
        return False, f"RUNTIME ERROR (exit {result.returncode})\n{result.stderr.strip()}"
    actual, expected = normalize(result.stdout), normalize(case.expected)
    if actual != expected:
        return False, f"WRONG ANSWER\n  expected: {expected}\n  actual:   {actual}"
    return True, ""


def test_problem(problem: Path, compiler: str, sanitize: bool, binary: Path | None, verbose: bool) -> bool:
    try:
        name = str(problem.relative_to(REPO_ROOT))
    except ValueError:  # problem lives outside the repository (used by tests/)
        name = str(problem)
    tests_file = problem / "test_cases.md"
    try:
        cases = parse_test_cases(tests_file)
    except (OSError, ValueError) as error:
        print(f"[FAIL] {name}: cannot read tests: {error}")
        return False
    if len(cases) < MIN_TESTS:
        print(f"[FAIL] {name}: only {len(cases)} test cases, need at least {MIN_TESTS}")
        return False

    with tempfile.TemporaryDirectory() as tmp:
        if binary is None:
            binary, error = compile_solution(problem, compiler, sanitize, Path(tmp))
            if binary is None:
                print(f"[FAIL] {name}: COMPILATION ERROR\n{error}")
                return False
        _, timeout = read_source_options(problem / "solution.cpp")
        failures = 0
        for case in cases:
            passed, message = run_case(binary, case, timeout)
            if not passed:
                failures += 1
                print(f"[FAIL] {name} test {case.number} ({case.category}: {case.title}): {message}")
            elif verbose:
                print(f"  ok   test {case.number} ({case.category}: {case.title})")
    if failures == 0:
        print(f"[PASS] {name}: {len(cases)}/{len(cases)} tests")
        return True
    print(f"[FAIL] {name}: {failures}/{len(cases)} tests failed")
    return False


def find_problems(root: Path) -> list[Path]:
    return sorted(p.parent for p in root.glob("[0-9][0-9]-*/*/solution.cpp"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--problem", type=Path, help="one problem directory")
    target.add_argument("--module", type=Path, help="one module directory, e.g. 00-cpp-foundations")
    target.add_argument("--all", action="store_true", help="every problem in the repository")
    parser.add_argument("--compiler", default="g++", help="g++ (default) or clang++")
    parser.add_argument("--sanitize", action="store_true", help="build with ASan and UBSan")
    parser.add_argument("--binary", type=Path, help="use a prebuilt binary (CMake/CTest path)")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    if args.problem:
        problems = [args.problem.resolve()]
    elif args.module:
        problems = sorted(p.parent for p in args.module.resolve().glob("*/solution.cpp"))
    else:
        problems = find_problems(REPO_ROOT)

    if not problems:
        print("No problems found.")
        return 1
    if args.binary and len(problems) != 1:
        print("--binary works with --problem only.")
        return 2

    results = [test_problem(p, args.compiler, args.sanitize, args.binary, args.verbose) for p in problems]
    passed = sum(results)
    print(f"\nSummary: {passed}/{len(results)} problems passed "
          f"(compiler={args.compiler}, sanitize={args.sanitize})")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
