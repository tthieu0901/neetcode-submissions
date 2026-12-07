class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)

        dp = [[0] * (amount + 1) for _ in range(n + 1)]
        for i in range(n + 1): dp[i][0] = 1

        for i in range(n - 1, -1, -1):
            for left in range(amount + 1):
                dp[i][left] = dp[i + 1][left]
                if left - coins[i] >= 0:
                    dp[i][left] += dp[i][left - coins[i]]

        return dp[0][amount]