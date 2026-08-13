# Meeting Rooms II

**Target time:** 20 min
**Why it's here:** Classic resource-allocation sweep. Two clean solutions worth knowing.

## Problem

Given meeting intervals, return the minimum number of rooms required.

## Focus while solving

- Heap of end times, OR the start/end event sweep. Know both.
- The sweep version generalizes to "max concurrent X" which is a recurring shape.

## Extensions to be ready for

- Return which meeting goes in which room.
- Rooms have capacities / meetings have sizes.

## Self-check before moving on

- [ ] Wrote both approaches
- [ ] Handled back-to-back meetings (end == start)
- [ ] O(n log n) stated

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
