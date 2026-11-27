# Problem: Sum of Two Numbers

## Problem Statement

Read two integers and print their sum. If the input is not two valid integers inside the allowed range, print `Invalid input`.

This is an original problem written for this repository.

## Real-World Context

A shop till adds the price of two items. A bank adds a deposit to a balance. Every program that handles money, counts or measurements adds numbers, and every one of them must decide how large a number can get before the type breaks.

## Input Format

Two integers separated by whitespace (a space or a newline).

## Output Format

One integer: the sum. Or the text `Invalid input`.

## Constraints

- `-4 * 10^18 <= a, b <= 4 * 10^18`
- The sum is at most `8 * 10^18` in absolute value, which fits in a signed 64-bit integer (maximum about `9.22 * 10^18`).

## Examples

### Example 1

Input:

```text
2 3
```

Output:

```text
5
```

### Example 2

Input:

```text
-5 5
```

Output:

```text
0
```

### Example 3

Input:

```text
2000000000 2000000000
```

Output:

```text
4000000000
```

This example does not fit in a 32-bit `int`.

## Edge Cases

| Case | Why it matters |
|---|---|
| Sum above 2147483647 | A 32-bit `int` overflows |
| Both at the limit (4 * 10^18) | The largest sum must still fit |
| Not a number | The read fails |
| Value above the limit | Outside the contract, so invalid |
| Only one number | The second read fails |

## Important Observations

1. Signed overflow is undefined behavior in C++. The program may print a wrong number, or the compiler may assume it never happens and produce surprising code. The only safe plan is to prevent it.
2. `long long` has at least 64 bits. Its range is `-2^63` to `2^63 - 1`, which is `-9223372036854775808` to `9223372036854775807`.
3. The limit of `4 * 10^18` is chosen so that `a + b` never overflows. Two inputs of `4.6 * 10^18` would already break the program.
