from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]
        for node, deg in degree.items():
            if deg == 1:
                start = node
                break

        path = []

        def dfs(node: int):
            while graph[node]:
                adj = graph[node].pop()
                dfs(adj)
            path.append(node)
        
        dfs(start)

        path.reverse()
        res = []
        for i in range(len(path) - 1):
            res.append([path[i], path[i + 1]])
        return res