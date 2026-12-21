# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def recurse(root):

            if not root: return (True, 0)

            leftBalanced, leftHeight = recurse(root.left)
            rightBalanced, rightHeight = recurse(root.right)

            balanced = leftBalanced and rightBalanced and abs(rightHeight - leftHeight) <= 1

            height = 1 + max(leftHeight, rightHeight)

            return (balanced, height)
        
        return recurse(root)[0]