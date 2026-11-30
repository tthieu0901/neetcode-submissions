class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        m, n = len(grid), len(grid[0])

        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j, 0))
        while q:
            x, y, dist = q.popleft()

            for dx, dy in d:
                next_x, next_y = x + dx, y + dy
                if 0 <= next_x < m and 0 <= next_y < n:
                    if grid[next_x][next_y] == INF or dist + 1 < grid[next_x][next_y]:
                        grid[next_x][next_y] = dist + 1
                        q.append((next_x, next_y, dist + 1))
