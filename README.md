# Quant Developer Internship Prep

**Claude Generated** - Gavin speaking; this is a claude generates set of practice exercises with my solutions written by hand.
**Round:** 1-hour live coding
**Stated topics:** data structures, algorithms, problem solving, **structure/design**

---

## The read on this round

The explicit mention of **structure/design** in a coding round is the signal worth acting on.
It means you will most likely get **one meaty problem that gets extended** — "now support
cancellation," "now make it a stream," "now handle 10M events" — rather than three isolated
LeetCode mediums.

Most candidates over-grind arrays and get caught flat on the extension. This week is weighted
accordingly: **Saturday is the highest-value day and must not be cut.**

---

## Decisions to lock before you start

**Language: Python.** The firm's stack skews Java (Deephaven) and Python for tooling and
pipelines, but nobody penalizes Python in a timed round and you will write roughly twice as
fast. Say this out loud early:

> "I'll write this in Python for speed — happy to talk through what changes in C++ if latency
> matters here."

That converts a defensive choice into a signal.

**Environment: blank file, no autocomplete.** Set up a CoderPad sandbox
(coderpad.io/sandbox) or just an empty editor. Every problem this week: no function stub, no
auto-imports. You write `from collections import deque`, your own `main()`, your own asserts.
The most common live-coding failure is fumbling scaffolding you never had to write on LeetCode.
That's why every `.py` file in this repo is empty.

---

## Week at a glance

| Day | Focus | Budget |
|---|---|---|
| Tue | Toolkit rebuild + baseline calibration | ~3h |
| Wed | Hashing, arrays, sliding window | ~3h |
| Thu | Heaps, top-K, intervals, ordered data | ~3h |
| Fri | Trees, graphs, binary search on answer | ~3h |
| **Sat** | **DESIGN DAY — order book, LRU, rate limiter, TS store** | **~5h** |
| Sun | Two full 60-min recorded mock runs | ~4h |
| Mon | Taper — recall drills + logistics | ~2h |

**If the week compresses**, cut in this order: Friday first, then Thursday's back half.
**Never cut Saturday.**

---

## How to run the hour — the six-step protocol

1. **Restate the problem in your own words** and confirm. 60 seconds. Catches misreads.
2. **Ask about scale and constraints before writing anything.** "How many orders? Are
   timestamps monotonic? Do I need to handle duplicates?" At a trading firm, asking about
   scale and ordering guarantees *is* the signal.
3. **State your approach and complexity before coding.** Get a nod. Never start typing into
   silence.
4. **Narrate while writing.** "I'm using a dict here so cancel is O(1) instead of scanning
   the level."
5. **Test with a concrete small example by hand, out loud, before they ask.** Then edge
   cases: empty, single element, duplicates, all-same, order of operations.
6. **Volunteer the next improvement.** "This is O(n log n) because of the heap — if the price
   range is bounded I could use an array of levels and get O(1) best-price lookup."

---

## The three questions to answer for every design problem

After building anything this week, write down:

1. What breaks at 10M operations/sec?
2. What changes if this is C++ instead of Python?
3. What here is not thread-safe?

Interviewers at these shops almost always ask one of the three.

---

## Structure

Each day is a folder. Each task inside it has a `README.md` with the problem, what to focus
on, likely extensions, and a self-check — plus an **empty** `.py` file to work in.
