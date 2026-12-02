class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            x = find(a)
            y = find(b)

            if x != y:
                parent[x] = y

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(len(s)):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        for key in groups:
            groups[key].sort(reverse=True)

        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)