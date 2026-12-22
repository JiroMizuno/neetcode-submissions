# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # use DFS and use (left < node.val < right) to maintain BST
        def recur(node, left, right):
            if not node: return True
            if not (left < node.val < right): return False
            return recur(node.left, left, node.val) and recur(node.right, node.val, right)
        
        # start with no limits effectively and build limits as dfs continues
        return recur(root, -math.inf, math.inf)

        