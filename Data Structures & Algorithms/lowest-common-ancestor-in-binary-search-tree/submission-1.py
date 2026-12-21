# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # check if the current node is the one to compare
        def checkEqual(root,p,q):
            if not root: return False
            elif root == p or root == q: return True
            return checkEqual(root.right,p,q) or checkEqual(root.left,p,q)

        def getAns(root,p,q):
            # base case of nothing when root is None
            if not root: return None

            # check all combinations
            curr = root == p or root == q # account for own node being a LCS
            left = checkEqual(root.left,p,q)
            right = checkEqual(root.right,p,q)
            if (curr and left) or (curr and right) or (left and right):
                return root

            # go deeper if it doesnt work
            left = getAns(root.left,p,q)
            right = getAns(root.right,p,q)
            if not left:
                return right
            return left

        return getAns(root,p,q)

            
        