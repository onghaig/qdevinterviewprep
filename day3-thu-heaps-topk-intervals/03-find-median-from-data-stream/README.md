# Find Median from Data Stream

**Target time:** 30 min — memorize this pattern cold
**Why it's here:** Two-heap balancing. Shows up constantly, and directly generalizes to streaming quantiles.

## Problem

Design a structure supporting `addNum(int)` and `findMedian()` over a stream.

## Focus while solving

- Max-heap for the lower half, min-heap for the upper. Rebalance after every insert.
- Python has no max-heap — negate. Practice this until it's automatic.

## Extensions to be ready for

- Arbitrary percentile, not just the median.
- Sliding window median (much harder — needs lazy deletion or an ordered structure).
- Values bounded to a small range — is there something faster?

## Self-check before moving on

- [ ] Correct on both even and odd counts
- [ ] Rebalance logic handles the empty-heap edge case
- [ ] Wrote it twice — second time from memory

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
