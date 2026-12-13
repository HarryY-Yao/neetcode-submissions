class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(res, currSum, curr, i):
            nonlocal nums, target

            if currSum > target:
                return

            if currSum == target:
                res.append(curr)

            for j in range(i, len(nums)):
                newCurr = curr.copy()
                newCurr.append(nums[j])
                dfs(res, currSum + nums[j], newCurr, j)
            
        dfs(res, 0, [], 0)
        return res
