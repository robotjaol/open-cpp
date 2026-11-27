# Problem: Prime Number Checker

## Problem Statement

A prime number is an integer greater than 1 that has no positive divisors other than 1 and itself. Read `n` and print `Prime` or `Not prime`. If `n` is not an integer in the range `0..10^12`, print `Invalid input`.

This is an original problem statement. The definition of a prime is standard mathematics.

## Real-World Context

Public-key cryptography (for example RSA) depends on large primes. Hash tables often pick a prime table size to spread keys evenly.

## Input Format

One integer `n`.

## Output Format

`Prime`, `Not prime` or `Invalid input`.

## Constraints

- `0 <= n <= 10^12`.
- Time limit: 5 seconds (enough for about `10^6` divisions with a wide margin).

## Examples

### Example 1

Input:

```text
97
```

Output:

```text
Prime
```

### Example 2

Input:

```text
49
```

Output:

```text
Not prime
```

### Example 3

Input:

```text
1
```

Output:

```text
Not prime
```

## Edge Cases

| Case | Why it matters |
|---|---|
| 0 and 1 | Not prime by definition |
| 2 | The only even prime |
| Square of a prime (4, 9, 49) | The divisor equals `sqrt(n)`, so the loop must use `<=` |
| Largest prime in range (999999999989) | Forces the full `10^6` iterations |
| `n = 10^12` | Boundary of the range, composite |

## Important Observations

1. If `n = a * b` and both `a, b > sqrt(n)`, then `a * b > n`, a contradiction. So every composite `n` has a divisor `a <= sqrt(n)`.
2. For `n = 10^12` the O(n) loop would need `10^12` steps (hours). The O(sqrt n) loop needs `10^6`.
3. `d * d` with `d <= 10^6` is at most `10^12`, which fits in `long long`. For larger `n` this product could overflow, so the range limit matters.
