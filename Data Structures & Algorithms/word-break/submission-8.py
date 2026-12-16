class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = {}
        def dfs(s):
            if len(s) == 0:
                return True

            if s in dp:
                return dp[s]

            for word in wordDict:
                i = len(word)
                if i <= len(s):
                    if word == s[:i]:
                        if dfs(s[i:]): return True

            dp[s] = False
            return False

        return dfs(s)
            