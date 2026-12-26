class Solution:
    def maximumRows(self, matrix: List[List[int]], numSelect: int) -> int:
        m, n = len(matrix), len(matrix[0])
        path = [[] for _ in range(m)] 
        ans = []
        def dfs(i):
            # 一行中所有1都被选中，则覆盖
            if i == n:
                if len(path[0]) == numSelect: #恰好选中那么多列
                    k = 0
                    for x in range(len(matrix)):
                        if sum(path[x]) == sum(matrix[x]):
                            k += 1
                    ans.append(k)
                return
            # 选这一列
            for j in range(m):
                path[j].append(matrix[j][i])
            dfs(i+1)
            for j in range(m):                     # 每一行都要恢复
                path[j].pop()

            # 不选
            dfs(i+1)

        dfs(0)
        return max(ans, default = -1)