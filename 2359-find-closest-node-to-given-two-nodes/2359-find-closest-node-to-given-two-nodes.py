class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        n = len(edges)
        
        def get_distances(start: int) -> list[int]:
            dist = [-1] * n
            curr = start
            d = 0
            while curr != -1 and dist[curr] == -1:
                dist[curr] = d
                d += 1
                curr = edges[curr]
            return dist
        
        dist1 = get_distances(node1)
        dist2 = get_distances(node2)
        
        ans = -1
        min_max_dist = float('inf')
        
        for i in range(n):
            if dist1[i] != -1 and dist2[i] != -1:
                max_dist = max(dist1[i], dist2[i])
                if max_dist < min_max_dist:
                    min_max_dist = max_dist
                    ans = i
                    
        return ans