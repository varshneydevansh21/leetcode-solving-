class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj_list = [[] for _ in range(numCourses)]
        indegrees = [0 for _ in range(numCourses)]

        for u, v in prerequisites:  # edge: u depends on v
            adj_list[v].append(u)   # arrow u → v
            indegrees[u] += 1       # v has one more incoming edge

        # Collect all starting courses (indegree 0)
        queue = deque()
        result = []                 # keeps the order we "finish" courses
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)

        # Kahn's BFS
        while len(queue) != 0:
            current_node = queue.popleft()  
            result.append(current_node)
            for adjNode in adj_list[current_node]:  
                indegrees[adjNode] -= 1            
                if indegrees[adjNode] == 0:        
                    queue.append(adjNode)

        # If we finished every course, schedule is possible
        if len(result) == numCourses:
            return result
        return []