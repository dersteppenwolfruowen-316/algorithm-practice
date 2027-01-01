class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        # 先从四条边上的 1 出发，把能连到边界的陆地全部标成 2，剩下的 1 就是答案。
        m, n = len(grid), len(grid[0])
        def dfs(i,j):
            if not(0 <= i < m and 0 <= j < n) or grid[i][j] != 1:
                return
            grid[i][j] = 2
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)

        for x in range(m):
            dfs(x,0)
            dfs(x,n-1) #是下标
        for y in range(n):
            dfs(0,y)
            dfs(m-1,y)

        return sum(row.count(1) for row in grid)     

        