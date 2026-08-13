# Rolling VWAP over a tick stream

**Target time:** 35 min — do not skip this one
**Why it's here:** The single most likely 'now make it a stream' extension in a quant dev round. Build it before they ask.

## Problem

Given a stream of `(timestamp, price, volume)` ticks arriving in roughly increasing time
order, maintain the volume-weighted average price over the trailing N seconds.

Support:
- `on_tick(timestamp, price, volume)`
- `vwap()` → current trailing-window VWAP
- Eviction of ticks older than N seconds

## Focus while solving

- Deque of ticks plus running sums of `price*volume` and `volume`. Evict from the left.
- Floating-point drift from repeated add/subtract is a real issue — mention it unprompted.
- Ask yourself the questions you'd ask an interviewer: are timestamps strictly monotonic?
  Can they arrive out of order? What's the tick rate?

## Extensions to be ready for

- Out-of-order ticks arriving up to 500ms late.
- Multiple symbols at once.
- 10M ticks/sec — what breaks, and what changes in C++?
- Thread safety if ticks arrive on a feed thread and `vwap()` is called from another.

## Self-check before moving on

- [ ] Handles empty window (no ticks yet) without dividing by zero
- [ ] O(1) amortized per tick
- [ ] Wrote down the three "what breaks at scale" answers
- [ ] Noted the float-drift concern

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
