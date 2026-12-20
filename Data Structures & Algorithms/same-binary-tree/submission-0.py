# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        def recur(p, q):
            if not p and not q:
                return True
            elif not p or not q:
                return False
            else:
                if p.val == q.val and recur(p.right, q.right) and recur(p.left, q.left):
                    return True
                return False
        
        return recur(p,q)
        