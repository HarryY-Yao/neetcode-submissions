class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_length = 0
        longest_palindrome = ""
        
        for i in range(len(s)):
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                max_length = max(r - l + 1, max_length)

                if max_length == r - l + 1:
                    longest_palindrome = s[l : r + 1]
                l -= 1
                r += 1

            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                max_length = max(r - l + 1, max_length)

                if max_length == r - l + 1:
                    longest_palindrome = s[l : r + 1]
                l -= 1
                r += 1

        return longest_palindrome
