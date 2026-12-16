class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = {}
        
        best = 0     
        def dfs(i):
            if i <= 0:
                return 1

            if i in dp:
                return dp[i]

            longest = 1
            for j in range(i - 1, -1, -1):
                if nums[j] < nums[i]:
                    dp[j] = dfs(j)
                    longest = max(longest, 1 + dp[j])

            return longest

        for i in range(len(nums)):
            best = max(best, dfs(i))

        return best