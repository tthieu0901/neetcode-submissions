class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        
        d = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def mark(x, y):
            if not (0 <= x < m and 0 <= y < n):
                return
            
            if board[x][y] != "O":
                return

            board[x][y] = "T"

            for dx, dy in d:
                mark(x + dx, y + dy)

        for i in range(m):
            if board[i][0] == "O": mark(i, 0)
            if board[i][n - 1] == "O": mark(i, n - 1)
            
        for j in range(n):
            if board[0][j] == "O": mark(0, j)
            if board[m - 1][j] == "O": mark(m - 1, j)

        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "T":
                    board[i][j] = "O"

        