class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = l = 0
        window = {}

        for r in range(len(s)):
            if s[r] in window:
                for c in s[l:window[s[r]]]:
                    window.pop(c)
                
                l = window[s[r]] + 1
            
            window[s[r]] = r
            length = r - l + 1
            max_length = max(length, max_length)


        return max_length
