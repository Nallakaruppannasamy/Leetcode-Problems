from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        deg = defaultdict(int) 

        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = pairs[0][0]
        for node, diff in deg.items():
            if diff == 1:
                start = node
                break

        stack = [start]
        path = []
        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]