# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        

        def recurse(root):

            if not root: return (0, 0)

            heightL, diameterL = recurse(root.left)

            heightR, diameterR = recurse(root.right)

            maxHeight, maxDiameter = max(heightL, heightR), max(diameterL, diameterR, heightL + heightR)

            return (1 + maxHeight, maxDiameter)
        
        return recurse(root)[1]