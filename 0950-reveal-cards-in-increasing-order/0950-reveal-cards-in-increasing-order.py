from collections import deque

class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        n = len(deck)
        res = [0] * n
        dq = deque(range(n))

        for card in sorted(deck):
            res[dq.popleft()] = card
            if dq:
                dq.append(dq.popleft())

        return res