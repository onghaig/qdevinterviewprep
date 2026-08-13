# Subarray Sum Equals K

**Target time:** 25 min
**Why it's here:** Prefix-sum + hashmap is one of maybe five patterns that unlock a huge class of array problems.

## Problem

Given an integer array and an integer k, return the number of contiguous subarrays whose
sum equals k. Negative numbers are allowed.

## Focus while solving

- Why sliding window does NOT work here (negatives) — be able to say this out loud.
- Seed the prefix map with `{0: 1}`. Know why.

## Extensions to be ready for

- Return the longest such subarray instead of the count.
- Same question but the array is a stream and k changes per query.

## Self-check before moving on

- [ ] Explained why the window approach fails
- [ ] Handles all-negative and all-zero inputs
- [ ] O(n) time, O(n) space stated

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
