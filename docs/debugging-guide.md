# Debugging Guide

## Step 0: reproduce

Save the failing input in a file. Run the program on it every time. A bug you cannot repeat you cannot fix.

## Step 1: read the compiler

Compile with `-Wall -Wextra -pedantic`. Treat every warning as a bug until proven otherwise. This repository builds with `-Werror`.

## Step 2: sanitizers

```bash
g++ -std=c++20 -g -fsanitize=address,undefined -fno-sanitize-recover=undefined solution.cpp -o solution
./solution < failing_input.txt
```

| Sanitizer | Finds |
|---|---|
| AddressSanitizer (ASan) | out-of-bounds access, use after free, memory leaks |
| UndefinedBehaviorSanitizer (UBSan) | signed overflow, division by zero, bad shifts, null dereference |

Note: ASan and UBSan slow the program and need more memory. Use them for testing, not for timing.

## Step 3: shrink the input

Find the smallest input that still fails. A failing case with 3 numbers is much easier to reason about than one with 3,000.

## Step 4: print state

```cpp
std::cerr << "i=" << i << " best=" << best << '\n';  // stderr, not stdout
```

Print to `std::cerr`, so that debug text never mixes with the answer.

## Step 5: debugger

```bash
g++ -std=c++20 -g -O0 solution.cpp -o solution
gdb ./solution
```

Useful gdb commands: `break main`, `run < input.txt`, `next`, `step`, `print var`, `bt` (stack trace).

## Step 6: stress test

Write a brute-force solution, generate small random inputs, and compare outputs. When they differ, you have a minimal failing case.

## Typical Level 00 bugs

| Symptom | Likely cause |
|---|---|
| Right on small numbers, wrong on large | `int` overflow |
| `n % 2 == 1` fails for negatives | remainder takes the sign of `n` |
| Name cut at first space | `cin >>` instead of `getline` |
| Garbage when input is empty | variable not initialized, read failure not checked |
| Last prime missed | loop used `<` instead of `<=` for the divisor bound |
