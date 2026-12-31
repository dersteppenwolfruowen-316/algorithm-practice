class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        def dfs(i:int,j:int) -> int:
            area = 1
            grid[i][j] = 2
            for x, y in (i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j):  # 左右上下
                if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                    # 把统计岛屿面积的任务交给其他人去处理，自己只需累加其他人统计出来的岛屿面积
                    area += dfs(x, y)
            return area
        for i, row in enumerate(grid):
            for j, c in enumerate(grid[i]):
                if c == 1:
                    ans = max(ans, dfs(i,j))
        

        return ans