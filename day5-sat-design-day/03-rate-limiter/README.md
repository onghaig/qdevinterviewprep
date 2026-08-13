# Rate limiter

**Target time:** 35 min
**Why it's here:** Directly relevant — exchange order-rate limits are a real constraint in trading infra.

## Problem

Implement a rate limiter allowing at most N operations per T seconds.

Build **two** versions and be ready to compare them:
1. Token bucket
2. Sliding window log

## Focus while solving

- Token bucket: lazy refill based on elapsed time, no background timer. Know why lazy
  refill is better than a ticker thread.
- Sliding window log: deque of timestamps, evict from the left. Exact but O(N) memory.
- Fixed-window counter is a third option with a known burst flaw at the boundary — mention it.
- The tradeoff articulation matters more than the code here.

## Extensions to be ready for

- Distributed across many machines — what breaks?
- Per-user limits with millions of users (memory).
- Burst allowance on top of a steady rate.

## Self-check before moving on

- [ ] Both versions implemented
- [ ] Can state the tradeoff in one sentence each
- [ ] Named the fixed-window boundary burst problem
- [ ] Scale notes written

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
