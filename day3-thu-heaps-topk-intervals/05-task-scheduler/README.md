# Task Scheduler

**Target time:** 25 min
**Why it's here:** Greedy + counting. The math-formula solution is elegant but the heap simulation is more defensible under questioning.

## Problem

Given task labels and a cooldown n between identical tasks, return the minimum total time
to run all tasks.

## Focus while solving

- Do the heap simulation first — it's easier to explain and extend.
- Then derive the closed-form. Being able to show both is a good look.

## Extensions to be ready for

- Return the actual schedule, not just the length.
- Different cooldowns per task type.

## Self-check before moving on

- [ ] Simulation version works
- [ ] Can explain the closed-form
- [ ] Handles n = 0

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
