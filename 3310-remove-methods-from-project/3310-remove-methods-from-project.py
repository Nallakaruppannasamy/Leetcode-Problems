from collections import deque
from typing import List


class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for a, b in invocations:
            adj[a].append(b)

        suspicious = {k}
        queue = deque([k])

        while queue:
            curr = queue.popleft()
            for nxt in adj[curr]:
                if nxt not in suspicious:
                    suspicious.add(nxt)
                    queue.append(nxt)

        for a, b in invocations:
            if a not in suspicious and b in suspicious:
                return list(range(n))

        return [i for i in range(n) if i not in suspicious]