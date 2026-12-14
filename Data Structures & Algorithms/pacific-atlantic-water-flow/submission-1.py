class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        visited = set()

        ROWS, COLS = len(heights), len(heights[0])
        DIRECTIONS = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        for r in range(ROWS):
            pacific.add((r, 0))
            atlantic.add((r, COLS - 1))

        for c in range(COLS):
            pacific.add((0, c))
            atlantic.add((ROWS - 1, c))

        def dfs(visited, r, c, prev):
            nonlocal heights, DIRECTIONS, ROWS, COLS

            if r not in range(ROWS) or c not in range(COLS):
                return
            
            if (r, c) in visited:
                return

            if prev > heights[r][c]:
                return

            visited.add((r, c))
            for d in DIRECTIONS:
                dr, dc = d
                dfs(visited, r + dr, c + dc, heights[r][c])
            

        for r, c in pacific:
            dfs(visited, r, c, -1)

        pacific_paths = visited.copy()
        visited.clear()

        for r, c in atlantic:
            dfs(visited, r, c, -1)

        common = pacific_paths.intersection(visited)
        res = list(map(lambda x: [x[0], x[1]], common))
        return res
