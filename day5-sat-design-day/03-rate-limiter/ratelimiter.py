class TokenBucket:
    def __init__(self, tokens, capacity, time, rate, clock=time.monotonic):
        self.tokens = tokens
        self.capacity = capacity
        self.rate = capacity / time
        self.clock = clock
        self.lastRefill = clock()
    def allow(self):
        now = self.clock()
        timeElapsed = now - self.lastRefill
        # we either have the total capacity of operations, or however many tokens we'eve built up
        self.tokens = min(self.capacity, timeElapsed * self.rate)
        self.lastRefill = now
        if tokensize > 1.0:
            self.tokens -= 1.0
            return True
        else:
            return False
from collections import deque
class SlidingWindowLog:
    def __init__(self, N, t, clock=time.monotonic):
        self.capacity = N
        self.timeLimit = t
        self.tokens = deque()
        self.clock = clock
    def allow(self):
        now = self.clock()
        window = now - self.timeLimit
        while self.tokens and self.tokens[0] <= window:
            self.tokens.popleft()
        if len(self.tokens) < self.capacity:
            self.tokens.append(now)
            return True
        return False
        


