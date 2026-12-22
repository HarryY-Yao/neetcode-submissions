class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        
        divider = 1
        while x >= 10 * divider:
            divider *= 10
        

        while x:
            if x % 10 == x // divider:
                x = (x % divider) // 10
                divider /= 100
            else:
                return False
        
        return True
        