# Approach: Factorial

## 1. Intuitive Explanation

`n!` means "multiply all whole numbers from 1 up to n". Start with 1 and multiply by 2, then 3, and so on until n.

## 2. Real-World Analogy

Russian nesting dolls (for the recursive view). To know the total size of the set `n`, you open doll `n` and find that it holds the set `n-1`. You keep opening until you reach the smallest doll (the base case), then close them again while multiplying on the way back.

The loop version is a cashier scanning items: keep a running total and multiply it by the next number each time.

## 3. Step-by-Step Reasoning

1. Define the result for the simplest case: `0! = 1`.
2. Relate a case to a smaller one: `n! = n * (n-1)!`.
3. Loop version: start `result = 1`. For each `factor` from 2 to `n`, do `result *= factor`. For `n = 0` or `1` the loop body never runs, so the answer stays 1, which is correct.
4. Recursive version: if `n <= 1`, return 1 (base case). Otherwise return `n * factorial(n - 1)`.
5. Both need to stop before overflow. The values `20!` and `21!` straddle the 64-bit limit, so the program accepts only `0..20`.
6. The program checks the range before it calls the function, so the functions can assume valid input.

## 4. Algorithm Workflow

1. Read `n`. If invalid or out of range, print `Invalid input`.
2. `result = 1`.
3. For `factor` = 2 to `n`: `result = result * factor`.
4. Print `result`.

## 5. Visualization

Loop version:

```mermaid
flowchart TD
    A([Start]) --> B["Read n"]
    B --> C{"0 <= n <= 20 ?"}
    C -- No --> X["Print Invalid input"]
    C -- Yes --> D["result = 1, factor = 2"]
    D --> E{"factor <= n ?"}
    E -- Yes --> F["result = result * factor"]
    F --> G["factor = factor + 1"]
    G --> E
    E -- No --> H["Print result"]
```

Recursive call stack for `factorial(4)`:

```mermaid
sequenceDiagram
    participant M as main
    participant F4 as factorial(4)
    participant F3 as factorial(3)
    participant F2 as factorial(2)
    participant F1 as factorial(1)
    M->>F4: call
    F4->>F3: call 3
    F3->>F2: call 2
    F2->>F1: call 1
    F1-->>F2: return 1 (base case)
    F2-->>F3: return 2 * 1 = 2
    F3-->>F4: return 3 * 2 = 6
    F4-->>M: return 4 * 6 = 24
```

## 6. Dry Run

Input `5`, loop version:

| Iteration | `factor` | `result` before | `result` after |
|---|---|---|---|
| init | | | 1 |
| 1 | 2 | 1 | 2 |
| 2 | 3 | 2 | 6 |
| 3 | 4 | 6 | 24 |
| 4 | 5 | 24 | 120 |
| end | 6 > 5, stop | | 120 |

Output: `120`.

## 7. Alternative Approaches

| Approach | Idea | Verdict |
|---|---|---|
| Loop | Running product | Chosen. No stack use, easy to follow |
| Recursion | `n * (n-1)!` | Clear mathematically. Uses one stack frame per level. Fine for `n <= 20` |
| Lookup table | Precompute 21 values | Fastest for repeated queries. Useful when many `n` are asked |
| `std::tgamma(n + 1)` | Floating-point gamma function | Loses exact digits above `2^53`. Not suitable here |
| Big integer | Arbitrary-length digits | Needed beyond `20!`. Left as an extension exercise |
