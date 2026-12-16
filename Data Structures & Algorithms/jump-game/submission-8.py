class Solution:
    def canJump(self, nums: List[int]) -> bool:
        dp = {}
        
        def dfs(i):
            if i == len(nums) - 1:
                return True

            if i > len(nums):
                return False

            if nums[i] == 0:
                return False

            if i in dp:
                return dp[i]

            for j in range(1, nums[i] + 1):
                if dfs(i + j): return True

            dp[i] = False
            return False

        return dfs(0)
