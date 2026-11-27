# Approach: Sum of Two Numbers

## 1. Intuitive Explanation

We have two boxes, each holding a number. We read both numbers, add them, and show the answer. The only trap is that each box has a maximum size. If the answer is bigger than the box can hold, the box silently gives a wrong number.

## 2. Real-World Analogy

An old car odometer has six digits. After 999999 km it shows 000000 again. It did not break: the box simply has no room for a seventh digit. A 32-bit `int` is an odometer with about 10 digits (up to 2147483647). Add two big numbers and the "odometer" rolls over.

The analogy is accurate for unsigned integers. For signed integers the C++ language is stricter: the roll-over is undefined behavior, not a defined wrap-around.

## 3. Step-by-Step Reasoning

1. We need to store two integers, so we need two variables.
2. What type? The constraints allow `4 * 10^18`. `int` stops near `2.1 * 10^9`. `long long` reaches `9.22 * 10^18`. We pick `long long`.
3. Reading can fail (letters, missing number). We test the stream: `if (!(std::cin >> a >> b))`.
4. A number such as `99999999999999999999` is too big even for `long long`. The stream also fails for that, so the same test catches it.
5. A number can be a valid `long long` but still outside the problem's limit. We check the limit ourselves.
6. We add and print.

## 4. Algorithm Workflow

1. Read `a` and `b`.
2. If either read failed, print `Invalid input` and stop.
3. If `|a|` or `|b|` is above `4 * 10^18`, print `Invalid input` and stop.
4. Compute `a + b`.
5. Print the result.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["Read a and b"]
    B --> C{"Both reads succeeded?"}
    C -- No --> X["Print Invalid input"]
    C -- Yes --> D{"|a| and |b| <= 4e18?"}
    D -- No --> X
    D -- Yes --> E["sum = a + b"]
    E --> F["Print sum"]
    X --> G([End])
    F --> G
```

Why the limit works, on a number line of 64-bit signed values:

```text
-9.22e18      -8e18        -4e18         0         4e18        8e18      9.22e18
   |------------|------------|-----------|----------|-----------|----------|
   min long long   a+b min    a min                  a max     a+b max   max long long
```

The sum of two allowed inputs always lands between `-8e18` and `8e18`, inside the safe zone.

## 6. Dry Run

Input: `2000000000 2000000000`

| Step | Action | State |
|---|---|---|
| 1 | read `a` | `a = 2000000000` |
| 2 | read `b` | `b = 2000000000` |
| 3 | stream ok? | yes |
| 4 | range ok? | `2e9 <= 4e18`, yes |
| 5 | `a + b` | `4000000000` |
| 6 | print | `4000000000` |

Contrast with a 32-bit `int`: the maximum is 2147483647, and `4000000000 - 2147483647 = 1852516353` is the amount by which the true result exceeds it. A 32-bit wrap-around would show `4000000000 - 2^32 = -294967296`. The C++ standard does not promise that result for signed types, which is why the program avoids `int`.

## 7. Alternative Approaches

| Approach | Idea | Verdict |
|---|---|---|
| `int` | Simplest type | Breaks above about 2.1 billion |
| `unsigned long long` | Larger positive range | Cannot hold negative inputs |
| `__int128` | Wider type | A compiler extension, not standard C++ |
| Check before adding | `if (a > LLONG_MAX - b) ...` | The right tool when inputs can be anywhere in the full 64-bit range. Used in later problems (Reverse an Integer, GCD and LCM) |
| Digit-by-digit string addition | Add as text | Works for any length. Needed for "big integer" problems, not here |
