class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = [False] * n
        def dfs(node, parent):
            if visited[node]:
                return False
            visited[node] = True

            for neighbor in adj[node]:
                if neighbor != parent and not dfs(neighbor, node):
                    return False

            return True

        return dfs(0, -1) and all(x == True for x in visited)