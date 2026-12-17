class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        real = sum(nums)
        expected = (len(nums) * (len(nums) + 1)) // 2

        return expected - real

