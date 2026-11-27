# Level 00: C++ Foundations

**Difficulty:** Beginner. **Problems:** 10. **Prerequisites:** none.

This module takes a reader with no programming experience to a first solid command of C++ programs: building, reading input, deciding, looping, and the numeric limits that cause real bugs.

Read [docs/cpp-fundamentals.md](../docs/cpp-fundamentals.md) first or alongside the problems.

## Problems

| # | Problem | Main idea | Key trap |
|---|---|---|---|
| 01 | [Hello World](01-hello-world/README.md) | program structure, `getline` | empty input, extra spaces |
| 02 | [Sum of Two Numbers](02-sum-of-two-numbers/README.md) | variables, types | 32-bit overflow |
| 03 | [Even or Odd](03-even-or-odd/README.md) | `%`, conditionals | `-3 % 2 == -1` |
| 04 | [Maximum of Three Numbers](04-maximum-of-three-numbers/README.md) | "best so far" | all-negative input |
| 05 | [Factorial](05-factorial/README.md) | loops, recursion | `21!` overflows 64 bits |
| 06 | [Fibonacci Sequence](06-fibonacci-sequence/README.md) | loops, repeated work | exponential recursion |
| 07 | [Prime Number Checker](07-prime-number-checker/README.md) | search-space reduction | squares of primes |
| 08 | [Reverse an Integer](08-reverse-an-integer/README.md) | digit extraction | `abs(LLONG_MIN)` |
| 09 | [Palindrome Number](09-palindrome-number/README.md) | half-reversal | trailing zeros |
| 10 | [GCD and LCM](10-gcd-and-lcm/README.md) | Euclid's algorithm | LCM overflow |

## Topic coverage against the curriculum

| Curriculum topic | Where it is practised |
|---|---|
| Compilation and execution | all problems, [fundamentals](../docs/cpp-fundamentals.md#compiling-and-running) |
| Variables and data types | 02, 05, 06, 08 |
| Operators | 03, 08, 09 |
| Input and output | 01, 02 |
| Conditional statements | 03, 04 |
| Loops | 05, 06, 07 |
| Functions | all problems |
| Scope and lifetime | 01, [fundamentals](../docs/cpp-fundamentals.md#scope-and-lifetime) |
| Strings | 01, 08 (cross-check) |
| Arrays | not yet covered by a problem (see Known gaps) |
| Basic pointers, references, memory | explained in [fundamentals](../docs/cpp-fundamentals.md#references-and-pointers-preview); `const std::string&` used in 01 and 08. No dedicated problem yet |

## Known gaps

Arrays and a hands-on pointer and memory problem are in the Level 00 topic list but have no dedicated problem yet. They are tracked in the root README roadmap and in [QUALITY_ASSURANCE.md](../QUALITY_ASSURANCE.md).

## Next

[Level 01: Basic Problem Solving](../README.md#curriculum-progress) (not yet written).
