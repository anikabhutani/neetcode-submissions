# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        def helper(tree, depth):
            if not tree.left and not tree.right:
                return depth
            if not tree.left:
                return helper(tree.right, depth + 1)
            if not tree.right:
                return helper(tree.left, depth + 1)
            return max(helper(tree.left, depth + 1), helper(tree.right, depth + 1))
        
        return helper(root, 1)