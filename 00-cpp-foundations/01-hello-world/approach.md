# Approach: Hello World

## 1. Intuitive Explanation

A program is a list of instructions that a computer follows in order. This program has three instructions:

1. Listen: take whatever the user typed on the first line.
2. Clean: throw away extra spaces at the two ends.
3. Answer: say "Hello, " then the name, then "!". If there is no name, say it to "World".

That is all. The only real thinking is step 2 and the "no name" rule.

## 2. Real-World Analogy

A receptionist greets visitors. A visitor says their name. The receptionist ignores the extra space before and after the name, and then says "Welcome, Ada!". If the visitor says nothing, the receptionist says "Welcome, everyone!".

The mapping to the code is exact: the visitor's words are `std::cin`, ignoring extra spaces is `trim`, and the fallback "everyone" is the default `"World"`.

## 3. Step-by-Step Reasoning

1. We need to print text, so we need `<iostream>`. We need to store text, so we need `<string>`.
2. A name can contain spaces, so `std::cin >> name` is wrong. We use `std::getline` to read the full line.
3. The user may type nothing. `getline` then fails. A failed `getline` leaves the string empty, so we treat "empty" and "no input" the same way. One rule covers both cases.
4. Spaces around the name must disappear. We find the first character that is not whitespace and the last one, and keep what is between them. If no such character exists, the name is empty.
5. We choose the target: the name, or `"World"` when the name is empty.
6. We build the final text in a function, so `main` stays short and the logic can be read on its own.

## 4. Algorithm Workflow

1. Read one line into `line`.
2. Find the index of the first character that is not a space, tab or `\r`.
3. If none exists, the trimmed name is empty. Go to step 6.
4. Find the index of the last such character.
5. Copy the characters from first to last (inclusive) as the name.
6. If the name is empty, use `World`.
7. Print `Hello, `, the target and `!`, then a newline.

## 5. Visualization

```mermaid
flowchart TD
    A([Start]) --> B["getline(cin, line)"]
    B --> C["first = index of first non-space"]
    C --> D{"first exists?"}
    D -- No --> E["name = empty"]
    D -- Yes --> F["last = index of last non-space"]
    F --> G["name = line[first..last]"]
    E --> H{"name is empty?"}
    G --> H
    H -- Yes --> I["target = World"]
    H -- No --> J["target = name"]
    I --> K["print Hello, target!"]
    J --> K
    K --> L([End])
```

## 6. Dry Run

Input line: `"  Linus  "` (two spaces, `Linus`, two spaces). Indices start at 0.

| Step | Action | Value |
|---|---|---|
| 1 | `line` after `getline` | `"  Linus  "` (length 9) |
| 2 | `first = find_first_not_of(" \t\r")` | 2 (the letter `L`) |
| 3 | `first` exists | yes |
| 4 | `last = find_last_not_of(" \t\r")` | 6 (the letter `s`) |
| 5 | `name = substr(2, 6 - 2 + 1)` | `"Linus"` (5 characters) |
| 6 | name empty? | no, so `target = "Linus"` |
| 7 | printed | `Hello, Linus!` |

Second dry run, input line `"   "` (three spaces):

| Step | Action | Value |
|---|---|---|
| 1 | `line` | `"   "` |
| 2 | `find_first_not_of` | `npos` (nothing found) |
| 3 | `trim` returns | `""` |
| 4 | name empty? | yes, so `target = "World"` |
| 5 | printed | `Hello, World!` |

## 7. Alternative Approaches

| Approach | Idea | Why not chosen |
|---|---|---|
| `std::cin >> name` | Read one word | Cuts `Grace Hopper` down to `Grace`. Wrong for names with spaces. |
| Manual character loop | Walk from both ends with indices | Same result as `find_first_not_of`, but longer and easier to get wrong. |
| `std::ranges` / `std::views` | Drop whitespace from both ends | Valid in C++20, but needs more concepts than a first lesson should carry. A later module revisits it. |
| `std::regex` | Match the name with a pattern | Much heavier than the task and slower. Not appropriate for trimming. |
