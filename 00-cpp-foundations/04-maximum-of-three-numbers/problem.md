# Problem: Maximum of Three Numbers

## Problem Statement

Read three integers and print the largest one. If any of the three is not a valid integer, print `Invalid input`.

This is an original problem written for this repository.

## Real-World Context

A shop picks the highest of three supplier quotes to compare. A game picks the highest of three scores. Taking the maximum of a few values is one of the most frequent small operations in software.

## Input Format

Three integers separated by whitespace.

## Output Format

One integer, the maximum. Or `Invalid input`.

## Constraints

- Each number fits in a signed 64-bit integer.

## Examples

### Example 1

Input:

```text
1 2 3
```

Output:

```text
3
```

### Example 2

Input:

```text
-1 -2 -3
```

Output:

```text
-1
```

### Example 3

Input:

```text
7 7 3
```

Output:

```text
7
```

## Edge Cases

| Case | Why it matters |
|---|---|
| All equal | Any of the three is the answer |
| Maximum repeated | A strict `>` comparison must still return the right value |
| All negative | A "best so far" initialized to 0 would be wrong |
| Extreme values | `LLONG_MIN` and `LLONG_MAX` must not be negated or subtracted |

## Important Observations

1. Initialize `best` with the first input, not with 0. Starting at 0 gives a wrong answer for all-negative input.
2. Never compute the maximum with subtraction (`a - b > 0`). `LLONG_MAX - LLONG_MIN` overflows. Compare directly with `>`.
3. Two comparisons are enough for three numbers. In general `n` numbers need `n - 1` comparisons.
