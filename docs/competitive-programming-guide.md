# Competitive Programming Guide

## What a contest problem gives you

A statement, an input format, an output format, constraints, a time limit and a memory limit. Your program reads standard input and must print exactly the expected output.

## Read the constraints first

The constraints tell you which algorithm is expected. See the table in [algorithm-complexity.md](algorithm-complexity.md). If `n <= 10^5`, an `O(n^2)` solution is too slow.

## Template

```cpp
#include <iostream>

int main() {
    std::ios::sync_with_stdio(false);  // do not mix with C stdio after this
    std::cin.tie(nullptr);             // do not flush cout before every cin

    // read input, solve, print output
    return 0;
}
```

The two lines at the top matter when you read hundreds of thousands of numbers. Level 00 problems read a handful of values, so the lessons leave them out.

## Habits that save points

1. Use `long long` whenever a value or a sum can pass `2 * 10^9`.
2. Test the smallest and largest allowed inputs.
3. Print only what the output format asks. An extra space or a debug line is a wrong answer.
4. Write a slow, obviously correct solution and compare it with the fast one on random small inputs (a "stress test"). The `OPEN_CPP_CROSSCHECK` build in this repository does a simple version of this.
5. Prefer integers to floating point when the answer is an integer.

## Common failure verdicts

| Verdict | Usual cause |
|---|---|
| Wrong Answer | Logic error, overflow, edge case |
| Time Limit Exceeded | Complexity too high, slow input |
| Runtime Error | Out-of-range index, division by zero, stack overflow from deep recursion |
| Memory Limit Exceeded | Array too big, copies instead of references |

## Where to practice and read more

- [CSES Problem Set](https://cses.fi/problemset/) and its [handbook](https://cses.fi/book/book.pdf)
- [CP-Algorithms](https://cp-algorithms.com/)
- [USACO Guide](https://usaco.guide/)
