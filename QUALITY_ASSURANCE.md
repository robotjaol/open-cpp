# Quality Assurance

This file records what has actually been run and what has not. Update it whenever the repository changes. Do not mark an item as passed unless the command was executed.

**Last full validation:** 2026-11-27, Linux x86-64 container.
**Toolchain:** GCC 13.3.0, Clang 18.1.3, CMake 3.28.3, Ninja 1.11.1, Python 3.13, Mermaid CLI 11.4.2 (with Chromium).

## Overall status

**The repository is NOT complete.** The Definition of Done requires at least 100 problems across 12 modules. Currently 10 problems exist, all in Level 00. Levels 01 to 11 have not been started. The phases in the execution plan that are finished: Phase 1 (architecture, build system, docs, contribution standards) and Phase 2, first half (Level 00).

## Validation results

| Check | Command | Result |
|---|---|---|
| Compile and run, GCC | `python3 scripts/run_tests.py --all --compiler g++` | 10/10 problems pass |
| Compile and run, Clang | `... --compiler clang++` | 10/10 pass |
| GCC + ASan + UBSan | `... --compiler g++ --sanitize` | 10/10 pass |
| Clang + ASan + UBSan | `... --compiler clang++ --sanitize` | 10/10 pass (after installing `libclang-rt-18-dev`, which was missing in the container) |
| CMake + CTest, GCC, Release | `cmake -S . -B build -G Ninja`, build, `ctest` | 11/11 pass (10 problems + `structure_audit`) on a fresh build |
| CMake + CTest, Clang, sanitizers | `CXX=clang++ cmake ... -DOPEN_CPP_SANITIZE=ON` | Built, and the 10 problem tests passed. Not re-run after the final docs were added, so the final 11/11 figure applies to the GCC build only |
| Runner self-tests | `python3 tests/test_runner.py` | 11/11 pass: wrong answer, crash, compile error, `-Werror` warning, timeout, fewer than 5 tests, whitespace handling, sanitizer-detected UB, parser rules |
| Independent expected values | `python3 tests/verify_expected_values.py` | all assertions pass |
| Mermaid syntax | `python3 scripts/validate_mermaid.py` | 12/12 diagrams render (11 in problems, 1 in the root README). A deliberately broken diagram was rejected (exit 1), so the check can fail |
| Worst-case timing | prime check on `999999999989`, `g++ -O2` | about 6 ms wall time (one run, not a benchmark) |

Test counts per problem: 01: 8, 02: 11, 03: 9, 04: 9, 05: 9, 06: 9, 07: 10, 08: 12, 09: 13, 10: 13 (total 103, minimum required 5 each).

Final structure and link audit (`python3 scripts/validate_structure.py`, run after every file was written): 10/10 problems structurally complete, no broken relative links. External `http(s)` links are not covered by this check (see Known limitations, item 2).

## Audits

### Content audit

| Item | Status |
|---|---|
| All 12 required modules exist | **Not met.** Only Level 00 |
| Every written problem has all six mandatory files | Met for 10/10 (`scripts/validate_structure.py`) |
| Every written problem has a Mermaid diagram | Met for 10/10 |
| Every written problem has a working implementation | Met for 10/10 |
| Every written problem has at least 5 tests | Met for 10/10 |
| Every written problem has complexity analysis | Met for 10/10 |
| Level 00 topic list fully covered | **Not met.** Arrays and a dedicated pointer/memory problem are missing. `docs/cpp-fundamentals.md` explains pointers and references, but no problem exercises them |

### Technical audit

| Item | Status |
|---|---|
| Implementations compile with `-Wall -Wextra -pedantic -Werror` on GCC and Clang | Yes |
| Tests pass, including sanitizers | Yes, see table |
| Expected outputs not copied from program output | Derived by hand or from the formal definition, and re-checked with `tests/verify_expected_values.py` |
| Multiple implementations agree | Checked only on the inputs in `test_cases.md` via `OPEN_CPP_CROSSCHECK`. There is **no exhaustive or randomized stress test yet** |
| Consistent I/O conventions | Yes. Invalid input prints `Invalid input` and exits 0 |

### Educational audit

| Item | Status |
|---|---|
| Dry runs reproducible | Spot-checked by hand for each problem. Numbers in 05, 06, 07, 08, 09, 10 were recomputed. Not independently reviewed by a second person |
| Complexity derivations | Each file derives its result. Claims about Lame's theorem, the average Euclid step count and the Fibonacci call count were checked numerically (see corrections below) |
| Analogies accurate | Author-reviewed only. The odometer analogy in problem 02 states its own limit (signed overflow is undefined, not wrapping) |
| Difficulty appropriate | Not tested with real learners |

### Repository audit

| Item | Status |
|---|---|
| Naming consistent | Yes |
| No duplicate problems | Yes |
| No empty placeholder directories | Yes (`algorithms/` and `patterns/` were removed until they have content) |
| Reusable scripts | `run_tests.py`, `validate_structure.py`, `validate_mermaid.py`, `check_external_links.py` |
| CI configuration | Written (`.github/workflows/cpp-tests.yml`) but **has never been executed on GitHub** |

## Corrections found during validation

Recorded because they show what the checks caught:

1. Problem 10, `approach.md`: `LLONG_MAX / 3037000501` was written as 3037000499. Correct value 3037000498. The conclusion (overflow) was unchanged.
2. Problem 10, `complexity.md`: average Euclid step count was given as `0.584 ln n`. Correct constant is `12 ln 2 / pi^2`, about `0.843 ln n`.
3. Problem 10, `complexity.md`: worst case for inputs up to 10^18 was "about 87". From Lame's theorem and `F(88) > 10^18`, the bound is at most 86.
4. `docs/algorithm-complexity.md`: the size-versus-complexity table did not match the source it cited. It now follows the CSES handbook's table.
5. Problem 01 README used a table instead of headings, which the structure audit rejected. Fixed.
6. A link audit caught references to files not yet written.

## Known limitations

1. **Scope.** 10 of at least 100 required problems exist. Levels 01 to 11 are not started.
2. **External references are not verified.** The container's network policy blocked `cppreference.com`, `cp-algorithms.com`, `cses.fi`, `isocpp.org`, `usaco.guide` and `ocw.mit.edu` (HTTP 403 on the proxy tunnel). The linked pages are ones the author believes exist, but they were not fetched. `scripts/check_external_links.py` is intended to verify them in CI and has not been run.
3. **Claims drawn from memory.** Statements about the C++ standard and about the Lame bound come from the author's knowledge of standard references and were not re-read against the standards text in this environment. Numeric claims were checked with Python.
4. **No randomized stress tests.** Cross-checks run only on listed inputs. A property-based or random test harness is a planned addition.
5. **No memory measurement.** Only time limits (5 s default) are enforced. Level 00 uses O(1) memory so this does not matter yet, but advanced levels need it.
6. **Mermaid rendering checks syntax, not teaching quality.** Whether each diagram helps a learner is a human judgement that has not been tested with learners.
7. **Single environment.** Only Linux x86-64 was used. Windows and macOS were not tried.
8. **GitHub Actions has not run.** The workflow mirrors the local commands, but this is unconfirmed until the first push.
9. **Compiler-version range untested.** Only GCC 13.3 and Clang 18.1.

## Remaining work

| Phase | Content | State |
|---|---|---|
| 1 | Architecture, build system, root docs, contribution standards | Done |
| 2 | Levels 00 and 01 | Level 00: 10 problems done, arrays and pointer problems pending. Level 01: not started |
| 3 | Levels 02 and 03 | Not started |
| 4 | Levels 04 and 05 | Not started |
| 5 | Levels 06 and 07 | Not started |
| 6 | Levels 08 and 09 | Not started |
| 7 | Levels 10 and 11 | Not started |
| 8 | Final audits, stress tests, CI confirmation, reference verification | Not started |
