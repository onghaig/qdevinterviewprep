from collections import Counter
Class Solution:
    def minimumWindowSubstring(self, s, t):
        countT = Counter(t)
        winCount = counter()
        if (t == ""):
            return ""
        l = 0
        bestl = l
        bestr = float('inf')
        bestWindow = float('inf')
        have = 0
        need = len(countT)
        for i,r in enumerate(s):
            while have == need and countT[l] <= winCount(l):
                if (l + r -1) < bestWindow:
                    bestl = l
                    bestr = r
                    bestWindow =  r- l + 1
                l -= 1
            if have != need and countT[r] > winCount(r):
                winCount += 1
                have += 1
        return s[l:r+1] if bestWindow != float('inf') else ""