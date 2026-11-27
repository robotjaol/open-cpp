# 08. Reverse an Integer

## Difficulty

Easy (Level 5: handle edge cases).

## Main topic

Digit extraction with `%` and `/`, unsigned arithmetic, safe overflow detection.

## Prerequisites

- [07. Prime Number Checker](../07-prime-number-checker/README.md)

## Learning objectives

1. Extract and rebuild digits with `% 10` and `/ 10`.
2. Explain why `std::abs(LLONG_MIN)` is undefined behavior.
3. Use `unsigned long long` to hold a magnitude safely.
4. Prove that the reversed value of a 19-digit number cannot overflow the unsigned type, and check the signed limit afterwards.

## Estimated learning time

60 minutes.

## Related problems

- Previous: [07. Prime Number Checker](../07-prime-number-checker/README.md)
- Next: [09. Palindrome Number](../09-palindrome-number/README.md)

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | Reverse 120 by hand and notice the lost zero |
| 2. Implement | Loop with `% 10` and `/ 10` for positive numbers |
| 3. Analyze | Number of iterations equals number of digits |
| 4. Improve | Handle the sign |
| 5. Edge cases | `LLONG_MIN`, trailing zeros, overflow |
| 6. Variation | Reverse in another base (binary) |
| 7. Apply | Count how many numbers below `10^6` equal their own reverse |
