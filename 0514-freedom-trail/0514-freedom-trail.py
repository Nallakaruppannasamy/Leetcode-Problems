from collections import defaultdict

class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        pos = defaultdict(list)
        for idx, ch in enumerate(ring):
            pos[ch].append(idx)
            
        dp = {0: 0}
        
        for ch in key:
            next_dp = {}
            for curr_idx in pos[ch]:
                best = float('inf')
                for prev_idx, prev_steps in dp.items():
                    diff = abs(curr_idx - prev_idx)
                    dist = min(diff, n - diff)
                    if prev_steps + dist + 1 < best:
                        best = prev_steps + dist + 1
                next_dp[curr_idx] = best
            dp = next_dp
            
        return min(dp.values())