from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def possible_lengths(s: str, i: int):
            val = 0
            while i < len(s) and s[i].isdigit():
                val = val * 10 + int(s[i])
                i += 1
                yield val, i

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                for val, ni in possible_lengths(s1, i):
                    if dp(ni, j, diff + val):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for val, nj in possible_lengths(s2, j):
                    if dp(i, nj, diff - val):
                        return True
                return False

            if diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)
                return False

            if diff > 0:
                if j < n2:
                    return dp(i, j + 1, diff - 1)
                return False

            if i < n1:
                return dp(i + 1, j, diff + 1)
            return False

        return dp(0, 0, 0)