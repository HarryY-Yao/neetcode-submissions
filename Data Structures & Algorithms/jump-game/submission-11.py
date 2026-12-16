class Solution:
    def canJump(self, nums: List[int]) -> bool:
        furthest = 0
        reached = set()
        reached.add(0)

        for i in range(len(nums) - 1):
            if max(reached) < i:
                return False
            furthest = max(furthest, nums[i] + i)
            reached.add(furthest)

        return furthest >= len(nums) - 1