# Problem: GCD and LCM

## Problem Statement

Read two positive integers `a` and `b`. Print their greatest common divisor (GCD) and their least common multiple (LCM), separated by one space. If the LCM is larger than `9223372036854775807`, print `Overflow` in place of the LCM. If the input is invalid, print `Invalid input`.

This is an original statement of a standard exercise.

## Real-World Context

The GCD simplifies fractions (`12/18 = 2/3`). The LCM finds when two repeating events line up: buses every 12 and 18 minutes that leave together at 8:00 meet again after 36 minutes.

## Input Format

Two integers `a` and `b` separated by whitespace.

## Output Format

`<gcd> <lcm>` on one line, `<gcd> Overflow`, or `Invalid input`.

## Constraints

- `1 <= a, b <= 10^18`.

## Examples

### Example 1

Input:

```text
12 18
```

Output:

```text
6 36
```

### Example 2

Input:

```text
7 13
```

Output:

```text
1 91
```

### Example 3

Input:

```text
4294967296 4294967295
```

Output:

```text
1 Overflow
```

## Edge Cases

| Case | Why it matters |
|---|---|
| `a == b` | `gcd = lcm = a` |
| One divides the other | `gcd` is the smaller one, `lcm` is the larger |
| Coprime inputs | `lcm = a * b`, easiest way to overflow |
| LCM just below / above the limit | Tests the overflow check at its boundary |
| `0` or negative | Outside the contract |

## Important Observations

1. The identity `gcd(a, b) * lcm(a, b) = a * b` holds for positive integers.
2. Computing `a * b / gcd` first multiplies, and the product can overflow even when the final LCM would fit. Computing `a / gcd * b` is safe because the division is exact and the intermediate value is smaller.
3. Even `a / gcd * b` can overflow when the true LCM is too large. We detect this by the test `a / gcd > LLONG_MAX / b` before multiplying.
