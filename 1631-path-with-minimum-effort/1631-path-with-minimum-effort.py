import heapq
import sys
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        row = len(heights)
        col = len(heights[0])
        effort_arr = [[sys.maxsize for _ in range(col)]for _ in range(row)]
        effort_arr[0][0] = 0
        pq = [[0,0,0]]
        while len(pq) != 0:
            eff,i,j = heapq.heappop(pq)
            if i == row -1 and j == col -1:
                return eff
            for x, y in [(-1,0), (0,-1), (1,0), (0,1)]:
                new_i = i + x 
                new_j = j + y
                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                    continue
                new_eff = max(eff, abs(heights[new_i][new_j] - heights[i][j]))
                if new_eff < effort_arr[new_i][new_j]:
                    effort_arr[new_i][new_j] = new_eff
                    heapq.heappush(pq, [new_eff, new_i, new_j])