class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indegree = [0] * (numCourses)
        for u, v in prerequisites:
            graph[v].append(u)
            indegree[u] += 1

        q = deque()
        for node in range(numCourses):
            if indegree[node] == 0: 
                q.append(node)
        while q:
            node = q.popleft()

            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    q.append(neighbor)

        return sum(indegree) == 0