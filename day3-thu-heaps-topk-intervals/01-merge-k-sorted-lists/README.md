# Merge k Sorted Lists

**Target time:** 30 min
**Why it's here:** Frame it out loud as merging k venue feeds into one consolidated tape. Same problem, better signal.

## Problem

Merge k sorted linked lists into one sorted list.

## Focus while solving

- Heap of (value, list_index, node). The tiebreaker index is required in Python — know why.
- Compare heap approach vs. pairwise merge: O(N log k) both, different constants and memory.

## Extensions to be ready for

- Arrays instead of linked lists.
- k is huge and each list is tiny — does that change your choice?
- Streaming version where lists produce values lazily.

## Self-check before moving on

- [ ] Handles empty lists in the input
- [ ] Explained the tiebreaker necessity
- [ ] Stated O(N log k)

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
