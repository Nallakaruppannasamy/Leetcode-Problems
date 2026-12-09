from collections import deque
from typing import List

class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        n = len(conversions) + 1
        adj = [[] for _ in range(n)]

        for u, v, factor in conversions:
            adj[u].append((v, factor))

        ans = [0] * n
        ans[0] = 1
        queue = deque([0])

        while queue:
            u = queue.popleft()
            for v, factor in adj[u]:
                ans[v] = (ans[u] * factor) % MOD
                queue.append(v)

        return ans