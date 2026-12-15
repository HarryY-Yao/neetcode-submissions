class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}
        
        def dfs(rem):
            if rem == 0:
                return 0

            if rem < 0:
                return float('inf')

            if rem in dp:
                return dp[rem]

            fewest = float('inf')
            for coin in coins:
                fewest = min(1 + dfs(rem - coin), fewest)

            dp[rem] = fewest
            return fewest

        res = dfs(amount)
        return res if res != float('inf') else -1
            
            
            

            
            

            
