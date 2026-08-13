import heapq

a = [10,12,135,13,13,13413,126,14,123,123]
heapq.heapify(a)
print("heapified",a)
heapq.heappush(a,5)
print("added 5",a)
# get min element
min = a[0] 
print(min)
min = heapq.heappop(a)
print("should equal", min)

# heap with tuple keys
# let priority be represented as (priority, item)

class Task:
    def __init__(self,name):
        self.name = name 
    def __lt__(self, other):
        return self.name < other.name
    def __repr__(self):
        return f"Task({self.name})"
priorityheap = []
heapq.heappush(priorityheap,(1,Task("a")))
heapq.heappush(priorityheap,(1,Task("b")))
print(priorityheap)

# lazy-deletion (dont delete, just mark stale and then skip)

class TaskQueue:
    def __init__(self):
        self._heap = []
        self._entries = {}
        # shape of entry : [priority, count, valid or not]
        # is it valid or not
        self._counter = itertools.count()
    def remove(self,name):
        entry = self._entries.pop(name)
        entry[2] = None
    def add(self,name, priority):
        if (name in self._entries):
            # we need to update the entry
            self.remove(name)
        self._entries[name] = [priority, next(self._counter), name]
        heapq.heappush(self._heap, self._entries[name])
    def pop(self):
        if not(self._heap):
            raise KeyError("pop from empty queue")
        out = heapq.heappop(self._heap)
        if (out[2] is not None):
            del self._entries[out[2]]
            out = self.pop()
        return out[2]

        

if __name__ == "__main__":
    print("running in main")