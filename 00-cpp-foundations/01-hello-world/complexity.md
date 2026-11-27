# Complexity: Hello World

Let `n` be the length of the first input line in bytes.

## Time Complexity

**O(n).**

## Space Complexity

**O(n)** extra space (the line, the trimmed copy and the greeting each hold at most `n` bytes plus a constant).

## Best, Average and Worst Case

| Case | Input | Time |
|---|---|---|
| Best | Empty input | O(1): nothing to scan |
| Average | A normal name | O(n) |
| Worst | A line of `n` spaces | O(n): both searches scan the whole line |

All cases are bounded by O(n). With the constraint `n <= 1000`, the work is at most a few thousand operations.

## Why the Complexity Has This Value

- `std::getline` copies each input byte once into the string: `n` steps.
- `find_first_not_of` checks characters from the left and stops at the first match. It checks at most `n` characters.
- `find_last_not_of` does the same from the right: at most `n` checks.
- `substr` copies at most `n` bytes.
- Building `"Hello, " + target + "!"` copies `7 + n + 1` bytes.

Total: `n + n + n + n + (n + 8)` is about `5n + 8` steps. Dropping the constant factor and the constant term gives O(n). Big-O does not claim that `5n` is small. It claims that doubling `n` roughly doubles the work.

## Bottlenecks

None that matter. The program does a few copies of a string of at most 1000 bytes. Reading from the terminal or a pipe costs far more than the code itself.

## Possible Optimizations

- Return a `std::string_view` from `trim` instead of a `std::string`. That removes one copy. It needs care: the view must not outlive the string it points into. This is a later lesson on lifetimes.
- Print the three pieces with three `<<` operations instead of building one string. This removes one allocation.

Neither change alters the O(n) class, and neither is worth the added complexity here. Clear code is the right choice for a lesson.
