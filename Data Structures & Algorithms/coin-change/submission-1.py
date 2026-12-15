class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}
        
        def dfs(amt, i):
            if i >= len(coins):
                return float("inf")

            if amt > amount:
                return float("inf")

            if (amt, i) in dp:
                return dp[(amt, i)]

            if amt == amount:
                return 0

            left = dfs(amt, i + 1)

            newAmt = amt + coins[i]

            right = 1 + dfs(newAmt, i)
            
            dp[(amt, i)] = min(left, right)
            return min(left, right)
        
        
        res = dfs(0, 0)
        if res == float('inf'):
            return -1
        else:
            return res

            
