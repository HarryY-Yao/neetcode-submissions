class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res, prefix, suffix = [], [], []

        product = 1
        for i in range(len(nums)):
            prefix.append(product)
            product *= nums[i]

        product = 1
        for i in range(len(nums) - 1, -1, -1):
            suffix.append(product)
            product *= nums[i]

        for i in range(len(nums)):
            j = len(suffix) - i - 1
            res.append(prefix[i] * suffix[j])
        
        return res