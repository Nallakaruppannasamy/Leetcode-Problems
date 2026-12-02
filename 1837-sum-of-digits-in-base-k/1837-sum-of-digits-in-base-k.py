class Solution:
    def sumBase(self, n: int, k: int) -> int:
        tot = 0

        while n > 0:
            dig = n % k
            tot += dig
            n = n // k

        return tot