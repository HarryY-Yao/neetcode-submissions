class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        seen = set()


        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
            while (l < r):
                total = nums[i] + nums[l] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    if (nums[i], nums[l], nums[r]) not in seen:
                        res.append([nums[i], nums[l], nums[r]])
                    seen.add((nums[i], nums[l], nums[r]))
                    l += 1
        
        return res
            