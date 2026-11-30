from collections import Counter

class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s)
        length = sum((c // 2) * 2 for c in counts.values())
        return length + 1 if length < len(s) else length