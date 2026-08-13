# LRU cache from scratch

**Target time:** 35 min
**Why it's here:** Universal design question. Must be from scratch — no OrderedDict.

## Problem

Implement an LRU cache with O(1) `get` and `put`, given a fixed capacity.

**No `collections.OrderedDict`.** Dict + doubly linked list, written by hand.

## Focus while solving

- Sentinel head/tail nodes eliminate most of the null-checking bugs. Use them.
- The pointer surgery in `_remove` and `_add_front` is where this goes wrong. Hand-trace an
  eviction on a capacity-2 cache before running.

## Extensions to be ready for

- LFU instead of LRU.
- TTL expiry on entries.
- Thread-safe version — where does the lock go, and what's the contention cost?
- Sharded cache to reduce lock contention.

## Self-check before moving on

- [ ] No OrderedDict used
- [ ] Capacity-1 cache works
- [ ] `get` on a miss doesn't corrupt the list
- [ ] Updating an existing key moves it to front without growing size
- [ ] Scale notes written

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
