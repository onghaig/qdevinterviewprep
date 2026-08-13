# Course Schedule (topological sort)

**Target time:** 30 min
**Why it's here:** Real analogue: task dependency DAG in a data pipeline. Connect this to your NIRA cron orchestration if it comes up.

## Problem

Given course count and prerequisite pairs, determine whether all courses can be finished
(i.e. whether the graph is acyclic). Then return a valid ordering.

## Focus while solving

- Kahn's algorithm (in-degree + queue) is easier to explain than DFS coloring. Know both.
- The cycle-detection framing is the one that maps to real pipeline work.

## Extensions to be ready for

- Return all valid orderings.
- Tasks have durations — what's the minimum completion time with unlimited parallelism?
- Dependencies arrive incrementally.

## Self-check before moving on

- [ ] Both Kahn's and DFS versions attempted
- [ ] Detects cycles correctly
- [ ] Handles disconnected components

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
