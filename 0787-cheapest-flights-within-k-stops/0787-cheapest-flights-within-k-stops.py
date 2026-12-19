import sys
from collections import deque
from typing import List

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj_lst = [[] for _ in range(n)]
        for u, v, cost in flights:
            adj_lst[u].append((v, cost))

        min_cost = [sys.maxsize] * n
        min_cost[src] = 0
        queue = deque([(0, src, 0)])  # (stops, node, cost)

        while queue:
            stops, node, cost = queue.popleft()
            if stops > k:
                continue
            for nxt, price in adj_lst[node]:
                new_cost = cost + price
                if new_cost < min_cost[nxt]:
                    min_cost[nxt] = new_cost
                    queue.append((stops + 1, nxt, new_cost))

        return -1 if min_cost[dst] == sys.maxsize else min_cost[dst]