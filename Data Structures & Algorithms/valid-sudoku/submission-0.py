class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = len(board)
        COLS = len(board[0])

        # Rows
        for r in range(ROWS):
            seen = set()
            for c in range(COLS):
                if board[r][c] in seen and board[r][c] != ".":
                    return False
                if ord("0") <= ord(board[r][c]) <= ord("9"):
                    seen.add(board[r][c])


        # Columns
        for c in range(COLS):
            seen = set()
            for r in range(ROWS):
                if board[r][c] in seen and board[r][c] != ".":
                    return False
                if ord("0") <= ord(board[r][c]) <= ord("9"):
                    seen.add(board[r][c])
        
        #Sub-boxes
        subBoxes = {}
        for r in range(ROWS):
            for c in range(COLS):
                if (r // 3, c // 3) not in subBoxes:
                    subBoxes[(r // 3, c // 3)] = set()
                    subBoxes[(r // 3, c // 3)].add(board[r][c])
                else:
                    if board[r][c] in subBoxes[(r // 3, c // 3)] and board[r][c] != ".":
                        return False
                    if ord("0") <= ord(board[r][c]) <= ord("9"):
                        subBoxes[(r // 3, c // 3)].add(board[r][c])

        return True


        
        