# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        if p.val > q.val:
            p, q = q, p

        def recurse(root, p, q):

            if not root: return None

            if p.val <= root.val and root.val <= q.val:
                return root

            elif p.val < root.val and q.val < root.val:
                return recurse(root.left, p, q)
            
            elif p.val > root.val and q.val > root.val:
                return recurse(root.right, p, q)
        
        return recurse(root, p, q)

            
