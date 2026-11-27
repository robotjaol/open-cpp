# Problem: Reverse an Integer

## Problem Statement

Read a signed 64-bit integer. Print the number whose decimal digits are the digits of the input in reverse order. The sign is kept. Leading zeros of the result are dropped (`120` becomes `21`). If the result does not fit in a signed 64-bit integer, print `Overflow`. If the input is not an integer, print `Invalid input`.

This is an original statement based on a well-known exercise.

## Real-World Context

Digit reversal appears in checksum algorithms, in palindrome tests, and in converting between little-endian and big-endian digit order. The overflow rule models a real bug source: an operation on valid inputs can produce an invalid output.

## Input Format

One integer that fits in `long long`.

## Output Format

The reversed integer, `Overflow` or `Invalid input`.

## Constraints

- `-2^63 <= n <= 2^63 - 1`.

## Examples

### Example 1

Input:

```text
123
```

Output:

```text
321
```

### Example 2

Input:

```text
-456
```

Output:

```text
-654
```

### Example 3

Input:

```text
1999999999999999999
```

Output:

```text
Overflow
```

The reverse is `9999999999999999991`, above `9223372036854775807`.

## Edge Cases

| Case | Why it matters |
|---|---|
| Trailing zeros (`120`, `1000`) | Become leading zeros and vanish |
| `0` | The loop does not run, answer must still be `0` |
| `LLONG_MIN` | `-n` and `abs(n)` overflow. Use an unsigned magnitude |
| Reverse just below the limit | `7085774586302733229` for `LLONG_MAX` |
| Reverse above the limit | Must print `Overflow` instead of a wrong number |
| Negative overflow | The limit is one larger in magnitude (`2^63`) than for positive |

## Important Observations

1. The largest magnitude is `2^63 = 9223372036854775808` (19 digits). Any 19-digit number is below `10^19`, and `10^19 < 1.8446 * 10^19 = 2^64`. So the digit-reversal loop in `unsigned long long` never overflows. That is why the overflow check can be done once, after the loop.
2. Signed overflow is undefined behavior. Unsigned overflow wraps in a defined way. This is why the code uses unsigned arithmetic for the magnitude.
3. The asymmetry of two's complement (`|LLONG_MIN| = LLONG_MAX + 1`) means positive and negative results have different limits.
