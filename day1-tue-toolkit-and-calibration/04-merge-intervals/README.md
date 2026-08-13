# Merge Intervals

**Target time:** 25 min, cold, timed
**Why it's here:** Calibration problem. Interval logic shows up constantly in time-series and scheduling work.

## Problem

Given a list of intervals, merge all overlapping intervals and return the result.

## Focus while solving

- Sort by start, then sweep. The merge condition is the part people get wrong — decide
  explicitly whether touching intervals (`[1,3]`, `[3,5]`) merge.
- Ask that question out loud. In a real round, that IS the clarifying question they want.

## Extensions to be ready for

- Insert a single new interval into an already-merged list in O(n).
- Stream version: intervals arrive one at a time, maintain the merged set.

## Self-check before moving on

- [ ] Asked the touching-intervals question before coding
- [ ] Handles unsorted input
- [ ] Handles single interval and empty list

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
