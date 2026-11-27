# Problem-Solving Guide

How to approach a problem you have not seen before. Follow the steps in order. Do not open `approach.md` or `solution.cpp` until step 6.

## The seven levels used in every problem

1. **Understand the concept.** Explain the problem to yourself in plain words.
2. **Implement the basic solution.** Any correct solution counts.
3. **Analyze complexity.** Count the operations.
4. **Improve the algorithm.** Remove repeated or unnecessary work.
5. **Handle edge cases.** Smallest, largest, empty, negative, repeated.
6. **Solve variations.** Change one condition in the statement.
7. **Apply to a new problem.** Use the idea somewhere it was not taught.

## A routine for any new problem

1. Restate the problem. What is given? What must be produced?
2. Work three examples by hand, including one tricky one.
3. Read the constraints. What complexity do they allow?
4. Write the simplest correct solution (brute force). Do not skip this.
5. Ask why it is slow. Which work is repeated?
6. Look for structure: sorted data, a pattern, a mathematical identity, overlapping subproblems.
7. Write the improved solution and test it against the brute force.
8. List edge cases and run them.

## Progressive hints

Each problem's `approach.md` is arranged so you can stop reading at any point:

| Hint level | Where | What it gives |
|---|---|---|
| 1 | Intuitive Explanation | The idea in plain words, no code |
| 2 | Real-World Analogy | A model for the mechanism |
| 3 | Step-by-Step Reasoning | How the idea becomes an algorithm |
| 4 | Algorithm Workflow and Visualization | The exact steps |
| 5 | Dry Run | A worked example |
| 6 | `solution.cpp` | Full code |

Read one hint, close the file, and try again for 15 minutes before moving to the next.

## When you are stuck

- Solve a smaller version (fewer items, smaller numbers).
- Solve a special case (all values equal, already sorted).
- Work backwards from the answer.
- Draw it.
- Ask what would make the problem trivial, and then which assumption you can establish.
