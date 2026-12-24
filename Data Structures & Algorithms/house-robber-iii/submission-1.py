# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        memo = {}
        def rob(root, rob_parent_node):
            if root == None:
                return 0

            if root in memo and rob_parent_node in memo[root]:
                return memo[root][rob_parent_node]

            res = rob(root.left, False) + rob(root.right, False)
            if not rob_parent_node:
                res = max(res, root.val + rob(root.left, True) + rob(root.right, True))
            
            if root not in memo:
                memo[root] = {}
            memo[root][rob_parent_node] = res
            return res

        return rob(root, False)

