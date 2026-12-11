from collections import deque
from typing import List

class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        rows, cols = len(mat), len(mat[0])
        queue = deque()

        # 1. Enqueue all zeros; mark every 1 as "unvisited" with -1
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    queue.append((r, c))
                else:
                    mat[r][c] = -1

        # 2. Multi-source BFS
        while queue:
            i, j = queue.popleft()
            for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                ni, nj = i + di, j + dj
                if 0 <= ni < rows and 0 <= nj < cols and mat[ni][nj] == -1:
                    mat[ni][nj] = mat[i][j] + 1
                    queue.append((ni, nj))

        return mat