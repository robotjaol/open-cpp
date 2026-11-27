# 07. Prime Number Checker

## Difficulty

Beginner to Easy (Level 4: improve the algorithm).

## Main topic

Loops, divisibility, reducing the search space with a mathematical argument (`sqrt(n)`).

## Prerequisites

- [06. Fibonacci Sequence](../06-fibonacci-sequence/README.md)

## Learning objectives

1. Test divisibility with `%`.
2. Prove why checking divisors up to `sqrt(n)` is enough.
3. Avoid `sqrt()` and floating point by testing `d * d <= n`.
4. Compare O(n), O(sqrt n) and the `6k +/- 1` variant.

## Estimated learning time

60 minutes.

## Related problems

- Previous: [06. Fibonacci Sequence](../06-fibonacci-sequence/README.md)
- Next: [08. Reverse an Integer](../08-reverse-an-integer/README.md)
- Level 10 returns with the Sieve of Eratosthenes and number-theoretic algorithms.

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | List primes below 30 by hand |
| 2. Implement | Try every divisor from 2 to n - 1 |
| 3. Analyze | Estimate the time for `n = 10^12` |
| 4. Improve | Stop at `sqrt(n)` |
| 5. Edge cases | 0, 1, 2, perfect squares of primes |
| 6. Variation | Count primes below `n` |
| 7. Apply | Factorize a number into primes |
