class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0] * numCourses
        adj = defaultdict(list)

        for cur, preq in prerequisites:
            adj[preq].append(cur)
            indegree[cur] += 1

        q = deque()
        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)

        path = []
        while q:
            preq = q.popleft()
            path.append(preq)

            for cur in adj[preq]:
                indegree[cur] -= 1
                if indegree[cur] == 0:
                    q.append(cur)

        return path if len(path) == numCourses else []


        