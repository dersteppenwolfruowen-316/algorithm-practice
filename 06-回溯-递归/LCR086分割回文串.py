class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        ans = []
        n = len(s)

        # 是否分割
        def dfs(i):
            if i == n:
                ans.append(path.copy())
                return
            for k in range(i,n):
                t = s[i:k+1]
                if t == t[::-1]:
                    path.append(t)
                    dfs(k+1)
                    path.pop()

        dfs(0)
        return ans