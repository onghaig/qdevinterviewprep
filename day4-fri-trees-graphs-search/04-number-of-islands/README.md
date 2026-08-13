# Number of Islands

**Target time:** 20 min
**Why it's here:** Grid traversal. Fast, but write the iterative version so you're not relying on recursion depth.

## Problem

Count connected components of land in a 2D grid.

## Focus while solving

- Iterative BFS/DFS with an explicit stack. Mention recursion depth limits unprompted.

## Extensions to be ready for

- Union-find version.
- Streaming: land is added one cell at a time, report island count after each addition.

## Self-check before moving on

- [ ] Iterative version written
- [ ] Handles empty grid
- [ ] Didn't mutate input without mentioning it

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
