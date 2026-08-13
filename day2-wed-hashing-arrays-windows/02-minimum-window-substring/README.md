# Minimum Window Substring

**Target time:** 35 min
**Why it's here:** The hardest standard sliding-window problem. If you can write this clean, windows are done.

## Problem

Given strings s and t, return the minimum-length substring of s containing every character
of t including duplicates. Return "" if none exists.

## Focus while solving

- The `have`/`need` counter trick keeps this O(n). Don't recompute the match each step.
- This one is long enough that narration discipline matters — practice explaining while typing.

## Extensions to be ready for

- Return all minimum windows, not just one.
- What if t is very large relative to s?

## Self-check before moving on

- [ ] O(n), not O(n·|t|)
- [ ] Correct on duplicate characters in t
- [ ] Wrote it without pausing narration

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
