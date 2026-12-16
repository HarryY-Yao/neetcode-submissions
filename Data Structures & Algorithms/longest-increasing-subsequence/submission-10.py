class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        maximums = [1] * len(nums)

        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    maximums[i] = max(maximums[j] + 1, maximums[i])

        return max(maximums)