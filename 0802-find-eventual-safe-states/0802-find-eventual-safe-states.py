class Solution:
    # -------- helper DFS ----------
    def dfs(self, current_node, adj_list, vis, path_vis, is_safe):
        vis[current_node] = 1        # mark as visited (gray/black)
        path_vis[current_node] = 1   # mark as on current DFS path (gray)

        for adjNode in adj_list[current_node]:
            if vis[adjNode] == 0:                    # white node
                ans = self.dfs(adjNode, adj_list, vis, path_vis, is_safe)
                if ans == False:                     # cycle found deeper
                    return False
            elif path_vis[adjNode] == 1:             # back-edge to gray
                return False                         # direct cycle detected

        path_vis[current_node] = 0    # leave path (node turns black)
        is_safe[current_node] = 1     # no cycles via this node → safe
        return True

    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        V = len(graph)
        vis       = [0 for _ in range(V)]   # not processed yet
        path_vis  = [0 for _ in range(V)]   # not on current stack
        is_safe   = [0 for _ in range(V)]   # 0 = unknown / unsafe

        for i in range(V):
            if vis[i] == 0:
                self.dfs(i, graph, vis, path_vis, is_safe)

        result = []
        for i in range(V):
            if is_safe[i] == 1:
                result.append(i)
        return result