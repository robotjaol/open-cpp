# Complexity: Fibonacci Sequence

## Time Complexity

- Iterative solution: **O(n)**.
- Naive recursive solution: **O(phi^n)** where `phi = (1 + sqrt(5)) / 2` is about 1.618. This is exponential.

## Space Complexity

- Iterative: **O(1)**.
- Naive recursive: **O(n)**, the depth of the call stack.

## Best, Average and Worst Case

| Case | `n` | Iterative steps |
|---|---|---|
| Best | 0 | 0 |
| Average | about 46 | about 46 |
| Worst | 92 | 92 |

The naive version is exponential in every case except `n <= 1`.

## Why the Complexity Has This Value

Iterative: the loop runs exactly `n` times and does one addition per round. That is `n` steps, so O(n).

Naive recursive: let `C(n)` be the number of calls. Then `C(0) = C(1) = 1` and `C(n) = C(n-1) + C(n-2) + 1`. This recurrence has the same shape as the Fibonacci numbers, so `C(n)` grows like `F(n)`, which is about `phi^n / sqrt(5)`. For `n = 40` that is about 331 million calls (`C(40) = 2F(41) - 1 = 331160281`).

Depth: the recursion goes at most `n` levels deep (always following `F(n-1)`), so the stack holds `n` frames, O(n).

## Bottlenecks

For the naive version, the repeated subproblems are the bottleneck. For the iterative version nothing stands out.

## Possible Optimizations

- Memoization or the iterative loop fix the repeated work: O(n).
- Fast doubling computes `F(n)` in O(log n) multiplications. This is how large `n` modulo a prime is handled in competitive programming (see Level 10).
