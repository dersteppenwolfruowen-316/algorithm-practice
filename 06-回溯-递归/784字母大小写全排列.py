class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:

        path = []
        ans = []

        def dfs(i):
            if i == len(s):
                ans.append(''.join(path.copy()))
                return
            
            #不转变
            path.append(s[i])
            dfs(i+1)
            path.pop() #做了操作都需要撤回恢复

            #转变
            if s[i].isalpha():
                path.append(s[i].swapcase())
                dfs(i+1)
                path.pop()
        dfs(0)
        return ans
        