class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        
        dp = [{} for _ in range(n + 2)]
        dp[-1] = dp[-2] = {True: 0, False: 0}

        for i in range(n - 1, -1, -1):
            for buying in [True, False]:
                skip = dp[i + 1][buying]
                if buying:
                    dp[i][buying] = max(skip, dp[i + 1][False] - prices[i])
                else:
                    dp[i][buying] = max(skip, dp[i + 2][True] + prices[i]) 

        return dp[0][True]