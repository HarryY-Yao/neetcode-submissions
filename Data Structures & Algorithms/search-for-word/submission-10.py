class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()


        def dfs(word, i, j):
            nonlocal board, visited
            if i not in range(len(board)) or j not in range(len(board[0])):
                return False

            if (i, j) in visited:
                return False


            if word[0] != board[i][j]:
                return False
            
            if len(word) == 1:
                return True
            
            visited.add((i, j))
            isFound = (dfs(word[1:], i - 1, j) or dfs(word[1:], i + 1, j)
                    or dfs(word[1:], i, j - 1) or dfs(word[1:], i, j + 1))
            visited.remove((i, j))

            return isFound
        
        exists = False
        for i in range(len(board)):
            for j in range(len(board[0])):
                exists = exists or dfs(word, i, j)
                if exists: return exists
        
        return exists

            
