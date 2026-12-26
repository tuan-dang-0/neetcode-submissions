# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def recurse(root, currMax):

            if not root: return 0

            totalGood = (recurse(root.left, max(currMax, root.val))
            + recurse(root.right, max(currMax, root.val)))

            if root.val >= currMax:
                totalGood += 1
            
            return totalGood
        
        return recurse(root, -101)
