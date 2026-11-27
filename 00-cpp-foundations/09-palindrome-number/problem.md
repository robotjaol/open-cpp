# Problem: Palindrome Number

## Problem Statement

Read an integer. Print `Palindrome` if its decimal digits read the same from left to right and from right to left, otherwise print `Not palindrome`. Negative numbers are never palindromes. If the input is not an integer, print `Invalid input`.

This is an original statement of a classic exercise.

## Real-World Context

Palindromes appear in text processing (word and phrase checks) and in DNA analysis (reverse-complement symmetry). Checking one in constant memory is a typical interview and contest warm-up.

## Input Format

One integer that fits in `long long`.

## Output Format

`Palindrome`, `Not palindrome` or `Invalid input`.

## Constraints

- `-2^63 <= n <= 2^63 - 1`.

## Examples

### Example 1

Input:

```text
121
```

Output:

```text
Palindrome
```

### Example 2

Input:

```text
-121
```

Output:

```text
Not palindrome
```

### Example 3

Input:

```text
10
```

Output:

```text
Not palindrome
```

## Edge Cases

| Case | Why it matters |
|---|---|
| Negative numbers | `-121` backwards is `121-` |
| `0` | Palindrome (single digit) |
| Ends with 0 (`10`, `100`) | A number does not begin with 0, so it cannot be a palindrome (except 0) |
| Even and odd digit counts | Middle digit handling differs |
| 18 and 19 digit numbers | Full reversal of a 19-digit number could overflow `long long` |

## Important Observations

1. Reversing the whole number can overflow (for example `9223372036854775807` reversed is fine, but other 19-digit numbers are not). Reversing only half avoids the problem: the half has at most 10 digits.
2. When `n` has an odd number of digits, the middle digit sits in `reversedHalf` after the loop. Dividing `reversedHalf` by 10 removes it.
3. The loop condition `n > reversedHalf` means "we have not yet passed the middle". At the middle the two parts are equal or `reversedHalf` has one digit more.
