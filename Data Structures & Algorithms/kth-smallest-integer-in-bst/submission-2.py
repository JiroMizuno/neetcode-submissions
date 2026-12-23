# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # have global array to keep track of all nodes
        comp_arr = []

        # traverse in order and get the k idx
        def dfs(node):
            if not node: return
            dfs(node.left)
            comp_arr.append(node.val)
            # if len(comp_arr) >= k: return # terminate early if array is at k len
            dfs(node.right)
        
        dfs(root)
        return comp_arr[k-1]