from collections import Counter

class Solution:
    def countPoints(self, points: list[list[int]], queries: list[list[int]]) -> list[int]:
        point_counts = Counter(map(tuple, points))
        answer = []
        
        for qx, qy, r in queries:
            r_sq = r * r
            count = 0
            
            for (px, py), freq in point_counts.items():
                dx = px - qx
                dy = py - qy
                if dx * dx + dy * dy <= r_sq:
                    count += freq
                    
            answer.append(count)
            
        return answer