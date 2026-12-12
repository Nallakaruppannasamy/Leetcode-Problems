from collections import deque

class Solution:
    def constrainedSubsetSum(self, nums: list[int], k: int) -> int:
        n = len(nums)
        dp = [0] * n
        dq = deque()
        ans = float('-inf')

        for i in range(n):
            while dq and dq[0] < i - k:
                dq.popleft()

            best_prev = dp[dq[0]] if dq else 0
            dp[i] = nums[i] + best_prev
            if dp[i] > ans:
                ans = dp[i]

            if dp[i] > 0:
                while dq and dp[dq[-1]] <= dp[i]:
                    dq.pop()
                dq.append(i)

        return ans