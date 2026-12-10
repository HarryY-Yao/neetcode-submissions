class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        s = s.lower()

        while l < r:
            while not self.isAlphanumeric(s[l]) and l < r:
                l += 1
            while not self.isAlphanumeric(s[r]) and r > l:
                r -= 1
            if (s[l] != s[r]):
                return False
            l += 1
            r -= 1

        return True
            
        

    def isAlphanumeric(self, c):
        if (ord('a') <= ord(c) <= ord('z') or
            ord('0') <= ord(c) <= ord('9')):
            return True
        
        return False