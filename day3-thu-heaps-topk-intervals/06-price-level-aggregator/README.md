# Price level aggregator

**Target time:** 35 min — this feeds directly into Saturday
**Why it's here:** This is roughly 80% of a limit order book. Build it today so Saturday's design day starts from a working piece.

## Problem

Without using any sorted-container library, build a structure that maintains aggregate size
at each price level on one side of a book:

- `add(price, size)`
- `remove(price, size)` — remove a level entirely when it hits zero
- `best()` → best price currently on the book (highest for bids, lowest for asks)
- `top_n(n)` → the n best levels with their aggregate sizes

## Focus while solving

- `dict[price] -> total_size` plus a heap for best-price lookup, with lazy deletion of
  stale heap entries.
- The stale-entry problem is the interesting part. Be able to explain when a heap entry
  becomes invalid and how you detect it on pop.
- Ask yourself: is the price range bounded? If ticks are integers over a known range, an
  array indexed by tick is O(1) and beats the heap. Say this out loud — it's exactly the
  kind of domain-aware optimization they're listening for.

## Extensions to be ready for

- Both sides at once (bid and ask), with a crossed-book check.
- `top_n` efficiently without draining the heap.
- What changes if 99% of operations are at the top of book?

## Self-check before moving on

- [ ] `best()` never returns a price with zero size
- [ ] Lazy deletion correct — verified with a test that adds/removes the best repeatedly
- [ ] Wrote down the bounded-tick-range alternative
- [ ] Keep this file — Saturday reuses it

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
