class Solution:
    def punishmentNumber(self, n: int) -> int:
        #分割可以用回溯做
        path = []
        # i可能记录多次的原因是一个i可能有多种合法的分割就会被多次记录
        ans = set()
        for i in range(n+1):
    
            s = str(i*i)
            def dfs(j):
                if j == len(s):
                    if sum(path) == i:
                        ans.add(i) #集合用add
                    return
                # j处是否分割

                for k in range(j, len(s)):
                    path.append(int(s[j:k+1]))
                    dfs(k+1)
                    path.pop()
            dfs(0)
        return sum(x * x for x in ans)