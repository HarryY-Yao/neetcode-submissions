class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        num_set = set(nums)
        starters = []

        for n in nums:
            if n - 1 not in num_set:
                starters.append(n)
        
        for n in starters:
            length = 0
            while n in num_set:
                length += 1
                max_length = max(length, max_length)
                n += 1
        
        return max_length