# Approach: GCD and LCM

## 1. Intuitive Explanation

The GCD is the biggest number that divides both inputs evenly. The LCM is the smallest number that both inputs divide evenly. They are linked: once you know the GCD, the LCM follows with one multiplication and one division.

## 2. Real-World Analogy

Tiling a floor of 18 by 12 tiles' worth of length with square tiles of one size: the biggest square tile that fits both sides exactly is the GCD (6). For the LCM, imagine two gears with 12 and 18 teeth. They return to their starting position together after the LCM (36 teeth passed).

## 3. Step-by-Step Reasoning

1. Brute force for the GCD: try every number from `min(a, b)` down to 1. Too slow for `10^18`.
2. Key fact: any number that divides both `a` and `b` also divides `a - b`, and in fact `a mod b`. So `gcd(a, b) = gcd(b, a mod b)`. Proof sketch: write `a = q * b + r`. A common divisor of `a` and `b` divides `r = a - q * b`. A common divisor of `b` and `r` divides `a = q * b + r`. The two sets of common divisors are equal, so their greatest elements are equal.
3. The pair shrinks quickly, and when `b = 0` the answer is `a` (everything divides 0).
4. LCM: `a * b = gcd * lcm`, so `lcm = a / gcd * b`. Divide first so the intermediate value stays small.
5. Overflow: before multiplying `a / gcd` by `b`, test `a / gcd > LLONG_MAX / b`. If true, the product would exceed `LLONG_MAX`, so print `Overflow`.
6. Cross-checks: a recursive version and `std::gcd` from `<numeric>`.

## 4. Algorithm Workflow

1. Read `a`, `b`. Validate `1 <= a, b <= 10^18`.
2. While `b != 0`: `(a, b) = (b, a % b)`. The final `a` is the GCD `g`.
3. Compute `x = a_original / g`.
4. If `x > LLONG_MAX / b_original`, print `g Overflow`.
5. Otherwise print `g` and `x * b_original`.

## 5. Visualization

Euclid's algorithm on `(48, 18)`:

```mermaid
flowchart LR
    S0["(48, 18)"] -->|"48 mod 18 = 12"| S1["(18, 12)"]
    S1 -->|"18 mod 12 = 6"| S2["(12, 6)"]
    S2 -->|"12 mod 6 = 0"| S3["(6, 0)"]
    S3 --> R["gcd = 6"]
```

## 6. Dry Run

Input `48 18`.

| Step | `a` | `b` | `a % b` | New `(a, b)` |
|---|---|---|---|---|
| 1 | 48 | 18 | 12 | (18, 12) |
| 2 | 18 | 12 | 6 | (12, 6) |
| 3 | 12 | 6 | 0 | (6, 0) |
| stop | 6 | 0 | | `b == 0`, GCD = 6 |

LCM: `48 / 6 = 8`. Overflow check: `8 > LLONG_MAX / 18`? No. `8 * 18 = 144`. Output: `6 144`.

Input `3037000500 3037000501` (consecutive numbers are coprime, GCD = 1). `x = 3037000500`. `LLONG_MAX / 3037000501 = 3037000498` (integer division). `3037000500 > 3037000498`, so `Overflow`. For `3037000500 3037000499`: `LLONG_MAX / 3037000499 = 3037000500`. `3037000500 > 3037000500` is false, so the product `9223372033963249500` is printed.

## 7. Alternative Approaches

| Approach | Time | Verdict |
|---|---|---|
| Try divisors downward | O(min(a, b)) | Far too slow for 10^18 |
| Prime factorization | about O(sqrt(max)) | Overkill and slower |
| Subtraction-only Euclid | O(max) worst case | Correct, but slow, for example `gcd(10^18, 1)` takes 10^18 steps |
| Euclid with `%` (chosen) | O(log min) | Fast. Proven bound below |
| Binary GCD (Stein's) | O(log^2) bit operations | Avoids division, useful for hardware without fast division |
| `std::gcd` / `std::lcm` (C++17) | O(log min) | Best in production code. Not used as the main answer so the learner sees the algorithm. `std::lcm` has undefined behavior on overflow, so the manual check still matters |
