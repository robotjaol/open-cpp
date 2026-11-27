# open-cpp

An open, structured curriculum for learning C++, algorithms and competitive programming from zero to advanced. Every problem has a written explanation, a diagram of how the algorithm runs, a complexity derivation, a working C++20 solution and automated tests.

> **Status: early.** Level 00 (10 problems) is written and validated. Levels 01 to 11 are planned and not yet written. See [Curriculum progress](#curriculum-progress) and [QUALITY_ASSURANCE.md](QUALITY_ASSURANCE.md) for exactly what has been verified.

## What is C++?

C++ is a compiled, statically typed, general-purpose programming language standardized by ISO. It gives direct control over memory and performance while offering high-level abstractions such as templates and the standard library. Reference: [cppreference.com](https://en.cppreference.com/), [isocpp.org](https://isocpp.org/).

## Why learn C++?

- It is the most widely used language in competitive programming, so contest material, editorials and libraries assume it.
- You see how programs really use memory and time, which makes complexity analysis concrete.
- It is used where performance matters: game engines, databases, browsers, embedded and trading systems.

## Repository objectives

1. Teach the concept before the code: intuition, analogy, then technical detail.
2. Show how each algorithm runs internally, with diagrams and hand-traced examples.
3. Derive every complexity claim instead of asserting it.
4. Compare alternative approaches and say why one is chosen.
5. Test every solution on normal, boundary, edge and invalid inputs, automatically.
6. Never claim more than has been run. Validation status lives in [QUALITY_ASSURANCE.md](QUALITY_ASSURANCE.md).

## Curriculum roadmap

```mermaid
flowchart TD
    L00["00 C++ Foundations"] --> L01["01 Basic Problem Solving"]
    L01 --> L02["02 Arrays, Strings, Matrix"]
    L02 --> L03["03 Searching and Sorting"]
    L03 --> L04["04 Data Structures"]
    L04 --> L05["05 Recursion and Backtracking"]
    L05 --> L06["06 Trees and BSTs"]
    L06 --> L07["07 Graph Theory"]
    L05 --> L08["08 Dynamic Programming"]
    L07 --> L10["10 Advanced Competitive Programming"]
    L08 --> L09["09 Greedy Algorithms"]
    L09 --> L10
    L08 --> L10
    L04 --> L11["11 Advanced C++ Engineering"]
    L10 --> L11
    classDef done fill:#d4edda,stroke:#28a745,color:#000
    classDef planned fill:#f8f9fa,stroke:#adb5bd,color:#000
    class L00 done
    class L01,L02,L03,L04,L05,L06,L07,L08,L09,L10,L11 planned
```

Green is written and validated. Grey is planned. The order is a recommendation. Dependencies are listed per problem in its `README.md`.

## Difficulty progression

| Band | Levels | What you can do afterwards |
|---|---|---|
| Beginner | 00, 01 | Write and test small programs, reason about overflow |
| Easy to intermediate | 02, 03 | Solve array, string and searching tasks in `O(n)` or `O(n log n)` |
| Intermediate | 04, 05 | Choose a data structure, write recursion and backtracking |
| Advanced | 06, 07, 08, 09 | Trees, graphs, dynamic programming and greedy proofs |
| Expert | 10, 11 | Contest-level techniques and production-grade C++ |

## Curriculum progress

| Module | Topic | Difficulty | Planned problems | Written | Prerequisites | Status |
|---|---|---|---|---|---|---|
| [00](00-cpp-foundations/README.md) | C++ Foundations | Beginner | 10 | 10 | none | Written and validated. Arrays and pointer/memory problems still to add |
| 01 | Basic Problem Solving | Beginner to Easy | 10 | 0 | 00 | Planned |
| 02 | Arrays, Strings and Matrix | Easy to Intermediate | 10 | 0 | 01 | Planned |
| 03 | Searching and Sorting | Easy to Intermediate | 8 | 0 | 02 | Planned |
| 04 | Data Structures | Intermediate | 10 | 0 | 02, 03 | Planned |
| 05 | Recursion and Backtracking | Intermediate to Advanced | 9 | 0 | 04 | Planned |
| 06 | Trees and BSTs | Intermediate to Advanced | 9 | 0 | 05 | Planned |
| 07 | Graph Theory | Advanced | 10 | 0 | 04, 06 | Planned |
| 08 | Dynamic Programming | Advanced | 10 | 0 | 05 | Planned |
| 09 | Greedy Algorithms | Intermediate to Advanced | 8 | 0 | 03, 08 | Planned |
| 10 | Advanced Competitive Programming | Advanced to Expert | 10 | 0 | 06 to 09 | Planned |
| 11 | Advanced C++ Programming and Engineering | Advanced | 10 or more (to be set) | 0 | 04 | Planned |
| | **Total** | | **104 plus Level 11** | **10** | | **About 10% of the 100-problem goal** |

## Topic directory

| Area | Where |
|---|---|
| Written problems | [00-cpp-foundations](00-cpp-foundations/README.md) |
| Concepts and theory | [docs/](docs/): [learning roadmap](docs/learning-roadmap.md), [C++ fundamentals](docs/cpp-fundamentals.md), [algorithm complexity](docs/algorithm-complexity.md), [competitive programming guide](docs/competitive-programming-guide.md), [debugging guide](docs/debugging-guide.md), [problem-solving guide](docs/problem-solving-guide.md), [glossary](docs/glossary.md) |
| Tooling | [scripts/](scripts/), [tests/](tests/), [CMakeLists.txt](CMakeLists.txt), [CI workflow](.github/workflows/cpp-tests.yml) |
| Reusable algorithm library, pattern guides | Planned. Created together with the levels that need them |

## How to use this repository

1. Read [docs/learning-roadmap.md](docs/learning-roadmap.md) and [docs/problem-solving-guide.md](docs/problem-solving-guide.md).
2. Open a problem's `problem.md` and try to solve it **before** reading `approach.md`.
3. Read `approach.md` in order and stop at the first section that unblocks you.
4. Compare with `solution.cpp`, then read `complexity.md`.
5. Run the tests in `test_cases.md`, then invent two more edge cases of your own.

## Compilation instructions

Requirements: a C++20 compiler and Python 3 for the scripts. CMake 3.20 or newer is optional. Tested with GCC 13.3, Clang 18.1, Python 3.13 and CMake 3.28. Older compilers with C++20 support are expected to work but have not been tested.

```bash
cd 00-cpp-foundations/07-prime-number-checker
g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
echo 97 | ./solution
```

With sanitizers:

```bash
g++ -std=c++20 -fsanitize=address,undefined -g solution.cpp -o solution
```

## Testing instructions

Test cases live only in each problem's `test_cases.md`. The runner compiles with `-Wall -Wextra -pedantic -Werror`, runs every case, and reports compile errors, runtime errors, timeouts and wrong answers.

```bash
python3 scripts/run_tests.py --problem 00-cpp-foundations/07-prime-number-checker -v
python3 scripts/run_tests.py --module 00-cpp-foundations
python3 scripts/run_tests.py --all                          # GCC
python3 scripts/run_tests.py --all --compiler clang++       # Clang
python3 scripts/run_tests.py --all --sanitize               # ASan and UBSan
python3 scripts/validate_structure.py                       # docs structure and links
python3 tests/test_runner.py                                # tests for the runner
python3 tests/verify_expected_values.py                     # independent value checks
```

With CMake and CTest:

```bash
cmake -S . -B build && cmake --build build -j
ctest --test-dir build --output-on-failure
cmake -S . -B build-san -DOPEN_CPP_SANITIZE=ON   # sanitizer build
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: original statements, the full six-file structure per problem, at least five tests, derived complexity, and honest validation status.

## References

- cppreference: https://en.cppreference.com/
- ISO C++: https://isocpp.org/
- CP-Algorithms: https://cp-algorithms.com/
- Laaksonen, *Competitive Programmer's Handbook* (CSES): https://cses.fi/book/book.pdf
- USACO Guide: https://usaco.guide/
- MIT OpenCourseWare: https://ocw.mit.edu/

Each problem and document cites the specific pages it relies on.

## License

[MIT](LICENSE). Problem statements are original unless a problem names its source and license.
