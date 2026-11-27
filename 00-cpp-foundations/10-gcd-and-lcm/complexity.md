# Complexity: GCD and LCM

## Time Complexity

**O(log(min(a, b)))** modulo operations.

## Space Complexity

**O(1)** for the loop version (recursive version: O(log min) stack).

## Best, Average and Worst Case

| Case | Example | Rounds |
|---|---|---|
| Best | `b` divides `a` (`gcd(6, 3)`) | 1 |
| Average | random inputs | about `(12 ln 2 / pi^2) * ln(n)`, which is about `0.843 * ln(n)` (classical result of Heilbronn and Dixon) |
| Worst | consecutive Fibonacci numbers | about `log_phi(min)` where `phi = 1.618` |

For inputs up to `10^18` the worst case is at most 86 rounds (derived below).

## Why the Complexity Has This Value

Lame's theorem: if Euclid's algorithm takes `k` rounds on `(a, b)` with `a > b`, then `b >= F(k + 1)` (the Fibonacci number). The reason is that the smallest inputs needing `k` rounds are two consecutive Fibonacci numbers: each round's remainder is the previous number minus one multiple of the next, which is smallest when all quotients are 1.

Since `F(k) ~ phi^k / sqrt(5)`, we get `b >= phi^(k-1) / sqrt(5)`-ish, so `k <= log_phi(b) + O(1)`. That is O(log b).

A second, simpler argument: after two rounds the larger number is at least halved (`a mod b < a / 2`), so there are at most `2 * log2(min)` rounds.

Concretely: `F(87) = 679891637638612258 < 10^18 < F(88) = 1100087778366101931`. If the algorithm took `k` rounds then `b >= F(k + 1)`. Since `b <= 10^18 < F(88)`, we need `k + 1 < 88`, so `k <= 86` rounds at most.

The LCM step is one division, one comparison and one multiplication: O(1).

## Bottlenecks

The `%` operation on 64-bit values.

## Possible Optimizations

- Stein's binary GCD replaces division with shifts and subtractions.
- `std::gcd` is already well optimized in the standard library.
