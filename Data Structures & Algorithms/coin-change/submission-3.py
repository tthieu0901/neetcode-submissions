class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        memo = [[None] * (amount + 1) for _ in range(n)]
        def backtrack(idx, target):
            if target == 0:
                return 0

            if target < 0:
                return math.inf
            
            if idx >= n:
                return math.inf

            if memo[idx][target] != None:
                return memo[idx][target]

            memo[idx][target] = min(
                backtrack(idx + 1, target),
                1 + backtrack(idx, target - coins[idx])
            )
            return memo[idx][target]
            
        res = backtrack(0, amount)
        return -1 if res == math.inf else res