import random, math
class IDGR01:
    def __init__(self):
        self.dict = {}
        self.arr = []
    def insert(self,val):
        if (val in self.dict):
            return False
        self.dict[val] = len(self.arr)
        self.arr.append(val)
        return True
    def remove(self,val):
        if (val not in self.dict):
            return False
        pos = self.dict[val]
        last = self.arr[-1]        # swap element at pos and poslast
        self.dict[last] = pos
        self.arr[pos] = last
        self.arr.pop()
        del self.dict[val]
        return True
    def getRandom(self):
        return random.choice(self.arr)
def _test():
    s = IDGR01()
    assert s.insert(1) is True
    assert s.insert(1) is False
    assert s.remove(2) is False
    assert s.remove(1) is True
    s.insert(5)
    assert s.getRandom() == 5

    s = IDGR01()
    s.insert(1)
    assert s.remove(1) is True      # only element — the edge case
    assert s.arr == []
    assert s.dict == {}

if __name__ == "__main__":
    _test()
    print("a okay")