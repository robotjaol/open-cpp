# Approach: Even or Odd

## 1. Intuitive Explanation

Even numbers can be split into two equal groups with nothing left over. Odd numbers always leave one item alone.

## 2. Real-World Analogy

Pairing up dance partners. With 8 people everyone gets a partner (even). With 7 people one person is left standing (odd). The "remainder" operator tells you how many people are left standing.

## 3. Step-by-Step Reasoning

1. Divide the number by 2. The leftover is the remainder.
2. If the remainder is 0, nobody is left, so the number is even.
3. Careful with negative numbers: C++ keeps the sign of the original number in the remainder. For `-3` the leftover is `-1`. It is non-zero, so odd is still the right answer, but only if we test "equal to 0" rather than "equal to 1".
4. The bit view: in binary `7` is `111`, `8` is `1000`. Only the last bit decides, so `n & 1` is 1 for odd and 0 for even. This also works for negatives because signed integers are two's complement (guaranteed since C++20).
5. We implement both methods. In the cross-check build the program asserts that both give the same answer.

## 4. Algorithm Workflow

1. Read `n`. If the read fails, print `Invalid input`.
2. Compute `n % 2`.
3. If it equals 0, print `Even`. Otherwise print `Odd`.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["Read n"]
    B --> C{"Read ok?"}
    C -- No --> X["Print Invalid input"]
    C -- Yes --> D["r = n % 2"]
    D --> E{"r == 0 ?"}
    E -- Yes --> F["Print Even"]
    E -- No --> G["Print Odd"]
```

Bit view (8-bit slice, two's complement):

```text
  7  = 0000 0111   last bit 1  -> Odd
  8  = 0000 1000   last bit 0  -> Even
 -1  = 1111 1111   last bit 1  -> Odd
 -2  = 1111 1110   last bit 0  -> Even
```

## 6. Dry Run

Input: `-1`

| Step | Action | Result |
|---|---|---|
| 1 | read `n` | `-1` |
| 2 | `n % 2` | `-1` (truncated division: `-1 / 2 = 0`, remainder `-1 - 0*2 = -1`) |
| 3 | `-1 == 0`? | false |
| 4 | print | `Odd` |
| 5 | bit check | `-1 & 1 = 1`, so odd. Both methods agree |

Input: `-9223372036854775808`: `n % 2 = 0`, so `Even`. The lowest bit of this value is 0.

## 7. Alternative Approaches

| Approach | Idea | Verdict |
|---|---|---|
| `n % 2 == 0` | Remainder | Chosen. Clearest to read |
| `n & 1` | Test lowest bit | Equivalent. Good to know, slightly less readable |
| `n % 2 == 1` | Common mistake | Wrong for negative odd numbers |
| `abs(n) % 2` | Remove the sign first | Undefined behavior for `LLONG_MIN` |
| Repeated subtraction of 2 | Loop | Correct but needs up to `|n|/2` steps. Far too slow for large values |
