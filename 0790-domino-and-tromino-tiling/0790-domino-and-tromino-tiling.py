class Solution:
    def numTilings(self, n: int) -> int:
        MOD = 10**9 + 7
        if n <= 2:
            return n
        
        dp0, dp1, dp2 = 1, 1, 2
        for _ in range(3, n + 1):
            dp_curr = (2 * dp2 + dp0) % MOD
            dp0, dp1, dp2 = dp1, dp2, dp_curr
            
        return dp2