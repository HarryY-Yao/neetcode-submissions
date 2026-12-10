class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = l = 0
        window = set()

        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l += 1
            
            window.add(s[r])
            length = r - l + 1
            max_length = max(length, max_length)


        return max_length
