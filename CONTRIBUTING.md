# Contributing to open-cpp

Thank you for helping. This repository is a curriculum, so quality and consistency matter more than the number of problems.

## Ground rules

1. **Original statements.** Write the problem statement yourself. If a problem is adapted from a contest or book, name the source and check its license. Do not copy statements you may not redistribute.
2. **Everything is tested.** A problem without passing tests is not merged.
3. **No fabricated results.** Expected outputs must come from reasoning, a trusted formula, or an independent reference program (for example Python), never from copying your own C++ output without checking.
4. **No placeholders.** No empty directories, no `TODO` in finished files, no "coming soon" problem folders.
5. **Cite sources.** Non-trivial technical claims need a reference. Prefer cppreference.com, isocpp.org, CP-Algorithms, the CSES handbook, university course notes, and peer-reviewed papers. Do not invent references.

## Directory and naming rules

- Module directories: `NN-kebab-case` (for example `00-cpp-foundations`).
- Problem directories: `NN-kebab-case` inside a module (for example `07-prime-number-checker`).
- Every problem directory has exactly these files:

| File | Purpose |
|---|---|
| `README.md` | Difficulty, topic, prerequisites, objectives, time, related problems, progression |
| `problem.md` | Statement, context, formats, constraints, 3+ examples, edge cases, observations |
| `approach.md` | The seven teaching sections below |
| `solution.cpp` | Working, independently compilable C++20 |
| `test_cases.md` | 5+ tests in the machine-readable format below |
| `complexity.md` | Time, space, cases, derivation, bottlenecks, optimizations |

## `approach.md` sections (in this order)

1. Intuitive Explanation
2. Real-World Analogy (it must map accurately to the mechanism)
3. Step-by-Step Reasoning
4. Algorithm Workflow
5. Visualization: at least one Mermaid diagram that shows the real execution, not a decorative flowchart
6. Dry Run: tables you can reproduce by hand
7. Alternative Approaches

## `test_cases.md` format

The runner reads this file directly, so the format is strict:

````markdown
## Test 1 | basic | Short title

**Input**
```text
2 3
```

**Expected output**
```text
5
```
````

- Heading: `## Test <number> | <category> | <title>`.
- Categories: `basic`, `normal`, `boundary`, `edge`, `invalid`.
- Exactly two `text` fenced blocks per test: input, then expected output.
- Trailing spaces and trailing blank lines in the output are ignored. Nothing else is.
- At least five tests, covering boundary and edge cases.

## `solution.cpp` rules

- Standard C++20, no compiler extensions. A different standard is declared in the first 8 lines: `// open-cpp: std=c++23`. A longer time limit: `// open-cpp: timeout=10` (seconds, default 5).
- Must compile with `-Wall -Wextra -pedantic -Werror` on GCC and Clang.
- Read standard input, write standard output.
- Clear names, comments only for non-obvious logic, no pseudocode.
- Where several approaches teach something, include them as separate functions. Use the optimal one in `main`, and verify the others under the cross-check guard:

```cpp
#ifdef OPEN_CPP_CROSSCHECK
    assert(result == slowButObviousVersion(input));
#endif
```

Mark helper functions used only by the guard with `[[maybe_unused]]`. The test runner and CMake define `OPEN_CPP_CROSSCHECK` automatically.

## Checklist before opening a pull request

```bash
python3 scripts/validate_structure.py                    # structure and links
python3 scripts/run_tests.py --module 00-cpp-foundations # your module
python3 scripts/run_tests.py --all --sanitize            # ASan and UBSan
python3 scripts/run_tests.py --all --compiler clang++    # second compiler
python3 tests/test_runner.py                             # if you changed scripts/
```

Also:

- [ ] Dry run values were recomputed by hand or with a script.
- [ ] Every number in `complexity.md` was derived, not asserted.
- [ ] The module `README.md` and the root curriculum table are updated.
- [ ] Status in `QUALITY_ASSURANCE.md` reflects what you actually ran.

## Reporting a mistake

A wrong explanation is as serious as a wrong program. Open an issue with the file, the sentence, and why it is wrong.
