# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        memo = {}
        def rob(root):
            if root == None:
                return 0

            if root in memo:
                return memo[root]

            not_get = rob(root.left) + rob(root.right)

            get = root.val
            if root.left: get += rob(root.left.left) + rob(root.left.right)
            if root.right: get += rob(root.right.left) + rob(root.right.right)
            
            memo[root] = max(not_get, get)
            return memo[root]

        return rob(root)

