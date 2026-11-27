# 02. Sum of Two Numbers

## Difficulty

Beginner (Level 2: implement the basic solution).

## Main topic

Variables, data types, reading numbers, integer overflow.

## Prerequisites

- [01. Hello World](../01-hello-world/README.md)

## Learning objectives

1. Declare variables and choose a type that is large enough.
2. Read two numbers with `std::cin`.
3. Explain what integer overflow is and why `int` is not enough here.
4. Detect a failed read with `if (!(std::cin >> x))`.

## Estimated learning time

30 minutes.

## Related problems

- Previous: [01. Hello World](../01-hello-world/README.md)
- Next: [03. Even or Odd](../03-even-or-odd/README.md)
- Overflow returns in: Factorial, Fibonacci, Reverse an Integer, GCD and LCM.

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | Read [problem.md](problem.md) |
| 2. Implement | Add two `int` values and read the result |
| 3. Analyze | Find the smallest input pair that breaks `int` |
| 4. Improve | Switch to `long long` and justify the limit of 4 * 10^18 |
| 5. Edge cases | Run [test_cases.md](test_cases.md) |
| 6. Variation | Read `n` numbers and print their sum |
| 7. Apply | Add two numbers given as text, digit by digit |
