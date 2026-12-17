class Solution:
    def countBits(self, n: int) -> List[int]:
        def countbits(n):
            count = 0
            while n > 0:
                if n & 1 == 1:
                    count += 1
                n = n >> 1
            return count
        
        res = [0] * (n + 1)

        for i in range(n + 1):
            res[i] = countbits(i)

        return res