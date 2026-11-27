# Approach: Prime Number Checker

## 1. Intuitive Explanation

A prime cannot be built by multiplying two smaller whole numbers. To check if `n` is prime, look for a smaller number that divides it. If you find one, `n` is not prime.

## 2. Real-World Analogy

You have 91 chocolates and want to arrange them in a neat rectangle with at least 2 rows and 2 columns. 91 = 7 x 13, so a 7 by 13 rectangle works: 91 is not prime. With 97 chocolates every attempt leaves some over. 97 is prime.

A rectangle has a short side and a long side. If a rectangle exists, its short side is at most `sqrt(n)`. So you only need to try short sides up to `sqrt(n)`. That is exactly the key idea of the algorithm.

## 3. Step-by-Step Reasoning

1. Numbers below 2 are not prime.
2. Brute force: try every `d` from 2 to `n - 1`. Correct but O(n).
3. Observation: divisors come in pairs `(a, n/a)`. One member of every pair is at most `sqrt(n)`.
4. So test `d = 2, 3, ..., floor(sqrt(n))`. If none divides `n`, then `n` is prime.
5. Computing `sqrt` uses floating point, which can round wrongly. Use the integer test `d * d <= n` instead.
6. Further improvement: every prime above 3 has the form `6k - 1` or `6k + 1`, so after checking 2 and 3, test only `d = 5, 7, 11, 13, ...` (steps of 6, testing `d` and `d + 2`).
7. The program uses approach 3 (`sqrt`) as its main answer, checks it against the `6k +/- 1` version, and checks both against brute force for `n <= 20000`.

## 4. Algorithm Workflow

1. Read `n`; reject if outside `0..10^12`.
2. If `n < 2`, answer `Not prime`.
3. For `d = 2; d * d <= n; d++`: if `n % d == 0`, answer `Not prime`.
4. If the loop ends, answer `Prime`.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["Read n"]
    B --> C{"n < 2 ?"}
    C -- Yes --> N["Not prime"]
    C -- No --> D["d = 2"]
    D --> E{"d * d <= n ?"}
    E -- No --> P["Prime"]
    E -- Yes --> F{"n % d == 0 ?"}
    F -- Yes --> N
    F -- No --> G["d = d + 1"]
    G --> E
```

How the search space shrinks for `n = 91` (`sqrt(91)` is about 9.5):

```text
brute force : d = 2 3 4 5 6 7 8 9 10 ... 90     (89 checks)
sqrt method : d = 2 3 4 5 6 7 | stops at 7, 91 % 7 == 0  (6 checks)
```

## 6. Dry Run

Input `n = 91`.

| `d` | `d * d` | `d * d <= 91`? | `91 % d` | Action |
|---|---|---|---|---|
| 2 | 4 | yes | 1 | continue |
| 3 | 9 | yes | 1 | continue |
| 4 | 16 | yes | 3 | continue |
| 5 | 25 | yes | 1 | continue |
| 6 | 36 | yes | 1 | continue |
| 7 | 49 | yes | 0 | divisor found |

Output: `Not prime` (91 = 7 x 13).

Input `n = 97`: `d` runs 2..9 (`9 * 9 = 81 <= 97`, `10 * 10 = 100 > 97`). No `d` divides 97. Output `Prime`.

## 7. Alternative Approaches

| Approach | Time | Verdict |
|---|---|---|
| Test all `d` in `2..n-1` | O(n) | Too slow for large `n` |
| Test `d` up to `sqrt(n)` | O(sqrt n) | Chosen: simple and fast enough |
| `6k +/- 1` wheel | O(sqrt n), about 3x fewer checks | Cross-check version |
| Sieve of Eratosthenes | O(n log log n) time, O(n) memory | Best to find all primes up to a limit, wasteful for one number |
| Miller-Rabin | O(k log^3 n) | Needed for 64-bit and larger numbers. Level 10 topic |
