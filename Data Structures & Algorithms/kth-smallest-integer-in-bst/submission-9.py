# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        self.dfs(root, res, k)
        return res.pop().val

    
    def dfs(self, root, arr, k):
        if not root:
            return

        if len(arr) == k:
            return

        self.dfs(root.left, arr, k)
        if len(arr) < k:
            arr.append(root)
        self.dfs(root.right, arr, k)