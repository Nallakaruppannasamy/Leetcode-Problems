from collections import defaultdict, deque
from typing import List

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(list)
        for (u, v), val in zip(equations, values):
            graph[u].append((v, val))
            graph[v].append((u, 1.0 / val))

        def bfs(src: str, dst: str) -> float:
            if src not in graph or dst not in graph:
                return -1.0
            if src == dst:
                return 1.0

            queue = deque([(src, 1.0)])
            visited = {src}

            while queue:
                curr, prod = queue.popleft()
                if curr == dst:
                    return prod
                for nxt, weight in graph[curr]:
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, prod * weight))

            return -1.0

        return [bfs(c, d) for c, d in queries]