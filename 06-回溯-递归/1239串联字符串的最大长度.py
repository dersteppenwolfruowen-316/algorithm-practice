class Solution:
    def maxLength(self, arr: List[str]) -> int:
        path = []
        ans = []
        def dfs(i):
            if i == len(arr):
                s = ''.join(path)
                if len(set(s)) == len(s):   # 没有重复字符才记录
                    ans.append(s)
                return
            
            dfs(i+1)

            path.append(arr[i])
            dfs(i+1)
            path.pop()
        
        dfs(0)
        return max(len(ans[k]) for k in range(len(ans)))