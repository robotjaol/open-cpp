# Algorithm Complexity

Complexity describes how the work of an algorithm grows with the size of its input. It lets us compare algorithms without running them.

## Big-O in one paragraph

`f(n) = O(g(n))` means: for large enough `n`, `f(n)` is at most a constant multiple of `g(n)`. We drop constants and lower-order terms, so `5n + 8` and `n` are both `O(n)`. Big-O says how work **grows**, not how many seconds it takes.

## Common classes

| Class | Name | Example in this repository |
|---|---|---|
| O(1) | constant | Sum of Two Numbers |
| O(log n) | logarithmic | Euclid's algorithm (GCD) |
| O(sqrt n) | square root | Prime check by trial division |
| O(n) | linear | Factorial loop, Fibonacci loop |
| O(n log n) | linearithmic | Merge sort (Level 03) |
| O(n^2) | quadratic | Bubble sort (Level 03) |
| O(2^n), O(phi^n) | exponential | Naive recursive Fibonacci |
| O(n!) | factorial | Brute-force permutations (Level 05) |

## How to derive a complexity (method used in every `complexity.md`)

1. Identify the input size variable (`n`, number of digits `d`, or value `n`).
2. Count how many times each loop body runs, as a function of `n`.
3. Multiply nested loops. Add sequential blocks.
4. For recursion, write a recurrence (for example `T(n) = T(n-1) + T(n-2) + 1`) and solve or bound it.
5. Keep the dominant term and drop constants.
6. Separate best, average and worst case by describing the input that triggers each.
7. Do the same for memory, including the recursion stack.

## Input size matters: value versus digits

For problems about a single number, be explicit. Trial division on `n` costs `O(sqrt n)` in the **value**, which is exponential in the number of **digits** (`sqrt n = 10^(d/2)`). Euclid's algorithm costs `O(log n)`, which is linear in the digits.

## From complexity to a time limit

A rough rule used in contests: a modern computer performs some hundreds of millions of simple operations per second. Typical input limits for a time limit of about one second:

| Largest `n` | Usually acceptable complexity |
|---|---|
| 10 | O(n!) |
| 20 | O(2^n) |
| 500 | O(n^3) |
| 5,000 | O(n^2) |
| 10^6 | O(n log n) or O(n) |
| larger | O(1) or O(log n) |

This is a heuristic, not a law. Constant factors and memory access patterns matter. The values follow the estimation table in the chapter on time complexity of Antti Laaksonen's *Competitive Programmer's Handbook* ([book.pdf](https://cses.fi/book/book.pdf)).

## Measuring instead of guessing

```bash
g++ -std=c++20 -O2 solution.cpp -o solution
time ./solution < big_input.txt
```

Measure at doubling sizes. If the time doubles it is about linear, quadruples about quadratic.
