class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        adj_list = {}

        for i in range(n):
            adj_list[i] = []

        for edge in edges:
            a, b = edge
            adj_list[a].append(b)
            adj_list[b].append(a)

        def dfs(node, s, prev):
            if node in visited:
                return True
            
            if node in s:
                return False

            s.append(node)

            for neighbor in adj_list[node]:
                if neighbor != prev:
                    if not dfs(neighbor, s, node): return False
            
            visited.add(node)
            s.pop()
            
            return True

        return dfs(0, [], None) and len(visited) == n



            

