class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}
        visited = set()
        isValid = True
        
        for p in prerequisites:
            a, b = p
            if a not in graph:
                graph[a] = []
            if b not in graph:
                graph[b] = []

            graph[b].append(a)

        def dfs(node, visited, s):
            nonlocal graph
            
            if node in visited:
                return True

            if node in s:
                return False
            
            isValid = True

            s.append(node)
            
            if node in graph:
                for n in graph[node]:
                    isValid = isValid and dfs(n, visited, s)
            
            s.pop()

            visited.add(node)

            return isValid
        
        for i in range(numCourses):
            isValid = isValid and dfs(i, visited, [])

        return isValid

            
        