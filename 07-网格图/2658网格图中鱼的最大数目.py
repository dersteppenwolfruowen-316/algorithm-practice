class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        def dfs(i,j):
            area = grid[i][j]
            grid[i][j] = 0
            for x, y in (i-1,j),(i+1,j),(i,j+1),(i,j-1):
                if 0 <= x < m and 0 <= y < n and grid[x][y]:
                    area += dfs(x,y)
            return area
        
        for i, row in enumerate(grid):
            for j, c in enumerate(grid[i]):
                if c != 0:
                    ans = max(ans, dfs(i,j))
        return ans