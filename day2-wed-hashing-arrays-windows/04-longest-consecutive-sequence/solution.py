Class Solution:
    def consecutiveSequence(self, nums):
        # only start counting from a sequence start
        seen = set()
        existence = set(nums)
        res = 0
        for num in nums:
            if num - 1 not in existence:
                curr_num = num
                curr_streak = 1
                
                while (curr_num + 1) in existence:
                    curr_streak += 1
                    curr_num += 1
                    res = max(curr_streak, res)
        return res
