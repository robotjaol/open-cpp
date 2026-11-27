# Complexity: Even or Odd

## Time Complexity

**O(1).**

## Space Complexity

**O(1).**

## Best, Average and Worst Case

All three are O(1). The program does the same fixed amount of work for every valid input.

## Why the Complexity Has This Value

- Reading one number parses at most 20 characters, a fixed bound.
- `n % 2` is one division instruction (or, after optimization, one bit operation because the divisor is the constant 2).
- The comparison and the print are single steps.
- No loop depends on the value of `n`. Contrast this with "repeated subtraction", which would take about `|n| / 2` steps, so O(n) in the value.

## Bottlenecks

None. Input and output dominate the run time.

## Possible Optimizations

The compiler already turns `n % 2 == 0` into a single bit test when optimization is on, so the two approaches produce almost identical machine code.
