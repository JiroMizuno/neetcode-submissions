# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None: return None
        def wow(root):
            if not root: return None
            if root.left: root.left = wow(root.left)
            if root.right: root.right = wow(root.right)
            temp = root.left
            root.left = root.right
            root.right = temp
            return root
        return wow(root)
        