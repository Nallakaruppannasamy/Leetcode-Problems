from typing import List

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_seen = {0: -1}
        count = 0
        max_len = 0

        for i, num in enumerate(nums):
            count += 1 if num == 1 else -1
            if count in first_seen:
                length = i - first_seen[count]
                if length > max_len:
                    max_len = length
            else:
                first_seen[count] = i

        return max_len