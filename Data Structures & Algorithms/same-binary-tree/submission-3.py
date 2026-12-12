# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        a1, a2 = [], []

        self.dfs(p, a1)
        self.dfs(q, a2)

        print(a1)
        print(a2)
        return a1 == a2

    def dfs(self, root, arr):
        if not root:
            arr.append(None)
            return
        
        arr.append(root.val)
        self.dfs(root.left, arr)
        self.dfs(root.right, arr)