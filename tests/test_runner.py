#!/usr/bin/env python3
"""Tests for scripts/run_tests.py itself.

A test runner that cannot fail proves nothing. These tests build small
throwaway problems, some correct and some deliberately broken, and check that
the runner reports each failure type correctly.

Run:  python3 tests/test_runner.py
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import run_tests  # noqa: E402

CORRECT = r"""
#include <iostream>
int main() { int a = 0, b = 0; std::cin >> a >> b; std::cout << a + b << '\n'; }
"""

CASES = "".join(
    f"## Test {i} | basic | case {i}\n\n**Input**\n```text\n{i} {i}\n```\n\n"
    f"**Expected output**\n```text\n{2 * i}\n```\n\n"
    for i in range(1, 6)
)


def make_problem(root: Path, source: str, cases: str = CASES) -> Path:
    problem = root / "p"
    problem.mkdir()
    (problem / "solution.cpp").write_text(source, encoding="utf-8")
    (problem / "test_cases.md").write_text(cases, encoding="utf-8")
    return problem


class RunnerBehaviour(unittest.TestCase):
    def check(self, source: str, cases: str = CASES) -> bool:
        with tempfile.TemporaryDirectory() as tmp:
            problem = make_problem(Path(tmp), source, cases)
            return run_tests.test_problem(problem, "g++", False, None, False)

    def test_correct_solution_passes(self):
        self.assertTrue(self.check(CORRECT))

    def test_wrong_answer_is_detected(self):
        self.assertFalse(self.check(CORRECT.replace("a + b", "a + b + 1")))

    def test_runtime_error_is_detected(self):
        crashing = CORRECT.replace("std::cin", "std::abort(); std::cin").replace(
            "#include <iostream>", "#include <iostream>\n#include <cstdlib>")
        self.assertFalse(self.check(crashing))

    def test_compile_error_is_detected(self):
        self.assertFalse(self.check(CORRECT.replace("<< '\\n';", "<< '\\n'")))

    def test_warning_is_an_error(self):
        # An unused variable must fail the build because of -Werror.
        self.assertFalse(self.check(CORRECT.replace("int main() {", "int main() { int unused;")))

    def test_timeout_is_detected(self):
        slow = "// open-cpp: timeout=1\n" + CORRECT.replace("std::cin", "for (;;) {} std::cin")
        self.assertFalse(self.check(slow))

    def test_fewer_than_five_cases_is_rejected(self):
        few = CASES.split("## Test 5")[0]
        self.assertFalse(self.check(CORRECT, few))

    def test_trailing_whitespace_is_ignored(self):
        padded = CORRECT.replace("<< '\\n';", "<< \"  \\n\\n\\n\";")
        self.assertTrue(self.check(padded))

    def test_sanitizers_catch_undefined_behavior(self):
        overflow = CORRECT.replace(
            "std::cout << a + b",
            "int big = 2147483647; std::cout << a + b + (big + a)")
        with tempfile.TemporaryDirectory() as tmp:
            problem = make_problem(Path(tmp), overflow, CASES)
            self.assertFalse(run_tests.test_problem(problem, "g++", True, None, False))


class ParserBehaviour(unittest.TestCase):
    def test_unknown_category_is_rejected(self):
        bad = "## Test 1 | tricky | x\n```text\n1\n```\n```text\n1\n```\n"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test_cases.md"
            path.write_text(bad, encoding="utf-8")
            with self.assertRaises(ValueError):
                run_tests.parse_test_cases(path)

    def test_empty_input_block_is_allowed(self):
        text = "## Test 1 | basic | empty\n```text\n```\n```text\nok\n```\n"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test_cases.md"
            path.write_text(text, encoding="utf-8")
            cases = run_tests.parse_test_cases(path)
            self.assertEqual(cases[0].stdin, "")
            self.assertEqual(cases[0].expected, "ok\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)
