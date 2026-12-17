class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS = COLS = len(matrix)
        
        def horizontal_reflection(matrix):
            for i in range(ROWS // 2):
                for j in range(COLS):
                    k = ROWS - i - 1
                    temp = matrix[i][j]
                    matrix[i][j] = matrix[k][j]
                    matrix[k][j] = temp

        def transpose(matrix):
            transposed = set()
            for i in range(ROWS):
                for j in range(COLS):
                    if (i, j) not in transposed:
                        temp = matrix[i][j]
                        matrix[i][j] = matrix[j][i]
                        matrix[j][i] = temp
                        transposed.add((j, i))

        horizontal_reflection(matrix)
        transpose(matrix)