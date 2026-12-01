from collections import deque

class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        max_dq = deque()
        min_dq = deque()
        left = 0
        max_len = 0
        
        for right, num in enumerate(nums):
            while max_dq and max_dq[-1] < num:
                max_dq.pop()
            max_dq.append(num)
            
            while min_dq and min_dq[-1] > num:
                min_dq.pop()
            min_dq.append(num)
            
            while max_dq[0] - min_dq[0] > limit:
                if max_dq[0] == nums[left]:
                    max_dq.popleft()
                if min_dq[0] == nums[left]:
                    min_dq.popleft()
                left += 1
                
            max_len = max(max_len, right - left + 1)
            
        return max_len