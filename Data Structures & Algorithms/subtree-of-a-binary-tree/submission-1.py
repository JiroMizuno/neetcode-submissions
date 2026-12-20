# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # check if p and q are equal trees
        def recur(p, q):
            if not p and not q:
                return True
            elif not p or not q:
                return False
            elif p.val == q.val and recur(p.right, q.right) and recur(p.left, q.left):
                return True
            return False
        
        # start recur if there's a possibility it could work
        def startRecur(root, subroot):
            if not subroot: return True
            elif not root: return False
            elif root and root.val == subroot.val:
                return startRecur(root.right, subroot) or startRecur(root.left, subroot) \
                or recur(root, subroot) # check if subroot is good if vals are similar
            return startRecur(root.right, subroot) or startRecur(root.left, subroot)
        
        return startRecur(root, subRoot)
        