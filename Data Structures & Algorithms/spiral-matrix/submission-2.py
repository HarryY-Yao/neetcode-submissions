class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        while matrix:
            rows = len(matrix)
            cols = len(matrix[0])

            while matrix[0]:
                res.append(matrix[0].pop(0))

            for i in range(1, len(matrix)):
                if matrix[i]:
                    res.append(matrix[i].pop())

            while matrix[rows - 1]:
                res.append(matrix[rows - 1].pop())

            for i in range(rows - 2, 0, -1):
                if matrix[i]:
                    res.append(matrix[i].pop(0))

            matrix.pop(0)
            if matrix:
                matrix.pop()

        return res

