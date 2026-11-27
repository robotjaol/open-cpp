# Approach: Reverse an Integer

## 1. Intuitive Explanation

Read the number from the right. Each time, take the last digit off the original and put it at the end of a new number. When the original is empty, the new number is the reverse.

## 2. Real-World Analogy

A stack of plates, but of digits: take plates from the top of pile A and place them one by one on pile B. The order in pile B is the opposite of pile A. Here "taking the top plate" is `n % 10` plus `n / 10`, and "placing on pile B" is `reversed * 10 + digit`.

## 3. Step-by-Step Reasoning

1. `n % 10` is the last digit. `n / 10` is `n` without its last digit.
2. To append a digit `d` to a number `r`, compute `r * 10 + d`.
3. Repeat until `n` becomes 0. For input 0 the loop does not run, and `reversed` starts at 0, which is the right answer.
4. Negative numbers: remember the sign, reverse the magnitude, and add the sign back. Using `-n` fails for `LLONG_MIN`, so convert to `unsigned long long` first: `0ULL - (unsigned long long)n` is the correct magnitude, computed with defined wrap-around.
5. Overflow: the reversed magnitude is at most 19 digits, so the unsigned loop is safe (see problem.md). After the loop, compare with the limit: `2^63 - 1` for a positive result and `2^63` for a negative result. If above, print `Overflow`.
6. The second implementation reverses the decimal string. The cross-check build asserts both methods agree.

## 4. Algorithm Workflow

1. Read `n`. If it fails, print `Invalid input`.
2. `negative = n < 0`. `magnitude = |n|` as unsigned.
3. `reversed = 0`. While `magnitude > 0`: `reversed = reversed * 10 + magnitude % 10`, `magnitude = magnitude / 10`.
4. `limit = negative ? 2^63 : 2^63 - 1`. If `reversed > limit`, print `Overflow`.
5. Otherwise print `-` (if negative) and `reversed`.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["Read n"]
    B --> C["negative = n < 0, m = magnitude of n"]
    C --> D["r = 0"]
    D --> E{"m > 0 ?"}
    E -- Yes --> F["r = r * 10 + m % 10"]
    F --> G["m = m / 10"]
    G --> E
    E -- No --> H{"r > limit for this sign ?"}
    H -- Yes --> I["Print Overflow"]
    H -- No --> J["Print sign and r"]
```

State of the two piles for `n = 120`:

```text
step   m (remaining)   r (built)
 0       120              0
 1        12              0      (digit 0 appended: 0*10+0)
 2         1              2      (0*10+2)
 3         0             21      (2*10+1)
```

## 6. Dry Run

Input `-456`.

| Step | `m` before | digit `m % 10` | `r` after (`r * 10 + digit`) | `m` after |
|---|---|---|---|---|
| init | 456 | | 0 | |
| 1 | 456 | 6 | 6 | 45 |
| 2 | 45 | 5 | 65 | 4 |
| 3 | 4 | 4 | 654 | 0 |

`m = 0`, loop ends. `negative = true`, `limit = 2^63`, `654 <= limit`. Output: `-654`.

Input `1999999999999999999`: the loop builds `9999999999999999991`. Limit for a positive result is `9223372036854775807`. Since `9999999999999999991 > 9223372036854775807`, output `Overflow`.

## 7. Alternative Approaches

| Approach | Idea | Verdict |
|---|---|---|
| Digit loop in unsigned (chosen) | `% 10`, `/ 10` | Fast, no strings, correct for all inputs |
| String reverse | `to_string`, `std::reverse`, `stoull` | Clear, allocates memory. Used as the cross-check |
| Loop in `long long` with a check on every step | Test `r > (LLONG_MAX - d) / 10` each time | The standard approach for 32-bit "reverse integer" problems. Valid, but more branches |
| Use `__int128` | Wider type | Not standard C++ |
