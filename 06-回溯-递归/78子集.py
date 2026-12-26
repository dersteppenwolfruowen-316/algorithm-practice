class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        path = []
        ans = []

        def dfs(i):
            if i == len(nums):
                ans.append(path.copy())
                return
            
            dfs(i+1)

            path.append(nums[i])
            dfs(i+1)
            path.pop()
        
        dfs(0)
        return ans
            
        