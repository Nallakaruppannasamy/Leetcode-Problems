class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # 1. Mark all intervals illuminated by existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
        
        # 2. Sweep through the road and greedily place new bulbs
        additional_bulbs = 0
        current_coverage = 0
        i = 0
        
        while i < n:
            current_coverage += diff[i]
            if current_coverage > 0:
                # Position i is already lit by an existing bulb
                i += 1
            else:
                # Position i is dark: place a bulb at i + 1 to cover [i, i + 1, i + 2]
                additional_bulbs += 1
                # Advance current_coverage across skipped indices (i + 1 and i + 2)
                if i + 1 < n:
                    current_coverage += diff[i + 1]
                if i + 2 < n:
                    current_coverage += diff[i + 2]
                i += 3
                
        return additional_bulbs
