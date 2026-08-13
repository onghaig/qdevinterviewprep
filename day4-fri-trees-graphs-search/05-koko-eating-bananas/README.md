# Koko Eating Bananas

**Target time:** 20 min
**Why it's here:** Binary search on the answer. Different mental model from binary search on an array.

## Problem

Given piles of bananas and h hours, find the minimum integer eating speed k such that all
piles are finished within h hours.

## Focus while solving

- The key move: define a monotonic predicate `can_finish(k)`, then binary search over k.
- Practice articulating "the search space is the answer space, not the input array."
- Get the bounds right — lo = 1, hi = max(piles).

## Extensions to be ready for

- Non-integer speeds.
- Minimize hours given a fixed speed budget.

## Self-check before moving on

- [ ] Predicate is clearly separated into its own function
- [ ] Bounds justified out loud
- [ ] No off-by-one at the boundary

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
