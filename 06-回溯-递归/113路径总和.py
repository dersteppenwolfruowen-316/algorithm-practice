# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        path = []
        ans = []
        def dfs(node):
            if node == None:
                return
            path.append(node.val)
            if node.left == None and node.right == None and sum(path) == targetSum:
                ans.append(path.copy())
            
            else:
                dfs(node.left)
                dfs(node.right)
            path.pop()

        dfs(root)
        return ans