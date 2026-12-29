class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        row = len(matrix)
        cols = len(matrix[0])
        dp = [[None for _ in range(cols)] for _ in range(row)]
        for j in range(0, cols):
            dp[0][j] = matrix[0][j]
        for i in range(1, row):
            for j in range(0, cols):
                if j == 0:
                    left = float("inf")
                else:
                    left = matrix[i][j] + dp[i - 1][j - 1]
                up = matrix[i][j] + dp[i - 1][j]
                if j == cols - 1:
                    right = float("inf")
                else:
                    right = matrix[i][j] + dp[i - 1][j + 1]
                dp[i][j] = min(left, up, right)
        mini = float("inf")
        for j in range(cols):
            mini = min(mini, dp[row - 1][j])
        return mini
