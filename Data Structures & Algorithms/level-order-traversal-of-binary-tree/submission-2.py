# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        if not root:
            return res

        q = deque()
        q.append(root)

        while q:
            currLevel = []
            for i in range(len(q)):
                curr = q.popleft()
                if curr:
                    currLevel.append(curr.val)
                    q.append(curr.left)
                    q.append(curr.right)
            if currLevel:
                res.append(currLevel)

        return res