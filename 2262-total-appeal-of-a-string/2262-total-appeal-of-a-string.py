class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        curr_appeal = 0
        total = 0

        for i, ch in enumerate(s):
            curr_appeal += i - last_seen.get(ch, -1)
            total += curr_appeal
            last_seen[ch] = i

        return total