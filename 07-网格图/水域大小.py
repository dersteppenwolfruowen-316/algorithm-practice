class Solution:
    def pondSizes(self, land: List[List[int]]) -> List[int]:
        m, n = len(land), len(land[0])
        ans = []
        def dfs(i,j):
            area = 1
            land[i][j] = 1
            #这题斜对角线也合法
            for x,y in (i-1,j), (i+1,j),(i,j+1),(i,j-1),(i-1,j-1),(i+1,j+1),(i-1,j+1),(i+1,j-1):
                if 0 <= x < m and 0 <= y < n and land[x][y]==0:
                    area += dfs(x,y)
            return area
        
        for i, row in enumerate(land):
            for j, c in enumerate(land[i]):
                if c == 0:
                    ans.append(dfs(i,j))
        
        ans.sort()
        return ans