class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, m = len(s), len(p)
        if m > n:
            return []

        p_count = [0] * 26
        s_count = [0] * 26

        for i in range(m):
            p_count[ord(p[i]) - ord('a')] += 1
            s_count[ord(s[i]) - ord('a')] += 1

        result = [0] if p_count == s_count else []

        for i in range(m, n):
            s_count[ord(s[i]) - ord('a')] += 1
            s_count[ord(s[i - m]) - ord('a')] -= 1
            if s_count == p_count:
                result.append(i - m + 1)

        return result