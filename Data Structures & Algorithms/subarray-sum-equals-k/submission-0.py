class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_map = {}
        prefix_map[0] = 1
        curr_sum = 0
        res = 0
        
        for i in range(len(nums)):
            curr_sum += nums[i]
            if curr_sum - k in prefix_map:
                res += prefix_map[curr_sum - k]
            prefix_map[curr_sum] = prefix_map.get(curr_sum, 0) + 1

            
        return res