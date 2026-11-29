class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)
        dp[n] = True

        for idx in range(n - 1, -1, -1):
            word = ""
            for i in range(idx, n):
                word += s[i]
                if word in wordDict and dp[i + 1]:
                    dp[idx] = True
                    break
        
        return dp[0]

            