# Learning Roadmap

This page explains the order of the curriculum and how to move through it. The module list and live status are in the [root README](../README.md#curriculum-progress).

## How the levels depend on each other

| Level | Needs | Unlocks |
|---|---|---|
| 00 Foundations | nothing | everything |
| 01 Basic Problem Solving | 00 | 02, the habit of testing edge cases |
| 02 Arrays, Strings, Matrix | 01 | 03, 04. Prefix sums, two pointers, sliding window |
| 03 Searching and Sorting | 02 | binary search on the answer, greedy, intervals |
| 04 Data Structures | 02, 03 | stacks, queues, heaps, hash maps used everywhere after |
| 05 Recursion and Backtracking | 04 | trees, graphs, dynamic programming |
| 06 Trees and BSTs | 05 | segment trees, graphs |
| 07 Graph Theory | 04, 06 | flows, advanced contest topics |
| 08 Dynamic Programming | 05 | greedy comparison, bitmask and tree DP |
| 09 Greedy Algorithms | 03, 08 | correctness arguments (exchange argument) |
| 10 Advanced Competitive Programming | 06 to 09 | contest level |
| 11 Advanced C++ Engineering | 04 | can be studied in parallel from Level 04 on |

## Suggested study rhythm

The per-problem times in each `README.md` are estimates by the authors, not measured. A workable rhythm:

1. One problem per session. Do not start the next until you can re-derive the current solution without looking.
2. After every module, redo three earlier problems from scratch.
3. Whenever a solution fails, write the failing input into your own notes. Revisit that list.

## The seven levels inside one problem

Each problem is built for the same ladder: understand the concept, implement it, analyze it, improve it, handle edge cases, solve a variation, apply it elsewhere. Details and a routine for unfamiliar problems: [problem-solving-guide.md](problem-solving-guide.md).

## What you should be able to do after each band

| Band | Check yourself |
|---|---|
| After 00 | Explain why `int` fails on `2e9 + 2e9`, why `-3 % 2` is `-1`, and why trial division stops at `sqrt(n)` |
| After 03 | Choose between linear scan, sorting and binary search from the constraints alone |
| After 08 | State a DP in terms of state, transition, base case and order, and say why it is correct |
| After 10 | Solve contest problems that combine two techniques |
