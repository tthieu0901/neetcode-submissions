class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        dp = [[math.inf] * (amount + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = 0

        for i in range(n - 1, -1, -1):
            for target in range(amount + 1):
                dp[i][target] = min(
                    dp[i + 1][target],
                    1 + dp[i][target - coins[i]] if target - coins[i] >= 0 else math.inf
                )

        return dp[0][amount] if dp[0][amount] != math.inf else -1
