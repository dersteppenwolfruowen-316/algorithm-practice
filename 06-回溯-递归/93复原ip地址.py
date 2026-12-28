class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        path = []
        ans = []
        def dfs(i,split):
            if i == len(s):
                if split == 4:
                    ans.append('.'.join(path))
                return
            
            for k in range(i, len(s)):
                t = s[i:k+1]
                if 0 <= int(t) <= 255 and split < 4 and (t == '0' or t[0] != '0'): #所有条件放在回溯而非边界，因为是每个元素都要保证的条件
                    path.append(t)
                    dfs(k+1, split + 1)
                    path.pop()
            
            
        dfs(0,0)
        return ans