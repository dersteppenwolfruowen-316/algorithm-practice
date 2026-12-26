class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        path = []

        def dfs(i:int, left:int):
            if left == 0:
                ans.append(path.copy())
                return
            if i == len(candidates) or left < 0:
                return
            
            dfs(i+1, left)

            path.append(candidates[i])
            dfs(i, left - candidates[i])
            path.pop()
        
        dfs(0, target)
        return ans
