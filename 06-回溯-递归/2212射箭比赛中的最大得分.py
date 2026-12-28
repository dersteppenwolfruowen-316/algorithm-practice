class Solution:
    def maximumBobPoints(self, numArrows: int, aliceArrows: list[int]) -> list[int]:
        target = sum(aliceArrows)
        #尽量每个都正好大一个如果想要赢，输的话就是0
        path = []
        ans = []
        best = -1
        # 定义第i个区域是否赢
        def dfs(i):
            nonlocal ans, best
            if i == len(aliceArrows):
                score = sum(k for k in range(len(path)) if path[k] > 0)
                if sum(path) <= numArrows and best < score:
                    best = score
                    ans = path.copy()
                    ans[0] += numArrows - sum(path) #所有箭必须用完
                return
            
            path.append(0)
            dfs(i+1)
            path.pop()

            path.append(aliceArrows[i]+1)
            dfs(i+1)
            path.pop()

        dfs(0)
        return ans