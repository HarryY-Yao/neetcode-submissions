class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = {}
        max_length = 0
        l = 0

        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1
            length = r - l + 1
            if (length - max(window.values()) > k):
                window[s[l]] -= 1
                l += 1
                length -= 1
            
            max_length = max(length, max_length)

        return max_length

            