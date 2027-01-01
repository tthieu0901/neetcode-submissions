class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
    
        visited = [False] * n
        res = 0
        for node in range(n):
            if visited[node]:
                continue
            res += 1
            q = deque()
            q.append(node)
            while q:
                cur = q.popleft()
                visited[cur] = True
                for neighbor in adj[cur]:
                    if not visited[neighbor]:
                        q.append(neighbor)

        return res

