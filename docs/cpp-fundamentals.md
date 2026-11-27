# C++ Fundamentals for Level 00

This page collects the ideas that Level 00 problems rely on. Later modules go deeper. Reference links point to [cppreference](https://en.cppreference.com/), the standard community reference, and to [isocpp.org](https://isocpp.org/).

## Compiling and running

C++ is a compiled language. A compiler translates your `.cpp` text into a machine-code program.

```bash
g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
./solution
```

| Flag | Meaning |
|---|---|
| `-std=c++20` | Use the C++20 language rules (the default for this repository) |
| `-O2` | Optimize the generated code |
| `-Wall -Wextra -pedantic` | Turn on warnings. Read them: most are real bugs |
| `-o solution` | Name of the output program |

Feed input from a file or a pipe instead of typing:

```bash
echo "12 18" | ./solution
./solution < input.txt
```

Debug build with sanitizers (see [debugging-guide.md](debugging-guide.md)):

```bash
g++ -std=c++20 -g -fsanitize=address,undefined solution.cpp -o solution
```

## Integer types and limits

| Type | Guaranteed minimum | Typical size | Typical maximum |
|---|---|---|---|
| `int` | 16 bits | 32 bits | 2,147,483,647 |
| `long long` | 64 bits | 64 bits | 9,223,372,036,854,775,807 |
| `unsigned long long` | 64 bits | 64 bits | 18,446,744,073,709,551,615 |

The exact limits on your platform come from `std::numeric_limits<T>::max()` in `<limits>`. See [Fundamental types](https://en.cppreference.com/w/cpp/language/types).

Rules this repository follows:

1. Pick a type whose range covers the worst case in the constraints.
2. **Signed overflow is undefined behavior.** Check the range before computing.
3. **Unsigned overflow wraps around** modulo `2^N`, and is well defined. That is why some solutions compute magnitudes in `unsigned long long`.
4. Division of integers truncates toward zero. The remainder has the sign of the left operand: `-7 / 2 == -3` and `-7 % 2 == -1`. See [Arithmetic operators](https://en.cppreference.com/w/cpp/language/operator_arithmetic).

## Input and output

- `std::cin >> x` skips whitespace and reads one value. It stops at the first space.
- `std::getline(std::cin, line)` reads a whole line. See [std::getline](https://en.cppreference.com/w/cpp/string/basic_string/getline).
- A failed read sets the stream into a fail state. `if (!(std::cin >> x))` tests for it. After a failure `x` must not be trusted.
- Write `'\n'` for a newline. `std::endl` also flushes the buffer, which is slower.

## Scope and lifetime

A variable lives from its declaration to the closing brace of its block. Declare variables where they are first used, and initialize them.

## References and pointers (preview)

| | Reference `T&` | Pointer `T*` |
|---|---|---|
| Can be "null" | No | Yes (`nullptr`) |
| Can be re-pointed | No | Yes |
| Syntax to reach the value | Use it like the variable | `*p` |

Pass large objects by `const T&` to avoid a copy. Pass small values (`int`, `long long`) by value. Level 00 solutions use only values and `const std::string&`; pointers are developed in a later problem set.

## Stack and heap (preview)

- Local variables live on the **stack**: automatic, fast, released at the end of the block.
- Objects such as the characters inside a `std::string` or `std::vector` live on the **heap**: allocated at run time and released by the owner's destructor.

You rarely call `new` or `delete` yourself. Standard containers own their memory (RAII), which is why the Level 00 solutions have no manual memory management.

## Undefined behavior

Undefined behavior (UB) means the standard places no requirement on what happens. The program may crash, print a wrong value, or appear to work and break after a compiler upgrade. Examples met in this module: signed overflow, `std::abs(LLONG_MIN)`, reading an uninitialized variable. See [Undefined behavior](https://en.cppreference.com/w/cpp/language/ub).

## Reading list

- [cppreference](https://en.cppreference.com/)
- [isocpp.org](https://isocpp.org/)
