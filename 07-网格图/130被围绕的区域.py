class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m, n = len(board), len(board[0])
        # 标记所有与边界相连的O，重点是从边界出发
        def dfs(i,j):
            if i<0 or i>=m or j<0 or j >= n or board[i][j] != "O":
                return
            board[i][j] = "#"
            for x, y in (i+1,j),(i-1,j),(i,j+1),(i,j-1):
                dfs(x,y)
        
        for i in range(m):
            dfs(i,0)
            dfs(i,n-1)
        for j in range(n):
            dfs(0,j)
            dfs(m-1,j)
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "#":
                    board[i][j] = "O"
