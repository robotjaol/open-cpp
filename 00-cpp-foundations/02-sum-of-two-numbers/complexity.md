# Complexity: Sum of Two Numbers

## Time Complexity

**O(1)** with respect to the values, since one addition costs the same for any 64-bit numbers.

Reading the input is O(d), where `d` is the number of digits (at most 20). Because `d` is bounded by a constant, the whole program is O(1).

## Space Complexity

**O(1).** Two `long long` variables and one result.

## Best, Average and Worst Case

| Case | Input | Time |
|---|---|---|
| Best | Invalid text, read fails at once | O(1) |
| Average | Normal numbers | O(1) |
| Worst | Two 19-digit numbers | O(1), about 40 characters parsed |

## Why the Complexity Has This Value

- The CPU adds two 64-bit registers in one instruction. The size of the numbers does not change that cost.
- Parsing reads each digit once, at most 20 digits per number, so the work has a fixed upper bound.
- No loop depends on a variable input size, and no memory grows with the input.

## Bottlenecks

Input and output (talking to the terminal or file) cost far more than the addition.

## Possible Optimizations

None are needed. For millions of numbers you would add `std::ios::sync_with_stdio(false)` and `std::cin.tie(nullptr)` to speed up reading. The competitive programming guide explains when and why.
