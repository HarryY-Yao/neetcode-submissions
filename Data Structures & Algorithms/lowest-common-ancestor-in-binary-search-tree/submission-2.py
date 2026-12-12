# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_path, q_path = set(), set()

        self.pathFinder(root, p, p_path, 0)
        self.pathFinder(root, q, q_path, 0)

        common = p_path.intersection(q_path)
        res = (root, 0)
        for node, depth in common:
            if depth > res[1]:
                res = (node, depth)
        
        return res[0]





    def pathFinder(self, root, target, path, depth):
        if root:
            depth += 1
            path.add((root, depth))
            if root.val > target.val:
                self.pathFinder(root.left, target, path, depth)
            if root.val < target.val:
                self.pathFinder(root.right, target, path, depth)

        
