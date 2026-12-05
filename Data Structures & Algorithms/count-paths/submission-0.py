class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        d = [(1, 0), (0, 1)]

        memo = [[-1] * n for _ in range(m)]
        memo[m - 1][n - 1] = 1
        def dfs(x, y):
            if not (0 <= x < m and 0 <= y < n):
                return 0

            if memo[x][y] != -1:
                return memo[x][y]

            total = 0
            for dx, dy in d:
                total += dfs(x + dx, y + dy)

            memo[x][y] = total
            return memo[x][y]

        return dfs(0, 0)