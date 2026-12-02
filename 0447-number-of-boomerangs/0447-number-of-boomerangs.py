from collections import defaultdict

class Solution:
    def numberOfBoomerangs(self, points: list[list[int]]) -> int:
        total = 0
        
        for x1, y1 in points:
            dist_count = defaultdict(int)
            
            for x2, y2 in points:
                dx = x1 - x2
                dy = y1 - y2
                dist_sq = dx * dx + dy * dy
                dist_count[dist_sq] += 1
                
            for count in dist_count.values():
                if count > 1:
                    total += count * (count - 1)
                    
        return total