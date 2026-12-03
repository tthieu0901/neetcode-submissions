class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [-1] * (n + 1)
        def backtrack(n):
            if n < 0: return 0
            if n < 2: return 1
            if n == 2: return 2
            if memo[n] != -1:
                return memo[n]
            memo[n] = backtrack(n - 1) + backtrack(n - 2)
            return memo[n]

        return backtrack(n)
