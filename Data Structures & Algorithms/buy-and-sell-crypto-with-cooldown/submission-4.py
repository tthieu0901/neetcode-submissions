class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        
        dp = [[0] * (n + 1) for _ in range(n + 2)]
        for i in range(n - 1, -1, -1):
            dp[i][-1] = max(dp[i + 1][-1], dp[i + 1][i])
            for buyIdx in range(n):
                dp[i][buyIdx] = max(dp[i + 1][buyIdx], prices[i] - prices[buyIdx] + dp[i + 2][-1])
        
        return dp[0][-1]

        