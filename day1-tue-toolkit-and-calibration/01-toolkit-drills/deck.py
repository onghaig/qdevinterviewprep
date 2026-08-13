from collections import deque

def slidingWindow(arr,k):
    d = deque()
    total = 0
    out = []
    for x in arr:
        d.append(x)
        total += x
        if (len(d) > k):
            temp = d.popleft()
            total -= temp
        if len(d) == k:
            out.append(total) #what we want to compute
    return out


# lets compute window sums
def _test():
    assert slidingWindow([1,2,3,4,5], 3) == [6,9,12]

if __name__ == "__main__":
    _test()
    print("workslol")