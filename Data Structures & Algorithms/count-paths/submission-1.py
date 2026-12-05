class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        d = [(1, 0), (0, 1)]

        dp = [[0] * n for _ in range(m)]
        dp[m - 1][n - 1] = 1

        for i in range(m - 1, -1, - 1):
            for j in range(n - 1, -1, -1):
                for dx, dy in d:
                    if i + dx < m and j + dy < n:
                        dp[i][j] += dp[i + dx][j + dy]

        return dp[0][0]