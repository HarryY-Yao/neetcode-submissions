class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        
        for i in range(len(nums)):
            nums_j = target - nums[i]
            if nums_j in seen:
                return [seen[nums_j], i]
            
            seen[nums[i]] = i