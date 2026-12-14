class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}
        
        def helper(nums, i):
            if len(nums) == 0:
                return 0
        
            if len(nums) == 1:
                return nums[0]

            if i in cache:
                return cache[i]
            
            
            max_amt = max(helper([nums[0]], i) + helper(nums[2:], i + 2), helper(nums[1:], i + 1))
            cache[i] = max_amt
            return max_amt

        return helper(nums, 0)