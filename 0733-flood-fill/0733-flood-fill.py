from copy import deepcopy
from collections import deque

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc] == color:
            return image
        visited = deepcopy(image)
        row = len(visited)
        colm = len(visited[0])
        initial_color = visited[sr][sc]
        queue = deque()
        queue.append((sr, sc))
        visited[sr][sc] = color
        while len(queue) != 0:
            i, j = queue.popleft()
            for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                new_i = i + x
                new_j = j + y
                if new_i < 0 or new_i >= row or new_j < 0 or new_j >= colm:
                    continue
                if visited[new_i][new_j] != initial_color:
                    continue
                visited[new_i][new_j] = color
                queue.append((new_i, new_j))
        return visited