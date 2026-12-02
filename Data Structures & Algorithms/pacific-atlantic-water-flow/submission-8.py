class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        pacifics = [[False] * n for _ in range(m)]
        atlantics = [[False] * n for _ in range(m)]

        d = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def dfs(x, y, visit, prevHeight):
            if not (0 <= x < m and 0 <= y < n):
                return
            
            if heights[x][y] < prevHeight:
                return

            if visit[x][y] == True:
                return
             
            visit[x][y] = True 

            for dx, dy in d:
                dfs(x + dx, y + dy, visit, heights[x][y])
                    

        for j in range(n):
            dfs(0, j, pacifics, 0)
            dfs(m - 1, j, atlantics, 0)

        for i in range(m):
            dfs(i, 0, pacifics, 0)
            dfs(i, n - 1, atlantics, 0)
        
        res = []
        for i in range(m):
            for j in range(n):
                if atlantics[i][j] and pacifics[i][j]:
                    res.append([i, j])

        return res


            