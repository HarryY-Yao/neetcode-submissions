class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        adj_list = {}
        count = 0

        for i in range(n):
            adj_list[i] = []

        for a, b in edges:
            adj_list[a].append(b)
            adj_list[b].append(a)

        def bfs(node):
            q = deque()
            q.append(node)

            while q:
                for i in range(len(q)):
                    curr = q.popleft()
                    visited.add(curr)
                    for neighbor in adj_list[curr]:
                        if neighbor not in visited:
                            q.append(neighbor)


        for i in range(n):
            if i not in visited:
                bfs(i)
                count += 1

        return count
