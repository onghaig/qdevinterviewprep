# Project design review

**Target time:** 30 min
**Why it's here:** 'How would you design X' is much stronger when answered by reference to something you actually built.

## Problem

Write out, in prose, the design decisions behind two of your own projects — the kind you
could pull into an answer if the interviewer asks a design question you can anchor.

Suggested:
1. **BASIC-to-C transpiler** — why one-pass recursive descent, what that buys you and what
   it costs, where you'd have needed an AST instead
2. **Edge inference pipeline** — quantized model on constrained hardware, the latency budget,
   what you traded away for it
3. **Rolling VWAP / order book from this week** — the scale reasoning you wrote down Saturday

## Focus while solving

- Concrete prior design decisions beat hypotheticals every time.
- For each: what was the constraint, what did you choose, what did you give up.
- Practice saying each in 60 seconds.

## Extensions to be ready for

- Be ready for "what would you do differently now?"
- Be ready for "why didn't you do X instead?" — have the honest answer, including "I didn't
  know about it then" where that's true.

## Self-check before moving on

- [ ] Two projects written out with constraint → choice → tradeoff
- [ ] Each deliverable in 60 seconds out loud
- [ ] Honest about boundaries of what you built vs. what existed around you

---
*Write in the blank `.py` file. No stub, no autocomplete. Write your own imports, your own `main()`, your own asserts.*
