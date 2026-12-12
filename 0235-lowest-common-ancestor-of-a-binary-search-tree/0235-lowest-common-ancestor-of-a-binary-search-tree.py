# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        curr = root
        
        while curr:
            # If both nodes are in the left subtree
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # If both nodes are in the right subtree
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            # Split point found (one left, one right, or curr is p or q)
            else:
                return curr