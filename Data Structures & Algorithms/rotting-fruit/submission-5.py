class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        q = deque()
        fresh_count = 0
        res = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                if grid[r][c] == 1:
                    fresh_count += 1

        while q and fresh_count > 0:
            res += 1
            for i in range(len(q)):
                curr = q.popleft()
                for d in DIRECTIONS:
                    dr, dc = d
                    r_next = curr[0] + dr
                    c_next = curr[1] + dc

                    if (r_next in range(ROWS) and c_next in range(COLS)
                        and grid[r_next][c_next] == 1):
                            grid[r_next][c_next] = 2
                            q.append((r_next, c_next))
                            fresh_count -= 1
        
        if fresh_count > 0:
            return -1
        else:
            return res
                


