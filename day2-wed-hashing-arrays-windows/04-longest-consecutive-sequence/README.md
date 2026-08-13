# Longest Consecutive Sequence

**Target time:** 20 min
**Why it's here:** Set-based O(n) with a non-obvious argument for why it's linear. Good complexity-reasoning practice.

## Problem

Given an unsorted array, return the length of the longest run of consecutive integers.
Required: O(n).

## Focus while solving

- The "only start counting from a sequence start" check is what makes it O(n).
- Be ready to justify the linearity out loud — interviewers probe this one.

## Extensions to be ready for

- Return the sequence itself.
- Union-find version — when would that be preferable?

## Self-check before moving on

- [ ] Can defend the O(n) claim
- [ ] Handles duplicates
- [ ] No sorting used

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
