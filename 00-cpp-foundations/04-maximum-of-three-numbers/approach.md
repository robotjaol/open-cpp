# Approach: Maximum of Three Numbers

## 1. Intuitive Explanation

Look at the numbers one at a time. Remember the largest one you have seen so far. When a new number is bigger than your memory, replace the memory.

## 2. Real-World Analogy

A high-jump contest. The judge writes the highest jump so far on a board. Each new jumper either beats the board (the judge rewrites it) or does not (the board stays). After the last jumper, the board shows the winning height.

## 3. Step-by-Step Reasoning

1. With a single number, that number is the maximum. So start `best = first`.
2. Compare `second` with `best`. If `second` is larger, update.
3. Compare `third` with `best`. If `third` is larger, update.
4. After seeing all numbers, `best` is the maximum. Each step keeps this true: "`best` is the largest of the numbers seen so far". This statement is a loop invariant, and it is why the method is correct.
5. A tie never needs special handling: if `second == best` we do not update, and the value is the same anyway.

## 4. Algorithm Workflow

1. Read `a`, `b`, `c`.
2. `best = a`.
3. If `b > best`, `best = b`.
4. If `c > best`, `best = c`.
5. Print `best`.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["Read a, b, c"]
    B --> C["best = a"]
    C --> D{"b > best ?"}
    D -- Yes --> E["best = b"]
    D -- No --> F{"c > best ?"}
    E --> F
    F -- Yes --> G["best = c"]
    F -- No --> H["Print best"]
    G --> H
```

## 6. Dry Run

Input: `2 9 4`

| Step | Check | `best` after |
|---|---|---|
| start | `best = a` | 2 |
| 1 | `9 > 2`? yes | 9 |
| 2 | `4 > 9`? no | 9 |
| end | print | `9` |

Input: `-1 -2 -3`

| Step | Check | `best` after |
|---|---|---|
| start | `best = a` | -1 |
| 1 | `-2 > -1`? no | -1 |
| 2 | `-3 > -1`? no | -1 |
| end | print | `-1` |

## 7. Alternative Approaches

| Approach | Idea | Verdict |
|---|---|---|
| Nested `if` with all pairs | Test `a >= b && a >= c`, and so on | Works for three values but grows with the square of the count. Hard to extend |
| `std::max({a, b, c})` | Library call | Clean and correct. Used as the cross-check in the code |
| Sort the three values | Take the last | Correct but does more work than needed (sorting is O(n log n)) |
| Subtraction trick | `a - b > 0` | Can overflow. Do not use |
