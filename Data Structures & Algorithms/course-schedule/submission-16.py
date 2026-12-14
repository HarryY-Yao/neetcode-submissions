class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {}
        visited = set()

        for i in range(numCourses):
            graph[i] = []
        
        for crs, pre in prerequisites:
            graph[crs].append(pre)

        def dfs(crs):
            if crs in visited:
                return False

            if graph[crs] == []:
                return True

            visited.add(crs)
            for pre in graph[crs]:
                if not dfs(pre): return False
            visited.remove(crs)
            graph[crs] = []
            
            return True

        for i in range(numCourses):
            if not dfs(i): return False

        return True

            
        