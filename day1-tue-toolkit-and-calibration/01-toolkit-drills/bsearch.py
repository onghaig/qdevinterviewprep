
from typing import List

def exactMatch(arr: List[int],target: int) -> int:
    """Finds the exact index of a matching number in a list.
    Precondition: arr is sorted ascending"""
    n = len(arr) - 1
    # perform binary search 
    l = 0
    r = n 
    
    while (l <= r):
        mid = (l+r)//2
        if (arr[mid] == target):
            return mid
        if (arr[mid] > target):
            r = mid - 1
        else:
            l = mid + 1
    return -1
def upperBoundFind( arr: List[int], target) -> int:
    """First index i with arr[i] <= target. Returns len(arr) if none.
    Precondition: arr is sorted ascending."""
    l = 0
    r = len(arr)
    while (l < r):
        mid = (l + r) // 2
        if (arr[mid] <= target):
            l = mid + 1
        else:
            r = mid
    return l

def lowerBoundFind(arr: List[int], target) -> int:
    """ First index i with arr[i] < target. Returns 0 if none found.
    Arr is sorted ascending"""

    l = 0
    r = len(arr)
    while (l < r):
        mid = (l + r) // 2
        if (arr[mid] < target):
            l = mid + 1
        else:
            r = mid
    return l
def _test():
    a = []
    assert lowerBoundFind(a, 5) == 0
    assert upperBoundFind(a , 3) == 0
    a = [1,3,3,3,5]
    assert lowerBoundFind(a,1) == 0
    assert lowerBoundFind(a,3) == 1
    assert upperBoundFind(a,3) == 4
    assert upperBoundFind(a,1) == 1
    assert upperBoundFind(a,4) == 4
    assert a[exactMatch(a, 3)] == 3
    assert exactMatch(a, 4) == -1
    assert exactMatch([], 1) == -1

if __name__ == "__main__":
    _test()
    print("ok")