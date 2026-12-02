import random

class Solution:

    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total = m * n
        self.mapping = {}

    def flip(self) -> list[int]:
        r = random.randint(0, self.total - 1)
        self.total -= 1
        
        val = self.mapping.get(r, r)
        
        self.mapping[r] = self.mapping.get(self.total, self.total)
        
        return [val // self.n, val % self.n]

    def reset(self) -> None:
        self.mapping.clear()
        self.total = self.m * self.n