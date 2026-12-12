class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        pref = [n + 1] * (m + 1)
        pref[0] = 0
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            j += 1
            pref[i + 1] = j

        if pref[m] <= n:
            return True

        suff = [-1] * (m + 1)
        suff[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for k in range(m):
            if pref[k] < suff[k + 1]:
                return True

        return False