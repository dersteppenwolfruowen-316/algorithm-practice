# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        path = []
        ans = []
        def dfs(node):
            if node == None:
                return
            path.append(str(node.val))  #每次进来都要加上自己的值    
            
            if node.left == None and node.right == None:
                ans.append('->'.join(path)) # 记录答案在ans，不需要return
            else:
                dfs(node.left)
                dfs(node.right)
            path.pop()
        dfs(root)
        return ans
