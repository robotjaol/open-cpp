# Problem: Hello World

## Problem Statement

Write a program that greets someone. It reads one line of text from standard input and prints a greeting.

- If the line contains a name, print `Hello, <name>!`.
- If there is no input, or the first line is empty or contains only spaces, print `Hello, World!`.
- Spaces and tabs at the start and end of the name are not part of the name.

This is an original problem written for this repository.

## Real-World Context

Almost every program starts by talking to a user. Command-line tools, chat bots and web servers all read some text, decide what it means, and answer. Handling "the user typed nothing" correctly is part of every real input routine.

## Input Format

At most one line of text. The input may also be completely empty. Only the first line is used. Any further lines are ignored.

## Output Format

One line: `Hello, <name>!` or `Hello, World!`, followed by a newline.

## Constraints

- The first line has at most 1000 bytes.
- The line may contain any byte except a newline. Bytes are copied unchanged, so non-ASCII text such as `Zoë` is allowed.
- The name is trimmed of spaces, tabs and carriage returns on both sides. Spaces inside the name are kept.

## Examples

### Example 1

Input:

```text
Ada
```

Output:

```text
Hello, Ada!
```

### Example 2

Input:

```text
  Grace Hopper  
```

Output:

```text
Hello, Grace Hopper!
```

The inner space stays. The outer spaces are removed.

### Example 3

Input: nothing at all (an empty file).

Output:

```text
Hello, World!
```

## Edge Cases

| Case | Why it matters | Expected result |
|---|---|---|
| Empty input | `std::getline` fails; the string must still be usable | `Hello, World!` |
| Only spaces | Trimming removes everything | `Hello, World!` |
| Empty first line, name on line two | Only the first line counts | `Hello, World!` |
| Name with inner spaces | Trim must not touch the inside | `Hello, Grace Hopper!` |
| Non-ASCII bytes | The program must not alter them | `Hello, Zoë!` |

## Important Observations

1. `std::cin >> name` would stop at the first space, so `Grace Hopper` would become `Grace`. A whole line needs `std::getline`.
2. Since C++11, `std::getline` clears the string before it reads. After a failed read the string is empty, which makes the "no input" case work without extra code.
3. `"Hello, " + target + "!"` is safe because the left operand is converted to `std::string` first. Adding two string literals directly (`"a" + "b"`) does not compile.
