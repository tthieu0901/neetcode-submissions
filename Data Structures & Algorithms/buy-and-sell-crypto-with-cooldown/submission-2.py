class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        
        dp = [[0] * (n + 1) for _ in range(n + 2)]
        for i in range(n - 1, -1, -1):
            for buyIdx in range(n - 1, -2, -1):
                dp[i][buyIdx] = dp[i + 1][buyIdx]
                if buyIdx == -1:
                    dp[i][buyIdx] = max(dp[i][buyIdx], dp[i + 1][i])
                else:
                    dp[i][buyIdx] = max(dp[i][buyIdx], prices[i] - prices[buyIdx] + dp[i + 2][-1])
        
        return dp[0][-1]

        