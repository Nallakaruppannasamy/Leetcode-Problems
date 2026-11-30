class Solution:
    def canCross(self, stones: list[int]) -> bool:
        if len(stones) > 1 and stones[1] != 1:
            return False
            
        dp = {s: set() for s in stones}
        dp[0].add(0)
        target = stones[-1]
        
        for stone in stones:
            for k in dp[stone]:
                for next_jump in (k - 1, k, k + 1):
                    if next_jump > 0:
                        next_pos = stone + next_jump
                        if next_pos == target:
                            return True
                        if next_pos in dp:
                            dp[next_pos].add(next_jump)
                            
        return bool(dp[target])