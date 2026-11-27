# Approach: Palindrome Number

## 1. Intuitive Explanation

A palindrome looks the same in a mirror. Instead of comparing every digit with its mirror, we can cut the number in the middle, flip the right half and see if it equals the left half.

## 2. Real-World Analogy

Folding a paper strip in half. If the digits are written along the strip and the strip is folded at the center, a palindrome has every digit land exactly on an equal digit. You only need to fold once, not check each pair separately in your head.

## 3. Step-by-Step Reasoning

1. Negative numbers have a minus sign at the front only, so they are not palindromes.
2. A number that ends in 0 would reverse to something starting with 0. Numbers do not start with 0, so these cannot be palindromes, except `0` itself.
3. Text method: convert to a string and compare each character with its mirror. Correct and easy.
4. Arithmetic method: build `reversedHalf` by moving the last digit of `n` onto it, one digit at a time. Stop when `n <= reversedHalf`: we have processed at least half the digits.
5. Compare. For even digit count the two halves are equal: `n == reversedHalf`. For odd digit count `reversedHalf` has one extra middle digit: `n == reversedHalf / 10`.
6. The main program uses the arithmetic method and the cross-check build compares it with the string method.

## 4. Algorithm Workflow

1. If `n < 0`, answer `Not palindrome`.
2. If `n != 0` and `n % 10 == 0`, answer `Not palindrome`.
3. `reversedHalf = 0`.
4. While `n > reversedHalf`: `reversedHalf = reversedHalf * 10 + n % 10`; `n = n / 10`.
5. Answer `Palindrome` if `n == reversedHalf` or `n == reversedHalf / 10`.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["Read n"]
    B --> C{"n < 0 or (n != 0 and n % 10 == 0) ?"}
    C -- Yes --> N["Not palindrome"]
    C -- No --> D["half = 0"]
    D --> E{"n > half ?"}
    E -- Yes --> F["half = half * 10 + n % 10"]
    F --> G["n = n / 10"]
    G --> E
    E -- No --> H{"n == half or n == half / 10 ?"}
    H -- Yes --> P["Palindrome"]
    H -- No --> N
```

Moving digits for `12321`:

```text
step   n      half
 0    12321     0
 1     1232     1
 2      123    12
 3       12   123     <- n <= half, stop
compare: n = 12, half / 10 = 12  -> equal -> Palindrome
```

## 6. Dry Run

Input `12321` (5 digits, odd).

| Step | `n` before | `half` before | check `n > half` | `half` after | `n` after |
|---|---|---|---|---|---|
| 1 | 12321 | 0 | yes | 1 | 1232 |
| 2 | 1232 | 1 | yes | 12 | 123 |
| 3 | 123 | 12 | yes | 123 | 12 |
| 4 | 12 | 123 | no, stop | | |

Final check: `n == half`? `12 == 123` no. `n == half / 10`? `123 / 10 = 12`, so `12 == 12` yes. Output: `Palindrome`.

Input `1221` (even):

| Step | `n` before | `half` before | `half` after | `n` after |
|---|---|---|---|---|
| 1 | 1221 | 0 | 1 | 122 |
| 2 | 122 | 1 | 12 | 12 |
| 3 | 12 | 12 | stop (`12 > 12` false) | |

`n == half`: `12 == 12`. Output: `Palindrome`.

## 7. Alternative Approaches

| Approach | Time | Extra memory | Verdict |
|---|---|---|---|
| String and compare with mirror | O(d) | O(d) | Clearest. Cross-check version |
| Reverse the whole number | O(d) | O(1) | Can overflow for 19-digit inputs |
| Reverse half the number (chosen) | O(d) | O(1) | No overflow, no allocation |
| Compare first and last digits using powers of 10 | O(d) | O(1) | Needs a `10^k` divisor that can itself overflow near the limit |
