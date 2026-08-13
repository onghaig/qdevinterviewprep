# Sliding Window Maximum

**Target time:** 30 min
**Why it's here:** Monotonic deque. Direct analogue: rolling max over a tick stream. High value for this round.

## Problem

Given an array and window size k, return the max of each sliding window of size k.

## Focus while solving

- Monotonic decreasing deque holding indices, not values. Know why indices.
- Compare against the heap-with-lazy-deletion approach and be ready to state the tradeoff.

## Extensions to be ready for

- Rolling max over a *time* window rather than a fixed count of elements.
- Both max and min simultaneously.

## Self-check before moving on

- [ ] O(n) deque version written
- [ ] Can explain deque vs. heap tradeoff in one sentence
- [ ] Handles k = 1 and k = len(arr)

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
