class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        vals = [1] + nums + [1]
        n = len(vals)
        
        dp = [[0] * n for _ in range(n)]
        
        for length in range(2, n):
            for left in range(n - length):
                right = left + length
                best = 0
                boundary_prod = vals[left] * vals[right]
                
                for k in range(left + 1, right):
                    coins = boundary_prod * vals[k] + dp[left][k] + dp[k][right]
                    if coins > best:
                        best = coins
                        
                dp[left][right] = best
                
        return dp[0][n - 1]