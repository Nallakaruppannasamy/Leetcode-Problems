from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # 1-based prefix sums for nums and cost
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            p_r = pref_num[r]
            c_r = pref_cost[r]
            for j in range(r):
                sub_cost = pref_cost[j]
                val = dp[j] + p_r * (c_r - sub_cost) + k * (total_cost - sub_cost)
                if val < dp[r]:
                    dp[r] = val
                    
        return dp[n]