"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
  
        clone_map = {}

        def bfs(node, clone_map):
            q = deque()
            q.append(node)
            root_clone = Node(node.val)
            clone_map[node] = root_clone

            while q:
                for i in range(len(q)):
                    curr = q.popleft()
                    cloned = clone_map[curr]
                    for neighbor in curr.neighbors:
                        if neighbor not in clone_map:
                            clone = Node(neighbor.val)
                            clone_map[neighbor] = clone
                            q.append(neighbor)
                        else:
                            clone = clone_map[neighbor]
                        cloned.neighbors.append(clone)
            
            return root_clone
        
        
        
        return bfs(node, clone_map)
