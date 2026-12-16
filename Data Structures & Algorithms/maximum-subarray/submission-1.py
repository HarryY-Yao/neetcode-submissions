class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = l = 0
        bestSum = float('-inf')


        for r in range(len(nums)):
            if currSum < 0:
                while l < r:
                    currSum -= nums[l]
                    l += 1
            currSum += nums[r]
            bestSum = max(currSum, bestSum)

        return bestSum