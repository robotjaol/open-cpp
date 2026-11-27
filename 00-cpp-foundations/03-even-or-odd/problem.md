# Problem: Even or Odd

## Problem Statement

Read one integer. Print `Even` if it is divisible by 2, otherwise print `Odd`. If the input is not an integer, print `Invalid input`.

This is an original problem written for this repository.

## Real-World Context

Parity decides many practical things: which side of a street a house number is on, whether a checkerboard square is dark or light, and how work is split between two workers.

## Input Format

One integer.

## Output Format

`Even`, `Odd` or `Invalid input`.

## Constraints

- The integer fits in a signed 64-bit integer: `-9223372036854775808 <= n <= 9223372036854775807`.

## Examples

### Example 1

Input:

```text
7
```

Output:

```text
Odd
```

### Example 2

Input:

```text
0
```

Output:

```text
Even
```

### Example 3

Input:

```text
-1
```

Output:

```text
Odd
```

## Edge Cases

| Case | Why it matters |
|---|---|
| Negative odd number | `-1 % 2 == -1`, so `n % 2 == 1` would be wrong |
| Zero | Divisible by 2, so even |
| `LLONG_MIN` | Its absolute value does not fit in `long long`, so avoid `abs` |
| `LLONG_MAX` | Largest value, odd |
| Non-numeric input | The read fails |

## Important Observations

1. Since C++11 integer division truncates toward zero, so the remainder has the sign of the dividend. `-3 / 2 == -1` and `-3 % 2 == -1`.
2. A correct test therefore compares the remainder with 0, never with 1.
3. In binary, the lowest bit is the "ones" place. Every other place is a multiple of 2, so the number is odd exactly when that bit is 1.
