class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}
        visited = set()
        isValid = True

        for i in range(numCourses):
            graph[i] = []
        
        for p in prerequisites:
            a, b = p
            graph[b].append(a)

        def dfs(node, visited, s):
            nonlocal graph
            
            if node in visited:
                return True

            if node in s:
                return False

            if graph[node] == []:
                return True
            
            isValid = True

            s.append(node)
            
            for n in graph[node]:
                isValid = isValid and dfs(n, visited, s)
            
            s.pop()

            visited.add(node)

            return isValid
        
        for i in range(numCourses):
            isValid = isValid and dfs(i, visited, [])

        return isValid

            
        