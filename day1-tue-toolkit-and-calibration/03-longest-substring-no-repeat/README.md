# Longest Substring Without Repeating Characters

**Target time:** 25 min, cold, timed
**Why it's here:** Calibration problem. Baseline sliding-window fluency.

## Problem

Given a string, return the length of the longest substring containing no repeated
characters.

## Focus while solving

- Two-pointer window with a last-seen map. Watch the left-pointer update — it should move
  forward only, never backward.
- Off-by-one on the window length is the classic bug here. Hand-trace `"abba"`.

## Extensions to be ready for

- Return the substring itself, not just the length.
- Allow at most k repeats of any character.

## Self-check before moving on

- [ ] Handles `"abba"` correctly
- [ ] Handles empty string and single char
- [ ] O(n) not O(n·k)

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
