# 06. Fibonacci Sequence

## Difficulty

Beginner (Level 3: analyze complexity).

## Main topic

Loops, recursion, why repeated work is slow (the first step toward dynamic programming).

## Prerequisites

- [05. Factorial](../05-factorial/README.md)

## Learning objectives

1. Compute `F(n)` with a loop that keeps two variables.
2. Explain why the naive recursive version is very slow.
3. Count how many times the naive version computes `F(2)`.
4. Identify the overflow limit `F(92)`.

## Estimated learning time

45 to 60 minutes.

## Related problems

- Previous: [05. Factorial](../05-factorial/README.md)
- Next: [07. Prime Number Checker](../07-prime-number-checker/README.md)
- Same idea reappears as memoization in Level 08 (Climbing Stairs).

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | Write the first 10 terms by hand |
| 2. Implement | Recursive version straight from the definition |
| 3. Analyze | Measure the recursive version at `n = 40` |
| 4. Improve | Keep only two variables |
| 5. Edge cases | `n = 0`, `1`, `92`, `93` |
| 6. Variation | Print the first `n` terms; compute modulo 10^9+7 |
| 7. Apply | Count ways to climb `n` stairs |
