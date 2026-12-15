from collections import deque
from typing import List
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    grid[r][c] = "0"  # Mark visited immediately
                    queue = deque([(r, c)])
                    while queue:
                        cr, cc = queue.popleft()
                        # Unrolled 4-directional neighbor checks
                        if cr > 0 and grid[cr - 1][cc] == "1":
                            grid[cr - 1][cc] = "0"
                            queue.append((cr - 1, cc))
                        if cr + 1 < rows and grid[cr + 1][cc] == "1":
                            grid[cr + 1][cc] = "0"
                            queue.append((cr + 1, cc))
                        if cc > 0 and grid[cr][cc - 1] == "1":
                            grid[cr][cc - 1] = "0"
                            queue.append((cr, cc - 1))
                        if cc + 1 < cols and grid[cr][cc + 1] == "1":
                            grid[cr][cc + 1] = "0"
                            queue.append((cr, cc + 1))

        return islands