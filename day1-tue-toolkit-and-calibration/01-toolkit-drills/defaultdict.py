from collections import defaultdict, Counter

dictOfLists = defaultdict(list)

# each time we add something to the list, it will be a list
x=6
y=7
dictOfLists[x].append(y)
# for example
# {6 : [7]}
print(dictOfLists)

# to count the number of times something appears in a list
# we can do 
arr = [1,2,2,3,3,3]
frequencyTable = Counter(arr)
assert frequencyTable[1] == 1
assert frequencyTable[2] == 2
assert frequencyTable[3] == 3


# sorting with key=
people = [("alice", 30), ("bob", 25), ("carol", 30), ("dave", 25)]
# sort by age descending, then name ascending
assert sorted(people, key=lambda p: (-p[1],p[0])) == [("alice", 30), ("carol", 30), ("bob", 25), ("dave", 25)]



# custom comparator functools.cmp_to_key
from functools import cmp_to_key
def compare(a,b):
    if a[1] != b[1]:
        return b[1] - a[1]
    return -1 if a[0] < b[0] else 1
sorted(people, key=cmp_to_key(compare))

words = ["banana", "kiwi", "apple", "fig"]
orders = [("AAPL", 150, 10), ("MSFT", 150, 3), ("GOOG", 99, 7)]

# 1. sort by length, shortest first
assert sorted(words, key=len) == ["fig", "kiwi", "apple", "banana"]

# 2. sort alphabetically, but ignore the first letter
assert sorted(words, key=lambda word : word[1:]) == ["banana", "fig", "kiwi", "apple"]

# 3. longest word
assert max(words, key=len) == "banana"

# 4. orders by price descending, then quantity ascending
assert sorted(orders, key=lambda p : (-p[1],p[2])) == [("MSFT", 150, 3), ("AAPL", 150, 10), ("GOOG", 99, 7)]


def comparelengthdescending(a,b):
    an = len(a)
    bn = len(b)
    if (an > bn):
        return -1
    elif(an == bn):
        return 0
    else:
        return 1
# 5. words by length descending — without reverse=True, without negation
assert sorted(words, key=cmp_to_key(comparelengthdescending)) == ["banana", "apple", "kiwi", "fig"]