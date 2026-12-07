class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:

        result = []

        for i in range(len(matrix)):

            row_min = min(matrix[i])

            j = matrix[i].index(row_min)

            is_lucky = True

            for k in range(len(matrix)):
                if matrix[k][j] > row_min:
                    is_lucky = False
                    break

            if is_lucky:
                result.append(row_min)

        return result