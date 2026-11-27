# Problem: Fibonacci Sequence

## Problem Statement

The Fibonacci numbers are defined by `F(0) = 0`, `F(1) = 1` and `F(n) = F(n-1) + F(n-2)` for `n >= 2`. Read `n` and print `F(n)`. If `n` is not an integer in `0..92`, print `Invalid input`.

The Fibonacci sequence is a standard mathematical definition (public knowledge). The task statement here is original.

## Real-World Context

The sequence appears in the growth of idealized rabbit populations, in the analysis of the Euclidean algorithm, and in many data structures. It is also the standard first example of why repeating work is costly.

## Input Format

One integer `n`.

## Output Format

`F(n)` as one integer, or `Invalid input`.

## Constraints

- `0 <= n <= 92`. `F(92) = 7540113804746346429` is the last term that fits in a signed 64-bit integer.

## Examples

### Example 1

Input:

```text
10
```

Output:

```text
55
```

### Example 2

Input:

```text
0
```

Output:

```text
0
```

### Example 3

Input:

```text
50
```

Output:

```text
12586269025
```

## Edge Cases

| Case | Why it matters |
|---|---|
| `n = 0` and `n = 1` | The two base cases |
| `n = 2` | First term that uses the recurrence |
| `n = 92` | Largest term in range |
| `n = 93` | Overflows 64 bits |
| `n < 0` | Not defined |

## Important Observations

1. The naive recursion computes `F(n-2)` inside the call for `F(n-1)` and again directly. The number of calls itself follows a Fibonacci-like recurrence, so it grows as about `1.618^n`.
2. At each step only the previous two values are needed. Keeping the whole table is unnecessary.
3. `F(n)` grows by a factor of about 1.618 per step, so the limit of 64 bits is reached at `n = 92`.
