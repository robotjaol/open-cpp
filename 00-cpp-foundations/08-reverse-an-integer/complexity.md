# Complexity: Reverse an Integer

Let `d` be the number of decimal digits of `|n|`. Here `d <= 19`.

## Time Complexity

**O(d)**, which is O(log10 |n|). Because `d <= 19`, it is bounded by a constant in this problem.

## Space Complexity

**O(1)** for the digit loop. The string method (cross-check only) uses O(d).

## Best, Average and Worst Case

| Case | Input | Iterations |
|---|---|---|
| Best | `0` | 0 |
| Average | a 10-digit number | 10 |
| Worst | a 19-digit number | 19 |

## Why the Complexity Has This Value

Each loop round divides `m` by 10, removing exactly one digit. The loop stops when `m = 0`. So the number of rounds is the number of digits, `floor(log10 m) + 1`. Each round does a constant number of operations (one division, one modulo, one multiply, one add).

## Bottlenecks

The division and modulo by 10 are the slowest operations in the loop, but compilers replace division by a constant with a multiply-and-shift, so the cost is small.

## Possible Optimizations

None are worthwhile at 19 iterations. For billions of reversals one could process several digits per step using a lookup table of 10^4 entries.
