class Solution:
    def reverseBits(self, n: int) -> int:
        s = deque()

        while n > 0:
            if n & 1:
                s.append(1)
            else:
                s.append(0)
            n = n >> 1

        while len(s) < 32:
            s.append(0)

        res = 0
        exp = len(s) - 1
        print(exp)

        while exp > -1:
            res += s.popleft() * (2 ** exp)
            exp -= 1

        return res