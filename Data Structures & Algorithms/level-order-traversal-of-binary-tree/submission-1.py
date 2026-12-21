# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import defaultdict

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def recur(root, depth, diction):
            if root is None: return
            diction[depth].append(root.val)
            if root.left: recur(root.left, depth+1, diction)
            if root.right: recur(root.right, depth+1, diction)
        
        freq = defaultdict(list)
        recur(root, 0, freq)
        # res = []
        # for i in list(freq.values()):
        #     res.append(sorted(i))
        return list(freq.values())
        