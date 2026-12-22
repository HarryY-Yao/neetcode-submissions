class Solution:
    def jump(self, nums: List[int]) -> int:
        furthest = [0] * len(nums)
        reachable_from = [-1] * len(nums)
        reachable_from[0] = 0
        
        for i in range(len(nums)):
            furthest[i] = nums[i] + i
            for j in range(i + 1, min(furthest[i] + 1, len(nums))):
                if reachable_from[j] == -1:
                    reachable_from[j] = i          

        shortest = 0
        i = len(reachable_from) - 1
        while i > 0:
            i = reachable_from[i]
            shortest += 1

        return shortest


