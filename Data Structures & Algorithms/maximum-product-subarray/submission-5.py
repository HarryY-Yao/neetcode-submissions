class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mini = [0] * len(nums)
        maxi = [0] * len(nums)

        mini[0] = maxi[0] = nums[0]

        for i in range(1, len(nums)):
            curr = nums[i]
            if nums[i] >= 0:
                maxi[i] = max(curr, maxi[i - 1] * curr)
                mini[i] = min(curr, mini[i - 1] * curr)
            else:
                maxi[i] = max(curr, mini[i - 1] * curr)
                mini[i] = min(curr, maxi[i - 1] * curr)

        return max(maxi)