# Insert Delete GetRandom O(1)

**Target time:** 25 min, cold, timed
**Why it's here:** Calibration problem. Also a genuine design-flavored question — dict + array with swap-to-end deletion.

## Problem

Design a structure supporting `insert(val)`, `remove(val)`, and `getRandom()` — each in
average O(1). `getRandom()` returns an element uniformly at random from the current set.

## Focus while solving

- Talk out loud the whole time, even alone. You are practicing the delivery, not just the answer.
- State complexity before you type.
- The swap-with-last trick is the whole problem. If you didn't see it, that's fine — note it.

## Extensions to be ready for

- Allow duplicates (the follow-up version). What changes?
- Make `remove` O(1) worst case, not just average.

## Self-check before moving on

- [ ] Finished in 25 min without hints
- [ ] Hand-traced a small example before running
- [ ] Stated time AND space complexity out loud

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
