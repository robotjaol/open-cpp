# Complexity: Prime Number Checker

## Time Complexity

**O(sqrt(n))** divisions in the worst case.

## Space Complexity

**O(1).**

## Best, Average and Worst Case

| Case | Example | Divisions |
|---|---|---|
| Best | Even number, or `n < 2` | 0 to 1 |
| Average | Random composite | small: stops at its smallest prime factor |
| Worst | Prime or square of a large prime | about `sqrt(n)`. For `n = 999999999989` that is about 10^6 |

## Why the Complexity Has This Value

The loop runs while `d * d <= n`, so `d` goes up to `floor(sqrt(n))`. Each round does one `%`. The number of rounds is therefore at most `sqrt(n) - 1`, which is O(sqrt n).

Concretely for `n = 10^12`: `sqrt(n) = 10^6`, so about one million `%` operations. Brute force would need `10^12`, a factor of one million more.

The `6k +/- 1` version tests two candidates per block of 6, so about `sqrt(n) / 3` checks. It saves a constant factor of about 3, not an order of growth.

## Bottlenecks

The 64-bit modulo operation. A division costs more than an addition or comparison, so the loop time is dominated by `n % d`.

## Possible Optimizations

- `6k +/- 1` wheel (implemented as the cross-check).
- Pre-compute primes up to `10^6` with a sieve and divide only by those: about 78,498 divisions in the worst case.
- Deterministic Miller-Rabin for 64-bit inputs: roughly a dozen modular exponentiations.
