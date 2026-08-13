# Time-series store

**Target time:** 45 min
**Why it's here:** Bridges directly to what The firm's dev team actually builds — data infrastructure for trading desks.

## Problem

Build a store supporting:
- `record(ts, symbol, price)`
- `query(symbol, start, end)` → all points in the range
- Then extend: `rolling_mean(symbol, window)` and `latest(symbol)`

## Focus while solving

- Per-symbol sorted arrays plus binary search on timestamp for range queries.
- Ask whether timestamps are monotonic per symbol. If yes, append is O(1) and the whole
  design simplifies. If not, you need insertion handling — say which you're assuming.
- Out-of-order arrival is the realistic complication. Raise it before they do.

## Extensions to be ready for

- Late-arriving data up to some bounded lateness.
- Downsampling / bucketed aggregates (OHLCV bars).
- Memory limits — what gets evicted or spilled to disk?
- Concurrent writes from a feed thread while queries run.

## Self-check before moving on

- [ ] Range query is O(log n + k), not O(n)
- [ ] Stated your monotonicity assumption out loud
- [ ] Handles query with no results in range
- [ ] Rolling aggregate doesn't recompute from scratch each call
- [ ] Scale notes written

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
