# 01. Hello World

## Difficulty

Beginner (Level 1: understand the concept).

## Main topic

Program structure, compilation, standard input and output.

## Prerequisites

- A working C++ compiler (`g++` or `clang++`). See [docs/cpp-fundamentals.md](../../docs/cpp-fundamentals.md#compiling-and-running).
- No programming knowledge.

## Learning objectives

After this problem you can:

1. Explain what `#include`, `main`, `std::cout` and `return 0` do.
2. Compile a `.cpp` file and run the result.
3. Read one line of text with `std::getline`.
4. Explain why `std::getline` leaves the string empty when there is no input.
5. Split a program into small functions (`trim`, `buildGreeting`).

## Estimated learning time

30 to 45 minutes, including the first compiler installation.

## Related problems

- Next: [02. Sum of Two Numbers](../02-sum-of-two-numbers/README.md) reads numbers instead of text.
- Later use of `std::getline`: Level 01 string problems.

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | Read [problem.md](problem.md) and [approach.md](approach.md) |
| 2. Implement | Write your own version before opening [solution.cpp](solution.cpp) |
| 3. Analyze | Read [complexity.md](complexity.md) |
| 4. Improve | Make the greeting handle a name that contains only tabs |
| 5. Edge cases | Check every case in [test_cases.md](test_cases.md) |
| 6. Variation | Print the greeting in three languages |
| 7. Apply | Read a name and an age, then print one sentence using both |

Run it:

```bash
g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
echo "Ada" | ./solution
```
