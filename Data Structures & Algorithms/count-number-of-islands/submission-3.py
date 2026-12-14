class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        
        DIRECTIONS = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        count = 0
        visited = set()

        def dfs(i, j, visited):
            nonlocal grid, ROWS, COLS, DIRECTIONS
            if i not in range(ROWS) or j not in range(COLS):
                return

            if (i, j) in visited:
                return

            if grid[i][j] == '0':
                return

            visited.add((i, j))
            for d in DIRECTIONS:
                dr, dc = d
                dfs(i + dr, j + dc, visited)

        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i, j) not in visited:
                    dfs(i, j, visited)
                    count += 1

        return count