# 04. Maximum of Three Numbers

## Difficulty

Beginner (Level 2: implement the basic solution).

## Main topic

Conditional statements, comparison, tracking a "best so far" value.

## Prerequisites

- [03. Even or Odd](../03-even-or-odd/README.md)

## Learning objectives

1. Write `if` statements that compare values.
2. Use the "best so far" pattern, the base of every maximum or minimum search.
3. Use `std::max` with an initializer list.
4. Handle ties and negative numbers.

## Estimated learning time

30 minutes.

## Related problems

- Previous: [03. Even or Odd](../03-even-or-odd/README.md)
- Next: [05. Factorial](../05-factorial/README.md)
- The same pattern scales to arrays in Level 01 (Second Largest Element).

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | Say in words how you find the tallest of three people |
| 2. Implement | Two comparisons against a running best |
| 3. Analyze | Count comparisons: exactly 2 |
| 4. Improve | Replace the `if` chain with `std::max({a, b, c})` |
| 5. Edge cases | Ties, negatives, extreme values |
| 6. Variation | Find the minimum, then the median of three |
| 7. Apply | Generalize to `n` numbers with a loop |
