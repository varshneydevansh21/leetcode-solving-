from typing import List
class Solution:
  def makeConnected(self, n: int, connections: List[List[int]]) -> int:
    # Step 1: Check if enough cables exist
    if len(connections) < n - 1:
      return -1
    # Step 2: Model the network (each computer starts as its own group leader)
    parent = list(range(n))
    rank = [0] * n
    islands = n

    def find(node: int) -> int:
      # Iterative path halving keeps lookups near O(1)
      while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
      return node
    # Step 3: Merge connected groups to count remaining islands
    for a, b in connections:
      root_a = find(a)
      root_b = find(b)

      if root_a != root_b:
        # Attach the shorter tree under the taller tree
        if rank[root_a] < rank[root_b]:
          parent[root_a] = root_b
        elif rank[root_a] > rank[root_b]:
          parent[root_b] = root_a
        else:
          parent[root_b] = root_a
          rank[root_a] += 1
        islands -= 1
    # Step 4: Return minimum operations
    return islands - 1