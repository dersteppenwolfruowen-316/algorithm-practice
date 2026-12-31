class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        t = min(m,n)

        f = [[0] * (n + 1) for _ in range(m + 1)]   # 多一行一列 0，不用判断边界
        best = 0

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == '1':             # 是字符串 '1'，不是数字 1
                    f[i+1][j+1] = min(f[i+1][j], f[i][j+1], f[i][j]) + 1
                    best = max(best, f[i+1][j+1])

        return best * best                          # 题目要的是面积
