# Limit order book

**Target time:** 60 min — the highest-value item of the entire week
**Why it's here:** The canonical quant dev design question. Genuinely likely to be the problem you get.

## Problem

Build a limit order book with price-time priority.

Required operations:
- `add(order_id, side, price, qty)` — add a limit order
- `cancel(order_id)` — cancel by id, O(1)
- `best_bid()` / `best_ask()`
- `match()` — cross the book and produce fills

Reuse your Day 3 `levels.py` as the starting point for the price-level side.

## Focus while solving

- Three structures working together:
  - `price -> deque of orders` (time priority within a level)
  - `order_id -> reference to the order` (O(1) cancel)
  - best-price lookup (heap with lazy deletion, or array-of-levels if ticks are bounded)
- The O(1) cancel requirement is the design crux. If cancel requires scanning a level, you
  have not solved the problem — say this out loud when you spot it.
- Price-time priority means FIFO within a level. Be explicit about it.
- Ask (out loud, as if to an interviewer): market orders too, or limit only? Partial fills?
  Integer ticks or floats? Self-trade prevention?

## Extensions to be ready for

- Market orders and immediate-or-cancel.
- Order modification (price change loses time priority; size decrease keeps it — know this).
- Iceberg / hidden orders.
- Snapshot + incremental update feed rather than direct calls.
- Multi-symbol.

## Self-check before moving on

- [ ] Cancel is genuinely O(1) — no level scanning
- [ ] Partial fills handled and tested
- [ ] Book never stays crossed after `match()`
- [ ] Wrote the three scale answers in SCALE_NOTES.md
- [ ] Wrote at least 8 asserts covering: empty book, single order, partial fill, full sweep
      of a level, cancel-then-match, cancel of a filled order

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
