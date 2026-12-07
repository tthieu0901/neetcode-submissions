class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)

        memo = [[-1] * (amount + 1) for _ in range(n)]
        def backtrack(idx, left):
            if left == 0:
                return 1
            
            if left < 0 or idx == n:
                return 0

            if memo[idx][left] != -1:
                return memo[idx][left]

            skip = backtrack(idx + 1, left)
            take = backtrack(idx, left - coins[idx])

            memo[idx][left] = skip + take
            return memo[idx][left]

        return backtrack(0, amount)