# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.validateSubtree(root, float('-inf'), float('inf'))

    def validateSubtree(self, root, minimum, maximum):
        if not root:
            return True
        
        if root.val <= minimum or root.val >= maximum:
            return False

        if root.left and root.left.val >= root.val:
            return False

        if root.right and root.right.val <= root.val:
            return False

        return (self.validateSubtree(root.left, minimum, root.val) and self.validateSubtree(root.right, root.val, maximum))