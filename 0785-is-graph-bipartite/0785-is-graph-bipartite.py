class Solution:
    def dfs(self,current_node, visited, graph, color):
        visited[current_node] = color
        for adjnode in graph[current_node]:
            if visited[adjnode] != -1:
                if visited[adjnode] == color:
                    return False 
            else:
                ans = self.dfs(adjnode, visited, graph, 1 - color)
                if ans == False:              
                    return False
        return True     
    
    def isBipartite(self, graph: list[list[int]]) -> bool:
        total_node = len(graph)
        visited = [-1]*(total_node)
        for idx in range(0, total_node):
            if visited[idx] == -1:
                ans = self.dfs(idx, visited, graph, 0)
            if ans == False:
                return False
        return True