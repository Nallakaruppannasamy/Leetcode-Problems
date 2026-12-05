class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        n = len(numWays)
        dp = [0] * (n + 1)
        dp[0] = 1
        coins = []

        for i in range(1, n + 1):
            target = numWays[i - 1]
            if dp[i] == target:
                continue
            elif target - dp[i] == 1:
                coins.append(i)
                for j in range(i, n + 1):
                    dp[j] += dp[j - i]
            else:
                return []

        return coins