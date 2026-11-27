# Complexity: Palindrome Number

Let `d` be the number of digits (`d <= 19`).

## Time Complexity

**O(d)**, equivalent to O(log10 n). At most about `d / 2 + 1` loop rounds.

## Space Complexity

**O(1).**

## Best, Average and Worst Case

| Case | Input | Work |
|---|---|---|
| Best | negative number or number ending in 0 | O(1), exits before the loop |
| Average | random number | about `d / 2` rounds |
| Worst | a palindrome with 19 digits | about 10 rounds |

## Why the Complexity Has This Value

Each round removes one digit from `n` and adds it to `reversedHalf`. The loop stops once `n <= reversedHalf`, which happens after about half of the digits have moved. So the number of rounds is about `ceil(d / 2)`. Each round costs a constant amount. Total about `d / 2`, which is O(d).

## Bottlenecks

None. The string version allocates memory, which is the slowest part of that variant.

## Possible Optimizations

None are needed at 19 digits.
