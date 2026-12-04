from typing import List

class Solution:
    def maximumMEX(self, nums: List[int]) -> List[int]:
        n = len(nums)
        freq = [0] * (n + 1)
        for x in nums:
            if x <= n:
                freq[x] += 1
        
        result = []
        i = 0
        seen = [0] * (n + 1)
        step = 0
        
        while i < n:
            target_mex = 0
            while freq[target_mex] > 0:
                target_mex += 1
            
            if target_mex == 0:
                result.extend([0] * (n - i))
                break
            
            step += 1
            needed = target_mex
            while needed > 0:
                val = nums[i]
                if val <= n:
                    freq[val] -= 1
                    if val < target_mex and seen[val] != step:
                        seen[val] = step
                        needed -= 1
                i += 1
            
            result.append(target_mex)
            
        return result