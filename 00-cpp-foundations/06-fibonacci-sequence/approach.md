# Approach: Fibonacci Sequence

## 1. Intuitive Explanation

Each number is the sum of the two numbers before it. Start with 0 and 1, then keep adding the last two: 0, 1, 1, 2, 3, 5, 8, 13, ...

## 2. Real-World Analogy

Remembering answers: imagine asked "what is 17 + 25?" twenty times. You would write the answer down after the first time. The naive recursion forgets every answer and recomputes it. The loop keeps just the two latest answers on a sticky note, which is all that is needed to continue.

This is the first look at the idea behind dynamic programming: do not recompute what you already know.

## 3. Step-by-Step Reasoning

1. Direct translation of the definition gives a recursive function. It is correct and short.
2. Look at the calls for `F(5)`: `F(5)` calls `F(4)` and `F(3)`. `F(4)` calls `F(3)` and `F(2)`. `F(3)` is computed twice already, and the repeats multiply down the tree.
3. Fix: go forward instead of backward. Start from `F(0)` and `F(1)` and compute each next term once.
4. Only two earlier values matter, so use two variables: `previous` and `current`.
5. After `n` steps `previous` holds `F(n)`. (Starting with `previous = F(0)` and `current = F(1)`, one step moves the pair to `(F(1), F(2))`, and so on.)
6. Stop at `n = 92` to avoid overflow.

## 4. Algorithm Workflow

1. Read `n`; reject values outside `0..92`.
2. `previous = 0`, `current = 1`.
3. Repeat `n` times: `next = previous + current`, `previous = current`, `current = next`.
4. Print `previous`.

## 5. Visualization

Call tree of the naive recursion for `F(5)`. Repeated nodes are the wasted work.

```mermaid
graph TD
    F5["F(5)"] --> F4a["F(4)"]
    F5 --> F3a["F(3)"]
    F4a --> F3b["F(3)"]
    F4a --> F2a["F(2)"]
    F3a --> F2b["F(2)"]
    F3a --> F1a["F(1)"]
    F3b --> F2c["F(2)"]
    F3b --> F1b["F(1)"]
    F2a --> F1c["F(1)"]
    F2a --> F0a["F(0)"]
    F2b --> F1d["F(1)"]
    F2b --> F0b["F(0)"]
    F2c --> F1e["F(1)"]
    F2c --> F0c["F(0)"]
```

`F(3)` appears 2 times and `F(2)` appears 3 times for just `n = 5`.

## 6. Dry Run

Input `n = 6` (expected `F(6) = 8`).

| Step | `previous` | `current` | `next = previous + current` |
|---|---|---|---|
| start | 0 | 1 | |
| 1 | 0 | 1 | 1 |
| after 1 | 1 | 1 | |
| 2 | 1 | 1 | 2 |
| after 2 | 1 | 2 | |
| 3 | 1 | 2 | 3 |
| after 3 | 2 | 3 | |
| 4 | 2 | 3 | 5 |
| after 4 | 3 | 5 | |
| 5 | 3 | 5 | 8 |
| after 5 | 5 | 8 | |
| 6 | 5 | 8 | 13 |
| after 6 | 8 | 13 | |

After 6 steps `previous = 8 = F(6)`. Output: `8`.

## 7. Alternative Approaches

| Approach | Time | Space | Verdict |
|---|---|---|---|
| Naive recursion | about O(1.618^n) | O(n) stack | Only for teaching and cross-checks |
| Memoized recursion | O(n) | O(n) | Same speed as the loop, more memory |
| Iterative, two variables | O(n) | O(1) | Chosen |
| Matrix exponentiation / fast doubling | O(log n) | O(1) | Valuable when `n` is huge (with modular arithmetic). Overkill for `n <= 92` |
| Binet's closed formula | O(1) | O(1) | Uses floating point. Loses exactness for `n` above roughly 70 |
