from collections import deque
from typing import List

class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        max_dq = deque()
        min_dq = deque()
        left = 0
        total = 0
        
        for right, num in enumerate(nums):
            while max_dq and max_dq[-1] < num:
                max_dq.pop()
            max_dq.append(num)
            
            while min_dq and min_dq[-1] > num:
                min_dq.pop()
            min_dq.append(num)
            
            while max_dq[0] - min_dq[0] > 2:
                if max_dq[0] == nums[left]:
                    max_dq.popleft()
                if min_dq[0] == nums[left]:
                    min_dq.popleft()
                left += 1
                
            total += right - left + 1
            
        return total