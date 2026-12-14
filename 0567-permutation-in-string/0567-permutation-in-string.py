class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        s1_count = [0] * 26
        window_count = [0] * 26

        for i in range(n1):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1

        matches = sum(1 for i in range(26) if s1_count[i] == window_count[i])
        if matches == 26:
            return True

        for right in range(n1, n2):
            idx_in = ord(s2[right]) - ord('a')
            window_count[idx_in] += 1
            if window_count[idx_in] == s1_count[idx_in]:
                matches += 1
            elif window_count[idx_in] == s1_count[idx_in] + 1:
                matches -= 1

            idx_out = ord(s2[right - n1]) - ord('a')
            window_count[idx_out] -= 1
            if window_count[idx_out] == s1_count[idx_out]:
                matches += 1
            elif window_count[idx_out] == s1_count[idx_out] - 1:
                matches -= 1

            if matches == 26:
                return True

        return False