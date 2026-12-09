from itertools import permutations
from typing import List

class Solution:
    def maxGoodNumber(self, nums: List[int]) -> int:
        bins = [bin(num)[2:] for num in nums]
        return max(int("".join(p), 2) for p in permutations(bins))