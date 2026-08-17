from collections import deque
class Rolling_VWAP:
    def __init__(self):
        self.q = deque()
        self.currentTime = 0
        self.currPrV = 0.0
        self.currVolume = 0
    def VWAP(self,N):
        self.eviction(N)
        if (self.currVolume == 0):
            return None
        return self.currPrV / self.currVolume
    def on_tick(self, timestamp,price,volume):
        self.q.append((timestamp,price,volume))
        self.currPrV += price*volume
        self.currVolume += volume
        self.currentTime = timestamp
    def eviction(self, N):
        removeBefore = self.currentTime - N
        while(self.q and self.q[0][0] <= removeBefore):
            timestamp, price, volume= self.q.popleft()
            self.currPrV -= price * volume
            self.currVolume -= volume
        return
