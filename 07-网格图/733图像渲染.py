class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m, n = len(image), len(image[0])
        previous = image[sr][sc]
        if previous == color:          # 颜色相同，不用涂，也避免无限递归
            return image
        def dfs(i, j):
            image[i][j] = color        # 涂色，同时也是标记去过
            for x, y in (i-1,j), (i+1,j), (i,j+1), (i,j-1):
                if 0 <= x < m and 0 <= y < n and image[x][y] == previous:
                    dfs(x, y)

        dfs(sr, sc)
        return image