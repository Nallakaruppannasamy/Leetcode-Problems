from typing import List

class Solution:
    def minGenerations(self, points: List[List[int]], target: List[int]) -> int:
        target_t = tuple(target)
        
        seen = set(tuple(p) for p in points)
        if target_t in seen:
            return 0
        
        min_x = min(p[0] for p in seen)
        max_x = max(p[0] for p in seen)
        min_y = min(p[1] for p in seen)
        max_y = max(p[1] for p in seen)
        min_z = min(p[2] for p in seen)
        max_z = max(p[2] for p in seen)
        
        if not (min_x <= target[0] <= max_x and 
                min_y <= target[1] <= max_y and 
                min_z <= target[2] <= max_z):
            return -1
            
        frontier = list(seen)
        generation = 0
        
        while frontier:
            generation += 1
            next_frontier = set()
            all_prev = list(seen)
            
            for p1 in frontier:
                x1, y1, z1 = p1
                for p2 in all_prev:
                    if p1 == p2:
                        continue
                    
                    c = ((x1 + p2[0]) // 2, (y1 + p2[1]) // 2, (z1 + p2[2]) // 2)
                    
                    if c == target_t:
                        return generation
                    
                    if c not in seen:
                        next_frontier.add(c)
                        
            if not next_frontier:
                break
                
            seen.update(next_frontier)
            frontier = list(next_frontier)
            
        return -1