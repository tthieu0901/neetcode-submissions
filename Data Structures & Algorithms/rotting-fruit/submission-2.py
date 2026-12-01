class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()

        total = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] != 0:
                    total += 1

                if grid[i][j] == 2:
                    q.append((i, j))

        d = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        time = -1
        while q:
            total -= len(q)
            time += 1
            for i in range(len(q)):
                x, y = q.popleft()

                for dx, dy in d:
                    next_x, next_y = dx + x, dy + y
                    if 0 <= next_x < len(grid) and 0 <= next_y < len(grid[0]) and grid[next_x][next_y] == 1:
                        grid[next_x][next_y] = 2
                        q.append((next_x, next_y))
        if time == -1 and total == 0: return 0
        return -1 if total > 0 else time

