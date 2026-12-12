import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))

        min_heap = [(0, k)]
        dist = {}

        while min_heap:
            d, u = heapq.heappop(min_heap)
            if u in dist:
                continue
            dist[u] = d

            for v, w in adj[u]:
                if v not in dist:
                    heapq.heappush(min_heap, (d + w, v))

        return max(dist.values()) if len(dist) == n else -1