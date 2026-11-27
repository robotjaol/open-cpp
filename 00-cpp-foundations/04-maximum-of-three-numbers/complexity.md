# Complexity: Maximum of Three Numbers

## Time Complexity

**O(1).** Exactly 2 comparisons.

## Space Complexity

**O(1).** Four variables.

## Best, Average and Worst Case

All cases do 2 comparisons. The "update" assignments happen 0, 1 or 2 times, but each is one step. For input of `n` numbers the same method takes `n - 1` comparisons, which is O(n).

## Why the Complexity Has This Value

- The number of inputs is fixed at 3. Doing a fixed number of steps is O(1).
- A lower bound shows 2 comparisons is the minimum: every number except the maximum must lose at least one comparison, and there are 2 such numbers.

## Bottlenecks

None. Reading input costs more than the comparisons.

## Possible Optimizations

None needed. The compiler may turn the comparisons into branch-free `cmov` instructions.
