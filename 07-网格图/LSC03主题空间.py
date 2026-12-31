class Solution:
    def largestArea(self, grid: List[str]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        g = [[int(c) for c in row] for row in grid]
                    
        def dfs(i,j,color):
            nonlocal valid
            area = 1
            g[i][j] = -1
            for x, y in (i-1,j),(i+1,j),(i,j+1),(i,j-1):
                if not (0 <= x < m and 0 <= y < n) or g[x][y] == 0:
                    valid = False #不与走廊相邻
                elif g[x][y] == color:
                    area += dfs(x, y, color)
            return area
        
        # 必须相同颜色（主题）才能算面积且不和走廊相连
        
        for i, row in enumerate(g):
            for j, c in enumerate(g[i]):
                if c > 0:
                    valid = True #先判断合法再更新area
                    area = dfs(i,j,c)
                    if valid:
                        ans = max(ans, area)
        return ans