# Complexity: Factorial

## Time Complexity

**O(n)** multiplications (exactly `max(n - 1, 0)`).

## Space Complexity

- Loop version: **O(1)**.
- Recursive version: **O(n)** because every pending call keeps a stack frame.

## Best, Average and Worst Case

| Case | `n` | Multiplications |
|---|---|---|
| Best | 0 or 1 | 0 |
| Average | around 10 | about 9 |
| Worst | 20 | 19 |

Because `n` is limited to 20, the work is at most 19 multiplications. In general analysis, with `n` unbounded and ignoring the cost of multiplying large numbers, it is O(n).

## Why the Complexity Has This Value

- The loop body runs once for each `factor` from 2 to `n`: that is `n - 1` iterations.
- Each iteration does one multiplication, which costs O(1) for 64-bit values.
- Total `n - 1`, which is O(n).
- Recursion makes `n` calls in a chain (`n, n-1, ..., 1`). All of them are alive at the same time at the deepest point, so the stack holds `n` frames.

## Bottlenecks

For large `n` (with a big-integer type) the multiplications themselves become expensive, because each product has many digits. For this problem the bottleneck is nothing: there are at most 19 operations.

## Possible Optimizations

- A precomputed table of 21 values gives O(1) per query after O(21) setup.
- Tail-recursive form or the loop removes the stack growth.
