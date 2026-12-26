class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        mapping = {'1':'', '2':'abc', '3':'def', '4':'ghi', '5':'jkl', '6':'mno', '7':'pqrs', '8':'tuv', '9':'wxyz'}

        path = []
        ans = []

        def dfs(i):
            if i == len(digits):
                ans.append(''.join(path.copy()))
                return
            if int(digits[i]) in [2,3,4,5,6,8]:
                for x in range(3):
                    path.append(mapping[digits[i]][x])
                    dfs(i+1)
                    path.pop()
            else:
                for x in range(4):
                    path.append(mapping[digits[i]][x])
                    dfs(i+1)
                    path.pop()
            
        dfs(0)
        return ans