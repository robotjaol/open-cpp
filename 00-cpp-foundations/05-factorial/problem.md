# Problem: Factorial

## Problem Statement

Read an integer `n` and print `n!`, the product `1 * 2 * ... * n`, where `0! = 1`. If `n` is not in the range `0..20`, or is not an integer, print `Invalid input`.

This is an original problem written for this repository.

## Real-World Context

`n!` counts the ways to arrange `n` different things in a row. Six people can queue in `6! = 720` orders. Scheduling, password counting and probability all use it.

## Input Format

One integer `n`.

## Output Format

`n!` as a single integer, or `Invalid input`.

## Constraints

- `0 <= n <= 20`. Larger values are rejected because `21!` does not fit in 64 bits.

## Examples

### Example 1

Input:

```text
5
```

Output:

```text
120
```

### Example 2

Input:

```text
0
```

Output:

```text
1
```

### Example 3

Input:

```text
20
```

Output:

```text
2432902008176640000
```

## Edge Cases

| Case | Why it matters |
|---|---|
| `n = 0` | The empty product is 1, not 0 |
| `n = 1` | Loop must not run or must multiply by 1 |
| `n = 12` | Largest value that fits in 32-bit `int` (479001600) |
| `n = 20` | Largest value that fits in 64 bits |
| `n = 21` | Overflow, so rejected |
| `n < 0` | Not defined |

## Important Observations

1. `20! = 2432902008176640000` is about `2.43 * 10^18`. The signed 64-bit maximum is `9.22 * 10^18`. `21! = 51090942171709440000` is about `5.1 * 10^19`, which is larger even than the unsigned 64-bit maximum (`1.84 * 10^19`).
2. Factorial grows faster than any exponential. This is why the range must be limited.
3. `0! = 1` keeps the rule `n! = n * (n-1)!` true for `n = 1`.
