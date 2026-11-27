# 10. GCD and LCM

## Difficulty

Easy to Intermediate (Level 6: solve variations).

## Main topic

Euclid's algorithm, number theory basics, safe multiplication.

## Prerequisites

- [09. Palindrome Number](../09-palindrome-number/README.md)

## Learning objectives

1. Compute the greatest common divisor with Euclid's algorithm.
2. Prove that `gcd(a, b) = gcd(b, a mod b)`.
3. Use `lcm = a / gcd * b` and explain why dividing first matters.
4. Detect multiplication overflow before it happens.

## Estimated learning time

60 to 90 minutes.

## Related problems

- Previous: [09. Palindrome Number](../09-palindrome-number/README.md)
- Next module: Level 01, Basic Problem Solving (to be added; see the curriculum tracker in the root README).

## Learning progression

| Step | Task |
|---|---|
| 1. Understand | Find gcd of 12 and 18 by listing divisors |
| 2. Implement | Euclid's algorithm in a loop |
| 3. Analyze | Why does it take few steps even for huge inputs? |
| 4. Improve | Compute the LCM without overflow |
| 5. Edge cases | Equal numbers, one divides the other, overflow |
| 6. Variation | GCD of an array of numbers |
| 7. Apply | Simplify a fraction |
