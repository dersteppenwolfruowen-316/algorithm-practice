class Solution:
    def perfectMenu(self, materials: List[int], cookbooks: List[List[int]], attribute: List[List[int]], limit: int) -> int:
        path = []
        ans = []
        def dfs(i,full,mat):
            if i == len(cookbooks):
                if full >= limit:
                    ans.append(sum(path))
                return
            #选第i种料理
            if all(cookbooks[i][j] <= mat[j] for j in range(5)):
                path.append(attribute[i][0])
                new_mat = [mat[j] - cookbooks[i][j] for j in range(5)]
                dfs(i+1, full+attribute[i][1],new_mat)
                path.pop()


            #不选
            dfs(i+1,full,mat)
        dfs(0,0,materials)
        return max(ans,default=-1)
