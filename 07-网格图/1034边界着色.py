class Solution:
    def colorBorder(self, grid: list[list[int]], row: int, col: int, color: int) -> list[list[int]]:    
        m, n = len(grid), len(grid[0])
        visited = set()
        previous = grid[row][col]
        border = []

        def dfs(i,j):
            visited.add((i,j))
            is_border = False
            for x,y in (i-1,j),(i+1,j),(i,j-1),(i,j+1):
                if not(0 <= x < m and 0 <= y < n) or grid[x][y] != previous: #邻居出界代表在自己是边界
                    is_border = True
                elif (x,y) not in visited: #同色且没有去过，继续去
                    dfs(x,y)       
            if is_border == True:
                border.append((i,j))


        dfs(row,col)
        for x,y in border:
            grid[x][y] = color # 统一着色
        
        return grid