class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        prev = [-1] * n
        for j in range(n):
            prev[j] = triangle[n - 1][j]
        for i in range(n - 2, -1, -1):
            curr = [-1] * (i + 1)
            for j in range(i + 1):
                down = triangle[i][j] + prev[j]
                diagonal = triangle[i][j] + prev[j + 1]
                curr[j] = min(down, diagonal)
            prev = curr
        return prev[0]
