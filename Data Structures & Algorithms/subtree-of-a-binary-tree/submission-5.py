# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        return self.dfs(root, subRoot)

    def compare(self, p, q):
        arr1 = []
        arr2 = []

        q1 = deque()
        q2 = deque()

        if p and q:
            q1.append(p)
            q2.append(q)

        while q1:
            curr = q1.popleft()
            if curr:
                arr1.append(curr.val)
                q1.append(curr.left)
                q1.append(curr.right)
            else:
                arr1.append(None)

        while q2:
            curr = q2.popleft()
            if curr:
                arr2.append(curr.val)
                q2.append(curr.left)
                q2.append(curr.right)
            else:
                arr2.append(None)
        
        return arr1 == arr2

    def dfs(self, root, subTree):
        if not root:
            return False
        
        containsSubTree = False
        
        if (root.val == subTree.val):
            containsSubTree = self.compare(root, subTree)
            if containsSubTree:
                return True
        
        return self.dfs(root.left, subTree) or self.dfs(root.right, subTree) or containsSubTree



