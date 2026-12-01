# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #use dfs
        #helper function keeps track of largest seen value in tree
        #if curr val > curr max val, return 1 + dfs call
        #else return just the dfs call
        def dfs(tree, currMax):
            if not tree:
                return 0
            
            result = 0
            if tree.val >= currMax:
                result = 1
            currMax = max(tree.val, currMax)
            result += dfs(tree.left, currMax)
            result += dfs(tree.right, currMax)

            return result
        
        return dfs(root, root.val)