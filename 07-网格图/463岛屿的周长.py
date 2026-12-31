class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        #计算周围有水同时有相连的格子数量
        m,n = len(grid), len(grid[0])
        # 只要下个格子邻接水域，周长就加一
        def dfs(i,j):
            length = 0
            grid[i][j] = 2
            for x,y in (i-1,j),(i+1,j),(i,j+1),(i,j-1):
                if not(0 <= x < m and 0 <= y < n) or grid[x][y] == 0: # 越界或是水，因为边界外都是水
                    length +=1
                elif grid[x][y] == 1:
                    length += dfs(x,y)
            return length
        
        for i, row in enumerate(grid):
            for j, c in enumerate(grid[i]):
                if c == 1:
                    return dfs(i,j)