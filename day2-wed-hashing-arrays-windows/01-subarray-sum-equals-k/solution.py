from collections import Counter
class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # prefix sums
        hashtable = Counter([0])
        curr = 0
        res = 0
        # [1,1,1]
        # [1,2,3]
        # k = 2
        # {1:1, 1:2}
        for num in nums:
            curr += num
            if (curr - k in hashtable):
                res += hashtable[curr - k]
            hashtable[curr] += 1
        # goal is sum of subarray = p[j] - p[i] == k
        return res