import heapq

class Solution:
    def earliestActivationTimes(self, n: int, edges: list[list[int]], required: list[int]) -> list[int]:
        INF = float('inf')
        res = [INF] * n
        res[0] = 0

        graph = { i: [] for i in range(n) }
        for u, v, d in edges:
            graph[u].append((d, v))
        
        arrived = [0] * n
        
        pq = []
        for d, v in graph[0]:
            heapq.heappush(pq, (d, 0, v))
        
        while pq:
            t, u, v = heapq.heappop(pq)
            if v == 0:
                continue
            arrived[v] += 1
            if arrived[v] == required[v]:
                res[v] = t
                for d, nv in graph[v]:
                    heapq.heappush(pq, (t + d, v, nv))

        for i in range(n):
            if res[i] == INF:
                res[i] = -1
        return res