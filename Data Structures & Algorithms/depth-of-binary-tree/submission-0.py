# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def wow(root):
            if not root:
                return 0
            if not root.right and not root.left: return 1
            r = l = 0
            if root.right: r = wow(root.right)+1
            if root.left: l = wow(root.left)+1
            return max(r, l)
        return wow(root)
        