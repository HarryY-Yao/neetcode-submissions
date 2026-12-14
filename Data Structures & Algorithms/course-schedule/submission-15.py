class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}
        visited = set()

        for i in range(numCourses):
            graph[i] = []
        
        for p in prerequisites:
            a, b = p
            graph[b].append(a)

        def dfs(node):
            if node in visited:
                return False

            if graph[node] == []:
                return True

            visited.add(node)
            for pre in graph[node]:
                if not dfs(pre):
                    return False
            visited.remove(node)
            graph[node] = []
            return True
            
        
        for i in range(numCourses):
            if not dfs(i):
                return False

        return True

            
        